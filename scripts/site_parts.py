"""Parts of the public site shared by the full build (build_site.py) and the overlay on the live site (site_overlay.py).

- the Study Workspace as a folder of the site (workspace/), with the same navigation as the single tools
- the feedback button that every page carries
- the list of permanent links (links.json): a path listed there is never removed; if it moves, the old path redirects
"""
import json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'frontends')
WS = os.path.join(F, 'workspace')
WS_CODE = ['app.css', 'app.js', 'panels.js', 'wordstudy.js', 'resources.js', 'search.js']
# folder, English name, Japanese name (the Japanese names are the ones in frontends/i18n/ja.json)
TOOLS = [
    ['reader', 'Interlinear Reader', '行間対訳リーダー'], ['compare', 'Compare Translations', '翻訳の比較'],
    ['word-study', 'Word Study', '語句研究'], ['hebrew', 'Hebrew Word Study', 'ヘブライ語の語句研究'],
    ['wheel', 'Word Wheel', 'ワードホイール（訳語の輪）'], ['workbench', 'Passage Workbench', '本文ワークベンチ'],
    ['companion', 'Passage Companion', '聖書箇所コンパニオン'], ['lens', 'Grammar Lens', '文法レンズ'],
    ['finder', 'Verse Finder', '節の検索'], ['factbook', 'Factbook', '人名・地名事典'],
    ['sources', 'Sources and licences', '出典とライセンス'],
]
WS_LINK = '<a class="a2ws" href="{home}workspace/">Study Workspace</a>'
WS_LINK_CSS = '<style>.a2bar .a2ws { font-weight: 600; text-decoration: underline; text-underline-offset: 3px; }</style>\n'


def links():
    with open(os.path.join(ROOT, 'links.json'), encoding='utf8') as f:
        return json.load(f)


def feedback_config():
    with open(os.path.join(F, 'feedback.json'), encoding='utf8') as f:
        return json.load(f)


