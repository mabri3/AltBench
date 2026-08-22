# JIT branch map account compilation smoke test — Run Log, Version 1

Status: **complete**

| Attempt | Candidate | Cell | Result |
|---:|---|---|---|
| 1 | chatgpt / gpt-5.6-luna / medium | W1C-ACCOUNT JIT branch map | Usable JSON; version 1 validator rejected two exact-quote mismatches; 77.492 seconds |

No retry ran. No Sol call ran. The raw output, parsed map, messages, schema,
and candidate manifest are preserved under `run-v1/`.

After manual review, the frozen version 1 component was copied into this
experiment folder. The live component was then simplified to version 2. This
post-run change did not alter the frozen call or its artifacts.
