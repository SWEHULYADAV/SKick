from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class ResearchLevel(str, Enum):
    NONE = "none"
    LIGHT = "light"
    STANDARD = "standard"
    DEEP = "deep"
    EXHAUSTIVE = "exhaustive"
    LATERAL = "lateral"
    ADVERSARIAL = "adversarial"


SOURCE_ROUTES: dict[str, list[str]] = {
    "product_platform": [
        "first_party_documentation", "official_support", "official_repository",
        "official_release_notes", "official_issue_tracker", "official_announcements",
        "credible_independent_evidence", "community_reports",
    ],
    "software_library": [
        "official_documentation", "source_repository", "source_code", "releases_tags",
        "changelog", "issues", "pull_requests", "maintainer_discussions", "package_registry",
        "technical_community",
    ],
    "technical_standard": [
        "standards_body", "normative_specification", "official_reference_implementation", "working_group_material",
    ],
    "academic": [
        "original_paper", "journal_or_conference", "author_publication", "replication_studies",
        "systematic_review", "datasets", "implementation_repository", "later_citations", "critiques",
    ],
    "security": [
        "vendor_security_advisory", "project_security_advisory", "cve_record", "known_exploitation_catalog",
        "cert_advisory", "patch_commit_or_source", "security_mailing_list", "reputable_security_research",
        "detection_guidance", "controlled_exploitability_evidence",
    ],
    "open_source_project": [
        "source_repository", "source_code", "issues", "discussions", "pull_requests", "commits",
        "blame_history", "releases", "maintainer_comments", "package_registry", "downstream_reports",
    ],
    "user_experience": ["issue_tracker", "support_forum", "stack_overflow", "reddit", "community_forum", "bug_reports", "reviews"],
    "general": ["primary_source", "authoritative_secondary_source", "high_quality_independent_source", "community_evidence"],
}


# A discovery SURFACE inventory, not a claim that any site was searched. The
# actual host chooses permitted browser/API/MCP tools; no site is scraped here.
# Keyed channel IDs deliberately refer to evidence families, not one vendor.
SOFTWARE_DISCOVERY_CHANNELS: dict[str, tuple[str, str]] = {
    "search_engines": ("official documentation project tool", "alternate name synonyms translated terminology site searches"),
    "primary_official": ("official architecture API release notes", "limitations migration historical names configuration changes"),
    "code_forges": ("GitHub GitLab Codeberg repository implementation", "unique project names similar behavior symbol code search forks"),
    "code_history": ("commits issues pull requests discussions", "rejected proposals regressions feature requests hidden flags"),
    "package_registries": ("PyPI npm crates.io package releases license", "renamed packages dependency alternatives deprecated modules"),
    "model_hubs": ("Hugging Face models Spaces model cards", "related tags alternate architectures checkpoints tasks"),
    "dataset_notebooks": ("Kaggle Hugging Face datasets notebooks benchmarks", "dataset aliases competition solutions derived datasets"),
    "academic_indexes": ("OpenAlex Semantic Scholar Crossref citation graph", "semantic equivalents backward forward citation snowballing"),
    "papers_publishers": ("arXiv conferences journals full papers", "negative results limitations supplementary materials replicas"),
    "developer_qa": ("Stack Overflow Stack Exchange accepted fixes", "question wording error messages obscure workarounds"),
    "public_communities": ("Reddit Hacker News forums public mailing lists", "field failures niche tools non-English reports comparisons"),
    "engineering_blogs": ("maintainer blog engineering articles technical writeups", "production incidents architecture alternatives version caveats"),
    "newsletters_books": ("technical newsletters books chapters bibliographies", "outdated names historical origins adjacent domain vocabulary"),
    "videos_talks": ("YouTube talks demos tutorials conference sessions", "transcripts demos named alternatives linked slides code"),
    "benchmarks_artifacts": ("benchmark repositories reproducibility evaluation data", "failure cases benchmark exclusion datasets metrics"),
    "archives_non_english": ("archives old documentation international project mirrors", "renamed archived translations alternative ecosystems"),
    "standards_security": ("protocol specifications security advisories licenses", "abuse cases policy caveats deprecated protocols"),
    "global_code_search": ("grep.app Sourcegraph Software Heritage global AST symbol search", "code usages implementations edge cases cross-repo symbols"),
    "regional_ecosystems": ("Gitee CSDN Zhihu ModelScope Qiita Zenn Habr", "Chinese Japanese Russian technical articles repos implementations"),
    "hidden_repositories": ("GitHub Gists abandoned projects experimental branches forks", "prototypes unmerged PRs scratchpad scripts niche experiments"),
    "software_dependency_discovery": ("AlternativeTo Product Hunt Awesome Lists Libraries.io deps.dev", "reverse-dependency graph competitor alternatives software directories"),
    "mobile_browser_ecosystem": ("Chrome Web Store Firefox Add-ons F-Droid public Android repos", "browser extensions mobile clients apk analysis permissions"),
    "ai_academic_deep": ("OpenReview model leaderboards research lab repos university theses dissertations", "blind peer review comments ablations PhD research"),
    "patent_industry_intel": ("Google Patents WIPO Espacenet USPTO engineering whitepapers postmortems", "patent claims prior art enterprise whitepapers design architectures"),
    "cybersecurity_deep": ("MITRE ATT&CK CAPEC OWASP OSV public bug bounty reports", "exploit primitives attack chains vulnerability writeups defensive rules"),
}


