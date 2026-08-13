# Fresh-Context Implementation Prompt

Paste the following into a fresh Codex task when the implementation plan is approved:

---

Use [$progressive-context-shaping](/Users/bharris/.codex/skills/progressive-context-shaping/SKILL.md), [$parallel-plan-executor](/Users/bharris/.codex/skills/parallel-plan-executor/SKILL.md), [$senior-mindset](/Users/bharris/.codex/skills/senior-mindset/SKILL.md), [$practical-simplicity](/Users/bharris/.codex/skills/practical-simplicity/SKILL.md), and [$demo-first](/Users/bharris/.codex/skills/demo-first/SKILL.md).

Implement the approved AltBench first-demo plan in `/Users/bharris/Documents/ChatGPT/AltBench`.

Before editing, read these files completely in this order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. The relevant accepted decisions in `decisions.md`
5. `IMPLEMENTATION_PLAN.md`

Treat `IMPLEMENTATION_PLAN.md` as the approved scope and execution decomposition. Do not reopen settled product decisions unless current repository evidence makes the plan impossible or materially unsafe.

Before any application-code edit, enforce the Progressive Context Shaping approval boundary. Do not infer execution authority merely from the plan file's presence. An explicit user instruction in this fresh task to implement this prompt counts as authorization; record that approval in `current.md` and change `IMPLEMENTATION_PLAN.md` from proposed to approved before editing application files. If the fresh task does not explicitly authorize implementation, stop after context reconciliation and ask for approval.

The governing product rule is: maximize the model's answer, not the framework around it. AltBench observes, supplies context, and measures. It does not block, rewrite, repair, or suppress a non-empty model answer because of legal, citation, research, or intermediate-stage checks. Tool and stage failures are logged; Staged still attempts Answer. The only arm-level failure is no final answer.

Execute with dependency-safe parallel agents in the shared working tree:

- Interpret “Tara” as `gpt-5.6-terra`.
- Use Terra medium/high agents as the normal implementers.
- Use `gpt-5.6-sol` high for the hardest API/launcher/judge integration if needed.
- After implementation, run two read-only Sol reviews in parallel over the accepted combined diff: one for runtime correctness/safety and one for scope/minimalism/demo fit.
- Current capacity is three workers plus the coordinator. Do not manufacture chunks to fill slots.
- Enforce the exact file ownership and waves in `IMPLEMENTATION_PLAN.md`. Workers may not spawn agents, commit, push, deploy, create worktrees, undo user changes, or edit outside their assigned paths.
- Keep manifests, lockfiles, shared contracts, integration corrections, and repository-wide verification under coordinator ownership.

Do not import DeepBench wholesale. Reuse only the narrow PlayMaker provider seams and external `.env` access specified in the plan, without copying or exposing secrets. Use a small FastAPI/Uvicorn loopback backend and React/TypeScript/Vite without Tauri. Use pinned base `ddgs` plus direct page fetching before considering any browser fallback.

Keep testing deliberately small: the two comprehensive Python integration tests, the frontend build, one live DDGS/fetch smoke, and the literal real-model browser demo. Do not add per-function unit tests, provider conformance matrices, snapshot suites, or speculative test infrastructure. Add a test only when it proves a material behavior in the approved demo or prevents a concrete regression discovered during implementation.

Use one `altbench` command to start the loopback Python backend and Vite frontend and open the browser. Verify the full Regulation B script with `opencode-zen / deepseek-v4-flash-free / minimal`, both memory strategies, a user-triggered `gpt-5.6-sol / medium / web` paired evaluation, one broadcast follow-up, visible score/resource deltas, Clear behavior, and the append-only trace.

Preserve all pre-existing planning files and user changes. Update `current.md`, `contextmap.md`, and `decisions.md` as consequential implementation facts change. Do not commit or deploy.

At every wave boundary, reconcile repository status and worker results with `current.md`, the ownership map, and the checkpoint exit conditions. Before ending, leave `current.md` with verified evidence, remaining blockers, changed areas, and one concrete next action so another fresh task can resume without this chat.

Lead the final report with whether the literal demo works. Report the agents and roles actually used, files changed, commands and live checks actually run, observed results, any deviations from the plan, and remaining risks. Do not claim a behavior based only on a worker report—verify it as coordinator.

---
