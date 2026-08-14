# Refinement

Experimental prompt-stage plugin that adds a candidate draft and a focused critique
before AltBench's built-in Answer stage. The selected run model and effort execute both
stages; the plugin has no model adapter, dependencies, environment variables, or tools.

The draft and critique are intermediate notes, not displayed answers. The built-in core
Answer remains the only stage that produces the user-visible response. Removing both
plugin references returns the baseline flow and adds no model calls.

## Harness configuration

```toml
stages = [
  "builtin:analyze",
  "builtin:research",
  "plugin:refinement/draft",
  "plugin:refinement/critique",
  "builtin:answer",
]
```

With this order, an enabled run records one draft-stage model call, one critique-stage
model call, and then the ordinary single final Answer call. Keep the stages adjacent and
in this order so critique can inspect the draft. This plugin is experimental and disabled
unless those two references appear in Harness TOML.

Run its dependency-free focused tests from this directory:

```sh
python3.12 -m unittest discover -s tests -v
```
