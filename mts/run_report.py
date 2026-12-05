"""Turn a finished pipeline run into files for people: REPORT.md, a one-page marking sheet (HTML) and the review sheet (CSV).

  python3 -I mts/run_report.py mts/pilot/runs/Jhn.3.16-21.ja-nagoya.r1

REPORT.md      the final draft beside the open standard text (public domain, only the text named in run.json), the back-translation,
               the numbers, every disagreement, and every word without a source. Everything in it is copied from the run folder.
SHEET.html     one page a speaker marks while reading aloud (mts/family_pages.py): each line, how the narration sounds, the open questions.
HANDOVER.json  the draft as data for a page, with label, status, origin, model and date on every verse. Withheld, without text, when a person said no, or
               when its own checkers have a serious open point about place, meaning or doctrine (gate()).
DRAFT.usfm     the draft in the format of Paratext and eBible.org (mts/usfm.py). REPORT.md, SHEET.html and this file hold the full text also when the
               hand-over is withheld: the gate protects the site, not the repository.
bench.jsonl    the draft for the Biblical Benchmark (copy it to data/bench-texts/<target id>.jsonl, see bench/FORMAT.md).
It also copies the final text to mts/pilot/drafts and writes the CSV sheet of mts/review.py, so that a decision can be recorded there;
the name column is empty.

The open standard text is read from data/bench-texts (scripts/fetch_data.sh, then the BB importers). It is refused unless its target
file says the text may be published. Standard library only.
"""
import argparse, json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import family_pages  # noqa: E402
import pipeline as pl  # noqa: E402
import review  # noqa: E402
import usfm  # noqa: E402

LABEL_JA = family_pages.LABEL_JA


def open_text(tid, refs, texts_dir=None):
    """(target metadata, {ref: text}) of the open text beside the draft, through the same gate as the pipeline."""
    meta = pl.load(os.path.join(ROOT, 'bench', 'text', 'targets', tid + '.json'))
    if not meta['can_publish_text']:
        raise ValueError('%s may not be published, so it does not go into a report' % tid)
    with open(os.path.join(texts_dir or os.path.join(ROOT, 'data', 'bench-texts'), tid + '.jsonl'), encoding='utf-8') as f:
        return meta, {r['ref']: r['text'] for r in map(json.loads, f) if r['ref'] in refs}


def numbers(run):
    acc, ed = pl.output(run, 'accuracy-checker'), pl.output(run, 'editor')
    before = pl.output(run, 'shape-and-terms')
    after = pl.latest_script_result(run)
    found = pl.finding_list(run)
    n = {
        'meaning_units': len(acc['units']), 'units_by_status_first_draft': dict(Counter(u['status'] for u in acc['units'])),
        'findings_by_role': dict(Counter(f['role'] for f in found)), 'findings': len(found),
        'editor_decisions': dict(Counter(d['decision'] for d in ed['decisions'])),
        'verses_edited': len({e['ref'] for e in ed['edits']}), 'open_disagreements': len(ed['disagreements']),
        'script_counts_first_draft': before['counts'], 'script_counts_final_text': after['counts'],
        'script_findings_final_text': len(after['findings']),
        'answers_refused': sum(1 for e in pl.read_log(run) if not e['accepted']),
        'models': sorted({e['author'] for e in pl.read_log(run) if e['type'] != 'script'}),
    }
    n['longest_run_shared_with_an_existing_text_in_characters'] = {t: max(v.values()) for t, v in copied_text(run).items()}
    man = pl.load(os.path.join(run, 'run.json'))
    lang = pl.load(os.path.join(HERE, man['profile_file']))['language_code'].split('-')[0]
    n['for_comparison_longest_run_two_published_texts_share'] = copy_baseline([v['ref'] for v in pl.current_verses(run)], lang)
    n['open_choices_the_drafter_listed_itself'] = sum(len(v['uncertain']) for v in pl.output(run, 'drafter')['verses'])
    if os.path.exists(pl.output_path(run, 'recheck')):
        n['recheck'] = dict(Counter(e['verdict'] for e in pl.output(run, 'recheck')['edits']))
    if os.path.exists(pl.output_path(run, 'dialect-checker')):
        n['dialect_forms_by_status_first_draft'] = dict(Counter(f['status'] for f in pl.output(run, 'dialect-checker')['forms']))
    return n


