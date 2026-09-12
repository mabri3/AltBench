# W1C Luna Selector Label-Swap Replay — Protocol, Version 2

Status: **ready to freeze and run**

## Decision question

When the two exact answers exchange Candidate A and Candidate B positions,
does Luna Medium follow the same answer content or again prefer Candidate B?

## Hypotheses

- Primary position-bias hypothesis: Luna selects Candidate B again in at least
  two cells and changes answer hash in those cells.
- Content-following rival: Luna selects the same answer hash as version 1 in
  at least two cells despite the label swap.
- Legal re-evaluation rival: selections vary without a stable label or answer
  pattern.

## Frozen contrast

The primary unit is one repeated matter. There are three cells. Version 2 uses
the exact version 1 inputs, except each cell's Candidate A and Candidate B
answer assignments are exchanged. The selector is `chatgpt / gpt-5.6-luna /
medium`. The prompt and structured-output schema are byte-identical to version
1.

## Endpoints

The primary endpoint is same-answer-hash retention versus version 1. Secondary
endpoints are Candidate B selections and frozen-target matches.

Position preference is supported if Candidate B is selected in at least two
of three swapped cells and the selected answer changes in those cells. Content
following is supported if the same answer hash is retained in at least two of
three cells. Other patterns are inconclusive.

## Calls and failure policy

Expected new calls: three selectors and zero judges. A non-empty schema-valid
choice with a reason is usable. A weak legal choice is not retried. Technical,
connection, rate-limit, timeout, or schema failures may be retried twice. All
attempts remain append-only. Missing cells are not scored as zero.

## Boundaries

The selector does not see prior choices, scores, target arms, arm identities,
judge findings, private checks, or manual review. It may not merge, rewrite,
or supplement the answers. This is a mechanism diagnostic, not legal ground
truth, repeatability proof, or an application-default test.

