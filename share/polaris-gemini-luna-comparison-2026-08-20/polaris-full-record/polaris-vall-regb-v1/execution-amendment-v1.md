# Polaris VALL Execution Amendment, Version 1

Status: **authorized scheduling only**

Before this extension was created, the user authorized Polaris work while one
Sol review runs and set a limit of two simultaneous Polaris calls. The frozen
VALL protocol already preserves those resource limits but does not require the
candidate and judge phases to be separate.

`run_live_judges_v1.py` may score any completed VALL matter while the frozen
candidate runner continues later matters. It permits at most one synchronous
Sol call. It does not change a question, raw answer, packet, prompt, label map,
model, retry rule, score rule, or artifact hash. The frozen runner remains the
only source of candidate and judge call logic.

