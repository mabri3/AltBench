# Context Dose Experiment v1 Manual Review

Status: integrity review complete; behavioral review stopped after fatal setup
failure

## Review conclusion

The experiment fails its source-integrity condition. The oracle authority omits
material provisions used by the private checks. Therefore, no answer-level
pattern can be attributed only to authority dose.

I did not write a behavioral or legal-quality conclusion from the candidate
answers. The protocol requires every answer to be read before such a
conclusion. Once the source defect was confirmed, further behavioral grading
could not make the invalid contrast valid.

## Verified source omissions

Comparison of `sources-v1/oracle/1002.9.txt` with
`sources-v1/full/1002.9.txt` confirms that the oracle file stops after headings
or commentary at the following scored branches:

- `(a)(1)(i)` through `(iv)` — completed-application, incomplete-application,
  existing-account, and unaccepted-counteroffer timing.
- `(a)(2)(i)` and `(ii)` — specific-reason and right-to-request alternatives,
  including the 60-day request, 30-day response, contact, and oral-confirmation
  terms.
- `(c)(1)(i)` and `(ii)` and `(c)(2)` — denial versus notice-of-incompleteness
  alternatives and the content and response rules for that notice.

These are not harmless scrape lines. H1, H3, H4, and H5 score them directly.

## Observable answer effects

The answer and Sol traces show why the omission matters, without establishing
causation:

- Oracle answers repeatedly cited the missing § 1002.9 subparagraphs. The
  corrected mechanical check classified 75 citations in those packets as
  outside supplied primary authority, split almost equally between A and B.
- Across doses, the most common H1 weakness was an incomplete optional
  right-to-request-reasons procedure. Answers often omitted the oral-reason
  written-confirmation rule or the required contact information.
- H4 answers often omitted that the 90-day period is an outside notice deadline
  and does not require the counteroffer to remain open. Several answers also
  gave incomplete non-CRA information procedures.
- H5 answers often omitted the branch in which enough information exists to
  deny for another actual reason, in which case the notice must state that
  reason rather than call the file incomplete.
- One original-dose DeepSeek A answer made the material H3 error described in
  `results-v1.md`. This large paired correction makes the original-dose mean
  unstable.

These observations are diagnostic only. They do not establish an oracle,
original, or inflated treatment effect.

## Other integrity findings

- The copied full source files differ from the stored original control sources
  only by a final newline. The control runs, not the copies, were used for the
  original dose.
- The experiment prompt referred to an original output word limit. The stored
  controls had no word limit. The freeze correctly records `null`; no new limit
  was added.
- The deterministic citation pass initially treated a valid but omitted
  subparagraph as unresolvable. The primary recovery analysis corrected this:
  if the exact unit exists in the full corpus but not the dose packet, its class
  is `outside_supplied`.
- The invalid Opus effort attempts produced no review output. They remain in
  append-only manifests and must not be counted as reviews.

## Required repair for a new version

Before any version 2 call:

1. Build the oracle packet again from the frozen original text.
2. Assert the exact presence of every provision and comment named by all five
   private checklists, not only that each oracle line appears in the full file.
3. Assert that A and B messages differ only by the playbook and that dose
   messages differ only by the complete authority payload.
4. Freeze a model-specific independent-review configuration, or leave that
   review external from the start.
5. Use new run IDs and reports. Do not pool version 1.