def _software_discovery(text: str, domain: str) -> bool:
    if domain in {"software_library", "open_source_project"}:
        return True
    lower = text.lower()
    software_term = re.search(r"\b(?:tool|software|repository|repos?|github|gitlab|library|framework|plugin|mcp|model|app|codebase|open[ -]source)\b", lower)
    discovery_term = re.search(r"\b(?:find|discover|search|research|compare|select|choose|evaluate|investigate|build|recommend|alternatives?|khoj(?:na|ni|o|e)?|dhund(?:o|na)|dhoond(?:o|na))\b", lower)
    return bool(software_term and discovery_term)


def plan_discovery_channels(text: str, level: ResearchLevel, domain: str) -> dict[str, dict[str, str]]:
    """Consider a wide software source universe while keeping search non-mechanical.

    Selected = intended search, NOT evidence of access, search, reading or proof.
    Unselected channels retain a reason for audit. Runtime tool limitations
    must later be marked BLOCKED, never silently treated as searched.
    """
    if level is ResearchLevel.NONE or not _software_discovery(text, domain):
        return {}
    if level is ResearchLevel.EXHAUSTIVE:
        initial_count = len(SOFTWARE_DISCOVERY_CHANNELS)
    elif level in {ResearchLevel.DEEP, ResearchLevel.LATERAL, ResearchLevel.ADVERSARIAL}:
        initial_count = 12
    elif level is ResearchLevel.STANDARD:
        initial_count = 5
    else:
        initial_count = 2
    # Explicitly named surfaces are selected even in otherwise selective plans.
    named = {
        "github": "code_forges", "gitlab": "code_forges", "hugging face": "model_hubs",
        "huggingface": "model_hubs", "kaggle": "dataset_notebooks", "youtube": "videos_talks",
        "reddit": "public_communities", "stack overflow": "developer_qa",
        "stackoverflow": "developer_qa", "newsletter": "newsletters_books",
        "books": "newsletters_books", "paper": "papers_publishers",
    }
    explicit = {channel for term, channel in named.items() if term in text.lower()}
    # Original task lives once in question_map; do not repeat up to 200 task
    # characters in every channel and explode the context window.
    result: dict[str, dict[str, str]] = {}
    for i, (channel, (direct, lateral)) in enumerate(SOFTWARE_DISCOVERY_CHANNELS.items()):
        selected = i < initial_count or channel in explicit
        record = {
            "selection": "selected" if selected else "considered",
            "reason": "candidate" if selected else "defer: lower expected information gain at this depth",
            "execution": "NOT_RUN",
        }
        if selected:
            # Query extensions; prepend the user's canonical task when executing.
            record["direct_query"] = direct
            record["lateral_query"] = lateral
        result[channel] = record
    return result


RESEARCH_BUDGETS: dict[ResearchLevel, dict[str, int]] = {
    ResearchLevel.NONE: {"max_queries": 0, "max_sources": 0, "max_source_classes": 0},
    ResearchLevel.LIGHT: {"max_queries": 2, "max_sources": 3, "max_source_classes": 2},
    ResearchLevel.STANDARD: {"max_queries": 5, "max_sources": 8, "max_source_classes": 4},
    ResearchLevel.DEEP: {"max_queries": 10, "max_sources": 18, "max_source_classes": 7},
    ResearchLevel.LATERAL: {"max_queries": 12, "max_sources": 22, "max_source_classes": 8},
    ResearchLevel.ADVERSARIAL: {"max_queries": 14, "max_sources": 24, "max_source_classes": 8},
    ResearchLevel.EXHAUSTIVE: {"max_queries": 20, "max_sources": 40, "max_source_classes": 10},
}


