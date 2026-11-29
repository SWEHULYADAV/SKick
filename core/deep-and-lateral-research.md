# Deep, Lateral & Multi-Channel Web Research Engine

State-of-the-art methodology for web search, lateral discovery, deep investigation, and evidence verification. Eliminates search snippet hallucination, vendor echo chambers, stale documentation traps, and the **Keyword-Mismatch Trap**.

---

## 1. Prime Objective & The Keyword-Mismatch Immunity Mandate

> **Core Objective:** Maximum research breadth + maximum relevant depth + minimum assumptions + verifiable evidence.
> 
> **The Zero-Miss Mandate:** No useful tool, repository, AI model, architectural technique, or production solution must **EVER** be missed simply because its name or project label does not match the literal keywords of the user's prompt.

When agents query only literal user keywords, they fail to discover:
- **Creative / Obscure Project Names:** (e.g., `ripgrep` for ultra-fast grep, `tokio` for async runtime, `ruff` for fast Python linting, `esbuild` for bundlers, `cva` for component variants).
- **Renamed Lineages & Forks:** (e.g., `OpenTracing` $\rightarrow$ `OpenTelemetry`, `babel-core` $\rightarrow$ `@babel/core`, `gorilla/mux` $\rightarrow$ `chi`).
- **Mechanism-Level Equivalents:** Searching for `"eBPF XDP zero-copy packet filter"` instead of high-level `"firewall"`.
- **Cross-Ecosystem Analogues:** Inspecting how other languages solve the exact structural problem (Go channels $\leftrightarrow$ Rust tokio $\leftrightarrow$ Erlang OTP supervisor trees).

---

## 2. Search Query Archetypes & Precision Mechanics

Modern search engines prioritize SEO content farms over authoritative engineering sources. Enforce strict query mechanics:

1. **Exact Symbol / Trace Search:**
   - Use double quotes for exact compiler panics, error codes, or function names:
     `"fatal error: concurrent map writes"` `site:github.com`
2. **Mechanism-First Search:**
   - Search the underlying kernel, protocol, or architectural primitive rather than high-level brand names:
     `"eBPF XDP packet drop zero copy"` rather than just `"fast networking"`.
3. **Negative Operator Search:**
   - Exclude low-signal content mills, auto-generated scraper blogs, and beginner tutorials:
     `query -site:medium.com -site:geeksforgeeks.org -site:w3schools.com`
4. **Primary Forge & Specification Scoping:**
   - Scope queries to authoritative documentation and code forges:
     `site:github.com/issues`, `site:docs.rs`, `site:go.dev`, `site:developer.mozilla.org`, `site:rfc-editor.org`.
5. **Temporal Freshness Bounding:**
   - Bound queries to the last 30–90 days for rapidly shifting cloud, AI, and JavaScript ecosystems to avoid deprecated APIs.

---

## 3. Lateral Research & Name-Drift & Fork Trap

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

## 4. The Comprehensive 17+ Channel Discovery Matrix

SKick systematically evaluates candidate channels across the complete software and technical universe:

| Source Family | Primary Focus & Assets | Lateral & Discovery Tactics | Caveats & Anti-Patterns |
| :--- | :--- | :--- | :--- |
| **GitHub** | Repositories, source code, issues, PRs, forks, releases, hidden gems | Symbol searches, fork trees, maintainer commits, linked discussions | Indexed search is non-exhaustive; verify canonical refs |
| **GitLab / Bitbucket / Codeberg** | Alternative repositories, self-hosted forges, independent implementations | Mirror repos, community forks, enterprise-friendly ports | Lesser SEO ranking does not mean lower code quality |
| **Hugging Face** | AI models, datasets, Spaces demos, model weights, task tags | Architecture variants (e.g. GGUF quants), analogous model families | Model card claims require independent evaluation |
| **Kaggle / OpenML / Zenodo** | Datasets, notebooks, competition winning solutions, benchmarks | Notebook data pipelines, ablation studies, feature engineering | Check license, data leakage, and train/test splits |
| **Search Engines (Google, Bing)** | Direct indexing, `site:` filters, exact phrase matching | Negative filtering (`-site:`), mechanism search, temporal filters | Rankings and SEO snippets are discovery leads, not facts |
| **Reddit & Hacker News** | Community experiences, real-world complaints, postmortems | Subreddits (r/programming, r/webdev), "why we left X" threads | Practitioner opinions require technical verification |
| **Technical Forums & Discourse** | Undocumented workarounds, framework edge-case discussions | Core maintainer replies, beta test threads, migration caveats | Workarounds may predate newer canonical APIs |
| **Stack Overflow / Stack Exchange** | Exact error traces, compiler panics, specific failure symptoms | Linked duplicate questions, alternative answers, version diffs | Accepted answers can be obsolete for modern framework versions |
| **Research Papers (arXiv, Scholar)** | Foundational algorithms, formal proofs, benchmarks, ablations | Citation snowballing (forward/backward), negative results | Preprints need validation; claims may lack production code |
| **Official Documentation & Standards** | Primary APIs, SDKs, RFCs (IETF), W3C/WHATWG, MDN Web Docs | Deprecation notices, parameter footnotes, configuration limits | Vendor docs often omit edge cases or third-party conflicts |
| **Engineering Blogs & Postmortems** | Deep production postmortems, maintainer implementation notes | Company engineering blogs (Netflix, Uber, Discord, Cloudflare) | Distinguish objective postmortems from vendor marketing |
| **Technical Newsletters & Podcasts** | Curated tooling, emerging open-source releases, deep interviews | Audio transcripts, speaker demo links, issue archives | Verify current project activity and license health |
| **YouTube & Conference Talks** | Architectural talks (Strange Loop, FOSDEM, GopherCon), demos | Video timestamps, speaker slides, linked GitHub repos | Video titles can be promotional; inspect demo code |
| **Technical Books & O'Reilly** | Fundamental distributed systems, kernel internals, clean code | Bibliographies, historical patterns, foundational theorems | Verify applicability against modern runtime versions |
| **Web Archives (Wayback Machine)** | Discontinued, archived, or rebranded projects | Predecessor documentation, removed features, original rationale | Historical data must not be assumed valid today |
| **Benchmark Platforms & Sweeps** | Independent speed, throughput, memory, and accuracy comparisons | Reproducible test harnesses, CI runners, benchmark suites | Hardware specs and workload parameters must be identical |
| **Cybersecurity DBs (CVE, OSV, CISA)** | Known vulnerabilities, advisories, exploit vectors, patches | Affected version ranges, patch commit diffs, CWE patterns | Advisory descriptions require validation against project code |
| **Registries (PyPI, npm, crates.io)** | Package dependencies, version release history, licenses | Transitive dependencies, alternative libraries, maintainer info | Supply-chain provenance and deprecation flags matter |

