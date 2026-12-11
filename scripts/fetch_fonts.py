"""Copy the site's web fonts from Google Fonts into frontends/fonts/, so pages load them from the site and Google never
sees a visit (docs/REDEMPTIVE-DESIGN.md, principle 4). Run again only to change or refresh a family.

    python3 scripts/fetch_fonts.py

The method is the one google-webfonts-helper and Fontsource use: ask the Google Fonts CSS API as a current browser
(woff2, one file per unicode-range subset), save every file it names, and write the same CSS with each url() pointing at
the saved copy. The browser then downloads only the subsets a page uses, exactly as before. Every family here is under
the SIL Open Font License 1.1 (frontends/fonts/README.md), which allows this. Standard library only.
"""
import hashlib, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'frontends', 'fonts')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
SETS = {
    # the interface, the reading text, Strong's numbers and Greek (design/tokens.css): every page
    'fonts.css': 'family=Archivo:wght@400;500;600;650;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500'
                 '&family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&display=swap',
    # the Urdu Bible text and its "clearer letters" face: only where Urdu is on screen
    'urdu.css': 'family=Noto+Nastaliq+Urdu&family=Noto+Naskh+Arabic&display=swap',
}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    os.makedirs(os.path.join(OUT, 'files'), exist_ok=True)
    total = 0
    for name, query in SETS.items():
        css = get('https://fonts.googleapis.com/css2?' + query).decode('utf8')
        def local(m):
            nonlocal total
            url = m.group(1)
            assert url.startswith('https://fonts.gstatic.com/'), url
            data = get(url)
            total += len(data)
            fn = hashlib.sha1(url.encode()).hexdigest()[:16] + os.path.splitext(url)[1]
            with open(os.path.join(OUT, 'files', fn), 'wb') as f:
                f.write(data)
            return 'url(files/%s)' % fn
        css = re.sub(r'url\((https://[^)]+)\)', local, css)
        with open(os.path.join(OUT, name), 'w', encoding='utf8') as f:
            f.write('/* %s: copied from the Google Fonts CSS API by scripts/fetch_fonts.py; SIL Open Font License 1.1 */\n' % name + css)
        print(name, css.count('@font-face'), 'faces')
    print('%.1f MB of font files' % (total / 1e6))


if __name__ == '__main__':
    sys.exit(main())
