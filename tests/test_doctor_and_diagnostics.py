import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestDoctorAndDiagnostics(unittest.TestCase):
    def test_detect_runtime_detects_cleanly(self):
        from scripts.detect_runtime import detect
        candidates = detect(ROOT)
        self.assertIsInstance(candidates, dict)

    def test_skick_doctor_runs_with_zero_exit_code_and_json(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "skick_doctor.py"), "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(result.stdout)
        self.assertEqual(data.get("schema_version"), 2)
        self.assertEqual(data.get("package_version"), "1.2.0-rc8")
        self.assertEqual(data.get("problems"), [])
        self.assertIn("SKick root SKILL.md frontmatter is valid", data.get("detected", []))

    def test_skick_runtime_status_runs_cleanly(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "skick_runtime.py"), "status", "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(result.stdout)
        self.assertEqual(data.get("skick_package_version"), "1.2.0-rc8")
        self.assertEqual(data.get("runtime_version"), "1.2.0-rc8")
        self.assertIn("capabilities", data)
        self.assertEqual(data["capabilities"]["filesystem_read"]["state"], "available")


if __name__ == "__main__":
    unittest.main()
