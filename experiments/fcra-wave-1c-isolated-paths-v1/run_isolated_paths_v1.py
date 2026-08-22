"""Run the frozen combined-VALL control and isolated legal-path treatment."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py"
V3_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v3/run_wave1c_v3.py"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
LANES = ("luna", "gemini")
LABELS = ("Candidate A", "Candidate B")

base_spec = importlib.util.spec_from_file_location("isolated_base", BASE_PATH)
if base_spec is None or base_spec.loader is None:
    raise RuntimeError("cannot load established candidate runner")
base = importlib.util.module_from_spec(base_spec)
base_spec.loader.exec_module(base)

v3_spec = importlib.util.spec_from_file_location("isolated_v3", V3_PATH)
if v3_spec is None or v3_spec.loader is None:
    raise RuntimeError("cannot load established Wave 1C judge runner")
v3 = importlib.util.module_from_spec(v3_spec)
v3_spec.loader.exec_module(v3)

base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v2.json"
base.RUN_ROOT = HERE / "run-v1"
base.QUESTIONS = QUESTIONS
base.LANES = LANES
base.LABELS = LABELS
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"


def load_frozen() -> dict[str, Any]:
    return base.load_frozen()


def read(frozen: Mapping[str, Any], item: Mapping[str, Any]) -> str:
    del frozen
    return base.read_record(item)


def question_block(frozen: Mapping[str, Any], question: str) -> str:
    item = frozen["questions"][question]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def prompt(frozen: Mapping[str, Any], name: str) -> str:
    return read(frozen, frozen["prompts"][name]).rstrip()


def packet(frozen: Mapping[str, Any], question: str, kind: str, path_id: str | None = None) -> str:
    item = frozen["packets"]["questions"][question]
    record = item[kind] if path_id is None else item[kind][path_id]
    return read(frozen, record).rstrip()


def messages(core: str, user: str) -> list[dict[str, str]]:
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def draft_messages(frozen: Mapping[str, Any], question: str) -> list[dict[str, str]]:
    user = f"{prompt(frozen, 'draft')}\n\n{question_block(frozen, question)}\n\nReturn the complete draft in `answer`."
    return messages(prompt(frozen, "core"), user)


def control_verifier_messages(frozen: Mapping[str, Any], question: str, draft: str) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'control_verifier')}

{question_block(frozen, question)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

COMBINED VALL PACKET
{packet(frozen, question, 'control')}

Return the complete issue ledger in `answer`."""
    return messages(prompt(frozen, "core"), user)


def control_revision_messages(frozen: Mapping[str, Any], question: str, draft: str, ledger: str) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'control_revision')}

{question_block(frozen, question)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT VERIFIER LEDGER
{ledger}

COMBINED VALL PACKET
{packet(frozen, question, 'control')}

Return the complete final answer in `answer`."""
    return messages(prompt(frozen, "core"), user)


def path_analysis_messages(frozen: Mapping[str, Any], question: str, path_id: str, draft: str) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'path_analysis')}

ASSIGNED LEGAL REGIME
{path_id}

{question_block(frozen, question)}

SHARED SOURCE-FREE DRAFT
Use this draft only to preserve facts and identify claims that belong to the assigned regime. Do not adopt its legal conclusions.
{draft}

ASSIGNED PATH PACKET
{packet(frozen, question, 'paths', path_id)}

Return the complete path block in `answer`."""
    return messages(prompt(frozen, "core"), user)


def path_verification_messages(frozen: Mapping[str, Any], question: str, path_id: str, analysis: str) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'path_verification')}

ASSIGNED LEGAL REGIME
{path_id}

{question_block(frozen, question)}

EXACT PATH ANALYSIS
{analysis}

SAME-PATH PACKET
{packet(frozen, question, 'paths', path_id)}

Return the complete corrected path block in `answer`."""
    return messages(prompt(frozen, "core"), user)


def render_blocks(blocks: Mapping[str, str]) -> str:
    return "\n\n".join(f"VERIFIED PATH: {name}\n{value}" for name, value in blocks.items())


def integration_messages(frozen: Mapping[str, Any], question: str, blocks: Mapping[str, str]) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'integration')}

{question_block(frozen, question)}

VERIFIED LEGAL-PATH BLOCKS
{render_blocks(blocks)}

INTERACTION PACKET
{packet(frozen, question, 'interaction')}

Return the complete integrated answer in `answer`."""
    return messages(prompt(frozen, "core"), user)


def audit_messages(frozen: Mapping[str, Any], question: str, blocks: Mapping[str, str], integrated: str) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'final_audit')}

{question_block(frozen, question)}

VERIFIED LEGAL-PATH BLOCKS
{render_blocks(blocks)}

