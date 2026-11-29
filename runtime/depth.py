from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from .model import DepthDecision
from .intent_signals import semantic_hint_text, is_portfolio_web_task, is_portfolio_implementation_request, is_skick_portfolio_evaluation, is_portfolio_web_action

DEPTHS = ("quick", "standard", "deep", "exhaustive")
MODES = ("research", "build", "debug", "review", "security", "design", "install", "maintain")


@lru_cache(maxsize=1)
def _model() -> dict:
    path = Path(__file__).with_name("depth_model.json")
    return json.loads(path.read_text(encoding="utf-8"))


def _explicit_depth_from_text(text: str) -> str | None:
    lower = text.lower()
    for depth in DEPTHS:
        if re.search(rf"\b{depth}\s+(?:mode|depth)\b|\bin\s+{depth}\s+(?:mode|depth)\b", lower):
            return depth
    return None


def _outside_quotes(text: str) -> str:
    """For explicit activation, quoted and inline-code mentions are only task data."""
    return re.sub(r'`[^`]*`|"[^"\n]*"|\'[^\'\n]*\'', ' ', text)


def _simple_output_only(text: str) -> bool:
    """Conservative negative controls for ordinary prose and tiny definitions."""
    t = text.strip().casefold()
    if re.search(r"^(?:what is|what are|what does)\b", t) and not re.search(
        r"\b(?:investigate|debug|fix|trace|audit|build|research|verify|test)\b", t
    ):
        return True
    if re.search(r"^explain the meaning of\b", t) and not re.search(
        r"\b(?:debug|fix|investigate|trace|instrument|patch|test|verify)\b", t
    ):
        return True
    patterns = (
        r"^(?:please\s+)?(?:translate|transliterate|rewrite|paraphrase|proofread|spell[- ]?check|summari[sz]e)\b",
        r"^(?:write|draft|compose|create|make)\b.{0,65}\b(?:poem|limerick|story|slogan|email|message|caption|bio|social post|tweet)\b",
        r"^(?:remove|replace)\s+the\s+literal\s+(?:text|string|phrase)\b",
        r"^(?:explain the meaning of (?:the )?(?:string|phrase|word)|how do you pronounce)\b",
        r"^(?:what (?:does|is|are)|tell me what)\b.{0,110}\b(?:mean|stands? for|\?|definition|one sentence)\b",
        r"^(?:explain|define)\b.{0,120}\b(?:in (?:one|two|three) sentences?|for a beginner|in simple terms|definition)\b",
        r"^(?:give (?:me )?(?:a |an )?)?(?:tiny|simple|short|one[- ]line)\b.{0,35}\b(?:example|snippet|hello world|print hello)\b",
    )
    return any(re.search(pattern, t, re.I) for pattern in patterns)


def _explicitly_forbids_skick(text: str) -> bool:
    """Honor an explicit prohibition, including later reauthorization.

    Deterministic fallback only: literal quoted/code references are not commands.
    The latest explicit positive/negative directive determines user intent.
    """
    visible = _outside_quotes(text).casefold()
    negative_patterns = (
        r"\b(?:do\s+not|don['’]?t|dont|never|avoid)\s+(?:(?:please|ever)\s+)?"
        r"(?:use|invoke|run|activat(?:e|ing)|load|trigger|call|enable|install)\s+"
        r"(?:the\s+)?@?(?:skick|skills?\b)(?:\s+skill)?\b",
        r"\bwithout\s+(?:(?:using|invoking|running)\s+)?(?:the\s+)?@?skick\b",
        r"\b(?:no\s+need\s+(?:to\s+)?|not\s+using\s+)@?skick\b",
        r"\b(?:do\s+not|don['’]?t|never)\s+use\s+(?:any\s+)?skills\b",
    )
    positive_patterns = (
        r"\b(?:use|invoke|run|activate|load|trigger|call|install|update|test|audit|review)\s+@?skick\b",
        r"(?:^|\n)\s*[@/]skick(?:[:\-_ ](?:spec|plan|breakdown|execute|verify|review|research|enhance|simplify|bughunt|doctor))?\b",
    )
    directives: list[tuple[int, bool]] = []
    negated_spans: list[tuple[int, int]] = []
    for pattern in negative_patterns:
        for m in re.finditer(pattern, visible):
            directives.append((m.start(), False))
            negated_spans.append(m.span())
    for pattern in positive_patterns:
        for m in re.finditer(pattern, visible):
            # A positive verb inside a prohibition is not an authorization.
            if any(start <= m.start() < end for start, end in negated_spans):
                continue
            directives.append((m.start(), True))
    if not directives:
        return False
    return not max(directives, key=lambda item: item[0])[1]


