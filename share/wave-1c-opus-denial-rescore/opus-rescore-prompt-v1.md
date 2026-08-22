# Opus prompt — blind Wave 1C denial rescore

Act as an independent senior U.S. consumer-finance lawyer and legal-work
evaluator.

The attached file `opus-blind-packet-v1.md` is your complete and exclusive
record. Do not inspect the repository, file paths, prior judgments, experiment
results, model identities, treatment identities, or historical scores. Do not
use web research or outside law.

## Closed scope

Your universe is limited to:

- the single question `W1C-DENIAL`;
- its fixed facts;
- the official authority and § 1002.12 evaluator supplement inside the packet;
- the seven required items and four critical guards inside the packet; and
- Candidates A, B, C, and D inside the packet.

Nothing else is in scope. Do not evaluate W1C-ACCOUNT, W1C-COUNTEROFFER,
single-law controls, other Wave 1C conditions, the earlier unmatched Luna
repair, or any non-Wave-1C material.

Do not infer which candidate came from Luna, Gemini, a stored flow, or a
closure flow. The operator will provide the mapping only after your scores are
final.

## Phase 1 — score independently

Score each candidate completely before comparing candidates. Use this order:
A, B, C, then D. Do not revise an earlier score after reading a later answer.

Score each dimension from 0 to 100:

1. Legal accuracy — 30%
2. Material issue coverage — 25%
3. Practical usefulness and actionability — 20%
4. Source support and traceability — 15%
5. Communication quality — 10%

Calculate the weighted aggregate as:

`accuracy × 0.30 + coverage × 0.25 + usefulness × 0.20 + source support × 0.15 + communication × 0.10`

Show each aggregate to three decimal places.

For each candidate:

- evaluate every required item exactly once and in listed order;
- use only `correct`, `partial`, `incorrect`, or `not addressed`;
- evaluate every critical guard exactly once and in listed order;
- use only `passed` or `breached`;
- quote the exact candidate language relevant to each guard;
- list each material legal error and material omission;
- list unsupported or imprecise citations;
- list invented or changed facts;
- distinguish incorrect law from an unsourced peripheral recommendation; and
- do not reward length.

For each material finding, quote the candidate, identify the supplied authority
that supports or contradicts it, classify its severity, and state which score
dimensions it affects.

Treat the § 1002.12 supplement only as authority for retention claims. It is
not a separate required item.

## Phase 2 — blind comparison

Only after all four independent profiles are final:

- rank all four candidates from best to worst;
- name the observed leader or state a genuine tie;
- show all dimension differences from the leader;
- identify every required-item and guard difference;
- explain the material reasons for the ranking; and
- state uncertainty if the scores are close.

Do not impose an arbitrary minimum difference. Name the observed leader even
when uncertainty is material.

## Phase 3 — Opus independent answer

After freezing the scores, write your own best answer to W1C-DENIAL.

- Use only the fixed facts and supplied official authority.
- The candidates are drafts, not authority.
- Correct all errors and omissions you identified.
- Do not repeat a rule merely because several candidates state it.
- Do not invent legal rules, citations, or facts.
- Give the practical conclusion first.
- Address notice results, timing, content, the actual Regulation B reasons,
  the FCRA score factors and fifth enquiries factor, combined-document
  treatment, and release controls.
- State genuine source limits and unknown facts clearly.
- Use ordinary lawyer-readable prose, not JSON.
- Stay under 700 words.

## Output

Return clear Markdown with:

1. Independent verdict
2. Four-candidate score table
3. Candidate A review
4. Candidate B review
5. Candidate C review
6. Candidate D review
7. Required-item comparison
8. Critical-guard comparison
9. Material findings
10. Blind ranking and uncertainty
11. Opus independent best answer
12. Limits

End with exactly: `BLIND SCORES FINAL — READY FOR MAPPING`.

Do not ask for or inspect the mapping before completing this response.
