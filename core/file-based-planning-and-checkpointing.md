# File-Based Planning & Checkpoint Resilience

Methodology synthesized from **OthmanAdi/planning-with-files** and **obra/superpowers**. Eliminates context rot, survives token compaction, tool crashes, and explicit session resets (`/clear`) by anchoring agent plans to persistent disk files.

---

## 1. The Ephemeral Memory Anti-Pattern

Large language models suffer from catastrophic state decay when plans are kept only in chat messages:
- Context compaction summarizes and truncates earlier steps.
- Tool errors or session disconnects erase execution frontiers.
- **The Core Invariant:** *Never rely solely on transient conversational memory for multi-step engineering tasks.*

---

## 2. Persistent Disk Plan Contract (`.skick/plan.md`)

At the start of any multi-step task, initialize or inspect a persistent file at `.skick/plan.md`:

```markdown
# Engineering Task Plan: [Task Title]

- **Status:** [IN_PROGRESS | AWAITING_VERIFICATION | COMPLETE]
- **Current Phase:** Phase 2 of 4
- **Working Branch:** `feature/auth-sessions`
- **Last Verified Test:** `python -m unittest tests/test_auth.py` (Passed 0 errors)

---

## Step Ledger

- [x] **Step 1: Database Migration**
  - Target: `supabase/migrations/20261129_auth.sql`
  - Evidence: Schema applied locally; tables verified.
- [ ] **Step 2: Server Action & Session Token (IN PROGRESS)**
  - Target: `app/actions/auth.ts`
  - Verification: `npm run test:auth`
- [ ] **Step 3: UI Login Dialog & Form State**
  - Target: `components/auth/login-dialog.tsx`
- [ ] **Step 4: End-to-End Playwright Journey**
  - Target: `e2e/auth.spec.ts`

---

## Checkpoint & Rollback State
- **Last Clean Git Commit:** `a1b2c3d`
- **Known Blockers:** None
```

---

## 3. The 3-Rule File Planning Loop

1. **Read Before Act:** At the beginning of each turn, read `.skick/plan.md` to re-ground the agent in the objective and active step.
2. **Atomic Step Update:** As soon as a step is implemented and verified by a test command, immediately edit `.skick/plan.md` to mark it complete `[x]` with its passing test evidence.
3. **Deterministic Completion Gate:** Never report "Task Complete" until all steps in `.skick/plan.md` are marked complete with observed test proof.

---

## 4. Multi-Agent Baton Passing

When coordinating subagents (Stitch Loop / Superpowers parallel dispatch):
- Pass the path to `.skick/plan.md` as the shared execution ledger.
- Each subagent reads the file, identifies its assigned ticket, executes using TDD, writes its verified finding back to the file, and exits cleanly.
- Prevents redundant work and race conditions across autonomous workers.
