"""What a text in a local language needs on top of the six dimensions: who says it is natural, and does it mix places.

Two blocks, only for targets whose metadata names a dialect ({"dialect": "ja-nagoya", "standard_target": "jpnm"}):

  mixing        automatic pointers: forms that published descriptions give for another place, for caricature, or as respectful speech, with
                their verses (patterns and sources in mts/dialects/<id>.json). Shared forms are never counted. A pointer is a place to look, and
                no pointers does not mean a good text. There is no share and no score.
  naturalness   people only. Speakers say of each verse: I would say it, I would say it but it is odd, I would not say it, it makes me laugh. The
                engine counts answers and speakers and never computes, averages or fills in an answer.

Answers live in bench/text/ratings/<id>.json and come from the marking sheet (mts/run_report.py, SHEET.html), whose copied text is read by

    python3 -m bench.text.engine.dialect <target> answers.txt [--dry-run]

The line with the code is the speaker's own; a file without it is refused. The sheet asks for a code and says that a real name is not needed, because this file is
in the repository. Each line carries a short hash of the wording, so an answer about an older draft is refused and never counts for a newer one. Standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import sys

from . import textio

DIALECTS = os.path.join(textio.ROOT, 'mts', 'dialects')
RATINGS = os.path.join(textio.TEXT, 'ratings')
POINTER_KINDS = ('other-place', 'caricature', 'respect')
# The words on the sheet -> the stored answer. Nothing else is accepted.
ANSWERS = {'言う': 'would-say', '言うけど少し変': 'would-say-but-odd', '言わない': 'would-not-say', '笑ってしまう': 'makes-me-laugh'}


def load_dialect(did):
    with open(os.path.join(DIALECTS, did + '.json'), encoding='utf8') as f:
        return json.load(f)


def mixing(text, dialect):
    """Pointers per kind. text is {ref: record} from textio.load_text."""
    hits = []
    for ref, rec in text.items():
        for m in dialect['markers']:
            if m['kind'] not in POINTER_KINDS:
                continue
            for h in re.finditer(m['pattern'], rec.get('text', '')):
                hits.append({'ref': ref, 'kind': m['kind'], 'marker': m['id'], 'form': h.group(0), 'says': m['says'], 'source': m['source']})
    return {'method': 'automatic pointers from published descriptions; a speaker reads each. Not a score, and no minimum of dialect forms is asked for.',
            'dialect': dialect['id'], 'dialect_status': dialect['status'], 'verses_read': sum(1 for r in text.values() if r.get('text')),
            'count_by_kind': {k: sum(h['kind'] == k for h in hits) for k in POINTER_KINDS}, 'pointers': hits}


def text_sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def naturalness(tid, text, folder=None):
    """Counts of speakers' answers about the verses as they stand now. An answer given about an older wording is kept in the file and does
    not count. With no answers every field says so; nothing is ever estimated. text is {ref: record} from textio.load_text."""
    now = {ref: text_sha(rec.get('text', '')) for ref, rec in text.items()}
    refs = set(now)
    path = os.path.join(folder or RATINGS, tid + '.json')
    ratings, older = [], 0
    if os.path.exists(path):
        with open(path, encoding='utf8') as f:
            ratings = [r for r in json.load(f).get('ratings', []) if r.get('ref') in refs and r.get('answer') in ANSWERS.values()]
        older = sum(r.get('text_sha') != now[r['ref']] for r in ratings)
        ratings = [r for r in ratings if r.get('text_sha') == now[r['ref']]]
    latest = {}
    for r in ratings:
        latest[(r['rater'], r['ref'])] = r['answer']
    by_ref = {}
    for (rater, ref), a in latest.items():
        by_ref.setdefault(ref, []).append(a)
    return {'method': 'human only: speakers answer verse by verse; the engine never computes naturalness',
            'status': 'unrated' if not latest else ('complete' if len(by_ref) == len(refs) else 'partial'),
            'speakers': len({rater for rater, _ in latest}), 'verses': len(refs), 'verses_answered': len(by_ref),
            'answers': {a: sum(v == a for v in latest.values()) for a in ANSWERS.values()},
            'answers_about_an_older_wording': older,
            'speakers_disagree': sorted(ref for ref, v in by_ref.items() if len(set(v)) > 1)}


def parse_answers(text, now):
    """(ratings, other answers, problems) from the text the marking sheet copies. now = {ref: short hash of the wording as it stands}. A line about another
    wording is refused, a verse with only a comment is kept, and a line nobody understands is a problem: nothing is dropped silently."""
    sys.path.insert(0, os.path.join(textio.ROOT, 'mts'))
    import review
    who, out, other, problems = '', [], [], []
    lines = [x for x in text.splitlines() if x.strip()]
    for n, line in enumerate(lines, 1):
        key, sep, rest = line.partition(':')
        if n == 1 and not sep:  # the title of the sheet; pasted text can also begin with an answer
            continue
        key, rest = key.strip(), rest.strip()
        m = re.match(r'^([1-3]?[A-Z][a-z]{1,2}\.\d+\.\d+)#([0-9a-f]{8})( 録音)?$', key)
        if key == '呼び名と日付':
            who = rest
        elif m and m.group(1) in now:
            ref, wording, recording = m.groups()
            if wording != now[ref]:
                problems.append('line %d: %s was marked on another wording of the draft (%s, now %s)' % (n, ref, wording, now[ref]))
            elif recording:
                other.append({'about': ref, 'recording': rest})
            else:
                mark, _, comment = rest.partition('/')
                if mark.strip() and mark.strip() not in ANSWERS:
                    problems.append('line %d: %r is not one of %s' % (n, mark.strip(), '、'.join(ANSWERS)))
                out.append({'ref': ref, 'answer': ANSWERS.get(mark.strip(), 'no mark'), 'comment': comment.strip()})
        elif sep and re.match(r'^([DW]\d+|全体)$', key):
            other.append({'about': key, 'answer': rest.lstrip('/').strip()})
        else:
            problems.append('line %d is not understood: %s' % (n, line))
    m = re.match(r'^(.*?)[\s、,]*(\d{4}[-/年]\d{1,2}[-/月]\d{1,2}日?)$', who)
    code, date = (m.group(1).strip(), re.sub(r'[/年月]', '-', m.group(2)).rstrip('日')) if m else (who, '')
    if not review.is_person_name(code):
        problems.append('no speaker: the line 呼び名と日付 is written by the speaker, with a code of their own')
    if not date:
        problems.append('no date after the code (for example 2026-12-05)')
    for r in out + other:
        r.update(rater=code, date=date)
    if not out:
        problems.append('no verse has an answer')
    return out, other, problems


def record(tid, answers, text, wordings, folder=None, dry_run=False):
    """answers: what the sheet copied. text: {ref: record} as it stands. wordings: {ref: short hash the sheet uses}, from the draft the sheet was made from."""
    new, other, problems = parse_answers(answers, {r: wordings[r] for r in text if r in wordings})
    for r in new:
        r['text_sha'] = text_sha(text[r['ref']].get('text', ''))
    if problems or dry_run:
        return new, problems
    folder = folder or RATINGS
    path = os.path.join(folder, tid + '.json')
    cur = {'target': tid, 'ratings': [], 'other_answers': []}
    if os.path.exists(path):
        with open(path, encoding='utf8') as f:
            cur = json.load(f)
    cur['ratings'] += [r for r in new if r not in cur['ratings']]
    cur['other_answers'] += [r for r in other if r not in cur['other_answers']]
    os.makedirs(folder, exist_ok=True)
    with open(path, 'w', encoding='utf8') as f:
        json.dump(cur, f, ensure_ascii=False, indent=1)
        f.write('\n')
    return new, problems


def wordings_of(draft_path):
    """{ref: the short hash the marking sheet writes beside it} from a file in mts/pilot/drafts."""
    sys.path.insert(0, os.path.join(textio.ROOT, 'mts'))
    import review
    with open(draft_path, encoding='utf8') as f:
        return {v['ref']: review.draft_sha(v)[:8] for v in json.load(f)['verses']}


def main(argv=None):
    ap = argparse.ArgumentParser(description='Record what a speaker marked on the sheet.')
    ap.add_argument('target')
    ap.add_argument('answers', help='text file with what the sheet copied')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    meta = textio.load_target(a.target)
    if not meta.get('draft'):
        ap.error('the target file names no draft ("draft": "mts/pilot/drafts/...json"), so the sheet cannot be matched to a wording')
    text = textio.load_text(textio.text_path(a.target))
    with open(a.answers, encoding='utf8') as f:
        new, problems = record(a.target, f.read(), text, wordings_of(os.path.join(textio.ROOT, meta['draft'])), dry_run=a.dry_run)
    for p in problems:
        print('problem:', p)
    print('%d answers %s' % (len(new), 'refused, nothing written' if problems else 'checked, not written' if a.dry_run else 'recorded'))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
