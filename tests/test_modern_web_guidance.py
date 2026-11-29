import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ModernWebPlatformStandardsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc_path = ROOT / "core/modern-web-platform-standards.md"
        cls.content = cls.doc_path.read_text(encoding="utf-8")

    def test_document_exists_and_is_substantial(self):
        self.assertTrue(self.doc_path.is_file())
        self.assertGreater(len(self.content.splitlines()), 40)

    def test_dialog_and_popover_primitives_present(self):
        self.assertIn("<dialog>", self.content)
        self.assertIn("showModal", self.content)
        self.assertIn("popover", self.content)

    def test_container_queries_present(self):
        self.assertIn("@container", self.content)
        self.assertIn("container-type", self.content)

    def test_scroll_driven_animations_present(self):
        self.assertIn("animation-timeline", self.content)
        self.assertIn("scroll(", self.content)

    def test_form_validation_and_color_spaces(self):
        self.assertIn(":user-valid", self.content)
        self.assertIn(":user-invalid", self.content)
        self.assertIn("oklch", self.content)

    def test_core_web_vitals_optimizations_present(self):
        self.assertIn("fetchpriority", self.content)
        self.assertIn("content-visibility", self.content)
        self.assertIn("aspect-ratio", self.content)

    def test_skill_references_modern_web_module(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("core/modern-web-platform-standards.md", skill_text)


if __name__ == "__main__":
    unittest.main()
