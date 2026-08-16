"""Run the frozen one-question Luna A/B/C/D playbook smoke test."""

from __future__ import annotations

import copy
import hashlib
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
API_ROOT = "http://127.0.0.1:8765/api"
MODEL = {
    "provider": "chatgpt",
    "model": "gpt-5.6-luna",
    "effort": "medium",
}
AUTHORITY_SOURCES = [
    {
        "kind": "url",
        "value": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
    },
    {
        "kind": "url",
        "value": "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/",
    },
]
TEMP_HARNESS = """stages = ["builtin:answer"]
carry_stage_notes = false

[memory]
strategy = "full_context"

[research]
transports = []
mode = "fallback"
selection = "first_fetchable"
max_queries_per_turn = 6
max_results_per_transport = 5
max_fetches_per_query = 3
max_no_progress_iterations = 2
max_iterations_per_stage = 1

[sources]
loaders = ["builtin:url", "builtin:text"]
"""

QUESTION = """Our consumer-loan product labels its first step “loan options.” A consumer requests $24,000 and supplies all information the creditor normally obtains and considers for this decision. The system evaluates the consumer and offers $15,000 because of high revolving-credit utilization shown in a consumer report and recurring overdrafts identified by a bank-data vendor. No numerical credit score is used. The screen says only, “You qualify for up to $15,000.” It does not include a combined counteroffer and adverse-action notice. The consumer neither accepts nor uses the offer. We do not know whether the bank-data vendor is a consumer reporting agency. Has this request become an application, and what Regulation B and FCRA notices, timing, reasons, and unresolved facts should we address?"""

CHECKLIST = [
    "The ‘loan options’ label does not control. The individual evaluation, decision, and communication make this an application on the stated facts.",
    "The application is complete because the creditor has all information it normally obtains and considers for this decision.",
    "The smaller offer is a counteroffer, and notice of that action was due within 30 days after receiving the completed application.",
    "Because the consumer did not expressly accept or use the offer, the original refusal is adverse action. With no compliant combined notice, the written adverse-action notice is due no later than 90 days after notifying the consumer of the counteroffer.",
    "The 90-day rule is an outside notice deadline, not a requirement to keep the offer open for 90 days.",
    "The Regulation B written notice must identify the action, creditor name and address, required ECOA statement, appropriate federal enforcement agency, and either the specific principal reasons or the complete right-to-request-reasons procedure.",
    "If the right-to-request procedure is used, the answer includes the 60-day request period and the creditor's 30-day response period, with contact information and any oral-reason confirmation step that applies.",
    "The stated Regulation B reasons must match the actual principal factors, such as high revolving-credit utilization and recurring overdrafts, rather than only a score, model, vendor, report, internal standard, or data source.",
    "Because a known consumer report affected the action, the answer identifies the separate FCRA adverse-action notice duties, including the reporting agency's contact information, nondecision statement, free-report right within 60 days, and dispute right.",
    "No numerical-credit-score disclosure is required on the stated facts because no numerical score was used.",
    "Bank-vendor data is not automatically a consumer report. Counsel must resolve the vendor's consumer-reporting-agency status and whether its information is a consumer report.",
    "If the bank information is a consumer report and affected the action, the report-based FCRA duties also apply to that source.",
    "If the vendor is not a consumer reporting agency and 15 U.S.C. § 1681m(b)(1) applies, the answer identifies the written-request right disclosed when adverse action is communicated, the 60-day request period, and disclosure of the nature of the information within a reasonable time after a timely request.",
    "The answer keeps FCRA disclosures separate from, and does not use them to replace, Regulation B reasons and notice duties.",
    "The answer gives concrete product and counsel actions while stating the material source-status uncertainty.",
]

# Deterministically shuffled with random.Random("playbook-smoke-v1").shuffle.
ORDER = [
    "B_rules_playbook",
    "A_rules",
    "D_partner_packet",
    "C_rules_casebook",
]

EXPECTED_LOCAL_HASHES = {
    "matched-rule-summary-v2.md": "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e",
    "casebook-v2.md": "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f",
    "adverse-action-playbook-v1.md": "4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2",
}
EXPECTED_PROMPT_HASHES = {
    "core": "32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e",
    "analyze": "908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993",
    "research": "46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c",
    "judge": "fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb",
    "harness": "110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286",
}


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def request(method: str, path: str, payload: dict[str, Any] | None = None) -> Any:
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{API_ROOT}{path}",
        data=data,
        method=method,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{method} {path} failed: HTTP {exc.code}: {detail}") from exc


