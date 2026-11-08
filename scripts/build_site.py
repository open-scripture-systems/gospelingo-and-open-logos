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
        s = HEAD + s.replace('<script>document.documentElement.lang = "en";</script>\n', '') + '\n</html>\n'
        out = os.path.join(SITE, folder, 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf8').write(s)
        print('%-12s %8d bytes' % (folder or '(home)', len(s.encode())))
    open(os.path.join(SITE, '.nojekyll'), 'w').close()
    shutil.copy(os.path.join(ROOT, 'NOTICE.md'), os.path.join(SITE, 'NOTICE.md'))


if __name__ == '__main__':
    main()
