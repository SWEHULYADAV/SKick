import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestSkillIntegrity(unittest.TestCase):
    def test_all_links_in_skill_md_resolve(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        # Match markdown links [text](path)
        links = re.findall(r"\[.*?\]\((.*?)\)", skill_text)
        self.assertGreater(len(links), 10, "SKILL.md should have links")
        for link in links:
            # Strip anchors like #L10
            clean_link = link.split("#")[0].strip()
            if not clean_link or clean_link.startswith("http://") or clean_link.startswith("https://"):
                continue
            target_path = (ROOT / clean_link).resolve()
            self.assertTrue(
                target_path.exists(),
                f"Broken link in SKILL.md: '{clean_link}' resolved to '{target_path}' which does not exist",
            )

    def test_frontmatter_specification(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill_text.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
        end = skill_text.find("\n---\n", 4)
        self.assertGreater(end, 0, "SKILL.md must have closing frontmatter delimiter")
        frontmatter = skill_text[4:end]
        self.assertIn("name: skick", frontmatter)
        self.assertIn("description:", frontmatter)
        self.assertIn("metadata:", frontmatter)
        self.assertIn("short-description:", frontmatter)


if __name__ == "__main__":
    unittest.main()