def _explicit_skick(text: str) -> bool:
    visible = _outside_quotes(text).casefold()
    if _explicitly_forbids_skick(text):
        return False
    patterns = (
        r"(?:^|\n)\s*(?:please\s+)?[@/]skick(?:[:\-_ ](?:spec|plan|breakdown|execute|verify|review|research|enhance|simplify|bughunt|doctor))?\b",
        r"\b(?:use|invoke|run|with|activate)\s+@?skick\b",
        r"(?:^|\n)\s*(?:install|update|upgrade|maintain|audit|review|test|debug)\s+skick\b",
        r"(?:^|\n)\s*skick\b.{0,100}\b(?:audit|review|update|upgrade|maintain|test|install|debug)\b",
        r"\bskick\s+in\s+(?:quick|standard|deep|exhaustive)\s+(?:mode|depth)\b",
    )
    return any(re.search(pattern, visible, re.I) for pattern in patterns)


def _actionable_technical_task(text: str) -> bool:
    """Gate automatic activation on a requested operation, not topic keywords.

    This is a deterministic fallback for hosts without semantic Skill routing.
    It must not be treated as a substitute for ChatGPT's real intent model.
    """
    visible = semantic_hint_text(_outside_quotes(text)).casefold()
    action = re.search(
        r"\b(?:audit|review|debug|diagnose|trace|investigate|triage|scan|implement|build|develop|design|"
        r"research|migrate|deploy|harden|secure|benchmark|evaluate|assess|maintain|upgrade|install|"
        r"compare|troubleshoot|generate|"
        r"(?:create|write|draft)\b.{0,100}\b(?:test harness|evaluation harness|regression suite|integration tests|source code|script|feature|service|api)\b|"
        r"(?:run|perform|conduct|carry out)\b.{0,90}\b(?:purple[- ]team|analysis|audit|review|assessment|evaluation|security test|benchmark)\b|"
        r"fix|patch|refactor|analy[sz]e|find the root cause)\b|"
        r"(?:\u091c\u093e\u0902\u091a|\u0915\u093e\u0930\u0923|\u0935\u091c\u0939|\u0920\u0940\u0915|\u0938\u0941\u0927\u093e\u0930)",
        visible,
    )
    if not action:
        return False
    subject = re.search(
        r"\b(?:repo(?:sitory)?|codebase|code|app|api|server|worker|queue|database|db|postgres|postgresql|mysql|sqlite|redis|mongodb|dependency|"
        r"library|framework|compiler|runtime|architecture|security|oauth|auth|permission|cve|"
        r"endpoint|build|project|system|model|benchmark|tests?|release|skill|skick|"
        r"integration|microservices|gateway|ci|frontend|backend|website|web|tool|"
        r"mcp|connector|pipeline|copyright|prompt[- ]injection|threat[- ]model|automation|authorization|saas|tenant|installer|path traversal|symlinks?|"
        r"production|incident|migration|linux|windows|cloud|iac|terraform|"
        r"workflow|content-based|retrieval|protocol|race[- ]condition|deadlock|panic|concurrency|memory leak)\b|"
        r"(?:\u090f\u092a|\u0910\u092a|\u0938\u0930\u094d\u0935\u0930|\u0938\u093f\u0938\u094d\u091f\u092e|"
        r"\u0915\u094b\u0921|\u091c\u093e\u0902\u091a|\u0938\u0941\u0930\u0915\u094d\u0937\u093e|\u091f\u093e\u0907\u092e\u0906\u0909\u091f)",
        visible,
    )
    # Deep evidence research is an engineering/research workflow even when the
    # subject is supplied by conversation context rather than by this string.
    extensive_research = bool(re.search(r"\b(?:exhaustive|deep|evidence[- ]backed)\s+research\b", visible))
    return bool(subject or extensive_research)


