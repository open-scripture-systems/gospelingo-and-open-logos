"""Release the site: build, test, overlay on the live site, push, check every permanent link live, roll back on failure.

    python3 scripts/ship_site.py --dry-run     everything except the push; prints what would change
    OWS_SHIP=yes python3 scripts/ship_site.py  the release (make ship). Only after Kentaro's tap for a new public page.

OWS_WORKSPACE=no releases fixes to the pages that are already public and leaves the workspace out.
The machine alignment is in the workspace by default, labelled as a draft (the page starts with the banner on);
OWS_DRAFT=0 leaves it out. OWS_JA=bungo publishes the workspace with the Bungo-yaku (1917) as its Japanese
text and no Kougo-yaku at all (and so no alignment either).
"""
import os, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/open-scripture-systems/open-scripture-systems.github.io.git'
# http.postBuffer: a release that refreshes the data is a large push, which the default buffer refuses (HTTP 400)
CRED = ['-c', 'http.postBuffer=524288000', '-c', 'credential.helper=', '-c', 'credential.helper=!f() { echo username=VadneyK; echo "password=$(gh auth token -u VadneyK)"; }; f']


def run(*a, cwd=ROOT, check=True):
    print('+', ' '.join(a[:6]), flush=True)
    return subprocess.run(a, cwd=cwd, check=check)


def wait_for_pages(sha, minutes=25):
    """True once GitHub Pages reports a finished build of this commit; False if it errors or takes too long."""
    tok = subprocess.run(['gh', 'auth', 'token', '-u', 'VadneyK'], capture_output=True, text=True).stdout.strip()
    env = dict(os.environ, GH_TOKEN=tok)
    end = time.time() + minutes * 60
    while time.time() < end:
        time.sleep(20)
        r = subprocess.run(['gh', 'api', 'repos/open-scripture-systems/open-scripture-systems.github.io/pages/builds/latest', '--jq', '.commit + " " + .status'],
                           capture_output=True, text=True, env=env)
        got = r.stdout.split()
        if len(got) == 2 and got[0] == sha:
            if got[1] == 'built':
                print('pages built', sha[:7], flush=True)
                return True
            if got[1] == 'errored':
                print('pages build errored for', sha[:7], flush=True)
                return False
    print('pages did not finish building', sha[:7], 'in', minutes, 'minutes', flush=True)
    return False


def main():
    dry = '--dry-run' in sys.argv
    if not dry and os.environ.get('OWS_SHIP') != 'yes':
        sys.exit('refusing: a release needs OWS_SHIP=yes (set it only after Kentaro approved what is new on the site)')
    # Kentaro chose on 2026-11-17 (card 17, A) to publish the draft links labelled, so a release keeps them unless OWS_DRAFT=0;
    # a release without them would replace the live workspace and drop them silently.
    draft = [] if os.environ.get('OWS_DRAFT') == '0' else ['--draft']
    for t in filter(None, os.environ.get('OWS_WITH', '').split(',')):  # held texts Kentaro approved, e.g. OWS_WITH=denmo
        draft += ['--with', t]
    if os.environ.get('OWS_WORKSPACE') == 'no':  # fixes to pages that are already public; the workspace is not released
        draft = ['--no-workspace']
    elif os.environ.get('OWS_JA'):  # the workspace's Japanese text, for example OWS_JA=bungo to leave the Kougo-yaku out
        draft += ['--ja', os.environ['OWS_JA']]
    run(sys.executable, 'scripts/build_site.py', *draft)
    run(sys.executable, '-m', 'unittest', 'discover', '-s', 'tests')
    tmp = tempfile.mkdtemp(prefix='ows-ship-')
    live = os.path.join(tmp, 'site')
    run('git', *CRED, 'clone', '-q', '--depth', '3', REPO, live)
    run(sys.executable, 'scripts/site_overlay.py', live)
    # OWS_REMOVE=demo takes a folder off the live site on purpose (Kentaro, 2026-11-23: the demo videos come down until the
    # professor has seen them). Only the named paths may be deleted; any other deletion still stops the release.
    removed = [p for p in os.environ.get('OWS_REMOVE', '').split(',') if p]
    for p in removed:
        if os.path.exists(os.path.join(live, p)):
            run('git', 'rm', '-r', '-q', p, cwd=live)
    msg = os.environ.get('OWS_MESSAGE') or 'Study Workspace on the site, one navigation'
    run('git', 'add', '-A', cwd=live)
    run('git', '--no-pager', 'diff', '--cached', '--shortstat', cwd=live)
    deleted = subprocess.run(['git', 'diff', '--cached', '--name-only', '--diff-filter=D'], cwd=live, capture_output=True, text=True).stdout.split()
    deleted = [d for d in deleted if not any(d == p or d.startswith(p.rstrip('/') + '/') for p in removed)]
    assert not deleted, ('a release never deletes a page', deleted[:5])
    if dry:
        print('dry run: nothing pushed. Checkout with the changes staged:', live)
        return
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=live, capture_output=True, text=True).stdout.strip()
    run('git', '-c', 'user.name=VadneyK', '-c', 'user.email=VadneyK@users.noreply.github.com', 'commit', '-q', '-m',
        msg, cwd=live)
    run('git', *CRED, 'push', '-q', 'origin', 'main', cwd=live)
    pushed = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=live, capture_output=True, text=True).stdout.strip()
    ok = wait_for_pages(pushed)  # the live check must run against the new version, not the one still being served
    for _ in range(20 if ok else 0):
        time.sleep(15)
        if subprocess.run([sys.executable, 'scripts/check_links.py'] + ([] if os.environ.get('OWS_WORKSPACE') == 'no' else ['--all']) + ['--after', msg], cwd=ROOT).returncode == 0:
            ok = True
            break
    if not ok:
        print('live check failed: rolling back to', head)
        run('git', 'revert', '--no-edit', 'HEAD', cwd=live)
        run('git', *CRED, 'push', '-q', 'origin', 'main', cwd=live)
        sys.exit(1)
    print('released and every permanent link answers')


if __name__ == '__main__':
    main()
