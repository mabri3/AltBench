# Polaris, Gemini, and Luna Regulation B comparison

This is a share-ready package dated 2026-08-20.

## Start here

- `Regulation_B_Benchmark_Comparison.pdf` — easiest file to read and send.
- `Regulation_B_Benchmark_Comparison.docx` — editable Word version.
- `comparison-data.json` and `comparison-data.csv` — exact comparison values.
- `questions-full-text.md` — full text of all 20 questions.

## Main result

| Configuration | Aggregate |
|---|---:|
| Luna oracle:VALL | 95.528 |
| Gemini oracle:VALL | 92.595 |
| Polaris VALL | 86.310 |
| Polaris Raw (paired) | 64.362 |

The cross-provider order is descriptive. It is not one synchronized head-to-head provider test. Read the report's methodology and limits before using the scores.

## Record folders

- `polaris-full-record/` — full meaningful Raw and VALL experiment records. Generated caches are excluded.
- `gemini-luna-vall-source-records/` — exact supporting analysis and selected VALL candidate/judge records used for the comparison.
- `SHA256SUMS.txt` — file hashes.
- `VALIDATION.json` — package validation facts.

No credential file is included.
