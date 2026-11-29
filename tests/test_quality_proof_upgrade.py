"""Measurable RC7 research/decision/capability/proof contracts."""
import unittest
from runtime.state import add_evidence, new_run_state
from runtime.research_ledger import summarize_candidate_novelty, record_hypothesis_assessment, ResearchLedgerError
from runtime.capabilities import select_capability
from runtime.model import CapabilitySnapshot, CapabilityRecord, CapabilityState
from runtime.claims import add_claim
from runtime.proof_reporting import change_proof_summary


class ResearchQualityTests(unittest.TestCase):
    def test_novelty_deduplicates_links_and_counts_lateral_contribution(self):
        state = new_run_state('research')
        eid = add_evidence(state, 'source_code', 'repo inspected', status='observed', source='https://github.com/org/tool')
        findings = [
            {'name':'Tool-A','url':'https://github.com/org/tool','direction':'direct','evidence_ids':[eid], 'usable':True},
            {'name':'Tool-A fork label','url':'https://github.com/org/tool/','direction':'lateral','evidence_ids':[eid],'usable':True},
            {'name':'Novel-B','url':'https://github.com/org/novel','direction':'lateral','evidence_ids':[],'usable':True},
            {'name':'Novel-C','url':'https://github.com/org/confirmed','direction':'lateral','evidence_ids':[],'usable':False},
        ]
        result = summarize_candidate_novelty(state, findings)
        self.assertEqual(result['unique_candidates'], 3)
        self.assertEqual(result['duplicates'], 1)
        self.assertEqual(result['incremental_lateral_candidates'], 2)
        self.assertEqual(result['evidence_linked_usable'], 1)
        self.assertEqual(result['global_recall'], 'NOT_MEASURED')
        self.assertEqual(result['proof_level'], 'SELF_REPORTED_NOT_HOST_ATTESTED')

    def test_unknown_candidate_evidence_rejected(self):
        with self.assertRaises(ResearchLedgerError):
            summarize_candidate_novelty(new_run_state('x'), [{'name':'X','url':'https://example.com', 'direction':'direct','evidence_ids':['ev-missing']}])

    def test_counterexample_needs_evidence_for_tested_status(self):
        state=new_run_state('x')
        with self.assertRaises(ResearchLedgerError):
            record_hypothesis_assessment(state, hypothesis='SQLite works', alternative='Database locked', test='Concurrent writes', outcome='refuted', evidence_ids=[])
        eid=add_evidence(state, 'test_result','concurrency',status='passed',source='local')
        r=record_hypothesis_assessment(state, hypothesis='SQLite works', alternative='Database locked', test='Concurrent writes', outcome='refuted', evidence_ids=[eid])
        self.assertEqual(r['evidence_ids'], [eid])
        self.assertEqual(r['proof_level'],'SELF_REPORTED_NOT_HOST_ATTESTED')


class CapabilityAndProofTests(unittest.TestCase):
    def test_capability_router_never_claims_unknown_mcp_available(self):
        s=CapabilitySnapshot(project='x', capabilities={
            'mcp':CapabilityRecord(state=CapabilityState.UNKNOWN),
            'shell':CapabilityRecord(state=CapabilityState.AVAILABLE,provider='bash'),
        })
        r=select_capability(s,'TEST', preferred=('mcp','shell'), allow_external=False)
        self.assertEqual(r['provider'], 'shell')
        self.assertEqual(r['status'], 'AVAILABLE')
        self.assertNotIn('mcp', r['selected'])

    def test_capability_requires_explicit_permission_for_external(self):
        s=CapabilitySnapshot(project='x', capabilities={'mcp':CapabilityRecord(state=CapabilityState.AVAILABLE, provider='untrusted')})
        r=select_capability(s, 'TEST', preferred=('mcp',), allow_external=False)
        self.assertEqual(r['status'], 'BLOCKED')
        self.assertIsNone(r['provider'])

    def test_evidence_reporting_does_not_certify_local_tests_as_live(self):
        state=new_run_state('fix')
        claim_id=add_claim(state,'Fix applied',claim_type='code_change')
        eid=add_evidence(state,'test_result','unit test',status='passed',source='pytest',metadata={'supports_claim_ids':[claim_id]})
        row=change_proof_summary(state, claim_id, affected_files=['runtime/handler.py'], command='python -m unittest')
        self.assertEqual(row['level'],'LOCALLY_TESTED')
        self.assertEqual(row['evidence_ids'],[eid])
        self.assertEqual(row['host_verified'],False)

    def test_evidence_reporting_without_bound_test_remains_unverified(self):
        state=new_run_state('fix')
        cid=add_claim(state,'Fix applied',claim_type='code_change')
        add_evidence(state,'test_result','claimed test',status='passed',source='model text')
        row=change_proof_summary(state,cid,affected_files=['x.py'],command='unittest')
        self.assertEqual(row['level'],'IMPLEMENTED_UNVERIFIED')


if __name__=='__main__':unittest.main()
