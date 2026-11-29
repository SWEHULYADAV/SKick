"""Portable, bounded conversation context and clarification compiler.

Consumes only host-supplied user turns and optional structured metadata. This
cannot access ChatGPT memory or hidden transcripts by itself; unavailable context
is represented explicitly. No autonomous tool calls, persistence or approvals.
"""
from __future__ import annotations

import re
from typing import Any, Mapping

from .constraint_signals import extract_requirement_items
from .intent_signals import is_portfolio_web_task, is_skick_portfolio_evaluation


class ContextError(ValueError):
    pass


def _text(value: Any, *, label: str, max_chars: int = 12000) -> str:
    if not isinstance(value, str) or len(value) > max_chars:
        raise ContextError(f'{label} must be a string of at most {max_chars} characters')
    return value


def _answered_design_scope(content: str) -> bool:
    return bool(re.search(r'\b(?:both|dono|visual\s+redesign\s+and\s+usability|visual\s+and\s+functional|sirf\s+visual|only\s+visual|only\s+usability)\b', content, re.I))


def compile_conversation(task: str, *, history: list[dict[str, Any]] | None = None,
                         project_id: str | None = None) -> dict[str, Any]:
    """Compile user-authored decisions; ignore assistant/tool text as authority.

    Project separation is explicit: with a project id, only matching user turns
    are used; without one, only untagged turns are considered. This conservative
    scope prevents accidental cross-project requirements.
    """
    task = _text(task, label='task').strip()
    if not task:
        raise ContextError('task must be non-empty')
    if history is not None and (not isinstance(history, list) or len(history) > 250):
        raise ContextError('history must be a list with at most 250 turns')
    if project_id is not None:
        project_id = _text(project_id, label='project_id', max_chars=128)
    turns = list(history or []) + [{'role': 'user', 'project_id': project_id, 'content': task, 'id': 'current'}]
    decisions: dict[str, dict[str, str]] = {}
    ignored = 0
    scoped_turns = 0
    answered: set[str] = set()
    soft_preferences: list[str] = []
    contradictions: list[str] = []
    superseded: list[dict[str, str]] = []
    current_req_keys: set[str] = set()
    for idx, turn in enumerate(turns):
        if not isinstance(turn, Mapping):
            raise ContextError('each history entry must be an object')
        if turn.get('role') != 'user' or turn.get('origin') not in (None, 'user', 'chat'):
            ignored += 1
            continue
        # Explicitly tagged projects never cross boundaries; untagged prior
        # messages are not silently assigned to a known project.
        if turn.get('project_id') != project_id:
            ignored += 1
            continue
        content = _text(turn.get('content'), label='turn.content')
        scoped_turns += 1
        if turn.get('reply_to_question') == 'portfolio_scope':
            answered.add('portfolio_scope')
        if _answered_design_scope(content) and (turn.get('reply_to_question') == 'design_scope'
                or re.search(r'\b(?:visual|usabil\w*|gui|ui|design|redesign|functionality)\b', content, re.I)):
            answered.add('design_scope')
        for framework in ('React', 'Vue', 'Tailwind', 'Flask', 'FastAPI'):
            if (re.search(r'\b(?:do not use|no|never use|avoid)\s+' + framework + r'\b', content, re.I)
                and re.search(r'(?:^|[,;])\s*(?:now\s+|ab\s+)?use\s+' + framework + r'\b', content, re.I)):
                contradictions.append(f'Same user turn both requires and rejects {framework}')
        source_id = str(turn.get('id') or f'turn-{idx + 1}')[:128]
        preference = re.search(r'\b(?:i\s+prefer|prefer|my preference is)\s+(?:using\s+)?([A-Za-z0-9.+-]+)\b', content, re.I)
        soft_key = preference.group(1).casefold() if preference else None
        if preference:
            soft_preferences.append(f'Prefer {preference.group(1)} when feasible')
        for item in extract_requirement_items(content):
            if soft_key and soft_key in item['requirement'].casefold() and not re.search(r'\b(?:must use|required|mandatory)\b', content, re.I):
                continue
            key = item['key']
            proposed = item['requirement']
            previous = decisions.get(key)
            if previous and previous['requirement'] != proposed:
                superseded.append(previous)
            decisions[key] = {'requirement': proposed, 'source_id': source_id, 'project_id': project_id or '', 'key': key,
                              'kind': 'explicit' if source_id == 'current' else 'inherited'}
            if source_id == 'current':
                current_req_keys.add(key)
    all_records = list(decisions.values())
    locked = [record['requirement'] for record in all_records]
    reference_dependent = bool(re.search(r'\b(?:wahi|same as before|last discussion|pehle wala|previous (?:stack|decision))\b', task, re.I))
    missing_reference = reference_dependent and not bool(all_records)
    return {
        'project_id': project_id,
        'current_goal': task,
        'context_availability': 'missing' if history is None else ('provided_empty' if not history else 'supplied'),
        'context_scope': 'explicit_project_only' if project_id else 'untagged_turns_only',
        'hard_constraints': locked,
        'decisions': decisions,
        'requirement_trace': all_records,
        'rejected_approaches': [record['requirement'] for record in all_records if record['requirement'].startswith('Do not use')],
        'superseded': superseded,
        'soft_preferences': list(dict.fromkeys(soft_preferences)),
        'contradictions': contradictions,
        'unresolved_references': ['Previous project stack unavailable'] if missing_reference else [],
        'resolved_questions': sorted(answered),
        'current_explicit_requirement_keys': sorted(current_req_keys),
        'ignored_non_authoritative_or_out_of_project_turns': ignored,
        'user_turns_considered': scoped_turns,
        'proof_level': 'CALLER_DECLARED_USER_ROLES_NOT_HOST_ATTESTED',
    }


