"""MTS stage (e): a review sheet a named human reviewer fills in per verse, and an importer for their answers.

    python3 -I mts/review.py sheet Luk.1.1-4 ja-seeker            # writes mts/pilot/review/sheet-Luk.1.1-4.ja-seeker.csv
    python3 -I mts/review.py import mts/pilot/review/sheet-Luk.1.1-4.ja-seeker.csv
    python3 -I mts/review.py status                                # who has reviewed what (from decisions.jsonl)

The sheet is a CSV file (it opens in any spreadsheet). One row per verse: the Greek base text, the draft with its
added words marked, the checkpoints that fired and the choices the drafter left open, then the columns the
reviewer fills in: judged (sound, meaning, doctrine or church use: what this person judged), decision (accept, change or
reject), verse_after (the reviewer's wording, for change), reason (for change and reject), checking_level (optional: 1 team, 2 community, 3 church leaders, as in unfoldingWord's
Translation Academy), date (YYYY-MM-DD) and reviewer_name.

The reviewer's name, or a code the reviewer chose where a name is not safe, is written only by the reviewer's own
hand. The sheet is always written with that column empty, this script has no option to supply a name, and the importer refuses a row without one. It also refuses a few names that are wholly a tool's
(NOT_A_PERSON); that catches slips and proves nothing about who typed a name. Rows left without a decision are not reviewed and are skipped.

Each accepted row becomes one line in mts/pilot/review/decisions.jsonl, which is append-only. Field names follow
translationCore's checkData records (contextId, userName, modifiedTimestamp, verseBefore, verseAfter) so the
records read like an existing open format (translationCore is GPL-2.0-or-later; only its field names are used, no
code). MTS adds decision, reason, checkingLevel, draftSha and draftModel. A decision binds to the draft it was made
on: if the draft changes, its sha changes and a sheet made for the old draft is refused as stale.

No human decision exists yet. Standard library only.
"""
import argparse, csv, datetime, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.join(HERE, 'pilot')
REVIEW = os.path.join(PILOT, 'review')
DECISIONS = os.path.join(REVIEW, 'decisions.jsonl')

LABEL = 'DRAFT, NOT SCRIPTURE'
INFO_COLUMNS = ['label', 'ref', 'profile', 'draft_sha', 'base_text', 'greek_base', 'draft_marked', 'added_words', 'checkpoints',
                'open_choices']
REVIEWER_COLUMNS = ['judged', 'decision', 'verse_after', 'reason', 'checking_level', 'date', 'reviewer_name']
COLUMNS = INFO_COLUMNS + REVIEWER_COLUMNS
DECISIONS_ALLOWED = ('accept', 'change', 'reject')
# What the reviewer judged. A speaker's yes to how a verse sounds is not a yes to what it means, so each is said on its own.
JUDGED = ('sound', 'meaning', 'doctrine', 'church use')
# A name that IS one of these (the whole name, lower case) belongs to a tool or is a placeholder. Parts of names are never matched: Ai Suzuki and
# Claude Martin are people. Nobody can tell from a name who typed it, so this only catches slips; the rule is that people write their own.
NOT_A_PERSON = ('ai', 'ai reviewer', 'claude', 'claude code', 'claude opus', 'anthropic', 'chatgpt', 'gpt', 'openai', 'gemini', 'llm', 'model', 'model draft', 'bot',
                'assistant', 'agent', 'script', 'auto', 'test', 'mts', 'oss', 'k5', 'k20', 'm1', 'm4', 'k5 m1 air', 'k20 m4 pro', 'reviewer', 'name',
                'tbd', 'todo', 'none', 'n/a', 'unknown')
