"""Romaji over the reading in the Study Workspace (rail, Display): off by default, from WanaKana, built into the site."""
import os, shutil, subprocess, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, 'frontends', 'workspace', 'app.js')

NODE_TEST = r"""
global.window = global; global.wanakana = require(process.argv[1] + '/frontends/workspace/vendor/wanakana/wanakana.min.js');
const src = require('fs').readFileSync(process.argv[1] + '/frontends/workspace/app.js', 'utf8');
const f = new Function('esc', src.slice(src.indexOf('  var RM_K ='), src.indexOf('  function rubyHTML(segs)')) + '; return {rmText, rmPlain, rmGlue};')(x => x);
const show = h => f.rmGlue(h).replace(/<span class="rm" aria-hidden="true">([^<]*)<\/span>/g, '[$1]').replace(/<[^>]+>/g, '');
console.log(JSON.stringify([f.rmText('かみ'), f.rmText('は'), f.rmText('とを'), f.rmText('ことばは、'), f.rmText('一'), show(f.rmPlain('すべてのものは、これによってできた。'))]));
"""


class TestRomaji(unittest.TestCase):
    def test_off_by_default_and_toggled_from_the_rail(self):
        s = open(APP, encoding='utf8').read()
        self.assertIn("store.get('ws.romaji', false)", s)
        self.assertIn('data-romaji="1"', s)
        self.assertIn("romaji: { en: 'Romaji', ja: 'ローマ字' }", s)
        self.assertIn('aria-hidden="true"', s)  # screen readers read the Japanese, not the romaji

    @unittest.skipUnless(shutil.which('node'), 'node not installed')
    def test_readings_become_romaji(self):
        out = subprocess.run(['node', '-e', NODE_TEST, ROOT], capture_output=True, text=True, check=True).stdout
        import json
        kami, wa, too, kotoba, kanji, plain = json.loads(out)
        self.assertEqual(kami, 'kami')
        self.assertEqual(wa, 'wa')          # a lone は is the particle
        self.assertEqual(too, 'to o')       # を is o
        self.assertEqual(kotoba, 'kotoba wa')
        self.assertEqual(kanji, '')         # kanji without a reading in the source get no romaji
        self.assertEqual(plain, '[subetenomono wa]すべてのものは、[koreniyottedekita]これによってできた。')  # 。 stays in its box

    def test_built_workspace_carries_wanakana(self):
        site = os.path.join(ROOT, 'site', 'workspace')
        if not os.path.exists(os.path.join(site, 'index.html')):
            self.skipTest('no site/ build')
        self.assertTrue(os.path.exists(os.path.join(site, 'vendor', 'wanakana', 'wanakana.min.js')))
        self.assertTrue(os.path.exists(os.path.join(site, 'vendor', 'wanakana', 'LICENSE')))
        self.assertIn('vendor/wanakana/wanakana.min.js', open(os.path.join(site, 'index.html'), encoding='utf8').read())


if __name__ == '__main__':
    unittest.main()
