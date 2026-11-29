"""Faithfulness: nothing added, nothing omitted, measured where open data allows.

Three parts, each reported separately (never blended into one number):
  verse_coverage      every expected verse (KJV versification) of each book the target contains has text
  marked_additions    share of characters the translator marks as added (italics, braces, brackets)
  alignment_coverage  share of Greek words (TAGNT, NA28 edition) that the translation's word alignment links to some
                      English word; only for translations with an open word alignment in data/ows.sqlite
"""
import math
import os
import re
import sqlite3

from . import refs, textio


# Verses printed in the Textus Receptus / KJV and absent from the critical text (NA28, SBLGNT): a translation on a
# critical base leaves them out (or brackets them) for text-critical reasons. Standard list; see e.g. the NA28
# apparatus at each place. A missing verse from this list is reported apart from other missing verses.
KNOWN_TEXT_CRITICAL = frozenset([
    'Mat.17.21', 'Mat.18.11', 'Mat.23.14', 'Mrk.7.16', 'Mrk.9.44', 'Mrk.9.46', 'Mrk.11.26', 'Mrk.15.28',
    'Luk.17.36', 'Luk.23.17', 'Jhn.5.4', 'Act.8.37', 'Act.15.34', 'Act.24.7', 'Act.28.29', 'Rom.16.24'])

_ALIGN_CACHE = {}


def _expected(books_present):
    v = textio.load_json('versification-kjv.json')['books']
    out = []
    for b in refs.BOOKS:
        if b in books_present:
            for c, n in enumerate(v[b], 1):
                out.extend(refs.fmt(b, c, i) for i in range(1, n + 1))
    return out


def verse_coverage(text, scope=None):
    """scope: optional list of ranges ('Jhn.1.1-18') the text claims to cover; default every book it touches."""
    books = {refs.parse(r)[0] for r, rec in text.items() if rec.get('text')}
    if scope:
        expected = sorted({r for rng in scope for r in refs.expand(rng)}, key=refs.sort_key)
        books = {refs.parse(r)[0] for r in expected}
    else:
        expected = _expected(books)
    have = set()
    omitted, merged = [], []
    for r, rec in text.items():
        if rec.get('text'):
            have.add(r)
        elif rec.get('merged_into'):
            have.add(r)
            merged.append(r)
        elif rec.get('omitted'):
            omitted.append(r)
    missing = [r for r in expected if r not in have and r not in omitted]
    missing_tc = [r for r in missing if r in KNOWN_TEXT_CRITICAL]
    missing = [r for r in missing if r not in KNOWN_TEXT_CRITICAL]
    extra = sorted((r for r in have if refs.parse(r)[0] in books and r not in set(expected)), key=refs.sort_key)
    out = {'scope': scope or 'every book present', 'books_present': [b for b in refs.BOOKS if b in books],
           'books_present_count': len(books)}
    for t, names in (('OT', refs.OT), ('NT', refs.NT)):
        exp = [r for r in expected if refs.parse(r)[0] in names]
        got = [r for r in exp if r in have]
        out[t] = {'books': sum(1 for b in names if b in books), 'expected_verses': len(exp), 'verses_with_text': len(got),
                  'share': round(len(got) / len(exp), 4) if exp else None}
    out['missing_known_text_critical'] = missing_tc
    out['missing_count'] = len(missing)
    out['missing_refs'] = missing[:200]
    out['omitted_refs'] = sorted(omitted, key=refs.sort_key)
    out['merged_refs'] = sorted(merged, key=refs.sort_key)
    out['extra_refs'] = extra[:50]
    return out


def marked_additions(text):
    total = added = verses = 0
    marks = False
    for rec in text.values():
        t = rec.get('text') or ''
        total += len(t)
        if 'added' in rec:
            marks = True
            spans = rec['added'] or []
            if spans:
                verses += 1
            added += sum(max(0, min(e, len(t)) - max(s, 0)) for s, e in spans)
    if not marks:
        return {'status': 'not marked', 'reason': 'this text does not mark words added by the translator', 'share': None}
    return {'status': 'measured', 'share': round(added / total, 4) if total else None, 'verses_with_additions': verses}


