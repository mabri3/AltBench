# FC-13 Exact-Prompt History Audit

Status: complete.

The audit grouped stored adaptive runs by exact map-prompt hash, revision-prompt
hash, and the frozen non-prompt experiment identity. A configuration with any
known Red result was disqualified. At most two comparable stored runs were
used in a candidate's three-run evidence window.

## Eligible configurations

| Candidate | Map hash | Revision hash | Eligible stored runs | Stored accuracy profiles | Fresh action |
|---|---|---|---|---|---|
| map-v17 | `747f1e537bb10000f12602872151adb08026d7a0c7cf8de6610f528e2171821c` | `42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff` | 23, 24, 25 | 23: 96/99/98/99; 24: 99/99/97/99; 25: 99/99/98/98 | Retested first; passed with stored 24 and 25 plus fresh run 1. |
| map-v12 | `dfd9da7fbe6a1f8480eefd07839322869901126582faed0476cb69ca5589fd33` | `42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff` | 16, 17 | 16: 97/99/98/99; 17: 98/98/94/99 | Fresh run 2 produced a Red on N2; rejected. |
| map-v9 | `fc6d73df451d531e412c4c33d4ec22d53e2e9a639fda1153d68b81f2c7ea5cce` | `42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff` | 12 | 99/95/98/92 | Fresh run 3 produced a Red on N2; rejected. |

All other stored configurations had at least one known Red result under the
question-level safety rule. They were not rerun. Old results remain preserved
in the parent experiment and were not reclassified as fresh evidence.
