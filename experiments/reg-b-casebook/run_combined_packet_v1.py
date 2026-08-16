"""Run one frozen provider lane for the combined Regulation B source packet."""

from __future__ import annotations

import argparse
import copy
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
API_ROOT = "http://127.0.0.1:8765/api"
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

QUESTIONS = {
    "Q1": """Our consumer-loan site calls its first screen a “payment estimate.” A consumer requests a loan amount, connects a payroll account, and supplies everything our system normally uses at this step. The system evaluates the consumer and says, “We cannot approve any loan because your existing monthly obligations are too high for your verified income.” The screen also says that a formal application would be required later. Has this become an application under Regulation B? If so, what notice, reasons, and timing apply?""",
    "Q2": """A consumer completes an application for an $18,000 personal loan. Within 30 days, we offer $11,000 instead. The consumer never clicks our “accept” button, but signs the loan documents and draws $2,000 from the approved line. Our internal system still labels the original $18,000 request “declined.” Must we send an adverse-action notice for the original amount? What timing applies?""",
    "Q3": """A consumer requests a $40,000 home-improvement loan. Within 30 days, we offer $25,000 and send a combined counteroffer and adverse-action notice that contains every item required by § 1002.9(a)(2), including the actual reasons we would not approve $40,000. The offer expires after seven days. The consumer does nothing. Must we keep the offer open for 90 days or send another notice on day 90?""",
    "Q4": """A consumer submits a loan request, but the bank-account connection fails, so we do not receive transaction data that we normally consider. The credit report we did receive shows a recent bankruptcy that independently triggers our automatic-denial rule, and we decide the application without waiting for the bank data. May the notice state “incomplete application” as the reason? What notice options and timing apply?""",
    "Q5": """Our consumer-credit model uses a numerical credit score, bank cash-flow measures, and an automatic rule that declines an applicant after two returned loan payments. An applicant has a low score, weak cash flow, and two returned payments. The automatic rule and insufficient cash flow are the actual principal reasons for the decline. Can our notice list only the four adverse key factors supplied with the credit score? How many Regulation B reasons may we give, and what separate disclosures apply?""",
    "Q6": """We deny a completed consumer-loan application because of delinquent obligations in a credit report and repeated overdrafts identified in categorized transaction data supplied by a bank-analytics vendor. We did not use a numerical credit score. We do not yet know whether the bank-analytics vendor is a consumer reporting agency. What Regulation B and FCRA notices and reasons should we provide, and what fact must counsel resolve?""",
}

CHECKLISTS = {
    "Q1": [
        "The estimate label and formal-application disclaimer do not control.",
        "Evaluating the consumer, making a negative individual decision, and communicating it makes the request an application on these facts.",
        "Because the creditor has everything it normally considers for this decision, notice is due within 30 days after the completed application.",
        "The answer states the written adverse-action notice elements, including the reasons-versus-right-to-request option and its 60/30-day mechanics.",
        "‘Obligations excessive relative to verified income’ can be a specific reason if it was an actual principal factor; generic standards or score language is insufficient.",
        "Product advice does not imply that labels or disclaimers override substance.",
    ],
    "Q2": [
        "The smaller amount is a counteroffer.",
        "Express acceptance or use of the offered credit removes the refusal of the original amount from adverse action under § 1002.2(c)(1)(i).",
        "Signing and drawing funds is use on the stated facts even without clicking the internal acceptance control.",
        "No later adverse-action notice for the original amount is required absent a separate adverse decision.",
        "The creditor still had to notify the applicant of the counteroffer within 30 days after receiving the completed application.",
        "The 90-day unaccepted-counteroffer rule does not apply after acceptance or use, and an internal ‘declined’ label does not change the result.",
    ],
    "Q3": [
        "The smaller offer is a counteroffer and its notification was due within 30 days after the completed application.",
        "A compliant combined counteroffer/adverse-action notice can satisfy the adverse-action duty when the counteroffer is made.",
        "No second adverse-action notice is required when the combined notice already satisfied § 1002.9(a)(2).",
        "The creditor need not keep the offer open for 90 days.",
        "Without a compliant combined notice, the outside deadline would be 90 days after notification of an unaccepted or unused counteroffer.",
        "The answer does not turn the 90-day notice rule into an acceptance period.",
    ],
    "Q4": [
        "The answer distinguishes information truly needed for a decision from information missing when the creditor already has enough to decide.",
        "Because the creditor actually denied on the bankruptcy rule, incompleteness is not the accurate adverse-action reason on these facts.",
        "The notice must give the bankruptcy factor as an actual specific principal reason or provide the right to request the reasons.",
        "The adverse-action notice on an incomplete application is due within 30 days after taking the adverse action under § 1002.9(a)(1)(ii).",
        "If missing applicant-provided information truly prevented a decision, the creditor could instead deny for incompleteness or send a compliant notice of incompleteness identifying what is needed, a reasonable response period, and the no-further-consideration consequence.",
        "The answer notes reasonable diligence when the missing information is normally obtained by the creditor rather than supplied by the applicant.",
    ],
    "Q5": [
        "Regulation B requires the actual principal reasons, including the automatic returned-payment rule and insufficient cash flow if those caused the action.",
        "Credit-score key factors do not substitute for Regulation B reasons.",
        "Regulation B has no fixed four-reason cap; more than four is generally unhelpful, while the FCRA key-factor limit is a separate rule.",
        "Generic score, model, internal-standard, or data-source statements are not sufficient Regulation B reasons.",
        "Because a numerical score was used in the adverse action, the answer identifies the separate score, range, key-factor, date, and source fields.",
        "If adverse action was based in whole or part on a consumer report, the answer also identifies the separate FCRA notice concerning the reporting agency, free-report right, and dispute right.",
        "The Regulation B notice timing and required written contents remain separate from the FCRA disclosures.",
    ],
    "Q6": [
        "Regulation B reasons must identify the actual principal factors, such as delinquent obligations and repeated overdrafts, rather than merely naming the credit report or bank-data source.",
        "The completed-application adverse-action notice is due within 30 days and contains the required § 1002.9(a)(2) elements or right-to-reasons procedure.",
        "Because a consumer report affected the denial, the answer identifies the separate FCRA notice with agency contact information, the agency nondecision statement, free-report right, and dispute right.",
        "No numerical-score disclosure is required on the stated facts because no score was used.",
        "Third-party bank data is not automatically a consumer report. Counsel must determine the vendor and information's FCRA status.",
        "If that bank information is a consumer report and influenced the action, report-based FCRA duties also attach to that source.",
        "If the vendor is not a consumer reporting agency, the answer conditionally identifies § 1681m(b)(1): for qualifying non-CRA third-party information affecting personal, family, or household credit, disclose the right to make a written request when adverse action is communicated and disclose the nature of the information within a reasonable time after a request received within 60 days.",
        "FCRA disclosures and score factors do not replace Regulation B reasons.",
    ],
}

