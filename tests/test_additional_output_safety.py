"""Safety regressions beyond the two initially reported path vulnerabilities."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/'scripts'


class InstallerBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='skick-install-fixture-')
        self.addCleanup(self.temp.cleanup)
        p=Path(self.temp.name)
        self.parent=p/'skick'
        self.source=self.parent/'canonical'
        self.source.mkdir(parents=True)
        (self.source/'SKILL.md').write_text('---\nname: skick\ndescription: example\n---\n')
        (self.source/'VERSION').write_text('1.1\n')
        (self.source/'INSTALLATION_MANIFEST.json').write_text(json.dumps({'platforms':{}}))
        (self.parent/'USER_DATA.txt').write_text('protected parent file\n')
        self.project=p/'project';self.project.mkdir()

    def command(self,destination, *args):
        return subprocess.run([sys.executable,str(SCRIPTS/'install_skick.py'),'--source',str(self.source),
             '--target','agents','--project',str(self.project),'--destination',str(destination),*args],text=True,capture_output=True,timeout=15)

    def test_force_no_backup_does_not_delete_source_ancestor(self):
        p=self.command(self.parent,'--force','--no-backup')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual((self.parent/'USER_DATA.txt').read_text(),'protected parent file\n')
        self.assertTrue((self.source/'SKILL.md').exists())

    def test_force_no_backup_cannot_delete_non_skick_folder(self):
        dst=Path(self.temp.name)/'destination'/'skick';dst.mkdir(parents=True)
        secret=dst/'NOT_SKICK.txt';secret.write_text('unrelated data\n')
        p=self.command(dst,'--force','--no-backup')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(secret.read_text(),'unrelated data\n')

    def test_install_with_backup_preserves_old_content(self):
        dst=Path(self.temp.name)/'destination'/'skick';dst.mkdir(parents=True)
        (dst/'SKILL.md').write_text('---\nname: skick\ndescription: old\n---\n')
        (dst/'VERSION').write_text('0.9\n')
        (dst/'LOCAL_EDIT.txt').write_text('customization\n')
        p=self.command(dst,'--force')
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
        backups=list(dst.parent.glob('skick.backup-*'))
        self.assertEqual(len(backups),1)
        self.assertEqual((backups[0]/'LOCAL_EDIT.txt').read_text(),'customization\n')
        self.assertEqual((dst/'VERSION').read_text(),'1.1\n')

    @unittest.skipUnless(hasattr(os,'symlink'),'symlinks required')
    def test_symlink_destination_rejected(self):
        dst=Path(self.temp.name)/'target';dst.mkdir()
        symlink=Path(self.temp.name)/'link';symlink.symlink_to(dst,target_is_directory=True)
        p=self.command(symlink/'skick')
        self.assertNotEqual(p.returncode,0)
        self.assertFalse((dst/'skick').exists())


class BundleBoundaryTests(unittest.TestCase):
    def test_github_bundle_cannot_overwrite_skills(self):
        with tempfile.TemporaryDirectory(prefix='skick-github-fixture-') as d:
            p=Path(d);root=p/'source';root.mkdir()
            (root/'SKILL.md').write_text('skill original\n')
            (root/'README.md').write_text('README\n')
            (root/'.github/workflows').mkdir(parents=True)
            (root/'.github/workflows/validate.yml').write_text('build: true\n')
            dist=p/'dist';dist.mkdir()
            (dist/'sample.txt').write_text('some bytes')
            sample=p/'skill.zip';sample.write_bytes(b'fixture')
            cp=subprocess.run([sys.executable,str(SCRIPTS/'build_github_bundle.py'),str(root),str(sample),str(dist),str(root/'SKILL.md')],capture_output=True,text=True,timeout=20)
            self.assertNotEqual(cp.returncode,0)
            self.assertEqual((root/'SKILL.md').read_text(),'skill original\n')
            self.assertEqual(sample.read_bytes(),b'fixture')

    def test_handoff_bundle_cannot_overwrite_skills(self):
        with tempfile.TemporaryDirectory(prefix='skick-handoff-fixture-') as d:
            p=Path(d);root=p/'source';root.mkdir()
            src=ROOT
            # File preflight covers source/output overlap prior to staging expensive archives.
            from scripts.safe_release_output import validate_new_output
            (root/'SKILL.md').write_text('skill original\n')
            with self.assertRaises(ValueError):
                validate_new_output(root,root/'SKILL.md')
            self.assertEqual((root/'SKILL.md').read_text(),'skill original\n')

    def test_release_zip_cannot_overwrite_existing_artifact(self):
        with tempfile.TemporaryDirectory(prefix='skick-zip-fixture-') as d:
            from scripts.safe_release_output import validate_new_output
            p=Path(d);root=p/'source';root.mkdir()
            sample=p/'original.zip';sample.write_bytes(b'important old artifact')
            with self.assertRaises(FileExistsError):
                validate_new_output(root,sample)
            self.assertEqual(sample.read_bytes(),b'important old artifact')

if __name__=='__main__':unittest.main()
