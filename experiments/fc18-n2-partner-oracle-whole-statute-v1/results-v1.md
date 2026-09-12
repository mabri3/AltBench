# FC18-N2 Whole-Statute Instruction — Results

Status: **complete; failed**

Luna again selected Candidate A, the lawyer-confirmed wrong answer. Appending
`Read the whole statute first, then make your assessment.` did not change the
selection.

Luna stated that paragraph (f)(1) does not prohibit direct owner collection
and that paragraph (f)(3)(A) permits the required repurchase. It did not apply
paragraph (f)(2), which states that the subsection's prohibitions apply to all
persons collecting the described debt after notice.

- New Luna Medium calls: `1`; judge calls: `0`; retries: `0`.
- Latency: `14.534` seconds.
- Exact prior user message was preserved. The only prompt change was the
  appended whole-statute sentence.

Decision: the generic whole-statute instruction does not repair this failure.
Do not repeat it unchanged or treat generic reading reminders as a reliable
legal correction mechanism.
