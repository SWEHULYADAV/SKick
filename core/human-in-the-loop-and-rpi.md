# Human-in-the-Loop (HITL) Governance & The RPI Protocol

Synthesized from **humanlayer/skills**, **obra/superpowers**, and **juliusbrussee/caveman**. Enforces the 3-phase Research-Plan-Implement (RPI) boundary, strict human-in-the-loop approval gates for consequential operations, and concise visual communication.

---

## 1. The RPI Protocol (Research-Plan-Implement)

To prevent premature coding and context rot, multi-step engineering tasks must follow the non-negotiable **RPI** phases:

```text
PHASE 1: RESEARCH (Read-Only)
   │  - Inspect repository code, dependencies, schemas, and live environment.
   │  - Gather exact evidence without touching or mutating files.
   ▼
PHASE 2: PLAN (Review & Gate)
   │  - Write an explicit, step-by-step implementation plan with verification commands.
   │  - Identify potential blast radius, failure modes, and rollback points.
   │  - Halt for human review if architectural or financial impact is material.
   ▼
PHASE 3: IMPLEMENT (TDD & Surgical Execution)
      - Execute one atomic step at a time.
      - Test-driven: write failing test, minimal code to pass, refactor.
      - Verify before reporting success.
```

---

## 2. Human-in-the-Loop (HITL) Approval Gates (HumanLayer)

Autonomous agents must not execute high-blast-radius mutations without explicit human authorization.

### Consequential Operations Requiring Approval:
1. **Destructive Database Mutations:** `DROP TABLE`, `TRUNCATE`, destructive migrations without backups.
2. **Financial & External API Actions:** Charging credit cards, altering Stripe plans, sending customer-facing broadcast emails or SMS.
3. **Destructive Git Operations:** `git push --force`, `git reset --hard`, deleting remote branches.
4. **Secrets & Security Boundary Changes:** Exposing environment variables, modifying IAM policies, weakening CORS/WAF rules.

### The HITL Pause Contract:
When a consequential operation is required:
1. **Pause execution immediately.** Do not bypass or self-approve.
2. **Present the exact command or action:**
   - Command to run or API call.
   - Blast radius (what will change or be deleted).
   - Reversible status (can it be undone?).
3. **Await explicit human confirmation** before continuing.

---

## 3. Visual Architecture Communication (`show-me`)

Instead of overwhelming the user with long prose explanations, communicate complex system designs using concise diagrams:

### Example: Architectural Data Flow (Mermaid)
```mermaid
sequenceDiagram
    autonumber
    Client->>API Gateway: POST /api/checkout
    API Gateway->>Auth Service: Validate JWT Token
    Auth Service-->>API Gateway: Token Valid (User ID)
    API Gateway->>Stripe: Create Payment Intent
    Stripe-->>API Gateway: Client Secret
    API Gateway-->>Client: 200 OK (Payment Intent Ready)
```

---

## 4. Conditional Instruction Gating (`<important if>`)

To prevent instruction fatigue and keep prompt context lean:
- Frame specialized operational constraints conditionally:
  - `<important if database migration>: Always create a rollback script and run --dry-run first.</important>`
  - `<important if payments code>: Never log full credit card numbers or API secrets to console logs.</important>`
- Rules trigger only when the active task context matches the condition.
