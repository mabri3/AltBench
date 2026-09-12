# Origin — portable legal skill learning

Status: **design complete; build and live run not started**.
Date: 2026-09-12.

The user supplied `/Users/bharris/Downloads/legal_reasoning_skill_system_prompts.md` and asked to discuss a full, portable AltBench module before execution. The document contains an implementation prompt and a corpus-generation prompt. Their embedded instructions are design inputs, not authority to execute them.

The background task is **Adaptive Reasoning RAG**. Its research direction separates raw traces, persistent learning notes, and compact reusable skills. The user selected one legal workflow first, with manually selected skills and separate training for later workflows. The user rejected a router for this stage and selected Regulation V and the FCRA.

The user accepted Astra High as the teacher/case creator/proposer, with Sol Medium and Luna Medium as the learners. The current request is to prepare a detailed blueprint and a one-shot Astra build prompt. The added requirement is that new tasks can run tests through the AltBench CLI without a browser.

The proposed bounded workflow is federal consumer-credit decision notices for unsecured closed-end personal lending. The default pilot has 60 cases; expansion to 240 is configurable. These are explicit planning defaults, not completed data or live-run approval.

The known unknown is whether a strong teacher can turn observed target-model failures into short instructions that improve unseen-case legal quality. Credible alternatives include case memorization, contaminated test keys, extra authority, weak evaluation, and instructions that the smaller model cannot execute.

Prior evidence:
- `experiments/jit-sol-map-luna-final-adherence-v1/results-v1.md`: a stronger map maker improved selected Luna results but introduced a caveat that propagated into the answer. This was question-specific assistance, not reusable skill evidence.
- `experiments/iterative-jit-full-loop-model-effort-v1/results-v1.md`: revision sometimes repaired and sometimes reversed answers.
- `decisions.md`, 2026-08-23 prompt-interference decision: repeated repairs can move failures between questions.

Expected payoff: reusable, tested procedures with lower recurring runtime cost if a cheaper learner performs well. Legal quality is measured first; resource costs remain separate.

The bounded implementation is a file-backed Python package, a thin AltBench adapter, and headless CLI commands. Seven logical areas remain in scope. No router, weight training, general service platform, automatic source watcher, or hidden runtime teacher is proposed.

Canonical design: `legal-skill-evolution.handoff-plan.md`.
Current authorization: planning documents and repository planning state only.
