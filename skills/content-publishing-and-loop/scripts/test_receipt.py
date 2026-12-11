#!/usr/bin/env python3
"""Exercise revision visibility states without contacting a platform."""
import hashlib
import json
import tempfile
from pathlib import Path
from check_receipt import validate


def main():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / 'body.html').write_text('<p>Example</p>')
        (root / 'evidence.txt').write_text('Synthetic local evidence for validator only')
        package = dict(schema_version=2, content_id='example', version='2', product_id='example-ai', source_id='blog', content_format='article',
                       source_url='https://example.com/source', author='Example',
                       assets=[dict(id='body', path='body.html', role='body',
                                    sha256=hashlib.sha256((root/'body.html').read_bytes()).hexdigest())],
                       source_visual_ids=[], visual_map=[], board=None, limitations=[],
                       reviews={k:dict(status='pass', evidence='evidence.txt')
                                for k in ['source_compare','mobile','png_board']})
        (root / 'package.json').write_text(json.dumps(package))
        receipt = dict(schema_version=2, product_id='example-ai', content_id='example', version='2', platform='example',
                       account_id='account', account_name='Example', observed_account_id='account',
                       observed_account_name='Example', account_evidence='evidence.txt', package='package.json',
                       action='update', authorization=dict(product_id='example-ai',content_id='example',version='2',platform='example',
                                                         account_id='account',action='update',evidence='synthetic'),
                       state='submitted', visual_status='pending', recorded_at='2026-10-15T00:00:00+08:00',
                       platform_post_id='same-id', url='https://example.com/article',state_evidence='evidence.txt',notes='')
        path = root/'receipt.json'
        def check(changes, succeeds):
            item = {**receipt, **changes}
            path.write_text(json.dumps(item))
            try:
                result=validate(path)
            except ValueError:
                assert not succeeds, item
            else:
                assert succeeds, item
                assert result['complete'] == (item['state']=='published' and item['visual_status']=='pass')
        check({}, True)
        check(dict(state='published'), False)
        check(dict(state='published',public_version_verified=False), False)
        check(dict(state='published',public_version_verified=True), False)
        check(dict(state='published',public_version_verified=True,public_version_evidence='evidence.txt',
                   visual_status='pass',visual_evidence='evidence.txt'), True)
        check(dict(public_version_verified=True,public_version_evidence='evidence.txt'), False)
        check(dict(public_version_verified='true'), False)
        check(dict(action='publish',authorization={**receipt['authorization'],'action':'publish'},state='published'), True)
        scheduled = dict(state='scheduled', scheduled_for='2026-10-15T12:15:00+08:00',
                         mass_notification=False, schedule_confirmed=True)
        check(scheduled, True)
        check({**scheduled, 'mass_notification':True}, True)
        check({**scheduled, 'schedule_confirmed':False}, False)
        check({**scheduled, 'mass_notification':'false'}, False)
        check({**scheduled, 'scheduled_for':'2026-10-15T12:15:00'}, False)
        check({**scheduled, 'scheduled_for':'2026-10-14T12:15:00+08:00'}, False)
        check({**scheduled, 'visual_status':'pass','visual_evidence':'evidence.txt'}, False)
        check({**scheduled, 'public_version_verified':True,'public_version_evidence':'evidence.txt'}, False)
        check({**scheduled, 'action':'rollback','authorization':{**receipt['authorization'],'action':'rollback'}}, False)
    print('17 receipt state checks passed')


if __name__=='__main__':
    main()
