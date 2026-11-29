# Web Performance, Enterprise Conventions & Senior Engineering Lifecycle

Synthesized from **addyosmani/agent-skills**, **affaan-m/ECC (Enterprise Code Conventions)**, and **anthropics/skills**. Enforces senior engineering delivery pipelines, strict Core Web Vitals performance budgets, and enterprise convention compliance.

---

## 1. Addy Osmani's 6-Phase Engineering Lifecycle

Every production engineering feature must progress through the sequential quality gates:

```text
/spec ──► /plan ──► /build ──► /test ──► /review ──► /ship
```

1. **`/spec` (Problem Definition & Constraints):**
   - Define exact user requirements, non-goals, functional boundaries, and performance constraints before proposing solutions.
2. **`/plan` (Technical Architecture & Task DAG):**
   - Break down implementation into atomic steps with verified rollback points.
3. **`/build` (Disciplined Implementation):**
   - Write clean, maintainable code matching surrounding idioms without scope creep.
4. **`/test` (Automated Verification):**
   - Unit tests, integration tests, and edge-case validation. Zero failing tests allowed.
5. **`/review` (Adversarial Quality & Security Audit):**
   - Review diff against performance, security, and convention checklists.
6. **`/ship` (Production Deployment & Verification):**
   - Build artifact validation, health probe checks, and post-deployment sanity tests.

---

## 2. Core Web Vitals & JavaScript Performance Budgets

Never ship unoptimized client bundles. All web applications must meet these strict thresholds:

| Metric | Target | Failure Action |
| :--- | :--- | :--- |
| **Largest Contentful Paint (LCP)** | $\le$ 2.5s | Preload hero image (`fetchpriority="high"`), optimize font loading (`font-display: swap`), eliminate render-blocking CSS/JS. |
| **Interaction to Next Paint (INP)** | $\le$ 200ms | Break up long tasks (>50ms) using `scheduler.yield()` or Web Workers; avoid heavy synchronous React state updates on user input. |
| **Cumulative Layout Shift (CLS)** | $\le$ 0.1 | Explicit `width` and `height` on all media/images; reserve layout slots with CSS `aspect-ratio` before network assets resolve. |
| **Client Bundle Budget** | $\le$ 150KB initial JS (gzipped) | Dynamic `import()` for non-critical routes/modals; analyze bundles with `webpack-bundle-analyzer` / Turbopack stats. |

---

## 3. Enterprise Code Conventions (ECC) & Guardrails

To prevent architectural drift across multi-agent turns:

1. **Repository Invariant Enforcement:**
   - Enforce automated formatting (`prettier`, `biome`, `black`, `rustfmt`) and strict linting rules on every commit.
   - Run type checks (`tsc --noEmit`, `pyright`) with zero allowable warnings or errors.
2. **Zero Dependency Duplication:**
   - Audit `package.json` / `requirements.txt` to prevent pulling two libraries that do the same thing (e.g., `date-fns` AND `moment`, or `axios` when native `fetch` suffices).
3. **Anthropic Agent Skills Compliance:**
   - Skills must declare concise frontmatter (`name`, `description`).
   - Instructions must operate within tool authorization boundaries with zero unearned authority claims.
