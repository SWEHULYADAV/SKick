# Superpowers Engineering Protocol

Comprehensive engineering, coordination, and debugging methodology synthesized from **Jesse Vincent's Superpowers Framework** (`obra/superpowers`). Enforces strict operational invariants across all phases of software delivery.

---

## 1. Decide & Plan

### A. Brainstorming (Divergent Exploration)
Before converging on an implementation plan for non-trivial features:
1. **Explore 2–3 Viable Architectural Alternatives:** Compare complexity, performance, maintenance cost, and dependency footprints.
2. **Adversarial Evaluation:** Specifically identify why each alternative might fail or scale poorly.
3. **Explicit Decision Rationale:** State why the selected approach is superior for the user's specific constraints.

### B. Writing Concrete Plans
Never modify production source files without an explicit plan:
1. Break down the task into 3–8 atomic, sequentially ordered steps.
2. For each step, define:
   - Target files and interfaces.
   - Verification command or assertion.
   - Expected outcome.

---

## 2. Implement & Coordinate

### A. Executing Plans (Inline Discipline)
- Execute one step at a time.
- Verify each step immediately after editing.
- Never batch 10 untested edits across different modules.

### B. Subagent-Driven Development
When delegating independent task slices to subagents:
1. **Unambiguous Completion Condition:** Define exactly what "done" looks like (e.g., "All tests in `tests/test_x.py` pass with code 0").
2. **Context Bounding:** Provide only the raw files and constraints required for that specific task. Do not pass unnecessary context clutter.
3. **Reactive Wakeup:** Never poll subagents in a loop. Await the system event.

### C. Git Worktrees for Isolated Concurrent Execution
When multiple agents or parallel tasks edit or build simultaneously:
- Avoid editing the same working directory concurrently.
- Provision an isolated Git worktree:
  ```bash
  git worktree add ../feature-worktree-name feature-branch
  ```
- Run builds, test runs, and edits inside the isolated worktree directory.
- After merging changes back, clean up cleanly:
  ```bash
  git worktree remove ../feature-worktree-name
  ```

---

## 3. Test & Investigate

### A. Agent TDD (RED-GREEN-REFACTOR)
1. **RED:** Write a failing test first. Verify it fails specifically due to the missing feature/bug, not a syntax error.
2. **GREEN:** Write the minimal sufficient code to pass the test. No gold-plating.
3. **REFACTOR:** Clean up code smells, adherence to style guidelines, and remove dead code while keeping tests green.

### B. Systematic Debugging Protocol
When encountering unexpected errors or test failures:
```text
OBSERVE ERROR -> REPRODUCE -> ISOLATE TRACE -> SINGLE HYPOTHESIS -> MINIMAL SURGICAL FIX -> VERIFY
```
1. **Minimal Reproduction:** Create a single test or script reproducing the failure deterministically before altering production code.
2. **Isolate Root Cause:** Trace upstream state. Differentiate symptom from underlying root cause.
3. **Single Hypothesis:** Formulate a single falsifiable hypothesis and change one variable at a time.
4. **Surgical Fix:** Make the minimum code changes necessary to resolve the root cause.
5. **The Braking Rule (Hard Stop):** If a fix attempt fails 3 consecutive times, **STOP IMMEDIATELY**. Do not guess further. Re-evaluate foundational assumptions or escalate to the user.

---

## 4. Review & Finish

### A. Requesting Code Review
Package the pull request or commit with:
- Summary of changes and motivating requirement.
- Exact test commands executed with terminal output proof.
- Blast-radius analysis (modules touched, potential side effects).

### B. Receiving Code Review
- Triage feedback objectively: `BLOCKER` -> `CRITICAL` -> `MAJOR` -> `MINOR`.
- Fix blockers first; never argue with deterministic linters or failing test proofs.

### C. Finishing a Development Branch
Before merging or creating the final pull request:
1. Rebase or merge latest main/target branch.
2. Run full test suite (`python -m unittest discover tests`).
3. Verify `git status` is clean with zero leftover debug logs or scratch artifacts.
4. Prune temporary branches or worktrees.
