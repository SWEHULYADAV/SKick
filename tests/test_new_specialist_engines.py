import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestNewSpecialistEngines(unittest.TestCase):
    def test_frontend_design_and_unslop(self):
        path = ROOT / "core" / "frontend-design-and-unslop.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Anti-Slop", text)
        self.assertIn("DESIGN.md", text)
        self.assertIn("shadcn/ui", text)
        self.assertIn("class-variance-authority", text)
        self.assertIn("Framer Motion", text)
        self.assertIn("GSAP ScrollTrigger", text)

    def test_file_based_planning_and_checkpointing(self):
        path = ROOT / "core" / "file-based-planning-and-checkpointing.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn(".skick/plan.md", text)
        self.assertIn("context rot", text.lower())
        self.assertIn("Multi-Agent Baton Passing", text)
        self.assertIn("Deterministic Completion Gate", text)

    def test_fullstack_saas_and_supabase(self):
        path = ROOT / "core" / "fullstack-saas-and-supabase.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Next.js App Router", text)
        self.assertIn("Row-Level Security", text)
        self.assertIn("ALTER TABLE", text)
        self.assertIn("Stripe", text)
        self.assertIn("Idempotency Gate", text)

    def test_security_audit_and_e2e_testing(self):
        path = ROOT / "core" / "security-audit-and-e2e-testing.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Trail of Bits", text)
        self.assertIn("Variant Analysis", text)
        self.assertIn("Playwright", text)
        self.assertIn("Corey Haines", text)
        self.assertIn("Product Marketing Context", text)
        self.assertIn("PAS & AIDA", text)

    def test_skill_md_links_all_specialist_engines(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for mod in [
            "frontend-design-and-unslop.md",
            "file-based-planning-and-checkpointing.md",
            "fullstack-saas-and-supabase.md",
            "security-audit-and-e2e-testing.md",
        ]:
            self.assertIn(f"core/{mod}", skill_text, f"Missing link in SKILL.md: core/{mod}")


if __name__ == "__main__":
    unittest.main()
