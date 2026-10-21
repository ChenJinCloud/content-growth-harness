"""Check that repository scanning catches public leaks without reading ignored operator data."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('repository_check',ROOT/'scripts/check_repository.py')
CHECK=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)

class RepositoryPrivacyTests(unittest.TestCase):
    def test_common_sensitive_values_are_flagged_without_echoing_values(self):
        cases=[('operator'+'@'+'example.com','email address'),
               ('/'+'Users/operator/private','personal home path'),
               ('ghp_'+'A'*36,'GitHub token'),
               ('page_'+'0'*32,'private Page locator'),
               ('https://example.com/?tempkey='+'a'*20,'signed URL parameter')]
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            for value,label in cases:
                (root/'probe.md').write_text(value)
                files,errors=CHECK.check(root)
                self.assertTrue(any(label in error for error in errors),(label,errors))
                self.assertFalse(any(value in error for error in errors))

    def test_gitignored_operator_data_is_excluded_but_new_public_files_are_scanned(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            subprocess.run(['git','init','-q',str(root)],check=True)
            (root/'.gitignore').write_text('*.local.json\nlocal/\n')
            sensitive='operator'+'@'+'example.com'
            (root/'operator.local.json').write_text(sensitive)
            files,errors=CHECK.check(root)
            self.assertNotIn(root/'operator.local.json',files)
            self.assertFalse(any('email address' in error for error in errors))
            (root/'new-public.md').write_text(sensitive)
            files,errors=CHECK.check(root)
            self.assertTrue(any('new-public.md:1: email address' in error for error in errors))

    def test_broken_local_document_links_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            (root/'README.md').write_text('[Missing reference](missing.md)')
            files,errors=CHECK.check(root)
            self.assertTrue(any('missing/nonportable link' in error for error in errors))

if __name__=='__main__':unittest.main()
