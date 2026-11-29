# Security Auditing, E2E Testing & Conversion Optimization

Synthesized from **trailofbits/skills**, **webapp-testing**, and **coreyhaines31/marketingskills**. Bridges elite application security auditing, synthetic browser testing, and high-conversion product positioning.

---

## 1. Differential Security Review & Variant Analysis (Trail of Bits)

When evaluating pull requests, diffs, or architecture designs, conduct systematic security audits:

### A. Taint Analysis & Input Boundaries
- Trace every external input (HTTP headers, query params, request bodies, webhook payloads) from entry to sink.
- Ensure all parameters pass through strict runtime schemas (Zod, Valibot, Pydantic) before entering database queries, file systems, or process executions.

### B. Variant Analysis (Bug Pattern Hunting)
- When a bug or vulnerability is identified in module A, **do not stop at fixing module A**.
- Conduct a codebase-wide variant search across all modules using Semgrep/AST pattern matching to locate identical structural vulnerabilities.

### C. Authorization & Privileged Escapes
- Verify that every multi-tenant mutation checks user tenant ownership, not merely authentication state.
- Check for Insecure Direct Object References (IDOR): Can User A access `/api/documents/doc-123` if `doc-123` belongs to User B?

---

## 2. End-to-End Synthetic User Testing (webapp-testing)

Unit tests verify functions in isolation; synthetic journeys verify real user value.

### A. Playwright Critical Path Journey
Always maintain automated Playwright journeys covering the primary user lifecycle:
```typescript
test("complete critical user onboarding journey", async ({ page }) => {
  // 1. Visit landing page
  await page.goto("/");
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();

  // 2. Open auth dialog & register
  await page.getByRole("button", { name: /get started/i }).click();
  await page.getByLabel("Email").fill("test@example.com");
  await page.getByLabel("Password").fill("P@ssw0rd123!");
  await page.getByRole("button", { name: /create account/i }).click();

  // 3. Verify workspace redirect
  await page.waitForURL("/dashboard");
  await expect(page.getByText("Welcome to your workspace")).toBeVisible();
});
```

### B. Accessibility & Axe Auditing
Run automated axe-core audits within Playwright to guarantee zero WCAG 2.1 AA violations on critical views.

---

## 3. Product Marketing Context & Conversion Optimization (Corey Haines)

Code is only useful if users understand and adopt it. Enforce the **Product Marketing Context**:

### A. Value Proposition Above the Fold
- **What is it?** Clear category definition in the first 5 seconds.
- **Who is it for?** Explicit target persona callout.
- **What problem does it solve?** Concrete pain point relief, not generic platitudes.
- **Formula:** `[Product Name] helps [Target Persona] achieve [Desired Outcome] without [Primary Pain Point].`

### B. High-Conversion Copywriting Framework (PAS & AIDA)
1. **Problem (P):** Articulate the user's current manual frustration with exact practitioner vocabulary.
2. **Agitation (A):** Highlight the cost of inaction (lost revenue, debugging fatigue, security breach).
3. **Solution (S):** Present the automated, elegant solution with concrete visual proof.