@dataclass(slots=True)
class ResearchPlan:
    level: ResearchLevel
    question_map: dict[str, Any]
    expected_source_types: list[str]
    strategies: list[str]
    query_classes: dict[str, str]
    freshness_required: bool
    coverage: dict[str, str]
    frontier: dict[str, list[str]]
    stopping_criteria: list[str]
    budget: dict[str, int]
    failure_taxonomy: list[str] = field(default_factory=list)
    next_best_evidence: str | None = None
    pivot_rules: list[str] = field(default_factory=list)
    terminology_expansion: list[str] = field(default_factory=list)
    information_gain_rule: str = ""
    output_mode: str = "answer"
    hypothesis_dimensions: list[str] = field(default_factory=list)
    graph: dict[str, Any] = field(default_factory=dict)
    source_channels: dict[str, dict[str, str]] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["level"] = self.level.value
        return data


def route_source_classes(domain: str) -> list[str]:
    return list(SOURCE_ROUTES.get(domain, SOURCE_ROUTES["general"]))


def _research_level(text: str) -> ResearchLevel:
    lower = text.lower()
    if re.search(r"\b(?:2\s*\+\s*2|capital of france|rename variable|fix typo)\b", lower):
        return ResearchLevel.NONE
    if re.search(r"\bexhaustive(?:ly)?\b", lower):
        return ResearchLevel.EXHAUSTIVE
    if re.search(r"\b(?:red team|adversarial research|exploitability|threat intelligence)\b", lower):
        return ResearchLevel.ADVERSARIAL
    if re.search(r"\blateral research\b", lower):
        return ResearchLevel.LATERAL
    if re.search(r"\bdeep(?:ly)?\s+(?:research|investigat\w*|analyz\w*|analys\w*|audit\w*)|\bdeep dive\b", lower):
        return ResearchLevel.DEEP
    if re.search(r"\b(?:latest|current|supported|compatib|pricing|release|version|vulnerab\w*|security advisory|zero-day|cve)\b", lower):
        return ResearchLevel.STANDARD
    if re.search(r"\b(?:research|look up|documentation|standard|specification|paper|study|investigat\w*|analyz\w*|analys\w*|audit\w*|explor\w*|evaluat\w*)\b", lower):
        return ResearchLevel.STANDARD
    # Romanized Hindi discovery verbs are opt-in research cues, not general conversation triggers.
    if re.search(r"\b(?:khoj(?:na|ni|o|e)?|dhund(?:o|na)|dhoond(?:o|na)|pata\s+(?:lagao|karo|lagana)|chhanbin\s*(?:karo|karna)?)\b", lower):
        return ResearchLevel.STANDARD
    if re.search(r"\b(?:why|how does|compare)\b", lower):
        return ResearchLevel.LIGHT
    return ResearchLevel.NONE


def _domain(text: str) -> str:
    lower = text.lower()
    if re.search(r"\b(?:vulnerab\w*|security|cve|exploit\w*|attack\w*|auth bypass)\b", lower):
        return "security"
    if re.search(r"\b(?:platform|product|supported|compatib|pricing|plan|tier|agent skills?|plugin|host)\b", lower):
        return "product_platform"
    if re.search(r"\b(?:library|framework|package|api|source code|repository|repo)\b", lower):
        return "software_library"
    if re.search(r"\b(?:rfc|standard|specification|ietf|w3c)\b", lower):
        return "technical_standard"
    if re.search(r"\b(?:paper|journal|conference|study|meta-analysis|dataset)\b", lower):
        return "academic"
    return "general"


def transform_queries(claim: str, *, entity: str | None = None, feature: str | None = None) -> dict[str, str]:
    subject = " ".join(part for part in [entity, feature] if part) or claim
    return {
        "direct": f"{subject} official documentation",
        "negative": f"{subject} unsupported limitation",
        "failure": f"{subject} not working regression issue",
        "historical": f"{subject} deprecated renamed historical",
        "implementation": f"{subject} source code implementation",
        "change": f"{subject} release notes changelog",
        "discussion": f"{subject} issue maintainer discussion",
    }


