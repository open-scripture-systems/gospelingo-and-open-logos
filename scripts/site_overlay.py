"""Lay the new parts of the site over a checkout of the live site, changing nothing else.

    python3 scripts/site_overlay.py PATH_TO_open-word-study-site_CHECKOUT [--preview]

The live tool pages and their data stay exactly as they are, apart from two inserted pieces on each page: the link to
the Study Workspace in the top bar and the feedback button. New: workspace/, ja/workspace/, the home page entry and
its Japanese strings. Nothing is ever deleted, and the run fails if a permanent link (links.json) would be missing.
Run scripts/build_site.py first; this reads site/.
"""
import json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_parts

ROOT = site_parts.ROOT
SITE = os.path.join(ROOT, 'site')
OLD = '<a href="../">Open Word Study</a><span>Free Bible study tools from open data</span>'
FB = re.compile(r'<!-- ows-feedback -->.*?</script>\n', re.S)
README = """
## Permanent links

People outside hold links to this site, so no page here may stop working. A page is never removed. If a page moves,
the old address stays as a redirect to the new one. The list and the check live in the source repository
(links.json, scripts/check_links.py, run by make check).
"""


def read(p):
    with open(p, encoding='utf8') as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf8') as f:
        f.write(s)


def main():
    live = sys.argv[1]
    preview = '--preview' in sys.argv
    built = read(os.path.join(SITE, 'index.html'))
    connected = bool(site_parts.feedback_config()['endpoint'])
    assert preview or connected or 'ows-feedback' not in built, 'site/ is a preview build (feedback not connected): build without --preview'
    before = {os.path.join(r, f) for r, _, fs in os.walk(live) if '.git' not in r.split(os.sep) for f in fs}
    # 1. tool pages and sources: two insertions, nothing else
    for folder, _, _ in site_parts.TOOLS:
        p = os.path.join(live, folder, 'index.html')
        s = FB.sub('', read(p))
        if 'class="a2ws"' not in s:
            assert s.count(OLD) == 1, (folder, 'top bar not as expected')
            s = s.replace(OLD, OLD.replace('</a><span>', '</a>' + site_parts.WS_LINK.format(home='../') + '<span>'))
        assert s.rstrip().endswith('</html>'), folder
        s = s.rstrip()[:-len('</html>')].rstrip('\n') + '\n' + site_parts.feedback(folder, preview) + '\n</html>\n'
        write(p, s)
    # 2. home: the built page, after checking that it is the live page plus the new entry and the button
    home_live = FB.sub('', read(os.path.join(live, 'index.html')))
    entry = re.search(r'    <li><a class="tool" href="./workspace/">.*?</li>\n', built).group(0)
    same = FB.sub('', built).replace(entry, '').replace('\n\n</html>', '\n</html>') == home_live.replace(entry, '').replace('\n\n</html>', '\n</html>')
    assert same, 'the live home page differs from this build in more than the new entry: someone changed it; rebuild from their source first'
    write(os.path.join(live, 'index.html'), built)
    # 3. Japanese strings: every string the live file has must keep its value
    old, new = json.loads(read(os.path.join(live, 'i18n', 'ja.json'))), json.loads(read(os.path.join(SITE, 'i18n', 'ja.json')))
    for k in ('text', 'blocks', 'books', 'grammar'):
        changed = [x for x in old[k] if new[k].get(x) != old[k][x]]
        assert not changed, ('ja.json would change live strings', k, changed[:3])
    shutil.copy(os.path.join(SITE, 'i18n', 'ja.json'), os.path.join(live, 'i18n', 'ja.json'))
    # 4. the workspace and its /ja/ path
    if os.path.exists(os.path.join(live, 'workspace')):
        shutil.rmtree(os.path.join(live, 'workspace'))
    shutil.copytree(os.path.join(SITE, 'workspace'), os.path.join(live, 'workspace'))
    write(os.path.join(live, 'ja', 'workspace', 'index.html'), read(os.path.join(SITE, 'ja', 'workspace', 'index.html')))
    shutil.copy(os.path.join(SITE, 'NOTICE.md'), os.path.join(live, 'NOTICE.md'))
    shutil.copy(os.path.join(ROOT, 'LICENSE'), os.path.join(live, 'LICENSE'))
    r = read(os.path.join(live, 'README.md'))
    if '## Permanent links' not in r:
        write(os.path.join(live, 'README.md'), r.rstrip('\n') + '\n' + README)
    # 5. nothing lost
    after = {os.path.join(r_, f) for r_, _, fs in os.walk(live) if '.git' not in r_.split(os.sep) for f in fs}
    gone = sorted(before - after)
    assert not [g for g in gone if os.sep + 'workspace' + os.sep not in g], ('files would be deleted', gone[:5])
    missing = site_parts.check_permanent(live)
    assert not missing, ('permanent links missing', missing)
    print('overlay ok: %d files before, %d after, %d new; every permanent path present' % (len(before), len(after), len(after - before)))


if __name__ == '__main__':
    main()
