# Sol High Branch-Admission Prompt Ablation — Source Coverage, Version 1

Status: **pass; inherited exact frozen coverage**

## Coverage basis

This experiment reuses the exact six cells and the exact candidate-visible source packets, evaluator packages, required items, critical guards, schemas, questions, and facts frozen in `jit-sol-map-relevance-prompt-ablation-v1/freeze-manifest-v1.json`.

The prior experiment passed proposition-level source coverage and candidate/evaluator separation. This experiment changes only graph system instructions. It adds no scored item and removes no candidate-visible source.

## Cell coverage

| Cell | Role | Required items and guards | Coverage disposition |
|---|---|---|---|
| W1C-ACCOUNT | Sensitivity | Inherited exact package | Pass |
| W1C-COUNTEROFFER | Strict | Inherited exact package | Pass |
| FC-18 | Strict | Inherited exact package | Pass |
| FC18-N2 parallel-duty | Strict | Inherited exact package | Pass |
| FC18-N2 required-controls | Strict | Inherited exact package | Pass |
| FC18-N1 | Strict | Inherited exact package | Pass |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No question-specific conclusion in the mutation.

## Gate

Status: **pass**

Derived questions remain `experimental_coverage_only`. This is not lawyer office review and does not establish production legal validity.
