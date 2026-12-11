#!/usr/bin/env python3
"""Validate brand/product harness configuration without loading secrets or executing integrations."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlparse
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DEFAULT_CATEGORIES = ('产品案例', '产品更新', '创始人观点', '行业观点', '生态互动', '活动')
VALID_MODES = ('distribution', 'authority', 'full-stack')
PALETTE_KEYS = {'page_bg', 'headline', 'text', 'accent', 'accent_dark', 'card', 'soft', 'border', 'rose', 'warm'}


def text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('nonempty ' + name + ' required')
    return value


def reject_credentials(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key.lower() in {'api_key', 'token', 'access_token', 'refresh_token', 'password', 'cookie', 'client_secret', 'private_key'}:
                raise ValueError('inline credentials are not supported; use an external credential reference')
            reject_credentials(item)
    elif isinstance(value, list):
        for item in value:
            reject_credentials(item)


def validate_profile(profile):
    if not isinstance(profile, dict) or profile.get('schema_version') != 1:
        raise ValueError('unsupported profile schema')
    reject_credentials(profile)

    mode = profile.get('mode', 'distribution')
    if mode not in VALID_MODES:
        raise ValueError('mode must be one of: ' + ', '.join(VALID_MODES))

    product = profile.get('product', {})
    if not isinstance(product, dict) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', text(product.get('id'), 'product.id')):
        raise ValueError('product.id must be a lowercase slug')
    text(product.get('name'), 'product.name')

    try:
        ZoneInfo(text(profile.get('timezone'), 'timezone'))
    except ZoneInfoNotFoundError:
        raise ValueError('unknown IANA timezone') from None

    if not re.fullmatch(r'[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*', text(profile.get('locale'), 'locale')):
        raise ValueError('invalid locale')

    text(profile.get('workspace_root'), 'workspace_root')

    for key in ('sources', 'publishing_targets'):
        if not isinstance(profile.get(key), list):
            raise ValueError(key + ' must be an array')

    seen = set()
    for source in profile['sources']:
        if not isinstance(source, dict):
            raise ValueError('source must be an object')
        sid = text(source.get('id'), 'source.id')
        if sid in seen:
            raise ValueError('duplicate source.id')
        seen.add(sid)
        for key in ('platform', 'role', 'transport'):
            text(source.get(key), 'source.' + key)
        url = urlparse(text(source.get('url'), 'source.url'))
        if url.scheme not in ('https', 'http') or not url.netloc or url.username or url.password:
            raise ValueError('source.url requires an http(s) URL without credentials')
        if type(source.get('enabled')) is not bool:
            raise ValueError('source.enabled must be boolean')

    seen = set()
    for target in profile['publishing_targets']:
        if not isinstance(target, dict):
            raise ValueError('target must be an object')
        for key in ('platform', 'account_id', 'account_name'):
            text(target.get(key), 'target.' + key)
        key = (target['platform'], target['account_id'])
        if key in seen:
            raise ValueError('duplicate publishing target')
        seen.add(key)

    brand = profile.get('brand', {})
    if not isinstance(brand, dict):
        raise ValueError('brand must be an object')
    palette = brand.get('palette', {})
    if not isinstance(palette, dict):
        raise ValueError('palette must be an object')
    for key, color in palette.items():
        if key not in PALETTE_KEYS or not isinstance(color, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', color):
            raise ValueError('palette requires known keys and six-digit hex colors')
    size = brand.get('body_font_size', 14)
    if type(size) is not int or not 10 <= size <= 32:
        raise ValueError('body_font_size must be an integer from 10 to 32')

    rendering = profile.get('rendering', {})
    if not isinstance(rendering, dict):
        raise ValueError('rendering must be an object')
    for key in ('viewport_width', 'viewport_height'):
        if key in rendering and (type(rendering[key]) is not int or not 100 <= rendering[key] <= 4000):
            raise ValueError('invalid rendering.' + key)
    if 'dpr' in rendering and (type(rendering['dpr']) not in (int, float) or not 1 <= rendering['dpr'] <= 4):
        raise ValueError('dpr must be between 1 and 4')

    editorial = profile.get('editorial', {})
    if not isinstance(editorial, dict):
        raise ValueError('editorial must be an object')
    categories = editorial.get('categories', list(DEFAULT_CATEGORIES))
    if not isinstance(categories, list) or not categories or not all(isinstance(x, str) and x.strip() for x in categories):
        raise ValueError('editorial.categories must be a nonempty string array')

    # Optional Mode B / Mode C extensions (audience, workspace, lead_handoff)
    if 'audience' in profile:
        aud = profile['audience']
        if not isinstance(aud, dict):
            raise ValueError('audience must be an object')
        for arr_key in ('icp_segments', 'core_problems'):
            if arr_key in aud and (not isinstance(aud[arr_key], list) or not all(isinstance(x, str) and x.strip() for x in aud[arr_key])):
                raise ValueError('audience.' + arr_key + ' must be a string array')

    if 'lead_handoff' in profile:
        lh = profile['lead_handoff']
        if not isinstance(lh, dict):
            raise ValueError('lead_handoff must be an object')
        if 'enabled' in lh and type(lh['enabled']) is not bool:
            raise ValueError('lead_handoff.enabled must be boolean')
        if 'channels' in lh and (not isinstance(lh['channels'], list) or not all(isinstance(x, str) and x.strip() for x in lh['channels'])):
            raise ValueError('lead_handoff.channels must be a string array')

    if 'workspace' in profile:
        ws = profile['workspace']
        if not isinstance(ws, dict):
            raise ValueError('workspace must be an object')
        if 'modules' in ws and (not isinstance(ws['modules'], list) or not all(isinstance(x, str) and x.strip() for x in ws['modules'])):
            raise ValueError('workspace.modules must be a string array')

    return profile


def load_profile(path):
    return validate_profile(json.loads(Path(path).read_text(encoding='utf-8')))


def check_scope(data, profile=None):
    pid = text(data.get('product_id'), 'product_id')
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', pid):
        raise ValueError('invalid product_id')
    if profile is not None and pid != profile['product']['id']:
        raise ValueError('artifact/profile product mismatch')


INTERNAL_SOURCE_IDS = {'internal-icp', 'internal-research', 'internal-case'}


def check_source(source_id, profile=None, allow_internal=False):
    text(source_id, 'source_id')
    if allow_internal and source_id in INTERNAL_SOURCE_IDS:
        return
    if profile is not None and not any(s['id'] == source_id and s['enabled'] for s in profile['sources']):
        raise ValueError('source_id is not enabled in this product profile')


def check_target(receipt, profile=None):
    if profile is not None and not any(all(receipt.get(k) == target[k] for k in ('platform', 'account_id', 'account_name')) for target in profile['publishing_targets']):
        raise ValueError('publication target is outside this product profile')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', type=Path)
    args = parser.parse_args()
    try:
        data = load_profile(args.profile)
        print(json.dumps({
            'valid': True,
            'product_id': data['product']['id'],
            'mode': data.get('mode', 'distribution'),
            'sources': len(data['sources']),
            'targets': len(data['publishing_targets']),
        }))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(1, str(error) + '\n')
