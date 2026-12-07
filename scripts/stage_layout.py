"""Run the layout check (nine widths, headless Chrome) on the main pages of a copy of the site, in English and Japanese.

    python3 scripts/stage_layout.py [SITE_URL] [--out DIR]

SITE_URL defaults to staging (https://open-scripture-systems.github.io/staging/). The checker is the layout-check skill
(~/.claude/skills/layout-check/layout-check.mjs, or LAYOUT_CHECK=path). Prints one line per page and language, writes
the full tables and screenshots under DIR, exit code 1 if any page fails.
"""
import os, subprocess, sys

SITE = 'https://open-scripture-systems.github.io/staging/'
CHECKER = os.environ.get('LAYOUT_CHECK') or os.path.expanduser('~/.claude/skills/layout-check/layout-check.mjs')
# the pages people land on; the tool pages share one frame, so each is checked once per language
PAGES = ['', 'workshop/', 'join/', 'updates/', 'sources/', 'lab/', 'lab/translation-benchmark/', 'lab/translation-system/',
         'reader/', 'compare/', 'word-study/', 'hebrew/', 'wheel/', 'workbench/', 'companion/', 'lens/', 'finder/',
         'factbook/', 'workspace/', 'design/', 'gospel-japanese/', 'revival/', 'why/', 'languages/', 'lessons/', 'languages/nagoya/', 'languages/mikawa/', 'learn/', 'learn/check/', 'tract/']


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    site = args[0] if args else SITE
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join('preview', 'layout')
    if not os.path.exists(CHECKER):
        sys.exit('layout check not found at %s (set LAYOUT_CHECK)' % CHECKER)
    bad = []
    for p in PAGES:
        for lang in ('en', 'ja'):
            url = site + p + '?lang=' + lang
            d = os.path.join(out, (p.strip('/').replace('/', '_') or 'home') + '-' + lang)
            os.makedirs(d, exist_ok=True)
            code, log = 1, ''
            for attempt in (1, 2):  # headless Chrome now and then fails to start or hangs; one retry, then it counts
                try:
                    r = subprocess.run(['node', '--experimental-websocket', CHECKER, url, '--out', d, '--json',
                                        os.path.join(d, 'result.json')], capture_output=True, text=True, timeout=300)
                    code, log = r.returncode, r.stdout + r.stderr
                except subprocess.TimeoutExpired:
                    code, log = 1, 'layout check timed out after 300 s'
                if code == 0 or '| Width |' in log:  # a real result, pass or fail
                    break
            open(os.path.join(d, 'report.md'), 'w').write(log)
            print('%s %s' % ('ok  ' if code == 0 else 'FAIL', url), flush=True)
            if code:
                bad.append(url)
    print('%d of %d page views failed %s' % (len(bad), 2 * len(PAGES), bad or ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
