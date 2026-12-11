#!/usr/bin/env python3
"""Capture selected local article HTML elements in Ego Lite and build a PNG board."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

def run(manifest_path, output_dir, space_id=None, page_label=None):
    manifest_path, output_dir = Path(manifest_path).resolve(), Path(output_dir).resolve()
    data = json.loads(manifest_path.read_text())
    if data.get('schema_version') != 1 or not data.get('items'):
        raise ValueError('导出清单需要 schema_version=1 和非空 items')
    if page_label and space_id is None:
        raise ValueError('--page 必须与 --space 一起使用')
    for item in data['items']:
        if not item.get('selector'): raise ValueError('每项都需要 selector')
        path = Path(item['html'])
        if not path.is_absolute(): path = manifest_path.parent / path
        path = path.resolve()
        if not path.is_file() or path.suffix.lower() not in ('.html', '.htm'):
            raise ValueError(f'需要已保存的本地 HTML：{path}')
        item['html'] = str(path)
    if not shutil.which('ego-browser'): raise ValueError('未找到 ego-browser；本地 HTML 已保留')
    config = {'manifest': data, 'outputDir': str(output_dir), 'spaceId': space_id,
              'pageLabel': page_label, 'builder': str(Path(__file__).with_name('build_visual_dashboard.py')),
              'python': sys.executable}
    script = 'const config = ' + json.dumps(config, ensure_ascii=False) + ';\n' + Path(__file__).with_suffix('.mjs').read_text()
    # Shared packages must not acquire this device's bytecode cache.
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}
    run = subprocess.run(['ego-browser','nodejs'], input=script, text=True, capture_output=True, env=env)
    if run.stdout: print(run.stdout, end='')
    if run.returncode: raise ValueError((run.stderr or run.stdout)[-2000:])

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest', type=Path)
    p.add_argument('--output-dir', required=True, type=Path)
    p.add_argument('--space', type=int)
    p.add_argument('--page')
    args = p.parse_args()
    try: run(args.manifest, args.output_dir, args.space, args.page)
    except (ValueError, OSError, KeyError, TypeError) as error: p.exit(1, str(error)+'\n')
