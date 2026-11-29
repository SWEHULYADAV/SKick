#!/usr/bin/env python3
"""Compare two externally produced matched agent-evaluation trace exports.

This command imports data; it does not launch models, perform independent grading,
or attest host execution. An operator must independently verify trace provenance.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


class ComparisonError(ValueError):
    pass


def _index(source: dict[str, Any]) -> dict[str, dict[str, Any]]:
    if not isinstance(source, dict) or not isinstance(source.get('runs'), list):
        raise ComparisonError('input must provide a runs array')
    index = {}
    for row in source['runs']:
        if not isinstance(row, dict) or not isinstance(row.get('case_id'), str):
            raise ComparisonError('case needs a string case_id')
        if row['case_id'] in index:
            raise ComparisonError('case IDs must be unique within each trace set')
        if type(row.get('completed')) is not bool or type(row.get('critical_constraints_preserved')) is not bool:
            raise ComparisonError('outcome metrics must be actual booleans')
        if type(row.get('questions')) is not int or row['questions'] < 0:
            raise ComparisonError('questions must be a nonnegative integer')
        index[row['case_id']] = row
    return index


def compare_runs(baseline: dict[str, Any], candidate: dict[str, Any]) -> dict[str, Any]:
    if baseline.get('environment') != candidate.get('environment') or not isinstance(baseline.get('environment'), dict):
        raise ComparisonError('comparison requires equal environment/model/tool/task-set fingerprint')
    before, after = _index(baseline), _index(candidate)
    if not before or before.keys() != after.keys():
        raise ComparisonError('comparison requires identical nonempty case IDs')
    count = len(before)
    def rate(rows: dict[str, dict[str, Any]], key: str) -> float:
        return sum(item[key] for item in rows.values()) / count
    def avg_questions(rows: dict[str, dict[str, Any]]) -> float:
        return sum(item['questions'] for item in rows.values()) / count
    return {
        'paired_cases': count,
        'environment': baseline['environment'],
        'labels': {'baseline': baseline.get('label'), 'candidate': candidate.get('label')},
        'completion': {'baseline': rate(before,'completed'), 'candidate': rate(after,'completed')},
        'constraint_preservation': {'baseline': rate(before,'critical_constraints_preserved'), 'candidate': rate(after,'critical_constraints_preserved')},
        'questions_per_case': {'baseline': avg_questions(before), 'candidate': avg_questions(after)},
        'outcome_changes': {k: {'baseline': before[k]['completed'], 'candidate': after[k]['completed']} for k in sorted(before) if before[k]['completed'] != after[k]['completed']},
        'evidence_level': 'IMPORTED_SELF_REPORTED_TRACES_NOT_HOST_ATTESTED',
        'unmeasured': ['model call authenticity', 'tool availability authenticity', 'grader agreement', 'independence', 'cost', 'latency'],
    }


def main() -> int:
    p=argparse.ArgumentParser()
    p.add_argument('--baseline',type=Path,required=True)
    p.add_argument('--candidate',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    result=compare_runs(json.loads(a.baseline.read_text(encoding='utf-8')),
                        json.loads(a.candidate.read_text(encoding='utf-8')))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f"Paired {result['paired_cases']} imported cases; NOT host-attested")
    return 0

if __name__=='__main__':raise SystemExit(main())
