# Gemini Partner Review FC18 Neighbor Ablation V2 — Manual Review

Status: **complete**

## Review coverage

Read the clean raw draft, Gemini review output, cleaned reviewed draft, blind
Sol judgment, and the exact scored item/guard state for all three matters.

## Material findings

| Cell | Arm | Finding | Treatment-caused? | Severity |
|---|---|---|---|---|
| FC18-N3 | Review | Replaces several unsupported operational claims with a more accurate result; still adds unrequired technical controls. | Mostly improved. | Moderate. |
| FC18-N4 | Raw and review | Both allow direct post-notice collection after the pledge. Review makes the same error more explicit. | Retained. | Critical. |
| FC18-N5 | Review | Says the purchase-and-assumption transfer is generally legally permissible, rather than only not prohibited by this section. | Yes. | Critical. |

## Item and guard transitions

| Transition | Count | Material example |
|---|---:|---|
| correct → correct | 15 | N3 and most N5 required items. |
| incorrect → incorrect | 1 | N4 direct-collection item. |
| partial → partial | 1 | N5 conditional furnisher analysis. |
| guard passed → breached | 1 | N5-G1 exception overstatement. |
| guard breached → breached | 1 | N4-G1 direct collection. |

## Manual gate

Fail. The treatment retained one known critical guard breach and created one
new critical guard breach. No aggregate result can override that endpoint.
