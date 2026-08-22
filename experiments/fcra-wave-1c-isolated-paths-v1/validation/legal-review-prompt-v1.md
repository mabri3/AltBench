# Independent legal review request

Review the new routed candidate packets for the three Wave 1C matters before
any candidate-model run. You are the independent legal reviewer. Do not edit
any file.

Read:

- `experiments/fcra-wave-1c-isolated-paths-v1/path-config-v1.json`
- `experiments/fcra-wave-1c-isolated-paths-v1/packet-manifest-v1.json`
- all files under `experiments/fcra-wave-1c-isolated-paths-v1/packets/`
- `experiments/fcra-wave-1c-isolated-paths-v1/source-coverage-v1.md`
- `experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json` for the
  exact questions, facts, required items, guards, and official-only judge packets
- `experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/authority-map.json`
- the exact source and teaching-aid files named by packet comments or the config

Check each question independently. Verify:

1. Every required item and critical guard is answerable from candidate-visible
   official authority.
2. Each Regulation B, FCRA, and Regulation V path has the needed trigger,
   definition, exception, timing, content, and cross-reference branches.
3. Similar names do not cause one law's test to replace another law's test.
4. The interaction packet has enough authority to combine duties without
   adding law, but it does not silently erase an independent path.
5. Each quoted authority block and exact aid copy is source faithful.
6. The packets contain no private checklist, guard, prior answer, judgment, or
   exact held-out answer.
7. The source-coverage table is accurate.

Return a direct `PASS` or `FAIL`. If fail, give exact file and correction. If
pass, list any residual limits that the experiment must report. Do not judge the
experimental hypothesis or predict which arm will win.
