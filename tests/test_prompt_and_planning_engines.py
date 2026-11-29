import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestPromptAndPlanningEngines(unittest.TestCase):
    def test_prompt_enhancement_engine_structure(self):
        path = ROOT / "core" / "prompt-enhancement.md"
        self.assertTrue(path.is_file(), "core/prompt-enhancement.md must exist")
        text = path.read_text(encoding="utf-8")

        # Invariants and de-puffing
        self.assertIn("Verbatim Constraint Locking", text)
        self.assertIn("Anti-Slop De-Puffing", text)
        self.assertIn("Execution & Verification Anchor", text)

        # 4 Universal Archetypes
        self.assertIn("Archetype A: Software Engineering", text)
        self.assertIn("Archetype B: Aesthetic Web, UI & Motion Design", text)
        self.assertIn("Archetype C: Generative Visuals, Image & Video", text)
        self.assertIn("Archetype D: Autonomous Agent & System Prompts", text)

        # UI & Motion Design Specifics (MotionSites / Dribbble / WebsitePrompts)
        self.assertIn("MotionSites.org", text)
        self.assertIn("Dribbble Web-UI", text)
        self.assertIn("WebsitePrompts.com", text)
        self.assertIn("Bento grid", text)
        self.assertIn("Framer Motion", text)
        self.assertIn("60fps Motion Orchestration", text)

        # Generative Visuals Specifics (Imagine / Higgsfield / Vofy)
        self.assertIn("Hasselblad", text)
        self.assertIn("chiaroscuro", text.lower())
        self.assertIn("Negative Prompt Guardrails", text)

        # Agent & System Prompts (Anthropic / HumanLayer)
        self.assertIn("Chain-of-Thought", text)
        self.assertIn("Human-in-the-Loop Review Triggers", text)

    def test_file_based_planning_spec_spine_and_hitl(self):
        path = ROOT / "core" / "file-based-planning-and-checkpointing.md"
        self.assertTrue(path.is_file(), "core/file-based-planning-and-checkpointing.md must exist")
        text = path.read_text(encoding="utf-8")

        # Context rot and plan file
        self.assertIn(".skick/plan.md", text)
        self.assertIn("context rot", text.lower())

        # 4-Phase Spec Spine
        self.assertIn("Phase 1: /spec", text)
        self.assertIn("Phase 2: /breakdown", text)
        self.assertIn("Phase 3: /execute", text)
        self.assertIn("Phase 4: /verify", text)

        # Execution Rules
        self.assertIn("3-Attempt Braking Rule", text)
        self.assertIn("Dependency DAG", text)
        self.assertIn("git worktree", text)

        # Human-in-the-Loop & RPI Governance
        self.assertIn("Human-in-the-Loop (HITL)", text)
        self.assertIn("RPI Protocol", text)
        self.assertIn("AWAITING_HITL", text)

        # Dynamic Replanning & Multi-Agent
        self.assertIn("Dynamic Obstacle & Assumption-Breaker Replanning", text)
        self.assertIn("Multi-Agent Baton Passing", text)
        self.assertIn("Deterministic Completion Gate", text)


if __name__ == "__main__":
    unittest.main()
