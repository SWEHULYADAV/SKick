#!/usr/bin/env python3
"""Evaluate only the portable deterministic conversation/constraint contract.

Not a substitute for independent multi-session ChatGPT A/B evaluation.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.conversation import compile_conversation, plan_clarification
from runtime.prompt_intelligence import interpret_task, validate_requirement_preservation


def run_suite(cases: list[dict]) -> dict:
    rows = []
    for case in cases:
        try:
            context = compile_conversation(case['task'], history=case.get('history'), project_id=case.get('project_id'))
            answer = interpret_task(case['task'], mode='strict_spec', context=context)
            check = validate_requirement_preservation(answer)
            clarification = plan_clarification(context)
            actual_text = '\n'.join(answer.constraints).casefold()
            checks = []
            for term in case.get('expect_constraints', []):
                checks.append({'check': 'constraint:' + term, 'passed': term.casefold() in actual_text})
            for term in case.get('forbid_constraints', []):
                # Compare whole normalized requirement entries to avoid substring false positives.
                checks.append({'check': 'forbid:' + term, 'passed': not any(v.casefold() == term.casefold() for v in answer.constraints)})
            keys = [q['key'] for q in clarification['questions']]
            checks.append({'check': 'question_keys', 'passed': keys == case.get('expect_question_keys', [])})
            checks.append({'check': 'trace_consistency', 'passed': check['passed']})
            rows.append({'id': case['id'], 'passed': all(c['passed'] for c in checks), 'checks': checks,
                         'question_keys': keys, 'constraint_count': len(answer.constraints)})
        except Exception as exc:
            rows.append({'id': case.get('id'), 'passed': False, 'error': f'{type(exc).__name__}: {exc}'})
    return {'suite': 'rc7-local-conversation-compiler', 'proof_type': 'deterministic_local_runtime',
            'summary': {'cases': len(rows), 'passed': sum(r['passed'] for r in rows),
                        'failed': sum(not r['passed'] for r in rows), 'host_model_tests': 'NOT_RUN',
                        'comparative_AB': 'NOT_RUN'}, 'results': rows}


def main() -> int:
    ap=argparse.ArgumentParser()
    ap.add_argument('--suite', type=Path, default=ROOT / 'evals/conversation-rc7-cases.json')
    ap.add_argument('--output', type=Path, required=True)
    args=ap.parse_args()
    suite=json.loads(args.suite.read_text(encoding='utf-8'))
    if not isinstance(suite, dict) or not isinstance(suite.get('cases'), list):
        raise SystemExit('invalid suite')
    result=run_suite(suite['cases'])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    print(json.dumps(result['summary']))
    return 0 if result['summary']['failed'] == 0 else 1

if __name__=='__main__':raise SystemExit(main())
