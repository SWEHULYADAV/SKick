import os
import unittest

class TestCommunityPowerModules(unittest.TestCase):
    def setUp(self):
        self.root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.core_dir = os.path.join(self.root_dir, "core")

    def test_agent_ui_protocol_module(self):
        path = os.path.join(self.core_dir, "agent-ui-protocol.md")
        self.assertTrue(os.path.exists(path), "agent-ui-protocol.md should exist")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("AG-UI", content)
        self.assertIn("agent:run:start", content)
        self.assertIn("ui:render", content)
        self.assertIn("ui:state:patch", content)
        self.assertIn("Univer", content)
        self.assertIn("Canvas-Based Rendering", content)
        self.assertIn("Web Worker Calculation Engine", content)

    def test_media_and_ffmpeg_engine_module(self):
        path = os.path.join(self.core_dir, "media-and-ffmpeg-engine.md")
        self.assertTrue(os.path.exists(path), "media-and-ffmpeg-engine.md should exist")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("ffmpeg", content)
        self.assertIn("ffprobe", content)
        self.assertIn("-c copy", content)
        self.assertIn("Pre-Input Seeking", content)
        self.assertIn("loudnorm", content)
        self.assertIn("Vertical Reframing", content)
        self.assertIn("Hardware Acceleration", content)

    def test_code_review_engine_module(self):
        path = os.path.join(self.core_dir, "code-review-engine.md")
        self.assertTrue(os.path.exists(path), "code-review-engine.md should exist")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("Alibaba Open Code Review", content)
        self.assertIn("Dual-Engine Hybrid Architecture", content)
        self.assertIn("BLOCKER", content)
        self.assertIn("CRITICAL", content)
        self.assertIn("Null Safety", content)
        self.assertIn("Concurrency & Thread Safety", content)
        self.assertIn("OWASP", content)

    def test_temporal_freshness_research_module(self):
        path = os.path.join(self.core_dir, "temporal-freshness-research.md")
        self.assertTrue(os.path.exists(path), "temporal-freshness-research.md should exist")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("last30days", content)
        self.assertIn("past 30 days", content)
        self.assertIn("BREAKING", content)
        self.assertIn("Changelog & Breaking Change Scan", content)
        self.assertIn("Recency Assertion Checklist", content)

    def test_typescript_and_spec_engineering_module(self):
        path = os.path.join(self.core_dir, "typescript-and-spec-engineering.md")
        self.assertTrue(os.path.exists(path), "typescript-and-spec-engineering.md should exist")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("Matt Pocock", content)
        self.assertIn("Total TypeScript", content)
        self.assertIn("grill-with-docs", content)
        self.assertIn("to-spec", content)
        self.assertIn("to-tickets", content)
        self.assertIn("wayfinder", content)
        self.assertIn("grill-me", content)
        self.assertIn("domain-modeling", content)
        self.assertIn("to-questionnaire", content)
        self.assertIn("handoff", content)
        self.assertIn("wait-what", content)
        self.assertIn("satisfies", content)
        self.assertIn("Branded Types", content)
        self.assertIn("Discriminated Unions", content)
        self.assertIn("Exhaustiveness Checking with `never`", content)

    def test_skill_manifest_references(self):
        skill_path = os.path.join(self.root_dir, "SKILL.md")
        with open(skill_path, "r", encoding="utf-8") as f:
            skill_content = f.read()
        for module_file in [
            "agent-ui-protocol.md",
            "media-and-ffmpeg-engine.md",
            "code-review-engine.md",
            "temporal-freshness-research.md",
            "typescript-and-spec-engineering.md",
        ]:
            self.assertIn(f"core/{module_file}", skill_content, f"SKILL.md must link to core/{module_file}")

if __name__ == "__main__":
    unittest.main()
