# open-word-study

Free, open tools for the Greek New Testament: word study, translation wheel, grammar highlighting, passage guide, verse finder and factbook. It started as a word study with a translation wheel
that shows how each occurrence of a word is rendered across several open English translations.

It is built only from open data and an original design. It is a study aid and a work in progress; it is
not a replacement for paid tools such as Logos, and it does not try to copy them.

## Run it

    scripts/fetch_data.sh                       # downloads the open sources (about 120 MB), builds data/ows.sqlite
    python3 -m unittest discover -s tests       # demo cases, counts checked against STEPBible
    PYTHONPATH=src python3 -m ows.server 8765   # JSON API on 127.0.0.1

Endpoints: `/api/guide/Jhn.1.1-18`, `/api/passage/Mat.5.1-7.29?mood=imperative`, `/api/lemma/G4637`, `/api/concordance/G1343?book=Mat`, `/api/wheel/G4637?versions=BSB,ULT,UST,TAGNT`,
`/api/verse/Jhn/1/14`, `/api/sources`.

## Demo cases

- σκηνόω (skenoo, G4637, "to tent, dwell"): 5 NT occurrences (John 1:14; Rev 7:15, 12:12, 13:6, 21:3).
  In the BSB and the ULT most of them are rendered "dwell".
- δικαιοσύνη (dikaiosyne, G1343): 92 in the NT, 7 in Matthew. δίκαιος (dikaios, G1342): 79 in the NT, 17 in Matthew.

Counts are NA28 words as tagged in STEPBible TAGNT. Some words are not aligned in every translation
(the ULT and UST follow the UGNT text, and Strong's numbering differs in places); the wheel reports
those as "unaligned" instead of hiding them.

## Data and licences

See NOTICE.md. The downloaded data and the built database are not committed.

## The tools

Public site since 2026-11-07: https://vadneyk.github.io/open-word-study-site/ (built by scripts/build_site.py into site/, published from the VadneyK/open-word-study-site repo). On the site, Grammar Lens and Passage Workbench open any New Testament chapter, Passage Companion any chapter of the Bible, and every verse reference opens the Interlinear Reader. The claude.ai pages below are the earlier private single-file builds.

| Tool | What it helps you see | Page |
|---|---|---|
| Home | Every tool in one place | https://claude.ai/artifact/DZQMQSyLy6Uje84AqijuJT |
| Greek Word Study | Any NT word: where, forms, renderings, words translated the same way | https://claude.ai/artifact/XTrBBYGzKywuQwd5xshDU4 |
| Hebrew Word Study | The same for every OT word (TAHOT, BSB) | https://claude.ai/artifact/N7yjH4Rbx35e9ZV1sufgv2 |
| Word Wheel | One word, every occurrence, a ring per translation (plus 8 design studies) | https://claude.ai/artifact/XR9MCnaRK3GbQa27DxU6c5 |
| Compare Translations | BSB, ULT and UST side by side for a New Testament verse, differences traced through the Greek (site only) | https://vadneyk.github.io/open-word-study-site/compare/ |
| Interlinear Reader | English first, the Greek or Hebrew word under each word, all 66 books (site only) | https://vadneyk.github.io/open-word-study-site/reader/ |
| Passage Companion | Cross references, translation notes, people and places for a passage | https://claude.ai/artifact/3FA5TqMvivFDkB7iEaAiFD |
| Passage Workbench | Word by word: rare and repeated words, where Greek editions differ | https://claude.ai/artifact/Sa7v75WN1EfVS7wZkeCEVp |
| Grammar Lens | Color commands, aorists or one word through a passage | https://claude.ai/artifact/SUmSbQ8Egvny9JbwyHwNck |
| Verse Finder | Verses meeting several conditions: words, people, places, grammar | https://claude.ai/artifact/XeddsR4NtNhiVW4j2Xvbww |
| Factbook | NT people, places and things, with every mention and their Greek names | https://claude.ai/artifact/B9YXty85PkdBk2zwY6mVeT |

All design-study variants of the wheel are listed in frontends/ARTIFACTS.md.

## Rebuilding the pages

    PYTHONPATH=src python3 -m ows.build
    for s in export_demo export_passages export_guides export_lexicon export_hlexicon export_factbook export_browser export_passage_guides export_reader export_compare export_lens export_workbench export_companion export_japanese; do python3 scripts/$s.py; done
    python3 scripts/build_pages.py
    python3 scripts/build_variants.py && mv frontends/wheel/dist/base.html frontends/wheel/dist/index.html

Pages are single self-contained HTML files with the data inlined. Keep each under about 4.5 MB (larger uploads
time out); the Hebrew lexicon uses a compact encoding for that reason.

## Japanese word study (Mark and John)

The Greek Word Study shows, below the English rings, how the Freedom Bible, 口語訳 and 文語訳 render the word in Mark and John,
with every verse (`#G2112/ja` opens it). Renderings come from a small seed glossary (`data/ja-seed-glossary.tsv`) matched letter
for letter in each verse, so they are automatic and unchecked. `scripts/export_japanese.py` builds `frontends/ja-lexicon.json`;
`scripts/jpnm_rendering_flags.py` lists Freedom Bible verses where a key term departs from its usual rendering, as candidate
review rows. Research: `research/japanese-word-study-research.md`.

## Checks

- `python3 -m unittest discover -s tests`: 90 tests, counts checked against STEPBible TAGNT and TAHOT.
- Every page was checked at 375 px and in dark mode, and with axe (WCAG 2 A and AA): 0 violations on 2026-11-07.
