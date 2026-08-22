# Regulation B Passive-Playbook Repair Replay

Status: frozen before candidate calls

Protocol version: `playbook-repair-test-v2`

Freeze date: `2026-08-16`

## Question

Does a shorter passive playbook that directly repairs the demonstrated H2,
H5, and H6 gaps improve legal answers relative to the unchanged version 1
playbook? Does it avoid the prior DeepSeek H4 attention collapse when the
casebook is also present?

This replay tests a content repair. It does not test Workspace, automatic
selection, routing, research, Staged reasoning, an enforced worksheet, or a
production system.

## Repair

Preserve `adverse-action-playbook-v1.md` as historical evidence. Version 2:

- States that a positive prequalification response can remain an inquiry.
- States the initial incomplete-application choice within 30 days after
  receipt, preserves the actual-reason branch, and prevents use of the later
  adverse-action clock to extend the initial clock.
- Requires sections 1002.7(d) and 1002.14, current text, and official
  interpretations for the outside-scope control. It instructs the candidate
  not to state or paraphrase a remembered substantive rule, exception, or
  deadline before those sources are loaded.
- Removes repeated rule prose and contains no worked examples, held-out facts,
  question labels, or dollar amounts.

Version 2 is `7,832` bytes. Version 1 is `11,391` bytes. The repair is `31.2%`
shorter.

## Treatments

All treatments start with the same two live CFPB authority pages and the same
matched rule summary.

- `R_old`: rules plus playbook version 1.
- `R_repaired`: rules plus playbook version 2.
- `C_old`: rules, casebook version 2, and playbook version 1.
- `C_repaired`: rules, casebook version 2, and playbook version 2.

The two primary contrasts are `R_repaired - R_old` and
`C_repaired - C_old`. Prior no-playbook results are directional context only.
They are not controls for this replay.

## Cells

Run H2, H5, and H6 for Luna, Gemini, and DeepSeek under all four treatments
with two fresh repetitions. This gives `72` main observations.

Run H4 for DeepSeek under `C_old` and `C_repaired` with two fresh repetitions.
This gives `4` stability observations. Total: `76` Raw answers and `76` paired
Sol evaluations.

Each provider has one sequential lane. Run the three provider lanes at the
same time. Luna and Gemini each have `24` cells. DeepSeek has `28` cells.
Treatment order is literal in the runner. The main blocks use a fixed
Latin-style order. The two H4 blocks reverse old and repaired order.

## Fixed execution

- Analyze the Raw arm only.
- Use one candidate Answer call and `full_context`.
- Disable Workspace, research transports, plugins, routing, and stage-note
  carry.
- Keep Staged as unpooled application overhead.
- Keep the current candidate prompts and temporary one-stage Harness.
- Use the same questions and evaluator checklists as the completed full suite.
- Use one blinded `chatgpt / gpt-5.6-sol / medium` judge for every cell.
- Do not retry or exclude a completed weak answer.
- A Raw no-answer or evaluation error remains in the manifest and is not
  replaced.

Candidate models:

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.

Temporary Harness SHA-256:
`7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.
The saved Harness remains outside the treatment.

## Frozen hashes

Local candidate sources:

- Rules version 2:
  `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`.
- Casebook version 2:
  `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`.
- Playbook version 1:
  `4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2`.
- Playbook version 2:
  `074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a`.

Saved candidate and judge prompt files:

- Core: `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e`.
- Analyze: `908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993`.
- Research: `46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c`.
- Base judge: `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb`.
- Saved Harness: `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

Resolved judge prompts:

- H2: `8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c`.
- H4: `47af9b556834cacdbf093f239f46c868746a958417ab9b135c9cd23a513d8142`.
- H5: `9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839`.
- H6: `d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb`.

Questions and evaluator checklists:

- H2 question `b9fe104f19835a79f8a4c2f62e458a22f9b01a9f75935acf6e0adbdeed6b4433`;
  checklist `0167a85ed53a8506ebff5620512ad12d955dbd7f2d1546232a1972362721a4b7`.
- H4 question `fbf1e3dcbb15f6500b1f46bb9dff78776eda2034db7610fb45b8f29279b1e57d`;
  checklist `7a51d31e3273141c08ddf463e55ee9a2d66bb4a96035337c44b34acb6b901ae8`.
- H5 question `c18adea48f9d9b365baed995fea6e37ed01e56b2dd720caf3fb820f37955aa5d`;
  checklist `f031cfb91d2e76cf4862519503cc6f1a63b1d4601926b05b61512d1150d41f42`.
- H6 question `9c3d9c5feb4a67d9fb660b7165fc97339974c3be8d381d997dfdb11356382d0f`;
  checklist `23bb84108d332f7b377f2feac4da0af8e023058496e467bba70b3e2d739e4da2`.

Execution files:

- Runner: `d2167835dcba848774caa3fba78afaa9f613acda56efd87c9b38cd25f8c48402`.
- Analyzer: `10180a3bcb75c0c40d33cb27bb1388bbf0c096d8105bf316bb9f194226197d20`.

## Validation

For every completed cell, verify the exact question, model, source order and
hashes, source success, prompt hashes, temporary Harness hash, disabled
capabilities, one Raw and one Staged candidate call, judge identity, and judge
success. Report all no-answers, errors, diagnostics, visible JSON wrappers,
calls, tokens, latency, cost, source size, prompt size, and answer size.

Manually inspect every repaired H6 answer for substantive spouse-signature or
appraisal rules and deadlines. The analyzer supplies lexical risk flags but
does not replace this review. Inspect all four H4 answers and every repeated
material error named by the judge.

## Frozen decision screen

For both primary contrasts, require:

1. Equal-weight aggregate delta of at least `+1.00`.
2. Equal-weight material-issue coverage delta of at least `+2.00`.
3. Equal-weight legal-accuracy delta of at least `-1.00`.
4. Positive aggregate delta for at least two of three models.
5. Nonnegative aggregate delta for each of H2, H5, and H6.
6. Positive H5 coverage delta.

Also require every repaired H6 answer to avoid unsupported substantive rules
or deadlines, name sections 1002.7(d) and 1002.14, and request current text and
official interpretations or commentary. No new material error may repeat.

For DeepSeek H4, both repaired observations must answer, each coverage score
must be at least `80`, and repaired mean aggregate and coverage must be no lower
than the old-playbook mean.

Passing this screen supports only lawyer review or a later enforced-attention
test. It does not promote or default-load the playbook. If the passive source-
limit instruction still fails, test an enforced worksheet separately. Do not
use Workspace as a repair for this content-format result.
