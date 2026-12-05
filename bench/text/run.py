"""BB-Text runner (Biblical Benchmark, text translations).

    python3 -m bench.run <id> [<id> ...] [--db data/ows.sqlite] [--texts data/bench-texts]
    python3 -m bench.run --all            # every bench/text/targets/*.json whose text file exists

Writes bench/text/results/<id>.json and rebuilds bench/text/results/summary.json and summary.md from every result file.
Results hold scores, counts and verse references only, never verse text.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import sys

from .engine import dialect, faithfulness, passage_checks, readability, refs, textio

ENGINE_VERSION = '0.3.0'
DIMENSIONS = ['readability', 'usability', 'original_context', 'target_context', 'possible_heresy', 'faithfulness']


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def sample_passages():
    gt = textio.load_json('sample.json')
    return gt['version'], [dict(p, refs=refs.expand(p['range'])) for p in gt['passages']]


def readability_block(meta, text):
    version, passages = sample_passages()
    lang = meta['language']
    groups = {'all': [], 'OT': [], 'NT': []}
    by_genre = {}
    present = total = 0
    for p in passages:
        verses = [text[r]['text'] for r in p['refs'] if r in text and text[r].get('text')]
        total += len(p['refs'])
        present += len(verses)
        if not verses:
            continue
        groups['all'].append(verses)
        groups[p['testament']].append(verses)
        by_genre.setdefault(p['genre'], []).append(verses)
    out = {
        'method': 'automatic',
        'sample_version': version,
        'sample_coverage': {'verses_present': present, 'verses_in_sample': total,
                            'share': round(present / total, 4) if total else None},
        'sample': {k: readability.score(lang, v) if v else None for k, v in groups.items()},
        'sample_by_genre': {k: readability.score(lang, v) for k, v in sorted(by_genre.items())},
    }
    # Whole text, chapter by chapter (each chapter one passage).
    chapters = {}
    for r, rec in text.items():
        if rec.get('text'):
            b, c, _ = refs.parse(r)
            chapters.setdefault((b, c), []).append(rec['text'])
    whole = {}
    for t, names in (('OT', refs.OT), ('NT', refs.NT)):
        ps = [v for (b, c), v in chapters.items() if b in names]
        whole[t] = readability.score(lang, ps) if ps else None
    out['whole_text'] = whole
    if out['sample']['all'] is None:
        out['status'] = 'not measured'
        out['reason'] = 'no readability scorer for language %r or no sample verses present' % lang
    else:
        out['status'] = 'measured'
    return out


def context_markers(meta, text):
    gt = textio.load_json('context-markers.json')
    lang = meta['language'].split('-')[0]
    kept, missed, absent, checked = [], [], [], 0
    for item in gt['items']:
        pat = item.get(lang)
        rec = text.get(item['ref'])
        if not pat:
            continue
        if not rec or not rec.get('text'):
            absent.append(item['ref'])
            continue
        checked += 1
        (kept if re.search(pat, rec['text'], re.I) else missed).append(item['ref'])
    return {'method': 'automatic lexical check; a person reads each miss', 'set_version': gt['version'],
            'checked': checked, 'kept': len(kept), 'share_kept': round(len(kept) / checked, 4) if checked else None,
            'missed_refs': missed, 'absent_refs': absent}


def human_reviews(tid, set_name, gt=None):
    gt = gt or textio.load_json(set_name + '.json')
    ids = {i['id'] for i in gt['items']}
    path = os.path.join(textio.REVIEWS, tid + '.json')
    answers = {}
    if os.path.exists(path):
        with open(path, encoding='utf8') as f:
            for a in json.load(f).get('reviews', []):
                if a.get('item') in ids and a.get('answer') in ('yes', 'no', 'ambiguous', 'na'):
                    answers.setdefault(a['item'], []).append(a)
    # each reviewer's latest answer counts; an item where reviewers' latest answers differ is listed under
    # reviewers_disagree and not counted under any answer, so the counts never add up to more than 'answered'
    counts = {'yes': 0, 'no': 0, 'ambiguous': 0, 'na': 0}
    disagree, said_no = [], []
    for item, lst in answers.items():
        latest = {}
        for a in lst:
            latest[a.get('reviewer', '')] = a['answer']
        vals = set(latest.values())
        if 'no' in vals:
            said_no.append(item)
        if len(vals) > 1:
            disagree.append(item)
        else:
            counts[vals.pop()] += 1
    return {
        'method': 'human review only; no automatic verdict exists for this dimension',
        'set_version': gt['version'],
        'items': len(ids),
        'answered': len(answers),
        'unrated': len(ids) - len(answers),
        'status': 'unrated' if not answers else ('complete' if len(answers) == len(ids) else 'partial'),
        'answers': counts,
        'items_answered_no': sorted(said_no),
        'reviewers_disagree': sorted(disagree),
    }


def answered_by(tid, passage):
    """{(item, reviewer)} of the passage checks answered for a text."""
    path = os.path.join(textio.REVIEWS, tid + '.json')
    if not os.path.exists(path):
        return set()
    ids = {i['id'] for i in passage_checks.load(passage)['items']}
    with open(path, encoding='utf8') as f:
        return {(a['item'], a.get('reviewer')) for a in json.load(f).get('reviews', []) if a.get('item') in ids}


def unrated(what):
    return {'status': 'unrated', 'method': 'human', 'what': what}


def run_one(tid, db, texts_dir):
    meta = textio.load_target(tid)
    path = textio.text_path(tid, texts_dir)
    if not os.path.exists(path):
        raise FileNotFoundError('%s: text not found at %s (see bench/FORMAT.md)' % (tid, path))
    text = textio.load_text(path)
    read = readability_block(meta, text)
    cov = faithfulness.verse_coverage(text, meta.get('scope'))
    adds = faithfulness.marked_additions(text)
    align_v = (meta.get('alignment') or {}).get('ows_version')
    if align_v:
        align = faithfulness.alignment_coverage(align_v, db)
        _, passages = sample_passages()
        sample_refs = {r for p in passages for r in p['refs']}
        s = faithfulness.alignment_coverage(align_v, db, only=sample_refs, worst=0)
        align['sample_share'] = s.get('share')
    else:
        align = {'status': 'not measured', 'share': None,
                 'reason': 'no open word-level alignment of this text to the Greek is available to the benchmark'}
    if align_v:
        omit = faithfulness.omission_pointers(align_v, db)
        bracket = faithfulness.bracketed_additions(align_v, db)
    else:
        omit = {'status': 'not measured', 'reason': 'needs an open word alignment to the Greek'}
        bracket = {'status': 'not measured', 'share': None}
    lengths = faithfulness.length_ratio_pointers(text, meta['language'], db)
    lang_scores = read['sample'].get('all') or {}
    result = {
        'id': tid,
        'name': meta['name'],
        'language': meta['language'],
        'kind': meta.get('kind', 'translation'),
        'year': meta['year'],
        'licence': meta['licence'],
        'can_publish_text': meta['can_publish_text'],
        'engine_version': ENGINE_VERSION,
        'run_date': datetime.date.today().isoformat(),
        'input': {'verses': len(text), 'sha256': sha256(path), 'text_source': meta.get('text_source')},
        'groundtruth_sha256': {os.path.basename(g): sha256(g)
                               for g in sorted(glob.glob(os.path.join(textio.GROUNDTRUTH, '*.json')))},
        'dimensions': {
            'readability': read,
            'usability': {
                'automatic': {
                    'verse_numbering_complete_NT': cov['NT']['share'],
                    'verse_numbering_complete_OT': cov['OT']['share'],
                    'marks_added_words': adds['status'] == 'measured',
                    'open_text_licence': meta['can_publish_text'],
                    'machine_readable_source': bool(meta.get('source_url')),
                },
                'human': unrated('layout, footnotes, cross references, study helps, availability in print and app'),
            },
            'original_context': {
                'context_markers': context_markers(meta, text),
                'human': unrated('history, names and setting kept and made visible (not removed); notes explain'),
            },
            'target_context': {
                'automatic': {
                    'archaic_form_share': lang_scores.get('archaic_form_share'),
                    'classical_markers_per_100_sentences': lang_scores.get('classical_markers_per_100_sentences'),
                },
                'human': unrated('natural for its readers today: idiom, register, terms a reader of this culture knows'),
            },
            'possible_heresy': {
                'creeds': human_reviews(tid, 'creeds'),
                'offense_of_the_cross': human_reviews(tid, 'cross'),
                'note': 'Points people at verses to check. It never replaces church discernment and is never a score.',
            },
            'faithfulness': {
                'verse_coverage': cov,
                'marked_additions': adds,
                'alignment_coverage': align,
                'omission_pointers': omit,
                'bracketed_additions': bracket,
                'length_ratio_pointers': lengths,
                'human': unrated('nothing added and nothing left out against the Greek and Hebrew, verse by verse'),
            },
        },
    }
    for passage in meta.get('passage_checks', []):
        block = human_reviews(tid, 'passage', passage_checks.load(passage))
        block['set_status'] = passage_checks.load(passage)['status']
        result['dimensions']['faithfulness'].setdefault('passage_checks', {})[passage] = block
    if meta.get('dialect'):
        dialect_block = {'mixing': dialect.mixing(text, dialect.load_dialect(meta['dialect'])),
                         'naturalness': dialect.naturalness(tid, text)}
        std = meta.get('standard_target')
        if std:
            dialect_block['meaning_agreement'] = {
                'method': 'human only: one person answers the same passage checks for this text and for the standard text; only items the same person answered for both can be compared',
                'standard_target': std,
                'this_text': {p: human_reviews(tid, 'passage', passage_checks.load(p))['answered'] for p in meta.get('passage_checks', [])},
                'standard_text': {p: human_reviews(std, 'passage', passage_checks.load(p))['answered'] for p in meta.get('passage_checks', [])},
                'answered_for_both_by_the_same_person': {p: len(answered_by(tid, p) & answered_by(std, p)) for p in meta.get('passage_checks', [])}}
        result['dimensions']['target_context']['dialect'] = dialect_block
    return result


def _g(d, *path):
    for p in path:
        if not isinstance(d, dict):
            return None
        d = d.get(p)
    return d


def _length_outliers(lr):
    if not isinstance(lr, dict) or lr.get('status') != 'measured':
        return None
    return lr['verses_below_z_minus3'] + lr['verses_above_z_3']


def summary_row(r):
    d = r['dimensions']
    rd = d['readability']
    nt = _g(rd, 'sample', 'NT') or {}
    ot = _g(rd, 'sample', 'OT') or {}
    cov = d['faithfulness']['verse_coverage']
    row = {
        'id': r['id'], 'name': r['name'], 'language': r['language'], 'kind': r['kind'],
        'can_publish_text': r['can_publish_text'],
        'scope': 'full' if cov.get('scope') in (None, 'every book present') else 'partial (%d verses)' % (
            cov['OT']['expected_verses'] + cov['NT']['expected_verses']),
        'coverage_NT': cov['NT']['share'], 'coverage_OT': cov['OT']['share'],
        'sample_verses': '%d/%d' % (rd['sample_coverage']['verses_present'], rd['sample_coverage']['verses_in_sample']),
        'context_markers_kept': _g(d, 'original_context', 'context_markers', 'share_kept'),
        'marked_additions_share': d['faithfulness']['marked_additions']['share'],
        'alignment_coverage': d['faithfulness']['alignment_coverage'].get('share'),
        'unlinked_content_share': _g(d, 'faithfulness', 'omission_pointers', 'unlinked_share'),
        'length_outlier_verses': _length_outliers(d['faithfulness'].get('length_ratio_pointers')),
        'creed_checks': '%s (%d/%d answered)' % (d['possible_heresy']['creeds']['status'],
                                                 d['possible_heresy']['creeds']['answered'],
                                                 d['possible_heresy']['creeds']['items']),
        'cross_checks': '%s (%d/%d answered)' % (d['possible_heresy']['offense_of_the_cross']['status'],
                                                 d['possible_heresy']['offense_of_the_cross']['answered'],
                                                 d['possible_heresy']['offense_of_the_cross']['items']),
    }
    lang = r['language'].split('-')[0]
    if lang == 'en':
        for k, src in (('NT', nt), ('OT', ot)):
            row['fk_grade_%s' % k] = src.get('flesch_kincaid_grade')
            row['words_per_sentence_%s' % k] = src.get('words_per_sentence')
            row['rare_word_share_%s' % k] = src.get('rare_word_share')
            row['archaic_share_%s' % k] = src.get('archaic_form_share')
    elif lang == 'ja':
        for k, src in (('NT', nt), ('OT', ot)):
            row['kanji_ratio_%s' % k] = src.get('kanji_ratio')
            row['chars_per_sentence_%s' % k] = src.get('chars_per_sentence')
            row['non_joyo_share_%s' % k] = src.get('non_joyo_kanji_share')
            row['classical_per_100_%s' % k] = src.get('classical_markers_per_100_sentences')
            rf = src.get('run_features') or {}
            row['kanji_run_%s' % k] = rf.get('mean_kanji_run')
            row['tooten_per_sentence_%s' % k] = rf.get('tooten_per_sentence')
            row['tateisi_rs_%s' % k] = rf.get('tateisi_rs_relative')
    return row


def dialect_lines(results):
    """A table of its own for home-language texts: counts beside each other, no share, no score, no order."""
    rs = [r for r in results if _g(r, 'dimensions', 'target_context', 'dialect')]
    if not rs:
        return []
    out = ['## Home-language texts', '', 'Pointers are places for a speaker to look at. Naturalness is answered by speakers only. Nothing here is added up.', '',
           '| id | dialect | verses | forms of another place | caricature pointers | respect pointers | speakers | verses a speaker answered | '
           'passage checks answered (this text / standard text) |', '|' + '---|' * 9]
    for r in rs:
        d = r['dimensions']['target_context']['dialect']
        c, n, m = d['mixing']['count_by_kind'], d['naturalness'], d.get('meaning_agreement')
        agree = '; '.join('%s %d / %d' % (p, m['this_text'][p], m['standard_text'][p]) for p in m['this_text']) if m else 'no standard text named'
        out.append('| %s | %s | %d | %d | %d | %d | %d (%s) | %d of %d | %s |' % (
            r['id'], d['mixing']['dialect'], d['mixing']['verses_read'], c['other-place'], c['caricature'], c['respect'],
            n['speakers'], n['status'], n['verses_answered'], n['verses'], agree))
    return out + ['']


PERCENT = ('coverage', 'share', 'ratio', 'kept')


def _f(v, col=''):
    if v is None:
        return 'n/a'
    if isinstance(v, bool):
        return 'yes' if v else 'no'
    if isinstance(v, (int, float)) and any(k in col for k in PERCENT):
        return '%.1f%%' % (100 * v)
    if isinstance(v, float):
        return '%.1f' % v
    return str(v)


def write_summary(results_dir):
    results = []
    for p in sorted(glob.glob(os.path.join(results_dir, '*.json'))):
        if os.path.basename(p) == 'summary.json':
            continue
        with open(p, encoding='utf8') as f:
            results.append(json.load(f))
    rows = [summary_row(r) for r in results]
    summary = {
        'engine_version': ENGINE_VERSION,
        'generated': datetime.date.today().isoformat(),
        'note': ('Scores are shown side by side, never added into one number: each dimension is a trade-off a reader '
                 'or a church weighs. Compare readability only within one language and one testament, on the '
                 'fixed passage sample. Human-rated parts are marked unrated until people answer them. Coverage of a partial text is '
                 'counted against its declared scope.'),
        'targets': rows,
    }
    with open(os.path.join(results_dir, 'summary.json'), 'w', encoding='utf8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    lines = ['# Biblical Benchmark: summary', '',
             'Engine %s, generated %s. Scores and references only; see bench/RUBRIC.md for every method.' % (
                 ENGINE_VERSION, summary['generated']), '', summary['note'], '']
    for lang, cols in (('en', ['fk_grade_NT', 'words_per_sentence_NT', 'rare_word_share_NT', 'archaic_share_NT',
                                'fk_grade_OT', 'rare_word_share_OT']),
                       ('ja', ['kanji_ratio_NT', 'chars_per_sentence_NT', 'non_joyo_share_NT', 'classical_per_100_NT',
                                'kanji_ratio_OT', 'non_joyo_share_OT', 'kanji_run_NT', 'tooten_per_sentence_NT',
                                'tateisi_rs_NT'])):
        rs = [r for r in rows if r['language'].split('-')[0] == lang]
        if not rs:
            continue
        head = ['id', 'scope', 'coverage_NT', 'coverage_OT', 'sample_verses'] + cols + [
            'context_markers_kept', 'marked_additions_share', 'alignment_coverage', 'unlinked_content_share',
            'length_outlier_verses', 'creed_checks', 'cross_checks']
        lines += ['## %s' % {'en': 'English', 'ja': 'Japanese'}[lang], '',
                  '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
        for r in rs:
            lines.append('| ' + ' | '.join(_f(r.get(h), h) for h in head) + ' |')
        lines.append('')
    lines += dialect_lines(results)
    with open(os.path.join(results_dir, 'summary.md'), 'w', encoding='utf8') as f:
        f.write('\n'.join(lines))
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser(description='Run the Biblical Benchmark on one or more targets.')
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--db', default=os.path.join(textio.ROOT, 'data', 'ows.sqlite'))
    ap.add_argument('--texts', default=textio.TEXTS)
    ap.add_argument('--results', default=textio.RESULTS)
    a = ap.parse_args(argv)
    ids = a.ids
    if a.all:
        ids = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(textio.TARGETS, '*.json'))
                     if os.path.exists(textio.text_path(os.path.basename(p)[:-5], a.texts)))
    if not ids:
        ap.error('give target ids or --all')
    os.makedirs(a.results, exist_ok=True)
    for tid in ids:
        r = run_one(tid, a.db, a.texts)
        with open(os.path.join(a.results, tid + '.json'), 'w', encoding='utf8') as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        print('%-8s done (%d verses)' % (tid, r['input']['verses']))
    write_summary(a.results)
    print('summary -> %s' % os.path.join(a.results, 'summary.md'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