BOOK_ID = {'Mat': 'mat', 'Mrk': 'mrk', 'Luk': 'luk', 'Jhn': 'jhn'}


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def draft_sha(verse):
    """sha256 of the parts of a drafted verse a reviewer judges: text, added words, notes, open choices."""
    keep = {k: verse.get(k) for k in ('ref', 'text', 'added', 'notes', 'uncertain')}
    return hashlib.sha256(json.dumps(keep, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:16]


def plain(text):
    return re.sub(r'[\[\]［］]', '', text or '')


def sheet_rows(passage, profile):
    draft = load(os.path.join(PILOT, 'drafts', '%s.%s.json' % (passage, profile)))
    # The Greek the draft was made from. A draft that names no file is from the first pilot, which is NA28.
    stage_b = load(os.path.join(HERE, draft.get('stage_b', 'pilot/stage_b/%s.json' % passage)))
    base = stage_b['base_text'].split(',')[0]
    base = {'Byz': 'Byzantine (Robinson-Pierpont 2005)'}.get(base, base)
    greek = {v['ref']: v['stage_a']['base_text'] for v in stage_b['verses']}
    rows = []
    for v in draft['verses']:
        concerns = ['%s: %s' % (a['id'], a['concern']) for a in v.get('checkpoint_answers', []) if a.get('concern')]
        row = {
            'label': LABEL, 'ref': v['ref'], 'profile': profile, 'draft_sha': draft_sha(v), 'base_text': base, 'greek_base': greek.get(v['ref'], ''),
            'draft_marked': v['text'], 'added_words': '; '.join(v.get('added', [])),
            'checkpoints': '; '.join(a['id'] for a in v.get('checkpoint_answers', [])),
            'open_choices': ' | '.join(list(v.get('uncertain', [])) + concerns),
        }
        row.update({c: '' for c in REVIEWER_COLUMNS})
        rows.append(row)
    return rows


def write_sheet(passage, profile, out=None):
    out = out or os.path.join(REVIEW, 'sheet-%s.%s.csv' % (passage, profile))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8-sig', newline='') as f:  # BOM so spreadsheet apps read UTF-8
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        for row in sheet_rows(passage, profile):
            w.writerow(row)
    return out


def is_person_name(name):
    """False for an empty name, a placeholder, or a name that is wholly a tool's. A code a person chose (for example "reader 7") counts as a name."""
    name = re.sub(r'\s+', ' ', (name or '').strip())
    return len(name) >= 2 and bool(re.search(r'[^\W\d_]', name)) and name.lower() not in NOT_A_PERSON


def check_row(row, current):
    """Problems with one filled-in row (empty list when it can be imported). current: {(ref, profile): sha}."""
    problems = []
    decision = (row.get('decision') or '').strip().lower()
    if decision not in DECISIONS_ALLOWED:
        problems.append('decision must be accept, change or reject, not %r' % row.get('decision'))
    if (row.get('judged') or '').strip().lower() not in JUDGED:
        problems.append('judged must say what you judged: %s (got %r)' % (', '.join(JUDGED), row.get('judged')))
    if not is_person_name(row.get('reviewer_name')):
        problems.append('reviewer_name must be the reviewer\'s own name, written by them (got %r)'
                        % row.get('reviewer_name'))
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', (row.get('date') or '').strip()):
        problems.append('date must be YYYY-MM-DD')
    if decision == 'change' and (not (row.get('verse_after') or '').strip()
                                 or row['verse_after'].strip() == row.get('draft_marked', '').strip()):
        problems.append('change needs the new wording in verse_after')
    if decision in ('change', 'reject') and not (row.get('reason') or '').strip():
        problems.append('%s needs a reason' % decision)
    level = (row.get('checking_level') or '').strip()
    if level and level not in ('1', '2', '3'):
        problems.append('checking_level must be empty, 1, 2 or 3')
    key = (row.get('ref'), row.get('profile'))
    if key not in current:
        problems.append('no current draft for %s %s' % key)
    elif row.get('draft_sha') not in as_set(current[key]):
        problems.append('stale: the draft changed after this sheet was made (sha %s, now %s)'
                        % (row.get('draft_sha'), ' or '.join(sorted(as_set(current[key])))))
    return problems


def as_set(shas):
    return {shas} if isinstance(shas, str) else set(shas)


def current_shas():
    """{(ref, profile): {sha, ...}}: one verse can stand in two drafts for the same reader (John 3:16-21 and John 3:14-21 for Nagoya)."""
    out = {}
    for name in sorted(os.listdir(os.path.join(PILOT, 'drafts'))):
        if name.endswith('.json'):
            d = load(os.path.join(PILOT, 'drafts', name))
            for v in d['verses']:
                out.setdefault((v['ref'], d['profile']), set()).add(draft_sha(v))
    return out


def draft_model(sha):
    for name in sorted(os.listdir(os.path.join(PILOT, 'drafts'))):
        if name.endswith('.json'):
            d = load(os.path.join(PILOT, 'drafts', name))
            if any(draft_sha(v) == sha for v in d['verses']):
                g = d.get('generated_by', {})
                return g.get('model_served') or g.get('model_requested') or ''
    return ''


def record(row, sheet_sha):
    book, ch, vs = row['ref'].split('.')
    decision = row['decision'].strip().lower()
    after = row['verse_after'].strip() if decision == 'change' else (row['draft_marked'] if decision == 'accept' else '')
    rec = {
        'contextId': {'reference': {'bookId': BOOK_ID.get(book, book.lower()), 'chapter': int(ch), 'verse': int(vs)},
                      'tool': 'mts-review', 'groupId': row['profile']},
        'userName': row['reviewer_name'].strip(),
        'modifiedTimestamp': row['date'].strip(),
        'judged': row['judged'].strip().lower(),
        'baseText': row['base_text'],
        'decision': decision,
        'reason': (row.get('reason') or '').strip(),
        'verseBefore': row['draft_marked'],
        'verseAfter': after,
        'checkingLevel': int(row['checking_level']) if (row.get('checking_level') or '').strip() else None,
        'draftSha': row['draft_sha'],
        'draftModel': draft_model(row['draft_sha']),
        'fromSheetSha256': sheet_sha,
        'origin': 'human',
    }
    return rec


def read_decisions(path=DECISIONS):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return [json.loads(line) for line in f if line.strip()]


def import_sheet(path, decisions=DECISIONS, current=None):
    """(records added, [(ref, problems)]). Rows with no decision are skipped; a row with any problem is refused
    and nothing from that row is written. Records already present are not written twice."""
    current = current if current is not None else current_shas()
    with open(path, 'rb') as f:
        sheet_sha = hashlib.sha256(f.read()).hexdigest()
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if rows and set(COLUMNS) - set(rows[0]):
        raise ValueError('not an MTS review sheet: missing columns %s' % ', '.join(sorted(set(COLUMNS) - set(rows[0]))))
    seen = {json.dumps({k: v for k, v in r.items() if k != 'fromSheetSha256'}, sort_keys=True, ensure_ascii=False)
            for r in read_decisions(decisions)}
    added, refused = [], []
    for row in rows:
        if not any((row.get(c) or '').strip() for c in REVIEWER_COLUMNS):
            continue  # not reviewed yet
        problems = check_row(row, current)
        if problems:
            refused.append((row.get('ref'), problems))
            continue
        rec = record(row, sheet_sha)
        key = json.dumps({k: v for k, v in rec.items() if k != 'fromSheetSha256'}, sort_keys=True, ensure_ascii=False)
        if key in seen:
            continue
        seen.add(key)
        added.append(rec)
    if added:
        os.makedirs(os.path.dirname(decisions), exist_ok=True)
        with open(decisions, 'a', encoding='utf-8') as f:
            for rec in added:
                f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + '\n')
    return added, refused


