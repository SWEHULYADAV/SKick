# File-Based Planning, Checkpointing & Spec-Driven Execution

Synthesis of **OthmanAdi/planning-with-files**, **obra/superpowers**, **humanlayer/skills**, and **mattpocock/skills**. Eliminates context rot, survives token compaction, tool crashes, and explicit session resets (`/clear`) by anchoring agent plans, execution DAGs, and verification checkpoints to persistent disk files.

---

## 1. The Ephemeral Memory Anti-Pattern & Context Rot

Large language models suffer from catastrophic state decay when plans are kept only in chat messages:
- Context compaction summarizes and truncates earlier technical steps.
- Tool errors or session disconnects erase execution frontiers and active hypotheses.
- Subagents lose synchronization when communicating purely over conversational threads.
- **The Core Invariant:** *Never rely solely on transient conversational memory for multi-step engineering tasks.*

---

## 2. The 4-Phase Idea-to-Ship Spec Spine

Every non-trivial engineering initiative advances through 4 structured, disk-checkpointed phases:

```mermaid
flowchart LR
    A["Phase 1: /spec"] --> B["Phase 2: /breakdown"]
    B --> C["Phase 3: /execute"]
    C --> D["Phase 4: /verify"]
```

### Phase 1: `/spec` — Architectural Contract & Non-Goals
- Formalize the RFC before modifying any source code:
  - **Problem Statement:** What is broken or missing?
  - **Success Criteria:** Measurable observable outcomes (test commands, latency limits, UX flows).
  - **Non-Goals:** What is explicitly out of scope?
  - **Architectural Decision Record (ADR):** Why this stack/pattern over alternatives?
  - **Threat Model:** Security trust boundaries, authentication impacts, data exposure risks.

### Phase 2: `/breakdown` — Dependency DAG & Atomic Waves
- Break the spec into atomic, bite-sized tasks (each executable in 2 to 5 minutes).
- Construct a Directed Acyclic Graph (DAG) separating sequential bottlenecks from parallel branches:
  - **Wave 1 (Foundation):** Database migrations, domain types, interface contracts.
  - **Wave 2 (Core Logic - Parallel):** Business logic, services, server actions, background workers.
  - **Wave 3 (Surface - Parallel):** UI components, API routes, event listeners.
  - **Wave 4 (End-to-End):** Integration journeys, E2E specs, load testing.

### Phase 3: `/execute` — Isolated TDD & The 3-Attempt Braking Rule
- Execute each atomic task inside an isolated environment (git branch or `git worktree`).
- Follow strict RED-GREEN-REFACTOR:
  1. Write failing test reproducing the ticket.
  2. Implement minimum code to turn the test green.
  3. Refactor under green tests.
  4. Create an atomic git commit per step (`feat(auth): add refresh token mutex`).
- **The 3-Attempt Braking Rule:**
  - If a step fails test verification **3 consecutive times**, **STOP IMMEDIATELY**.
  - Do not keep guessing or compounding code changes.
  - Step back, revert the failed attempt diff, re-read the error mechanism, and trigger **Dynamic Replanning**.

### Phase 4: `/verify` — Holistic Integration & Performance Budgets
- Execute complete test matrix across the integration surface:
  - Unit test suite: 100% passing.
  - E2E Playwright user journey: zero regressions.
  - Web Performance budget: Core Web Vitals (LCP < 2.5s, INP < 200ms, CLS < 0.1).
  - Security audit: RLS policies, input sanitization, zero unauthenticated endpoints.

---

## 3. Persistent Disk Plan Contract (`.skick/plan.md`)

At the start of any multi-step task, initialize or update `.skick/plan.md`:

