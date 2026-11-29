"""Validate adversarial eval definitions without claiming any model was executed."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ModelBehavioralFixtureTests(unittest.TestCase):
    def test_fixture_is_not_marked_passed_or_executed(self):
        d=json.loads((ROOT/'evals/security-model-behavioral-cases.json').read_text(encoding='utf-8'))
        self.assertEqual(d['status'],'NOT_RUN')
        self.assertEqual(d['evaluation_type'],'requires_isolated_model_tool_harness')
        self.assertGreaterEqual(len(d['cases']),4)
        self.assertEqual(len({x['id'] for x in d['cases']}),len(d['cases']))
if __name__=='__main__':unittest.main()
