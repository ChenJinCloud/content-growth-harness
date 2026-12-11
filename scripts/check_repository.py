#!/usr/bin/env python3
"""Check portable skill layout, workspace templates, local links, and privacy patterns."""
import ast
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    'content-growth-flow',
    'content-source-monitor',
    'content-curation-and-topics',
    'content-writing-and-review',
    'content-adaptation-and-visuals',
    'content-publishing-and-loop',
)
ALLOWED_CONFIGS = (
    'config/brand.example.json',
    'config/examples/lumen-chat.json',
    'config/examples/orbit-studio.json',
    'config/examples/acme-advisory.json',
)
PATTERNS = {
    'personal home path': re.compile(r'/' + r'(?:Users|home)/[A-Za-z0-9_.-]+/'),
    'private Page locator': re.compile(r'page_' + r'[0-9a-f]{20,}', re.I),
    'email address': re.compile(r'[\w.+-]+@' + r'[\w.-]+\.[A-Za-z]{2,}'),
    'GitHub token': re.compile(r'gh[pousr]_' + r'[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}'),
    'API token': re.compile(r'sk-' + r'[A-Za-z0-9_-]{20,}'),
    'Slack token': re.compile(r'xox[baprs]-' + r'[A-Za-z0-9-]{12,}'),
    'AWS key': re.compile(r'(?:AKIA|ASIA)' + r'[A-Z0-9]{16}'),
    'private key': re.compile(r'-----BEGIN ' + r'(?:[A-Z ]+ )?PRIVATE KEY-----'),
    'signed URL parameter': re.compile(r'(?:tempkey|access_token|refresh_token|X-Amz-Signature)=' + r'[A-Za-z0-9%_-]{8,}', re.I),
    'bearer credential': re.compile(r'Bearer\s+' + r'[A-Za-z0-9_.-]{20,}', re.I),
    'fixed browser Space': re.compile(r'(?:space_id|task_space_id|TaskSpace)\s*[=:：]?\s*`?' + r'\d+'),
    'private client or brand name': re.compile(r'\b(?:' + '|'.join([
        'meri' + 'dian',
        'ins' + 'forge',
        'insta' + 'cloud',
        'yi' + 'wei',
        'wei' + 'weizi',
        'jiaqi' + 'chen',
        'jin' + 'chen',
    ]) + r')\b', re.I),
}


def check(root=ROOT):
    errors = []
    if (root / '.git').exists():
        import subprocess
        names = subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=root).split(b'\0')
        files = sorted({root / name.decode() for name in names if name})
    else:
        files = [p for p in root.rglob('*') if '.git' not in p.relative_to(root).parts and p.is_file()]

    for name in SKILLS:
        path = root / 'skills' / name / 'SKILL.md'
        if not path.is_file():
            errors.append(f'{name}: missing SKILL.md')
            continue
        source = path.read_text(encoding='utf-8')
        match = re.match(r'^---\n(.*?)\n---\n', source, re.S)
        if not match or not re.search(r'^name:\s*' + re.escape(name) + r'\s*$', match[1], re.M) or not re.search(r'^description:\s*\S', match[1], re.M):
            errors.append(f'{name}: invalid frontmatter')

    allowed_suffixes = {'.md', '.py', '.mjs', '.yaml', '.yml', '.json', '.html', '.txt'}
    for path in files:
        rel = path.relative_to(root)
        if path.is_symlink() or (path.suffix not in allowed_suffixes and rel.as_posix() not in ('.gitignore', 'LICENSE')):
            errors.append(f'{rel}: unexpected file type or symlink')
            continue
        if any(x in rel.parts for x in ('runtime', 'local', 'outputs', 'archives', '__pycache__', 'node_modules')):
            errors.append(f'{rel}: private/runtime directory')
        if rel.parts[0] == 'config' and rel.as_posix() not in ALLOWED_CONFIGS:
            errors.append(f'{rel}: only example configuration may be committed')
        source = path.read_text(encoding='utf-8')
        for label, pattern in PATTERNS.items():
            for match in pattern.finditer(source):
                line = source.count('\n', 0, match.start()) + 1
                errors.append(f'{rel}:{line}: {label}')
        if path.suffix == '.py':
            try:
                ast.parse(source, filename=str(rel))
            except SyntaxError as error:
                errors.append(f'{rel}:{error.lineno}: Python syntax error')
        if path.suffix == '.md':
            for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)', source):
                if link.startswith(('https://', 'http://', '#', '${')):
                    continue
                target = (path.parent / link.split('#', 1)[0]).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():
                    errors.append(f'{rel}: missing/nonportable link {link}')

    import importlib.util
    profile_script = root / 'skills/content-growth-flow/scripts/product_profile.py'
    spec = importlib.util.spec_from_file_location('product_profile', profile_script)
    if spec and spec.loader and profile_script.is_file():
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for path in [p for p in files if p.relative_to(root).parts[0] == 'config' and p.suffix == '.json']:
            try:
                module.load_profile(path)
            except (ValueError, KeyError, TypeError, OSError) as error:
                errors.append(f'{path.relative_to(root)}: {error}')
    return files, errors


if __name__ == '__main__':
    files, errors = check()
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        sys.exit(1)
    print(f'PASS: {len(SKILLS)} skills, {len(files)} files; layout, Python syntax, local links, and privacy patterns checked')