---

## 5. The 8 Operational Research Pillars

```mermaid
flowchart TD
    A["User Task"] --> B["1. Direct Research (Exact Keywords)"]
    A --> C["2. Lateral Research (Name-Drift & Terminology Lattice)"]
    B --> D["3. Deep Reading (Full Relevant Unit Invariant)"]
    C --> D
    D --> E["4. Source-Code Verification (Actual Files & Tests)"]
    E --> F["5. Latest Verification (30-Day Freshness & Commits)"]
    F --> G["6. Cross-Verification (Lineage Deduplication)"]
    G --> H["7. Adversarial Research (Contradiction Pass)"]
    H --> I["8. Gap Analysis (Coverage Ledger & Saturation)"]
```

### Pillar 1: Direct Research
- Search using exact compiler panics, error codes, and explicit user requirements using double quotes:
  `"fatal error: concurrent map writes"` `site:github.com`

### Pillar 2: Lateral Research & The Terminology Lattice
- **Construct a Terminology Lattice:** Formulate technical mechanism keywords, alternative language analogues, predecessor names, and unusual repository names without keyword overlap.

### Pillar 3: Deep Reading & The Full Relevant Unit Invariant
- **The Search Snippet Anti-Pattern (Strictly Prohibited):** Never make an architectural decision, security claim, or library recommendation based on 2-line search snippets or README headers.
- **Full Relevant Unit Coverage:** Open and inspect the complete relevant function, configuration block, footnote, or issue thread.

### Pillar 4: Source-Code Verification
- Do not trust documentation or marketing claims without inspecting the actual code forge:
  - Verify exported function signatures and parameter types.
  - Inspect `package.json` / `Cargo.toml` / `pyproject.toml` for hidden heavyweight dependencies.
  - Check the test directory (`tests/`) to see if edge cases are actually tested.

### Pillar 5: Latest Verification & 30-Day Recency
- Bound fast-moving ecosystems (AI, cloud, JavaScript frameworks) to the last 30–90 days:
  - Inspect latest git commits, release tags, and changelogs.
  - Discard deprecated APIs and sunsetted features.

### Pillar 6: Cross-Verification & Lineage Deduplication
- Multiple blog posts echoing the same press release count as **one single claim**, not independent evidence.
- Cross-verify across independent source families (e.g., official docs + real production postmortem + reproducible local test).

### Pillar 7: Adversarial Research & The Contradiction Pass
- Actively run negative queries:
  `"[Tool Name] known issues in production"`
  `"[Tool Name] why we migrated away"`
- Formulate the **Decision-Flip Probe:** *"What specific finding or limitation would immediately invalidate this solution?"*

### Pillar 8: Gap Analysis & Saturation Stopping Rule
- Maintain an explicit internal execution ledger:
  - Channels `SEARCHED`, `OPENED`, `READ_RELEVANT_UNIT`, `BLOCKED`, or `SKIPPED`.
- **Saturation Stopping Contract:** Stop research only when:
  1. All load-bearing claims are verified with `FACT` evidence.
  2. Contradictions are documented and resolved in the Contradiction Pass.
  3. **Three consecutive lateral query pivots return redundant data with zero net-new decision-changing facts.**
