# SKick — Adaptive Multi-Source Research Intelligence

The Research Engineering Control Plane for autonomous agents. Extends beyond passive search into recursive discovery, multilingual mutation, cross-domain synthesis, adversarial verification, and evidence-driven self-improvement.

---

## 1. The 7 Core Pillars of Research Intelligence

1. **Maximum Relevant Source Coverage:** Systematic evaluation across the 25+ software, academic, security, and ecosystem categories without reliance on any single search engine or vendor index.
2. **Deep Contextual Reading (The Full Relevant Unit Invariant):** Absolute ban on the **Search Snippet Anti-Pattern** (never rely on 2-line search snippets). Full relevant code blocks, configuration parameters, footnotes, and issue discussions must be inspected.
3. **Recursive & Multilingual Discovery:** Continuous traversal of cited references, dependency trees, maintainer commits, and cross-lingual terminology (English, Chinese, Japanese, Russian, German).
4. **Cross-Domain Lateral Intelligence:** Solving domain problems using structural mechanisms from adjacent fields (e.g., applying digital forensics and multimedia retrieval to video copyright detection).
5. **Adversarial Verification & Contradiction Pass:** Probing negative evidence, production failure cases, and defining the **Decision-Flip Probe** before finalizing recommendations.
6. **Reproducible Experimentation:** Validating hypotheses through local test execution, micro-benchmarks, and empirical observation rather than passive documentation trust.
7. **Evidence-Driven Self-Improvement (Research About Research):** Evaluating search provider gaps, query mutation recall, and stopping rule calibration via controlled regression checks.

---

## 2. Prime Objective & The Zero-Miss Mandate

> **Core Objective:** Maximum research breadth + maximum relevant depth + minimum assumptions + verifiable evidence.
> 
> **The Zero-Miss Mandate:** No useful tool, repository, AI model, architectural technique, or production solution must **EVER** be missed simply because its name or project label does not match the literal keywords of the user's prompt.

### Breaking the Keyword-Mismatch Trap
When agents query only literal user keywords, they miss:
- **Creative / Obscure Project Names:** `ripgrep` (grep), `tokio` (async), `ruff` (linter), `esbuild` (bundler), `cva` (UI variants).
- **Renamed Lineages & Forks:** `OpenTracing` $\rightarrow$ `OpenTelemetry`, `babel-core` $\rightarrow$ `@babel/core`, `gorilla/mux` $\rightarrow$ `chi`.
- **Mechanism-Level Equivalents:** Searching `"eBPF XDP zero-copy packet filter"` instead of high-level `"firewall"`.
- **Cross-Ecosystem Analogues:** Go `sync.Pool` $\leftrightarrow$ Rust `tokio` $\leftrightarrow$ Erlang `OTP GenServer` $\leftrightarrow$ Java `Virtual Threads`.

---

## 3. Search Query Archetypes & Precision Mechanics

Modern search engines prioritize SEO content farms over authoritative sources. SKick enforces strict query mechanics:

1. **Exact Symbol / Trace Search:**
   - Double quotes for exact compiler panics, error codes, or function names:
     `"fatal error: concurrent map writes"` `site:github.com`
2. **Mechanism-First Search:**
   - Search the underlying kernel, protocol, or architectural primitive:
     `"eBPF XDP packet drop zero copy"` rather than just `"fast networking"`.
3. **Negative Operator Search:**
   - Exclude low-signal content mills and beginner tutorial scrapers:
     `query -site:medium.com -site:geeksforgeeks.org -site:w3schools.com`
4. **Primary Forge & Specification Scoping:**
   - Scope queries to authoritative documentation and code forges:
     `site:github.com/issues`, `site:docs.rs`, `site:go.dev`, `site:developer.mozilla.org`, `site:rfc-editor.org`.
5. **Temporal Freshness Bounding:**
   - Bound queries to the last 30–90 days for rapidly shifting cloud, AI, and JavaScript ecosystems to avoid deprecated APIs.

---

## 4. Lateral Research & The Name-Drift & Fork Trap

A straight query only reveals what is already known. Lateral research uncovers renamed concepts, adjacent solutions, and upstream root causes.

### A. The Name-Drift & Fork Trap
Software projects frequently rename, deprecate, split, or fork. Always traverse the naming lineage:
- Predecessor names $\rightarrow$ Canonical current name $\rightarrow$ Community forks.

### B. Cross-Ecosystem Lateral Analogues
When solving complex concurrency, caching, or distributed data problems, inspect how other mature engineering ecosystems solve the exact same structural challenge.

### C. Upstream / Downstream Lineage Traversal
- If an unexplained bug appears in a framework, do not stop at the framework's docs.
- Trace upstream to the underlying runtime engine (React core, Python ASGI/uvicorn, Node.js V8/libuv, Linux syscalls).

---

## 5. The Comprehensive 25+ Category Source Universe

