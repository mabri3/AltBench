# Librarian catalog sources

Checked on 2026-08-14. This catalog is bounded routing metadata. It is not legal
advice, a complete authority collection, or a substitute for reading the fetched
official source.

## Official source verification

All 17 catalog URLs were requested with HTTPS on 2026-08-14. Each returned HTTP
200 after redirects.

| Catalog IDs | Requested official URL pattern | Verified final source or page status |
| --- | --- | --- |
| `ecoa-1691`, `ecoa-1691a`, `fcra-1681a`, `fcra-1681b`, `fcra-1681m` | `https://www.govinfo.gov/link/uscode/15/...?...` | The GovInfo link service resolved to Government Publishing Office HTML pages headed `United States Code, 2024 Edition`. These records say published edition, not current, because the returned pages did not label the edition current. |
| `reg-b-1002-2`, `reg-b-1002-4`, `reg-b-1002-6`, `reg-b-1002-9`, `reg-b-1002-12`, `reg-b-appendix-c` | `https://www.consumerfinance.gov/rules-policy/regulations/1002/.../` | CFPB regulation pages returned HTTP 200 and identified themselves as the current regulation. |
| `reg-v-1022-71`, `reg-v-1022-72`, `reg-v-1022-73`, `reg-v-1022-74`, `reg-v-appendix-h` | `https://www.consumerfinance.gov/rules-policy/regulations/1022/.../` | CFPB regulation pages returned HTTP 200 and identified themselves as the current regulation. |
| `cfpb-circular-2022-03` | `https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/` | CFPB's official Circular 2022-03 page returned HTTP 200. CFPB's withdrawn-guidance page and 90 FR 20084 list the Circular as withdrawn, applicable May 12, 2025. |

## Withdrawal status

The CFPB's [Withdrawn Guidance](https://www.consumerfinance.gov/compliance/guidance/withdrawn-guidance/)
page lists Circular 2022-03 under 2022 circulars and says it was withdrawn on
May 12, 2025. The Federal Register's [90 FR 20084](https://www.federalregister.gov/documents/2025/05/12/2025-08286/interpretive-rules-policy-statements-and-advisory-opinions-withdrawal)
says the listed withdrawals are applicable as of May 12, 2025 and includes
Circular 2022-03 in the withdrawn guidance list. The catalog keeps the official
Circular URL as historical provenance, but ordinary topical search excludes it.

## GovInfo final URLs observed

- `ecoa-1691`: `https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapIV-sec1691.htm`
- `ecoa-1691a`: `https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapIV-sec1691a.htm`
- `fcra-1681a`: `https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapIII-sec1681a.htm`
- `fcra-1681b`: `https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapIII-sec1681b.htm`
- `fcra-1681m`: `https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapIII-sec1681m.htm`

No catalog URL was blocked during this verification. Future runs must fetch and
read the source because page content, status, and legal relevance can change.
