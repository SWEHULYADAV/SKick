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

    def test_skill_md_links_deep_research(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("core/deep-and-lateral-research.md", skill_text)


if __name__ == "__main__":
    unittest.main()
