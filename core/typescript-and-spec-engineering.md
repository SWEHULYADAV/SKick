# TypeScript Wizardry & Matt Pocock Engineering Spine

Structured specification, domain modeling, and type-safety methodology synthesized from **Matt Pocock's Skills & Total TypeScript** (`mattpocock/skills`). Eliminates "vibe coding" in favor of disciplined idea-to-ship workflows and rock-solid TypeScript architecture.

---

## 1. The Idea-to-Ship Engineering Spine

Never jump straight into writing unverified code. Follow the 6-stage pipeline:

```text
IDEA / FEATURE REQUEST
        │
        ├──► Phase 1: Grill with Docs (/grill-with-docs)
        │         └── Interrogate assumptions against first-party documentation.
        │         └── Identify edge cases, state management gotchas, and breaking changes.
        │
        ├──► Phase 2: Technical Specification (/to-spec)
        │         └── Produce unambiguous technical spec: contracts, schemas, and invariants.
        │
        ├──► Phase 3: Atomic Task Tickets (/to-tickets)
        │         └── Deconstruct into independent, testable ticket slices.
        │
        ├──► Phase 4: Codebase Wayfinding (/wayfinder)
        │         └── Map architectural seams, frontiers, and boundaries before refactoring.
        │
        ├──► Phase 5: Type-Safe Implementation (/implement)
        │         └── Execute using TDD and zero-compromise type ergonomics.
        │
        └──► Phase 6: Pull Request & Blast Radius (/pr)
                  └── High-signal PR format with risk analysis, test proofs, and visual evidence.
```

---

## 2. Interactive Alignment & Productivity Protocols

### A. Grill Me (`/grill-me`)
When requirements contain ambiguity or unstated assumptions:
- Conduct a relentless interactive interview.
- Ask targeted multi-choice questions probing edge cases, failure recovery, caching limits, and scale expectations before writing a single line of implementation.

### B. Asynchronous Stakeholder Questionnaire (`/to-questionnaire`)
When architectural decisions require external stakeholder consensus:
- Generate a self-contained Markdown questionnaire.
- Structure each question with: Context, Recommended Option, Alternatives with Pros/Cons, and Blast Radius.

### C. Persistent Context Handoff (`/handoff`)
To ensure zero context loss across agent sessions or token compaction:
- Summarize: High-level goal, verified completed items, uncommitted working tree state, known blockers, and immediate next 3 actions.

### D. Cognitive Realignment (`/wait-what`)
When instructions contradict the existing codebase or previous decisions:
- Pause immediately. Contrast the user's latest statement with codebase reality.
- Present the contradiction neutrally with evidence before proceeding.

---

## 3. Domain Modeling & Architectural Seams

### A. Ubiquitous Language & Domain Glossary (`/domain-modeling`)
- Define explicit domain vocabulary before writing types.
- Ensure every entity name matches real business concepts, preventing confusing abstractions.

### B. Clean Seam Architecture (`/improve-codebase-architecture`)
- Identify natural seams in the code: modules with single responsibility, explicit input/output boundaries, and decoupled side effects.
- Refactor across seams incrementally, never performing sprawling codebase-wide rewrites in one pass.

---

## 4. Matt Pocock's Total TypeScript Rules

Writing robust TypeScript requires treating types as runtime contract verifiers, not superficial annotations:

### Rule 1: Use `satisfies` Instead of Type Annotations
Prevent type widening while still enforcing schema conformance:
```typescript
// ❌ BAD: Widens color values to string, losing autocomplete and literal types
const theme: Record<string, string> = { primary: "#0070f3", secondary: "#7928ca" };

// ✅ GOOD: Validates schema while preserving exact literal types
const theme = {
  primary: "#0070f3",
  secondary: "#7928ca",
} satisfies Record<string, string>;
// theme.primary is '#0070f3', not string!
```

### Rule 2: Branded Types to Prevent Primitive Obsession
Prevent accidentally passing an `AccountId` where a `UserId` is expected:
```typescript
declare const brand: unique symbol;
type Brand<T, TBrand> = T & { readonly [brand]: TBrand };

export type UserId = Brand<string, "UserId">;
export type OrderId = Brand<string, "OrderId">;

function cancelOrder(userId: UserId, orderId: OrderId) { /* ... */ }
```

### Rule 3: Discriminated Unions Over Optional Bags
Eliminate invalid intermediate states by modeling state transitions as disjoint unions:
```typescript
// ❌ BAD: Impossible states possible (e.g., loading=false, data=null, error=null)
interface State<T> {
  isLoading: boolean;
  data?: T;
  error?: Error;
}

// ✅ GOOD: Exactly one valid state at any instant
type State<T> =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; error: Error };
```

### Rule 4: Exhaustiveness Checking with `never`
Ensure every possible enum/union branch is handled at compile time:
```typescript
function handleState(state: State<string>): string {
  switch (state.status) {
    case "idle": return "Ready";
    case "loading": return "Loading...";
    case "success": return `Data: ${state.data}`;
    case "error": return `Error: ${state.error.message}`;
    default: {
      const _exhaustiveCheck: never = state;
      throw new Error(`Unhandled state: ${_exhaustiveCheck}`);
    }
  }
}
```

### Rule 5: Zero Blind Type Casting (`as any` / `as unknown as T`)
- Never use `as any` to silence compiler errors.
- Use Zod, Valibot, or custom Type Predicates (`value is T`) to validate unverified external JSON payloads before trusting them in domain code.

---

## 5. Spec Interrogation Checklist (Grill with Docs)

Before approving any architectural plan, verify:
1. **Source of Truth:** Is every state property owned by a single source, or is state duplicated across components?
2. **Error Boundary:** Does every asynchronous operation have a typed failure path?
3. **Data Invariants:** Are boundary constraints (e.g., `positive integer`, `RFC 3339 timestamp`) enforced at the type level or input boundary?
4. **Bundle Footprint:** Does the proposed implementation avoid pulling massive dependencies when modern native APIs suffice?