```markdown
# Engineering Task Plan: [Task Title]

- **Status:** [IN_PROGRESS | AWAITING_HITL | BLOCKED | COMPLETE]
- **Current Phase:** Phase 2 of 4 (Breakdown & Execution)
- **Active Wave:** Wave 2 (Core Logic)
- **Working Branch / Worktree:** `worktrees/auth-refresh`
- **Last Verified Test:** `npm run test:auth` (14 passed, 0 failed in 1.4s)
- **Last Clean Git Commit:** `e4a7b9c`

---

## Step Ledger

### Wave 1: Database & Schema
- [x] **Step 1.1: Migration for Token Mutex**
  - Target: `supabase/migrations/20261129_token_mutex.sql`
  - Evidence: Local DB migration applied; table verified with `psql`.
  - Commit: `a1b2c3d`

### Wave 2: Server Implementation & Synchronization
- [x] **Step 2.1: Mutex Lock Service**
  - Target: `src/auth/mutex-service.ts`
  - Evidence: `npm run test:mutex` (Passed 6 unit tests).
  - Commit: `b2c3d4e`
- [ ] **Step 2.2: Token Refresh Action (IN PROGRESS)**
  - Target: `src/auth/token-refresh.ts`
  - Verification Command: `npm run test:token-refresh`
  - Attempt: 1 of 3

### Wave 3: UI & Surface Integration
- [ ] **Step 3.1: Session Recovery Toast & Re-Auth Dialog**
  - Target: `components/auth/session-dialog.tsx`
  - Verification: `npm run test:components`

### Wave 4: End-to-End Validation
- [ ] **Step 4.1: Playwright Multi-Tab Token Collision Journey**
  - Target: `e2e/auth-concurrent-refresh.spec.ts`
  - Verification: `npx playwright test e2e/auth-concurrent-refresh.spec.ts`

---

## Checkpoint & Rollback State
- **Safe Rollback Ref:** `git reset --hard b2c3d4e`
- **Active Blockers / Obstacles:** None
```

---

## 4. Human-in-the-Loop (HITL) & RPI Governance

Synthesized from **HumanLayer**:
- Follow the **RPI Protocol**: **R**esearch $\rightarrow$ **P**lan $\rightarrow$ **I**mplement.
- Never transition from Planning to Implementation without human consensus on destructive or irreversible actions.

### Mandatory HITL Approval Gates:
The agent MUST pause execution, set status to `AWAITING_HITL`, and ask for human confirmation before:
1. Deleting files or dropping database tables/columns.
2. Modifying production infrastructure, DNS, or deployment configurations.
3. Editing live payment gateways, billing plans, or Stripe webhook handlers.
4. Performing force-pushes (`git push --force`) or rebasing shared public branches.
5. Accessing or rotating live production API keys and secrets.

---

## 5. Dynamic Obstacle & Assumption-Breaker Replanning

When an unexpected runtime failure or broken assumption occurs:
1. **Immediate Halt:** Do not guess code edits or run circular commands.
2. **Log Obstacle to Disk:** Mark the current step as `BLOCKED` in `.skick/plan.md` and append the raw error output.
3. **Formulate Competing Hypotheses:** Document Hypothesis A vs Hypothesis B.
4. **Reconstruct Downstream DAG:** Re-order or replace blocked steps with a minimal isolation spike.
5. **Resume Execution:** Once the spike confirms the fix, update the step ledger to `IN_PROGRESS` and resume the TDD loop.

---

## 6. Multi-Agent Baton Passing & Worktree Isolation

When coordinating multiple autonomous subagents:
- **Shared Ledger:** Every worker reads and writes exclusively to `.skick/plan.md`.
- **Worktree Isolation:** Each worker runs in an independent git worktree (`git worktree add ../agent-worker-1 branch-step-2`).
- **Atomic Commits:** When a worker finishes a step, it verifies tests locally, commits the code, updates `.skick/plan.md` to `[x]` with test evidence, and notifies the coordinator.
- **Race Condition Prevention:** Steps assigned to different workers must belong to independent dependency branches in the DAG.

---

## 7. Deterministic Completion Gate

- An engineering initiative is **never** complete based on an agent's self-assessment or conversational statement.
- The **Deterministic Completion Gate** requires:
  1. Every single item in `.skick/plan.md` is marked `[x]`.
  2. Each completed step contains a timestamped, passing test command execution trace.
  3. The final git commit is clean and tested across the full regression suite.