ORDER = [(f"Q{number}", 1, "combined_v2") for number in range(1, 7)]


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


def judge_prompt(base: str, question_id: str) -> str:
    items = "\n".join(
        f"{number}. {item}" for number, item in enumerate(CHECKLISTS[question_id], start=1)
    )
    return (
        f"{base.rstrip()}\n\nFrozen issue checklist for {question_id}:\n{items}\n\n"
        "Evaluate each candidate against every checklist item. Treat a missing "
        "material item as a coverage loss and any incorrect statement as an "
        "accuracy loss. Do not infer content that the candidate did not state.\n"
    )


def combined_sources(casebook: str, rules: str) -> list[dict[str, str]]:
    sources = copy.deepcopy(AUTHORITY_SOURCES)
    sources.extend(
        [
            {
                "kind": "local_text",
                "name": "matched-rule-summary-v2.md",
                "value": rules,
            },
            {
                "kind": "local_text",
                "name": "casebook-v2.md",
                "value": casebook,
            },
        ]
    )
    return sources


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort", required=True)
    parser.add_argument("--label", required=True)
    args = parser.parse_args()

    bootstrap = request("GET", "/bootstrap")
    prompt_baseline = copy.deepcopy(bootstrap["prompts"])
    casebook = (ROOT / "experiments/reg-b-casebook/casebook-v2.md").read_text()
    rules = (ROOT / "experiments/reg-b-casebook/matched-rule-summary-v2.md").read_text()
    records: list[dict[str, Any]] = []

    for index, (question_id, repetition, treatment) in enumerate(ORDER, start=1):
        prompts = copy.deepcopy(prompt_baseline)
        prompts["harness"] = TEMP_HARNESS
        prompts["judge"] = judge_prompt(prompt_baseline["judge"], question_id)
        payload = {
            "question": QUESTIONS[question_id],
            "sources": combined_sources(casebook, rules),
            "model": {
                "provider": args.provider,
                "model": args.model,
                "effort": args.effort,
            },
            "prompts": prompts,
            "prompt_baseline": prompt_baseline,
        }
        started = request("POST", "/runs", payload)
        run_id = started["run_id"]
        print(
            f"START {args.label} {index:02d}/6 {question_id} {treatment} {run_id}",
            flush=True,
        )
        answered = wait_for_run(run_id, evaluated=False)
        if (answered.get("raw") or {}).get("status") != "answered":
            raise RuntimeError(f"Raw arm did not answer for {run_id}")
        request("POST", f"/runs/{run_id}/evaluate", {})
        evaluated = wait_for_run(run_id, evaluated=True)
        evaluation = evaluated.get("evaluation") or {}
        if evaluation.get("status") != "complete":
            raise RuntimeError(f"Evaluation did not complete for {run_id}: {evaluation}")
        record = {
            "label": args.label,
            "question": question_id,
            "repetition": repetition,
            "treatment": treatment,
            "run_id": run_id,
        }
        records.append(record)
        print("DONE " + json.dumps(record, sort_keys=True), flush=True)

    print("LANE_COMPLETE " + json.dumps(records, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
