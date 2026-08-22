# FAIL

Do not start candidate-model calls.

## Required corrections

1. The account FCRA path omits official authority unit `A10`.

   [path-config-v1.json](/Users/bharris/Documents/ChatGPT/AltBench/experiments/fcra-wave-1c-isolated-paths-v1/path-config-v1.json:84) routes `A1–A9`, then `A24–A26`. However, [fcra.md](/Users/bharris/Documents/ChatGPT/AltBench/experiments/fcra-wave-1c-isolated-paths-v1/packets/W1C-ACCOUNT/fcra.md:46) quotes a rule that is “subject to paragraph (9).” The same packet teaches and cites `A10` at line 160, but does not include its official text.

   Correction: add `A10` to `W1C-ACCOUNT.paths.fcra.authority_units`. Then rebuild the account FCRA packet and packet manifest. `A10` already exists in [authority-map.json](/Users/bharris/Documents/ChatGPT/AltBench/experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/authority-map.json:95).

2. The source-coverage table contains incorrect citations.

   In [source-coverage-v1.md](/Users/bharris/Documents/ChatGPT/AltBench/experiments/fcra-wave-1c-isolated-paths-v1/source-coverage-v1.md:17):

   - Change `comments 9(b)(1)-1 through -4` to `comment 9(b)(1)-1 and comments 9(b)(2)-1 through -4`.
   - At line 21, change `comment 9(b)(2)-1` to `comment 9(b)(2)-9`.
   - At line 23, change `comment 2(c)(1)(i)-1` to `comment 2(c)(2)(v)-1`.
   - At line 31, change account authority `A1-A9` to `A1-A10`.
   - At line 33, change `A4, A7, A9` to `A4, A7, A9-A10`.

3. The frozen counteroffer source-family list is stale.

   [freeze-manifest-v1.json](/Users/bharris/Documents/ChatGPT/AltBench/experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json:111) lists `12 C.F.R. 1022.75(a)`. Neither the official-only judge packet nor the routed candidate packet contains that section. The final Wave 1B package intentionally removed it as immaterial.

   Correction: remove `1022.75(a)` from that exact-source-family list. If it will remain an evaluated proposition, instead add its exact official text to both candidate and judge packets and map it in source coverage.

## Checks that passed

- All 11 routed packet files exactly match their configured source and aid selections.
- All 28 authority-map quotations exactly match their clean-source line ranges.
- All 13 Regulation B blocks exactly match their named source ranges.
- Packet hashes and word counts match the manifest.
- No exact private required item or critical guard appears in the packets.
- I found no prior answer, judgment, score, or held-out answer leakage.
- The three laws remain separate, and the interaction packets do not erase an independent legal path.

No file was edited. No candidate model was run.