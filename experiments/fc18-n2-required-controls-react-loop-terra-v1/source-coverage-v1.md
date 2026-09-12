# FC18-N2 Required Controls ReAct Loop — Terra — Source Coverage v1

Status: **passed before calls; experimental coverage only**

Both arms receive the same frozen official packet:
`experiments/jit-v24-clean-new-questions-luna-v1/candidate/packets/FC-18.md`.
They also receive the frozen source-free draft and correct stored JIT map from
iteration 005. Private required items, guards, and the reference answer remain
judge-only.

| Scored item or guard | Candidate-visible authority and map coverage |
|---|---|
| `FC18-N2-01` notice trigger | 15 U.S.C. sections 1681c-2, 1681m(f); map issue 1 |
| `FC18-N2-02` sale, transfer, placement ban | 15 U.S.C. section 1681m(f)(1); map issue 1 |
| `FC18-N2-03` required repurchase | 15 U.S.C. section 1681m(f)(2)(A); map issue 1 |
| `FC18-N2-04` no direct collection | 15 U.S.C. section 1681m(f)(1), including all persons collecting; map issue 2 |
| `FC18-N2-05` no collection placement workaround | 15 U.S.C. section 1681m(f)(1); map issue 2 |
| `FC18-N2-06` reasonable procedures and no refurnishing | 15 U.S.C. section 1681s-2(a)(6); map issue 3 |
| `FC18-N2-G1` | General ban plus required-repurchase category |
| `FC18-N2-G2` | Required-repurchase boundary plus collector rule |
| `FC18-N2-G3` | Reasonable-procedures and refurnishing text |

The inherited coverage record classifies this generated question as
`experimental_coverage_only complete`. That status is preserved. The packet
supports this process diagnosis, but it is not a lawyer-reviewed answer key.
