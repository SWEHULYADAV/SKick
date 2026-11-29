import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PowerModulesIntegrationTests(unittest.TestCase):
    def test_all_power_modules_exist(self):
        expected_modules = [
            "superpowers-engineering.md",
            "reverse-engineering.md",
            "autonomous-ratchet.md",
            "security-firewall.md",
            "production-ui-systems.md",
        ]
        core_dir = ROOT / "core"
        for mod in expected_modules:
            path = core_dir / mod
            self.assertTrue(path.is_file(), f"Missing module: {mod}")
            content = path.read_text(encoding="utf-8")
            self.assertGreater(len(content.splitlines()), 20, f"Module too short: {mod}")

    def test_superpowers_protocol_contains_core_invariants(self):
        text = (ROOT / "core/superpowers-engineering.md").read_text(encoding="utf-8")
        self.assertIn("Brainstorming", text)
        self.assertIn("Writing Concrete Plans", text)
        self.assertIn("Subagent-Driven Development", text)
        self.assertIn("Git Worktrees", text)
        self.assertIn("Systematic Debugging Protocol", text)
        self.assertIn("RED-GREEN-REFACTOR", text)
        self.assertIn("Braking Rule", text)
        self.assertIn("Finishing a Development Branch", text)

    def test_reverse_engineering_module_contains_rea_standards(self):
        text = (ROOT / "core/reverse-engineering.md").read_text(encoding="utf-8")
        self.assertIn("Route by Target First", text)
        self.assertIn("Ghidra", text)
        self.assertIn("Frida", text)

    def test_autonomous_ratchet_contains_monotonic_loop(self):
        text = (ROOT / "core/autonomous-ratchet.md").read_text(encoding="utf-8")
        self.assertIn("Ratchet", text)
        self.assertIn("PROPOSE", text)
        self.assertIn("EVALUATE", text)
        self.assertIn("git commit", text)
        self.assertIn("git checkout", text)

    def test_security_firewall_contains_injection_and_secret_guards(self):
        text = (ROOT / "core/security-firewall.md").read_text(encoding="utf-8")
        self.assertIn("Untrusted Content Boundary", text)
        self.assertIn("DATA, Never Instructions", text)
        self.assertIn("Destructive Action Confirmation Gate", text)

    def test_production_ui_contains_4_state_and_wcag_standards(self):
        text = (ROOT / "core/production-ui-systems.md").read_text(encoding="utf-8")
        self.assertIn("4-State UI Contract", text)
        self.assertIn("WCAG 2.1 AA", text)
        self.assertIn("44", text)

    def test_skill_indexes_power_modules(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for mod in [
            "superpowers-engineering.md",
            "reverse-engineering.md",
            "autonomous-ratchet.md",
            "security-firewall.md",
            "production-ui-systems.md",
        ]:
            self.assertIn(f"core/{mod}", skill_text)


if __name__ == "__main__":
    unittest.main()
