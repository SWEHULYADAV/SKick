import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestPerformanceBughunterTaste(unittest.TestCase):
    def test_web_performance_and_engineering_standards(self):
        path = ROOT / "core" / "web-performance-and-engineering-standards.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Addy Osmani", text)
        self.assertIn("/spec", text)
        self.assertIn("/plan", text)
        self.assertIn("/build", text)
        self.assertIn("/test", text)
        self.assertIn("/review", text)
        self.assertIn("/ship", text)
        self.assertIn("Largest Contentful Paint", text)
        self.assertIn("Enterprise Code Conventions", text)
        self.assertIn("Anthropic", text)

    def test_adversarial_bughunting_and_fuzzing(self):
        path = ROOT / "core" / "adversarial-bughunting-and-fuzzing.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("BugHunter", text)
        self.assertIn("Boundary Value", text)
        self.assertIn("Unicode homoglyphs", text)
        self.assertIn("Concurrency, Race Conditions", text)
        self.assertIn("VULNERABILITY REPORT", text)

    def test_design_taste_and_editorial_diagrams(self):
        path = ROOT / "core" / "design-taste-and-editorial-diagrams.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Design Taste", text)
        self.assertIn("4px / 8px", text)
        self.assertIn("Editorial Diagram", text)
        self.assertIn("Zero Muddy Shadows", text)
        self.assertIn("LinklyAI", text)
        self.assertIn("<svg", text)

    def test_skill_md_links_all_three_modules(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for mod in [
            "web-performance-and-engineering-standards.md",
            "adversarial-bughunting-and-fuzzing.md",
            "design-taste-and-editorial-diagrams.md",
        ]:
            self.assertIn(f"core/{mod}", skill_text, f"Missing link in SKILL.md: core/{mod}")


if __name__ == "__main__":
    unittest.main()
