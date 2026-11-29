# Enterprise AI Code Review Engine

Enterprise-scale code review methodology synthesized from **Alibaba Open Code Review** (`alibaba/open-code-review`). Combines deterministic static analysis with semantic LLM inspection to provide zero-hallucination, line-targeted diff feedback.

---

## 1. The Dual-Engine Hybrid Architecture

Pure LLM reviews produce high rates of hallucinated bugs and stylistic bikeshedding. Pure linters miss semantic business logic flaws. This engine combines both:

```text
DIFF / PULL REQUEST
       │
       ├──► Phase 1: Deterministic Static Pipeline (Linters, AST, Security Scanners)
       │         └── Filters known patterns (secrets, NPEs, syntax, type errors)
       │
       └──► Phase 2: Semantic Agent Reasoning (Architecture, Concurrency, Performance)
                 └── Analyzes inter-module contracts, edge cases, and runtime behavior
       │
OUTPUT: Consolidated, Line-Targeted Actionable Review Ledger
```

---

## 2. Multi-Vector Review Taxonomy

Every code change must be evaluated across five core engineering vectors:

### A. Null Safety & Boundary Conditions
- Unchecked nullable accesses / potential NullPointerExceptions (NPE).
- Missing optional chaining or default fallback values.
- Array / slice index out-of-bounds risks without length checks.
- Empty collection edge cases.

### B. Concurrency & Thread Safety
- Non-atomic read-modify-write compound operations on shared mutable state.
- Unsynchronized access across goroutines / worker threads.
- Deadlock hazards in nested lock acquisition.
- Unbounded queue growth and missing backpressure controls.

### C. Security & OWASP Vulnerabilities
- Injection flaws: Unsanitized SQL, shell command execution, LDAP, or template injection.
- Cross-Site Scripting (XSS) and Server-Side Request Forgery (SSRF).
- Hardcoded secrets, API keys, or private tokens in source code.
- Insecure direct object references (IDOR) and missing RBAC checks.

### D. Performance & Resource Management
- N+1 database query patterns inside loops.
- Unindexed database queries against high-cardinality tables.
- Unclosed file handles, database connections, or socket leaks.
- Blocking synchronous I/O operations inside event loops or reactive threads.

### E. API Contract & Backward Compatibility
- Breaking schema changes in public endpoints without versioning.
- Removed or renamed fields in serialized DTOs/Protobufs.
- Stale database migrations that fail in multi-instance rolling deployments.

---

## 3. Strict Severity Classification

All review comments must be categorized with unambiguous severity levels:

| Severity | Definition | Merge Gate Policy |
| :--- | :--- | :--- |
| **`BLOCKER`** | Active security vulnerability, data loss risk, guaranteed crash/NPE. | **Strictly blocks merge.** Must be resolved before CI passes. |
| **`CRITICAL`** | Race condition, major memory leak, unindexed heavy query, broken API contract. | Requires explicit sign-off or immediate fix. |
| **`MAJOR`** | Missing error handling, unhandled edge cases, lack of test coverage for new branch. | Strongly recommended fix. |
| **`MINOR`** | Non-blocking cleanups, naming improvements, micro-optimizations. | Advisory only; non-blocking. |

---

## 4. Structured Feedback Format

Never write vague conversational nitpicks. Every review observation must provide:
1. **File & Line Anchor:** Exact file path and line numbers (`path/to/file.ext#L42-L46`).
2. **Severity Tag:** `[BLOCKER]`, `[CRITICAL]`, `[MAJOR]`, or `[MINOR]`.
3. **Problem Statement:** Concise explanation of the failure mode.
4. **Concrete Diff Fix:** Drop-in code snippet showing the exact replacement.

```markdown
### [CRITICAL] Race Condition in Concurrent Cache Invalidation
**Location:** [cache/store.go#L84-L91](file:///cache/store.go#L84-L91)
**Issue:** `cacheMap[key]` is read and deleted across multiple goroutines without holding the mutex lock, leading to concurrent map read/write panics in Go.

```diff
- delete(s.cacheMap, key)
+ s.mu.Lock()
+ delete(s.cacheMap, key)
+ s.mu.Unlock()
```