def plan_clarification(context: Mapping[str, Any], *, mode: str = 'auto') -> dict[str, Any]:
    """Ask at most one consequential question in automatic mode, otherwise execute.

    This deterministic contract is not semantic autonomy; use host-model judgment
    for complex ambiguity while retaining source/approval limits.
    """
    if mode not in {'auto', 'quick', 'interactive', 'deep_discovery', 'execute', 'prompt_only'}:
        raise ContextError(f'unsupported interaction mode {mode}')
    task = _text(context.get('current_goal'), label='current_goal')
    lower = task.casefold()
    decisive = bool(re.search(r'\b(?:delete|drop|wipe|destroy|erase|publish|deploy)\b.{0,80}\b(?:production|live|permanently|public)\b|\bproduction\b.{0,80}\b(?:delete|drop|wipe|destroy)\b', lower))
    skip = bool(re.search(r'\b(?:just do it|no questions|seedha\s+kar|questions\s+mat\s+puch|bina\s+(?:sawal|questions))\b', lower))
    simple = bool(re.search(r'^\s*(?:rename\s+(?:variable\s+)?\w+\s+to\s+\w+\s+in\s+\S+|fix\s+typo\b|what\s+is\b)', lower))
    questions: list[dict[str, str]] = []
    if context.get('contradictions'):
        questions.append({'key': 'requirement_conflict', 'question': 'These requirements conflict. Which one should be authoritative for this project?'})
    elif decisive:
        questions.append({'key': 'authorization', 'question': 'Is the exact production target and irreversible action explicitly authorized? Please identify the authorized scope.'})
    elif not skip and mode not in {'quick', 'execute', 'prompt_only'}:
        if context.get('unresolved_references'):
            questions.append({'key': 'missing_history', 'question': 'Which previous project or stack should I retain? That context is not available here.'})
        elif is_skick_portfolio_evaluation(task):
            # The embedded portfolio request is test data, not a build authorization.
            pass
        elif is_portfolio_web_task(task):
            if ('portfolio_scope' not in context.get('resolved_questions', [])
                    and not re.search(r'\b(?:about\s+(?:me|section)|projects?\s+(?:section|gallery)|contact\s+(?:section|form)|placeholder\s+content)\b', lower)):
                questions.append({'key': 'portfolio_scope',
                                  'question': 'Which portfolio sections/assets are required, or should I use clearly labeled placeholders?'})
        elif re.search(r'\b(?:gui|ui|dashboard|frontend|design)\b', lower) and re.search(r'\b(?:modern|better|improv\w*|enhanc\w*|ache|accha|professional|redesign)\b', lower):
            if 'design_scope' not in context.get('resolved_questions', []) and not re.search(r'\b(?:logic|api|database|security)\b', lower):
                questions.append({'key':'design_scope','question':'Should I focus on visual redesign only, or also improve usability and interaction behavior?'})
        elif re.search(r'^\s*(?:build\s+(?:an?\s+)?app|make\s+(?:a\s+)?tool)\s*[.!]?\s*$', lower):
            questions.append({'key': 'purpose', 'question': 'What is the primary purpose and expected user outcome of this tool?'})
    if simple or (skip and not decisive):
        questions = []
    selected_mode = mode if mode != 'auto' else ('interactive' if questions else ('quick' if simple else 'execute'))
    return {
        'mode': selected_mode,
        'questions': questions[:3],
        'needs_user_answer': bool(questions),
        'can_execute': not questions,
        'guidance': 'Host may require additional authorization before consequential actions; local mode does not grant permission.',
    }
