"""Targeted regression contract for broader discovery and honest source reading."""
import unittest
from runtime.research import ResearchLevel, build_research_plan
from runtime.research_ledger import (
    ResearchLedgerError, record_source_inspection, summarize_source_inspections,
)
from runtime.state import add_evidence, new_run_state, validate_state


class ChannelPlanningTests(unittest.TestCase):
    def test_exhaustive_software_discovery_considers_grey_literature_and_hubs(self):
        p = build_research_plan("Exhaustive research find a video matching tool across code, models, datasets and developer discussions")
        channels = p.to_dict()["source_channels"]
        for name in (
            "search_engines", "code_forges", "code_history", "package_registries",
            "model_hubs", "dataset_notebooks", "academic_indexes", "papers_publishers",
            "developer_qa", "public_communities", "engineering_blogs",
            "newsletters_books", "videos_talks", "benchmarks_artifacts",
            "archives_non_english", "standards_security",
        ):
            self.assertIn(name, channels)
            self.assertEqual(channels[name]["selection"], "selected", name)
            self.assertEqual(channels[name]["execution"], "NOT_RUN")
            self.assertTrue(channels[name]["direct_query"])
            self.assertTrue(channels[name]["lateral_query"])
        self.assertGreaterEqual(p.budget["max_source_classes"], len(channels))

    def test_standard_source_plan_is_selective_not_everything(self):
        p = build_research_plan("Research latest Flask package release")
        choices = p.source_channels
        self.assertEqual(choices["code_forges"]["selection"], "selected")
        self.assertEqual(choices["model_hubs"]["selection"], "considered")
        self.assertTrue(choices["model_hubs"]["reason"])

    def test_standard_plan_remains_compact_and_does_not_repeat_task_for_every_channel(self):
        import json
        p = build_research_plan("Research latest Flask package release")
        payload = json.dumps(p.to_dict())
        self.assertLess(len(payload), 7000, "source discovery must not swamp ordinary research context")
        self.assertEqual(p.source_channels["model_hubs"]["execution"], "NOT_RUN")

    def test_hinglish_search_discovers_tool_channels(self):
        p = build_research_plan("Mujhe logo detection ke liye GitHub par best open-source tool khojna hai")
        self.assertEqual(p.level, ResearchLevel.STANDARD)
        self.assertEqual(p.source_channels["code_forges"]["selection"], "selected")
        self.assertEqual(p.source_channels["code_forges"]["execution"], "NOT_RUN")

    def test_hinglish_dhundo_lateral_project_search(self):
        p = build_research_plan("Video matching ke GitHub repos dhundo, unka naam alag bhi ho sakta hai")
        self.assertNotEqual(p.level, ResearchLevel.NONE)
        self.assertIn("code_forges", p.source_channels)

    def test_nonresearch_hinglish_tool_rename_does_not_force_search(self):
        p = build_research_plan("Mere tool ka naam badal do")
        self.assertEqual(p.level, ResearchLevel.NONE)
        self.assertEqual(p.source_channels, {})

    def test_trivial_request_does_not_expand_search(self):
        p = build_research_plan("What is 2 + 2?")
        self.assertEqual(p.level, ResearchLevel.NONE)
        self.assertEqual(p.source_channels, {})

    def test_non_software_domain_is_not_forced_into_software_catalog(self):
        p = build_research_plan("Deep research about rainfall measurement")
        self.assertNotIn("model_hubs", p.source_channels)

    def test_tool_discovery_gets_software_channels_without_literal_repo_word(self):
        p = build_research_plan("Deep research discover an open source video similarity detector for my project")
        self.assertIn("code_forges", p.source_channels)
        self.assertIn("dataset_notebooks", p.source_channels)


class SourceInspectionEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.state = new_run_state("Investigate a library")

    def test_source_inspection_cannot_pretend_snippet_is_full_read(self):
        with self.assertRaises(ResearchLedgerError):
            record_source_inspection(
                self.state, channel="code_forges", source="https://github.com/example/repo",
                direction="direct", status="read_relevant_unit", inspected_units=["README relevant section"],
            )

    def test_relevant_read_requires_named_units_and_evidence_id(self):
        evid = add_evidence(self.state, "external_documentation", "Project page", status="observed", source="https://example.org/readme")
        with self.assertRaises(ResearchLedgerError):
            record_source_inspection(
                self.state, channel="engineering_blogs", source="https://example.org/readme",
                direction="lateral", status="read_relevant_unit", evidence_id=evid,
            )
        record = record_source_inspection(
            self.state, channel="engineering_blogs", source="https://example.org/readme",
            direction="lateral", status="read_relevant_unit", evidence_id=evid,
            inspected_units=["Limitations", "Examples", "Maintainer notes"],
        )
        self.assertEqual(record["verification"], "SELF_RECORDED_NOT_HOST_ATTESTED")
        self.assertEqual(validate_state(self.state), [])

    def test_mismatched_evidence_source_is_rejected(self):
        evid = add_evidence(self.state, "source_code", "Some other source", status="observed", source="https://example.org/other")
        with self.assertRaises(ResearchLedgerError):
            record_source_inspection(self.state, channel="code_forges", source="https://example.org/target",
                                     direction="direct", status="read_relevant_unit", evidence_id=evid,
                                     inspected_units=["source.py"])

    def test_blocked_requires_reason_and_does_not_count_as_read(self):
        with self.assertRaises(ResearchLedgerError):
            record_source_inspection(self.state, channel="videos_talks", source="https://example.org/video",
                                     direction="lateral", status="blocked")
        record_source_inspection(self.state, channel="videos_talks", source="https://example.org/video",
                                 direction="lateral", status="blocked", reason="transcript unavailable")
        summary = summarize_source_inspections(self.state, ["videos_talks", "code_forges"])
        self.assertEqual(summary["read_relevant_unit"], 0)
        self.assertEqual(summary["blocked"], 1)
        self.assertIn("code_forges", summary["never_examined"])

    def test_absence_of_search_results_is_not_absence_proof(self):
        record_source_inspection(self.state, channel="search_engines", source="https://example.org/search?q=thing",
                                 direction="direct", status="discovered", reason="zero matches")
        summary = summarize_source_inspections(self.state, ["search_engines", "papers_publishers"])
        self.assertEqual(summary["read_relevant_unit"], 0)
        self.assertIn("papers_publishers", summary["never_examined"])
        self.assertNotIn("VERIFIED", str(summary))


if __name__ == "__main__":
    unittest.main()
