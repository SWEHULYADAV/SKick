"""Confirm that model-writable JSON cannot self-certify live host behavior."""
import unittest
from runtime.claims import ClaimFirewallError, add_claim, set_claim_status
from runtime.report import render_report
from runtime.state import add_evidence, new_run_state


class LiveEvidenceAttestationTests(unittest.TestCase):
    def setUp(self):
        self.state = new_run_state("Live compatibility proof")
        self.claim_id = add_claim(self.state, "Host Skills are live tested",
                                  claim_type="platform_compatibility")
        self.evidence_id = add_evidence(
            self.state, "live_platform_test", "self-declared host success",
            status="passed", source="model-created JSON",
            metadata={"supports_claim_ids": [self.claim_id]},
        )

    def test_forged_live_evidence_rejected_without_host_verifier(self):
        with self.assertRaises(ClaimFirewallError):
            set_claim_status(self.state, self.claim_id, "live_verified", evidence_ids=[self.evidence_id])
        self.assertEqual(self.state["claims"][0]["status"], "planned")

    def test_forged_platform_verified_rejected(self):
        with self.assertRaises(ClaimFirewallError):
            set_claim_status(self.state, self.claim_id, "verified", evidence_ids=[self.evidence_id])

    def test_unsafe_verifier_refusal_is_respected(self):
        with self.assertRaises(ClaimFirewallError):
            set_claim_status(self.state, self.claim_id, "live_verified", evidence_ids=[self.evidence_id],
                             live_proof_verifier=lambda evidence: False)

    def test_exception_in_host_verifier_fails_closed(self):
        def broken(_):
            raise RuntimeError("provider disconnected")
        with self.assertRaises(ClaimFirewallError):
            set_claim_status(self.state, self.claim_id, "live_verified", evidence_ids=[self.evidence_id],
                             live_proof_verifier=broken)

    def test_mock_verifier_can_test_contract_but_not_persist_attestation(self):
        # This mock verifies only callback wiring; it is NOT real host evidence.
        mock = lambda evidence: evidence.get("id") == self.evidence_id
        set_claim_status(self.state, self.claim_id, "live_verified", evidence_ids=[self.evidence_id],
                         live_proof_verifier=mock)
        self.assertIn("[LIVE VERIFIED]", render_report(self.state, live_proof_verifier=mock))
        report = render_report(self.state)
        self.assertIn("[UNKNOWN]", report)
        self.assertIn("claim firewall", report)

    def test_non_boolean_verifier_cannot_accept(self):
        with self.assertRaises(ClaimFirewallError):
            set_claim_status(self.state, self.claim_id, "live_verified", evidence_ids=[self.evidence_id],
                             live_proof_verifier=lambda evidence: "truthy")

    def test_docs_verified_still_works_without_host_verifier(self):
        docs_id = add_evidence(self.state, "first_party_documentation", "official docs",
                               status="verified", source="first party",
                               metadata={"supports_claim_ids": [self.claim_id]})
        set_claim_status(self.state, self.claim_id, "docs_verified", evidence_ids=[docs_id])
        self.assertIn("[DOC VERIFIED]", render_report(self.state))


if __name__ == "__main__":
    unittest.main()
