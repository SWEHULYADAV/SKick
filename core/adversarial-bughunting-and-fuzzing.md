# Adversarial Bug Hunting, Edge-Case Fuzzing & Security Probing

Synthesized from **elementalsouls/Claude-BugHunter** and **trailofbits/skills**. Enforces proactive vulnerability discovery, boundary fuzzing, race-condition traps, and structured vulnerability reporting.

---

## 1. The Adversarial Bug Hunting Mindset

Standard testing only tests the "happy path." Bug hunting actively attacks software by generating malicious, extreme, and malformed inputs:

```text
DEFINE ATTACK SURFACE ──► BOUNDARY PROBING ──► CONCURRENCY FUZZING ──► TRIAGE & REPORT
```

---

## 2. Boundary Value & Input Fuzzing Matrix

Test all input boundaries against the canonical edge-case attack vectors:

### A. Numeric & Mathematical Boundaries
- `0`, `-1`, `1`
- `MAX_INT` ($2^{31}-1$, $2^{63}-1$), `MIN_INT` (Integer overflow/underflow)
- `NaN`, `Infinity`, `-Infinity`, floating point precision errors (`0.1 + 0.2 !== 0.3`)
- Division by zero traps

### B. String & Character Boundaries
- Empty string `""`, single whitespace `" "`, extremely long strings (10,000+ chars for buffer/DoS tests)
- Unicode homoglyphs, zero-width spaces (`\u200B`), right-to-left overrides (`\u202E`)
- Null byte injections (`%00`, `\0`), unescaped quotes (`'`, `"`, `` ` ``), backslashes
- SQL injection (`' OR 1=1 --`), XSS (`<script>alert(1)</script>`), command injection (`; ls -la;`)

### C. Structural & Serialization Boundaries
- Malformed JSON / YAML (circular references, deeply nested arrays [depth > 500])
- Extra unexpected keys in request payloads (mass assignment / prototype pollution)
- Missing required fields, null values in non-nullable DTOs

---

## 3. Concurrency, Race Conditions & Timing Traps

### A. Concurrent State Mutations
- Simulate simultaneous duplicate requests to check for double-spend, double-coupon redemption, or inventory overdrafts:
  - Check whether balance verification and balance deduction happen within a single atomic database transaction (`SELECT ... FOR UPDATE` or atomic decrement).
- Concurrent map read/write traps in Go or multi-threaded runtimes.

### B. Deadlock & Starvation Traps
- Nested mutex locking order: Verify that all code paths acquire lock A then lock B in the exact same sequence.
- Unbuffered channel deadlocks: Ensure every producer has an active consumer or appropriate timeout channel.

---

## 4. Structured Vulnerability Disclosure Format

Every discovered bug or vulnerability must be documented systematically:

```markdown
### [VULNERABILITY REPORT]
- **Vulnerability Title:** [Short descriptive title, e.g., IDOR in Document Deletion Endpoint]
- **Severity Level:** [CRITICAL | HIGH | MEDIUM | LOW]
- **CWE / OWASP Category:** [e.g., CWE-639: Authorization Bypass Through User-Controlled Key]
- **Affected File & Line:** [path/to/file.ext#L45-L52]
- **Vulnerability Mechanism:** [Detailed explanation of why the check fails]
- **Reproduction Proof-of-Concept (PoC):** [Minimal curl command or test case that proves exploitability]
- **Remediation Diff:** [Drop-in unified diff resolving the flaw]
```
