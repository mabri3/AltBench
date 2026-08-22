# JIT branch-map revision v2 account rerun — Results

Status: **complete; invalid map; no answer or grade**

## Result

The run stopped before revision. The Luna map was non-empty and valid JSON,
but it placed fact IDs `F3` and `F4` in two `source_ids` lists. The frozen
validator rejected the map. The protocol forbids a retry of non-empty invalid
work.

No final answer exists. Therefore no Sol grade exists. The revision v2 prompt
was in the frozen revision message path, but Luna never received that message.

## Calls and resources

- Luna map attempts: `1`; valid maps: `0`.
- Luna revision calls: `0`.
- Sol grade calls: `0`.
- Retries and deviations: `0`.
- Map latency: `65.352` seconds.
- Map size: `12,890` bytes.
- Tokens and monetary cost: not reported by the provider.

## Map review

The map had 5 issues, 17 branches, 4 connections, 4 gaps, and 7 answer checks.
Manual review found 4 of 7 required map items correct, 2 partial, and 1 not
addressed. All 6 map guards passed on substance.

The missing item was the separate FCRA permissible-purpose analysis. The map
used A26 for the FCRA adverse-action definition but did not use A24 or A25 to
test whether the report could be obtained for account review. It also omitted
A6's 60-day period from the map text.

## Cause

The strongest supported cause of the mechanical stop is a schema and
validation contract mismatch. A gap can describe missing facts, but the gap
shape offers only `source_ids`. Both versions 4 and 5 put fact IDs in that
field. The provider schema permits any string, while the later validator
rejects strings that are not source IDs.

This run does not establish whether revision v2 preserves a correct map. It
also supplies another sample of upstream permissible-purpose selection
failure. Fixing the repeated map contract defect would require a separately
authorized component change and a new experiment version.

