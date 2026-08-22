#!/usr/bin/env python3
"""Validate question-first, indexed, context-bounded authored legal aids.

This validator checks public-input linkage, mappings, file boundaries, context
budgets, and required reasoning surfaces. It does not decide legal accuracy.
"""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
import re
from pathlib import Path


RULE_SECTIONS = (
    "Applicability",
    "Rule",
    "Branches and exceptions",
    "Required action or content",
    "Uncertainty and source boundary",
    "Authority units",
)
CASEBOOK_SECTIONS = (
    "Question",
    "Partner answer",
    "Controlling facts",
    "Why",
    "Analogous when",
    "Not analogous when",
    "Assumptions and source limits",
    "Authority units",
)
PLAYBOOK_SECTIONS = (
    "Objective",
    "Facts to confirm",
    "Decision process",
    "Source check",
    "Output check",
    "Escalate when",
)
GUIDE_SECTIONS = (
    "Questions",
    "How to load this package",
    "Independent legal paths",
    "Source-limit gate",
    "Final answer assembly",
    "Primary source family",
)
PLACEHOLDERS = (
    "[REPLACE", "[LAW]", "[VERSION]", "[YYYY-MM-DD]", "[EXACT",
    "[ONE-", "[QUESTION-", "[DECISION-", "[STATED-", "[UNKNOWN-",
    "[FACT-", "[HOW-", "[SOURCE-", "[SUPPORTED-", "[MISSING-", "[PRODUCT-",
    "[PUBLIC-", "[SHORT-", "[LEGAL-", "[JURISDICTION]", "TODO", "TBD",
)
HARD_MAXIMUMS = {
    "max_rule_words": 450,
    "max_example_words": 500,
    "max_module_words": 350,
    "max_guide_words": 700,
    "max_packet_words": 4000,
}
RELATION_TYPES = {"defines", "exception_to", "implements", "example_of", "procedure_for"}


def load_json(path: Path, errors: list[str], label: str) -> dict[str, object]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(f"cannot read {label}: {exc}")
        return {}
    if not isinstance(value, dict):
        errors.append(f"{label} must be a JSON object")
        return {}
    return value


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'’-]+\b", text))


def section_body(text: str, heading: str) -> str | None:
    pattern = re.compile(rf"(?m)^## {re.escape(heading)}\s*$")
    match = pattern.search(text)
    if not match:
        return None
    next_heading = re.search(r"(?m)^## ", text[match.end():])
    end = match.end() + next_heading.start() if next_heading else len(text)
    return text[match.end():end].strip()


def list_strings(value: object) -> list[str]:
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, str) and item]


def machine_readable_question_ids(value: str) -> set[str]:
    """Return every non-empty backtick-delimited stable question ID."""
    return {item.strip() for item in re.findall(r"`([^`\n]+)`", value) if item.strip()}


def unresolved_placeholder(text: str) -> str | None:
    folded = text.casefold()
    return next((item for item in PLACEHOLDERS if item.casefold() in folded), None)


