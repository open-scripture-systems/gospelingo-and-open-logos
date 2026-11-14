"""Build a static website in site/ from the built pages, ready for GitHub Pages or any static host.

Each tool gets its own folder with an index.html, and links between pages become relative. The school and
ministry design studies of the wheel stay out of the public site (they are for private conversations only).
Run after build_pages.py and build_variants.py.
"""
import gzip, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'frontends')
SITE = os.path.join(ROOT, 'site')
PAGES = {  # artifact id -> (source file, site folder)
    'DZQMQSyLy6Uje84AqijuJT': ('home/index.html', ''),
    'XTrBBYGzKywuQwd5xshDU4': ('study/dist/index.html', 'word-study'),
    'N7yjH4Rbx35e9ZV1sufgv2': ('hstudy/dist/index.html', 'hebrew'),
    'XR9MCnaRK3GbQa27DxU6c5': ('wheel/dist/index.html', 'wheel'),
    '3FA5TqMvivFDkB7iEaAiFD': ('passage/dist/index.html', 'companion'),
    'Sa7v75WN1EfVS7wZkeCEVp': ('guide/dist/index.html', 'workbench'),
    'SUmSbQ8Egvny9JbwyHwNck': ('highlight/dist/index.html', 'lens'),
    'XeddsR4NtNhiVW4j2Xvbww': ('browser/dist/index.html', 'finder'),
    'B9YXty85PkdBk2zwY6mVeT': ('factbook/dist/index.html', 'factbook'),
    'compare': ('compare/template.html', 'compare'),  # site only; one data file per chapter
    'reader': ('reader/template.html', 'reader'),  # site only; loads a small data file per chapter
}
HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n'
        '<style>html,body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')


# Acts2 Network design system tokens (member-built reference in the hub, docs/research/acts2-network-2026-10-21).
# Personal and small-group tools may use the tokens and type, without the wordmark unless the network approves.
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" media="print" onload="this.media=\'all\'" href="https://fonts.googleapis.com/css2?'
         'family=Archivo:wght@400;500;600;650;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&'
         'family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&display=swap">\n')
ICON = ("<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
        "%3Ccircle cx='16' cy='16' r='12' fill='none' stroke='%230069a8' stroke-width='6'/%3E%3C/svg%3E\">\n")
ACTS2 = """
<style>
:root {
  --paper: #f3f1f1; --sheet: #ffffff; --ink: #1c1917; --ink-2: #473c39; --rule: rgba(71, 60, 57, 0.18); --focus: #0069a8;
  --accent: #0069a8; --bar: #0069a8; --person: #0069a8; --place: #047857; --other: #a35f00;
  --s1: #0069a8; --s2: #009966; --s3: #d48c00; --s4: #1d1816; --s5: #7a4f9e; --s6: #c2410c; --s7: #0e7490; --s8: #65a30d; --s9: #9f1239; --s0: #a89e93;
  --l1: #b45309; --l2: #0069a8; --l3: #047857; --l4: #9f1239; --l5: #4d7c0f; --l6: #6d28d9;
  --rare: #9f1239; --rep: #047857; --var: #a35f00; --c1: #0069a8; --c2: #a35f00; --c3: #047857; --c4: #9f1239;
  --ot: #8a4b00; --nt: #0069a8; --note: #047857; --name: #9f1239;
  --body: "Archivo", "Inter", system-ui, -apple-system, "Segoe UI", sans-serif; --display: "Archivo", system-ui, sans-serif;
  --a2-ui: "Inter", system-ui, sans-serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --paper: #1d1816; --sheet: #241f1d; --ink: #e7e5e4; --ink-2: #d8d2d0; --rule: rgba(255, 255, 255, 0.14); --focus: #ffb800;
  --accent: #6cb6ea; --bar: #6cb6ea; --person: #6cb6ea; --place: #34c38f; --other: #ffb800;
  --s1: #6cb6ea; --s2: #34c38f; --s3: #ffb800; --s4: #d8d2d0; --s5: #c4a3e6; --s6: #f08a5d; --s7: #5fd3e6; --s8: #a3d65c; --s9: #f27a9a; --s0: #78716c;
  --l1: #ffb800; --l2: #6cb6ea; --l3: #34c38f; --l4: #f27a9a; --l5: #a3d65c; --l6: #c4a3e6;
  --rare: #f27a9a; --rep: #34c38f; --var: #ffb800; --c1: #6cb6ea; --c2: #ffb800; --c3: #34c38f; --c4: #f27a9a;
  --ot: #ffb800; --nt: #6cb6ea; --note: #34c38f; --name: #f27a9a; color-scheme: dark; } }
body { font-family: var(--body); }
h1, h2 { font-family: var(--display) !important; font-weight: 650 !important; letter-spacing: -0.01em; }
h1 { font-size: clamp(30px, 5vw, 46px) !important; line-height: 1.05 !important; }
.panel, .box, .text, .words, .card, .cond { border-radius: 24px !important; }
.label, .eyebrow, th { font-family: var(--a2-ui) !important; }
.a2bar { display: flex; flex-wrap: wrap; gap: 4px 16px; align-items: center; justify-content: space-between; max-width: 1180px; margin: 12px auto 0;
  padding-block: 10px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); font: 500 14px var(--a2-ui); }
.a2bar a { color: var(--ink); text-decoration: none; font-weight: 600; }
.a2bar a:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
.a2bar span { color: var(--ink-2); }
.a2foot { max-width: 1180px; margin: 0 auto 32px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
  font: 13px/1.5 var(--a2-ui); color: var(--ink-2); }
.owsload { max-width: 1180px; margin: 8px auto 0; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); font: 14px/1.5 var(--a2-ui); color: var(--ink-2); }
.owsload a { color: inherit; }
</style>
"""
TEXT_BUTTON = '<button type="button" class="owsbig-btn" aria-pressed="false">Larger text</button>'
BAR = ('<nav class="a2bar" aria-label="Site"><a href="{home}">Open Word Study</a><span>Free Bible study tools from open data</span>'
       + TEXT_BUTTON + '</nav>\n')
