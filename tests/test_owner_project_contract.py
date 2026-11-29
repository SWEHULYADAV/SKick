"""Owner engineering profile smoke/regression checks for new Python web tools."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFY = ROOT / 'scripts' / 'verify_owner_project.py'


def populate(root: Path):
    files = {
        'app.py': 'from backend.api import create_app\napp = create_app()\n',
        'requirements.txt': 'flask>=3,<4\n',
        'backend/__init__.py': '',
        'backend/api.py': 'def create_app():\n    return object()\n',
        'backend/config.py': 'import os\nAPP_NAME = os.getenv("APP_NAME", "Temporary Tool")\n',
        'backend/mcp_server.py': '# Explicit separate MCP adapter; handshake verification still required\n',
        'frontend/index.html': '<html><head><link rel="stylesheet" href="/vendor/bootstrap.min.css"><title data-app-name></title></head><body><h1 data-app-name></h1><script type="module" src="/js/branding.js"></script></body></html>',
        'frontend/css/app.css': ':root {--brand: #1457a1;} @media (prefers-reduced-motion: reduce) { * { animation: none; } }',
        'frontend/js/branding.js': 'fetch("/api/public-config").then(r => r.json()).then(c => document.querySelectorAll("[data-app-name]").forEach(x => x.textContent = c.app_name));',
        'frontend/assets/logo.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle cx="5" cy="5" r="3"/></svg>',
    }
    for rel, content in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding='utf-8')


class OwnerProjectContractTests(unittest.TestCase):
    def check(self, root, *opts):
        p = subprocess.run([sys.executable, str(VERIFY), '--root', str(root), '--json', *opts], capture_output=True, text=True)
        self.assertFalse(p.stderr, p.stderr)
        return p.returncode, json.loads(p.stdout)

    def test_valid_greenfield_layout(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            code, report = self.check(p)
            self.assertEqual(code, 0, report)
            self.assertEqual(report['profile'], 'owner-python-web')
            self.assertEqual(report['errors'], [])

    def test_backend_code_in_frontend_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            (p/'frontend'/'server.py').write_text('print(1)')
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('frontend/server.py' in x for x in report['errors']))

    def test_backend_implementation_at_root_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            (p/'service.py').write_text('print(1)')
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('service.py' in x for x in report['errors']))

    def test_missing_mcp_or_exception_record_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            (p/'backend'/'mcp_server.py').unlink()
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('MCP' in x for x in report['errors']))
            (p/'MCP_STATUS.md').write_text('MCP_BLOCKED: runtime prohibits STDIO sub-processes; authorized CLI fallback documented.\n')
            code, report = self.check(p)
            self.assertEqual(code, 0, report)

    def test_duplicate_app_name_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            (p/'backend'/'api.py').write_text('APP_NAME = "Another Name"\n')
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('APP_NAME' in x for x in report['errors']))

    def test_missing_bootstrap_reference_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            target = p/'frontend'/'index.html'
            target.write_text(target.read_text().replace('<link rel="stylesheet" href="/vendor/bootstrap.min.css">', ''))
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('Bootstrap' in x for x in report['errors']))

    def test_missing_svg_logo_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            (p/'frontend'/'assets'/'logo.svg').unlink()
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('SVG' in x for x in report['errors']))

    def test_thick_root_launcher_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            with (p/'app.py').open('a') as f:
                f.write('\ndef handler():\n    return 42\n')
            code, report = self.check(p)
            self.assertNotEqual(code, 0)
            self.assertTrue(any('thin launcher' in x for x in report['errors']))

    def test_reduced_motion_missing_is_warning_not_success_certificate(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); populate(p)
            (p/'frontend'/'css'/'app.css').write_text('body {color: blue}')
            code, report = self.check(p)
            self.assertEqual(code, 0)
            self.assertTrue(any('reduced-motion' in x for x in report['warnings']))
            self.assertEqual(report['verified_scope'], 'read-only static convention check')

if __name__ == '__main__':
    unittest.main()