def validate_path_plan(
    question: dict[str, object],
    known_regimes: set[str],
    known_authority: set[str],
    errors: list[str],
) -> tuple[dict[str, str], dict[str, set[str]]]:
    """Validate configuration-ready isolated paths and their interaction join."""
    question_id = str(question.get("id") or "<unknown>")
    question_regimes = set(list_strings(question.get("legal_regime_ids")))
    if not question_regimes:
        errors.append(f"coverage-plan question {question_id} lacks legal_regime_ids")
    elif unknown := question_regimes - known_regimes:
        errors.append(
            f"coverage-plan question {question_id} uses unknown legal regimes: {sorted(unknown)}"
        )

    question_rules = set(list_strings(question.get("rule_ids")))
    question_examples = set(list_strings(question.get("casebook_example_ids")))
    question_modules = set(list_strings(question.get("playbook_module_ids")))
    question_packets = set(list_strings(question.get("packet_ids")))
    expected_roles: dict[str, str] = {}
    expected_regimes: dict[str, set[str]] = {}

    paths = question.get("analysis_paths")
    if not isinstance(paths, list) or not paths:
        errors.append(f"coverage-plan question {question_id} lacks analysis_paths")
        paths = []
    path_ids: set[str] = set()
    path_regimes: dict[str, str] = {}
    for path in paths:
        if not isinstance(path, dict):
            errors.append(f"coverage-plan question {question_id} has a non-object analysis path")
            continue
        path_id = path.get("id")
        if not isinstance(path_id, str) or not path_id:
            errors.append(f"coverage-plan question {question_id} has an analysis path without id")
            continue
        if path_id in path_ids:
            errors.append(f"coverage-plan question {question_id} has duplicate path {path_id}")
        path_ids.add(path_id)
        regime_id = path.get("legal_regime_id")
        if regime_id not in question_regimes:
            errors.append(
                f"coverage-plan question {question_id} path {path_id} uses an unassigned regime"
            )
        elif isinstance(regime_id, str):
            path_regimes[path_id] = regime_id
        if not isinstance(path.get("decision"), str) or not str(path["decision"]).strip():
            errors.append(f"coverage-plan question {question_id} path {path_id} lacks decision")
        path_rules = set(list_strings(path.get("rule_ids")))
        path_packets = set(list_strings(path.get("packet_ids")))
        if not path_rules or not path_rules <= question_rules:
            errors.append(
                f"coverage-plan question {question_id} path {path_id} has invalid rule_ids"
            )
        if not path_packets or not path_packets <= question_packets:
            errors.append(
                f"coverage-plan question {question_id} path {path_id} has invalid packet_ids"
            )
        for packet_id in path_packets:
            prior = expected_roles.setdefault(packet_id, "analysis")
            if prior != "analysis":
                errors.append(f"packet {packet_id} is assigned both analysis and interaction roles")
            if isinstance(regime_id, str):
                expected_regimes.setdefault(packet_id, set()).add(regime_id)

    if set(path_regimes.values()) != question_regimes:
        errors.append(
            f"coverage-plan question {question_id} analysis paths must cover every legal regime"
        )

    interactions = question.get("cross_regime_interactions")
    if not isinstance(interactions, list):
        errors.append(
            f"coverage-plan question {question_id} cross_regime_interactions must be a list"
        )
        interactions = []
    if len(question_regimes) > 1 and not interactions:
        errors.append(
            f"coverage-plan question {question_id} requires a cross-regime interaction"
        )
    seen_interactions: set[str] = set()
    for interaction in interactions:
        if not isinstance(interaction, dict):
            errors.append(f"coverage-plan question {question_id} has a non-object interaction")
            continue
        interaction_id = interaction.get("id")
        if not isinstance(interaction_id, str) or not interaction_id:
            errors.append(f"coverage-plan question {question_id} has an interaction without id")
            continue
        if interaction_id in seen_interactions:
            errors.append(
                f"coverage-plan question {question_id} has duplicate interaction {interaction_id}"
            )
        seen_interactions.add(interaction_id)
        linked_paths = set(list_strings(interaction.get("path_ids")))
        if len(linked_paths) < 2 or not linked_paths <= path_ids:
            errors.append(
                f"coverage-plan question {question_id} interaction {interaction_id} has invalid path_ids"
            )
        if not isinstance(interaction.get("relationship"), str) or not str(
            interaction["relationship"]
        ).strip():
            errors.append(
                f"coverage-plan question {question_id} interaction {interaction_id} lacks relationship"
            )
        checks = (
            ("authority_unit_ids", known_authority),
            ("rule_ids", question_rules),
            ("example_ids", question_examples),
            ("playbook_module_ids", question_modules),
            ("packet_ids", question_packets),
        )
        values_by_field: dict[str, set[str]] = {}
        for field, allowed in checks:
            values = set(list_strings(interaction.get(field)))
            values_by_field[field] = values
            if not values or not values <= allowed:
                errors.append(
                    f"coverage-plan question {question_id} interaction {interaction_id} has invalid {field}"
                )
        linked_regimes = {path_regimes[path_id] for path_id in linked_paths if path_id in path_regimes}
        for packet_id in values_by_field["packet_ids"]:
            prior = expected_roles.setdefault(packet_id, "interaction")
            if prior != "interaction":
                errors.append(f"packet {packet_id} is assigned both analysis and interaction roles")
            expected_regimes.setdefault(packet_id, set()).update(linked_regimes)

    return expected_roles, expected_regimes