def longest_run(a, b):
    """Length of the longest stretch of characters two texts share, punctuation and spaces left out."""
    a, b = (''.join(c for c in t if c.isalnum()) for t in (a, b))
    best, row = 0, [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], prev + 1 if x == y else 0
            best = max(best, row[j])
    return best


def copied_text(run, texts_dir=None):
    """Did the drafter remember a Bible instead of translating? {text id: {ref: longest shared run in characters}} against every text in the
    draft's language that lies in data/bench-texts. Only numbers leave this function. A famous short phrase can be shared by chance."""
    folder = texts_dir or os.path.join(ROOT, 'data', 'bench-texts')
    man = pl.load(os.path.join(run, 'run.json'))
    lang = pl.load(os.path.join(HERE, man['profile_file']))['language_code'].split('-')[0]
    verses = {v['ref']: review.plain(v['text']) for v in pl.current_verses(run)}
    out = {}
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        target = os.path.join(ROOT, 'bench', 'text', 'targets', name[:-6] + '.json')
        if not name.endswith('.jsonl') or not os.path.exists(target):
            continue
        meta = pl.load(target)
        if meta['language'].split('-')[0] != lang or meta.get('kind') == 'mts-draft':
            continue
        with open(os.path.join(folder, name), encoding='utf-8') as f:
            got = {r['ref']: longest_run(verses[r['ref']], r['text']) for r in map(json.loads, f) if r['ref'] in verses}
        if got:
            out[meta['id']] = got
    return out


def copy_baseline(refs, lang, texts_dir=None):
    """How long a run two published Bibles share by themselves in the same verses: the number to hold copied_text() against."""
    folder = texts_dir or os.path.join(ROOT, 'data', 'bench-texts')
    texts = {}
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        target = os.path.join(ROOT, 'bench', 'text', 'targets', name[:-6] + '.json')
        if name.endswith('.jsonl') and os.path.exists(target):
            meta = pl.load(target)
            if meta['language'].split('-')[0] == lang and meta.get('kind') != 'mts-draft':
                with open(os.path.join(folder, name), encoding='utf-8') as f:
                    texts[meta['id']] = {r['ref']: r['text'] for r in map(json.loads, f) if r['ref'] in refs}
    ids = sorted(texts)
    return {'%s and %s' % (a, b): max((longest_run(texts[a].get(r, ''), texts[b].get(r, '')) for r in refs), default=0)
            for i, a in enumerate(ids) for b in ids[i + 1:]}


def bench_rows(run):
    """The draft in the input format of the Biblical Benchmark (bench/FORMAT.md): plain text, "added" as character spans."""
    sys.path.insert(0, os.path.join(HERE, 'pilot'))
    import build_pilot
    return [build_pilot.bb_row(v['ref'], v['text']) for v in pl.current_verses(run)]


def unsure_words(run):
    """[(ref, form, standard, why, source)] from the drafter's own list and the dialect checker's, one line per form."""
    out, seen = [], set()
    for v in pl.current_verses(run):
        for f in v.get('dialect_forms', []):
            if f['sure'] == 'unsure' and (v['ref'], f['form']) not in seen:
                seen.add((v['ref'], f['form']))
                out.append((v['ref'], f['form'], f['standard'], f.get('why', ''), 'drafter: no source'))
    texts = {v['ref']: review.plain(v['text']) for v in pl.current_verses(run)}
    if os.path.exists(pl.output_path(run, 'dialect-checker')):
        for f in pl.output(run, 'dialect-checker')['forms']:
            ref = f['ref'] if f['ref'] in texts else pl.line_ref(run, f['ref'])
            if f['status'] in ('no-source-found', 'described-for-another-place', 'older-speech') and (ref, f['form']) not in seen \
                    and f['form'] in texts.get(ref, ''):
                seen.add((ref, f['form']))
                out.append((ref, f['form'], f['standard'], f['question_for_a_speaker'], 'dialect checker: %s' % f['status']))
    return out