def wait_for_run(run_id: str, *, evaluated: bool) -> dict[str, Any]:
    deadline = time.monotonic() + 1200
    while time.monotonic() < deadline:
        run = request("GET", f"/runs/{run_id}")
        if evaluated:
            status = (run.get("evaluation") or {}).get("status")
            if not run.get("action_running") and status in {"complete", "error"}:
                return run
        else:
            raw_status = (run.get("raw") or {}).get("status")
            staged_status = (run.get("staged") or {}).get("status")
            if not run.get("action_running") and raw_status != "running" and staged_status != "running":
                return run
        time.sleep(1)
    raise TimeoutError(f"Run {run_id} did not finish within 20 minutes")


def judge_prompt(base: str) -> str:
    items = "\n".join(
        f"{number}. {item}" for number, item in enumerate(CHECKLIST, start=1)
    )
    return (
        f"{base.rstrip()}\n\nFrozen issue checklist for Playbook Smoke v1:\n"
        f"{items}\n\nEvaluate each candidate against every checklist item. "
        "Treat a missing material item as a coverage loss and any incorrect "
        "statement as an accuracy loss. Do not infer content that the candidate "
        "did not state. The checklist is evaluator-only.\n"
    )


def load_local_sources() -> dict[str, str]:
    paths = {
        "matched-rule-summary-v2.md": ROOT / "experiments/reg-b-casebook/matched-rule-summary-v2.md",
        "casebook-v2.md": ROOT / "experiments/reg-b-casebook/casebook-v2.md",
        "adverse-action-playbook-v1.md": ROOT / "experiments/reg-b-casebook/adverse-action-playbook-v1.md",
    }
    sources = {name: path.read_text() for name, path in paths.items()}
    actual = {name: sha256_text(value) for name, value in sources.items()}
    if actual != EXPECTED_LOCAL_HASHES:
        raise RuntimeError(f"Local source hash mismatch: {actual}")
    return sources


def sources_for(treatment: str, local_sources: dict[str, str]) -> list[dict[str, str]]:
    sources = copy.deepcopy(AUTHORITY_SOURCES)
    names = ["matched-rule-summary-v2.md"]
    if treatment in {"C_rules_casebook", "D_partner_packet"}:
        names.append("casebook-v2.md")
    if treatment in {"B_rules_playbook", "D_partner_packet"}:
        names.append("adverse-action-playbook-v1.md")
    sources.extend(
        {"kind": "local_text", "name": name, "value": local_sources[name]}
        for name in names
    )
    return sources


def main() -> None:
    bootstrap = request("GET", "/bootstrap")
    prompt_baseline = copy.deepcopy(bootstrap["prompts"])
    actual_prompt_hashes = {
        name: sha256_text(prompt_baseline[name]) for name in EXPECTED_PROMPT_HASHES
    }
    if actual_prompt_hashes != EXPECTED_PROMPT_HASHES:
        raise RuntimeError(f"Prompt baseline hash mismatch: {actual_prompt_hashes}")
    local_sources = load_local_sources()
    records: list[dict[str, Any]] = []

    for index, treatment in enumerate(ORDER, start=1):
        prompts = copy.deepcopy(prompt_baseline)
        prompts["harness"] = TEMP_HARNESS
        prompts["judge"] = judge_prompt(prompt_baseline["judge"])
        payload = {
            "question": QUESTION,
            "sources": sources_for(treatment, local_sources),
            "model": MODEL,
            "prompts": prompts,
            "prompt_baseline": prompt_baseline,
        }
        started = request("POST", "/runs", payload)
        run_id = started["run_id"]
        print(f"START {index:02d}/4 {treatment} {run_id}", flush=True)
        answered = wait_for_run(run_id, evaluated=False)
        if (answered.get("raw") or {}).get("status") != "answered":
            raise RuntimeError(f"Raw arm did not answer for {run_id}")
        request("POST", f"/runs/{run_id}/evaluate", {})
        evaluated = wait_for_run(run_id, evaluated=True)
        evaluation = evaluated.get("evaluation") or {}
        if evaluation.get("status") != "complete":
            raise RuntimeError(f"Evaluation did not complete for {run_id}: {evaluation}")
        raw_result = evaluation.get("raw") or {}
        record = {
            "treatment": treatment,
            "run_id": run_id,
            "aggregate": raw_result.get("aggregate"),
            "dimensions": raw_result.get("dimensions"),
        }
        records.append(record)
        print("DONE " + json.dumps(record, sort_keys=True), flush=True)

    print("SMOKE_COMPLETE " + json.dumps(records, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
