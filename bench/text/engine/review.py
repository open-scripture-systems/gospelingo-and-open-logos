"""Human review sheets for the creed and offense-of-the-cross checks.

    python3 -m bench.text.engine.review <id> [<id> ...] [--set creeds|cross|all] [--private]

Each check, each verse, each target side by side, with empty answer columns (yes / no / ambiguous / na) and a note.
A keyword hint says whether a word the check is about appears; it only points the reviewer at the verse and is never
a verdict. Without --private, a target whose licence does not allow publishing its text shows its reference only.
With --private the full text goes to data/bench-texts/review/ (gitignored), for a reviewer on this machine.

Answers are recorded in bench/text/reviews/<id>.json (see bench/RUBRIC.md); bench.run summarises them.
"""
import argparse
import csv
import os
import sys

from . import textio

SETS = {'creeds': 'creeds.json', 'cross': 'cross.json'}


def hint_found(item, language, text):
    words = (item.get('hint') or {}).get((language or '').split('-')[0], [])
    if not words or not text:
        return ''
    low = text.lower()
    return 'yes' if any(w.lower() in low for w in words) else 'no'


def build_rows(targets, texts, which=('creeds', 'cross')):
    rows = []
    for s in which:
        gt = textio.load_json(SETS[s])
        for item in gt['items']:
            for meta in targets:
                rec = texts[meta['id']].get(item['ref']) if texts.get(meta['id']) else None
                t = (rec or {}).get('text', '')
                rows.append({
                    'set': s, 'item': item['id'], 'ref': item['ref'],
                    'theme_or_articles': item.get('theme') or ' '.join(item.get('articles', [])),
                    'keep': item['keep'],
                    'allowed_ambiguity': item.get('ambiguous_ok') or item.get('text_critical') or '',
                    'target': meta['id'], 'text': t, 'present': bool(t),
                    'can_publish_text': meta['can_publish_text'],
                    'keyword_hint': hint_found(item, meta['language'], t),
                })
    return rows


def write_sheet(rows, path, private):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cols = ['set', 'item', 'ref', 'target', 'keep', 'allowed_ambiguity', 'text', 'keyword_hint', 'answer', 'note',
            'reviewer', 'date']
    with open(path, 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            if not r['present']:
                text, answer = '', 'na'
            elif private or r['can_publish_text']:
                text, answer = r['text'], ''
            else:
                text, answer = '[text not published: licence; open it in your own copy at %s]' % r['ref'], ''
            w.writerow([r['set'], r['item'], r['ref'], r['target'], r['keep'], r['allowed_ambiguity'], text,
                        r['keyword_hint'] if (private or r['can_publish_text']) else '', answer, '', '', ''])
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description='Write a human review sheet (CSV) for creed and cross checks.')
    ap.add_argument('ids', nargs='+')
    ap.add_argument('--set', default='all', choices=['creeds', 'cross', 'all'])
    ap.add_argument('--private', action='store_true', help='include all text; writes under data/bench-texts/review/')
    ap.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    targets = [textio.load_target(t) for t in a.ids]
    texts = {}
    for m in targets:
        p = textio.text_path(m['id'])
        texts[m['id']] = textio.load_text(p) if os.path.exists(p) else {}
    which = ('creeds', 'cross') if a.set == 'all' else (a.set,)
    rows = build_rows(targets, texts, which)
    name = 'review-%s-%s.csv' % (a.set, '-'.join(a.ids))
    if a.private:
        out = a.out or os.path.join(textio.TEXTS, 'review', name)
    else:
        out = a.out or os.path.join(textio.TEXT, 'review-sheets', name)
    write_sheet(rows, out, a.private)
    print('%d rows -> %s' % (len(rows), out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
