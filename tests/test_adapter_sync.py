"""Regression: release-checklisted --check must be read-only and effective."""
from __future__ import annotations
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/sync_adapter_install_blocks.py'

class AdapterSyncTests(unittest.TestCase):
    def test_check_mode_matches_current_package(self):
        target=ROOT/'adapters/chatgpt/README.md'
        before=target.read_bytes()
        result=subprocess.run([sys.executable,str(SCRIPT),'--check'],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertEqual(before,target.read_bytes())

    def test_check_detects_drift_without_writing(self):
        with tempfile.TemporaryDirectory() as folder:
            temp=Path(folder)
            shutil.copy2(ROOT/'INSTALLATION_MANIFEST.json',temp/'INSTALLATION_MANIFEST.json')
            shutil.copytree(ROOT/'adapters',temp/'adapters')
            target=temp/'adapters/chatgpt/README.md'
            target.write_text(target.read_text(encoding='utf-8').replace('Native activation equivalent:', 'Native activation drift:', 1),encoding='utf-8')
            before=target.read_bytes()
            result=subprocess.run([sys.executable,str(SCRIPT),str(temp),'--check'],cwd=ROOT,text=True,capture_output=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn('stale',result.stdout+result.stderr)
            self.assertEqual(before,target.read_bytes())

if __name__=='__main__':unittest.main()
