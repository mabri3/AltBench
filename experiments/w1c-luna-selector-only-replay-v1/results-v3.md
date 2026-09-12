# W1C Luna Partner-Prompt Replay — Results, Version 3

Status: **complete; gate passed**

## Result

The user's exact short Partner instruction selected the frozen preferred
answer in all three matters. It reproduced the three version 2 selections
exactly by answer hash.

| Matter | Selection | Target match | Same as version 2 |
|---|---|---:|---:|
| W1C-DENIAL | Candidate B / control | Yes | Yes |
| W1C-COUNTEROFFER | Candidate A / Statement A | Yes | Yes |
| W1C-ACCOUNT | Candidate A / control | Yes | Yes |

The reused selected legal-quality profile is the frozen per-cell target:
aggregate `92.350`; legal accuracy `93.667`; coverage `89.667`; usefulness
`92.333`; source support `93.333`; communication `93.667`.

## Integrity and resources

- Complete system instruction: exact text in `selector-prompt-v3.md`.
- All other candidate-visible inputs and model settings: exact version 2.
- New Luna Medium calls: `3`; new judge calls: `0`.
- Retries, replacements, missing cells, and deviations: `0`.
- Summed selector latency: `38.975` seconds.

## Review finding and limit

The denial reason added an unsupported statement that September 1 was the
current date. This did not affect the correct selection, which also rested on
the fixed causation fact and release-delay error. The result shows one exact
replication on three old pairs. It does not prove new-question transfer,
repeatability across samples, or lawyer readiness.

