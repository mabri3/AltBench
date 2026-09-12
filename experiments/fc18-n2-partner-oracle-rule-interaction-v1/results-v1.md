# FC18-N2 Rule-Interaction Diagnostic — Results

Status: **complete; passes this repeated cell**

Luna selected Candidate B, the lawyer-confirmed target. The treatment repaired
the prior FC18-N2 selection.

Luna correctly separated the rules:

- Paragraph (f)(3)(A) permits the required repurchase.
- Paragraph (f)(2) applies the subsection's prohibitions to all persons
  collecting the debt after notice.
- The repurchase exception permits only the transfer back. It does not grant
  permission for later direct collection.
- Candidate A's reading would make the all-person collection language
  ineffective.

The result satisfies the frozen one-cell pass rule.

- Luna Medium calls: `1`; judge calls: `0`; retries: `0`.
- Latency: `14.720` seconds.
- The exact prior user message was preserved. Only the general rule-
  interaction map and two-sided candidate diagnostic were appended.

Decision: this is a successful repair on one repeated cell. It is not evidence
of general reliability. The next valid test is a small set containing the
already-correct FC-18 cell, an exception-positive negative control, and held-
out statutory-interaction questions.
