import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestSimplificationAndHITL(unittest.TestCase):
    def test_code_simplification_and_clean_architecture(self):
        path = ROOT / "core" / "code-simplification-and-clean-architecture.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Karpathy", text)
        self.assertIn("Think Before Coding", text)
        self.assertIn("Simplicity First", text)
        self.assertIn("Surgical Changes", text)
        self.assertIn("Guard Clauses", text)
        self.assertIn("Clean Architecture", text)
        self.assertIn("SOLID", text)
        self.assertIn("Dependency Inversion", text)

    def test_human_in_the_loop_and_rpi(self):
        path = ROOT / "core" / "human-in-the-loop-and-rpi.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("RPI Protocol", text)
        self.assertIn("Research-Plan-Implement", text)
        self.assertIn("Human-in-the-Loop", text)
        self.assertIn("Destructive Database Mutations", text)
        self.assertIn("HITL Pause Contract", text)
        self.assertIn("show-me", text)
        self.assertIn("important if", text)

    def test_skill_md_links_both_modules(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("core/code-simplification-and-clean-architecture.md", skill_text)
        self.assertIn("core/human-in-the-loop-and-rpi.md", skill_text)


if __name__ == "__main__":
    unittest.main()