HOME_BAR = '<div class="a2bar a2bar-home">' + TEXT_BUTTON + '</div>\n'

# Larger text: one button at the top right of every page, for readers who find small print hard. The choice is kept
# in localStorage on this device only; ?text=large opens a page in the mode without storing it (a link to share).
# Text under 14px is raised to 14px in both modes (SVG chart labels included), so the mode is a boost, not a repair.
TEXT_EARLY = ("<script>try{if(/[?&]text=large\\b/.test(location.search)||localStorage.getItem('ows-text')==='large')"
              "document.documentElement.classList.add('owsbig')}catch(e){}</script>\n")
TEXT_CSS = """<style>
.owsbig-btn { margin-left: auto; font: 600 15px var(--a2-ui, system-ui, sans-serif); color: var(--ink, #1c1917); background: var(--sheet, #fff);
  border: 2px solid currentColor; border-radius: 999px; padding: 8px 16px; min-height: 44px; cursor: pointer; }
.owsbig-btn:hover { background: var(--paper, #f3f1f1); }
.owsbig-btn:focus-visible { outline: 3px solid var(--focus, #0069a8); outline-offset: 2px; }
.owsbig-btn[aria-pressed="true"] { background: var(--ink, #1c1917); color: var(--sheet, #fff); }
.a2bar-home { justify-content: flex-end; }
html.owsbig body { zoom: 1.25; }
html.owsbig { --ink-2: var(--ink); --muted: var(--fg, var(--ink)); }
html.owsbig .owsbig-btn { zoom: 0.8; font-size: 19px; min-height: 55px; }
html.owsbig :is(p, li, td, dd, blockquote) { line-height: 1.7; }
html.owsbig a { text-decoration-thickness: 2px; text-underline-offset: 3px; }
html.owsbig :is(button, select, input, [role="button"], [role="tab"], [role="option"]) { min-height: 44px; }
html.owsbig :is([lang="grc"], [lang="el"], [lang="he"], [lang="hbo"], .gk, .grk, .greek, .heb, .hebrew, .orig) { font-size: 112%; }
</style>
"""
TEXT_JS = """<script>
(function () {
  var root = document.documentElement, KEY = 'ows-text', MIN = 14;
  function floor(el) {
    for (var n = el.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.textContent.trim()) {
      var z = parseFloat(getComputedStyle(el).fontSize);
      if (z && z < MIN) el.style.fontSize = MIN + 'px';
      return;
    }
  }
  function sweep(top) {
    if (top.nodeType === 3) top = top.parentNode;
    if (!top || top.nodeType !== 1) return;
    if (top.closest('details:not([open])') && top.tagName !== 'DETAILS') return;
    floor(top);
    var all = top.getElementsByTagName('*');
    for (var i = 0; i < all.length; i++) {
      var el = all[i];
      if (el.tagName === 'DETAILS' && !el.open) {  // closed: only its summary is drawn; the rest is swept when it opens
        var sum = el.querySelector('summary');
        if (sum) { floor(sum); [].forEach.call(sum.getElementsByTagName('*'), floor); }
        i += el.getElementsByTagName('*').length;
        continue;
      }
      floor(el);
    }
  }
  var pending = [];
  function later(nodes) {
    if (!pending.length) requestAnimationFrame(function () { var p = pending; pending = []; p.forEach(sweep); });
    pending.push.apply(pending, nodes);
  }
  sweep(document.body);
  document.addEventListener('toggle', function (e) { if (e.target.open) later([e.target]); }, true);
  new MutationObserver(function (ms) { ms.forEach(function (m) { later([].slice.call(m.addedNodes)); }); })
    .observe(document.body, { childList: true, subtree: true });
  function show() {
    var on = root.classList.contains('owsbig');
    document.querySelectorAll('.owsbig-btn').forEach(function (b) {
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? 'Normal text' : 'Larger text';
    });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.owsbig-btn');
    if (!b) return;
    var on = root.classList.toggle('owsbig');
    try { localStorage.setItem(KEY, on ? 'large' : 'normal'); } catch (err) {}
    show();
  });
  show();
})();
</script>
"""
FOOT = '<footer><p class="a2foot">Built from open data; see <a href="{home}sources/">sources and licences</a>.</p></footer>\n'


