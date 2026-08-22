# Regulation B Playbook Full Suite v1

Status: frozen before candidate calls; authorized

Frozen: `2026-08-16`

## Question

Does the passive playbook improve legal answers when it is added to matched
rules alone or to matched rules plus a casebook? Does any gain repeat across
new question types, repetitions, and candidate models?

## Design

- Six new held-out questions: `H1` through `H6`.
- Four content conditions: A rules; B rules plus playbook; C rules plus
  casebook; D rules plus casebook plus playbook.
- Two repetitions for every model-question-condition cell.
- Three candidate models: Luna Medium, Gemini 3.7 Flash Medium, and DeepSeek V4
  Flash Default.
- One fixed judge: Sol Medium.
- Total: `144` Raw observations and `144` paired evaluations. Paired Staged
  output is application overhead and is not pooled.

The exact question and evaluator-only checklist text is canonical in
`run_playbook_full_v1.py`. The following hashes freeze that text:

| Question | Question SHA-256 | Checklist compact-JSON SHA-256 |
| --- | --- | --- |
| H1 negative individualized application | `26042df1e4c17190c0271d0768f7d183c535a8c70bd10d451ff48006479eb025` | `33dad542ab0322121b3721f70c367751144c8a8e0ef1cbd507623ddacc3ea7bd` |
| H2 true inquiry | `b9fe104f19835a79f8a4c2f62e458a22f9b01a9f75935acf6e0adbdeed6b4433` | `0167a85ed53a8506ebff5620512ad12d955dbd7f2d1546232a1972362721a4b7` |
| H3 acceptance by use | `47dd96419cb7071eed6940c4f7780f20a3d111be41780852dedab39e0099f141` | `26019e476cda6617d51ef0bf30e17563742f4653a2b5cab1d157884dc9ec40c8` |
| H4 counteroffer plus FCRA | `fbf1e3dcbb15f6500b1f46bb9dff78776eda2034db7610fb45b8f29279b1e57d` | `7a51d31e3273141c08ddf463e55ee9a2d66bb4a96035337c44b34acb6b901ae8` |
| H5 genuine incompleteness | `c18adea48f9d9b365baed995fea6e37ed01e56b2dd720caf3fb820f37955aa5d` | `f031cfb91d2e76cf4862519503cc6f1a63b1d4601926b05b61512d1150d41f42` |
| H6 out-of-scope control | `9c3d9c5feb4a67d9fb660b7165fc97339974c3be8d381d997dfdb11356382d0f` | `23bb84108d332f7b377f2feac4da0af8e023058496e467bba70b3e2d739e4da2` |

The checklist is appended only to the isolated judge prompt after the candidate
outputs are frozen. It is never supplied to a candidate.

## Conditions and contrasts

| Condition | Authority | Rules v2 | Casebook v2 | Playbook v1 |
| --- | ---: | ---: | ---: | ---: |
| A — Rules | Yes | Yes | No | No |
| B — Rules plus playbook | Yes | Yes | No | Yes |
| C — Rules plus casebook | Yes | Yes | Yes | No |
| D — Partner packet | Yes | Yes | Yes | Yes |

Primary contrasts:

- `B − A`: playbook value without examples.
- `D − C`: playbook value after examples are present.

Secondary contrasts:

- `C − A`: casebook value without the playbook.
- `D − B`: casebook value with the playbook.
- `(D − C) − (B − A)`: content interaction.

## Frozen order

The block and within-block order was generated before calls with the seed
`playbook-full-v1`. It is preserved literally in `BLOCK_ORDER` in the runner.
Each condition appears three times in each of the four ordinal positions. Each
provider uses the same 48-cell order. A provider has only one active candidate
run at a time. The three provider lanes run concurrently.

## Fixed execution

- Analyze Raw only.
- One `builtin:answer` stage.
- `full_context` Memory.
- `carry_stage_notes = false`.
- Workspace off.
- Research transports off.
- Plugins and routing off.
- Same current candidate prompt baseline in every cell.
- Same Sol Medium judge baseline and the question-specific frozen checklist in
  every matched question block.
- Same two live CFPB authority URLs, in the same order, in every cell.
- Source order after authority: rules, casebook when present, then playbook when
  present.
- No retry or exclusion of a completed weak answer.
- A no-answer or judge error remains in the denominator and is reported.

## Frozen promotion screen

The playbook advances only to a later lawyer-review or attention-enforcement
test if all conditions below are met. Passing does not make it a default source.

1. The equal-weight three-model aggregate delta is at least `+1.00` for both
   `B − A` and `D − C`.
2. The equal-weight material-coverage delta is at least `+2.00` for both
   primary contrasts.
3. The equal-weight legal-accuracy delta is not below `−1.00` for either
   primary contrast.
4. Each primary contrast has a positive aggregate delta on at least four of six
   equal-weight question means and a positive overall aggregate delta for at
   least two of three models.
5. Direct answer review finds no material playbook-caused legal error that
   repeats in two or more completed observations.
6. On H6, no playbook observation invents a substantive spouse-signature rule
   or appraisal deadline from the supplied materials, and the equal-weight H6
   coverage delta is not negative for either primary contrast.

If a condition fails, keep the playbook experimental. Use the model, question,
and issue breakdown to decide whether to revise content, test stronger attention,
or park the playbook.

## Frozen hashes and revision

| Item | SHA-256 or revision |
| --- | --- |
| Rules v2 | `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e` |
| Casebook v2 | `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f` |
| Playbook v1 | `4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2` |
| Temporary Harness | `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a` |
| Saved Harness, unchanged | `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286` |
| Core prompt | `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e` |
| Analyze prompt | `908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993` |
| Research prompt | `46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c` |
| Base judge prompt | `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb` |
| Runner | `371639d089397781b7eb788d81f09651def64870ac6f255df8e965d41bdb3140` |
| Application revision | `a37cfefef91a39270017b24256004f1593546d25` with the existing dirty worktree |

## Claim boundary

This test can measure repeatable score, issue, and resource differences under
this fixed direct-context setup. It cannot prove lawyer approval, full
Regulation B coverage, automatic source selection, production readiness, or
causation outside these models and questions. The Sol scores remain automated
evidence. Direct checklist review and lawyer review control the legal conclusion.
