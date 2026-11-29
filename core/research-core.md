# Research Core


## Executable-runtime ownership
When available, `runtime/research.py` owns the initial research decision, question map, source-class route, query classes, freshness flag, pivots, budget, stopping criteria, coverage/frontier seed, and next-best-evidence field. `runtime/research_ledger.py` owns typed finding/coverage/frontier state linked to the existing evidence ledger. This module governs deeper investigation procedure and the declarative fallback; the planner does not itself browse or prove a claim.
## Purpose
Provide the platform-neutral control loop for evidence-driven technical and cross-domain investigation.

## Task framing
Build a compact internal frame before non-trivial research:

```text
Problem / goal:
Domain / technology / project:
User intent:
Observed vs expected behavior:
Version / date / reporting period / jurisdiction:
Runtime/environment:
Constraints:
Initial mechanisms/hypotheses:
Unknowns:
Required deliverable / stop condition:
```

Classify the work into relevant categories only: direct technical question; bug/root-cause; research+implementation; project/system design; library/dependency selection; architecture/migration; performance/reliability; security; reverse engineering; paper/algorithm/empirical research; biomedical/clinical; financial/market/economic; legal/government/policy; patent/prior art; structured-data analysis; ML/AI evaluation; external skill/plugin/MCP; multimodal evidence.

## Universal loop

### FRAME
Understand the real outcome and consequence. Resolve discoverable ambiguity from project/source context before asking the user.

### BUDGET
Reserve tool and token capacity for verification, contradictions, tests, and final synthesis. Stop when additional searching yields redundant conclusions.

### VERSION
Resolve the version dimension that owns the claim: software tag, protocol revision, publication status, dataset vintage, filing/reporting period, or model/runtime snapshot.

### MAP
Map relevant actors, components, interfaces, data/control flow, trust boundaries, definitions, symbols, dependencies, and assumptions. Maintain an explored/partial/unexplored frontier for load-bearing conclusions.

### ROUTE
Select source families that can prove or falsify the load-bearing claims. Consult [docs/MULTICHANNEL_RESEARCH_PLAYBOOK.md](../docs/MULTICHANNEL_RESEARCH_PLAYBOOK.md) for the 17 source families inventory.

### MUTATE + LATERAL
Apply [core/deep-and-lateral-research.md](deep-and-lateral-research.md). Expand terminology, old/new names, mechanisms, symptoms, implementation symbols, adjacent ecosystems, translations, and competitors.

### SEARCH
Start with high-information discovery and direct owners of facts. Use community/catalog/search snippets only to find better evidence.

### COVER
Once a high-value source/file/record is identified, read the full relevant unit and clue-bearing neighborhood. Inspect definitions, limitations, tests, footnotes, appendices, configs, examples, history, and cross-references that can change interpretation.

### VERIFY
Cross-check load-bearing claims with domain-appropriate primary evidence. Trace lineage so repeated downstream copies do not masquerade as independent support.

### CHALLENGE
Search for contradictions, alternate mechanisms, unsupported cases, revisions, failure modes, and negative evidence.

### DUAL-LENS
When a system can plausibly fail, be abused, bypassed, or attacked, research both sides:
- Prerequisites, trust boundaries, primitives, alternate paths, and bypasses;
- Prevention, detection, containment, and verified defensive validation.

### MECHANISM
Reason mechanism-first when the task asks why, how, prevent, fix, or causation. Keep competing mechanisms until discriminating evidence exists.

### LOCALIZE
When a project/repository exists, inspect actual dependencies, configuration, source, tests, CI, runtime, and abstractions. Local evidence constrains generic recommendations.

### PLAN
Research and context come before architecture and code modifications. Define the smallest coherent action and testable success criteria.

### ACT
Separate evidence, assumptions, constraints, reversibility, and sensitivity. Implement the smallest correct action.

### TEST
Use relevant engineering/browser/data/empirical verification. Compilation or one successful tool response is not semantic proof.

### FRONTIER
For Deep/Exhaustive work, reopen only blind spots that could materially change the conclusion.

### QUALITY + REPORT
Lead with the answer, evidence, uncertainty, and verified action rather than raw logs or unstructured notes.

## Depth
- **QUICK**: direct primary/current source plus one useful validation when needed.
- **DEEP (default for non-trivial work)**: primary evidence, lateral terminology/source checks, full relevant-unit coverage, contradiction pass, project localization, and blind-spot scan.
- **EXHAUSTIVE**: high-impact/persistent/contradictory/historical work; add archives, rejected designs, old versions/vintages, independent literature/benchmarks, cross-language sources, systematic source coverage, cold review, and reproducibility/provenance where valuable.

Depth is not response length.

## Coverage rule
Use a funnel:
`targeted discovery -> lateral expansion -> authoritative anchors -> full relevant-unit reading -> linked neighboring evidence -> contradiction/independence checks -> saturation`.

The goal is not to read everything indiscriminately; it is to avoid missing small but decision-changing details because search stopped at the first matching snippet.

## Stop condition
Stop when the completion contract is satisfied, important claims are supported, versions/definitions are resolved, major contradictions are resolved/documented, relevant edge cases were covered, and further lateral/query expansion produces mostly duplicate or low-value evidence.

Never fabricate completeness or access.
