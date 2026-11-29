# Superpowers Engineering Protocol

Inspired by the [obra/superpowers](https://github.com/obra/superpowers) methodology created by Jesse Vincent. This module enforces strict software engineering discipline, eliminates AI momentum-driven guesswork, and mandates test-driven execution.

---

## 1. The Systematic Debugging Protocol

AI agents frequently fall into **trial-and-error momentum**: modifying code blindly, introducing regressions, and guessing root causes. This protocol strictly replaces guesswork with evidence-based debugging.

```text
OBSERVE ERROR -> REPRODUCE -> ISOLATE & TRACE -> FORMULATE HYPOTHESIS -> MINIMAL SURGICAL FIX -> VERIFY & REGRESSION TEST
```

### Phase 1: Minimal Reproduction (Before Editing Code)
- Never change production code based on a stack trace alone.
- First create a minimal reproduction script or automated unit test that triggers the exact bug reliably with a single command.
- If reproduction is non-deterministic (e.g. race condition, network timeout), instrument the code with targeted logging to capture the exact state transitions.

### Phase 2: Trace & State Isolation
- Inspect the data flow upstream of the failure point.
- Verify variable types, nullability, boundary values, and asynchronous sequence.
- Distinguish between the **symptom** (e.g., `NullReferenceException` at line 84) and the **cause** (unvalidated state transition at line 22).

### Phase 3: Single Hypothesis Testing
- State the exact hypothesis before making an edit: *"The bug occurs because function X returns None when input Y has empty whitespace."*
- Change **one variable or logic block at a time**. Multi-variable edits obscure causality.

### Phase 4: Surgical Fix
- Write the minimum necessary lines of code to fix the root cause.
- Avoid sweeping refactors or unnecessary dependency additions while fixing a specific bug.

### Phase 5: The Braking Rule (Hard Guardrail)
- **Max 3 Attempts Rule:** If a proposed fix fails 3 consecutive times, **STOP IMMEDIATELY**.
- Do not compound errors by guessing further. Step back, re-evaluate assumptions, inspect architecture, or ask the developer for clarification.

---

## 2. Test-Driven Development (Agent TDD)

Writing code before tests creates unverified assumptions. Agent TDD mandates the **RED-GREEN-REFACTOR** lifecycle for every feature and bugfix.

### Step 1: RED (Failing Test First)
- Write a focused test defining the expected behavior or bug reproduction.
- Run the test suite and confirm:
  1. The test **fails**.
  2. The test fails **for the expected reason** (matching the targeted feature/bug), not due to a syntax or import error.

### Step 2: GREEN (Minimal Implementation)
- Write the absolute minimum production code required to make the failing test pass.
- Resist premature optimization, gold-plating, or writing unrequested features.
- Run the test suite: verify it turns **green**.

### Step 3: REFACTOR (Clean Code)
- Clean up duplication, improve variable names, and adhere to architecture patterns.
- Ensure all tests remain **green** after each refactoring step.

---

## 3. Pull Request & Verification Quality Gate

Before declaring any engineering task complete:
1. **Full Test Suite Verification:** Run all unit and integration tests locally. Zero failing tests allowed.
2. **Diff Review:** Inspect `git diff` to ensure no debug statements, unintended formatting changes, or secret credentials are left behind.
3. **Evidence Log:** Provide the exact test command executed and its passing output in the final report.
