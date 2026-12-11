#!/usr/bin/env python3
"""Build a portable PNG review board from a batch manifest. No browser or API calls."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import struct
import zlib

REVIEW = {'unreviewed': '待视觉检查', 'pass': '已检查', 'needs_fix': '需修改', 'source_limited': '源图细节有限'}
KINDS = {'diagram', 'table', 'post', 'image', 'video-frame'}

def png_info(path):
    data = path.read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError(f'不是 PNG 文件：{path}')
    cursor, header, transparency, ended, image_data = 8, None, False, False, False
    while cursor < len(data):
        if cursor + 12 > len(data):
            raise ValueError(f'PNG 文件截断：{path}')
        size = struct.unpack('>I', data[cursor:cursor+4])[0]
        end = cursor + size + 12
        if end > len(data):
            raise ValueError(f'PNG 区块截断：{path}')
        kind, content = data[cursor+4:cursor+8], data[cursor+8:cursor+8+size]
        expected_crc = struct.unpack('>I', data[cursor+8+size:end])[0]
        if zlib.crc32(kind + content) & 0xffffffff != expected_crc:
            raise ValueError(f'PNG CRC 错误：{path}')
        if kind == b'IHDR':
            if header is not None or len(content) != 13:
                raise ValueError(f'PNG IHDR 错误：{path}')
            width, height, depth, color, _, _, _ = struct.unpack('>IIBBBBB', content)
            header = {'width': width, 'height': height, 'has_alpha_channel': color in (4, 6), 'bit_depth': depth}
        if kind == b'tRNS':
            transparency = True
        if kind == b'IDAT':
            image_data = True
        if kind == b'IEND':
            ended = True
            break
        cursor = end
    if not header or not ended or not image_data or not header['width'] or not header['height']:
        raise ValueError(f'PNG 结构不完整：{path}')
    return {**header, 'has_transparency_metadata': transparency, 'sha256': hashlib.sha256(data).hexdigest()}

def build(manifest_path, output_dir):
    manifest_path, output_dir = Path(manifest_path).resolve(), Path(output_dir).resolve()
    data = json.loads(manifest_path.read_text())
    if data.get('schema_version') != 1 or not isinstance(data.get('items'), list):
        raise ValueError('manifest 必须包含 schema_version=1 和 items 数组')
    ids, items, cards = set(), [], []
    for item in data['items']:
        identifier = item.get('id', '')
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,99}', identifier) or identifier in ids:
            raise ValueError(f'图片 ID 缺失、重复或格式错误：{identifier}')
        ids.add(identifier)
        if item.get('kind') not in KINDS or not item.get('title') or not item.get('content_id'):
            raise ValueError(f'图片缺少 kind、title 或 content_id：{identifier}')
        review = item.get('review_status', 'unreviewed')
        if review not in REVIEW:
            raise ValueError(f'未知视觉检查状态：{review}')
        path = Path(item['png'])
        if not path.is_absolute(): path = manifest_path.parent / path
        path = path.resolve()
        info = png_info(path)
        expected = item.get('expected_size')
        if expected and [info['width'], info['height']] != expected:
            raise ValueError(f'PNG 尺寸不符：{identifier} 实际 {[info["width"],info["height"]]}，预期 {expected}')
        warnings = []
        css_width = item.get('css_width_px')
        if css_width and info['width'] / css_width < 2:
            warnings.append('导出倍率不足 2 倍')
        if info['has_alpha_channel'] or info['has_transparency_metadata']:
            warnings.append('含透明度信息，需要核对白底效果')
        if item.get('source_width_px') and item['source_width_px'] < info['width']:
            warnings.append(f'原位图宽 {item["source_width_px"]}px，导出不会增加原图细节')
        items.append({**item, **info, 'source_file': str(path), 'review_status': review, 'warnings': warnings})
    # Validate the entire batch before writing or replacing the board.
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / 'assets').mkdir(exist_ok=True)
    esc = html.escape
    for item in items:
        relative = f'assets/{item["id"]}.png'
        dst = output_dir / relative
        if Path(item['source_file']) != dst.resolve(): shutil.copy2(item['source_file'], dst)
        item['board_png'] = relative
        source = item.get('source_url', '')
        source_link = f'<a href="{esc(source,quote=True)}">原文</a>' if source.startswith(('https://','http://')) else ''
        notes = '；'.join([item.get('review_notes',''), *item['warnings']]).strip('；')
        cards.append(f'<section class="card"><h2>{esc(item["title"])}</h2>'
                     f'<p class="meta">{item["width"]} × {item["height"]} · {REVIEW[item["review_status"]]} {source_link}</p>'
                     f'<a href="{relative}"><img src="{relative}" alt="{esc(item["title"],quote=True)}"></a>'
                     f'<p class="note">{esc(notes)}</p></section>')
    title = str(data.get('title', '分发图表预览'))
    empty = '<p>本批次没有图表素材。</p>' if not items else ''
    document = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + \
        f'<title>{esc(title)}</title><style>body{{margin:0;background:#EFF8F4;color:#223939;font:14px -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif}}' + \
        'header{max-width:864px;margin:auto;padding:24px 20px 4px}h1{font-size:24px}main{max-width:864px;margin:auto;padding:16px 20px 24px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:start}' + \
        '.card{background:white;padding:12px;border:1px solid #D0E1D8}.card h2{font-size:16px;margin:0 0 6px}.meta,.note{font-size:12px;color:#607874;line-height:1.7;margin:6px 0}img{display:block;width:100%;height:auto}a{color:#2F7E6F}@media(max-width:680px){main{grid-template-columns:1fr}}</style>' + \
        f'<header><h1>{esc(title)}</h1><p>按接近手机正文的宽度查看。点击图片可打开高清原图。</p>{empty}</header><main>' + ''.join(cards) + '</main></html>'
    (output_dir / 'index.html').write_text(document)
    report = {'schema_version': 1, 'batch_id': data.get('batch_id'), 'item_count': len(items),
              'structure_check': 'passed', 'visual_review_complete': all(i['review_status'] in ('pass','source_limited') for i in items),
              'items': items}
    (output_dir / 'review-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    return report

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args()
    try:
        result = build(args.manifest, args.output_dir)
        print(json.dumps({'index': str(args.output_dir.resolve()/'index.html'), 'items': result['item_count'],
                          'visual_review_complete': result['visual_review_complete']}, ensure_ascii=False))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, str(error) + '\n')
