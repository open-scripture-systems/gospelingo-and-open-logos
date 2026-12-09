"""The 27 New Testament books for the Freedom Bible (jpnm) review scripts, in one table.

Key: the USFM code (MRK, JHN, ...), used in data/jpnm-review/<KEY>-<ch>.md and the findings files.
Each entry: the jpnm USFM file name (eBible.org numbering), the Robinson-Pierpont CSV name (byztxt, editions/rp2018-2023,
which writes PHP, JAM, 1JO), the World English Bible VPL code (which writes PHI), the OSIS name used by the 口語訳 OSIS file,
the STEPBible TAGNT code and the English name. OSIS, TAGNT and English come from scripts/workspace_books.py, so the
book names are kept in one place.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import workspace_books  # noqa: E402

# USFM, RP, WEB, in canonical order (the order of workspace_books.BOOKS)
CODES = [("MAT", "MAT", "MAT"), ("MRK", "MAR", "MAR"), ("LUK", "LUK", "LUK"), ("JHN", "JOH", "JOH"),
         ("ACT", "ACT", "ACT"), ("ROM", "ROM", "ROM"), ("1CO", "1CO", "1CO"), ("2CO", "2CO", "2CO"),
         ("GAL", "GAL", "GAL"), ("EPH", "EPH", "EPH"), ("PHP", "PHP", "PHI"), ("COL", "COL", "COL"),
         ("1TH", "1TH", "1TH"), ("2TH", "2TH", "2TH"), ("1TI", "1TI", "1TI"), ("2TI", "2TI", "2TI"),
         ("TIT", "TIT", "TIT"), ("PHM", "PHM", "PHM"), ("HEB", "HEB", "HEB"), ("JAS", "JAM", "JAM"),
         ("1PE", "1PE", "1PE"), ("2PE", "2PE", "2PE"), ("1JN", "1JO", "1JO"), ("2JN", "2JO", "2JO"),
         ("3JN", "3JO", "3JO"), ("JUD", "JUD", "JUD"), ("REV", "REV", "REV")]

BOOKS = {}
for n, ((usfm, rp, web), row) in enumerate(zip(CODES, workspace_books.BOOKS)):
    tag, osis, en = row[0], row[1], row[2]
    BOOKS[usfm] = {"usfm": "%d-%sjpnm.usfm" % (70 + n, usfm), "rp": rp + ".csv", "web": web, "osis": osis,
                   "tag": tag, "en": en, "slug": en.lower().replace(" ", "-")}
