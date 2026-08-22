# Clean-versus-Oracle Verifier and Teaching-Aids Factorial — Run Log, Version 1

Status: **complete**

| Event | Count | Outcome |
|---|---:|---|
| Judge schema probe | `1` | Passed before candidate calls |
| Source-free drafts | `12` | All usable |
| Verifier calls | `120` | All usable |
| Revision calls | `120` | All usable |
| Candidate failed attempts | `10` | Preserved; all recovered |
| Initial repository-visible judgments | `12` | Invalid; preserved and excluded |
| Neutral judge setup failures | `24` | Failed before model call; preserved |
| Valid neutral judgments | `12` | Complete on attempt 4 |
| Opus calls | `0` | As frozen |

Frozen manifest SHA-256:
`1baf6bb6ecca886e49dc301f7f0cbea5bc405e3483f86b061d5c35ffab788bb0`.

## Candidate failures and retries

Gemini had nine failed attempts. Eight were quota or wrapper failures before
the final requested retry. Gemini H1 oracle VP revision attempt 4 succeeded
with the same model, effort, messages, draft, and ledger. DeepSeek had one
120-second read timeout; its retry succeeded. Luna had no failed attempts.

The frozen per-call retry limit was one. The user explicitly directed further
Gemini retries after checking quota. This is a disclosed timing deviation. It
did not change candidate input or model identity.

## Judge correction

The first judge pass completed, but the working directory exposed the
repository. Its traces show reads of `current.md`, `contextmap.md`, and
experiment files. Those 12 judgments failed the blindness rule.

The replacement runner used an empty temporary directory containing only the
frozen prompt and schema. Its first two launches per cell failed before a model
call because the CLI required a Git repository. These 24 setup failures are
preserved. Adding `--skip-git-repo-check` fixed the setup. Attempt 4 completed
for all 12 cells. The valid stderr traces contain no repository reads.

The correction changed some rankings. The decision stayed the same: no aid
advances.

No answer-quality retry, candidate replacement, application change, commit,
push, deployment, or Opus call occurred.
