"""Book codes and verse references for the Biblical Benchmark.

Canonical form: STEPBible codes as the rest of the repo uses them, `Jhn.1.1`.
OSIS names (`John.1.1`) and USFM codes (`JHN`) are accepted and normalised.
"""
import re

OT = ['Gen', 'Exo', 'Lev', 'Num', 'Deu', 'Jos', 'Jdg', 'Rut', '1Sa', '2Sa', '1Ki', '2Ki', '1Ch', '2Ch', 'Ezr',
      'Neh', 'Est', 'Job', 'Psa', 'Pro', 'Ecc', 'Sng', 'Isa', 'Jer', 'Lam', 'Ezk', 'Dan', 'Hos', 'Jol', 'Amo',
      'Oba', 'Jon', 'Mic', 'Nam', 'Hab', 'Zep', 'Hag', 'Zec', 'Mal']
NT = ['Mat', 'Mrk', 'Luk', 'Jhn', 'Act', 'Rom', '1Co', '2Co', 'Gal', 'Eph', 'Php', 'Col', '1Th', '2Th', '1Ti',
      '2Ti', 'Tit', 'Phm', 'Heb', 'Jas', '1Pe', '2Pe', '1Jn', '2Jn', '3Jn', 'Jud', 'Rev']
BOOKS = OT + NT
ORDER = {b: i for i, b in enumerate(BOOKS)}

OSIS = ['Gen', 'Exod', 'Lev', 'Num', 'Deut', 'Josh', 'Judg', 'Ruth', '1Sam', '2Sam', '1Kgs', '2Kgs', '1Chr', '2Chr',
        'Ezra', 'Neh', 'Esth', 'Job', 'Ps', 'Prov', 'Eccl', 'Song', 'Isa', 'Jer', 'Lam', 'Ezek', 'Dan', 'Hos',
        'Joel', 'Amos', 'Obad', 'Jonah', 'Mic', 'Nah', 'Hab', 'Zeph', 'Hag', 'Zech', 'Mal',
        'Matt', 'Mark', 'Luke', 'John', 'Acts', 'Rom', '1Cor', '2Cor', 'Gal', 'Eph', 'Phil', 'Col', '1Thess',
        '2Thess', '1Tim', '2Tim', 'Titus', 'Phlm', 'Heb', 'Jas', '1Pet', '2Pet', '1John', '2John', '3John', 'Jude',
        'Rev']
USFM = ['GEN', 'EXO', 'LEV', 'NUM', 'DEU', 'JOS', 'JDG', 'RUT', '1SA', '2SA', '1KI', '2KI', '1CH', '2CH', 'EZR',
        'NEH', 'EST', 'JOB', 'PSA', 'PRO', 'ECC', 'SNG', 'ISA', 'JER', 'LAM', 'EZK', 'DAN', 'HOS', 'JOL', 'AMO',
        'OBA', 'JON', 'MIC', 'NAM', 'HAB', 'ZEP', 'HAG', 'ZEC', 'MAL',
        'MAT', 'MRK', 'LUK', 'JHN', 'ACT', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI',
        '2TI', 'TIT', 'PHM', 'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'REV']

_ALIAS = {}
for _codes in (BOOKS, OSIS, USFM):
    for _b, _c in zip(BOOKS, _codes):
        _ALIAS[_c.lower()] = _b
# Common extra spellings seen in open files.
_ALIAS.update({'mar': 'Mrk', 'joh': 'Jhn', 'eze': 'Ezk', 'joe': 'Jol', 'nah': 'Nam', 'sol': 'Sng',
               'psalm': 'Psa', 'psalms': 'Psa', 'phi': 'Php', 'jdt': None})

REF_RE = re.compile(r'^\s*([1-3]?[A-Za-z]+)[.\s](\d+)[.:](\d+)\s*$')


def book_code(name):
    """Return the canonical STEPBible code, or None for books outside the 66 (apocrypha, unknown)."""
    return _ALIAS.get(str(name).strip().lower())


def parse(ref):
    """'John.1.1' / 'Jhn.1.1' / 'JHN 1:1' -> ('Jhn', 1, 1). Raises ValueError."""
    m = REF_RE.match(ref)
    if not m:
        raise ValueError('not a verse reference: %r' % ref)
    b = book_code(m.group(1))
    if not b:
        raise ValueError('unknown book: %r' % ref)
    return b, int(m.group(2)), int(m.group(3))


def norm(ref):
    b, c, v = parse(ref)
    return '%s.%d.%d' % (b, c, v)


def fmt(b, c, v):
    return '%s.%d.%d' % (b, c, v)


def testament(ref):
    return 'NT' if parse(ref)[0] in NT else 'OT'


def sort_key(ref):
    b, c, v = parse(ref)
    return ORDER[b], c, v


def expand(rng):
    """'Jhn.1.1-5' -> list of refs within one chapter; 'Jhn.1.1' -> [it]. 'Rom.3.23-26' style only."""
    m = re.match(r'^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)(?:-(\d+))?$', rng.strip())
    if not m:
        raise ValueError('not a range: %r' % rng)
    b = book_code(m.group(1))
    if not b:
        raise ValueError('unknown book: %r' % rng)
    c, v1 = int(m.group(2)), int(m.group(3))
    v2 = int(m.group(4) or v1)
    return [fmt(b, c, v) for v in range(v1, v2 + 1)]