FEEDBACK = """<!-- ows-feedback -->
<style>
.owsfb-btn { position: fixed; z-index: 50; right: max(12px, env(safe-area-inset-right, 0px)); bottom: calc(12px + env(safe-area-inset-bottom, 0px));
  font: 600 14px system-ui, -apple-system, "Hiragino Sans", "Yu Gothic", sans-serif; color: #fff; background: #1c1917; border: 2px solid #fff;
  border-radius: 999px; padding: 8px 14px; min-height: 40px; cursor: pointer; box-shadow: 0 2px 10px rgba(0,0,0,.25); }
.owsfb-btn:focus-visible, .owsfb button:focus-visible, .owsfb textarea:focus-visible, .owsfb input:focus-visible { outline: 3px solid #ffb800; outline-offset: 2px; }
.owsfb { position: fixed; z-index: 51; right: max(12px, env(safe-area-inset-right, 0px)); bottom: calc(12px + env(safe-area-inset-bottom, 0px));
  width: min(380px, calc(100vw - 24px)); max-height: calc(100vh - 24px); overflow: auto; box-sizing: border-box; padding: 16px;
  font: 15px/1.6 system-ui, -apple-system, "Hiragino Sans", "Yu Gothic", sans-serif; color: #1c1917; background: #fff; border: 1px solid #a8a29e;
  border-radius: 14px; box-shadow: 0 8px 30px rgba(0,0,0,.3); }
.owsfb h2 { font: 650 17px/1.3 system-ui, -apple-system, "Hiragino Sans", sans-serif !important; margin: 0 0 6px; letter-spacing: 0; }
.owsfb p { margin: 0 0 10px; font-size: 14px; color: #44403c; }
.owsfb label { display: block; font-size: 14px; font-weight: 600; margin: 8px 0 4px; }
.owsfb textarea, .owsfb input { width: 100%; box-sizing: border-box; font: inherit; color: inherit; background: #fff; border: 1px solid #78716c; border-radius: 8px; padding: 8px; }
.owsfb textarea { min-height: 110px; resize: vertical; }
.owsfb .row { display: flex; gap: 8px; justify-content: flex-end; margin-top: 12px; }
.owsfb button { font: 600 15px system-ui, sans-serif; min-height: 44px; padding: 8px 16px; border-radius: 999px; border: 2px solid #1c1917; background: #fff; color: #1c1917; cursor: pointer; }
.owsfb button.send { background: #1c1917; color: #fff; }
.owsfb .msg { font-weight: 600; color: #1c1917; }
@media (prefers-color-scheme: dark) {
  .owsfb { color: #e7e5e4; background: #292524; border-color: #57534e; } .owsfb p { color: #d6d3d1; } .owsfb .msg { color: #e7e5e4; }
  .owsfb textarea, .owsfb input { background: #1c1917; border-color: #a8a29e; }
  .owsfb button { background: #292524; color: #e7e5e4; border-color: #e7e5e4; } .owsfb button.send { background: #e7e5e4; color: #1c1917; }
}
</style>
<script>
(function () {
  var CFG = __CONFIG__, root = document.documentElement;
  var S = {
    btn: ['Feedback', 'ご意見'], title: ['Tell us what you think', 'ご意見をお聞かせください'],
    lead: ['What helped, what did not, what is missing? A mistake in the data is useful too.', '役に立った点、使いにくい点、足りないもの。データの誤りの指摘も助かります。'],
    msg: ['Your note', 'ご意見'], contact: ['Email, only if you would like a reply (optional)', 'メールアドレス（返信が必要な場合のみ・任意）'],
    priv: ['Sent with your note: the name of this page and its language. Nothing else. No account, no cookies, no tracking. Your words are read privately and are not published.',
           'ご意見と一緒に送られるのは、このページの名前と表示言語だけです。アカウントもクッキーも追跡もありません。いただいた文面は非公開で読み、公開しません。'],
    send: ['Send', '送信'], close: ['Close', '閉じる'], empty: ['Please write a few words first.', '先にひとことお書きください。'],
    ok: ['Sent. Thank you.', '送信しました。ありがとうございます。'],
    fail: ['Could not send. Your note is still here; please check your connection and try again.', '送信できませんでした。文面は残っています。接続を確認して、もう一度お試しください。'],
    preview: ['Preview only: the form is not connected yet, so nothing was sent.', 'プレビューです。フォームがまだつながっていないため、送信されていません。']
  };
  function ja() { return window.WS && WS.state ? WS.state.lang !== 'en' : root.classList.contains('owsja'); }
  function s(k) { return S[k][ja() ? 1 : 0]; }
  var btn = document.createElement('button');
  btn.type = 'button'; btn.className = 'owsfb-btn'; btn.setAttribute('aria-haspopup', 'dialog');
  function label() { btn.textContent = s('btn'); }
  label(); setTimeout(label, 3000);
  document.body.appendChild(btn);
  var box = null;
  function close() { if (box) { box.remove(); box = null; btn.hidden = false; btn.focus(); } }
  function esc(x) { return x.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  btn.addEventListener('click', function () {
    label();
    box = document.createElement('div');
    box.className = 'owsfb'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-labelledby', 'owsfb-t'); box.lang = ja() ? 'ja' : 'en';
    box.innerHTML = '<h2 id="owsfb-t">' + esc(s('title')) + '</h2><p>' + esc(s('lead')) + '</p>' +
      '<label for="owsfb-m">' + esc(s('msg')) + '</label><textarea id="owsfb-m" maxlength="4000"></textarea>' +
      '<label for="owsfb-c">' + esc(s('contact')) + '</label><input id="owsfb-c" type="email" autocomplete="off" maxlength="200">' +
      '<p style="margin-top:10px">' + esc(s('priv')) + '</p><p class="msg" role="status" aria-live="polite"></p>' +
      '<div class="row"><button type="button" class="x">' + esc(s('close')) + '</button><button type="button" class="send">' + esc(s('send')) + '</button></div>';
    document.body.appendChild(box); btn.hidden = true;
    var m = box.querySelector('#owsfb-m'), c = box.querySelector('#owsfb-c'), out = box.querySelector('.msg');
    m.focus();
    box.querySelector('.x').addEventListener('click', close);
    box.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    box.querySelector('.send').addEventListener('click', function () {
      var text = m.value.trim();
      if (!text) { out.textContent = s('empty'); m.focus(); return; }
      if (!CFG.endpoint) { out.textContent = s('preview'); return; }
      var body = new URLSearchParams(), f = CFG.fields;
      body.set(f.message, text); body.set(f.page, CFG.page); body.set(f.lang, ja() ? 'ja' : 'en');
      if (c.value.trim()) body.set(f.contact, c.value.trim());
      // no-cors: the browser sends the note and tells the page nothing back, so "Sent" means the request left without a network error
      fetch(CFG.endpoint, { method: 'POST', mode: 'no-cors', body: body, credentials: 'omit', referrerPolicy: 'no-referrer' }).then(function () {
        out.textContent = s('ok'); m.value = ''; c.value = ''; box.querySelector('.send').hidden = true;
      }, function () { out.textContent = s('fail'); });
    });
  });
})();
</script>
"""