def landmark(body):
    """Mark each page's content as the main landmark so screen-reader users can jump straight to it."""
    return body.replace('<div class="wrap">', '<div class="wrap" role="main">', 1)


SITE_URL = 'https://vadneyk.github.io/open-word-study-site/'
DESCRIBE = {  # folder -> what the page says when the link is shared
    '': 'Free Bible word study tools for Greek and Hebrew, built only from open data. No account, no cost.',
    'word-study': 'Any Greek New Testament word: where it appears, its forms, and how open English translations render it.',
    'hebrew': 'Any Hebrew Old Testament word: where it appears, its forms, and how open English renderings carry it.',
    'wheel': 'One Greek or Hebrew word, every occurrence, one ring per open English translation.',
    'companion': 'Read any chapter of the Bible with cross references and, in the New Testament, notes on hard phrases, people and places.',
    'workbench': 'Any New Testament chapter word by word: rare words, repeated words, and where Greek editions differ.',
    'lens': 'Color the commands, the participles, or one word through any chapter of the Bible to see its shape, in Greek or Hebrew.',
    'finder': 'Find New Testament verses that meet several conditions: words, people, places and grammar.',
    'reader': 'Read the Bible in English with the Greek or Hebrew word under each English word. No Greek or Hebrew needed.',
    'compare': 'See how three open English translations say the same New Testament verse, and trace differences back to the Greek.',
    'factbook': 'The people, places and things the New Testament names, with every mention.',
    'sources': 'Every dataset behind Open Word Study, with its licence and how it was changed.',
}
ERROR = """<script>
addEventListener('error', function (e) {
  if (!e.filename || e.filename.split('#')[0] !== location.href.split('#')[0]) return;
  window.owsFailed = true;
  var s = document.getElementById('ows-load');
  if (s) s.innerHTML = 'Something went wrong starting this tool. <a href="">Reload the page</a>, or try a newer browser.';
});
</script>
"""
FAILSAFE = "<script>if(!window.owsFailed){var l=document.getElementById('ows-load');if(l)l.hidden=true}</script>\n"


def meta(folder, title):
    d = DESCRIBE[folder]
    url = SITE_URL + (folder + '/' if folder else '')
    return (f'<meta name="description" content="{d}">\n<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{d}">\n<meta property="og:type" content="website">\n'
            f'<meta property="og:url" content="{url}">\n<meta name="twitter:card" content="summary">\n')


SPLIT = ('word-study', 'hebrew')


def split_lexicon(s, folder):
    """Keep a small search index in the page and move each word's details to data/<first three characters>.json."""
    head, rest = s.split('const DATA = ', 1)
    raw, tail = rest.split(';\nconst B = DATA.books', 1)
    data = json.loads(raw)
    lemmas = data.pop('lemmas')
    count = lambda e: len(e[2].split('.')) if isinstance(e[2], str) else len(e[2])
    data['idx'] = {k: [e[0], e[1], count(e)] for k, e in lemmas.items()}
    buckets = {}
    for k, e in lemmas.items():
        buckets.setdefault(k[:3], {})[k] = e
    out = os.path.join(SITE, folder, 'data')
    os.makedirs(out, exist_ok=True)
    for b, entries in buckets.items():
        with open(os.path.join(out, b + '.json'), 'w', encoding='utf8') as f:
            json.dump(entries, f, ensure_ascii=False, separators=(',', ':'))
    index = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return head + 'const DATA = ' + index + ';\nconst B = DATA.books' + tail


