# Wave 1C Opus denial rescore package

This package is limited to the four matched W1C-DENIAL answers:

- Luna stored current answer;
- Luna closure treatment;
- Gemini stored current answer; and
- Gemini closure treatment.

It excludes every other question, condition, repair, and experiment.

Give Opus only `opus-blind-packet-v1.md` and
`opus-rescore-prompt-v1.md`. Do not give Opus `private-label-map-v1.json`
until it returns `BLIND SCORES FINAL — READY FOR MAPPING`.

After the blind response, provide the private mapping and ask Opus to report
the Luna and Gemini closure-minus-current differences without changing any
score or finding.

The completed blind response is preserved in `opus-blind-response-v1.md`.
The frozen scores are unblinded in `opus-unblind-analysis-v1.md`.
Use `opus-materials-root-cause-prompt-v1.md` for the optional post-unblind
materials and stage-trace audit. It does not authorize a new candidate run.

The completed audit is preserved in
`opus-materials-root-cause-response-v1.md`. Its verified interpretation and
the correction to the proposed next test are in
`materials-root-cause-review-v1.md`.

Use this follow-up instruction after unblinding:

> The blind scores are final. Use the attached private label map only to
> identify the candidates. Do not change any score, finding, ranking, or
> answer. Report (1) Luna current versus closure by dimension, required item,
> guard, and aggregate; (2) Gemini current versus closure on the same fields;
> and (3) the direction shared by both models, if any. State uncertainty.
