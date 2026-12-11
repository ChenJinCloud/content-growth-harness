"""Exercise multi-mode brand/product configuration and isolation using fictional examples."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ProductProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile_module = load('profile', 'skills/content-growth-flow/scripts/product_profile.py')
        self.curate = load('curate', 'skills/content-curation-and-topics/scripts/curate.py')
        self.package = load('package', 'skills/content-adaptation-and-visuals/scripts/validate_package.py')
        self.receipt = load('receipt', 'skills/content-publishing-and-loop/scripts/check_receipt.py')
        self.profiles = [
            self.profile_module.load_profile(ROOT / 'config/examples' / f'{name}.json')
            for name in ['lumen-chat', 'orbit-studio', 'acme-advisory']
        ]
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        self.addCleanup(self.folder.cleanup)

    def artifacts(self, profile):
        pid = profile['product']['id']
        root = self.root / pid
        root.mkdir(exist_ok=True)
        (root / 'body.html').write_text('<p>Synthetic example</p>')
        (root / 'evidence.txt').write_text('Synthetic local test evidence; no platform action')
        category = profile.get('editorial', {}).get('categories', ['产品更新'])[0]
        row = dict(
            content_id='same-source-id', version='1', source_id=profile['sources'][0]['id'],
            published_at='2026-10-20T00:00:00+00:00', category=category, form='post',
            title='Synthetic update', author='Example Author', source_url='https://example.com/post',
            media_checked=True, has_video=False, video_status=None, decision='include',
            reason='Useful synthetic content item', evidence='evidence.txt', related_ids=[],
        )
        batch = dict(
            schema_version=2, product_id=pid, as_of='2026-10-21T00:00:00+00:00',
            coverage='Synthetic known window', items=[row],
        )
        package = dict(
            schema_version=2, product_id=pid, source_id=row['source_id'],
            content_id=row['content_id'], version='1', content_format='article',
            source_url=row['source_url'], author=row['author'], assets=[dict(
                id='body', path='body.html', role='body',
                sha256=hashlib.sha256((root / 'body.html').read_bytes()).hexdigest(),
            )],
            source_visual_ids=[], visual_map=[], board=None, limitations=[],
            reviews={key: dict(status='pass', evidence='evidence.txt') for key in ['source_compare', 'mobile', 'png_board']},
        )
        target = profile['publishing_targets'][0]
        receipt = dict(
            schema_version=2, product_id=pid, content_id=row['content_id'], version='1',
            platform=target['platform'], account_id=target['account_id'],
            account_name=target['account_name'], observed_account_id=target['account_id'],
            observed_account_name=target['account_name'], account_evidence='evidence.txt',
            package='package.json', action='publish', state='prepared', visual_status='pending',
            recorded_at='2026-10-21T00:00:00+00:00', notes='', platform_post_id=None, url=None,
            state_evidence=None, authorization=dict(
                product_id=pid, content_id=row['content_id'], version='1',
                platform=target['platform'], account_id=target['account_id'],
                action='publish', evidence='Synthetic test authorization',
            ),
        )
        for name, data in [('batch', batch), ('package', package), ('receipt', receipt)]:
            (root / f'{name}.json').write_text(json.dumps(data, ensure_ascii=False))
        return root, batch, package, receipt

    def test_three_brands_across_modes_share_pipeline_without_code_changes(self):
        for profile in self.profiles:
            with self.subTest(product=profile['product']['id'], mode=profile.get('mode', 'distribution')):
                root, batch, package, receipt = self.artifacts(profile)
                self.assertEqual(len(self.curate.validate(batch, profile)), 1)
                self.package.validate(root / 'package.json', ready=True, profile=profile)
                result = self.receipt.validate(root / 'receipt.json', before=True, profile=profile)
                self.assertTrue(result['before_action_checks'])

    def test_wrong_product_is_rejected_at_every_stage(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        with self.assertRaises(ValueError):
            self.curate.validate(batch, self.profiles[1])
        with self.assertRaises(ValueError):
            self.package.validate(root / 'package.json', profile=self.profiles[1])
        with self.assertRaises(ValueError):
            self.receipt.validate(root / 'receipt.json', before=True, profile=self.profiles[1])

    def test_unknown_or_disabled_source_is_rejected(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        batch['items'][0]['source_id'] = 'unregistered'
        with self.assertRaises(ValueError):
            self.curate.validate(batch, self.profiles[0])
        profile = json.loads(json.dumps(self.profiles[0]))
        profile['sources'][0]['enabled'] = False
        with self.assertRaises(ValueError):
            self.package.validate(root / 'package.json', profile=profile)

    def test_account_outside_product_targets_is_rejected(self):
        profile = self.profiles[0]
        root, batch, package, receipt = self.artifacts(profile)
        target = self.profiles[1]['publishing_targets'][0]
        receipt.update(
            platform=target['platform'], account_id=target['account_id'],
            account_name=target['account_name'], observed_account_id=target['account_id'],
            observed_account_name=target['account_name'],
        )
        receipt['authorization'].update(platform=target['platform'], account_id=target['account_id'])
        (root / 'receipt.json').write_text(json.dumps(receipt))
        with self.assertRaises(ValueError):
            self.receipt.validate(root / 'receipt.json', before=True, profile=profile)

    def test_package_and_authorization_product_must_match_receipt(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        package['product_id'] = 'other-product'
        (root / 'package.json').write_text(json.dumps(package))
        with self.assertRaises(ValueError):
            self.receipt.validate(root / 'receipt.json', before=True)
        package['product_id'] = receipt['product_id']
        (root / 'package.json').write_text(json.dumps(package))
        receipt['authorization']['product_id'] = 'other-product'
        (root / 'receipt.json').write_text(json.dumps(receipt))
        with self.assertRaises(ValueError):
            self.receipt.validate(root / 'receipt.json', before=True)

    def test_changed_assets_remain_blocked(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        (root / 'body.html').write_text('<p>Changed</p>')
        with self.assertRaises(ValueError):
            self.package.validate(root / 'package.json', ready=True, profile=self.profiles[0])

    def test_profile_rejects_invalid_mode_timezone_or_inline_credentials(self):
        for change in [
            dict(mode='unknown-mode'),
            dict(timezone='Not/A_Zone'),
            dict(integrations={'api_key': 'synthetic-secret'}),
            dict(lead_handoff={'enabled': 'yes'}),
        ]:
            bad = {**self.profiles[0], **change}
            with self.assertRaises(ValueError):
                self.profile_module.validate_profile(bad)

    def test_profile_categories_are_configurable(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        profile = json.loads(json.dumps(self.profiles[0]))
        profile['editorial']['categories'] = ['Research update']
        batch['items'][0]['category'] = 'Research update'
        self.assertEqual(len(self.curate.validate(batch, profile)), 1)

    def test_renderer_uses_each_brands_palette_and_locale(self):
        for profile in self.profiles:
            root, batch, package, receipt = self.artifacts(profile)
            source = root / 'article.md'
            source.write_text('# Example\n\n## Product details\n\nA synthetic paragraph.\n')
            before = source.read_bytes()
            profile_path = root / 'profile.json'
            profile_path.write_text(json.dumps(profile))
            output = root / 'article.html'
            result = subprocess.run(
                [sys.executable, str(ROOT / 'skills/content-adaptation-and-visuals/scripts/render_wechat.py'),
                 str(source), '--output', str(output), '--profile', str(profile_path)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            html = output.read_text()
            self.assertIn(profile['brand']['palette']['accent'], html)
            self.assertIn(f'font-size:{profile["brand"]["body_font_size"]}px', html)
            self.assertIn(f'lang="{profile["locale"]}"', html)
            self.assertEqual(source.read_bytes(), before)

    def test_tools_work_after_skills_only_installation(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        installed = self.root / 'installed-skills'
        shutil.copytree(ROOT / 'skills', installed)
        profile = ROOT / 'config/examples/lumen-chat.json'
        for rel, artifact, flag in [
            ('content-adaptation-and-visuals/scripts/validate_package.py', 'package.json', '--ready'),
            ('content-publishing-and-loop/scripts/check_receipt.py', 'receipt.json', '--before-action'),
        ]:
            result = subprocess.run(
                [sys.executable, str(installed / rel), str(root / artifact), flag, '--profile', str(profile)],
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_cli_requires_and_applies_profile(self):
        root, batch, package, receipt = self.artifacts(self.profiles[0])
        script = ROOT / 'skills/content-adaptation-and-visuals/scripts/validate_package.py'
        profile = ROOT / 'config/examples/lumen-chat.json'
        result = subprocess.run(
            [sys.executable, str(script), str(root / 'package.json'), '--ready', '--profile', str(profile)],
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        missing = subprocess.run([sys.executable, str(script), str(root / 'package.json')], capture_output=True)
        self.assertNotEqual(missing.returncode, 0)
        wrong = ROOT / 'config/examples/orbit-studio.json'
        result = subprocess.run(
            [sys.executable, str(script), str(root / 'package.json'), '--ready', '--profile', str(wrong)],
            capture_output=True,
        )
        self.assertNotEqual(result.returncode, 0)

    def test_workspace_template_has_all_nine_modules(self):
        ws = ROOT / 'workspace-template'
        self.assertTrue((ws / 'SPEC.md').is_file())
        self.assertTrue((ws / 'ROADMAP.md').is_file())
        for mod in self.profiles[2]['workspace']['modules']:
            self.assertTrue((ws / mod / 'README.md').is_file(), f'missing workspace module {mod}')


if __name__ == '__main__':
    unittest.main()