def status(decisions=DECISIONS, current=None):
    """{(ref, profile): {'reviewers': [...], 'latest': decision or None}} for every current draft verse. A decision
    made on an older draft (its draftSha differs) does not count for the current draft."""
    current = current if current is not None else current_shas()
    out = {k: {'reviewers': [], 'latest': None} for k in current}
    for r in sorted(read_decisions(decisions), key=lambda r: r['modifiedTimestamp']):
        ref = '%s.%d.%d' % ({v: k for k, v in BOOK_ID.items()}.get(r['contextId']['reference']['bookId'], ''),
                            r['contextId']['reference']['chapter'], r['contextId']['reference']['verse'])
        key = (ref, r['contextId']['groupId'])
        if key in out and r['draftSha'] in as_set(current[key]):
            if r['userName'] not in out[key]['reviewers']:
                out[key]['reviewers'].append(r['userName'])
            out[key]['latest'] = r['decision']
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('sheet', help='write a blank review sheet for one passage and reader profile')
    s.add_argument('passage')
    s.add_argument('profile')
    s.add_argument('--out')
    i = sub.add_parser('import', help='import a filled-in review sheet into decisions.jsonl')
    i.add_argument('sheet')
    sub.add_parser('status', help='who has reviewed which verse')
    a = ap.parse_args(argv)
    if a.cmd == 'sheet':
        print(write_sheet(a.passage, a.profile, a.out))
    elif a.cmd == 'import':
        added, refused = import_sheet(a.sheet)
        print('%d decision(s) added to %s' % (len(added), os.path.relpath(DECISIONS)))
        for ref, problems in refused:
            print('refused %s: %s' % (ref, '; '.join(problems)))
        return 1 if refused else 0
    else:
        st = status()
        done = {k: v for k, v in st.items() if v['reviewers']}
        print('%d of %d draft verses have a human decision' % (len(done), len(st)))
        for (ref, profile), v in sorted(done.items()):
            print('%s %s: %s by %s' % (ref, profile, v['latest'], ', '.join(v['reviewers'])))
    return 0


if __name__ == '__main__':
    sys.exit(main())
