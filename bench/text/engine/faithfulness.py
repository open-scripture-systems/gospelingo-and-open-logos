"""Faithfulness: nothing added, nothing omitted, measured where open data allows.

Three parts, each reported separately (never blended into one number):
  verse_coverage      every expected verse (KJV versification) of each book the target contains has text
  marked_additions    share of characters the translator marks as added (italics, braces, brackets)
  alignment_coverage  share of Greek words (TAGNT, NA28 edition) that the translation's word alignment links to some
                      English word; only for translations with an open word alignment in data/ows.sqlite
"""
import os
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
