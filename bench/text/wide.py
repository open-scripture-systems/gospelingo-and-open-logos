"""BB-Text across several passages: closeness (chrF), readability and length per Greek word, scores only.

    python3 -m bench.text.wide [--set passages-wide] [--texts DIR ...] [--db data/ows.sqlite]

Reads the passage set bench/groundtruth/<set>.json and, for each passage, scores every text in the set's `texts`
list that has a target file, a text file and at least one verse of the passage. It reuses the existing scorers and
adds none:

- chrF of each text against each other text in the same language (bench/text/engine/similarity.py, the scorer of
  bench/text/compare.py, Popovic 2015). Where either text joins verses into one (`merged_into`), those verses are
  joined in both texts before scoring, so a merged verse is not compared with half of another. With no merges the
  numbers are the same as compare.py's;
- readability of the passage alone (bench/text/engine/readability.py);
- for New Testament passages, length per Greek word (NA28 word count from data/ows.sqlite, the count that
  faithfulness.length_ratio_pointers uses): English words or Japanese letters and digits per Greek word.

Writes bench/text/results/wide/<set>.json and .md. Ids, verse references, file hashes and numbers only, never
verse text. A chrF number says how close two wordings are, not which is better; see docs/bench/results-2026-12.md.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys

from .engine import faithfulness, readability, refs, similarity, textio

OUT = os.path.join(textio.RESULTS, 'wide')
LANG_NAME = {'en': 'English', 'ja': 'Japanese'}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def find_text(tid, dirs):
    for d in dirs:
        p = textio.text_path(tid, d)
        if os.path.exists(p):
            return p
    return None


def size(text, lang):
    if lang == 'ja':
        return sum(1 for c in text if c.isalnum())
    return len(re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)*", text))


def groups(want, *texts):
    """Refs of the passage in reading order, grouped so that a verse merged into another (in any of the texts) sits
    with the verse it was merged into. Returns a list of ref lists."""
    parent = {r: r for r in want}

    def root(r):
        while parent[r] != r:
            parent[r] = parent[parent[r]]
            r = parent[r]
        return r

    for t in texts:
        for r in want:
            into = t.get(r, {}).get('merged_into')
            if into in parent:
                parent[root(r)] = root(into)
    out = {}
    for r in want:
        out.setdefault(root(r), []).append(r)
    return sorted(out.values(), key=lambda g: want.index(g[0]))


def joined(text, group):
    return ' '.join(text[r]['text'] for r in group if r in text and text[r].get('text'))


def score_passage(p, ids, metas, loaded, greek):
    want = refs.expand(p['range'])
    res = {'range': p['range'], 'genre': p['genre'], 'testament': refs.testament(want[0]), 'verses': len(want),
           'by_language': {}}
    for lang in sorted({metas[t]['language'].split('-')[0] for t in ids}):
        lids = [t for t in ids if t in loaded and metas[t]['language'].split('-')[0] == lang]
        have = [t for t in lids if any(loaded[t].get(r, {}).get('text') for r in want)]
        not_scored = {t: 'no verse of this passage' for t in lids if t not in have}
        not_scored.update({t: 'text not found' for t in ids
                           if t not in loaded and metas[t]['language'].split('-')[0] == lang})
        if not have:
            continue
        matrix, compared, texts = {}, {}, {}
        for a in have:
            matrix[a] = {}
            for b in have:
                if a == b:
                    continue
                segs = [(joined(loaded[a], g), joined(loaded[b], g)) for g in groups(want, loaded[a], loaded[b])]
                segs = [s for s in segs if s[0] and s[1]]
                matrix[a][b] = similarity.chrf(segs) if segs else None
                compared['%s|%s' % (a, b)] = len(segs)
        for t in have:
            full = loaded[t]
            verses = [full[r]['text'] for r in want if full.get(r, {}).get('text')]
            own = groups(want, full)
            row = {'verses_present': len(verses), 'merged_groups': sum(1 for g in own if len(g) > 1)}
            rd = readability.score(lang, [verses])
            if rd and lang == 'en':
                row.update(fk_grade=rd['flesch_kincaid_grade'], words_per_sentence=rd['words_per_sentence'],
                           rare_word_share=rd['rare_word_share'], archaic_share=rd['archaic_form_share'])
            elif rd and lang == 'ja':
                row.update(chars_per_sentence=rd['chars_per_sentence'], kanji_ratio=rd['kanji_ratio'],
                           non_joyo_share=rd['non_joyo_kanji_share'],
                           classical_per_100=rd['classical_markers_per_100_sentences'])
            counted = [g for g in own if sum(greek.get(r, 0) for r in g)]
            if counted and all(joined(full, g) for g in counted):
                row['per_greek_word'] = round(sum(size(joined(full, g), lang) for g in counted) /
                                              sum(greek.get(r, 0) for g in counted for r in g), 2)
            texts[t] = row
        res['by_language'][lang] = {'ids': have, 'not_scored': not_scored, 'segments_compared': compared,
                                    'chrf': matrix, 'texts': texts}
    return res


def run(set_name, dirs, db):
    gt = textio.load_json(set_name + '.json')
    ids = gt['texts']
    metas = {t: textio.load_target(t) for t in ids}
    loaded, files = {}, {}
    for t in ids:
        path = find_text(t, dirs)
        if path:
            loaded[t] = textio.load_text(path)
            files[t] = {'sha256': sha256(path), 'text_source': metas[t].get('text_source', '')}
    greek = faithfulness.greek_word_counts(db) if db and os.path.exists(db) and os.path.getsize(db) else {}
    return {
        'kind': 'bb-text-wide',
        'set': gt['set'], 'set_version': gt['version'],
        'generated': datetime.date.today().isoformat(),
        'methods': {
            'chrf': 'chrF (Popovic 2015), character orders 1-6, beta 2, whitespace removed, statistics summed over '
                    'the verses of the passage (bench/text/engine/similarity.py); verses that either text merged are '
                    'joined in both; texts are compared only within one language. Surface closeness, not quality.',
            'readability': 'bench/text/engine/readability.py on the passage alone',
            'per_greek_word': 'English words, or Japanese letters and digits, per NA28 Greek word (data/ows.sqlite); '
                              'New Testament only, and only when the text has every verse that has a Greek count',
        },
        'input_files': files,
        'licences': {t: {'licence': metas[t]['licence'], 'can_publish_text': metas[t]['can_publish_text'],
                         'citation': metas[t].get('citation', '')} for t in ids},
        'passages': [score_passage(p, ids, metas, loaded, greek) for p in gt['passages']],
    }


def _f(x, fmt='%.1f'):
    return 'n/a' if x is None else fmt % x


def to_md(res):
    lines = ['# BB-Text across passages: %s' % res['set'], '',
             'Generated %s from set version %s. Scores and references only; no verse text. chrF is surface closeness '
             'between two wordings, not quality. Rows are scored against columns. Method notes: %s.json.'
             % (res['generated'], res['set_version'], res['set']), '']
    for p in res['passages']:
        lines += ['## %s (%s, %s, %d verses)' % (p['range'], p['genre'], p['testament'], p['verses']), '']
        for lang, block in p['by_language'].items():
            ids = block['ids']
            lines += ['**%s**' % LANG_NAME.get(lang, lang), '',
                      '| scored \\ against | ' + ' | '.join(ids) + ' |', '|---|' + '---|' * len(ids)]
            for a in ids:
                row = ['-' if a == b else _f(block['chrf'][a][b]) for b in ids]
                lines.append('| %s | %s |' % (a, ' | '.join(row)))
            if lang == 'en':
                head = ['verses', 'merged', 'FK grade', 'words/sentence', 'rare words', 'archaic',
                        'words per Greek word']
                keys = [('verses_present', '%d'), ('merged_groups', '%d'), ('fk_grade', '%.1f'),
                        ('words_per_sentence', '%.1f'), ('rare_word_share', '%.3f'), ('archaic_share', '%.3f'),
                        ('per_greek_word', '%.2f')]
            else:
                head = ['verses', 'merged', 'chars/sentence', 'kanji ratio', 'non-joyo kanji', 'classical per 100',
                        'letters per Greek word']
                keys = [('verses_present', '%d'), ('merged_groups', '%d'), ('chars_per_sentence', '%.1f'),
                        ('kanji_ratio', '%.3f'), ('non_joyo_share', '%.3f'), ('classical_per_100', '%.1f'),
                        ('per_greek_word', '%.2f')]
            lines += ['', '| text | ' + ' | '.join(head) + ' |', '|---|' + '---|' * len(head)]
            for a in ids:
                t = block['texts'][a]
                lines.append('| %s | %s |' % (a, ' | '.join(_f(t.get(k), f) for k, f in keys)))
            if block['not_scored']:
                lines += ['', 'Not scored: ' + ', '.join('%s (%s)' % kv for kv in sorted(block['not_scored'].items()))
                          + '.']
            lines.append('')
    cites = sorted({c['citation'] for c in res['licences'].values() if c.get('citation')})
    if cites:
        lines += ['Sources: ' + ' '.join(cites)]
    return '\n'.join(lines).rstrip() + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--set', default='passages-wide')
    ap.add_argument('--texts', action='append', help='folder of <id>.jsonl texts; repeat to search several')
    ap.add_argument('--db', default=os.path.join(textio.ROOT, 'data', 'ows.sqlite'))
    ap.add_argument('--out', default=OUT)
    a = ap.parse_args(argv)
    res = run(a.set, a.texts or [textio.TEXTS], a.db)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, a.set + '.json'), 'w', encoding='utf8') as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
        f.write('\n')
    md = to_md(res)
    with open(os.path.join(a.out, a.set + '.md'), 'w', encoding='utf8') as f:
        f.write(md)
    sys.stdout.write(md)
    return 0


if __name__ == '__main__':
    sys.exit(main())
