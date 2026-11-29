import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from runtime.capabilities import discover_capabilities
from runtime.modules import compile_modules
from runtime.orchestrator import build_execution_plan

ROOT = Path(__file__).resolve().parents[1]


class TestInstallerAndCatalog(unittest.TestCase):
    def test_installation_manifest_exists_and_valid(self):
        manifest_path = ROOT / "INSTALLATION_MANIFEST.json"
        self.assertTrue(manifest_path.is_file(), "INSTALLATION_MANIFEST.json must exist")
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        pkg = data.get("package", {})
        self.assertEqual(pkg.get("version"), "1.3.0")
        self.assertEqual(pkg.get("release"), "v1.3.0")
        platforms = data.get("platforms", {})
        self.assertIn("cursor", platforms)
        self.assertIn("claude-code", platforms)

    def test_installer_list_targets(self):
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "install_skick.py"), "--list-targets"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, f"installer --list-targets failed: {res.stderr}")
        self.assertIn("cursor", res.stdout)
        self.assertIn("claude-code", res.stdout)
        self.assertIn("agents", res.stdout)

    def test_installer_dry_run(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            res = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "install_skick.py"),
                    "--target",
                    "cursor",
                    "--project",
                    tmpdir,
                    "--dry-run",
                ],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, f"installer --dry-run failed: {res.stderr}")
            self.assertIn("Dry run", res.stdout)

    def test_installer_self_project_dry_run(self):
        res = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "install_skick.py"),
                "--target",
                "cursor",
                "--project",
                str(ROOT),
                "--dry-run",
            ],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, f"self-project dry-run failed: {res.stderr}")
        self.assertIn("Dry run only", res.stdout)

    def test_module_catalog_disk_sync(self):
        catalog_path = ROOT / "runtime" / "module_catalog.json"
        self.assertTrue(catalog_path.is_file(), "runtime/module_catalog.json must exist")
        data = json.loads(catalog_path.read_text(encoding="utf-8"))
        modules = data.get("modules", [])
        self.assertGreaterEqual(len(modules), 30, "Catalog should have at least 30 core modules")

        for m in modules:
            module_file = ROOT / m["path"]
            self.assertTrue(
                module_file.is_file(),
                f"Catalog registered module {m['path']} does not exist on disk!",
            )

    def test_all_core_files_registered(self):
        catalog_path = ROOT / "runtime" / "module_catalog.json"
        data = json.loads(catalog_path.read_text(encoding="utf-8"))
        catalog_paths = {m["path"] for m in data.get("modules", [])}

        core_dir = ROOT / "core"
        core_files = {f"core/{p.name}" for p in core_dir.glob("*.md")}

        missing_from_catalog = core_files - catalog_paths
        self.assertEqual(
            len(missing_from_catalog),
            0,
            f"Core files missing from runtime/module_catalog.json: {missing_from_catalog}",
        )

    def test_module_policies_sync(self):
        policies_path = ROOT / "runtime" / "module_policies.json"
        self.assertTrue(policies_path.is_file(), "runtime/module_policies.json must exist")
        data = json.loads(policies_path.read_text(encoding="utf-8"))
        overrides = data.get("overrides", {})
        self.assertGreaterEqual(len(overrides), 30, "Policies should have at least 30 core modules")

        for path_str in overrides.keys():
            module_file = ROOT / path_str
            self.assertTrue(
                module_file.is_file(),
                f"Policy registered module ({path_str}) does not exist on disk!",
            )

    def test_execution_plan_only_selects_existing_modules(self):
        sample_tasks = [
            ("Fix authentication bug in production and write tests", None),
            ("Architect and implement distributed backend microservices", None),
            ("Perform security audit and adversarial bughunting for payment endpoint", None),
            ("Design aesthetic responsive landing page with reduced-motion support", "standard"),
        ]
        caps = discover_capabilities(ROOT)
        for task, explicit_depth in sample_tasks:
            plan = build_execution_plan(task, ROOT, caps, explicit_depth=explicit_depth)
            selected = plan.get("module_plan", {}).get("selected", [])
            self.assertGreater(len(selected), 0, f"Task '{task}' should select modules")
            for m in selected:
                module_file = ROOT / m["path"]
                self.assertTrue(
                    module_file.is_file(),
                    f"Selected module {m['path']} for task '{task}' does not exist on disk!",
                )

    def test_skill_md_word_count_and_rules(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        words = skill_text.split()
        self.assertGreaterEqual(
            len(words), 200, f"SKILL.md word count ({len(words)}) must be >= 200"
        )
        self.assertLessEqual(
            len(words), 500, f"SKILL.md word count ({len(words)}) must be <= 500"
        )

        # Check Golden Rule 1: starts with 'description: Use when...'
        self.assertIn("description: Use when", skill_text)


if __name__ == "__main__":
    unittest.main()
