# Wave 1C account guide F(ii) repair — Run Log, Version 1

Status: **complete; no retry or deviation**

## No-call gate

- Attempt 1 stopped on a preflight implementation error: packet records were
  compared as full metadata objects. The exact path and SHA-256 matched; no
  model call ran.
- Attempt 2 stopped because the repaired guide rewrapped text after “Treat the
  report.” No model call ran. The old suffix was restored byte-for-byte.
- Attempt 3 passed packet, prompt, stored-comparator, guide-difference,
  question-isolation, new-client, schema, model-identity, and call-count checks.

## Planned calls

| Order | Provider/model/effort | Cell | Status |
|---:|---|---|---|
| 1 | chatgpt / gpt-5.6-luna / medium | W1C-ACCOUNT repaired verifier | Attempt 1 answered; 47,038.087 ms; SHA `6c7b95a6…` |
| 2 | chatgpt / gpt-5.6-luna / medium | W1C-ACCOUNT repaired revision | Attempt 1 answered; 20,267.947 ms; SHA `6f49046c…` |
| 3 | chatgpt / gpt-5.6-sol / medium | Blind three-answer judgment | Attempt 1 complete; 79,011.382 ms |

No retry, failure, replacement, exclusion, or protocol deviation occurred.
