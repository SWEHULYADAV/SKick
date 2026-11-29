import unittest
from pathlib import Path
from runtime.versioning import normalize_semver, read_package_version

ROOT = Path(__file__).resolve().parents[1]


class VersioningTests(unittest.TestCase):
    def test_read_package_version(self):
        version = read_package_version(ROOT)
        self.assertTrue(bool(version))
        self.assertIn("1.2.0", version)

    def test_version_helper_normalizes_semver(self):
        self.assertEqual(normalize_semver("1.0"), "1.0.0")
        self.assertEqual(normalize_semver("2.1.3"), "2.1.3")
        self.assertEqual(normalize_semver("1.2.0-rc8"), "1.2.0-rc8")


if __name__ == "__main__":
    unittest.main()
