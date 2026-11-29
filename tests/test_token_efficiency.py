import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TokenEfficiencyAndConcisenessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc_path = ROOT / "core/token-efficiency-and-conciseness.md"
        cls.content = cls.doc_path.read_text(encoding="utf-8")

    def test_document_exists_and_is_substantial(self):
        self.assertTrue(self.doc_path.is_file())
        self.assertGreater(len(self.content.splitlines()), 30)

    def test_caveman_output_compression_rules_present(self):
        self.assertIn("Caveman", self.content)
        self.assertIn("Zero Conversational Fluff", self.content)
        self.assertIn("Answer-First Structure", self.content)
        self.assertIn("Verbatim Invariant", self.content)

    def test_tokensave_and_serena_input_reduction_rules_present(self):
        self.assertIn("TokenSave", self.content)
        self.assertIn("Serena", self.content)
        self.assertIn("Symbol-First Navigation", self.content)
        self.assertIn("Targeted Line Range Reading", self.content)

    def test_curated_discovery_rules_present(self):
        self.assertIn("Context Awesome", self.content)
        self.assertIn("sindresorhus/awesome", self.content)
        self.assertIn("glama.ai", self.content)

    def test_skill_indexes_token_efficiency_module(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("core/token-efficiency-and-conciseness.md", skill_text)


if __name__ == "__main__":
    unittest.main()
