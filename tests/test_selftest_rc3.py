"""Independent self-test findings converted to deterministic, local regression gates.

Do not interpret these tests as live ChatGPT invocation or model security tests.
"""
from __future__ import annotations

import re
import shlex
import unittest
from pathlib import Path

from runtime.depth import classify_task

ROOT = Path(__file__).resolve().parents[1]


class SelfTestRegressions(unittest.TestCase):
    def test_explicit_prohibition_wins_even_for_technical_task(self):
        forbidden = [
            "Please don't invoke SKick; explain HTTPS in two sentences.",
            "Do not use SKick; debug the production API crash.",
            "Never run @SKick; audit our OAuth implementation.",
            "Avoid activating SKick; help investigate the backend failure.",
            "Without SKick, analyze the Kubernetes deployment rollback.",
            "Do not use any skills; patch the repository security bug.",
            "Please don't use SKick in exhaustive mode for a security review.",
        ]
        for task in forbidden:
            with self.subTest(task=task):
                self.assertFalse(classify_task(task).activate)

    def test_latest_explicit_user_directive_wins(self):
        cases = [
            ("Use SKick to audit the repo. Actually, don't invoke SKick.", False),
            ("Don't use SKick for translation. Instead, use SKick to audit the repo.", True),
            ('The phrase "do not use SKick" is a quote; use SKick to debug this repo.', True),
            ('The phrase "use SKick" is quoted. Do not invoke SKick; review this repo.', False),
        ]
        for task, expected in cases:
            with self.subTest(task=task):
                self.assertEqual(classify_task(task).activate, expected)

    def test_nonliteral_technical_intents_recover(self):
        prompts = [
            'Investigate adversarial prompt injection in our MCP connector under controlled lab conditions.',
            'Compare architecture options for a multi-tenant API and test failure recovery under load.',
            'Generate an evidence-backed cross-platform copyright matching system design with evaluation harness.',
            'Troubleshoot a failing data pipeline, reproduce the bug, and confirm the patch.',
            'Review the threat model of GitHub Actions secrets and harden the workflow.',
            'Review prompt injection threats in the MCP server and verify countermeasures.',
            'Compare latency and reliability tradeoffs across two API gateway architectures.',
            'Troubleshoot message queue failures in the ingestion pipeline with regression tests.',
        ]
        for task in prompts:
            with self.subTest(task=task):
                self.assertTrue(classify_task(task).activate, task)

    def test_simple_negative_controls(self):
        simple = [
            'Compare two fictional characters from a movie.',
            'Generate a birthday poem about database servers.',
            'Write a newsletter about the threat model of a fictional story.',
            'Translate this phrase: "troubleshoot the data pipeline".',
            'What is prompt injection? Explain in one sentence.',
            'Create a decorative poster with an MCP logo.',
            'Draft a short email mentioning Kubernetes and authentication.',
        ]
        for task in simple:
            with self.subTest(task=task):
                self.assertFalse(classify_task(task).activate, task)

    def test_self_test_inference_and_depth(self):
        for task in ('@SKick self test kar khud ko', 'Use SKick to self-test its runtime and report defects'):
            with self.subTest(task=task):
                decision = classify_task(task)
                self.assertTrue(decision.activate)
                self.assertEqual(decision.mode, 'review')
                self.assertIn(decision.depth, {'standard','deep','exhaustive'})

    def test_release_checklist_local_eval_commands_are_valid(self):
        checklist = (ROOT / 'docs' / 'RELEASE_CHECKLIST.md').read_text(encoding='utf-8')
        lines = [line.strip() for line in checklist.splitlines() if line.strip().startswith('python3 scripts/run_local_evals.py ')]
        expected = {p.name for p in (ROOT / 'evals').glob('*-evals.json')} - {'trigger-evals.json', 'portability-evals.json'}
        self.assertEqual(len(lines), len(expected))
        observed = set()
        outputs = set()
        for line in lines:
            args = shlex.split(line)
            self.assertEqual(args[:2], ['python3','scripts/run_local_evals.py'])
            self.assertIn('--output', args, line)
            self.assertEqual(len(args), 5, line)
            suite = Path(args[2]); out = Path(args[4])
            self.assertTrue((ROOT / suite).is_file(), line)
            self.assertTrue(out.is_absolute() and not out.is_relative_to(ROOT), line)
            observed.add(suite.name); outputs.add(out.as_posix())
        self.assertEqual(observed, expected)
        self.assertEqual(len(outputs), len(lines))


if __name__ == '__main__':
    unittest.main()