def cell(x):
    return str(x).replace('|', '/').replace('\n', ' ')


def report(run, texts_dir=None):
    man = pl.load(os.path.join(run, 'run.json'))
    verses = pl.current_verses(run)
    first = {v['ref']: v['text'] for v in pl.output(run, 'drafter')['verses']}
    back = {pl.line_ref(run, v['n']): v for v in pl.output(run, 'back-translator')['verses']}
    ed = pl.output(run, 'editor')
    meta, std = open_text(man['open_standard_text'], set(first), texts_dir) if man.get('open_standard_text') else (None, {})
    n = numbers(run)
    dev = man.get('deviation', [])
    dev = [dev] if isinstance(dev, str) else dev
    o = ['# Pilot run: %s for %s' % (man['passage'], man['profile']), '',
         '**%s** %s' % (pl.LABEL, LABEL_JA), '',
         'Made by `mts/run_report.py` from the files in this folder. Who saw what is in `mts/roles/README.md`. '
         'The standard text beside the draft is the %s (%s); no drafting or checking role saw it.' % (meta['name'], meta['licence']) if meta else '', '',
         ] + (['**What did not go as planned in this run:**', ''] + ['- ' + x for x in dev] + [''] if dev else []) + [
         '## The draft beside a standard text', '']
    for v in verses:
        o += ['**%s**' % v['ref'], '', '| | |', '|---|---|', '| Draft | %s |' % cell(v['text'])]
        if first[v['ref']] != v['text']:
            o.append('| First draft, before the editor | %s |' % cell(first[v['ref']]))
        if std:
            o.append('| %s | %s |' % (meta['name'], cell(std.get(v['ref'], ''))))
        o.append('| Back-translation of the first draft, by a reader who saw only the Japanese | %s |' % cell(back[v['ref']]['back_translation']))
        for note in v['notes']:
            o.append('| Note | %s |' % cell(note))
        o.append('')
    bt = pl.output(run, 'back-translator')
    o += ['The back-translator %s the text. Its own words: %s' % ('recognized' if bt['recognized_the_text'] == 'yes' else 'did not recognize', bt['recognition_note']), '',
          '## Numbers', '', 'These count what the roles wrote. They are not a score, and fewer findings do not mean a better draft.', '', '| What | Count |', '|---|---|']
    for k, x in n.items():
        o.append('| %s | %s |' % (k.replace('_', ' '), cell('; '.join('%s %s' % (a.replace('_', ' '), b) for a, b in x.items()) if isinstance(x, dict) else ', '.join(x) if isinstance(x, list) else x)))
    o += ['', '## Open disagreements', '', 'Nothing here was averaged. The draft keeps the wording it had, and a person answers.', '']
    for d in ed['disagreements']:
        o += ['### %s, %s: %s%s' % (d['id'], d['ref'], d['about'], ' (a person has decided this, see below)' if d['id'] in pl.settled_disagreements(run) else ''), '']
        o += ['- %s: %s' % (s['role'], s['says']) for s in d['sides']]
        o += ['- In the draft now: %s' % d['kept_in_draft'], '- Question: %s' % d['question_for_a_person'], '']
    o += ['## What the editor changed', '']
    o += ['- %s: %s → %s (rule %s; because of %s)' % (e['ref'], e['before'], e['after'], e['rule'], ', '.join(e['because_of'])) for e in ed['edits']] or ['Nothing.']
    if os.path.exists(pl.output_path(run, 'recheck')):
        o += ['', 'A new reader compared each change with the Greek:', '']
        rc = pl.output(run, 'recheck')
        o += ['- %s: %s. %s' % (e['ref'], e['verdict'], e['why']) for e in rc['edits']]
        o += ['- Finding, %s (%s): %s' % (f['ref'], f['severity'], f['problem']) for f in rc['findings']]
    pe = pl.person_edits(run)
    if pe:
        o += ['', '## What a person decided', '', '%s (%s, %s; %s)' % (pe['decision'], pe['said_by'], pe['date'], pe['how']), '']
        o += ['- %s: %s → %s (it answers %s)' % (e['ref'], e['before'], e['after'], ', '.join(e['because_of'])) for e in pe['edits']]
        if os.path.exists(pl.output_path(run, 'recheck-person')):
            rc = pl.output(run, 'recheck-person')
            o += ['', 'A new reader with the Greek looked at it: ' + '; '.join('%s: %s. %s' % (e['ref'], e['verdict'], e['why']) for e in rc['edits'])]
            o += ['- Finding, %s (%s): %s' % (f['ref'], f['severity'], f['problem']) for f in rc['findings']]
        o += ['', 'Nobody has said yes to the draft as a whole: no speaker and no reader of Greek has checked it.']
    o += ['', '## Words where real usage is not known', '', 'No published description was found for these, or it describes other speech. A model\'s feeling is not a source.', '',
          '| Verse | In the draft | Standard | Why unsure | Who says so |', '|---|---|---|---|---|']
    o += ['| %s |' % ' | '.join(cell(c) for c in row) for row in unsure_words(run)]
    if os.path.exists(pl.output_path(run, 'dialect-checker')):
        dc = pl.output(run, 'dialect-checker')
        o += ['', '## Mixing and caricature', '']
        o += ['- Mixing, %s: %s looks like %s (%s)' % (pl.line_ref(run, m['ref']) if '.' not in m['ref'].strip('.') else m['ref'], m['form'], m['looks_like'], m['source']) for m in dc['mixing']] or ['- The dialect checker named no form of another place.']
        o += ['- Caricature risk, %s: %s. %s' % (c['ref'], c['what'], c['why']) for c in dc['caricature_risk']] or ['- It named no caricature risk.']
    o += ['', '## What a listener understood', '', 'The adversarial reader saw only the draft and the reader profile. It retold it like this:', '', '> ' + pl.output(run, 'adversarial-reader')['what_i_understood'], '']
    return '\n'.join(o)


