"""BB-Text compare: how close each text's wording is to each other text on one passage (chrF), scores only.

    python3 -m bench.text.compare --passage Jhn.3.16-21 --texts DIR [--texts DIR2] id [id ...]

Every id needs a target file in bench/text/targets/. Texts are looked up in each --texts folder in order (default:
BB_TEXTS or data/bench-texts), so open texts and a private folder of licensed texts can be read side by side.
Writes bench/text/results/compare/<passage>.json and .md: ids, verse references and chrF numbers, never verse text.
Rows are the text being scored, columns the reference it is scored against (chrF is not symmetric).
See docs/bench/licensed-versions.md for why licensed texts stay outside the repo and what the numbers do not mean.
"""
import argparse
import datetime
import json
import os
import sys

from .engine import refs, similarity, textio

OUT = os.path.join(textio.RESULTS, 'compare')


def find_text(tid, dirs):
    for d in dirs:
        p = textio.text_path(tid, d)
        if os.path.exists(p):
            return p
    return None


def compare(ids, passage, dirs):
    want = refs.expand(passage)
    metas, texts, missing = {}, {}, {}
    for tid in ids:
        metas[tid] = textio.load_target(tid)
        p = find_text(tid, dirs)
        if not p:
            missing[tid] = 'text not found'
            continue
        t = textio.load_text(p)
        texts[tid] = {r: t[r]['text'] for r in want if r in t and t[r].get('text')}
    have = [t for t in ids if t in texts]
    matrix, verses = {}, {}
    for a in have:
        matrix[a] = {}
        for b in have:
            if a == b:
                continue
            common = [r for r in want if r in texts[a] and r in texts[b]]
            matrix[a][b] = similarity.chrf((texts[a][r], texts[b][r]) for r in common) if common else None
            verses['%s|%s' % (a, b)] = len(common)
    return {
        'kind': 'bb-text-compare',
        'method': 'chrF (Popovic 2015), character orders 1-6, beta 2, whitespace removed, corpus level over the '
                  'passage; rows are scored against columns. Surface closeness only, not quality.',
        'engine': 'bench/text/engine/similarity.py',
        'generated': datetime.date.today().isoformat(),
        'passage': passage,
        'refs': want,
        'ids': have,
        'not_scored': missing,
        'verses_present': {t: sorted(texts[t]) for t in have},
        'licences': {t: {'licence': metas[t]['licence'], 'can_publish_text': metas[t]['can_publish_text'],
                         'citation': metas[t].get('citation', '')} for t in have},
        'verses_compared': verses,
        'chrf': matrix,
    }


def to_md(res):
    ids = res['ids']
    lines = ['# BB-Text compare: %s' % res['passage'], '',
             'Generated %s. Scores and references only; no verse text. %s' % (res['generated'], res['method']), '',
             '| scored \\ against | ' + ' | '.join(ids) + ' |', '|---|' + '---|' * len(ids)]
    for a in ids:
        row = ['-' if a == b else ('n/a' if res['chrf'][a][b] is None else '%.1f' % res['chrf'][a][b]) for b in ids]
        lines.append('| %s | %s |' % (a, ' | '.join(row)))
    if res['not_scored']:
        lines += ['', 'Not scored: ' + ', '.join('%s (%s)' % kv for kv in sorted(res['not_scored'].items())) + '.']
    cites = [c['citation'] for c in res['licences'].values() if c.get('citation')]
    if cites:
        lines += ['', 'Sources: ' + ' '.join(cites)]
    return '\n'.join(lines) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ids', nargs='+')
    ap.add_argument('--passage', required=True, help="one chapter range, e.g. Jhn.3.16-21")
    ap.add_argument('--texts', action='append', help='folder of <id>.jsonl texts; repeat to search several')
    ap.add_argument('--out', default=OUT)
    a = ap.parse_args(argv)
    res = compare(a.ids, a.passage, a.texts or [textio.TEXTS])
    os.makedirs(a.out, exist_ok=True)
    name = a.passage.replace(':', '.')
    with open(os.path.join(a.out, name + '.json'), 'w', encoding='utf8') as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
        f.write('\n')
    md = to_md(res)
    with open(os.path.join(a.out, name + '.md'), 'w', encoding='utf8') as f:
        f.write(md)
    sys.stdout.write(md)
    return 0


if __name__ == '__main__':
    sys.exit(main())