def _mode(text: str) -> str:
    lower = semantic_hint_text(_outside_quotes(text)).casefold()
    if is_skick_portfolio_evaluation(text):
        return "review"
    if re.search(r"\bskick\b.{0,80}\bself[- ]?test\b|\bself[- ]?test\b.{0,80}\bskick\b", lower):
        return "review"
    if re.search(r"\bskick\b.{0,100}\b(?:update|upgrade|maintain|release)\b|\b(?:update|upgrade|maintain)\b.{0,100}\bskick\b",lower):
        return "maintain"
    if re.search(r"(?:^|\n)\s*(?:please\s+)?(?:install|setup|set up)\b",lower):
        return "install"
    # Explicit slash commands mode mapping
    if re.search(r"(?:^|\n)\s*[/@]skick[:\-_ ]?(?:bughunt)\b", lower):
        return "debug"
    if re.search(r"(?:^|\n)\s*[/@]skick[:\-_ ]?(?:verify|review|doctor)\b", lower):
        return "review"
    if re.search(r"(?:^|\n)\s*[/@]skick[:\-_ ]?(?:research)\b", lower):
        return "research"
    if re.search(r"(?:^|\n)\s*[/@]skick[:\-_ ]?(?:spec|enhance)\b", lower):
        return "design"
    if re.search(r"(?:^|\n)\s*[/@]skick[:\-_ ]?(?:plan|breakdown|execute|simplify)\b", lower):
        return "build"
    # An explicit security *assessment* takes precedence over an ordinary review.
    if (re.search(r"\b(?:vulnerab\w*|exploit\w*|authorization bypass|authentication bypass|auth bypass|xss|cves?\b|threat[- ]model|prompt[- ]injection|attack surface)\b",lower)
        or (re.search(r"\b(?:security|secure|harden|suraksha)\b",lower) and re.search(r"\b(?:audit|review|assess|test|verify|check|hardening|harden|investigate)\b",lower))):
        return "security"
    if re.search(r"\b(?:debug|triage|failing|failure|regression|intermittent|root cause|bug|crash|deadlock|latency|memory leak|slow|timeout|backlog|cpu spikes|nondeterministic)\b|(?:\u092c\u0902\u0926|\u0927\u0940\u092e\u0940|\u0924\u094d\u0930\u0941\u091f\u093f|\u0915\u093e\u0930\u0923|\u091f\u093e\u0907\u092e\u0906\u0909\u091f)",lower):
        return "debug"
    if re.search(r"\b(?:review|audit|verify)\b",lower):
        return "review"
    if is_portfolio_web_action(text):
        return "build" if is_portfolio_implementation_request(text) else "design"
    if re.search(r"\b(?:design|ux|ui|architecture)\b",lower):
        return "design"
    if re.search(r"\b(?:fix|implement|build|develop|benchmark|patch|refactor|migrate|change|edit|create)\b",lower):
        return "build"
    return "research"