def alignment_coverage(version, db, only=None, worst=25):
    """version: the rendering.version name in ows.sqlite (BSB, ULT, UST). only: optional set of refs to restrict to."""
    if not db or not os.path.exists(db) or os.path.getsize(db) == 0:
        return {'status': 'not measured', 'reason': 'data/ows.sqlite not built (scripts/fetch_data.sh)', 'share': None}
    key = (os.path.abspath(db), version)
    if key not in _ALIGN_CACHE:
        con = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
        _ALIGN_CACHE[key] = con.execute(
            "SELECT w.book, w.ch, w.vs, COUNT(*), COUNT(DISTINCT r.word_id) FROM word w "
            "LEFT JOIN rendering r ON r.word_id = w.id AND r.version = ? "
            "WHERE w.editions LIKE '%NA28%' GROUP BY w.book, w.ch, w.vs", (version,)).fetchall()
        con.close()
    rows = _ALIGN_CACHE[key]
    per, tw, tl = [], 0, 0
    for b, c, v, n, linked in rows:
        ref = refs.fmt(b, c, v)
        if only is not None and ref not in only:
            continue
        tw += n
        tl += linked
        per.append((linked / n if n else 1.0, n, ref))
    if not tw:
        return {'status': 'not measured', 'reason': 'no aligned words for %s in ows.sqlite' % version, 'share': None}
    per.sort()
    return {
        'status': 'measured',
        'version': version,
        'greek_words': tw,
        'linked_words': tl,
        'share': round(tl / tw, 4),
        'verses': len(per),
        'verses_below_80pct': sum(1 for s, _, _ in per if s < 0.8),
        'lowest_verses': [{'ref': r, 'coverage': round(s, 3), 'greek_words': n} for s, n, r in per[:worst]],
    }


# ---- Pointers from the Greek (added 0.2). None of these is an error count; each lists verses for a person to read.

CONTENT_CLASSES = frozenset(['N', 'V', 'A', 'ADV'])  # TAGNT morph class: noun, verb, adjective, adverb


def _greek_rows(db):
    key = (os.path.abspath(db), 'GREEK-ROWS')
    if key not in _ALIGN_CACHE:
        con = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
        _ALIGN_CACHE[key] = con.execute(
            "SELECT id, book, ch, vs, morph FROM word WHERE editions LIKE '%NA28%'").fetchall()
        con.close()
    return _ALIGN_CACHE[key]


def greek_word_counts(db):
    """{ref: number of NA28 Greek words} for every NT verse in data/ows.sqlite."""
    out = {}
    for _id, b, c, v, _m in _greek_rows(db):
        r = refs.fmt(b, c, v)
        out[r] = out.get(r, 0) + 1
    return out


def omission_pointers(version, db, worst=25):
    """Greek content words (noun, verb, adjective, adverb) that the open word alignment of BSB, ULT or UST links to no
    English word. A pointer for a person, not an omission count: the alignments are partly machine made, the Greek
    base (NA28) differs from the one ULT/UST follow (UGNT), and a meaning-based text can carry a word inside a phrase
    linked to its neighbour."""
    if not db or not os.path.exists(db) or os.path.getsize(db) == 0:
        return {'status': 'not measured', 'reason': 'data/ows.sqlite not built (scripts/fetch_data.sh)'}
    con = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
    linked = {r[0] for r in con.execute('SELECT DISTINCT word_id FROM rendering WHERE version = ?', (version,))}
    con.close()
    if not linked:
        return {'status': 'not measured', 'reason': 'no aligned words for %s in ows.sqlite' % version}
    per = {}
    for wid, b, c, v, morph in _greek_rows(db):
        if (morph or '').split('-')[0].strip() not in CONTENT_CLASSES:
            continue
        rec = per.setdefault(refs.fmt(b, c, v), [0, 0])
        rec[0] += 1
        if wid not in linked:
            rec[1] += 1
    total = sum(n for n, _ in per.values())
    unlinked = sum(u for _, u in per.values())
    worst_rows = sorted(((u, n, r) for r, (n, u) in per.items() if u), key=lambda x: (-x[0], -x[1], x[2]))[:worst]
    return {'status': 'measured', 'version': version, 'greek_content_words': total,
            'unlinked_content_words': unlinked, 'unlinked_share': round(unlinked / total, 4) if total else None,
            'verses_with_unlinked': sum(1 for _, u in per.values() if u), 'verses': len(per),
            'most_unlinked_verses': [{'ref': r, 'unlinked': u, 'greek_content_words': n} for u, n, r in worst_rows]}


