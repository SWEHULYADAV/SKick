import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestAestheticWebAndMotion(unittest.TestCase):
    def setUp(self):
        self.module_path = ROOT / "core" / "aesthetic-web-and-motion-design.md"

    def test_module_exists_and_non_empty(self):
        self.assertTrue(self.module_path.is_file(), "aesthetic-web-and-motion-design.md must exist")
        content = self.module_path.read_text(encoding="utf-8")
        self.assertGreater(len(content.splitlines()), 30)

    def test_dribbble_and_bento_standards(self):
        content = self.module_path.read_text(encoding="utf-8")
        self.assertIn("Dribbble", content)
        self.assertIn("Bento Grid", content)
        self.assertIn("#09090b", content)
        self.assertIn("backdrop-filter: blur", content)
        self.assertIn("Typographic Triad", content)

    def test_motionsites_and_gpu_invariants(self):
        content = self.module_path.read_text(encoding="utf-8")
        self.assertIn("MotionSites.org", content)
        self.assertIn("Hardware-Acceleration", content)
        self.assertIn("translate3d", content)
        self.assertIn("prefers-reduced-motion", content)
        self.assertIn("scale(0.98)", content)

    def test_websiteprompts_prompting_blueprint(self):
        content = self.module_path.read_text(encoding="utf-8")
        self.assertIn("WebsitePrompts", content)
        self.assertIn("GeneratePrompt", content)
        self.assertIn("[ARCHETYPE & AUDIENCE]", content)
        self.assertIn("[DESIGN SYSTEM & THEME]", content)
        self.assertIn("[SECTION INVENTORY & LAYOUT]", content)

    def test_skill_md_links_module(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("core/aesthetic-web-and-motion-design.md", skill_text)


if __name__ == "__main__":
    unittest.main()
