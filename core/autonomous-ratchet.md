# Autonomous Ratchet Loop (AutoResearch Pattern)

Inspired by Andrej Karpathy's [karpathy/autoresearch](https://github.com/karpathy/autoresearch) framework. This module defines the autonomous, self-improving iteration protocol for coding agents. It mathematically guarantees **monotonic improvement** by automatically reverting changes that introduce regressions or fail benchmarks.

---

## 1. The Ratchet Concept

A mechanical ratchet turns freely in one direction but catches and locks to prevent backwards movement. In autonomous AI engineering, the **Ratchet Mechanism** ensures that the codebase only moves forward toward higher quality, never accumulating regressions.

```text
       ┌────────────────────────────────────────────────────────┐
       │                                                        │
       ▼                                                        │
┌──────────────┐     ┌──────────────┐     ┌──────────────┐      │
│   PROPOSE    │ ──► │   EXECUTE    │ ──► │   EVALUATE   │      │
│ (Single Edit)│     │(Strict Budget│     │(Obj. Metric) │      │
└──────────────┘     └──────────────┘     └──────────────┘      │
                                                 │              │
                                                 ▼              │
                                    ┌────────────────────────┐  │
                                    │ METRIC BETTER THAN     │  │
                                    │ CURRENT BEST RECORD?   │  │
                                    └────────────────────────┘  │
                                      /                    \    │
                               [ YES ]                      [ NO ]
                                 /                            \
                                ▼                              ▼
                     ┌──────────────────┐            ┌──────────────────┐
                     │   GIT COMMIT     │            │   GIT REVERT     │
                     │  (Advance Best)  │            │  (Discard Edit)  │
                     └──────────────────┘            └──────────────────┘
                                 │                             │
                                 └─────────────────────────────┘
```

---

## 2. The 4-Step Execution Cycle

### Step 1: Propose (Targeted Hypothesis)
- The agent formulates a single, testable modification (e.g. optimizing an algorithm, tightening an interface, improving test coverage, or fixing a bug).
- The change is applied as an isolated edit. Multi-concept sprawl is prohibited.

### Step 2: Execute (Bounded Resource & Time Budget)
- Run the build, test suite, or benchmark command with an explicit timeout.
- Unbounded runs, infinite loops, or hanging processes trigger an immediate kill signal.

### Step 3: Evaluate (Objective Metric Calculation)
- Extract verifiable numerical metrics rather than subjective impressions:
  - Unit test pass count ($N_{\text{pass}}$).
  - Benchmark execution latency or memory consumption.
  - Test coverage percentage.
  - Linter or type checker error count.

### Step 4: Ratchet (Commit or Instant Revert)
- **Condition 1 (Better Metric & Zero Test Failures):**
  - Commit the change immediately to git:
    ```bash
    git commit -am "opt: improve performance metric from X to Y"
    ```
  - Update the baseline score. The ratchet advances.
- **Condition 2 (Regressed Metric, Error, or Failure):**
  - Discard the change immediately:
    ```bash
    git checkout -- .
    ```
  - Log the failure reason into the experiment trace and proceed to the next hypothesis.

---

## 3. Invariants & Safety Guardrails

1. **Clean Workspace Baseline:** Every experiment starts from a clean `git status`.
2. **Deterministic Reversion:** If an experiment fails to execute or crashes the runtime, the rollback command MUST execute reliably.
3. **No Accumulating Debt:** Never leave broken, commented-out, or half-working code in the working tree.
