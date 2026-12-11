import importlib.util
import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

SPEC = importlib.util.spec_from_file_location('dashboard', Path(__file__).parents[1]/'build_visual_dashboard.py')
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

def png(path, width=1200, height=20, alpha=False):
    def chunk(tag, data):
        return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data)&0xffffffff)
    pixel = b'\xff\xff\xff\xff' if alpha else b'\xff\xff\xff'
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR',struct.pack('>IIBBBBB',width,height,8,6 if alpha else 2,0,0,0))
    data += chunk(b'IDAT',zlib.compress((b'\x00'+pixel*width)*height))+chunk(b'IEND',b'')
    path.write_bytes(data)

class DashboardTests(unittest.TestCase):
    def test_portable_board_does_not_approve_unreviewed_png(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);png(root/'source.png')
            m={'schema_version':1,'items':[{'id':'chart-1','content_id':'article-1','kind':'diagram','title':'正常图表','png':'source.png','css_width_px':400}]}
            (root/'manifest.json').write_text(json.dumps(m));report=MOD.build(root/'manifest.json',root/'board')
            self.assertFalse(report['visual_review_complete'])
            self.assertEqual((root/'board/assets/chart-1.png').read_bytes(),(root/'source.png').read_bytes())
            self.assertIn('assets/chart-1.png',(root/'board/index.html').read_text())

    def test_css_size_capture_is_rejected_without_overwriting_board(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);png(root/'small.png',width=400)
            (root/'board').mkdir();(root/'board/index.html').write_text('previous-board')
            m={'schema_version':1,'items':[{'id':'bad','content_id':'a','kind':'table','title':'误用 CSS 像素','png':'small.png','expected_size':[1200,20]}]}
            (root/'manifest.json').write_text(json.dumps(m))
            with self.assertRaises(ValueError):MOD.build(root/'manifest.json',root/'board')
            self.assertEqual((root/'board/index.html').read_text(),'previous-board')

    def test_unsupported_input_or_publication_status_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'fake.png').write_text('<html>Loading</html>')
            with self.assertRaises(ValueError):MOD.png_info(root/'fake.png')
            png(root/'ok.png')
            m={'schema_version':1,'items':[{'id':'bad-status','content_id':'a','kind':'table','title':'图表','png':'ok.png','review_status':'published'}]}
            (root/'manifest.json').write_text(json.dumps(m))
            with self.assertRaises(ValueError):MOD.build(root/'manifest.json',root/'board')

    def test_alpha_and_source_detail_limits_remain_visible(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);png(root/'alpha.png',alpha=True)
            m={'schema_version':1,'items':[{'id':'limited','content_id':'a','kind':'image','title':'源图限制','png':'alpha.png','source_width_px':760}]}
            (root/'manifest.json').write_text(json.dumps(m));report=MOD.build(root/'manifest.json',root/'board')
            self.assertEqual(len(report['items'][0]['warnings']),2)
            self.assertFalse(report['visual_review_complete'])

if __name__=='__main__':unittest.main()
