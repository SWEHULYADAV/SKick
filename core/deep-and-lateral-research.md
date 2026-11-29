# Deep, Lateral & Multi-Channel Web Research Engine

State-of-the-art methodology for web search, lateral discovery, deep investigation, and evidence verification. Eliminates search snippet hallucination, vendor echo chambers, and stale documentation traps.

---

## 1. Web Search Precision Engine

Modern search engines prioritize SEO content farms over authoritative engineering sources. Enforce strict query mechanics:

### A. The 5 Core Search Query Archetypes
1. **Exact Symbol / Trace Search:**
   - Use double quotes for exact compiler panics, error codes, or function names:
     `"fatal error: concurrent map writes"` `site:github.com`
2. **Mechanism-First Search:**
   - Search the underlying kernel, protocol, or architectural primitive rather than high-level brand names:
     `"eBPF XDP packet drop zero copy"` rather than just `"fast networking"`.
3. **SEO Filter / Negative Operator Search:**
   - Exclude low-signal content mills, auto-generated scraper blogs, and beginner tutorials:
     `query -site:medium.com -site:geeksforgeeks.org -site:w3schools.com`
4. **Primary Forge & Specification Scoping:**
   - Scope queries to authoritative documentation and code forges:
     `site:github.com/issues`, `site:docs.rs`, `site:go.dev`, `site:developer.mozilla.org`, `site:rfc-editor.org`.
5. **Temporal Freshness Bounding:**
   - Bound queries to the last 30–90 days for rapidly shifting cloud, AI, and JavaScript ecosystems to avoid deprecated APIs.

---

## 2. Lateral Research & Name-Drift Traversal

A straight query only reveals what is already known. Lateral research uncovers renamed concepts, adjacent solutions, and upstream root causes.

### A. The Name-Drift & Fork Trap
Software projects frequently rename, deprecate, split, or fork. Always traverse the naming lineage:
- Predecessor names $\rightarrow$ Canonical current name $\rightarrow$ Community forks.
- *Examples:* `babel-core` $\rightarrow$ `@babel/core`, `OpenTracing` $\rightarrow$ `OpenTelemetry`, `gorilla/mux` $\rightarrow$ `chi`.

### B. Cross-Ecosystem Lateral Analogues
When solving complex concurrency, caching, or distributed data problems:
- Inspect how other mature engineering ecosystems solve the exact same structural challenge:
  - Go (`sync.Pool` / channels) $\leftrightarrow$ Rust (`crossbeam` / `tokio`) $\leftrightarrow$ Erlang/Elixir (`OTP / GenServer`) $\leftrightarrow$ Java (`Netty / Virtual Threads`).

### C. Upstream / Downstream Lineage Traversal
- If an unexplained bug appears in a framework (e.g., Next.js, Django, FastAPI), do not stop at the framework's docs.
- Trace upstream to the underlying runtime engine (React core, Python ASGI/uvicorn, Node.js V8/libuv, Linux syscalls).

---

## 3. Deep Research & The Full Relevant Unit Invariant

### A. The Search Snippet Anti-Pattern (Strictly Prohibited)
- **Never formulate an architectural conclusion, security claim, or library recommendation based on search result snippets alone.**
- Snippets frequently omit crucial caveats, deprecation warnings, platform incompatibility matrices, and breaking version tags.

### B. The Full Relevant Unit Reading Invariant
- Once a candidate document, pull request, or source file is discovered:
  1. Open and inspect the **complete relevant section** (including footnotes, exceptions, configuration parameters, and issue discussion).
  2. Verify the exact version, publication date, and environment prerequisites.
  3. Inspect linked PR comments and commit diffs to understand maintainer intent and known limitations.

---

## 4. The Contradiction Pass & Decision-Flip Condition

Every technical recommendation must survive adversarial challenge:

### A. Seeking Negative Evidence
Before finalizing any plan, run explicit negative queries:
- `"[Tool/Library Name] known issues in production"`
- `"[Tool/Library Name] why we migrated away"`
- `"[Tool/Library Name] benchmark flaws OR limitations"`

### B. Lineage Deduplication
- If 5 blogs repeat the exact same praise or claim, trace the citations.
- If all 5 originate from a single vendor press release, treat them as **one single claim**, not 5 independent corroborating sources.

### C. The Decision-Flip Probe
Explicitly identify: *"What specific finding would immediately invalidate our recommendation?"*
- *Example:* "If Library X lacks connection pooling or does not support PostgreSQL 16 JSONB operators, we must reject it in favor of Library Y."

---

## 5. Research Evidence Ledger & Saturation Stopping Rule

Classify all collected intelligence into 4 typed categories:
1. **`FACT`:** Verified in first-party documentation, reproducible code test, or official release note.
2. **`INFERENCE`:** Logical deduction grounded in verified facts.
3. **`HYPOTHESIS`:** Working theory awaiting empirical verification.
4. **`ANECDOTE / OPINION`:** Unverified blog post, forum comment, or marketing assertion.

### Saturation Stopping Contract:
Stop research when:
1. The decision criteria and constraints are fully supported by `FACT` evidence.
2. Key contradictions are resolved and documented.
3. **Saturation reached:** Three consecutive lateral query pivots return redundant, previously analyzed sources with zero net-new decision-changing insights.
