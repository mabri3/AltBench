"""Small adapter from AltBench's model contract to PlayMaker providers.

AltBench deliberately delegates provider-specific transport and authentication to
PlayMaker.  This module only constructs a selected adapter and normalizes its
observable result for the harness; it does not select a stronger fallback model.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import tomllib
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from .contracts import ModelCallResult, ModelChoice


# These are the only values AltBench imports from PlayMaker's external dotenv
# file. Existing process values always win. The list is intentionally limited
# to selected model-provider credentials.
ALLOWED_PROVIDER_ENV = frozenset({
    "ANTHROPIC_API_KEY",
    "OPENAI_API_KEY",
    "GOOGLE_API_KEY",
    "NEURALWATT_API_KEY",
    "DEEPSEEK_API_KEY",
    "OPENCODE_API_KEY",
    "OPENCODE_GO_API_KEY",
    "OPENCODE_ZEN_API_KEY",
    "POLARIS_API_KEY",
})
_ENV_LINE = re.compile(r"^(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)$")
_ENV_REFERENCE = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")
PLAYMAKER_CONFIG_PATH = Path("/Users/bharris/Programs/PlayMaker/config.toml")
_RAW_TEXT_KEY = "__altbench_raw_provider_text__"
_RAW_METRICS_KEY = "__altbench_raw_provider_metrics__"
POLARIS_SETTINGS: dict[str, Any] = {
    "style": "openai_compatible",
    "endpoint": "https://polaris-themis-lime.tail8cee6e.ts.net/v1/brains/themis_lime",
    "api_key": "${POLARIS_API_KEY}",
    "model": "polaris-advisor",
    "supports_json_mode": False,
    "fixed_model_catalog": True,
}


def load_playmaker_provider_env(path: str | Path = "/Users/bharris/Programs/PlayMaker/.env") -> None:
    """Import allowlisted PlayMaker credentials without returning or logging them."""
    env_path = Path(path)
    try:
        lines = env_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = _ENV_LINE.match(line)
        if not match:
            continue
        name, value = match.groups()
        if name not in ALLOWED_PROVIDER_ENV or name in os.environ:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        os.environ.setdefault(name, value)


def _provider_settings(config_path: str | Path = PLAYMAKER_CONFIG_PATH) -> dict[str, dict[str, Any]]:
    """Merge PlayMaker's configured providers with its built-in aliases.

    This deliberately reads only the ``[providers]`` table.  Calling
    PlayMaker's broad ``load_config`` would import every value in its dotenv
    file, including unrelated source-service credentials.  We instead use
    PlayMaker's provider registry and its interpolation function only after the
    AltBench allowlist has populated the process environment.
    """
    load_playmaker_provider_env()
    from playmaker.model_selection import available_providers

    path = Path(config_path)
    configured: dict[str, Any] = {}
    try:
        with path.open("rb") as handle:
            document = tomllib.load(handle)
        section = document.get("providers", {})
        if isinstance(section, dict):
            configured = {name: dict(settings) for name, settings in section.items()
                          if isinstance(name, str) and isinstance(settings, dict)}
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ValueError("could not read PlayMaker provider configuration") from exc
    providers = {
        name: dict(settings)
        for name, settings in available_providers({"providers": configured}).items()
    }
    providers["polaris"] = dict(POLARIS_SETTINGS)
    return providers


def _resolve_selected_provider(settings: Mapping[str, Any]) -> dict[str, Any]:
    """Resolve only allowlisted provider references for the selected adapter."""
    from playmaker.config import interpolate_environment

    rendered = repr(dict(settings))
    references = set(_ENV_REFERENCE.findall(rendered))
    forbidden = references - ALLOWED_PROVIDER_ENV
    if forbidden:
        names = ", ".join(sorted(forbidden))
        raise ValueError(f"provider configuration references non-allowlisted environment variable(s): {names}")
    for name, configured in settings.items():
        is_env_name = str(name).endswith("_env") and isinstance(configured, str) and configured in ALLOWED_PROVIDER_ENV
        if (re.search(r"(?:api[_-]?key|token|secret|password)", str(name), re.IGNORECASE)
                and isinstance(configured, str) and configured.strip()
                and not _ENV_REFERENCE.fullmatch(configured.strip()) and not is_env_name):
            raise ValueError("provider configuration must reference an allowlisted environment credential")
    try:
        value = interpolate_environment(dict(settings))
    except ValueError as exc:
        raise ValueError("selected provider requires an unavailable allowlisted credential") from exc
    return dict(value)


def provider_options(config_path: str | Path = PLAYMAKER_CONFIG_PATH) -> list[dict[str, Any]]:
    """Return safe provider names, styles, and effort choices for the API selector."""
    from playmaker.model_selection import reasoning_efforts

    return [
        {
            "name": name,
            "style": str(settings.get("style", "unknown")),
            "efforts": reasoning_efforts(settings) or ["default"],
        }
        for name, settings in sorted(_provider_settings(config_path).items())
    ]


def supported_efforts(provider: str) -> list[str]:
    """Return selectable efforts, using ``default`` where PlayMaker has none."""
    from playmaker.model_selection import reasoning_efforts

    settings = _provider_settings().get(provider)
    if settings is None:
        raise ValueError(f"unknown provider: {provider}")
    return reasoning_efforts(settings) or ["default"]


def build_model_client(choice: ModelChoice) -> "PlayMakerModelClient":
    """Build exactly the provider/model/effort selected for a run."""
    load_playmaker_provider_env()
    from playmaker.model_selection import reasoning_efforts
    from playmaker.providers.factory import build_slots

    providers = _provider_settings()
    try:
        settings = dict(providers[choice.provider])
    except KeyError as exc:
        raise ValueError(f"unknown provider: {choice.provider}") from exc
    if not choice.model.strip():
        raise ValueError("model must be non-empty")

    efforts = reasoning_efforts(settings)
    if efforts:
        if choice.effort == "default":
            raise ValueError(f"{choice.provider} requires one of: {', '.join(efforts)}")
        if choice.effort not in efforts:
            raise ValueError(f"unsupported effort for {choice.provider}: {choice.effort}")
        settings["reasoning"] = choice.effort
    elif choice.effort != "default":
        raise ValueError(f"{choice.provider} does not expose reasoning effort controls")

    settings = _resolve_selected_provider(settings)
    settings["model"] = choice.model
    slots = build_slots({"providers": {"selected": settings}, "slots": {
        "extractor": "selected", "runner": "selected", "consensus": [],
    }})
    setattr(
        slots.runner,
        "_altbench_supports_json_mode",
        bool(settings.get("supports_json_mode", True)),
    )
    _preserve_raw_provider_text(slots.runner)
    return PlayMakerModelClient(slots.runner, choice)


def model_client_factory(choice: ModelChoice) -> Any:
    """Return a factory for independent Raw and Staged provider clients."""
    return lambda: build_model_client(choice)


def _as_text(value: Any) -> str:
    """Keep any provider-supplied candidate text instead of enforcing a wrapper."""
    if isinstance(value, str):
        return value
    if isinstance(value, Mapping):
        captured = value.get(_RAW_TEXT_KEY)
        if isinstance(captured, str):
            return captured
        # Preserve the complete structured object.  Extracting only ``answer``
        # would silently discard sibling tool requests and stage notes.
        return json.dumps(dict(value), ensure_ascii=False, sort_keys=True)
    if value is None:
        return ""
    return str(value)


def _capture_raw_text(text: str, provider: str, model: str) -> dict[str, str]:
    """Replace PlayMaker's JSON parser at the AltBench process boundary.

    PlayMaker's adapters otherwise retry or repair malformed JSON before the
    caller can retain useful prose.  AltBench performs its own best-effort
    parsing, so returning the first non-empty provider text both makes each
    invocation observable and prevents a hidden model repair call.
    """
    del provider, model
    return {_RAW_TEXT_KEY: text}


def _preserve_raw_provider_text(provider: Any) -> None:
    """Make a PlayMaker adapter expose its first returned text losslessly.

    Provider adapter modules import ``parse_json_object`` as a module global.
    AltBench owns this process and uses those adapters only through this bridge,
    so replacing that parser is a small provider-neutral seam.  Parsed values
    still flow through the public ``structured`` contract.
    """
    module = sys.modules.get(type(provider).__module__)
    if module is not None and hasattr(module, "parse_json_object"):
        setattr(module, "parse_json_object", _capture_raw_text)


def _structured_once(provider: Any, messages: Sequence[Mapping[str, str]], schema: dict[str, Any] | None) -> Any:
    """Use one transport attempt where a PlayMaker adapter otherwise retries.

    Most adapters retry only after JSON parsing, which the raw-text bridge above
    disables.  These two adapters also retry non-empty truncated/schema-format
    responses before parsing, so their existing narrow request primitives are
    used directly to keep Raw literally one model attempt and retain the text.
    """
    module = type(provider).__module__
    prepared = [dict(message) for message in messages]
    if module.endswith(".opencode_api") and hasattr(provider, "_request"):
        return {_RAW_TEXT_KEY: provider._request(prepared, schema)}
    if module.endswith(".openai_compatible") and hasattr(provider, "_post"):
        from playmaker.providers.base import is_strict_json_schema, schema_instruction

        if schema is not None:
            prepared.insert(0, {"role": "system", "content": schema_instruction(schema)})
        supports_json_mode = bool(
            getattr(provider, "_altbench_supports_json_mode", True)
        )
        if schema is None or not supports_json_mode:
            response = provider._client.post(
                f"{provider.endpoint}/chat/completions",
                headers={"Authorization": f"Bearer {provider.api_key}"},
                json={"model": provider.model_name, "messages": prepared},
            )
        else:
            response_format = (
                {"type": "json_schema", "json_schema": {"name": "proposal", "schema": schema}}
                if is_strict_json_schema(schema)
                else {"type": "json_object"}
            )
            response = provider._post(prepared, response_format)
        response.raise_for_status()
        body = response.json()
        choice = body["choices"][0]
        content = choice.get("message", {}).get("content") or ""
        if isinstance(content, list):
            content = "".join(
                part.get("text", "") for part in content if isinstance(part, Mapping)
            )
        metrics: dict[str, Any] = {}
        finish_reason = choice.get("finish_reason")
        if isinstance(finish_reason, str):
            metrics["finish_reason"] = finish_reason
        usage = body.get("usage", {})
        if isinstance(usage, Mapping):
            for source, target in (
                ("prompt_tokens", "input_tokens"),
                ("completion_tokens", "output_tokens"),
                ("total_tokens", "total_tokens"),
            ):
                value = usage.get(source)
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    metrics[target] = value
        return {_RAW_TEXT_KEY: content, _RAW_METRICS_KEY: metrics}
    return provider.structured(messages, schema)


class PlayMakerModelClient:
    """Normalize PlayMaker's ``structured`` protocol to AltBench's model client."""

    def __init__(self, provider: Any, choice: ModelChoice):
        self._provider = provider
        self.choice = choice

    def call(
        self,
        messages: Sequence[Mapping[str, str]],
        schema: dict[str, Any] | None = None,
    ) -> ModelCallResult:
        started = time.monotonic()
        diagnostics: list[str] = []
        try:
            value = _structured_once(self._provider, messages, schema)
        except Exception as exc:
            # A PlayMaker adapter may reject malformed structured output before
            # it exposes it.  The harness records that diagnostic and continues
            # toward its Answer call; no provider-error fallback is introduced.
            raise RuntimeError(f"provider call failed: {type(exc).__name__}: {exc}") from exc
        metrics = dict(getattr(value, "metrics", {}) or {})
        if isinstance(value, Mapping):
            raw_metrics = value.get(_RAW_METRICS_KEY)
            if isinstance(raw_metrics, Mapping):
                metrics.update(raw_metrics)
        metrics.setdefault("latency_ms", round((time.monotonic() - started) * 1000, 3))
        text = _as_text(value)
        if not text.strip():
            diagnostics.append("provider returned no non-empty candidate text")
        return ModelCallResult(text=text, metrics=metrics, diagnostics=tuple(diagnostics))