def final_draft(run):
    """The text after the editor, in the shape of mts/pilot/drafts, so that review.py can bind a person's decision to it."""
    man = pl.load(os.path.join(run, 'run.json'))
    models = {e['role']: e['author'] for e in pl.read_log(run) if e['accepted'] and e['type'] != 'script'}
    return {'passage': man['passage'], 'profile': man['profile'], 'stage_b': man['stage_b'], 'label': pl.LABEL + ' ' + LABEL_JA, 'verses': pl.current_verses(run),
            'generated_by': {'model_requested': models['drafter'], 'model_served': models['drafter'], 'pipeline': 'mts/pipeline.py',
                             'run': os.path.relpath(run, HERE), 'roles': models, 'stage': 'd (model-draft)', 'human_review': 'pending'}}


LABELS = {
    'ja': 'これは機械の下書きです。人はまだ確かめていません。聖書本文ではありません。おかしいところを教えてください。',
    'en': 'A machine draft. No person has checked it yet. It is not Scripture. Please tell us what is wrong.'}


def gate(run, accepted=None):
    """Reasons why this draft may not be shown: a person said no, or its own checkers found speech of another place, a famous ending, a missing piece of
    meaning, or a serious open point in meaning or doctrine. Whether the whole sounds like a caricature is asked of speakers; a model's worry about it
    is a question on the sheet and not a stop.
    accepted: {reason id: {'why', 'who', 'date'}}: a person judged the checker wrong. `who` is written by that person (a name or a code they chose).
    The script cannot know who typed it; it refuses an entry without one, and every entry goes into the hand-over for all to see."""
    accepted = accepted or {}
    for rid in accepted:
        if rid.startswith(('planted', 'person-', 'people-')):
            raise ValueError('%s: a checker can be judged wrong, a person\'s no and a planted error cannot' % rid)
    for rid, j in accepted.items():
        if not (isinstance(j, dict) and j.get('why') and re.match(r'^\d{4}-\d{2}-\d{2}$', j.get('date', '')) and review.is_person_name(j.get('who'))):
            raise ValueError('%s: opening the gate needs why, who (a person, by their own hand) and a date' % rid)
    man = pl.load(os.path.join(run, 'run.json'))
    marked = {v['ref']: v['text'] for v in pl.current_verses(run)}
    texts = {r: review.plain(t) for r, t in marked.items()}
    out = []
    if man.get('planted_errors'):
        out.append({'id': 'planted', 'why': 'errors were planted in this draft on purpose'})
    # People first: a no about the words that stand here, or two people who differ, stops the hand-over.
    for ref, h in pl.human_decisions(man).items():
        if marked.get(ref) in h['rejected']:
            out.append({'id': 'person-rejected-' + ref, 'why': '%s: a person rejected this wording' % ref})
        elif h['people_disagree']:
            out.append({'id': 'people-disagree-' + ref, 'why': '%s: people gave different answers' % ref})
        elif h['fixed'] and ref in marked and marked[ref] != h['fixed']:
            out.append({'id': 'person-wording-' + ref, 'why': '%s: people decided another wording' % ref})
    for f in pl.latest_script_result(run)['findings']:
        if f['category'] in ('dialect-other-place', 'dialect-caricature') or f['severity'] == 'critical':
            out.append({'id': 'script-%s-%s' % (f['ref'], f['id']), 'why': '%s: %s (%s)' % (f['ref'], f['problem'], f['draft_words'])})
    def still_there(ref, form):  # an unclear verse reference never lets a form through
        r = ref if ref in texts else pl.line_ref(run, ref)
        return form in texts[r] if r in texts else any(form in t for t in texts.values())
    if os.path.exists(pl.output_path(run, 'dialect-checker')):
        d = pl.output(run, 'dialect-checker')
        for m in d['mixing']:
            if still_there(m['ref'], m['form']):
                out.append({'id': 'mixing-%s-%s' % (m['ref'], m['form']), 'why': 'still in the text: %s looks like %s' % (m['form'], m['looks_like'])})
        for f in d['forms']:
            if f['status'] == 'described-for-another-place' and still_there(f['ref'], f['form']):
                out.append({'id': 'place-%s-%s' % (f['ref'], f['form']), 'why': 'still in the text: %s is described for another place' % f['form']})
    decided = {d['finding']: d['decision'] for d in pl.output(run, 'editor')['decisions']}
    # A point a person settled by choosing the wording is closed once a reader with the Greek has looked at the change and does not call it worse.
    person, settled = pl.person_edits(run), set()
    if person:
        verdict = {e['ref']: e for e in pl.output(run, 'recheck-person')['edits']} if os.path.exists(pl.output_path(run, 'recheck-person')) else {}
        for e in person['edits']:
            if verdict.get(e['ref'], {}).get('verdict') in ('better', 'same'):
                settled |= set(e['because_of'])
            else:
                out.append({'id': 'decision-' + e['ref'], 'why': '%s: the change a person chose was not read again, or was called worse' % e['ref']})
    for f in pl.finding_list(run):
        serious = (f.get('severity') == 'critical' or f['category'] in ('checkpoint-concern', 'unit-missing')
                   or (f['role'] in ('accuracy-checker', 'doctrine-reader') and f.get('severity') == 'major'))
        if serious and decided.get(f['finding']) != 'fixed' and f['finding'] not in settled:
            out.append({'id': f['finding'], 'why': '%s, %s: %s' % (f['role'], f.get('ref', f.get('unit', '')), f['problem'])})
    if os.path.exists(pl.output_path(run, 'recheck')):
        for e in pl.output(run, 'recheck')['edits']:
            if e['verdict'] == 'worse':
                out.append({'id': 'recheck-' + e['ref'], 'why': e['why']})
    return [r for r in out if r['id'] not in accepted], [dict(r, judged=accepted[r['id']]) for r in out if r['id'] in accepted]


