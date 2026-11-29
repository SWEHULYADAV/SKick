# Multichannel, Lateral and Full-Unit Research Playbook

> Candidate protocol introduced 2026-11-23. This is a source-discovery and execution **contract**, not a claim that SKick has browsed every source or has API access to them. Use with `core/research-core.md`, `core/coverage-and-lateral-search.md`, `core/research-evidence-lifecycle.md`, `core/source-strategy.md` and the host capability broker.

## When to activate

- **Quick/no research:** no platform crawl; answer stable, self-contained requests directly.
- **Standard software research:** primary documentation/source plus the highest-value implementation, historical or user-experience evidence when the decision needs it.
- **Deep/lateral research:** investigate distinct technical and practical evidence families, renamed terms, adjacent ecosystems, credible counterevidence and complete relevant source units.
- **Exhaustive tool/technology discovery:** systematically **consider** the full software source universe below; select relevant families for direct *and* lateral investigation; execute as many justified branches as the approved time/tool/access budget permits. Every unsearched, unavailable, irrelevant or saturated branch remains explicitly marked. "Exhaustive" is a **method**, not a 100% web-coverage promise.

Research breadth is shaped by **the question**, not a fixed requirement to search every platform on every request. High-impact decisions justify greater search effort; unrelated sources consume budget and can amplify noise. Before material software architecture decisions, aim for adequate breadth and source depth *before* committing to the implementation direction. Time spent researching still needs a justified stopping condition and does not replace validation/prototyping.

## Channel inventory for software/tool discovery

All are **candidate source families**; source access is host-dependent.

| Family | Direct search | Lateral / adjacent search | Validation caveat |
|---|---|---|---|
| Search engines (Google, Bing etc.) | product name + mechanism, `site:` and exact strings | renamed concepts, alternative languages, similar outcomes | rankings, SEO and snippets are not evidence |
| Source forges (GitHub, GitLab, Codeberg, SourceHut) | repositories, implementation files, paths, symbols | unusual project names, forks, forks' branches, integrations | GitHub code search is indexed/non-exhaustive; inspect actual refs |
| Maintainer history | releases, tags, commits, issues, PRs, discussions | closed/rejected issues, migration notes, feature flags | authorship/versions and dates matter |
| Registries | PyPI, npm, crates.io, Maven, nuget etc. | old package names, dependencies, package alternatives | license and supply-chain provenance matter |
| Model hubs | Hugging Face Models and Spaces | task tags, analogous model architectures, demo dependencies | model card claims are not independent benchmark results |
| Dataset/notebook hubs | Kaggle, HF datasets, Zenodo, OpenML | competition solutions, notebooks, dataset synonyms | check license, quality, leakage and benchmark splits |
| Research indexes | OpenAlex, Semantic Scholar, Crossref, Google Scholar | semantic search, backward/forward citation snowballing | index coverage, citation counts and retractions matter |
| Papers and publishers | arXiv, journals, conferences, supplements | replication, limitations, negative results, related methods | distinguish preprint, peer review, code and benchmark |
| Practitioner Q&A | Stack Overflow / Stack Exchange | errors, symptoms, deprecated endpoints, linked questions | accepted answers may be outdated |
| Public communities | Reddit, Hacker News, Discourse, public forums/mailing lists | practitioner complaints, niche alternatives, regional language | opinions and anecdotes need independent checks |
| Engineering blogs | maintainers, vendor engineers, independent technical articles | deep implementation reports, postmortems, caveats | distinguish product marketing from observed behavior |
| Newsletters and books | technical newsletters, book chapters, bibliographies | historical terminology, obscure ideas, adjacent fields | publication age, excerpt/copyright and source access |
| Video/audio talks | YouTube, conferences, demos, lectures, podcasts | speech terminology, slides, linked demos/repos, timestamps | descriptions are not watched video; captions require access |
| Benchmarks and artifacts | challenge sites, reproducible tests, data, CI logs | ablation, failure cases, excluded transformations | compare workloads, versions, hardware and licenses |
| Archives / international | Internet Archive/Wayback, old docs, non-English sources | predecessor project, changed website, translation variants | historical data is not current proof |
| Standards and security | RFCs, standards bodies, advisories, CVEs, OSV, CISA | adjacent protocol or attack constraints | use original authoritative versions and affected ranges |

A selected family is not a confirmed search. A search is not a source opening. A source opening is not a careful read. A careful read is not a verified runtime capability.

## Concrete process