def split_finder(s):
    """Keep words, names and their counts in the page; move the verses to one file per book, loaded in the background."""
    head, rest = s.split('const D = ', 1)
    raw, tail = rest.split(';\nconst NAMES', 1)
    data = json.loads(raw)
    verses = data.pop('verses')
    lc, ec = [0] * len(data['lemmas']), [0] * len(data['ents'])
    by_book = {}
    for v in verses:
        for i in range(0, len(v[2]), 3):
            lc[v[2][i]] += 1
            if v[2][i + 2] >= 0:
                ec[v[2][i + 2]] += 1
        by_book.setdefault(v[0] // 1000000, []).append(v)
    data['lc'], data['ec'] = lc, ec
    out = os.path.join(SITE, 'finder', 'data')
    os.makedirs(out, exist_ok=True)
    for i, book in enumerate(data['books']):
        with open(os.path.join(out, book + '.json'), 'w', encoding='utf8') as f:
            json.dump(by_book.get(i, []), f, ensure_ascii=False, separators=(',', ':'))
    core = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return head + 'const D = ' + core + ';\nconst NAMES' + tail


def rel(from_dir, to_dir):
    up = '../' if from_dir else './'
    return up + (to_dir + '/' if to_dir else '')


def main():
    if os.path.exists(SITE):
        shutil.rmtree(SITE)
    os.makedirs(SITE)
    for aid, (src, folder) in PAGES.items():
        s = open(os.path.join(F, src), encoding='utf8').read()
        for other, (_, ofolder) in PAGES.items():
            s = s.replace('https://claude.ai/artifact/' + other, rel(folder, ofolder))
        s = s.replace(' target="_blank" rel="noopener"', '') if folder == '' else s
        assert 'claude.ai/artifact' not in s, (src, re.findall(r'claude\.ai/artifact/\w+', s)[:3])
        if folder in SPLIT:
            s = split_lexicon(s, folder)
        if folder == 'finder':
            s = split_finder(s)
        home = rel(folder, '')
        s = s.replace('<script>document.documentElement.lang = "en";</script>\n', '')
        i = s.index('<div class="wrap">')
        head = re.sub(r'<link\b[^>]*fonts\.googleapis\.com[^>]*>\n?', '', s[:i])
        head = re.sub(r'<meta name="claude:viewport-fit-sides"[^>]*>\n?', '', head)
        title = re.search(r'<title>(.*?)</title>', head).group(1)
        size = len(gzip.compress(s.encode()))
        weight = f' About {size / 1e6:.1f} MB to download the first time.' if size > 300000 else ''
        loading = (f'<p class="owsload" id="ows-load" role="status">Loading the data for this tool.{weight}</p>\n'
                   '<noscript><p class="owsload">This tool needs JavaScript turned on.</p></noscript>\n')
        # Styles go before any content so the page never flashes the wrong colors while the data downloads
        s = (HEAD + TEXT_EARLY + meta(folder, title) + ICON + FONTS + head + ACTS2 + TEXT_CSS +
             (ERROR + BAR.format(home=home) + loading if folder else HOME_BAR) +
             landmark(s[i:]) + FOOT.format(home=home) + (FAILSAFE if folder else '') + TEXT_JS + '\n</html>\n')
        out = os.path.join(SITE, folder, 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf8').write(s)
        print('%-12s %8d bytes' % (folder or '(home)', len(s.encode())))
    shutil.copytree(os.path.join(F, 'reader', 'data'), os.path.join(SITE, 'reader', 'data'))
    shutil.copytree(os.path.join(F, 'compare', 'data'), os.path.join(SITE, 'compare', 'data'))
    shutil.copytree(os.path.join(F, 'highlight', 'data'), os.path.join(SITE, 'lens', 'data'))
    shutil.copytree(os.path.join(F, 'guide', 'data'), os.path.join(SITE, 'workbench', 'data'))
    shutil.copytree(os.path.join(F, 'passage', 'data'), os.path.join(SITE, 'companion', 'data'))
    shutil.copy(os.path.join(F, 'vendor', 'jsdiff', 'diff.min.js'), os.path.join(SITE, 'compare', 'diff.min.js'))
    # The sources page is plain HTML with no data, built with the same head and footer
    s = open(os.path.join(F, 'home', 'sources.html'), encoding='utf8').read()
    i = s.index('<div class="wrap">')
    title = re.search(r'<title>(.*?)</title>', s).group(1)
    s = (HEAD + TEXT_EARLY + meta('sources', title) + ICON + FONTS + s[:i] + ACTS2 + TEXT_CSS + BAR.format(home='../') + landmark(s[i:]) +
         FOOT.format(home='../') + TEXT_JS + '\n</html>\n')
    os.makedirs(os.path.join(SITE, 'sources'), exist_ok=True)
    open(os.path.join(SITE, 'sources', 'index.html'), 'w', encoding='utf8').write(s)
    open(os.path.join(SITE, '.nojekyll'), 'w').close()
    shutil.copy(os.path.join(ROOT, 'NOTICE.md'), os.path.join(SITE, 'NOTICE.md'))


if __name__ == '__main__':
    main()