| Research Category | Primary Focus & Target Sources | Lateral & Discovery Tactics | Caveats & Anti-Patterns |
| :--- | :--- | :--- | :--- |
| **Global Code Search** | `grep.app`, `Sourcegraph`, `Software Heritage` | Cross-repository AST symbol searches, real-world usage patterns | Index freshness varies; verify against canonical repos |
| **Source Forges** | GitHub, GitLab, Bitbucket, Codeberg, SourceHut | Symbol searches, fork trees, maintainer commits, linked discussions | Indexed search is non-exhaustive; verify canonical refs |
| **Chinese Tech Ecosystem** | Gitee, CSDN, Zhihu, ModelScope | Chinese terminology mutation, domestic framework ports | Requires native script keyword generation |
| **Japanese Tech Ecosystem** | Qiita, Zenn | Japanese technical writeups, localized architectural guides | High signal on mobile, game-dev, and embedded tooling |
| **Russian Tech Ecosystem** | Habr | Deep technical postmortems, low-level reverse engineering | High technical depth; verify version applicability |
| **Hidden Repositories** | GitHub Gists, abandoned projects, experimental branches | Scratchpad prototypes, unmerged PR branches, niche PoCs | Often lack CI tests; code must be audited locally |
| **Software Discovery** | AlternativeTo, Product Hunt, Awesome Lists | Competitor discovery, categorized ecosystem indexes | Curated lists can lag modern releases |
| **Dependency Discovery** | Libraries.io, deps.dev, reverse-dependency graphs | Upstream dependency trees, downstream adoption metrics | Check transitive licenses and security health |
| **Browser Extensions** | Chrome Web Store, Firefox Add-ons | Manifest v3 extensions, background service worker code | Verify manifest security and content script permissions |
| **Mobile Applications** | F-Droid, public Android source repositories | Open-source APKs, permission configurations, native NDK code | Verify target SDK versions and architecture support |
| **AI Ecosystem & Hubs** | Hugging Face, OpenReview, ModelScope, Lab Repos | Model weight variants (GGUF, AWQ), peer review comments | Benchmark claims require independent evaluation |
| **Dataset & Notebook Hubs** | Kaggle, OpenML, Zenodo, HF Datasets | Competition winning pipelines, data ablation notebooks | Check license, data leakage, and train/test splits |
| **Academic Intelligence** | arXiv, Google Scholar, University repos, PhD dissertations | Citation snowballing (forward/backward), negative results | Preprints need validation; claims may lack production code |
| **Patent Intelligence** | Google Patents, WIPO, Espacenet, USPTO | Algorithmic prior art, formal claim specifications | Patent language is intentionally broad; inspect embodiment |
| **Industry Intelligence** | Engineering whitepapers, company tech blogs (Netflix, Uber) | Architectural postmortems, scale bottlenecks, migrations | Distinguish objective engineering from vendor marketing |
| **Developer Communities** | Reddit, Hacker News, Public Discord/Slack archives, Discourse | Practitioner field complaints, "why we left X" postmortems | Practitioner opinions require technical verification |
| **Practitioner Q&A** | Stack Overflow, Stack Exchange, GitHub Discussions | Exact error traces, compiler panics, specific workarounds | Accepted answers can be obsolete for modern framework versions |
| **Official Documentation** | First-party APIs, SDKs, RFCs (IETF), W3C/WHATWG, MDN Docs | Deprecation notices, parameter footnotes, configuration limits | Vendor docs often omit edge cases or third-party conflicts |
| **Technical Newsletters & Talks**| Curated newsletters, YouTube talks (Strange Loop, FOSDEM) | Transcripts, speaker slides, linked GitHub demo repos | Video titles can be promotional; inspect demo code |
| **Technical Books** | O'Reilly, MIT Press, academic monographs | Bibliographies, historical patterns, foundational theorems | Verify applicability against modern runtime versions |
| **Web Archives** | Wayback Machine, archived docs, discontinued projects | Predecessor documentation, removed features, original rationale | Historical data must not be assumed valid today |
| **Benchmark Platforms** | Independent speed, throughput, memory comparisons | Reproducible test harnesses, CI runners, benchmark suites | Hardware specs and workload parameters must be identical |
| **Cybersecurity Intelligence** | MITRE ATT&CK, CAPEC, OWASP, OSV, CVE, public bug bounties | Exploit primitives, attack chains, patch commit diffs | Advisory descriptions require validation against project code |
| **Government Research** | OSTI.gov, NASA open source, DARPA reports, public datasets | High-reliability algorithms, formal verification suites | Documentation can be dense; verify modern open-source port |
| **Package Registries** | PyPI, npm, crates.io, Maven, NuGet, Go proxy | Release changelogs, deprecated flags, supply-chain health | Provenance and license compliance are mandatory |

---

## 6. Advanced Methodology Engine

