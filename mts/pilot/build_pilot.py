"""Assemble the MTS pilot outputs from stage (b) JSON and stage (d) drafts.

  python3 -I mts/pilot/build_pilot.py

Reads   mts/pilot/stage_b/<passage>.json and mts/pilot/drafts/<passage>.<profile>.json
Writes  mts/pilot/mts-<profile>.jsonl          BB input (bench/FORMAT.md): plain text, "added" = [start, end) spans
        mts/pilot/mts-<profile>.marked.jsonl   the same verses with added words shown in brackets, for people
        mts/pilot/SIDE-BY-SIDE.md              every stage of every verse
        mts/pilot/CHECKS.md                    every creed and cross checkpoint, answered per output
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PASSAGES = ['Luk.1.1-4', 'Jhn.1.1-18', 'Mrk.1.1-15']
PROFILES = ['en-general', 'ja-seeker']
TITLES = {'Luk.1.1-4': 'Luke 1:1-4', 'Jhn.1.1-18': 'John 1:1-18', 'Mrk.1.1-15': 'Mark 1:1-15'}
LABEL = ('**DRAFT, NOT SCRIPTURE.** These renderings are a pilot of a method, drafted by a model and not reviewed '
         'by any human editor or church. They are not a Bible translation and must not be quoted as Scripture.')
PROVENANCE = ('No Claude API credentials were available in the pilot session, so render.py was not called. The stage (d) '
              'drafts were written by hand in a Claude Code session (Claude Opus 5.5) following mts/prompts/render_v1.md, '
              'with the same inputs (stage b) and output shape. Stage (a) and (b) are built by mts/meaning.py from TAGNT.')


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


SPAN = re.compile(r'\[([^\[\]]*)\]|［([^［］]*)］')


def bb_row(ref, marked):
    """BB input row: plain text plus 'added' character spans [start, end) (Python code-point offsets into 'text')."""
    out, added, pos = [], [], 0
    for m in SPAN.finditer(marked):
        out.append(marked[pos:m.start()])
        start = sum(len(x) for x in out)
        inner = m.group(1) if m.group(1) is not None else m.group(2)
        out.append(inner)
        added.append([start, start + len(inner)])
        pos = m.end()
    out.append(marked[pos:])
    row = {'ref': ref, 'text': ''.join(out)}
    if added:
        row['added'] = added
    return row


def write_jsonl(drafts):
    for pid in PROFILES:
        rows = [v for p in PASSAGES for v in drafts[p][pid]['verses']]
        with open(os.path.join(HERE, 'mts-%s.jsonl' % pid), 'w', encoding='utf-8') as f:
            for v in rows:
                f.write(json.dumps(bb_row(v['ref'], v['text']), ensure_ascii=False) + '\n')
        with open(os.path.join(HERE, 'mts-%s.marked.jsonl' % pid), 'w', encoding='utf-8') as f:
            for v in rows:
                f.write(json.dumps({'ref': v['ref'], 'text': v['text']}, ensure_ascii=False) + '\n')


SHORT = {'unfoldingWord Translation Notes': 'TN', 'unfoldingWord Translation Words': 'TW',
         'MACULA Greek (SBLGNT), OSS wording over MACULA data': 'MACULA'}


def side_by_side(stage_b, drafts):
    out = ['# MTS pilot: side by side, every stage', '', LABEL, '', PROVENANCE, '',
           'Stages: (a) base text and variants, (b) source meaning layer (words, notes, checkpoints), '
           '(d) recontextualized drafts for two readers, (e) human review (pending for every verse). '
           'Stage (c), the reader profiles, is in mts/profiles/. Added words are in [brackets] (English) and '
           '［full-width brackets］ (Japanese). Base text: ' + stage_b[PASSAGES[0]]['base_text'], '',
           'Source of Greek data: ' + stage_b[PASSAGES[0]]['source'], '',
           'Context notes: ' + stage_b[PASSAGES[0]]['context_notes_license'] + ' Each note names its source: '
           '[TN] unfoldingWord Translation Notes, [TW] unfoldingWord Translation Words, [MACULA] OSS wording over '
           'MACULA Greek data, [OSS note, not sourced] written for this pilot. Source ids are in '
           'mts/context_notes.json.', '']
    for p in PASSAGES:
        out += ['## ' + TITLES[p], '']
        dv = {pid: {v['ref']: v for v in drafts[p][pid]['verses']} for pid in PROFILES}
        for v in stage_b[p]['verses']:
            ref = v['ref']
            out += ['### ' + ref, '', '**(a) Base text:** ' + v['stage_a']['base_text'].replace('¶', ''), '']
            for x in v['stage_a']['variants']:
                if not x['in_base'] or x.get('alternative_reading'):
                    desc = 'in %s' % '+'.join(x['editions']) if not x['in_base'] else 'base word; other reading: ' + x['alternative_reading']
                    out.append('- variant: %s (%s)' % (x['greek'], desc))
            out += ['', '**(b) Words** (Greek, lemma, Strong\'s, sense, grammar):', '',
                    '| Greek | Lemma | Strong\'s | Sense | Grammar |', '|---|---|---|---|---|']
            for c in v['stage_b']['clauses']:
                for w in c['words']:
                    out.append('| %s | %s | %s | %s | %s |' % (w['greek'], w['lemma'], w['strong'], w['sense'], w['grammar']))
            out.append('')
            if v['stage_b']['context_notes']:
                out.append('**(b) Context notes** (unreviewed):')
                out += ['- [%s] %s: %s' % (SHORT.get(n['source'], n['source']), n['about'], n['note'])
                        for n in v['stage_b']['context_notes']]
                out.append('')
            out.append('**(b) Checkpoints:** ' + ', '.join(c['id'] for c in v['stage_b']['checkpoints']))
            out.append('')
            for pid in PROFILES:
                d = dv[pid][ref]
                out.append('**(d) %s:** %s' % (pid, d['text']))
                for n in d['notes']:
                    out.append('- note: ' + n)
                for u in d['uncertain']:
                    out.append('- for a human to decide: ' + u)
                out.append('')
            out += ['**(e) Human review:** pending', '']
    return '\n'.join(out) + '\n'


def checks(stage_b, drafts):
    out = ['# MTS pilot: creed and cross checkpoints, answered by hand', '', LABEL, '',
           'Each checkpoint below was shown for the verse by mts/meaning.py (from mts/checkpoints.json) and answered '
           'for each draft during drafting. An answer is the drafter\'s own check, not a verdict. Nothing here claims '
           'the drafts are faithful; the list at the top is what a human reviewer must confirm.', '']
    must = []
    for p in PASSAGES:
        for pid in PROFILES:
            for v in drafts[p][pid]['verses']:
                for a in v['checkpoint_answers']:
                    if a['concern']:
                        must.append('- %s (%s, %s): %s' % (v['ref'], pid, a['id'], a['concern']))
                for u in v['uncertain']:
                    must.append('- %s (%s, choice): %s' % (v['ref'], pid, u))
    must += ['- Mrk.1.3 (both, gap the checkpoints missed): "the way of the Lord" quotes Isa 40:3, where "Lord" stands for '
             'the divine name (YHWH); Mark applies it to Jesus. No checkpoint fires on kyrios (G2962), and a seeker reading '
             '"Lord" or 「主」 will not see it. A reviewer decides whether a note or a new checkpoint is needed.']
    cpfile = load(os.path.join(os.path.dirname(HERE), 'checkpoints.json'))
    for x in cpfile.get('keyterm_crosscheck', {}).get('differences', []):
        if x['note'].startswith('Gap'):
            must.append('- %s (both, %s, found by the unfoldingWord key-term cross-check): %s' % (x['ref'], x['checkpoint'], x['note']))
    must += ['- Jhn.1.17 (both, NO-ANTI-JUDAISM): the sourced note (unfoldingWord TN iata) reads the two clauses, set side '
             'by side with no connecting word, as a contrast in which the grace and truth revealed in Jesus are more '
             'complete than in the Law, while saying the Law also had grace and truth. The hand note it replaced said '
             'the two stand side by side as gifts. A reviewer decides which reading the drafts and notes should follow.']
    # Draft notes checked by hand against the rebuilt stage (b) notes on 2026-11-25 (drafts not changed).
    must += ['- Draft notes that no longer have a source in stage (b), because the hand note they came from was replaced: '
             'Luk.1.4 (both, "certainty" as firm ground, not rumor), Mrk.1.1 (en-general, euangelion as a word for royal '
             'announcements), Jhn.1.4 (en-general, light and life recall Gen 1:3), Jhn.1.18 (en-general, the meal setting '
             'of "at the Father\'s side"; unfoldingWord TN covers the close relationship). A reviewer keeps, sources or '
             'drops each.',
             '- Draft notes that rest on an "OSS note, not sourced": Luk.1.1 (historian\'s preface), Jhn.1.1 (Genesis echo), '
             'Jhn.1.14 (tent and tabernacle), Mrk.1.6 (Elijah), Mrk.1.10 (Isa 64:1), Mrk.1.11 (Ps 2:7, Isa 42:1), '
             'Mrk.1.13 (forty). OpenBible cross references link most of these verses (see xref_check in '
             'mts/context_notes.json); the wording still needs a reviewer.']
    out += ['## What a human reviewer must look at', '',
            'Pilot-level decisions (base text, Japanese register and key terms, who owns the checkpoints, the name) '
            'are listed in mts/pilot/README.md. Verse-level items:', ''] + must + ['']
    cps = cpfile['checkpoints']
    out += ['## The checkpoints', '', 'Creed lines are quoted from Creeds.json (Nicene and Apostles\' Creeds marked Public '
            'Domain there). The questions are OSS-written; see mts/checkpoints.json for sources and the key-term cross-check.', ''] + ['- **%s**, %s: %s (%s)' % (c['id'], c['name'], c['question'], c['source']) for c in cps] + ['']
    for p in PASSAGES:
        out += ['## ' + TITLES[p], '']
        dv = {pid: {v['ref']: v for v in drafts[p][pid]['verses']} for pid in PROFILES}
        for v in stage_b[p]['verses']:
            out += ['### ' + v['ref'], '', '| Checkpoint | Why shown | ' + ' | '.join(PROFILES) + ' |',
                    '|---|---|' + '---|' * len(PROFILES)]
            for c in v['stage_b']['checkpoints']:
                cells = []
                for pid in PROFILES:
                    a = {x['id']: x for x in dv[pid][v['ref']]['checkpoint_answers']}.get(c['id'])
                    cell = a['answer'] if a else 'NOT ANSWERED'
                    if a and a['concern']:
                        cell += ' **Check:** ' + a['concern']
                    cells.append(cell.replace('|', '/'))
                out.append('| %s | %s | %s |' % (c['id'], c['why_triggered'], ' | '.join(cells)))
            out.append('')
    return '\n'.join(out) + '\n'


def main():
    stage_b = {p: load(os.path.join(HERE, 'stage_b', p + '.json')) for p in PASSAGES}
    drafts = {p: {pid: load(os.path.join(HERE, 'drafts', '%s.%s.json' % (p, pid))) for pid in PROFILES} for p in PASSAGES}
    write_jsonl(drafts)
    with open(os.path.join(HERE, 'SIDE-BY-SIDE.md'), 'w', encoding='utf-8') as f:
        f.write(side_by_side(stage_b, drafts))
    with open(os.path.join(HERE, 'CHECKS.md'), 'w', encoding='utf-8') as f:
        f.write(checks(stage_b, drafts))


if __name__ == '__main__':
    main()
