import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestDeepResearchCapabilities(unittest.TestCase):
    def test_deep_and_lateral_research_module(self):
        path = ROOT / "core" / "deep-and-lateral-research.md"
        self.assertTrue(path.is_file(), "deep-and-lateral-research.md must exist")
        text = path.read_text(encoding="utf-8")
        self.assertIn("Search Query Archetypes", text)
        self.assertIn("Mechanism-First Search", text)
        self.assertIn("Negative Operator Search", text)
        self.assertIn("Name-Drift & Fork Trap", text)
        self.assertIn("Full Relevant Unit", text)
        self.assertIn("Search Snippet Anti-Pattern", text)
        self.assertIn("Contradiction Pass", text)
        self.assertIn("Decision-Flip Probe", text)
        self.assertIn("Saturation Stopping Contract", text)

    def test_research_core_clean_links(self):
        path = ROOT / "core" / "research-core.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("deep-and-lateral-research.md", text)
        self.assertIn("MULTICHANNEL_RESEARCH_PLAYBOOK.md", text)
        self.assertNotIn("query-mutation.md", text, "Dead references must be eliminated")
        self.assertNotIn("coverage-and-lateral-search.md", text, "Dead references must be eliminated")
        self.assertNotIn("evidence-lineage.md", text, "Dead references must be eliminated")

    def test_adaptive_multi_source_research_intelligence(self):
        path = ROOT / "core" / "deep-and-lateral-research.md"
        text = path.read_text(encoding="utf-8")

        # 7 Core Pillars
        self.assertIn("7 Core Pillars", text)
        self.assertIn("Recursive & Multilingual Discovery", text)
        self.assertIn("Cross-Domain Lateral Intelligence", text)
        self.assertIn("Evidence-Driven Self-Improvement", text)

        # 25+ Category Universe
        self.assertIn("grep.app", text)
        self.assertIn("Gitee", text)
        self.assertIn("Qiita", text)
        self.assertIn("Habr", text)
        self.assertIn("OpenReview", text)
        self.assertIn("Google Patents", text)
        self.assertIn("MITRE ATT&CK", text)

        # 5-Tier Anti-Hallucination Gates
        self.assertIn("Runtime verified", text)
        self.assertIn("Source verified", text)
        self.assertIn("Documentation verified", text)
        self.assertIn("Unverified", text)
        self.assertIn("Disproved", text)

        # Research About Research (Meta-Evaluation)
        self.assertIn("Research About Research", text)
        self.assertIn("Provider Gap Auditing", text)
        self.assertIn("Measurable Parameters of Research Quality", text)

    def test_runtime_research_channel_expansion(self):
        from runtime.research import SOFTWARE_DISCOVERY_CHANNELS
        from runtime.research_ledger import VerificationGate, add_research_finding

        self.assertIn("global_code_search", SOFTWARE_DISCOVERY_CHANNELS)
        self.assertIn("regional_ecosystems", SOFTWARE_DISCOVERY_CHANNELS)
        self.assertIn("hidden_repositories", SOFTWARE_DISCOVERY_CHANNELS)
        self.assertIn("patent_industry_intel", SOFTWARE_DISCOVERY_CHANNELS)
        self.assertIn("cybersecurity_deep", SOFTWARE_DISCOVERY_CHANNELS)

        # VerificationGate enum
        self.assertEqual(VerificationGate.RUNTIME_VERIFIED.value, "runtime_verified")
        self.assertEqual(VerificationGate.SOURCE_VERIFIED.value, "source_verified")
        self.assertEqual(VerificationGate.DOCUMENTATION_VERIFIED.value, "doc_verified")
        self.assertEqual(VerificationGate.UNVERIFIED.value, "unverified")
        self.assertEqual(VerificationGate.DISPROVED.value, "disproved")

        # Ledger adds finding with verification gate
        state = {"evidence": [{"id": "ev-1", "type": "runtime_observation"}]}
        fid = add_research_finding(state, "Does X work?", "X is functional", kind="fact", evidence_ids=["ev-1"])
        self.assertEqual(state["research_findings"][0]["verification_gate"], "runtime_verified")

    def test_research_level_technical_triggers(self):
        from runtime.research import ResearchLevel, _research_level

        self.assertEqual(_research_level("investigate zero-day in openssl"), ResearchLevel.STANDARD)
        self.assertEqual(_research_level("analyze memory leak in node"), ResearchLevel.STANDARD)
        self.assertEqual(_research_level("explore alternative databases"), ResearchLevel.STANDARD)
        self.assertEqual(_research_level("audit authentication flows"), ResearchLevel.STANDARD)
        self.assertEqual(_research_level("pata lagao yeh error kyu aa raha hai"), ResearchLevel.STANDARD)
        self.assertEqual(_research_level("rename variable foo to bar"), ResearchLevel.NONE)



if __name__ == "__main__":
    unittest.main()