def first_questions(run):
    """The disagreements that hold the draft back, read from the editor's reasons, so that the sheet asks them first."""
    why = {d['finding']: d['reason'] for d in pl.output(run, 'editor')['decisions']}
    out = []
    for s in gate(run)[0]:
        for d in re.findall(r'\bD\d+\b', why.get(s['id'], '')):
            if d not in out:
                out.append(d)
    return tuple(out)


def handover(run, texts_dir=None, accepted=None):
    """The draft as data for a page: label, status, origin, model and date on every verse, notes apart from the text, the local guide apart
    from both. A draft that does not pass gate() goes out with withheld = true and without its text."""
    man, prof = pl.load(os.path.join(run, 'run.json')), None
    prof = pl.load(os.path.join(HERE, man['profile_file']))
    lang = prof['language_code'].split('-')[0]
    stops, judged = gate(run, accepted)
    entry = {e['role']: e for e in pl.read_log(run) if e['accepted']}
    model, date = entry['drafter']['author'], entry['editor']['timestamp'][:10]
    said = [x for h in pl.human_decisions(man).values() for x in h['said']]
    out = {'id': '%s.%s' % (man['profile'], man['passage']), 'passage': man['passage'],
           'language': {'code': prof['language_code'], 'name': prof['language'], 'direction': prof.get('text_direction', 'ltr'), 'dialect': prof.get('dialect')},
           'label': {'native': LABELS[lang], 'en': LABELS['en']}, 'status': 'machine draft, not checked by people', 'human_review': ('%d answers by people so far' % len(said) if said else 'none') + ('; one wording was chosen by %s on %s, nothing else' % (pl.person_edits(run)['said_by'], pl.person_edits(run)['date'])
                                                                                             if pl.person_edits(run) else ''),
           'origin': 'model-draft', 'model': model, 'date': date, 'base_text': 'Byzantine text (Robinson-Pierpont 2005 order), words as tagged in STEPBible TAGNT, CC BY 4.0'
           if man['base'] == 'Byz' else '%s, as tagged in STEPBible TAGNT, CC BY 4.0' % man['base'],
           'licence_of_the_draft': 'not decided. The roles that wrote it got the Greek word data (CC BY 4.0), no share-alike notes and no existing Bible. The dialect reference they got restates single facts, with credit, from papers, a grammar atlas with research terms and Wikipedia (CC BY-SA). Someone who knows licences should look before a text is called CC0.',
           'run': os.path.relpath(run, os.path.dirname(HERE)), 'deviation': man.get('deviation', []), 'withheld': bool(stops), 'withheld_because': stops, 'checker_findings_judged_not_a_bar': judged,
           'numbers': numbers(run), 'unsure_words': [dict(zip(('ref', 'form', 'standard', 'why', 'says'), u)) for u in unsure_words(run)],
           'questions_for_people': family_pages.questions_of(run),
           'verses': [], 'standard_text': None, 'local_guide': None}
    if stops:  # the questions and the reasons quote the draft, so a withheld hand-over gives only where they are
        ref_in = lambda s: (re.search(r'[1-3]?[A-Z][a-z]{1,2}\.\d+\.\d+', s['why'] + ' ' + s['id']) or [''])[0]
        out['withheld_because'] = [{'id': s['id'], 'ref': ref_in(s)} for s in stops]
        out['questions_for_people'] = [{'id': q['id'], 'ref': q['ref']} for q in out['questions_for_people']]
        out['unsure_words'] = []
        out['checker_findings_judged_not_a_bar'] = []
        return out
    std = {}
    if man.get('open_standard_text'):
        meta, std = open_text(man['open_standard_text'], {v['ref'] for v in pl.current_verses(run)}, texts_dir)
        out['standard_text'] = {'id': meta['id'], 'name': meta['name'], 'licence': meta['licence'], 'source_url': meta['source_url'],
                                'note': 'Laid beside the draft for comparison. No role saw it.'}
    for v in pl.current_verses(run):
        item = {'ref': v['ref'], 'text': review.plain(v['text']), 'text_with_added_words_marked': v['text'], 'added': v['added'],
                'status': 'machine draft, not checked by people', 'origin': 'model-draft', 'model': model, 'date': date, 'draft_sha': review.draft_sha(v),
                'notes': [{'text': n, 'kind': 'about the passage', 'origin': 'model-draft', 'status': 'not checked by people'} for n in v['notes']],
                'other_possible_readings': v['uncertain']}
        if std:
            item['standard_text'] = std.get(v['ref'], '')
        out['verses'].append(item)
    g = os.path.join(HERE, 'guides', out['id'] + '.json')
    if os.path.exists(g):
        out['local_guide'] = pl.load(g)
    return out


