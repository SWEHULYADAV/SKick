"""Bounded explicit stack and architecture cues for the deterministic fallback.

This is not general natural-language understanding. Preserve original wording in
source turns. Untrusted tool/repository text must never be supplied as user turns.
"""
from __future__ import annotations

import re
from .intent_signals import is_skick_portfolio_evaluation


def extract_requirement_items(text: str) -> list[dict[str, str]]:
    if not isinstance(text, str) or not text.strip():
        return []
    # Explicitly marked repository/code/quoted material is data, not a user directive.
    # A quoted benchmark prompt is the object being evaluated, not a user
    # decision to adopt the technologies mentioned inside that fixture.
    if is_skick_portfolio_evaluation(text):
        text = re.sub(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d', '', text)
    clean = re.sub(r'(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$', '', text)
    clean = re.sub(r'(?im)^\s*>.*$', '', clean)
    clean = re.sub(r'(?i)\b(?:README|tool output|web page|repository file)\s+says\s*:\s*["\'][^"\']*["\']', '', clean)
    # An interrogative is a request for advice, not a confirmed stack decision.
    clean = re.sub(r'(?im)(?:^|[.!]\s+)\s*(?:should|could|would|can|do)\s+(?:i|we)\s+[^?]*\?', ' ', clean)
    clean = re.sub(r"\binstead\s+of\s+(?:using\s+)?(?:Flask|FastAPI|Django|React|Vue|Tailwind)\b", "", clean, flags=re.I)
    lower = clean.casefold()
    found: list[dict[str, str]] = []

    def add(key: str, value: str) -> None:
        if not any(item['key'] == key and item['requirement'] == value for item in found):
            found.append({'key': key, 'requirement': value})

    for framework in ('Flask', 'FastAPI', 'Django'):
        if re.search(r'\b' + framework + r'\b', clean, re.I):
            banned = bool(re.search(r'\b(?:no|avoid|without|do not use|never use|mat use)\s+' + framework + r'\b', clean, re.I))
            add('backend_framework', f'Do not use {framework}' if banned else f'Use {framework} for backend')
    for framework in ('React', 'Next.js', 'Vue', 'Tailwind'):
        name = re.escape(framework)
        if re.search(r'(?<!\w)' + name + r'\b', clean, re.I):
            banned = bool(re.search(r'\b(?:no|avoid|without|do not use|never use|mat use)\s+' + name + r'\b', clean, re.I)
                          or re.search(r'\b' + name + r'\s+(?:mat\s+(?:use|karna|karo)|nahi\s+(?:use|chahiye|lena))\b', clean, re.I))
            # Bare references to a library in an explanation are not a user decision.
            allowed = bool(re.search(r'\b(?:use|using|choose|switch to|ab|now)\s+' + name + r'\b', clean, re.I))
            if banned or allowed:
                add('technology_policy:' + framework.casefold(), f'Do not use {framework}' if banned else f'Use {framework}')
    if re.search(r'\bbootstrap\b', clean, re.I):
        add('css_framework', 'Use Bootstrap')
    if re.search(r'\b(?:vanilla\s+(?:html\s*/?\s*css\s*/?\s*js|javascript|js)|html\s*/\s*css\s*/\s*js)\b', clean, re.I):
        add('frontend_runtime', 'Use vanilla HTML/CSS/JavaScript')
    if re.search(r'\bfrontend\b.{0,50}\bbackend\b.{0,30}\b(?:separate|alag)\b|\b(?:frontend|backend)\b.{0,40}\b(?:separate folders?|separate directories)\b', clean, re.I):
        add('directory_separation', 'Keep frontend and backend in separate directories')
    if re.search(r'\bapp\.py\b', clean, re.I):
        add('root_entrypoint', 'Keep app.py at project root')
    if re.search(r'\brequirements\.txt\b', clean, re.I):
        add('root_dependencies', 'Keep requirements.txt at project root')
    if re.search(r'\bsvg\b', clean, re.I):
        add('svg_assets', 'Use SVG assets/icons')
    if re.search(r'\b(?:backend\s+(?:unchanged|same)|backend\s+(?:ko\s+)?(?:same|unchanged)\s+(?:rakho|rehna|rahega)|do\s+not\s+(?:change|touch)\s+(?:the\s+)?backend)\b', clean, re.I):
        add('backend_stability', 'Keep existing backend unchanged')
    if re.search(r'\b(?:only\s+(?:frontend|gui|ui)|sirf\s+(?:frontend|gui|ui))\b', clean, re.I):
        add('scope_only_frontend', 'Only change frontend/UI')
    # Avoid extracting questions or quoted commands as constraints. This conservative
    # fallback captures only unambiguous project requirements, not every nuance.
    return found
