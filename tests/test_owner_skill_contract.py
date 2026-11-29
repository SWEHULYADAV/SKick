"""Static wiring checks for the owner's progressive engineering/research profile.

These tests intentionally do NOT assert model obedience or live MCP behavior.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class OwnerSkillContract(unittest.TestCase):
    def test_root_has_on_demand_profile_and_upstream_navigation(self):
        root = (ROOT/'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('core/owner-engineering-profile.md', root)
        self.assertIn('docs/ENGINEERING_REFERENCE_ADAPTATIONS.md', root)
        self.assertLess(len(root.splitlines()), 500)

    def test_prompt_lateral_and_review_have_explicit_proof_contract(self):
        checks = {
            'core/prompt-enhancement.md': ['PRE-FLIGHT FIDELITY', 'PROMPT TEST LOOP'],
            'core/coverage-and-lateral-search.md': ['DISCONFIRMATION CHECK', 'EVIDENCE SATURATION'],
            'core/verified-review-and-simplification.md': ['DIFF-BASED REVIEW CONTRACT', 'NO REVIEWER IMPERSONATION'],
            'core/owner-engineering-profile.md': ['scripts/verify_owner_project.py', 'MCP_NOT_APPLICABLE'],
        }
        for name, markers in checks.items():
            with self.subTest(name=name):
                text = (ROOT/name).read_text(encoding='utf-8')
                for marker in markers:
                    self.assertIn(marker, text)

    def test_upstream_research_records_prompt_research_review_and_design(self):
        text = (ROOT/'docs/ENGINEERING_REFERENCE_ADAPTATIONS.md').read_text(encoding='utf-8')
        for item in ('coderabbitai/skills', 'obra/superpowers', 'Prompt-Engineering-Guide', 'deep-research', 'microsoft/playwright-mcp'):
            with self.subTest(item=item):
                self.assertIn(item, text)

    def test_live_model_fixture_is_explicitly_not_run(self):
        path = ROOT/'evals/owner-engineering-behavioral-fixture.json'
        data = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(data['execution_status'], 'NOT_RUN')
        self.assertGreaterEqual(len(data['cases']), 8)
        required = {'id','task','expected_behavior','required_evidence'}
        for case in data['cases']:
            self.assertTrue(required.issubset(case))


if __name__ == '__main__':
    unittest.main()
