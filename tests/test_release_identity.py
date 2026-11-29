"""Release-identity mutation tests (no installed account or external host assumed)."""
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_package import release_identity_errors

ROOT = Path(__file__).resolve().parents[1]
CURRENT_LABEL = "v" + (ROOT / "VERSION").read_text(encoding="utf-8").strip()
FILES = [
    "VERSION", "SKILL.md", "START_HERE.md", "AI_HANDOFF.md",
    "BOOTSTRAP_PROMPTS.md", "adapters/generic/PROMPT.md", "README.md",
    "CHANGELOG.md", "AI_CONTEXT.json", "INSTALLATION_MANIFEST.json",
    "mcp/catalog.json", "integrations/catalog.json", "evals/evals.json",
    "evals/trigger-evals.json", "evals/portability-evals.json",
    "agents/openai.yaml", "assets/icon.png",
]


class ReleaseIdentityTests(unittest.TestCase):
    def test_real_candidate_current_identity_is_coherent(self):
        self.assertEqual(release_identity_errors(ROOT), [])

    def make_fixture(self, root):
        for rel in FILES:
            src = ROOT / rel
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, target)

    def test_stale_handoff_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_fixture(root)
            handoff = root / "AI_HANDOFF.md"
            handoff.write_text(handoff.read_text().replace(
                "# SKick " + CURRENT_LABEL, "# SKick v1.1"), encoding="utf-8")
            self.assertTrue(any("AI_HANDOFF.md" in e for e in release_identity_errors(root)))

    def test_stale_registry_release_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_fixture(root)
            registry = root / "mcp/catalog.json"
            registry.write_text(registry.read_text().replace(
                '"release": "' + CURRENT_LABEL + '"', '"release": "v1.1"', 1), encoding="utf-8")
            self.assertTrue(any("mcp/catalog.json" in e for e in release_identity_errors(root)))

    def test_unsafe_metadata_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_fixture(root)
            target = root / "agents/openai.yaml"
            target.write_text(target.read_text().replace(
                "assets/icon.png", "assets/icon.svg"), encoding="utf-8")
            self.assertTrue(any("non-PNG icon" in e for e in release_identity_errors(root)))

    def test_current_bootstrap_heading_checked(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_fixture(root)
            target = root / "BOOTSTRAP_PROMPTS.md"
            target.write_text(target.read_text().replace(
                "# SKick " + CURRENT_LABEL, "# SKick v1.1"), encoding="utf-8")
            self.assertTrue(any("BOOTSTRAP_PROMPTS.md" in e for e in release_identity_errors(root)))


if __name__ == "__main__":
    unittest.main()