COMMENTARY_LABEL = {'ja': '機械が書いた説明です。人はまだ確かめていません。上の聖書の文は変えていません。おかしいところを教えてください。',
                    'en': 'Notes written by a machine. No person has checked them yet. The Bible text above is unchanged. Please tell us what is wrong.'}


def commentary(run):
    """The commentary as data for a page: the open Bible text as it is, and beside it only the notes the checker called supported."""
    man = pl.load(os.path.join(run, 'run.json'))
    prof = pl.load(os.path.join(HERE, man['profile_file']))
    status = {n['id']: n for n in pl.output(run, 'commentary-checker')['notes']}
    std = pl.open_standard_text(man)
    entry = {e['role']: e for e in pl.read_log(run) if e['accepted']}
    source = {n['source_id']: 'unfoldingWord, CC BY-SA 4.0' for n in pl.sourced_notes(pl.load(os.path.join(HERE, man['stage_b'])), pl.load(os.path.join(HERE, man['context'])))}
    facts = {f['id']: f['sources'] for f in pl.local_facts(man)}
    where = lambda s: [{'id': s, 'from': facts[s]}] if s in facts else [{'id': s, 'from': source.get(s, 'the Bible text itself')}]
    out = {'id': '%s.%s.commentary' % (man['profile'], man['passage']), 'product': 'commentary', 'passage': man['passage'],
           'language': {'code': prof['language_code'].split('-')[0], 'note': 'plain standard language, for a reader in: %s' % prof['language']},
           'label': {'native': COMMENTARY_LABEL[prof['language_code'].split('-')[0]], 'en': COMMENTARY_LABEL['en']},
           'status': 'machine draft, not checked by people', 'human_review': 'none', 'origin': 'model-draft', 'model': entry['commentator']['author'],
           'date': entry['commentary-checker']['timestamp'][:10], 'license': 'CC BY-SA 4.0 (the notes restate unfoldingWord material; not endorsed by unfoldingWord)',
           'standard_text': {k: std[k] for k in ('id', 'name', 'licence', 'source_url')}, 'run': os.path.relpath(run, os.path.dirname(HERE)), 'verses': [],
           'left_out': [{'id': n['id'], 'status': n['status'], 'why': n['why']} for n in status.values() if n['status'] != 'supported'],
           'missing_says_the_checker': pl.output(run, 'commentary-checker')['missing']}
    for v in pl.output(run, 'commentator')['verses']:
        out['verses'].append({'ref': v['ref'], 'standard_text': std['verses'][v['ref']],
                              'notes': [{'id': n['id'], 'about': n['about'], 'kind': n['kind'], 'local': n['kind'] == 'local', 'text': n['says'],
                                         'sources': [x for s in n['sources'] for x in where(s)], 'origin': 'model-draft', 'status': 'not checked by people'}
                                        for n in v['notes'] if status[n['id']]['status'] == 'supported']})
    return out


