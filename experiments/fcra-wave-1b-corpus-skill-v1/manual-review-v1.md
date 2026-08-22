# Wave 1B: Offline FCRA corpus skill — Manual Review, Version 1

Status: **passed**

## Review coverage

Read the complete main corpus output and the frozen source manifest. Verified
all 12 stored anchors against the 11 frozen source files; inspected all three
packet rule lists, both labeled regulatory examples, the separated playbook
sections, and the byte-level main/fresh comparison. No candidate answer or
judge output exists in this corpus-only experiment.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| corpus | main/fresh | 12 rules and 3 packets have source anchors and matched output | none found | `main-run-v1/`; `fresh-run-v1/` | not applicable | none |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 12 anchored rules | main and fresh outputs match |
| incorrect → correct | 0 | not applicable |
| missing → correct | 0 | not applicable |
| incorrect → incorrect | 0 | not applicable |
| missing → missing | 0 | not applicable |
| correct → incorrect | 0 | not applicable |
| correct → missing | 0 | not applicable |

## Evaluator review

No judge or answer key was used. The corpus contains no held-out answer,
private evaluator control, or question-specific conclusion.

## Manual gate

**Pass.** No missing anchor, unsupported proposition, contradiction, packet
boundary difference, or held-out-answer leak was found.
