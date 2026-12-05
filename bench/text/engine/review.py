"""Human review sheets for the creed and offense-of-the-cross checks.

    python3 -m bench.text.engine.review <id> [<id> ...] [--set creeds|cross|all] [--private]

Each check, each verse, each target side by side, with empty answer columns (yes / no / ambiguous / na) and a note.
A keyword hint says whether a word the check is about appears; it only points the reviewer at the verse and is never
a verdict. Without --private, a target whose licence does not allow publishing its text shows its reference only.
With --private the full text goes to data/bench-texts/review/ (gitignored), for a reviewer on this machine.

Answers are recorded in bench/text/reviews/<id>.json (see bench/RUBRIC.md); bench.run summarises them. A reviewer
fills the CSV in a spreadsheet (answer, note, reviewer initials) and the filled sheet is read back with

    python3 -m bench.text.engine.review --import filled.csv [--reviewer AB] [--date 2026-12-01] [--dry-run]

which checks every row (known item, known answer, a note for every `no` and `ambiguous`, a reviewer) and writes the
answers into reviews/<id>.json; a sheet with any bad row is rejected whole, so nothing half-recorded is left behind.
Every sheet carries the column `groundtruth_status`: the 43 creed and 30 cross checks are an AI draft that no person
has yet reviewed, and answers to them are answers to a draft until a person confirms the checks themselves.
"""
import argparse
import csv
import datetime
import json
import os
import sys

from . import passage_checks, textio

SETS = {'creeds': 'creeds.json', 'cross': 'cross.json'}
ANSWERS = ('yes', 'no', 'ambiguous', 'na')
DRAFT_LABEL = 'AI draft: no person has reviewed this check yet'


def ground_truth(name):
    """'creeds', 'cross', or a passage such as 'Jhn.3.16-21' (bench/groundtruth/passages)."""
    return textio.load_json(SETS[name]) if name in SETS else passage_checks.load(name)


def passages():
    return sorted(f[:-5] for f in os.listdir(passage_checks.FOLDER) if f.endswith('.json')) if os.path.isdir(passage_checks.FOLDER) else []


def hint_found(item, language, text):
    words = (item.get('hint') or {}).get((language or '').split('-')[0], [])
    if not words or not text:
        return ''
    low = text.lower()
    return 'yes' if any(w.lower() in low for w in words) else 'no'


def build_rows(targets, texts, which=('creeds', 'cross')):
    rows = []
    for s in which:
        gt = ground_truth(s)
        for item in gt['items']:
            for meta in targets:
                rec = texts[meta['id']].get(item['ref']) if texts.get(meta['id']) else None
                t = (rec or {}).get('text', '')
                rows.append({
                    'set': s, 'item': item['id'], 'ref': item['ref'],
                    'theme_or_articles': item.get('theme') or item.get('kind') or ' '.join(item.get('articles', [])),
                    'keep': item['keep'],
                    'allowed_ambiguity': item.get('ambiguous_ok') or item.get('text_critical') or '',
                    'target': meta['id'], 'text': t, 'present': bool(t),
                    'can_publish_text': meta['can_publish_text'],
                    'keyword_hint': hint_found(item, meta['language'], t),
                })
    return rows


