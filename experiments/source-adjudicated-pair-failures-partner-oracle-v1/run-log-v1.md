# Run Log

- Date: 2026-09-01.
- Frozen preflight passed for seven cells and seven Luna Medium calls.
- Calls 1 and 2 completed with valid outputs.
- Before call 3, the runner raised `KeyError: decision_requested` because the
  reused RB-02 question uses a different input shape.
- The runner was changed to use the question text when that optional field is
  absent and to preserve completed first-attempt outputs.
- Calls 3 through 7 then completed. No model call was retried or replaced.
- Final count: seven valid selector outputs, zero judge calls, zero missing
  cells, one runner interruption.