def load_item_files(
    candidate: Path,
    directory: str,
    prefix: str,
    sections: tuple[str, ...],
    minimum_words: int,
    maximum_words: int,
    known_questions: set[str],
    known_authority: set[str],
    errors: list[str],
) -> tuple[dict[str, str], dict[str, set[str]], dict[str, int]]:
    root = candidate / directory
    if not root.is_dir():
        errors.append(f"missing candidate directory: {directory}/")
        return {}, {}, {}
    texts: dict[str, str] = {}
    questions: dict[str, set[str]] = {}
    counts: dict[str, int] = {}
    for path in sorted(root.glob("*.md")):
        item_id = path.stem
        if not re.fullmatch(rf"{prefix}[A-Za-z0-9_-]*", item_id):
            errors.append(f"invalid {directory} filename: {path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        if not re.search(rf"(?m)^# {re.escape(item_id)}\s+[—-]\s+.+$", text):
            errors.append(f"{directory}/{path.name} lacks matching title ID")
        if placeholder := unresolved_placeholder(text):
            errors.append(f"unresolved placeholder in {directory}/{path.name}: {placeholder}")
        if not re.search(r"(?m)^Reviewed against authority: `\d{4}-\d{2}-\d{2}`\s*$", text):
            errors.append(f"{directory}/{path.name} lacks a review date")
        question_line = re.search(r"(?m)^Questions:\s*(.+)$", text)
        cited_questions = machine_readable_question_ids(question_line.group(1)) if question_line else set()
        if not cited_questions:
            errors.append(f"{directory}/{path.name} lacks machine-readable question IDs")
        elif unknown := cited_questions - known_questions:
            errors.append(f"{directory}/{path.name} uses unknown questions: {sorted(unknown)}")
        for heading in sections:
            body = section_body(text, heading)
            if body is None or not body:
                errors.append(f"{directory}/{path.name} lacks substantive {heading}")
        count = word_count(text)
        if count < minimum_words:
            errors.append(f"{directory}/{path.name} is too shallow: {count} words; minimum {minimum_words}")
        if count > maximum_words:
            errors.append(f"{directory}/{path.name} exceeds context budget: {count} words; maximum {maximum_words}")
        authority_heading = "Source check" if prefix == "P" else "Authority units"
        authority_body = section_body(text, authority_heading) or ""
        cited_authority = set(re.findall(r"`(A[A-Za-z0-9_-]+)`", authority_body))
        if not cited_authority:
            errors.append(f"{directory}/{path.name} lacks machine-readable authority under {authority_heading}")
        elif unknown := cited_authority - known_authority:
            errors.append(f"{directory}/{path.name} cites unknown authority: {sorted(unknown)}")
        if prefix == "C":
            if not re.search(r"(?m)^Label: `(regulatory_example|source_derived_example|synthetic)`\s*$", text):
                errors.append(f"{directory}/{path.name} lacks a valid Label")
            for heading in ("Analogous when", "Not analogous when"):
                body = section_body(text, heading) or ""
                if len(re.findall(r"(?m)^- \S", body)) < 2:
                    errors.append(f"{directory}/{path.name} needs two bullets under {heading}")
        texts[item_id] = text
        questions[item_id] = cited_questions
        counts[f"{directory}/{path.name}"] = count
    if not texts:
        errors.append(f"no {directory} Markdown files found")
    return texts, questions, counts


def validate_input_hash(
    root: Path,
    record: object,
    expected_path: str,
    label: str,
    errors: list[str],
) -> Path | None:
    if not isinstance(record, dict) or record.get("path") != expected_path:
        errors.append(f"coverage plan {label}.path must be {expected_path}")
        return None
    path = root / expected_path
    if not path.is_file():
        errors.append(f"missing frozen public input: {expected_path}")
        return None
    if record.get("sha256") != digest(path):
        errors.append(f"coverage plan {label}.sha256 does not match {expected_path}")
    return path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, required=True)
    args = parser.parse_args()
    root = args.workspace
    candidate = root / "candidate"
    errors: list[str] = []

    required = {
        "guide.md",
        "coverage-plan.json",
        "authority-map.json",
        "packet-index.json",
        "relations.json",
    }
    present = {path.name for path in candidate.glob("*") if path.is_file()}
    errors.extend(f"missing authored-aid artifact: {name}" for name in sorted(required - present))
    if errors:
        return write_report(root, make_report(errors))

    coverage = load_json(candidate / "coverage-plan.json", errors, "coverage plan")
    if placeholder := unresolved_placeholder(json.dumps(coverage)):
        errors.append(f"unresolved placeholder in coverage-plan.json: {placeholder}")
    if coverage.get("schema_version") != 3:
        errors.append("coverage plan schema_version must be 3")
    question_path = validate_input_hash(root, coverage.get("question_set"), "input/questions.json", "question_set", errors)
    brief_path = validate_input_hash(root, coverage.get("build_brief"), "input/build-brief.md", "build_brief", errors)
    if brief_path and (placeholder := unresolved_placeholder(brief_path.read_text(encoding="utf-8"))):
        errors.append(f"unresolved placeholder in input/build-brief.md: {placeholder}")

    question_data = load_json(question_path, errors, "question set") if question_path else {}
    if placeholder := unresolved_placeholder(json.dumps(question_data)):
        errors.append(f"unresolved placeholder in input/questions.json: {placeholder}")
    if question_data.get("schema_version") != 1:
        errors.append("question set schema_version must be 1")
    public_questions = question_data.get("questions")
    if not isinstance(public_questions, list) or not public_questions:
        errors.append("question set requires a non-empty questions list")
        public_questions = []
    known_questions: set[str] = set()
    for question in public_questions:
        if not isinstance(question, dict):
            errors.append("question set contains a non-object question")
            continue
        question_id = question.get("id")
        if not isinstance(question_id, str) or not question_id:
            errors.append("question set contains a question without an id")
            continue
        if question_id in known_questions:
            errors.append(f"duplicate question id: {question_id}")
        known_questions.add(question_id)
        for field in ("question", "decision_requested"):
            if not isinstance(question.get(field), str) or not question[field].strip():
                errors.append(f"question {question_id} lacks {field}")
        if not list_strings(question.get("facts")):
            errors.append(f"question {question_id} lacks stated facts")

    authority = load_json(candidate / "authority-map.json", errors, "authority map")
    authority_units = authority.get("units")
    if not isinstance(authority_units, list) or not authority_units:
        errors.append("authority map requires at least one unit")
        authority_units = []
    authority_ids: set[str] = set()
    authority_words: dict[str, int] = {}
    for unit in authority_units:
        if not isinstance(unit, dict):
            errors.append("authority map contains a non-object unit")
            continue
        unit_id = unit.get("id")
        if not isinstance(unit_id, str) or not unit_id:
            errors.append("authority map contains a unit without an id")
            continue
        if unit_id in authority_ids:
            errors.append(f"duplicate authority unit id: {unit_id}")
        authority_ids.add(unit_id)
        authority_words[unit_id] = word_count(str(unit.get("quote", "")))

    regimes = coverage.get("legal_regimes")
    if not isinstance(regimes, list) or not regimes:
        errors.append("coverage plan requires legal_regimes")
        regimes = []
    legal_regime_ids: set[str] = set()
    for regime in regimes:
        if not isinstance(regime, dict):
            errors.append("legal_regimes contains a non-object record")
            continue
        regime_id = regime.get("id")
        if not isinstance(regime_id, str) or not regime_id:
            errors.append("legal regime lacks id")
            continue
        if regime_id in legal_regime_ids:
            errors.append(f"duplicate legal regime: {regime_id}")
        legal_regime_ids.add(regime_id)
        for field in ("label", "scope"):
            if not isinstance(regime.get(field), str) or not regime[field].strip():
                errors.append(f"legal regime {regime_id} lacks {field}")

    budget = coverage.get("context_budget")
    if not isinstance(budget, dict):
        errors.append("coverage plan requires context_budget")
        budget = {}
    for key, hard_maximum in HARD_MAXIMUMS.items():
        value = budget.get(key)
        if not isinstance(value, int) or value <= 0:
            errors.append(f"context_budget.{key} must be a positive integer")
        elif value > hard_maximum:
            errors.append(f"context_budget.{key} exceeds hard maximum {hard_maximum}")

    guide = (candidate / "guide.md").read_text(encoding="utf-8")
    if placeholder := unresolved_placeholder(guide):
        errors.append(f"unresolved placeholder in guide.md: {placeholder}")
    for heading in GUIDE_SECTIONS:
        body = section_body(guide, heading)
        if body is None or not body:
            errors.append(f"guide.md lacks substantive {heading}")
    guide_words = word_count(guide)
    guide_max = int(budget.get("max_guide_words", HARD_MAXIMUMS["max_guide_words"]))
    if guide_words < 100:
        errors.append(f"guide.md is too shallow: {guide_words} words; minimum 100")
    if guide_words > guide_max:
        errors.append(f"guide.md exceeds context budget: {guide_words} words; maximum {guide_max}")

    rules, rule_questions, file_words = load_item_files(
        candidate, "rules", "R", RULE_SECTIONS, 120,
        int(budget.get("max_rule_words", HARD_MAXIMUMS["max_rule_words"])),
        known_questions, authority_ids, errors,
    )
    examples, example_questions, example_words = load_item_files(
        candidate, "casebook", "C", CASEBOOK_SECTIONS, 180,
        int(budget.get("max_example_words", HARD_MAXIMUMS["max_example_words"])),
        known_questions, authority_ids, errors,
    )
    modules, module_questions, module_words = load_item_files(
        candidate, "playbook", "P", PLAYBOOK_SECTIONS, 100,
        int(budget.get("max_module_words", HARD_MAXIMUMS["max_module_words"])),
        known_questions, authority_ids, errors,
    )
    file_words.update(example_words)
    file_words.update(module_words)

    planned_rules: set[str] = set()
    planned_examples: set[str] = set()
    planned_modules: set[str] = set()
    planned_packets: set[str] = set()
    expected_questions: dict[str, set[str]] = {}
    expected_packet_roles: dict[str, str] = {}
    expected_packet_regimes: dict[str, set[str]] = {}
    coverage_questions = coverage.get("questions")
    if not isinstance(coverage_questions, list) or not coverage_questions:
        errors.append("coverage plan requires a non-empty questions list")
        coverage_questions = []
    covered_question_ids: set[str] = set()
    for question in coverage_questions:
        if not isinstance(question, dict):
            errors.append("coverage plan contains a non-object question")
            continue
        question_id = question.get("id")
        if not isinstance(question_id, str) or not question_id:
            errors.append("coverage-plan question lacks id")
            continue
        if question_id in covered_question_ids:
            errors.append(f"duplicate coverage-plan question: {question_id}")
        covered_question_ids.add(question_id)
        for field in ("material_decisions", "controlling_facts", "resolved_branch_facts"):
            if not list_strings(question.get(field)):
                errors.append(f"coverage-plan question {question_id} lacks {field}")
        remaining_unknowns = question.get("remaining_path_changing_unknowns")
        if not isinstance(remaining_unknowns, list):
            errors.append(
                f"coverage-plan question {question_id} remaining_path_changing_unknowns must be a list"
            )
        elif remaining_unknowns:
            errors.append(
                f"coverage-plan question {question_id} is not ready: "
                f"remaining_path_changing_unknowns must be empty"
            )
        rule_ids = list_strings(question.get("rule_ids"))
        example_ids = list_strings(question.get("casebook_example_ids"))
        module_ids = list_strings(question.get("playbook_module_ids"))
        packet_ids = list_strings(question.get("packet_ids"))
        if not rule_ids:
            errors.append(f"coverage-plan question {question_id} lacks rule IDs")
        if len(set(example_ids)) < 2:
            errors.append(f"coverage-plan question {question_id} requires at least two examples")
        if not module_ids:
            errors.append(f"coverage-plan question {question_id} lacks playbook module IDs")
        if not packet_ids:
            errors.append(f"coverage-plan question {question_id} lacks packet IDs")
        path_roles, path_regimes = validate_path_plan(
            question, legal_regime_ids, authority_ids, errors
        )
        for packet_id, role in path_roles.items():
            prior = expected_packet_roles.setdefault(packet_id, role)
            if prior != role:
                errors.append(f"packet {packet_id} has conflicting planned roles")
        for packet_id, regime_ids in path_regimes.items():
            expected_packet_regimes.setdefault(packet_id, set()).update(regime_ids)
        boundaries = question.get("high_risk_boundaries")
        if not isinstance(boundaries, list) or not boundaries:
            errors.append(f"coverage-plan question {question_id} lacks a matched high-risk boundary")
            boundaries = []
        for boundary in boundaries:
            if not isinstance(boundary, dict):
                errors.append(f"coverage-plan question {question_id} has a non-object boundary")
                continue
            positive = boundary.get("positive_example_id")
            negative = boundary.get("negative_example_id")
            if not boundary.get("id") or not boundary.get("boundary"):
                errors.append(f"coverage-plan question {question_id} has an incomplete boundary")
            if not positive or not negative or positive == negative:
                errors.append(f"coverage-plan question {question_id} boundary must use two different examples")
            if positive not in example_ids or negative not in example_ids:
                errors.append(f"coverage-plan question {question_id} boundary examples must map to that question")
        planned_rules.update(rule_ids)
        planned_examples.update(example_ids)
        planned_modules.update(module_ids)
        planned_packets.update(packet_ids)
        for item_id in rule_ids + example_ids + module_ids:
            expected_questions.setdefault(item_id, set()).add(question_id)
    if covered_question_ids != known_questions:
        errors.append(
            f"coverage-plan question IDs must exactly match input questions; "
            f"missing={sorted(known_questions - covered_question_ids)}, extra={sorted(covered_question_ids - known_questions)}"
        )

    compare_ids(errors, "rules", set(rules), planned_rules)
    compare_ids(errors, "casebook examples", set(examples), planned_examples)
    compare_ids(errors, "playbook modules", set(modules), planned_modules)
    for item_questions in (rule_questions, example_questions, module_questions):
        for item_id, actual in item_questions.items():
            if actual != expected_questions.get(item_id, set()):
                errors.append(
                    f"{item_id} question IDs do not match coverage plan: "
                    f"file={sorted(actual)}, plan={sorted(expected_questions.get(item_id, set()))}"
                )

    branch_rules_by_authority: dict[str, set[str]] = {}
    branch_questions_by_authority: dict[str, set[str]] = {}
    branches = coverage.get("source_branch_inventory")
    if not isinstance(branches, list) or not branches:
        errors.append("coverage plan requires source_branch_inventory")
        branches = []
    seen_branch_ids: set[str] = set()
    for branch in branches:
        if not isinstance(branch, dict):
            errors.append("source branch inventory contains a non-object record")
            continue
        branch_id = branch.get("id")
        if not isinstance(branch_id, str) or not branch_id:
            errors.append("source branch lacks id")
            continue
        if branch_id in seen_branch_ids:
            errors.append(f"duplicate source branch id: {branch_id}")
        seen_branch_ids.add(branch_id)
        for field in ("citation", "branch", "materiality"):
            if not isinstance(branch.get(field), str) or not branch[field].strip():
                errors.append(f"source branch {branch_id} lacks {field}")
        question_ids = set(list_strings(branch.get("question_ids")))
        if not question_ids:
            errors.append(f"source branch {branch_id} lacks question_ids")
        elif unknown := question_ids - known_questions:
            errors.append(f"source branch {branch_id} uses unknown questions: {sorted(unknown)}")
        unit_ids = list_strings(branch.get("authority_unit_ids"))
        rule_ids = list_strings(branch.get("rule_ids"))
        disposition = branch.get("disposition")
        if disposition == "covered":
            if not unit_ids or not rule_ids:
                errors.append(f"covered source branch {branch_id} needs authority_unit_ids and rule_ids")
            if unknown := set(unit_ids) - authority_ids:
                errors.append(f"source branch {branch_id} has unknown authority: {sorted(unknown)}")
            if unknown := set(rule_ids) - set(rules):
                errors.append(f"source branch {branch_id} has unknown rules: {sorted(unknown)}")
            for unit_id in unit_ids:
                branch_rules_by_authority.setdefault(unit_id, set()).update(rule_ids)
                branch_questions_by_authority.setdefault(unit_id, set()).update(question_ids)
        elif disposition == "missing_source":
            if unit_ids or rule_ids:
                errors.append(f"missing-source branch {branch_id} must not cite authority units or rules")
            for field in ("missing_authority", "escalation"):
                if not isinstance(branch.get(field), str) or not branch[field].strip():
                    errors.append(f"missing-source branch {branch_id} lacks {field}")
        elif disposition == "excluded":
            if unit_ids or rule_ids:
                errors.append(f"excluded source branch {branch_id} must not cite authority units or rules")
            if not isinstance(branch.get("reason"), str) or not branch["reason"].strip():
                errors.append(f"excluded source branch {branch_id} lacks reason")
        else:
            errors.append(f"source branch {branch_id} has invalid disposition: {disposition}")

    disposition_rules: dict[str, set[str]] = {}
    disposition_questions: dict[str, set[str]] = {}
    dispositions = coverage.get("authority_dispositions")
    if not isinstance(dispositions, list) or not dispositions:
        errors.append("coverage plan requires authority_dispositions")
        dispositions = []
    for disposition in dispositions:
        if not isinstance(disposition, dict):
            errors.append("authority dispositions contain a non-object record")
            continue
        unit_id = disposition.get("authority_unit_id")
        if not isinstance(unit_id, str) or not unit_id:
            errors.append("authority disposition lacks authority_unit_id")
            continue
        if unit_id in disposition_rules:
            errors.append(f"duplicate authority disposition: {unit_id}")
            continue
        if disposition.get("disposition") != "covered":
            errors.append(f"authority disposition {unit_id} must be covered")
        if not isinstance(disposition.get("reason"), str) or not disposition["reason"].strip():
            errors.append(f"authority disposition {unit_id} lacks reason")
        rule_ids = set(list_strings(disposition.get("rule_ids")))
        question_ids = set(list_strings(disposition.get("question_ids")))
        if not rule_ids:
            errors.append(f"authority disposition {unit_id} lacks rule_ids")
        if not question_ids:
            errors.append(f"authority disposition {unit_id} lacks question_ids")
        if unknown := rule_ids - set(rules):
            errors.append(f"authority disposition {unit_id} has unknown rules: {sorted(unknown)}")
        if unknown := question_ids - known_questions:
            errors.append(f"authority disposition {unit_id} has unknown questions: {sorted(unknown)}")
        disposition_rules[unit_id] = rule_ids
        disposition_questions[unit_id] = question_ids
    compare_ids(errors, "authority dispositions", set(disposition_rules), authority_ids)
    compare_ids(errors, "covered source-branch authority", set(branch_rules_by_authority), authority_ids)
    for unit_id in authority_ids & set(disposition_rules) & set(branch_rules_by_authority):
        if disposition_rules[unit_id] != branch_rules_by_authority[unit_id]:
            errors.append(f"authority unit {unit_id} has inconsistent rule IDs")
        if disposition_questions[unit_id] != branch_questions_by_authority[unit_id]:
            errors.append(f"authority unit {unit_id} has inconsistent question IDs")

    packet_index = load_json(candidate / "packet-index.json", errors, "packet index")
    if placeholder := unresolved_placeholder(json.dumps(packet_index)):
        errors.append(f"unresolved placeholder in packet-index.json: {placeholder}")
    if packet_index.get("schema_version") != 3:
        errors.append("packet-index schema_version must be 3")
    packets = packet_index.get("packets")
    if not isinstance(packets, list) or not packets:
        errors.append("packet index requires packets")
        packets = []
    packet_ids: set[str] = set()
    indexed_files: set[str] = set()
    for packet in packets:
        if not isinstance(packet, dict):
            errors.append("packet index contains a non-object packet")
            continue
        packet_id = packet.get("id")
        if not isinstance(packet_id, str) or not packet_id:
            errors.append("packet lacks id")
            continue
        if packet_id in packet_ids:
            errors.append(f"duplicate packet id: {packet_id}")
        packet_ids.add(packet_id)
        question_ids = set(list_strings(packet.get("question_ids")))
        if not question_ids:
            errors.append(f"packet {packet_id} lacks question_ids")
        elif unknown := question_ids - known_questions:
            errors.append(f"packet {packet_id} uses unknown questions: {sorted(unknown)}")
        packet_regimes = set(list_strings(packet.get("legal_regime_ids")))
        if not packet_regimes:
            errors.append(f"packet {packet_id} lacks legal_regime_ids")
        elif unknown := packet_regimes - legal_regime_ids:
            errors.append(f"packet {packet_id} uses unknown legal regimes: {sorted(unknown)}")
        packet_role = packet.get("packet_role")
        if packet_role not in {"analysis", "interaction"}:
            errors.append(f"packet {packet_id} has invalid packet_role: {packet_role}")
        for field in ("issue_labels", "search_terms", "exclusions"):
            if not list_strings(packet.get(field)):
                errors.append(f"packet {packet_id} lacks {field}")
        for field in ("selection_rationale", "scope"):
            if not isinstance(packet.get(field), str) or not packet[field].strip():
                errors.append(f"packet {packet_id} lacks {field}")
        if packet.get("guide_file") != "guide.md":
            errors.append(f"packet {packet_id} guide_file must be guide.md")
        unit_ids = set(list_strings(packet.get("authority_unit_ids")))
        if not unit_ids:
            errors.append(f"packet {packet_id} lacks authority_unit_ids")
        elif unknown := unit_ids - authority_ids:
            errors.append(f"packet {packet_id} uses unknown authority: {sorted(unknown)}")
        selected_paths: set[str] = set()
        for field, directory, known_items in (
            ("rule_files", "rules", rules),
            ("example_files", "casebook", examples),
            ("playbook_files", "playbook", modules),
        ):
            values = list_strings(packet.get(field))
            if not values:
                errors.append(f"packet {packet_id} lacks {field}")
            for value in values:
                path = Path(value)
                if path.parent.as_posix() != directory or path.suffix != ".md" or path.stem not in known_items:
                    errors.append(f"packet {packet_id} has invalid {field} path: {value}")
                else:
                    selected_paths.add(value)
                    indexed_files.add(value)
        computed_words = guide_words
        computed_words += sum(file_words.get(path, 0) for path in selected_paths)
        computed_words += sum(authority_words.get(unit_id, 0) for unit_id in unit_ids)
        if packet.get("word_count") != computed_words:
            errors.append(
                f"packet {packet_id} word_count mismatch: recorded={packet.get('word_count')}, actual={computed_words}"
            )
        packet_max = int(budget.get("max_packet_words", HARD_MAXIMUMS["max_packet_words"]))
        if computed_words > packet_max:
            errors.append(f"packet {packet_id} exceeds context budget: {computed_words} words; maximum {packet_max}")
        if packet_id in expected_packet_roles and packet_role != expected_packet_roles[packet_id]:
            errors.append(
                f"packet {packet_id} role mismatch: recorded={packet_role}, "
                f"planned={expected_packet_roles[packet_id]}"
            )
        if packet_id in expected_packet_regimes and packet_regimes != expected_packet_regimes[packet_id]:
            errors.append(
                f"packet {packet_id} legal regimes do not match planned paths: "
                f"recorded={sorted(packet_regimes)}, planned={sorted(expected_packet_regimes[packet_id])}"
            )
    compare_ids(errors, "packets", packet_ids, planned_packets)
    all_item_paths = {
        *(f"rules/{item_id}.md" for item_id in rules),
        *(f"casebook/{item_id}.md" for item_id in examples),
        *(f"playbook/{item_id}.md" for item_id in modules),
    }
    if unindexed := all_item_paths - indexed_files:
        errors.append(f"unindexed authored-aid files: {sorted(unindexed)}")

    relations = load_json(candidate / "relations.json", errors, "relations")
    known_nodes = authority_ids | set(rules) | set(examples) | set(modules) | known_questions | packet_ids
    for relation in relations.get("relations", []):
        if not isinstance(relation, dict):
            errors.append("relations contains a non-object record")
            continue
        if relation.get("type") not in RELATION_TYPES:
            errors.append(f"invalid relation type: {relation.get('type')}")
        for field in ("from", "to"):
            if relation.get(field) not in known_nodes:
                errors.append(f"relation uses unknown {field}: {relation.get(field)}")

    return write_report(root, make_report(errors))


def compare_ids(errors: list[str], label: str, found: set[str], planned: set[str]) -> None:
    if missing := planned - found:
        errors.append(f"plan references missing {label}: {sorted(missing)}")
    if unplanned := found - planned:
        errors.append(f"unplanned {label}: {sorted(unplanned)}")


def make_report(errors: list[str]) -> dict[str, object]:
    return {
        "schema_version": 3,
        "valid": not errors,
        "validation_scope": "question hashes, question readiness, question-to-aid mappings, atomic authority dispositions, indexed file paths, required reasoning surfaces, contrasts, and file and packet context budgets only",
        "legal_review_required": True,
        "quality_standard": "question-first Regulation B-level authored-aid method",
        "errors": errors,
    }


def write_report(root: Path, report: dict[str, object]) -> int:
    output = root / "validation" / "authored-aids-validation.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(output)
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
