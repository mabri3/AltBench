# Qwen-Only Experiment Record — Structure and Format Probe v2

Status: complete; neither treatment advances

Date: `2026-08-16`

## Purpose

This document is the Qwen-only control record. Do not add worksheet-test,
Luna, Gemini, DeepSeek, Workspace, routing, research, or application-change
work to this document.

Test whether reasoning-enabled `neuralwatt / qwen3.6-35b / default` uses the
same Regulation B playbook better with stable semantic fields, and whether
shallow XML adds value after the fields are fixed.

## Version 1

Version 1 is complete but unscorable. It completed five Raw answers and five
paired Sol evaluations. Cell 6 timed out. Cells 7 through 18 had NeuralWatt
name-resolution failures. Twelve later snapshots also failed to load the two
frozen CFPB URL sources.

Preserve all version 1 artifacts. Do not retry, replace, exclude, or pool a
version 1 cell with version 2.

## Version 2 authorization

The user authorized a clean restart. Version 2 permits exactly:

- 18 new Qwen candidate cells.
- 18 paired `chatgpt / gpt-5.6-sol / medium` evaluations.
- The same H2, H5, and H6 questions, two repetitions, treatments, order,
  sources, prompts, temporary Harness, checklists, contrasts, and gates as
  version 1.

It does not permit another candidate model, retries, application changes,
commits, pushes, or deployment.

## Runtime isolation

Qwen version 2 has separate protocol, progress, runner, manifest, log,
analyzer, analysis, and result files. It still uses the same local AltBench
process and external NeuralWatt and Sol services. Therefore, do not overlap
its paid calls with another repository experiment that uses those services.

Immediately before paid calls, verify:

1. No worksheet runner is active.
2. The live provider catalog contains exact `qwen3.6-35b / default`.
3. AltBench's direct source loader retrieves both CFPB pages with the frozen
   authority hashes.
4. All local source, prompt, judge-prompt, Harness, order, and cell-count
   checks pass.

## Qwen-only artifacts

- Protocol: `qwen-format-probe-test-v2.md`.
- Progress: `qwen-format-probe-rerun-v2.progress.md`.
- Source validator: `validate_qwen_format_sources_v1.py`.
- Current playbook: `adverse-action-playbook-v2.md`.
- Schema Markdown: `adverse-action-playbook-schema-md-v1.md`.
- Schema XML: `adverse-action-playbook-schema-xml-v1.md`.
- Runner: `run_qwen_format_probe_v2.py`.
- Manifest: `qwen-format-probe-manifest-v2.jsonl`.
- Log: `qwen-format-probe-v2.log`.
- Analyzer: `analyze_qwen_format_probe_v2.py`.
- Analysis: `qwen-format-probe-analysis-v2.json`.
- Result: `qwen-format-probe-results-v2.md`.

## Version 2 result

The clean run completed all 18 Qwen candidate cells and all 18 paired Sol
evaluations. No retry, replacement, exclusion, or version 1 pooling occurred.

Schema Markdown improved the mean aggregate score by `+3.35` and accuracy by
`+6.83` against current Markdown. It did not advance. Coverage improved only
`+1.83`, below the frozen `+2.00` floor. Both schema-Markdown H6 answers failed
the strict gates, and both H5 answers repeated the same material
consumer-report overstatement.

Shallow XML reduced aggregate by `-3.79`, accuracy by `-6.17`, and coverage by
`-2.83` against schema Markdown. It does not advance.

No treatment produced a strong Qwen viability signal. See
`qwen-format-probe-results-v2.md` for the full score tables, manual review,
resource results, and run ledger.

## Current next action

Keep both treatments experimental and disabled. Do not use this result to add
XML, production routing, Workspace, research, or a default Qwen path. A new
Qwen experiment needs a separate hypothesis and authorization.