def _question_map(text: str, domain: str) -> dict[str, Any]:
    subquestions = ["What directly answers the user's question?", "Which claim(s) require external verification?"]
    decision: list[str] = []
    unknowns: list[str] = []
    disconfirm = ["What authoritative, implementation, historical, failure, or live-test evidence would make the leading conclusion wrong?"]
    if domain == "product_platform":
        subquestions.extend([
            "Does the product/host document the claimed capability?",
            "Is installation distinct from discovery, explicit invocation, automatic activation, and real task success?",
            "What version/plan/host limitations apply?",
        ])
        decision.extend([
            "Is the capability native to this host or only host-dependent?",
            "What proof level is justified: documentation, installation, invocation, or live task execution?",
        ])
        unknowns.extend(["Current product version", "Current plan/tier limitations", "Live-test availability"])
    elif domain == "security":
        subquestions.extend([
            "What versions/configurations are affected?",
            "Is the vulnerable path reachable under the target's actual configuration?",
            "What patch/control changes the mechanism?",
        ])
        decision.extend(["Is the issue reachable/exploitable in scope?", "What evidence proves the mitigation blocks the path?"])
        unknowns.extend(["Target version", "Reachability", "Authorization/test environment"])
    else:
        decision.append("Which unresolved fact could materially change the final answer or action?")
    return {
        "primary_question": text.strip(),
        "subquestions": subquestions,
        "decision_critical_questions": decision,
        "unknown_variables": unknowns,
        "claims_requiring_verification": ["Any current, version-sensitive, compatibility, security, or implementation claim used in the conclusion."],
        "disconfirming_evidence_to_seek": disconfirm,
    }


def _research_graph(text: str, domain: str, *, deep: bool) -> dict[str, Any]:
    branches = ["entity", "official_docs"]
    if domain in {"product_platform", "software_library", "security", "open_source_project"}:
        branches.append("implementation")
    if domain == "security":
        branches.append("security_evidence")
    if deep or domain == "product_platform":
        branches.extend(["historical_version", "failure_reports", "contradicting_evidence", "alternative_or_dependency"])
    return {"root": text.strip(), "branches": list(dict.fromkeys(branches))}


def _select_output_mode(text: str, level: ResearchLevel) -> str:
    lower = text.lower()
    explicit = [
        ("evidence_matrix", r"\bevidence matrix\b"),
        ("investigation_log", r"\binvestigation log\b"),
        ("decision_memo", r"\bdecision memo\b"),
        ("research_brief", r"\bresearch brief\b"),
        ("deep_dive", r"\bdeep dive\b"),
    ]
    for mode, pattern in explicit:
        if re.search(pattern, lower):
            return mode
    if level in {ResearchLevel.DEEP, ResearchLevel.LATERAL, ResearchLevel.ADVERSARIAL, ResearchLevel.EXHAUSTIVE}:
        return "deep_dive"
    if level is ResearchLevel.STANDARD:
        return "research_brief"
    return "answer"