def commentary_report(data):
    o = ['# Notes beside an open Bible: %s' % data['passage'], '', '**%s** %s' % (data['label']['en'], data['label']['native']), '',
         'Text: %s (%s), unchanged. Notes: %s, %s.' % (data['standard_text']['name'], data['standard_text']['licence'], data['model'], data['license']), '']
    for v in data['verses']:
        o += ['**%s** %s' % (v['ref'], v['standard_text']), '']
        o += ['- %s%s: %s (%s)' % ('[local] ' if n['local'] else '', n['about'], n['text'], '; '.join(s['id'] for s in n['sources'])) for n in v['notes']] + ['']
    o += ['## Left out, because the checker did not support them', '']
    o += ['- %s, %s: %s' % (n['id'], n['status'], n['why']) for n in data['left_out']] or ['None.']
    o += ['', '## Missing, says the checker', ''] + (['- %s: %s' % (m['ref'], m['what']) for m in data['missing_says_the_checker']] or ['Nothing.'])
    return '\n'.join(o) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    ap.add_argument('--judged', help='JSON {reason id: {"why", "who", "date"}} written by the person who judged the checker wrong; it goes into the hand-over')
    a = ap.parse_args(argv)
    if pl.load(os.path.join(a.run, 'run.json')).get('product') == 'commentary':
        data = commentary(a.run)
        pl.dump(data, os.path.join(a.run, 'COMMENTARY.json'))
        with open(os.path.join(a.run, 'REPORT.md'), 'w', encoding='utf-8') as f:
            f.write(commentary_report(data))
        print('COMMENTARY.json and REPORT.md: %d notes, %d left out' % (sum(len(v['notes']) for v in data['verses']), len(data['left_out'])))
        return
    if pl.load(os.path.join(a.run, 'run.json')).get('planted_errors'):
        raise SystemExit('errors were planted in this run on purpose: it gets no report, no sheet, no USFM and no hand-over')
    for name, text in (('REPORT.md', report(a.run)), ('SHEET.html', family_pages.marking_sheet(a.run, family_pages.questions_of(a.run), first_questions(a.run)))):
        with open(os.path.join(a.run, name), 'w', encoding='utf-8') as f:
            f.write(text.rstrip() + '\n')
    pl.dump(numbers(a.run), os.path.join(a.run, 'numbers.json'))
    accepted = pl.load(a.judged) if a.judged else None
    h = handover(a.run, accepted=accepted)
    pl.dump(h, os.path.join(a.run, 'HANDOVER.json'))
    print('withheld: %s' % json.dumps(gate(a.run, accepted)[0], ensure_ascii=False, indent=1) if h['withheld'] else 'HANDOVER.json may be shown with its labels')
    with open(os.path.join(a.run, 'bench.jsonl'), 'w', encoding='utf-8') as f:
        f.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in bench_rows(a.run))
    with open(os.path.join(a.run, 'DRAFT.usfm'), 'w', encoding='utf-8') as f:
        f.write(usfm.run_usfm(a.run))
    d = final_draft(a.run)
    pl.dump(d, os.path.join(review.PILOT, 'drafts', '%s.%s.json' % (d['passage'], d['profile'])))
    csv_path = review.write_sheet(d['passage'], d['profile'])
    print('REPORT.md, SHEET.html and numbers.json written to %s; draft and review sheet: %s' % (a.run, os.path.relpath(csv_path)))


if __name__ == '__main__':
    main()