```mermaid
flowchart TD
    A["Raw Task"] --> B["Recursive Discovery (Forks, Authors, Deps)"]
    A --> C["Multilingual Mutation (CN, JP, RU, DE)"]
    A --> D["Cross-Domain Analogue Mapping"]
    B --> E["Graph Intelligence (Connecting Repos, Papers, Patents)"]
    C --> E
    D --> E
    E --> F["Full Relevant Unit Deep Reading"]
    F --> G["Experimental Verification (Local Tests / Micro-benchmarks)"]
    G --> H["Adversarial Contradiction Pass"]
    H --> I["Gap Analysis & Saturation Stopping Rule"]
```

### A. Recursive Research
- When an authoritative library, paper, or repository is found:
  1. Recursively trace its cited upstream references and dependencies.
  2. Inspect other repositories maintained by the same author/organization.
  3. Inspect active community forks and rejected pull requests.

### B. Multilingual Research
- Technical discoveries frequently originate outside English channels:
  - Chinese: Generate technical search terms for Gitee, CSDN, and Zhihu.
  - Japanese: Generate query variants for Qiita and Zenn.
  - Russian: Query Habr for systems engineering, kernel, and reverse-engineering insights.
  - German: Query European research and industrial automation archives.

### C. Research Graph Intelligence
- Map explicit connections between entities:
  - Repositories $\leftrightarrow$ Maintainers $\leftrightarrow$ Papers $\leftrightarrow$ Sponsoring Organizations $\leftrightarrow$ Downstream Consumers $\leftrightarrow$ Patents.

### D. Historical Intelligence
- Examine deleted documentation, deprecated APIs, and git commit history to understand **why** an approach was abandoned.
- Never repeat a failed architectural attempt that maintainers already tried and discarded.

### E. Cross-Domain Discovery
- Reframe problems abstractly to discover solutions invented in other industries:
  - Example: Large-scale video copyright deduplication $\rightarrow$ inspect audio perceptual hashing, forensic computer vision, and vector metric trees.

### F. Unknown-Unknown Discovery
- Before settling on an approach, explicitly formulate:
  - *"What critical questions haven't been asked?"*
  - *"What hidden assumptions might break this architecture at 10x scale?"*

### G. Experimental Research
- Documentation is a hypothesis; running code is proof.
- When evaluating competing packages or concurrency patterns, execute a local micro-benchmark or reproduction test before recommending.

---

## 7. The 5-Tier Anti-Hallucination Research Gates

Every load-bearing finding must be stamped with its verified epistemic tier:

| Verification Gate | Icon | Criteria |
| :--- | :---: | :--- |
| **`Runtime verified`** | 🟢 | Executed in a real test/runtime environment; passing trace observed locally. |
| **`Source verified`** | 🔵 | Actual implementation code, AST, or repository test suite inspected directly. |
| **`Documentation verified`** | 🟡 | Verified in official first-party vendor documentation or formal RFC/W3C spec. |
| **`Unverified`** | 🟠 | Observed in forum post, third-party blog, or social claim; lacks authoritative proof. |
| **`Disproved`** | 🔴 | Empirical test or authoritative evidence proved the claim was false, broken, or deprecated. |

---

## 8. Measurable Parameters of Research Quality

Research completeness is never an unsubstantiated agent assertion; it is audited against 9 measurable dimensions:

1. **Research Breadth:** Count of distinct source categories systematically investigated (Target: $\ge 4$ distinct families for non-trivial tasks).
2. **Research Depth:** Number of full relevant documents and source code units read.
3. **Discovery Recall:** Percentage of known canonical solutions and relevant tools identified.
4. **Discovery Precision:** Percentage of surfaced candidates that strictly satisfy user constraints.
5. **Lateral Discovery:** Unique high-value tools or mechanisms found solely via terminology lattices and name-drift traversal.
6. **Evidence Quality:** Ratio of `Runtime` and `Source` verified claims versus `Unverified` claims.
7. **Practical Verification:** Observed local test executions confirming candidate viability.
8. **Research Gaps:** Explicit accounting of blocked, unexplored, or rate-limited channels.
9. **Efficiency:** High-signal discoveries produced per unit of token and tool cost.

---

## 9. Research About Research (Meta-Evaluation & Self-Improvement)

To continuously elevate the engineering control plane, SKick evaluates its own research effectiveness:
- **Provider Gap Auditing:** Which search providers or index tools missed critical repositories?
- **Query Mutation Yield:** Which terminology mutations successfully bypassed the Keyword-Mismatch Trap?
- **Premature Stopping Audit:** Did research halt before saturation was mathematically proven?
- **Tooling & MCP Discovery:** Has a new MCP server, CLI, or domain API emerged that obsoletes a manual research step?
- **Controlled A/B Regression Testing:** Run held-out discovery challenges comparing standard search against Adaptive Multi-Source Research Intelligence to measure net-new recall and precision deltas.

---

## 10. The Saturation Stopping Contract

Stop research **only** when all 3 conditions are satisfied:
1. Every load-bearing claim is supported by `Runtime`, `Source`, or `Documentation` verified evidence.
2. Contradictions and edge-case limitations are resolved in the Contradiction Pass.
3. **Saturation reached:** Three consecutive lateral query pivots across distinct source families return redundant data with zero net-new decision-changing facts.
