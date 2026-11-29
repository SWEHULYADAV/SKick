# Code Simplification, Clean Architecture & Karpathy Guidelines

Synthesized from **reskywtf/cursor-karpathy-guidelines**, **clean-architecture / solid-principles**, and **code-simplifier / refactoring-expert**. Enforces extreme simplicity, surgical refactoring, and clean architectural separation of concerns.

---

## 1. Andrej Karpathy's Core Guidelines (cursor-karpathy-guidelines)

AI coding assistants frequently over-engineer solutions by introducing speculative abstractions, unnecessary files, and bloated configurations. Enforce Karpathy's 4 invariants:

### A. Think Before Coding
- Never guess user intent or jump into code with hidden confusion.
- State all technical assumptions explicitly.
- If an architectural choice has non-obvious trade-offs or ambiguous requirements, surface them before implementing.

### B. Simplicity First (Minimum Viable Code)
- The best code is code that does not need to exist.
- Solve the current problem with the minimum lines of straightforward code.
- **Strictly Prohibited:**
  - Speculative configurability ("we might need this setting later").
  - Single-use helper wrappers that obscure the underlying function call.
  - Premature multi-layer abstractions where a simple 10-line function suffices.

### C. Surgical Changes (Zero Collateral Damage)
- Modify *only* what is strictly necessary to solve the issue.
- Match existing repository patterns, variable naming, and indentation exactly.
- **Never "improve" unrelated adjacent code:** Do not reformat neighboring functions, rename unrelated variables, or introduce modern syntax into legacy untouched files.
- Clean up any temporary debug logs or self-created scratch files before finishing.

### D. Goal-Driven Verification
- Frame tasks around concrete, falsifiable success criteria.
- Reproduce the bug first with a test, write minimal code to resolve it, and verify the test passes.

---

## 2. Refactoring & Code Simplification Disciplines

### A. Guard Clauses Over Nested Pyramids
Flatten deep `if-else` branching into early returns:
```typescript
// ❌ BAD: Deeply nested indentation pyramid
function processOrder(order: Order | null) {
  if (order !== null) {
    if (order.isValid) {
      if (!order.isProcessed) {
        return execute(order);
      } else {
        throw new Error("Already processed");
      }
    } else {
      throw new Error("Invalid order");
    }
  } else {
    throw new Error("Order is null");
  }
}

// ✅ GOOD: Flat guard clauses with early returns
function processOrder(order: Order | null) {
  if (!order) throw new Error("Order is null");
  if (!order.isValid) throw new Error("Invalid order");
  if (order.isProcessed) throw new Error("Already processed");

  return execute(order);
}
```

### B. Dead Code & Complexity Elimination
1. Remove unused imports, variables, and unreferenced functions ruthlessly.
2. Replace hand-rolled algorithms with standard library or native platform primitives.
3. Keep cyclomatic complexity under 10 per function.

---

## 3. Clean Architecture & SOLID Principles

Decouple business logic from external frameworks, databases, and UI layers:

```text
+-------------------------------------------------------+
|                    FRAMEWORKS & DRIVERS               |
|            (Next.js, Express, Postgres, Stripe)       |
|   +-----------------------------------------------+   |
|   |             INTERFACE ADAPTERS                |   |
|   |         (Controllers, Gateways, DTOs)         |   |
|   |   +---------------------------------------+   |   |
|   |   |            APPLICATION LOGIC          |   |   |
|   |   |           (Use Cases, Commands)       |   |   |
|   |   |   +-------------------------------+   |   |   |
|   |   |   |        DOMAIN ENTITIES        |   |   |   |
|   |   |   |    (Core Invariants & Rules)  |   |   |   |
|   |   |   +-------------------------------+   |   |   |
|   |   +---------------------------------------+   |   |
|   +-----------------------------------------------+   |
+-------------------------------------------------------+
```

### The 5 SOLID Invariants:
1. **Single Responsibility (SRP):** A class or module should have one, and only one, reason to change.
2. **Open/Closed (OCP):** Open for extension, closed for modification (use polymorphism / strategies).
3. **Liskov Substitution (LSP):** Subtypes must be substitutable for their base types without altering program correctness.
4. **Interface Segregation (ISP):** Clients should not be forced to depend on interfaces they do not use (prefer small, role-specific interfaces).
5. **Dependency Inversion (DIP):** High-level domain logic must depend on abstractions (interfaces), never on concrete infrastructure details (Postgres, Redis, SDKs). Inject database repositories into services via interfaces.
