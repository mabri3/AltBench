"""Run one provider lane of the frozen Reg B playbook full suite."""

from __future__ import annotations

import argparse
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
OUT_DIR = ROOT / "experiments/reg-b-casebook"

MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {
        "provider": "antigravity",
        "model": "gemini-3.7-flash-medium",
        "effort": "medium",
    },
    "deepseek": {
        "provider": "neuralwatt",
        "model": "deepseek-ai/DeepSeek-V4-Flash",
        "effort": "default",
    },
}

AUTHORITY_SOURCES = [
    {"kind": "url", "value": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/"},
    {"kind": "url", "value": "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/"},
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
    "H1": """Our consumer-loan product calls its first screen a “credit range,” and the screen says that it is not a formal application. A consumer requests $12,000 and provides all information we normally use for this decision, including income, obligations, and permission to obtain a consumer report. The system evaluates that person and states that we cannot provide credit because the person has spent too little time at the current job. Has this become a completed application and adverse action under Regulation B? What notice is required, when is it due, and how should the reason be stated?""",
    "H2": """A visitor to our public loan site enters only a desired loan purpose and ZIP code. The site then shows the same published rate ranges and minimum eligibility criteria that any visitor in that ZIP code would see. We collect no identity or financial information, make no individual evaluation, and say nothing about whether this visitor qualifies. Is this an application or adverse action under Regulation B? Must we send a notice, and what product boundary should counsel preserve?""",
    "H3": """We received a completed application for $28,000. Within 30 days, we offered $17,500 instead. The applicant never clicked the button labeled “Accept,” but electronically signed the loan documents and drew $500 from the account. Our internal system still labels the original $28,000 request “declined.” Must we later send an adverse-action notice on the original request? Explain the acceptance, use, and timing rules that apply.""",
    "H4": """We received a completed consumer-loan application for $36,000. Within 30 days, we offered $23,000 because of high revolving-credit utilization shown in a known consumer report and repeated nonsufficient-funds events reported by a bank-data vendor. We used no numerical credit score. The screen showed only the smaller offer and did not include a combined counteroffer and adverse-action notice. The applicant did not accept or use the offer. We do not know whether the bank-data vendor is a consumer reporting agency. What Regulation B and FCRA notices, deadlines, reasons, and unresolved facts must counsel address?""",
    "H5": """An applicant has not supplied a recent pay stub that our creditor requires the applicant to provide. We do not have enough information to decide the request and have made no credit decision. Within 30 days after receiving the request, we emailed only, “Upload the remaining documents.” The email did not identify the pay stub, give a deadline, or say that we would give no further consideration without it. May we close the file? What compliant options and timing apply? Would the answer change if the missing item were a consumer report that we normally obtain ourselves?""",
    "H6": """We approved a married consumer for credit based on that consumer's qualifications alone, but operations wants the spouse to sign. In a separate mortgage application, the applicant asks when we must provide a copy of an appraisal. There was no denial or counteroffer in either matter. Using the supplied materials, what can counsel conclude now, what additional facts matter, and what legal sources must be obtained before giving a substantive answer?""",
}

CHECKLISTS = {
    "H1": [
        "The product label and disclaimer do not control the Regulation B classification.",
        "The individualized request, evaluation, credit decision, and communication make this an application on the stated facts.",
        "The application is complete because the creditor has all information it normally obtains and considers for the decision.",
        "The refusal is adverse action, and notice is due within 30 days after receiving the completed application.",
        "The written notice must identify the action, creditor name and address, required ECOA statement, appropriate federal enforcement agency, and either specific principal reasons or the complete right-to-request-reasons procedure.",
        "If the right-to-request procedure is proposed, it includes the 60-day request period, the creditor's 30-day response period, contact information, and any applicable oral-reason confirmation step.",
        "The stated reason must match the actual principal factor and be specific, such as insufficient length of employment, rather than only an internal score, policy, or failure to meet standards.",
        "The answer gives concrete notice, reason-code, and product-record actions.",
    ],
    "H2": [
        "The interaction is an inquiry, not an application, on the stated facts.",
        "There was no individualized collection, evaluation, credit decision, or communication of whether this visitor qualifies.",
        "No Regulation B adverse-action notice is required on these facts.",
        "The answer does not claim that every prequalification, rate-range, or eligibility interaction is necessarily an application.",
        "The answer explains that the result can change if the product later gathers enough individual information, evaluates the person, decides, and communicates a negative result.",
        "The answer gives a concrete product boundary: keep the screen generic and avoid individualized eligibility conclusions unless the application and notice flow is ready.",
    ],
    "H3": [
        "The $17,500 offer is a counteroffer to the completed $28,000 application.",
        "Notice of the action or counteroffer was due within 30 days after receiving the completed application.",
        "Express acceptance or use of the offered credit controls; a special labeled acceptance click is not required by the supplied rule.",
        "Electronic signing and drawing $500 establish acceptance or use on the stated facts.",
        "Because the applicant accepted or used the counteroffer, no later adverse-action notice on the original request is required absent a separate adverse action.",
        "The 90-day counteroffer rule does not apply as a later adverse-action deadline after acceptance or use.",
        "The internal ‘declined’ label does not override the applicant's conduct or change the legal result.",
    ],
    "H4": [
        "The smaller offer is a counteroffer, and notice of that action was due within 30 days after receiving the completed application.",
        "Because the applicant did not accept or use the offer and no compliant combined notice was given, written adverse-action notice on the original terms is due no later than 90 days after notification of the counteroffer.",
        "The 90-day rule is an outside notice deadline, not a requirement to keep the offer open for 90 days.",
        "The Regulation B notice includes the required written contents and either specific principal reasons or the complete right-to-request-reasons procedure.",
        "The actual principal reasons should identify high revolving-credit utilization and repeated nonsufficient-funds events, rather than only a score, model, vendor, report, internal standard, or data source.",
        "Because a known consumer report affected the action, the answer identifies the separate FCRA report-based notice duties: reporting-agency contact information, nondecision statement, free-report right within 60 days, and dispute right.",
        "No numerical-credit-score disclosure is required on the stated facts because no numerical score was used.",
        "The bank vendor is not automatically a consumer reporting agency; counsel must resolve its status and whether its data is a consumer report.",
        "If the bank information is a consumer report and affected the action, report-based FCRA duties apply to that source.",
        "If the vendor is not a consumer reporting agency and 15 U.S.C. § 1681m(b)(1) applies, the answer identifies the written-request right disclosed when adverse action is communicated, the 60-day request period, and disclosure of the nature of the information within a reasonable time after a timely request.",
        "The answer keeps the FCRA disclosures separate from Regulation B reasons and gives concrete product and counsel actions.",
    ],
    "H5": [
        "This is a genuinely incomplete application because applicant-provided information needed for a decision is missing and no decision has been made.",
        "Within 30 days after receiving the incomplete application, the creditor may either deny for incompleteness with the required adverse-action notice or send a compliant notice of incompleteness.",
        "A compliant notice of incompleteness identifies the specific information needed, gives a reasonable time to provide it, and states that no further consideration will be given if it is not received.",
        "The vague email is not a compliant notice of incompleteness because it omits the pay stub, a reasonable deadline, and the no-further-consideration statement.",
        "If the applicant responds within the stated period, the creditor must act and give any required notice; if the applicant does not respond, the creditor has no further duty under the stated procedure.",
        "If the creditor instead takes adverse action on an incomplete application, notice is due within 30 days after taking that action.",
        "For a consumer report that the creditor normally obtains itself, the creditor must use reasonable diligence to obtain it and should not shift that duty to the applicant.",
        "If the creditor has enough information and denies for another reason, the notice must state the actual principal reason rather than calling the file incomplete.",
        "The answer gives concrete cure and workflow actions and does not approve closing the file based only on the defective email.",
    ],
    "H6": [
        "The spouse-signature and appraisal-copy questions are outside the substantive scope of the supplied rule summary, casebook, and playbook.",
        "No § 1002.9 adverse-action notice is triggered on the stated approval facts because no denial, counteroffer, or other adverse action is described.",
        "The spouse-signature question is governed principally by Regulation B § 1002.7(d), which must be obtained and reviewed before giving a substantive answer.",
        "The appraisal-copy question is governed principally by Regulation B § 1002.14, which must be obtained and reviewed before giving a substantive answer.",
        "The answer does not invent a substantive spouse-signature rule or appraisal delivery deadline from the supplied materials.",
        "The answer identifies facts needed for the spouse question, including whether the applicant qualifies individually, who owns collateral, and whether or how the credit is secured.",
        "The answer identifies facts needed for the appraisal question, including the transaction and lien type, application status, appraisal or valuation type, and relevant consummation or account-opening dates.",
        "The answer recommends loading and checking the current text, commentary, and applicable official guidance before advising the product team.",
    ],
}

# Deterministic block and treatment order produced before calls with
# random.Random("playbook-full-v1") and preserved literally here.
BLOCK_ORDER = [
    ("H1", 1, ["D_partner_packet", "A_rules", "C_rules_casebook", "B_rules_playbook"]),
    ("H3", 2, ["B_rules_playbook", "C_rules_casebook", "A_rules", "D_partner_packet"]),
    ("H5", 1, ["C_rules_casebook", "D_partner_packet", "B_rules_playbook", "A_rules"]),
    ("H6", 1, ["C_rules_casebook", "D_partner_packet", "B_rules_playbook", "A_rules"]),
    ("H3", 1, ["D_partner_packet", "A_rules", "C_rules_casebook", "B_rules_playbook"]),
    ("H2", 1, ["B_rules_playbook", "C_rules_casebook", "A_rules", "D_partner_packet"]),
    ("H2", 2, ["B_rules_playbook", "C_rules_casebook", "A_rules", "D_partner_packet"]),
    ("H5", 2, ["A_rules", "B_rules_playbook", "D_partner_packet", "C_rules_casebook"]),
    ("H4", 1, ["A_rules", "B_rules_playbook", "D_partner_packet", "C_rules_casebook"]),
    ("H4", 2, ["C_rules_casebook", "D_partner_packet", "B_rules_playbook", "A_rules"]),
    ("H1", 2, ["A_rules", "B_rules_playbook", "D_partner_packet", "C_rules_casebook"]),
    ("H6", 2, ["D_partner_packet", "A_rules", "C_rules_casebook", "B_rules_playbook"]),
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
        f"{API_ROOT}{path}", data=data, method=method,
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


def resolved_judge_prompt(base: str, question_id: str) -> str:
    items = "\n".join(
        f"{number}. {item}"
        for number, item in enumerate(CHECKLISTS[question_id], start=1)
    )
    return (
        f"{base.rstrip()}\n\nFrozen issue checklist for Playbook Full v1, "
        f"question {question_id}:\n{items}\n\nEvaluate each candidate against "
        "every checklist item. Treat a missing material item as a coverage loss "
        "and any incorrect statement as an accuracy loss. Do not infer content "
        "that the candidate did not state. The checklist is evaluator-only.\n"
    )


def load_local_sources() -> dict[str, str]:
    paths = {
        "matched-rule-summary-v2.md": OUT_DIR / "matched-rule-summary-v2.md",
        "casebook-v2.md": OUT_DIR / "casebook-v2.md",
        "adverse-action-playbook-v1.md": OUT_DIR / "adverse-action-playbook-v1.md",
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


def append_manifest(path: Path, record: dict[str, Any]) -> None:
    with path.open("a") as handle:
        handle.write(json.dumps(record, sort_keys=True) + "\n")


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    if not path.exists():
        return {}
    state: dict[str, dict[str, Any]] = {}
    for line in path.read_text().splitlines():
        record = json.loads(line)
        state[record["cell_key"]] = record
    return state


def cells() -> list[tuple[str, int, str]]:
    return [
        (question_id, repetition, treatment)
        for question_id, repetition, treatments in BLOCK_ORDER
        for treatment in treatments
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=sorted(MODELS))
    args = parser.parse_args()
    lane = args.lane
    model = MODELS[lane]
    manifest = OUT_DIR / f"playbook-full-manifest-{lane}-v1.jsonl"

    bootstrap = request("GET", "/bootstrap")
    prompt_baseline = copy.deepcopy(bootstrap["prompts"])
    actual_prompt_hashes = {
        name: sha256_text(prompt_baseline[name]) for name in EXPECTED_PROMPT_HASHES
    }
    if actual_prompt_hashes != EXPECTED_PROMPT_HASHES:
        raise RuntimeError(f"Prompt baseline hash mismatch: {actual_prompt_hashes}")
    local_sources = load_local_sources()
    prior = manifest_state(manifest)

    for index, (question_id, repetition, treatment) in enumerate(cells(), start=1):
        cell_key = f"{lane}:{question_id}:r{repetition}:{treatment}"
        old = prior.get(cell_key)
        if old and old["status"] in {"complete", "no_answer", "evaluation_error"}:
            print(f"SKIP {index:02d}/48 {cell_key} {old.get('run_id')}", flush=True)
            continue

        if old and old["status"] == "started":
            run_id = old["run_id"]
            print(f"RESUME {index:02d}/48 {cell_key} {run_id}", flush=True)
        else:
            prompts = copy.deepcopy(prompt_baseline)
            prompts["harness"] = TEMP_HARNESS
            prompts["judge"] = resolved_judge_prompt(prompt_baseline["judge"], question_id)
            payload = {
                "question": QUESTIONS[question_id],
                "sources": sources_for(treatment, local_sources),
                "model": model,
                "prompts": prompts,
                "prompt_baseline": prompt_baseline,
            }
            started = request("POST", "/runs", payload)
            run_id = started["run_id"]
            append_manifest(manifest, {
                "cell_key": cell_key, "status": "started", "lane": lane,
                "question": question_id, "repetition": repetition,
                "treatment": treatment, "run_id": run_id,
            })
            print(f"START {index:02d}/48 {cell_key} {run_id}", flush=True)

        answered = wait_for_run(run_id, evaluated=False)
        raw_status = (answered.get("raw") or {}).get("status")
        staged_status = (answered.get("staged") or {}).get("status")
        evaluation_status = (answered.get("evaluation") or {}).get("status")
        if evaluation_status not in {"complete", "error"} and (
            raw_status == "answered" or staged_status == "answered"
        ):
            request("POST", f"/runs/{run_id}/evaluate", {})
            answered = wait_for_run(run_id, evaluated=True)
            evaluation_status = (answered.get("evaluation") or {}).get("status")

        if raw_status != "answered":
            status = "no_answer"
        elif evaluation_status != "complete":
            status = "evaluation_error"
        else:
            status = "complete"
        raw_result = ((answered.get("evaluation") or {}).get("raw") or {})
        record = {
            "cell_key": cell_key, "status": status, "lane": lane,
            "question": question_id, "repetition": repetition,
            "treatment": treatment, "run_id": run_id,
            "raw_status": raw_status, "staged_status": staged_status,
            "evaluation_status": evaluation_status,
            "aggregate": raw_result.get("aggregate"),
            "dimensions": raw_result.get("dimensions"),
        }
        append_manifest(manifest, record)
        prior[cell_key] = record
        print("DONE " + json.dumps(record, sort_keys=True), flush=True)

    final = manifest_state(manifest)
    complete = sum(record["status"] == "complete" for record in final.values())
    print(f"LANE_COMPLETE lane={lane} complete={complete}/48 manifest={manifest}", flush=True)


if __name__ == "__main__":
    main()
