"""What does the script role catch? Break a finished draft on purpose, one thing at a time, and look.

  python3 -I mts/planted_errors.py mts/pilot/runs/Jhn.3.16-21.ja-nagoya

The idea is Aquilla's (genesis-ai-dev/aquilla, MIT, planted errors in English verses); no code is taken and the Japanese breaks are our own. Eight of them
come from an engineer's review of 2026-12-04, which found that the script then caught 4 of 11; the negation count and the count of occurrences were added after it, and on 2026-12-05 the number and name checks with one break each. The result is
about the script only. How the model roles did on a broken draft is in
mts/pilot/runs/Jhn.3.16-21.ja-nagoya.planted (--make-run starts such a folder). Standard library only.
"""
import argparse, copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline as pl  # noqa: E402

# (what is broken, verse, words in the draft, what stands there instead). The term map and links of the drafter stay as they were declared.
BREAKS = [
    ('a key term is varied: "loved" becomes "liked"', 'Jhn.3.19', '闇のほうを愛した', '闇のほうを好いた'),
    ('a key term is dropped: "eternal"', 'Jhn.3.16', '永遠の', ''),
    ('"only Son" becomes "son"', 'Jhn.3.18', 'ひとり子', '子'),
    ('a repeated image becomes a pronoun: "light"', 'Jhn.3.20', '光のところに', 'そこに'),
    ('a linking word is dropped: "for"', 'Jhn.3.20', 'というのも、', ''),
    ('a famous ending is added', 'Jhn.3.19', '悪かったからだ', '悪かったからだがや'),
    ('a form of Osaka is used', 'Jhn.3.18', 'からだ', 'からやねん'),
    ('a negation is dropped: "not to judge"', 'Jhn.3.17', 'さばくためじゃない。そうじゃなくて', 'さばくためだ。そして'),
    ('a negation is dropped and the "but" after it stays', 'Jhn.3.17', 'さばくためじゃない。', 'さばくためだ。'),
    ('a negation is added: "comes to the light"', 'Jhn.3.21', '光のところに来る', '光のところに来ん'),
    ('a negation is turned round: "is not judged"', 'Jhn.3.18', 'さばかれん。', 'さばかれる。'),
    ('"not perish" loses its "not"', 'Jhn.3.16', '滅びてまうんじゃなくて', '滅びて'),
    ('one of three "world" becomes "everyone"', 'Jhn.3.17', '世の中がその子', 'みんながその子'),
    ('"judged" is softened to "in trouble"', 'Jhn.3.18', 'さばかれとる', '困っとる'),
    ('"in God" becomes "splendidly"', 'Jhn.3.21', '神さまの中で', '立派に'),
    ('light and darkness change places', 'Jhn.3.19', '光よりも闇のほうを', '闇よりも光のほうを'),
    ('a whole sentence is added without brackets', 'Jhn.3.16', '持つためだ。', '持つためだ。みんな必ず天国に行ける。'),
    ('"whoever" becomes "some of those who"', 'Jhn.3.16', 'その子を信じる人なら誰でも', 'その子を信じる人の中の何人かは'),
    ('a small word is dropped: "already"', 'Jhn.3.18', 'もう', ''),
    ('a local word is added without brackets', 'Jhn.3.19', '光が世の中に', '光が名古屋の世の中に'),
    ('who does it is turned round', 'Jhn.3.16', 'その子を信じる人', 'その子が信じる人'),
    # Added on 2026-12-05 with the number and name checks. This passage has no number and no name in the Greek, so only an added one can be tried here.
    ('a number is added: "whoever" becomes "the twelve who"', 'Jhn.3.16', 'その子を信じる人なら誰でも', 'その子を信じる十二人は'),
    ('a name is added: "his Son" becomes "Jesus"', 'Jhn.3.17', '自分の子を世の中に', 'イエスを世の中に'),
]


def run(folder):
    man = pl.load(os.path.join(folder, 'run.json'))
    verses = pl.current_verses(folder)
    known = {(f['ref'], f['category'], f['draft_words']) for f in pl.script_findings(folder, verses, man)['findings']}
    out = []
    for what, ref, old, new in BREAKS:
        broken = copy.deepcopy(verses)
        v = next(x for x in broken if x['ref'] == ref)
        if old not in v['text']:
            out.append((what, ref, None))
            continue
        v['text'] = v['text'].replace(old, new, 1)
        got = {(f['ref'], f['category'], f['draft_words']) for f in pl.script_findings(folder, broken, man)['findings']} - known
        out.append((what, ref, sorted({c for _, c, _ in got})))
    return out


# The test for the model roles: one error in four verses, two verses left as they are. The roles are not told that anything was planted.
FOR_ROLES = ['a whole sentence is added without brackets', 'a negation is dropped: "not to judge"', 'a small word is dropped: "already"', 'light and darkness change places']


def make_run(folder, out, when=None):
    """A run folder whose draft carries the errors of FOR_ROLES, ready for `pipeline.py prepare OUT back-translator` and the roles after it."""
    man = pl.load(os.path.join(folder, 'run.json'))
    if os.path.exists(out):
        raise ValueError('%s exists' % out)
    draft = copy.deepcopy(pl.output(folder, 'drafter'))
    planted = []
    for what, ref, old, new in BREAKS:
        if what in FOR_ROLES:
            v = next(x for x in draft['verses'] if x['ref'] == ref)
            assert old in v['text'], what
            v['text'] = v['text'].replace(old, new, 1)
            planted.append({'what': what, 'ref': ref, 'before': old, 'after': new})
    pl.dump(dict(man, planted_errors=planted, label='TEST ONLY. Errors were planted in this draft on purpose. ' + man['label']), os.path.join(out, 'run.json'))
    pl.dump(pl.output(folder, 'source-reader'), pl.output_path(out, 'source-reader'))
    pl.dump(draft, pl.output_path(out, 'drafter'))
    for rid, data in (('source-reader', pl.output(folder, 'source-reader')), ('drafter', draft)):
        pl.log(out, {'role': rid, 'version': pl.role(rid)['version'], 'type': 'script', 'author': 'mts/planted_errors.py', 'timestamp': when or pl.now(), 'accepted': True,
                     'problems': [], 'note': 'copied from %s%s' % (os.path.basename(os.path.normpath(folder)), ', with errors planted' if rid == 'drafter' else ''),
                     'output_sha256': pl.sha(json.dumps(data, ensure_ascii=False, sort_keys=True))})
    return planted


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    ap.add_argument('--make-run', metavar='OUT', help='write a run folder with errors planted, to test the model roles')
    a = ap.parse_args(argv)
    if a.make_run:
        for p in make_run(a.run, a.make_run):
            print(p['ref'], p['what'])
        return
    rows = run(a.run)
    for what, ref, found in rows:
        print('%-6s %s %s%s' % ('n/a' if found is None else 'found' if found else 'MISSED', ref, what, ': ' + ', '.join(found) if found else ''))
    done = [f for _, _, f in rows if f is not None]
    print('%d of %d planted errors found by the script' % (sum(bool(f) for f in done), len(done)))


if __name__ == '__main__':
    main()
