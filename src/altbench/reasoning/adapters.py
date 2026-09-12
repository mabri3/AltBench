"""Use the existing provider factory, but bypass its unsafe fallback/repair paths."""
from __future__ import annotations

import inspect
from pathlib import Path
import time

from legal_reasoning.contracts import Request, Response, SetupError, TransportFailure
from legal_reasoning.storage import digest
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, _as_text
from altbench.trace import redact


def provider_audit(probe_receipt: dict | None = None) -> dict:
    from playmaker.providers.chatgpt_codex import ChatGPTCodexProvider, _STRUCTURED_THREAD_CONFIG
    source = inspect.getsource(ChatGPTCodexProvider)
    required = {"shell_tool", "unified_exec", "apps", "browser_use", "computer_use", "multi_agent", "plugins", "remote_plugin"}
    config_ok = all(_STRUCTURED_THREAD_CONFIG["features"].get(k) is False for k in required)
    signature = inspect.signature(ChatGPTCodexProvider._app_server_call)
    isolated = "allow_repair" in signature.parameters and "thread/start" in source and "ephemeral" in source and config_ok
    identity = digest({"provider": Path(inspect.getfile(ChatGPTCodexProvider)).read_bytes().hex(),
                       "adapter": Path(__file__).read_text()})
    valid_probe = bool(probe_receipt and probe_receipt.get("fixture") is False and probe_receipt.get("adapter_hash") == identity
                       and probe_receipt.get("status") == "passed" and probe_receipt.get("all_roles") is True
                       and probe_receipt.get("tools_disabled") is True and probe_receipt.get("single_attempt") is True
                       and probe_receipt.get("model_effort_verified") is True and probe_receipt.get("scale_schema_verified") is True)
    return {"status": "verified" if isolated else "adapter_defect", "adapter_hash": identity,
            "live_probe": "passed" if valid_probe else "not_probed", "fallback": "disabled", "repairs": "disabled",
            "output_ceiling": "prompt character ceiling; oversize output preserved and invalidates evidence",
            "next_probe": "Separately authorize one learner call per exact model plus isolated Astra and Sol schema calls; inspect tool access, exact effort, first output, and attempt counts."}


class IsolatedModelRunner:
    mode = "live"

    def __init__(self, authorization: dict, probe_receipt: dict | None = None, *, setup_probe: bool = False):
        self.audit = provider_audit(probe_receipt)
        if not authorization.get("live_calls_enabled") or not authorization.get("authorization_receipt"):
            raise SetupError("live calls need explicit operator run authorization")
        if self.audit["status"] != "verified" or (self.audit["live_probe"] != "passed" and not setup_probe):
            raise SetupError("provider behavior is not_probed; run only a separately authorized bounded setup probe")

    def run(self, request: Request) -> Response:
        from legal_reasoning.planning import LEARNERS, EVALUATOR, TEACHER
        allowed = list(LEARNERS.values()) if request.role == "learner" else [EVALUATOR] if request.role == "evaluator" else [TEACHER]
        if request.model not in allowed:
            raise SetupError("exact role model and effort are required")
        if request.model.provider != "chatgpt" or request.tools or request.fallback or request.automatic_repairs:
            raise SetupError("unapproved provider capabilities")
        client = build_model_client(ModelChoice(**request.model.model_dump()))
        provider = client._provider
        if type(provider).__module__ != "playmaker.providers.chatgpt_codex":
            raise SetupError("selected factory did not return the audited provider")
        # Ignore user rules and connector config in the transport process. Credentials
        # remain handled by the existing provider's authentication; no secret is copied.
        original_factory = provider._process_factory
        def isolated_process(command, **kwargs):
            return original_factory([command[0], "--ignore-user-config", "--ignore-rules", *command[1:]], **kwargs)
        provider._process_factory = isolated_process
        visible_events = []
        partial = {"text": ""}
        apply_event = provider._apply_turn_event
        def record_event(pending, method, params):
            if method == "item/completed":
                item = params.get("item", {})
                if item.get("type") not in {"agentMessage", "reasoning", "userMessage"}:
                    visible_events.append(str(item.get("type", "unknown")))
            value = apply_event(pending, method, params)
            if pending.text:
                partial["text"] = pending.text
            return value
        provider._apply_turn_event = record_event
        # Direct app-server entry avoids both one-shot fallback and JSON repair.
        prompt = request.rendered_prompt()
        started = time.monotonic()
        try:
            result = provider._app_server_call(prompt, request.output_schema, allow_repair=False)
            text = partial["text"] or _as_text(result.value)
            diagnostics = ["provider emitted forbidden tool activity"] if visible_events else []
            metrics = redact(dict(result.metrics))
            metrics.update({"cost_usd": None, "latency_ms": (time.monotonic() - started) * 1000})
            return Response(text=redact(text), fixture=False, metrics=metrics, diagnostics=diagnostics,
                            attempts=[{"id": request.call_id, "transport": "app_server", "visible_model_calls": 1,
                                       "model": request.model.model_dump(), "tool_events": visible_events}])
        except Exception as exc:
            # Do not put provider exception text (which may contain configuration) in logs.
            uncertain = bool(getattr(exc, "turn_started", True))
            raise TransportFailure(type(exc).__name__, uncertain=uncertain, text=redact(partial["text"])) from exc
        finally:
            provider.close()
