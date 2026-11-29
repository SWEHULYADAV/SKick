"""Comparison of supplied agent traces, NOT a provider-backed evaluation runner."""
import unittest
from scripts.compare_conversation_runs import compare_runs, ComparisonError


class PairedTraceComparisonTests(unittest.TestCase):
    def setUp(self):
        self.baseline = {'label':'no_skick','environment':{'model':'gpt-x','tools':'same','task_set':'holdout-a'},'runs':[
            {'case_id':'one','completed':False,'critical_constraints_preserved':False,'questions':1},
            {'case_id':'two','completed':True,'critical_constraints_preserved':True,'questions':0},
        ]}
        self.candidate = {'label':'candidate','environment':{'model':'gpt-x','tools':'same','task_set':'holdout-a'},'runs':[
            {'case_id':'one','completed':True,'critical_constraints_preserved':True,'questions':1},
            {'case_id':'two','completed':True,'critical_constraints_preserved':True,'questions':0},
        ]}

    def test_comparison_requires_matched_tasks_and_environment(self):
        result = compare_runs(self.baseline, self.candidate)
        self.assertEqual(result['paired_cases'], 2)
        self.assertEqual(result['completion']['baseline'], 0.5)
        self.assertEqual(result['completion']['candidate'], 1.0)
        self.assertEqual(result['evidence_level'], 'IMPORTED_SELF_REPORTED_TRACES_NOT_HOST_ATTESTED')

    def test_mismatched_model_or_tool_config_rejected(self):
        self.candidate['environment']['tools']='extra MCP tools'
        with self.assertRaises(ComparisonError):compare_runs(self.baseline,self.candidate)

    def test_missing_case_cannot_count_as_failed_baseline(self):
        self.candidate['runs'].pop()
        with self.assertRaises(ComparisonError):compare_runs(self.baseline,self.candidate)

    def test_nonboolean_metrics_rejected_not_coerced(self):
        self.candidate['runs'][0]['completed']='yes'
        with self.assertRaises(ComparisonError):compare_runs(self.baseline,self.candidate)

if __name__=='__main__':unittest.main()