def build_research_plan(
    text: str,
    *,
    strategy_allowlist: set[str] | None = None,
    disabled_strategies: set[str] | None = None,
) -> ResearchPlan:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("research task must be a non-empty string")
    level = _research_level(text)
    domain = _domain(text)
    freshness = bool(re.search(r"\b(?:latest|current(?:ly)?|today|supported|compatib|pricing|version|release|vulnerab)\b", text, re.I))
    if level is ResearchLevel.NONE:
        return ResearchPlan(
            level=level,
            question_map=_question_map(text, domain),
            expected_source_types=[],
            strategies=[],
            query_classes={},
            freshness_required=freshness,
            coverage={},
            frontier={"resolved": [], "unresolved": []},
            stopping_criteria=["No external research is required for the requested result."],
            budget=dict(RESEARCH_BUDGETS[level]),
            graph=_research_graph(text, domain, deep=False),
        )

    sources = route_source_classes(domain)
    source_channels = plan_discovery_channels(text, level, domain)
    strategies = ["direct"]
    if level in {ResearchLevel.STANDARD, ResearchLevel.DEEP, ResearchLevel.LATERAL, ResearchLevel.ADVERSARIAL, ResearchLevel.EXHAUSTIVE}:
        strategies.append("cross_check")
    if domain in {"software_library", "security", "product_platform"}:
        strategies.append("implementation")
    if level in {ResearchLevel.DEEP, ResearchLevel.LATERAL, ResearchLevel.ADVERSARIAL, ResearchLevel.EXHAUSTIVE}:
        strategies.extend(["lateral", "disconfirmation", "failure_oriented"])
    if freshness or domain == "product_platform":
        strategies.append("historical")
    if domain == "security" and level in {ResearchLevel.DEEP, ResearchLevel.ADVERSARIAL, ResearchLevel.EXHAUSTIVE}:
        strategies.append("adversarial_challenge")
    # preserve order while deduplicating, then apply explicit experimental ablations.
    strategies = list(dict.fromkeys(strategies))
    disabled = set(disabled_strategies or set())
    if strategy_allowlist is not None:
        allow = set(strategy_allowlist)
        strategies = [item for item in strategies if item in allow]
    strategies = [item for item in strategies if item not in disabled]

    query_classes = transform_queries(text)
    if level is ResearchLevel.LIGHT:
        query_classes = {k: query_classes[k] for k in ("direct", "negative")}
    elif level is ResearchLevel.STANDARD:
        query_classes = {k: query_classes[k] for k in ("direct", "negative", "failure", "implementation", "change")}
    query_strategy = {
        "direct": "direct",
        "negative": "disconfirmation",
        "failure": "failure_oriented",
        "historical": "historical",
        "implementation": "implementation",
        "change": "historical",
        "discussion": "cross_check",
    }
    if strategy_allowlist is not None or disabled:
        query_classes = {
            name: query
            for name, query in query_classes.items()
            if query_strategy.get(name, "direct") in strategies
        }

    coverage = {
        "official_docs": "unexplored",
        "implementation": "unexplored",
        "release_history": "unexplored",
        "failure_reports": "unexplored",
        "independent_evidence": "unexplored",
        "contradiction_search": "unexplored",
        "live_test": "unexplored",
    }
    qmap = _question_map(text, domain)
    unresolved = list(qmap["decision_critical_questions"]) + list(qmap["unknown_variables"])
    pivot_rules = [
        "keyword -> entity when repeated keyword searches stop adding evidence",
        "documentation -> source_code when actual implementation behavior is load-bearing",
        "source_code -> issues when implementation intent/failure history is unclear",
        "current -> historical when a rename, deprecation, or migration may explain conflicting claims",
        "claim -> contradiction_search before high-confidence/high-impact promotion",
        "entity -> dependency_or_underlying_protocol when the named surface does not explain the mechanism",
        "direct -> analogous_system when direct evidence remains weak; analogy generates hypotheses, not proof",
    ]
    terminology_expansion: list[str] = []
    if domain == "product_platform" and re.search(r"\bskills?\b", text, re.I):
        terminology_expansion = ["skill", "agent skill", "command", "rule", "instruction", "plugin", "extension", "workflow", "agent", "prompt package", "capability"]
    hypothesis_dimensions: list[str] = []
    if domain == "security" or re.search(r"\b(?:failure|failing|broken|intermittent|debug)\b", text, re.I):
        hypothesis_dimensions = [
            "data", "state", "timing", "concurrency", "environment", "dependency", "configuration",
            "network", "cache", "authentication", "authorization", "permissions", "version_mismatch",
        ]

    # A ceiling, not a promise of exhaustive retrieval. Allow wide software
    # discovery without pretending that planned source families were visited.
    budget = dict(RESEARCH_BUDGETS[level])
    selected_count = sum(item["selection"] == "selected" for item in source_channels.values())
    if level is ResearchLevel.EXHAUSTIVE and source_channels:
        budget["max_source_classes"] = max(budget["max_source_classes"], selected_count)
        budget["max_queries"] = max(budget["max_queries"], selected_count * 2)
        budget["max_sources"] = max(budget["max_sources"], selected_count * 3)
    output_mode = _select_output_mode(text, level)
    return ResearchPlan(
        level=level,
        question_map=qmap,
        expected_source_types=sources,
        strategies=strategies,
        query_classes=query_classes,
        freshness_required=freshness,
        coverage=coverage,
        frontier={"resolved": [], "unresolved": unresolved},
        stopping_criteria=[
            "Stop when decision-critical questions are answered with evidence appropriate to the claim impact.",
            "Stop when material contradictions are resolved or explicitly remain unresolved.",
            "Stop when additional search is repetitive/diminishing-return or the declared budget is reached.",
        ],
        budget=budget,
        source_channels=source_channels,
        failure_taxonomy=[
            "NO_AUTHORITATIVE_SOURCE", "STALE_EVIDENCE", "CONFLICTING_SOURCES", "INSUFFICIENT_ACCESS", "PAYWALL",
            "RUNTIME_TEST_UNAVAILABLE", "VERSION_UNKNOWN", "SOURCE_CODE_UNAVAILABLE", "NETWORK_UNAVAILABLE", "AMBIGUOUS_ENTITY",
        ],
        next_best_evidence="Prefer the cheapest safe evidence source or experiment that most reduces decision-relevant uncertainty.",
        pivot_rules=pivot_rules,
        terminology_expansion=terminology_expansion,
        information_gain_rule="Prioritize the safe next source or experiment with the highest decision-relevant information value per cost, not the easiest additional search.",
        output_mode=output_mode,
        hypothesis_dimensions=hypothesis_dimensions,
        graph=_research_graph(text, domain, deep=level in {ResearchLevel.DEEP, ResearchLevel.LATERAL, ResearchLevel.ADVERSARIAL, ResearchLevel.EXHAUSTIVE}),
    )
