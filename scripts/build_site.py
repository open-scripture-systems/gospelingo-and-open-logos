"""Build a static website in site/ from the built pages, ready for GitHub Pages or any static host.

Each tool gets its own folder with an index.html, and links between pages become relative. The school and
ministry design studies of the wheel stay out of the public site (they are for private conversations only).
Run after build_pages.py and build_variants.py.
"""
import os, re, shutil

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
}
HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n'
        '<style>html,body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')


# Acts2 Network design system tokens (member-built reference in the hub, docs/research/acts2-network-2026-10-21).
# Personal and small-group tools may use the tokens and type, without the wordmark unless the network approves.
ACTS2 = """
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;650;700&family=Inter:wght@400;500;600&display=swap">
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
</style>
"""
BAR = '<nav class="a2bar" aria-label="Site"><a href="{home}">Open Word Study</a><span>Free Bible study tools from open data</span></nav>\n'
FOOT = ('<p class="a2foot">Made by a member of Acts 2 Network Berkeley. It is not an official Acts2 Network resource. '
        'Built from open data; see <a href="{home}NOTICE.md">sources and licences</a>.</p>\n')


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
        home = rel(folder, '')
        s = s.replace('<script>document.documentElement.lang = "en";</script>\n', '')
        i = s.index('<div class="wrap">') if '<div class="wrap">' in s else 0
        s = HEAD + s[:i] + (BAR.format(home=home) if folder else '') + s[i:] + FOOT.format(home=home) + ACTS2 + '\n</html>\n'
        out = os.path.join(SITE, folder, 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf8').write(s)
        print('%-12s %8d bytes' % (folder or '(home)', len(s.encode())))
    open(os.path.join(SITE, '.nojekyll'), 'w').close()
    shutil.copy(os.path.join(ROOT, 'NOTICE.md'), os.path.join(SITE, 'NOTICE.md'))


if __name__ == '__main__':
    main()