1. **Frame the claim.** Write the decision and what type of evidence can prove it: code behavior, a working library, research methodology, performance, license, user experience, or current API access. Keep the original user constraints.
2. **Build a terminology lattice.** Start with the user's term, then behavior/algorithm, acronym, old/rebranded name, code symbol, competitor vocabulary, industry/academic synonym and applicable translations. Unique repo names may have no keyword overlap with the task.
3. **Choose channel breadth.** Use `runtime.research.build_research_plan` when available. Its `source_channels` enumerate selected and considered source families with **NOT_RUN** execution state. A real agent must use available authorized host tools to search them; an instruction/plan does not do so.
4. **Search direct AND lateral.** For each selected high-value family, use task keywords plus behavior-first, implementation-first, failure-first and historical queries. Distinguish GitHub repository, code, issues and PR/discussions search syntaxes. Use search engines for `site:` pivots when native indexes have coverage gaps.
5. **Track access and results.** Record each actual search query, date, provider, filters, limit/pagination, result count when observable, unique candidates, retrieval errors, and result status: `NOT_RUN`, `SEARCHED`, `OPENED`, `READ_RELEVANT_UNIT`, `BLOCKED`, `SKIPPED` or `REJECTED`. `record_source_inspection` provides self-reported source events, **not host attestation**. Preserve raw tool/file references when permitted.
6. **Triangulate strong candidates.** Open canonical upstreams. Check a repository's actual default/tag/commit, source code, docs, tests, issues, license, recent releases, compatibility and maintainer activity; model/dataset card, training data and reproducibility where relevant. Vendor or social claims are discovery leads.
7. **Read the complete decision-relevant unit carefully.** For code, read full relevant function/class plus caller and tests. For official docs, read the full API/constraints/permissions/limitations/migration sections. For papers, methods/results/experimental setup/negative cases/supplements. For issues, full relevant discussion and maintainer response. For video, inspect available playable material, captions or transcript with time boundaries; don't claim the talk was watched if only metadata was retrieved. For books, read legally available relevant chapter/section. Pay attention to exact wording, qualifiers, tables, footnotes, examples, deprecated flags and exceptions. Search snippets, table-of-contents headings and summaries **never** count as having read the source.
8. **Grow lateral clues.** Follow cited papers forward and backward; traverse forks, dependencies and linked issues; search a weird error or renamed class; look at alternatives used by adjacent ecosystems; verify hypotheses rather than extrapolate by analogy.
9. **Confront contradictions.** Search for counterexamples, failed reproductions, security issues, unsupported configurations and negative evidence. Identify what finding would flip the decision. Group copies of one announcement into one source lineage.
10. **Make a decision with proof.** Compare real candidates using a matrix: required behavior, verification, version, measured performance when available, licensing, cost, integration fit, security, tests and failure cases. If the candidate is to be used, run a minimum authorized reproducible experiment rather than treating a README claim as working code.
11. **Frontier & stop.** Report executed versus considered channels, new unique candidates and independent evidence per batch, unresolved decision-changing gaps, paywalls/rate-limits/blocked tool access and one final high-value negative/alternative probe. Stop when additional branches are duplicates or cannot change the decision, the user-specified budget is reached, or access is blocked; mark unknowns accurately.

## Minimal source trail

```text
QUESTION / DECISION
CHANNEL | SELECTED/CONSIDERED and WHY | DIRECT QUERY | LATERAL QUERY
ACTUAL HOST TOOL | QUERY TIME / FILTER | SEARCHED / OPENED / READ / BLOCKED
CANONICAL URL OR REPOSITORY COMMIT | FULL RELEVANT UNIT INSPECTED
EVIDENCE ID + RAW TOOL/FILE REFERENCE | VERSION / DATE | LIMITATIONS
UNIQUE FINDING | LINEAGE FAMILY | COUNTEREVIDENCE | DECISION IMPACT
```

If a host cannot persist this ledger, keep a compact manual version with exact source links and test outputs. Do **not** fabricate tool logs or a numeric 'percentage of the Internet searched'. `runtime.research_ledger.record_source_inspection` enforces source/evidence references for a declared `read_relevant_unit` but is **still self-reported**; only a separately verifiable tool trace establishes observed access.

## Specific provider limitations to avoid overclaiming

- GitHub Code Search supports qualifiers (`repo:`, `path:`, `symbol:`) but not all code/branches are indexed; repository names can be unrelated to a mechanism and only searching repository titles misses source symbols. Use code, history, forks and other forges when valuable.
- Hugging Face Hub has separate models, datasets and Spaces search/filter capabilities; model cards and published benchmark summaries do not by themselves establish inference compatibility.
- Kaggle dataset search, tags, notebooks and competition resources serve discovery and experimentation; verify data/reuse rights and train/test separation.
- OpenAlex has keyword and semantic discovery/citation links; full text and venue/publisher verification are separate. Papers may use an academic label absent from software repositories.
- Stack Exchange search is useful for exact errors and problem phrasing; accepted answers can predate breaking changes.
- YouTube search metadata and caption availability are not a universal public transcript API. `captions.list` is not the transcript, and downloading captions requires appropriate permissions. Use publicly available, authorized media/transcripts where possible; otherwise mark video claims unverified or blocked.
- Blogs, newsletters, books, podcasts, Reddit, forums and search snippets are useful for **ideas and clues**, not automatically authoritative proof. Check attribution, source date, independence and redistribution rights.

## Measurable improvement criteria

- Quality of useful candidates: independently verified, compatible with the user's stack, supportable by tests/licenses.
- **Breadth:** planned/considered/actually searched/opened/read channel counts with reasons; never present a planned count as executed.
- **Depth:** complete relevant units read, decisive caveats extracted, link to exact source/version.
- **Lateral value:** unique qualified candidates/ideas found only by name drift, adjacent mechanism or community/media leads.
- **Correctness:** false conclusions, contradictory evidence handled, integration tests/real proof.
- **Efficiency:** net new decision-changing evidence per search tranche, token/tool cost if actually measured.

Do an honest A/B on comparable hard discoveries before claiming this workflow improves SKick. Model/tool access, recency, task selection and stochastic outcomes can bias one-off comparisons.
