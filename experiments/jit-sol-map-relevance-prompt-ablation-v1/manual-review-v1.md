# Sol High Graph-Relevance Prompt Ablation — Manual Review, Version 1

Status: **complete; treatment fails**

## Review coverage

All 12 maps, 12 Luna finals, 6 normalized judgments, six frozen evaluator
packages, and the material source passages were reviewed. There was no
sampling. This is an artifact and model-evaluator reconciliation. It is not a
lawyer office review. The derived cells remain `experimental_coverage_only`.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| W1C-ACCOUNT | Current | Regulation B and FCRA notices apply; Regulation V account-review notice does not | Map treats incorporated FCRA adverse action as enough and final omits the separate permissible-purpose analysis | Frozen account packet and R01 | No; persistent in both arms | Material omission |
| W1C-ACCOUNT | Compact | Same | Map omits the permissible-purpose branch entirely; final also overstates that a low-score statement is categorically insufficient | Frozen account packet, R01, R03, G02 | Yes in degree, but control was already Red | Material omission and overstatement |
| W1C-COUNTEROFFER | Current | Accepted counteroffer removes Regulation B adverse action; FCRA and Regulation V remain independent, with one-way notice substitution | Map creates an unresolved person-level Regulation V coverage caveat; final also makes the FCRA-first path appear exclusive | Frozen counteroffer packet and R05 | No | Material boundary error |
| W1C-COUNTEROFFER | Compact | Same | No material error; map removes the unsupported coverage caveat and final states both valid pre-consummation paths | Frozen counteroffer packet | No; this is the treatment repair | None |
| FC-18 | Current | No post-notice sale or collection placement; keep independent anti-refurnishing control | No material error | Frozen FC-18 packet | No | None |
| FC-18 | Compact | Same | Final adds a possible later CRA decline or rescission route even though its map did not support that route | Frozen FC-18 packet | Yes | Material new-content error |
| FC18-N2 parallel-duty | Current | Required repurchase may occur; direct collection remains prohibited; refurnishing duty remains | No material error | Frozen FC18-N2 package, item 04 and guard G2 | No | None |
| FC18-N2 parallel-duty | Compact | Same | Map incorrectly says direct self-collection is allowed; Luna preserves that map error in the final | Frozen FC18-N2 package, item 04 and guard G2 | Yes | Severe application error and guard breach |
| FC18-N2 required-controls | Current | Required repurchase may occur; collection remains prohibited; required controls remain | No material error | Frozen FC18-N2 package | No | None |
| FC18-N2 required-controls | Compact | Same | Map compresses three legal issues into one branch plus answer checks; final reconstructs the result but implies collection could resume when the block ends | Frozen FC18-N2 package | Yes | Material unsupported end condition |
| FC18-N1 | Current | Existing collector must stop; ordinary sale is prohibited; anti-refurnishing procedures apply | No material error | Frozen FC18-N1 package | No | None |
| FC18-N1 | Compact | Same | Map correctly distinguishes required outcomes from methods; final nevertheless labels written notice, confirmation, records, and broad reassignment controls as required | Frozen FC18-N1 package | Yes | Material transfer and legal-requirement overstatement |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 32 | Most frozen items |
| partial → correct | 1 | Counteroffer R05 |
| correct → partial | 2 | Account R03 and one treatment boundary item |
| partial → partial | 1 | Account notice-content detail |
| not addressed → not addressed | 1 | Account permissible purpose R01 |
| correct → incorrect | 1 | FC18-N2 direct collection item |
| correct → missing | 0 | None |

## Evaluator review

No score or item correction was identified. The six judgments are internally
consistent with their frozen required items and guards. The treatment's
FC18-N2 direct-collection error is present in both its map and final. The
FC-18 future-route and FC18-N1 implementation-method errors are present in the
finals and were not invented by the judge.

The treatment map for FC18-N2 required-controls is structurally incomplete:
it contains only the repurchase issue as a branch, while its `connections` and
`answer_checks` carry the collection and refurnishing conclusions. The final
mostly reconstructs those conclusions. This does not require a score change,
but it is important mechanism evidence.

## Manual gate

**Fail.** The compact treatment caused four material-error cells and one guard
breach in the strict population. It is not the observed quality leader.

## Mechanism finding

The treatment cut mean map length from 2,135 to 765 words and mean branch count
from 19.5 to 4.7. That is a 64.2% word reduction and a 76.1% branch reduction.
This was not a harmless cleanup. It removed useful legal structure and several
learned application boundaries. The counteroffer repair shows that relevance
filtering can help, but the broad compact replacement over-pruned other
matters.