def bracketed_additions(version, db):
    """Share of the English a word alignment marks as supplied. BSB's alignment table brackets words it added for
    clarity ([This is the] record); ULT and UST carry no marks in the alignment, so they are not measured this way."""
    if version != 'BSB' or not db or not os.path.exists(db) or os.path.getsize(db) == 0:
        return {'status': 'not measured', 'share': None}
    con = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
    total = bracketed = verses = 0
    seen = set()
    for wid, eng in con.execute("SELECT word_id, english FROM rendering WHERE version = 'BSB'"):
        total += len(eng)
        inside = sum(len(m) for m in re.findall(r'\[[^\]]*\]', eng))
        bracketed += inside
    con.close()
    return {'status': 'measured', 'version': version, 'share': round(bracketed / total, 4) if total else None}


def length_ratio_pointers(text, language, db, worst=15, min_greek=5):
    """Verses whose length, per Greek word, sits far from the rest of the same text: a very short verse may leave
    something out, a very long one may add explanation. Needs no alignment, so it covers every NT text. A pointer for
    a person to read, never a finding: a translation may be tighter or looser for good reason, and a few verses differ
    in length between the Greek editions. Robust z-score on log(length / Greek words): (x - median) / (1.4826 MAD)."""
    if not db or not os.path.exists(db) or os.path.getsize(db) == 0:
        return {'status': 'not measured', 'reason': 'data/ows.sqlite not built'}
    greek = greek_word_counts(db)
    lang = (language or '').split('-')[0]
    rows = []
    for r, rec in text.items():
        t = rec.get('text') or ''
        n = greek.get(r, 0)
        if not t or n < min_greek:
            continue
        if lang == 'ja':
            size = sum(1 for c in t if c.isalnum())
        else:
            size = len(re.findall(r"[A-Za-z]+(?:['\u2019][A-Za-z]+)*", t))
        if size:
            rows.append((r, math.log(size / n), size, n))
    if len(rows) < 50:
        return {'status': 'not measured', 'reason': 'fewer than 50 New Testament verses with a Greek count'}
    vals = sorted(x[1] for x in rows)
    med = vals[len(vals) // 2]
    mad = sorted(abs(v - med) for v in vals)[len(vals) // 2] or 1e-9
    z = [(r, (v - med) / (1.4826 * mad), size, n) for r, v, size, n in rows]
    unit = 'characters' if lang == 'ja' else 'words'
    short = sorted(z, key=lambda x: x[1])[:worst]
    long_ = sorted(z, key=lambda x: -x[1])[:worst]
    return {'status': 'measured', 'unit': unit, 'verses_compared': len(rows),
            'median_per_greek_word': round(math.exp(med), 2),
            'verses_below_z_minus3': sum(1 for x in z if x[1] < -3), 'verses_above_z_3': sum(1 for x in z if x[1] > 3),
            'shortest': [{'ref': r, 'z': round(v, 1), 'size': s, 'greek_words': n} for r, v, s, n in short],
            'longest': [{'ref': r, 'z': round(v, 1), 'size': s, 'greek_words': n} for r, v, s, n in long_]}