def _complex_action_score(text: str) -> int:
    """Require an intentional technical action and nontrivial scope, not lone keywords."""
    lower = semantic_hint_text(text).casefold()
    action = re.search(
        r"\b(?:build|implement|trace|investigate|diagnose|debug|research|review|audit|fix|migrate|"
        r"patch|analy[sz]e|evaluate|develop|deploy|compare|generate|troubleshoot|test)\b|"
        r"\b(?:create|write|draft)\b.{0,100}\b(?:test harness|evaluation harness|regression suite|"
        r"integration tests|source code|script|feature|service|api)\b|"
        r"\b(?:run|perform|conduct|carry out)\b.{0,90}\b(?:purple[- ]team|analysis|audit|"
        r"review|assessment|evaluation|security test|benchmark)\b|"
        r"(?:\u091c\u093e\u0902\u091a|\u0920\u0940\u0915|\u0915\u093e\u0930\u0923|\u091f\u093e\u0907\u092e\u0906\u0909\u091f)",
        lower,
    )
    complex_scope = re.search(
        r"\b(?:across|end[- ]to[- ]end|multi[- ]tenant|multiple|regression coverage|breaking changes|"
        r"primary sources|with tests|rollback|instrument|dependency|memory leak|latency|deadlock|"
        r"server|gateway|microservices|SDK|prompt[- ]injection|threat[- ]model|evaluation harness|"
        r"cross[- ]platform|failing|pipeline|mcp|skick|tenant[- ]isolat\w*|attack[- ]paths?|"
        r"test harness|purple[- ]team|oauth|consent flow|path traversal|symlinks?|installer)\b|"
        r"(?:\u0927\u0940\u092e\u0940|\u0924\u094d\u0930\u0941\u091f\u093f)",
        lower,
    )
    return 2 if action and complex_scope else 0


def classify_task(task: str, *, explicit_depth: str | None = None) -> DepthDecision:
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    model = _model()
    lower = semantic_hint_text(task).lower()
    reasons: list[str] = []
    score = 0

    explicit_from_text = _explicit_depth_from_text(task)
    chosen_explicit = explicit_depth or explicit_from_text
    if chosen_explicit is not None and chosen_explicit not in DEPTHS:
        raise ValueError(f"invalid explicit depth: {chosen_explicit}")

    trivial = any(re.search(pattern, lower, re.I) for pattern in model.get("trivial_patterns", []))
    for feature in model.get("features", []):
        if any(re.search(pattern, lower, re.I) for pattern in feature.get("patterns", [])):
            weight = int(feature.get("weight", 0))
            score += weight
            reasons.append(f"{feature['id']} (+{weight})")

    explicit_invocation = _explicit_skick(task)
    if explicit_invocation:
        reasons.append("explicit SKick invocation")
    excluded = _simple_output_only(task) and not explicit_invocation and explicit_depth is None
    if excluded:
        reasons.append("direct request is a simple non-engineering output")
    elif not trivial:
        bonus = _complex_action_score(task)
        if is_portfolio_web_action(task) and not is_skick_portfolio_evaluation(task) and _actionable_technical_task(task):
            # A specifically requested interactive web portfolio is substantive
            # engineering/design work even without a generic "project" keyword.
            bonus = max(bonus, 2)
        score += bonus
        if bonus:
            reasons.append(f"technical action and nontrivial scope (+{bonus})")

    if chosen_explicit:
        depth = chosen_explicit
        reasons.append(f"explicit depth override: {chosen_explicit}")
    elif trivial or excluded:
        depth = "quick"
        reasons.append("trivial/single-step pattern keeps minimum sufficient process")
    else:
        thresholds = model["thresholds"]
        if score >= int(thresholds["exhaustive"]):
            depth = "exhaustive"
        elif score >= int(thresholds["deep"]):
            depth = "deep"
        elif score >= int(thresholds["standard"]):
            depth = "standard"
        else:
            depth = "quick"

    if re.search(r"\bskick\b.{0,80}\bself[- ]?test\b|\bself[- ]?test\b.{0,80}\bskick\b", lower) and chosen_explicit is None:
        if depth == "quick":
            depth = "standard"
            reasons.append("self-audit requires verification effort")

    # Automatic activation is conservative. Explicit depth is itself a caller signal
    # that the runtime is intentionally being used.
    activate = bool(
        not _explicitly_forbids_skick(task) and (
        explicit_invocation or explicit_depth is not None or
        (not excluded and not trivial and _actionable_technical_task(task) and
         (score >= 1 or _complex_action_score(task) > 0 or
          bool(re.search(r"\b(?:develop|benchmark)\b", task, re.I)))))
    )
    return DepthDecision(
        activate=activate,
        mode=_mode(task),
        depth=depth,
        score=score,
        reasons=reasons or ["no complexity/risk feature matched"],
        explicit_depth=chosen_explicit,
    )