EXACT INTEGRATED ANSWER
{integrated}

INTERACTION PACKET
{packet(frozen, question, 'interaction')}

Return the correction ledger in `answer`."""
    return messages(prompt(frozen, "core"), user)


def final_messages(frozen: Mapping[str, Any], question: str, blocks: Mapping[str, str], integrated: str, audit: str) -> list[dict[str, str]]:
    user = f"""{prompt(frozen, 'final_revision')}

{question_block(frozen, question)}

VERIFIED LEGAL-PATH BLOCKS
{render_blocks(blocks)}

EXACT INTEGRATED ANSWER
{integrated}

EXACT AUDIT LEDGER
{audit}

INTERACTION PACKET
{packet(frozen, question, 'interaction')}

Return the complete final answer in `answer`."""
    return messages(prompt(frozen, "core"), user)


def call(model: Any, frozen: Mapping[str, Any], lane: str, question: str, dose: str | None, arm: str | None, stage: str, payload: list[dict[str, str]], relative: Path, prior: dict[str, dict[str, Any]], recovery: bool) -> dict[str, Any]:
    return base.candidate_call(model=model, frozen=frozen, lane=lane, question=question, dose=dose, arm=arm, stage=stage, messages=payload, path=relative, prior=prior, recovery=recovery)


def run_candidates(frozen: Mapping[str, Any], lane: str, recovery: bool = False) -> None:
    manifest_path = HERE / f"candidate-manifest-{lane}-v1.jsonl"
    prior = base.latest(manifest_path)
    model = base.build_model_client(base.ModelChoice(**frozen["models"][lane]))
    for question in QUESTIONS:
        draft_record = call(model, frozen, lane, question, None, None, "draft", draft_messages(frozen, question), Path("draft"), prior, recovery)
        if draft_record.get("status") != "answered":
            continue
        draft = base.answer_from(draft_record)

        control_ledger_record = call(model, frozen, lane, question, "control", "combined_vall", "verifier", control_verifier_messages(frozen, question, draft), Path("control/verifier"), prior, recovery)
        if control_ledger_record.get("status") == "answered":
            ledger = base.answer_from(control_ledger_record)
            call(model, frozen, lane, question, "control", "combined_vall", "revision", control_revision_messages(frozen, question, draft, ledger), Path("control/revision"), prior, recovery)

        verified: dict[str, str] = {}
        for path_id in frozen["packets"]["questions"][question]["paths"]:
            analysis_record = call(model, frozen, lane, question, "treatment", path_id, "analysis", path_analysis_messages(frozen, question, path_id, draft), Path("treatment") / path_id / "analysis", prior, recovery)
            if analysis_record.get("status") != "answered":
                continue
            analysis = base.answer_from(analysis_record)
            verification_record = call(model, frozen, lane, question, "treatment", path_id, "verification", path_verification_messages(frozen, question, path_id, analysis), Path("treatment") / path_id / "verification", prior, recovery)
            if verification_record.get("status") == "answered":
                verified[path_id] = base.answer_from(verification_record)
        expected_paths = set(frozen["packets"]["questions"][question]["paths"])
        if set(verified) != expected_paths:
            continue
        integration_record = call(model, frozen, lane, question, "treatment", "integration", "integration", integration_messages(frozen, question, verified), Path("treatment/integration"), prior, recovery)
        if integration_record.get("status") != "answered":
            continue
        integrated = base.answer_from(integration_record)
        audit_record = call(model, frozen, lane, question, "treatment", "integration", "audit", audit_messages(frozen, question, verified, integrated), Path("treatment/audit"), prior, recovery)
        if audit_record.get("status") != "answered":
            continue
        audit = base.answer_from(audit_record)
        call(model, frozen, lane, question, "treatment", "integration", "revision", final_messages(frozen, question, verified, integrated, audit), Path("treatment/revision"), prior, recovery)


def final_answers(frozen: Mapping[str, Any], lane: str, question: str) -> dict[str, str]:
    records = base.latest(HERE / f"candidate-manifest-{lane}-v1.jsonl")
    keys = {
        "combined_vall": f"{lane}:{question}:control:combined_vall:revision",
        "isolated_paths": f"{lane}:{question}:treatment:integration:revision",
    }
    answers = {}
    for condition, key in keys.items():
        record = records.get(key)
        if not record or record.get("status") != "answered":
            return {}
        answers[condition] = base.answer_from(record)
    return answers


def judge_prompt(frozen: Mapping[str, Any], question: str, mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    required = "\n".join(f"{index}. {value}" for index, value in enumerate(frozen["checklists"][question], 1))
    guards = "\n".join(f"{index}. {value}" for index, value in enumerate(frozen["critical_guards"][question], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[condition]}" for label, condition in mapping.items())
    authority = read(frozen, frozen["judge_packets"][question]).rstrip()
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, arm, or experiment identity. Use only the fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

Set `question_id` to `{question}`. For each candidate, return every required item and critical guard exactly once and in index order. Use correct, partial, incorrect, or not_addressed for items and passed or breached for guards. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the better candidate or tie and rank both labels.

{question_block(frozen, question)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{authority}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def run_judges(frozen: Mapping[str, Any], lane: str, recovery: bool = False) -> None:
    manifest_path = HERE / f"judge-manifest-{lane}-v1.jsonl"
    prior = base.latest(manifest_path)
    for question in QUESTIONS:
        key = f"{lane}:{question}:judge"
        old = prior.get(key)
        if old and old.get("status") == "complete":
            print(f"SKIP {key}", flush=True)
            continue
        if old and old.get("status") == "technical_exhausted" and not recovery:
            continue
        answers = final_answers(frozen, lane, question)
        if not answers:
            print(f"NO_JUDGE {key}; missing final answer", flush=True)
            continue
        mapping = frozen["schedule"][f"{lane}:{question}"]["label_map"]
        value = judge_prompt(frozen, question, mapping, answers)
        start_attempt = int(old.get("attempt", 0)) + 1 if old else 1
        maximum = start_attempt if recovery else 3
        for attempt in range(start_attempt, maximum + 1):
            artifact_dir = HERE / "run-v1" / lane / question / "judge" / f"attempt-{attempt}"
            artifact_dir.mkdir(parents=True, exist_ok=False)
            schema_path = artifact_dir / "schema.json"
            output_path = artifact_dir / "output.json"
            schema_path.write_text(json.dumps(v3.judge_schema(), indent=2) + "\n", encoding="utf-8")
            (artifact_dir / "input.txt").write_text(value, encoding="utf-8")
            started = {"cell_key": key, "status": "started", "lane": lane, "question": question, "attempt": attempt, "mapping": mapping, "answer_sha256": {condition: base.text_digest(answer) for condition, answer in answers.items()}, "prompt_sha256": base.text_digest(value)}
            base.append(manifest_path, started)
            with tempfile.TemporaryDirectory(prefix="altbench-isolated-judge-") as temporary:
                command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
                began = time.monotonic()
                completed = subprocess.run(command, input=value, text=True, capture_output=True, cwd=temporary)
            (artifact_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
            (artifact_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
            try:
                if completed.returncode != 0 or not output_path.exists():
                    raise RuntimeError(f"Sol returned {completed.returncode}")
                normalized = v3.normalize_judgment(json.loads(output_path.read_text(encoding="utf-8")), mapping)
                record = {**started, "status": "complete", **normalized, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
            except Exception as exc:
                record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}", "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact_dir.relative_to(ROOT))}
            base.append(manifest_path, record)
            prior[key] = record
            print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
            if record["status"] == "complete":
                break
            if attempt < maximum:
                time.sleep(2 ** min(attempt, 3))
        if prior[key]["status"] != "complete":
            exhausted = {**prior[key], "status": "technical_exhausted"}
            base.append(manifest_path, exhausted)
            prior[key] = exhausted


def preflight(frozen: Mapping[str, Any], lane: str) -> None:
    expected = {"luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}, "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"}}
    if frozen["models"][lane] != expected[lane]:
        raise RuntimeError(f"unexpected model: {lane}")
    for question in QUESTIONS:
        cell = frozen["schedule"][f"{lane}:{question}"]
        if set(cell["label_map"].values()) != set(frozen["conditions"]):
            raise RuntimeError(f"bad blind map: {lane}:{question}")
        paths = frozen["packets"]["questions"][question]["paths"]
        if set(paths) not in ({"regulation_b", "fcra"}, {"regulation_b", "fcra", "regulation_v"}):
            raise RuntimeError(f"bad legal paths: {question}")
    print(json.dumps({"status": "PASS", "lane": lane, "candidate_calls": 34, "judge_calls": 3, "paths": 8}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all", "recover-candidates", "recover-judge"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    if args.phase == "check":
        preflight(frozen, args.lane)
        return
    base.load_playmaker_provider_env()
    if args.phase in ("candidates", "all"):
        run_candidates(frozen, args.lane)
    if args.phase in ("judge", "all"):
        run_judges(frozen, args.lane)
    if args.phase == "recover-candidates":
        run_candidates(frozen, args.lane, recovery=True)
    if args.phase == "recover-judge":
        run_judges(frozen, args.lane, recovery=True)


if __name__ == "__main__":
    main()
