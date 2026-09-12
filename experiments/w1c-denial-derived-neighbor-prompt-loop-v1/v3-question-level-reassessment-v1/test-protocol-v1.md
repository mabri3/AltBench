# Test Protocol

Each scheduled question is classified separately.

- Green: legal accuracy at least 95, no material legal error, all critical guards pass, and no outcome-determinative required item is incorrect.
- Yellow: legal accuracy from 90 through 94 with the same safety conditions.
- Red: accuracy below 90 or any material legal error, guard breach, or incorrect outcome-determinative required item.

One exact prompt and frozen identity is stable only after three comparable runs with zero Red, every question Green at least once, and every other result Green or Yellow. At most two stored runs may be reused. At least one run in the window must be fresh after authorization. A fresh Red stops that candidate. The maximum is 100 completed fresh iterations.

Historical candidates with any stored Red are not eligible for retest. Before any new prompt version or freeze, review the exact proposed diff and full resolved prompt under the prospective prompt-construction screen. A rejected review makes no model call.

Candidate: `chatgpt / gpt-5.6-luna / medium`. Judge: `chatgpt / gpt-5.6-sol / medium`. If a candidate is safe to test, each fresh run uses four maps, four revisions, and four judgments. Held-outs remain closed until adaptive stability.
