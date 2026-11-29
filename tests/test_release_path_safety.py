"""Adversarial negative fixtures: must never touch non-owned source files."""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'scripts' / 'build_distributions.py'
SYNC = ROOT / 'scripts' / 'sync_adapter_install_blocks.py'

spec = importlib.util.spec_from_file_location('skick_distribution_builder_tests', BUILD)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class BuilderBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='skick-builder-proof-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.src = self.base / 'canonical'
        self.src.mkdir()
        (self.src / 'SKILL.md').write_text('original skill\n', encoding='utf-8')
        (self.src / 'VERSION').write_text('1.2.0-rc1\n', encoding='utf-8')
        (self.src / 'USER_NOTES.txt').write_text('DO NOT DELETE\n', encoding='utf-8')
        self.contents = {p.name: p.read_bytes() for p in self.src.iterdir()}

    def assert_source_unchanged(self):
        self.assertEqual(self.contents, {p.name: p.read_bytes() for p in self.src.iterdir()})

    def test_same_directory_rejected_before_touch(self):
        with self.assertRaises(ValueError):
            builder.build(self.src, self.src)
        self.assert_source_unchanged()

    def test_output_parent_of_source_rejected(self):
        with self.assertRaises(ValueError):
            builder.build(self.src, self.base)
        self.assert_source_unchanged()

    def test_output_child_of_source_rejected(self):
        with self.assertRaises(ValueError):
            builder.build(self.src, self.src/'dist')
        self.assertFalse((self.src/'dist').exists())
        self.assert_source_unchanged()

    def test_existing_unowned_output_preserved(self):
        output = self.base/'existing'; output.mkdir()
        private = output/'CUSTOM.txt'; private.write_text('private fixture\n')
        with self.assertRaises(ValueError):
            builder.build(self.src, output)
        self.assertEqual(private.read_text(), 'private fixture\n')
        self.assert_source_unchanged()

    def test_existing_owned_output_with_unexpected_file_preserved(self):
        output = self.base/'owned'; output.mkdir()
        (output / builder.OWNERSHIP_FILE).write_text(json.dumps({'owner':'skick-distribution-builder','schema':1}))
        private = output/'unexpected.txt';private.write_text('keep\n')
        with self.assertRaises(ValueError):
            builder.build(self.src, output)
        self.assertEqual(private.read_text(), 'keep\n')

    @unittest.skipUnless(hasattr(os, 'symlink'), 'requires symlinks')
    def test_symlink_output_rejected(self):
        dest = self.base/'other';dest.mkdir()
        (dest/'KEEP').write_text('original')
        link = self.base/'out-link';link.symlink_to(dest, target_is_directory=True)
        with self.assertRaises(ValueError):
            builder.build(self.src, link)
        self.assertEqual((dest/'KEEP').read_text(), 'original')

    @unittest.skipUnless(hasattr(os, 'symlink'), 'requires symlinks')
    def test_symlink_parent_rejected(self):
        dest=self.base/'parent-target';dest.mkdir()
        link=self.base/'parent-link';link.symlink_to(dest,target_is_directory=True)
        with self.assertRaises(ValueError):
            builder.build(self.src,link/'out')
        self.assertFalse((dest/'out').exists())

    def test_build_failure_preserves_existing_owned_output(self):
        output=self.base/'owned';output.mkdir()
        (output/builder.OWNERSHIP_FILE).write_text(json.dumps({'owner':'skick-distribution-builder','schema':1}))
        previous=output/'INSTALL.md';previous.write_text('LAST VALID RELEASE\n')
        with patch.object(builder,'_build_into',side_effect=RuntimeError('simulated failed build')):
            with self.assertRaises(RuntimeError):
                builder.build(self.src,output)
        self.assertEqual(previous.read_text(),'LAST VALID RELEASE\n')
        self.assert_source_unchanged()
        self.assertFalse(list(self.base.glob('.skick-dist-stage-*')))

    def test_copy_filtered_source_overlap_rejected(self):
        with self.assertRaises(ValueError):
            builder.copy_filtered(self.src, self.src/'copy')
        self.assert_source_unchanged()


class AdapterBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='skick-adapter-proof-')
        self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name)
        self.root=self.base/'skill';self.root.mkdir()
        folder=self.root/'adapters'/'example';folder.mkdir(parents=True)
        self.adapter=folder/'README.md';self.adapter.write_text('baseline adapter\n',encoding='utf-8')
        self.outside=self.base/'outside.md';self.outside.write_text('external fixture\n',encoding='utf-8')

    def run_sync(self, adapter, check=False, extra=None):
        entries={'example': {'adapter': adapter, 'surfaces': ['example']}}
        if extra is not None:
            entries.update(extra)
        (self.root/'INSTALLATION_MANIFEST.json').write_text(json.dumps({'platforms':entries}),encoding='utf-8')
        cmd=[sys.executable,str(SYNC),str(self.root)]
        if check: cmd.append('--check')
        return subprocess.run(cmd,capture_output=True,text=True,timeout=15)

    def test_path_traversal_rejected(self):
        p=self.run_sync('../outside.md')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.outside.read_text(),'external fixture\n')

    def test_absolute_path_rejected(self):
        p=self.run_sync(str(self.outside))
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.outside.read_text(),'external fixture\n')

    def test_windows_backslash_traversal_rejected(self):
        p=self.run_sync(r'adapters\\..\\..\\outside.md')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.outside.read_text(),'external fixture\n')

    def test_dot_segment_rejected(self):
        p=self.run_sync('adapters/../example/README.md')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.adapter.read_text(),'baseline adapter\n')

    @unittest.skipUnless(hasattr(os,'symlink'), 'requires symlinks')
    def test_symlink_leaf_rejected(self):
        self.adapter.unlink();self.adapter.symlink_to(self.outside)
        p=self.run_sync('adapters/example/README.md')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.outside.read_text(),'external fixture\n')

    @unittest.skipUnless(hasattr(os,'symlink'), 'requires symlinks')
    def test_symlink_parent_rejected(self):
        shutil.rmtree(self.root/'adapters'/'example')
        target=self.base/'real-adapter';target.mkdir();(target/'README.md').write_text('preserve\n')
        (self.root/'adapters'/'example').symlink_to(target,target_is_directory=True)
        p=self.run_sync('adapters/example/README.md')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual((target/'README.md').read_text(),'preserve\n')

    def test_preflight_checks_all_paths_before_writing(self):
        p=self.run_sync('adapters/example/README.md',extra={'bad':{'adapter':'../outside.md','surfaces':['bad']}})
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.adapter.read_text(),'baseline adapter\n')
        self.assertEqual(self.outside.read_text(),'external fixture\n')

    def test_check_mode_is_read_only_and_detects_drift(self):
        p=self.run_sync('adapters/example/README.md',check=True)
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(self.adapter.read_text(),'baseline adapter\n')

    def test_valid_write_atomic_and_idempotent(self):
        p=self.run_sync('adapters/example/README.md')
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('SKICK-AI-INSTALL-BEGIN',self.adapter.read_text())
        p=self.run_sync('adapters/example/README.md',check=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(self.outside.read_text(),'external fixture\n')
        self.assertFalse(list(self.adapter.parent.glob('.README.md.*.tmp')))

if __name__=='__main__':
    unittest.main()