def feedback(page_name, preview=False):
    """The feedback button for one page. Nothing is emitted while no form is connected, unless this is a preview build."""
    cfg = feedback_config()
    if not cfg['endpoint'] and not preview:
        return ''
    conf = {'endpoint': cfg['endpoint'], 'fields': cfg['fields'], 'page': page_name}
    return FEEDBACK.replace('__CONFIG__', json.dumps(conf, ensure_ascii=False).replace('</', '<\\/'))


WS_LANG = ("<script>window.WS_SITE = {home: '../', tools: __TOOLS__};\n"
           "// One language choice for the whole site: ?lang= wins, then the choice made on any page (ows-lang), then Japanese.\n"
           "(function () { try { var m = /[?&]lang=(ja|en)\\b/.exec(location.search), o = localStorage.getItem('ows-lang'), w = localStorage.getItem('ws.lang');\n"
           "  if (m) { window.WS_LANG_FORCE = m[1]; localStorage.setItem('ows-lang', m[1]); }\n"
           "  else if (o && !(o === 'ja' && w === '\"both\"')) window.WS_LANG_FORCE = o;\n"
           "  window.WS_LANG = 'ja'; } catch (e) {} })();</script>\n")
WS_DESCRIBE = ('A free study workspace for the New Testament: Japanese (Kougo-yaku, Bungo-yaku), Greek with grammar, English, '
               'a lexicon and word study, side by side in tiles you can drag.')


def build_workspace(site, draft, preview=False):
    """Write site/workspace/ from frontends/workspace and its built data.

    Left out of every public build: the commentary texts (their printing is not traced yet, see SOURCES.md).
    The Japanese to Greek alignment is machine work: it goes in only with draft=True, and the page then starts with
    the "draft, unverified" banner and the review counts showing.
    """
    data = os.path.join(WS, 'data')
    with open(os.path.join(data, 'manifest.json'), encoding='utf8') as f:
        m = json.load(f)
    has = bool(m['alignment'].get('present'))
    if draft:
        assert has, 'the workspace data has no draft alignment: run scripts/build_workspace.py --review-sheet --draft-alignment'
    else:
        assert not has, 'the workspace data holds the draft alignment: run scripts/build_workspace.py (no flag) before a plain build'
    out = os.path.join(site, 'workspace')
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(os.path.join(out, 'vendor'))
    for f in WS_CODE:
        shutil.copy(os.path.join(WS, f), os.path.join(out, f))
    shutil.copytree(os.path.join(WS, 'vendor', 'dockview'), os.path.join(out, 'vendor', 'dockview'))
    shutil.copytree(data, os.path.join(out, 'data'), ignore=lambda d, names: ['c'] if os.path.samefile(d, data) else [])
    left = {v['source'] for v in m['commentaries'].values()}
    m['commentaries'] = {}
    m['sources'] = [s for s in m['sources'] if s['id'] not in left]
    m['alignment'] = {'status': 'unverified', 'present': draft, 'default': 'on' if draft else 'off'}
    with open(os.path.join(out, 'data', 'manifest.json'), 'w', encoding='utf8') as f:
        json.dump(m, f, ensure_ascii=False, separators=(',', ':'))
    page = open(os.path.join(WS, 'index.html'), encoding='utf8').read()

    def rep(a, b):
        nonlocal page
        assert page.count(a) == 1, a
        page = page.replace(a, b)
    rep('<title>Study Workspace (local draft)</title>',
        '<title>聖書スタディ・ワークスペース（試作） | Open Word Study</title>\n<meta name="description" content="%s">' % WS_DESCRIBE)
    rep('Open Word Study <span>workspace</span>', '<a href="../">Open Word Study</a> <span>ワークスペース（試作）</span>')
    rep('<script src="app.js"></script>', WS_LANG.replace('__TOOLS__', json.dumps(TOOLS, ensure_ascii=False)) + '<script src="app.js"></script>')
    rep('</body>', feedback('workspace', preview) + '</body>')
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(page)
    blob = page + ''.join(open(os.path.join(out, f), encoding='utf8').read() for f in WS_CODE)
    assert 'claude.ai' not in blob
    for root_, _, files in os.walk(os.path.join(out, 'data')):
        assert os.sep + 'c' + os.sep not in root_ + os.sep, root_
    n = sum(len(fs) for _, _, fs in os.walk(out))
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
    print('workspace    %8d files, %.1f MB, draft alignment %s, commentaries left out' % (n, size / 1e6, 'IN (labelled)' if draft else 'out'))


def check_permanent(site):
    """Every permanent path must exist in the built site. Returns the missing ones."""
    missing = []
    for p in links()['permanent']:
        path = p.split('?')[0].split('#')[0]
        target = os.path.join(site, path, 'index.html') if (path == '' or path.endswith('/')) else os.path.join(site, path)
        if not os.path.exists(target):
            missing.append(p)
    return missing
