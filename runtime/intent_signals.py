"""Conservative Hindi/Hinglish task cues for deterministic fallback routing.

This is a hint extractor, not a language translator, a safety gate, or a replacement
for the host model's semantic understanding. Original user text is never rewritten.
Use narrow intent+domain cues so generic colloquial verbs cannot auto-trigger SKick.
"""
from __future__ import annotations

import re
import unicodedata

# Canonical concepts consumed by existing rule-based runtime modules. These
# patterns deliberately cover common work requests, not arbitrary Hindi text.
_CUES = (
    (r"\b(?:repo|repository|codebase|project)\b|\u0930\u093f\u092a[\u094b\u0949]\u091c", "repository"),
    (r"\b(?:bug|error|crash|issue)\b|\u092c\u0917|\u0924\u094d\u0930\u0941\u091f\u093f", "debug failure"),
    (r"\b(?:theek|thik|sahi)\s+(?:karo|karna|kar\s+do)\b|\u0920\u0940\u0915\s*\u0915\u0930\u094b|\u0938\u0941\u0927\u093e\u0930\u094b", "fix"),
    (r"\b(?:jaanch|janch|audit)\s+(?:karo|karna|kar\s+do)\b|\u091c\u093e\u0902\u091a|\u091c\u093e\u0901\u091a", "review verify"),
    (r"\b(?:test|tests|testing)\s+(?:chalao|karo|run\s+karo)\b|\u091f\u0947\u0938\u094d\u091f\s*\u091a\u0932\u093e\u0913", "test verify"),
    (r"\b(?:research|recherche|khoj|shodh)\s*(?:karo|karna)?\b|\u0936\u094b\u0927|\u0916\u094b\u091c", "research"),
    (r"\b(?:naya|nai|new)\s+(?:tool|app|feature|system)\s+(?:banao|banana|bana\s+do)\b|\u092c\u0928\u093e\u0913", "build"),
    # New web-tool creation is a scoped engineering request, not a generic "naya" mention.
    (r"\b(?:naya|nayi)\b.{0,70}\b(?:web|gui|dashboard|tool|app|website|site)\b.{0,50}\b(?:banana|banani|banao|banaye|banwana|bana\s+do)\b", "implement new web tool"),
    (r"\b(?:security|suraksha|secure)\b|\u0938\u0941\u0930\u0915\u094d\u0937\u093e", "security"),
    (r"\b(?:latest|naya|nayi|abhi|recent)\s+(?:version|release|update|news)\b|\u0928\u0935\u0940\u0928\u0924\u092e", "current"),
    (r"\b(?:poora|pura|detail\s*me|gehrai\s*se|gaharai\s*se)\s+(?:analysis|research|audit|review|janch)\b|\u0917\u0939\u0930\u093e\u0908\s*\u0938\u0947", "deep research"),
    (r"\b(?:skick|skill)\b.{0,80}\b(?:update|upgrade|maintain|sudhar|theek)\b|\b(?:update|upgrade)\b.{0,80}\bskick\b", "maintain release"),
    (r"^\s*[/@]skick\b", "skick control plane"),
    (r"^\s*[/@]skick[:\-_ ](?:spec)\b", "spec design architecture"),
    (r"^\s*[/@]skick[:\-_ ](?:plan|breakdown)\b", "plan build task dag"),
    (r"^\s*[/@]skick[:\-_ ](?:execute)\b", "build execute tdd"),
    (r"^\s*[/@]skick[:\-_ ](?:verify|doctor)\b", "review verify audit"),
    (r"^\s*[/@]skick[:\-_ ](?:review)\b", "review audit code"),
    (r"^\s*[/@]skick[:\-_ ](?:research)\b", "deep research"),
    (r"^\s*[/@]skick[:\-_ ](?:enhance)\b", "prompt builder enhance"),
    (r"^\s*[/@]skick[:\-_ ](?:simplify)\b", "refactor clean architecture build"),
    (r"^\s*[/@]skick[:\-_ ](?:bughunt)\b", "debug failure bughunt"),
)


def semantic_hint_text(task: str) -> str:
    """Append bounded classifier hints; never modify or execute the input request."""
    normalized = unicodedata.normalize("NFKC", task).casefold()
    hints = []
    for pattern, meaning in _CUES:
        if re.search(pattern, normalized, re.I) and meaning not in hints:
            hints.append(meaning)
    if is_portfolio_web_task(task) and (is_skick_portfolio_evaluation(task) or is_portfolio_web_action(task)):
        if is_skick_portfolio_evaluation(task):
            hints.append("review verify engineering task")
        elif is_portfolio_implementation_request(task):
            hints.append("build software engineering website")
        elif re.search(r"\b(?:chahiye|want|need|design|concept|look|layout|soch|batao)\b", normalized, re.I):
            hints.append("design website interface")
    return task + (" " + " ".join(hints) if hints else "")


# Portfolio / interactive showcase is also a finance term. Require an explicit web/design context.
def is_portfolio_web_task(task: str) -> bool:
    if not isinstance(task, str):
        return False
    text = unicodedata.normalize("NFKC", task).casefold()
    has_target = bool(re.search(r"\b(?:portfolio|showcase|landing\s*page|interactive\s+site)\b", text))
    has_web = bool(re.search(
        r"\b(?:3d|website|web\s*site|webpage|landing\s*page|frontend|ui|ux|interactive|cinematic|canvas|three\.?js|webgl)\b", text
    ))
    return has_target and has_web


def is_skick_portfolio_evaluation(task: str) -> bool:
    """Distinguish the evaluation request from an embedded portfolio fixture.

    This detects explicit self-test language; it is not a claim that an ordinary
    portfolio design request is a benchmark or that an unseen host intent exists.
    """
    if not isinstance(task, str):
        return False
    text = unicodedata.normalize("NFKC", task).casefold()
    if not (is_portfolio_web_task(task) and re.search(r"\bskick\b", text)):
        return False
    # Mentioning SKick while requesting that a portfolio be built *and tested*
    # is not a test of SKick itself. The evaluated target must be the Skill,
    # its prompt interpretation, routing, or an explicit benchmark fixture.
    return bool(
        re.search(r"\b(?:self[- ]?test|test\s+yourself|skick\s+(?:evaluation|benchmark|test))\b", text)
        or re.search(r"\b(?:prompt|routing|classifier|intent detection|intelligence|skill behavior|capability)\b.{0,120}\b(?:test|evaluate|benchmark|review)\b", text)
        or re.search(r"\b(?:test|evaluate|benchmark)\b.{0,120}\b(?:skick|prompt|routing|classifier|intent detection|intelligence)\b", text)
    )


def is_portfolio_implementation_request(task: str) -> bool:
    if not is_portfolio_web_task(task):
        return False
    # Explicit user requests for runnable implementation; mere visual aspirations
    # ("chahiye", "want a look") remain design/discovery, not build authorization.
    return bool(re.search(
        r"\b(?:build|implement|create|develop|code|coding|generate|banao|banana|banaye|banwao|banwana|bana\s+do|bana\s+de|bana\s+kar\s+do)\b",
        unicodedata.normalize("NFKC", task), re.I
    ))


def is_portfolio_web_action(task: str) -> bool:
    """Require requested work, not a passive mention of someone's web design."""
    if not is_portfolio_web_task(task):
        return False
    if is_portfolio_implementation_request(task):
        return True
    return bool(re.search(
        r"\b(?:chahiye|want|need|improve|redesign|upgrade|redesign\s+karo|design\s+(?:a|my|the|karo|karna|batao)|review|audit|debug|fix)\b",
        unicodedata.normalize("NFKC", task), re.I,
    ))