def write_sheet(rows, path, private):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cols = ['set', 'item', 'ref', 'target', 'groundtruth_status', 'keep', 'allowed_ambiguity', 'text', 'keyword_hint', 'answer', 'note',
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
            w.writerow([r['set'], r['item'], r['ref'], r['target'], DRAFT_LABEL, r['keep'], r['allowed_ambiguity'], text,
                        r['keyword_hint'] if (private or r['can_publish_text']) else '', answer, '', '', ''])
    return path


def import_sheet(path, reviews_dir=None, reviewer=None, date=None, dry_run=False):
    """Read a filled sheet. Returns (accepted_count, problems). Writes nothing if there is any problem or dry_run."""
    reviews_dir = reviews_dir or textio.REVIEWS
    date = date or datetime.date.today().isoformat()
    known = {}
    for s_ in list(SETS) + passages():
        for item in ground_truth(s_)['items']:
            known[item['id']] = item
    problems, per_target = [], {}
    with open(path, encoding='utf8', newline='') as f:
        for n, row in enumerate(csv.DictReader(f), 2):
            ans = (row.get('answer') or '').strip().lower()
            who = (row.get('reviewer') or reviewer or '').strip()
            if not ans:
                continue
            if ans == 'na' and not who:
                continue  # pre-filled by the sheet for a verse the target does not have
            item, target = (row.get('item') or '').strip(), (row.get('target') or '').strip()
            if item not in known:
                problems.append('row %d: unknown item %r' % (n, item))
            elif row.get('ref') and row['ref'] != known[item]['ref']:
                problems.append('row %d: item %s is %s, the sheet says %s' % (n, item, known[item]['ref'], row['ref']))
            if not target or not all(c.isalnum() or c == '-' for c in target):
                problems.append('row %d: no target id' % n)
            if ans not in ANSWERS:
                problems.append('row %d: answer %r is not one of %s' % (n, ans, ', '.join(ANSWERS)))
            if not who:
                problems.append('row %d: no reviewer initials (column reviewer, or --reviewer)' % n)
            note = (row.get('note') or '').strip()
            if ans in ('no', 'ambiguous') and not note:
                problems.append('row %d: a %r answer needs a note saying what was lost or why' % (n, ans))
            per_target.setdefault(target, []).append({'item': item, 'answer': ans, 'note': note, 'reviewer': who,
                                                      'date': (row.get('date') or '').strip() or date})
    count = sum(len(v) for v in per_target.values())
    if problems or dry_run:
        return count, problems
    os.makedirs(reviews_dir, exist_ok=True)
    for target, new in per_target.items():
        p = os.path.join(reviews_dir, target + '.json')
        cur = {'target': target, 'reviews': []}
        if os.path.exists(p):
            with open(p, encoding='utf8') as f:
                cur = json.load(f)
        have = {(r.get('item'), r.get('reviewer'), r.get('answer'), r.get('note'), r.get('date')) for r in cur['reviews']}
        for r in new:
            if (r['item'], r['reviewer'], r['answer'], r['note'], r['date']) not in have:
                cur['reviews'].append(r)
        with open(p, 'w', encoding='utf8') as f:
            json.dump(cur, f, ensure_ascii=False, indent=1)
            f.write('\n')
    return count, problems


def main(argv=None):
    ap = argparse.ArgumentParser(description='Write a human review sheet (CSV) for creed and cross checks.')
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--import', dest='import_path', help='read a filled sheet into bench/text/reviews/')
    ap.add_argument('--reviewer', default=None)
    ap.add_argument('--date', default=None)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--set', default='all', help='creeds, cross, all (both), or a passage such as Jhn.3.16-21')
    ap.add_argument('--private', action='store_true', help='include all text; writes under data/bench-texts/review/')
    ap.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    if a.import_path:
        n, problems = import_sheet(a.import_path, reviewer=a.reviewer, date=a.date, dry_run=a.dry_run)
        for p in problems:
            print('problem:', p)
        print('%d answers %s' % (n, 'rejected (fix the rows above, nothing written)' if problems else
                                 ('checked, not written (--dry-run)' if a.dry_run else 'recorded')))
        return 1 if problems else 0
    if not a.ids:
        ap.error('give target ids, or --import FILE')
    targets = [textio.load_target(t) for t in a.ids]
    texts = {}
    for m in targets:
        p = textio.text_path(m['id'])
        texts[m['id']] = textio.load_text(p) if os.path.exists(p) else {}
    if a.set not in ('all',) + tuple(SETS) + tuple(passages()):
        ap.error('--set must be all, %s or a passage: %s' % (', '.join(SETS), ', '.join(passages())))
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
