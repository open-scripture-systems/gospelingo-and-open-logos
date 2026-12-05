# Biblical Benchmark: input format (fixed 2026-11-25)

Any translation, screen adaptation or MTS draft enters the benchmark as two files.

## 1. The text: one JSONL file per translation

Path: `data/bench-texts/<id>.jsonl` (gitignored; never committed, never published).
One verse per line, UTF-8:

    {"ref": "Jhn.1.1", "text": "In the beginning was the Word, and the Word was with God, and the Word was God."}

- `ref`: `Book.Chapter.Verse`. Book codes are the repo's STEPBible codes:
  OT `Gen Exo Lev Num Deu Jos Jdg Rut 1Sa 2Sa 1Ki 2Ki 1Ch 2Ch Ezr Neh Est Job Psa Pro Ecc Sng Isa Jer Lam Ezk Dan
  Hos Jol Amo Oba Jon Mic Nam Hab Zep Hag Zec Mal`;
  NT `Mat Mrk Luk Jhn Act Rom 1Co 2Co Gal Eph Php Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jas 1Pe 2Pe 1Jn 2Jn 3Jn Jud Rev`.
  The loader also accepts OSIS names (`John.1.1`, `Matt.5.3`, `Ps.23.1`) and normalises them.
- Versification: English (KJV) chapter and verse numbers. Where Hebrew numbering differs (some Psalm titles, Mal 4,
  Joel 2-3), use the English numbers.
- `text`: the verse as a reader sees it. Plain text: no footnotes, no cross references, no headings, no markup.
- Merged verses (a translation joins Rom 3:23-24 into one sentence): put the whole text on the first ref and give the
  others `"text": ""` plus `"merged_into": "Rom.3.23"`.
- Verses a translation omits on text-critical grounds (e.g. Mat 17:21 in modern critical texts): `"text": ""` and
  `"omitted": true`. The faithfulness report lists these separately; they are not counted as errors by themselves.
- Optional `"added": [[start, end], ...]`: character spans the translator marks as added for clarity (italics in the
  KJV, brackets in the BSB). MTS drafts must use this: Rev 22:18-19, nothing added unmarked.
- Optional `"note"`: free text, ignored by scorers.

A file may cover only part of the Bible. Scorers report coverage against each ground-truth set and score only the
verses present.

## 2. Metadata: `bench/text/targets/<id>.json` (committed)

    {
      "id": "web",
      "name": "World English Bible",
      "language": "en",
      "year": 2020,
      "publisher": "eBible.org",
      "licence": "Public Domain",
      "can_publish_text": true,
      "kind": "translation",
      "source_url": "https://ebible.org/Scriptures/engwebp_vpl.zip",
      "base_text": "Majority Text NT, BHS OT",
      "notes": ""
    }

- `id`: lowercase, `[a-z0-9-]+`, same as the JSONL file name.
- `language`: BCP 47 (`en`, `ja`). Selects the readability scorer.
- `can_publish_text`: `true` only for public domain or open licences that allow redistribution. When `false`, results
  and review sheets for publication carry references and scores only, never verse text. A private review sheet with
  text may be generated locally with `--private`, into `data/bench-texts/review/`, which is also gitignored.
- `kind`: `translation`, `screen-adaptation` (bb-chosen, bb-angel-acts) or `mts-draft`.
- `text_source`: which pipeline produced the JSONL (the repo importer, a hub tool, an MTS branch). One id has one
  source; the result records it with the text's sha256.
- `base_text`: optional, the Greek/Hebrew text the translation follows, when known.
- `scope`: optional list of ranges within one chapter each (`["Jhn.1.1-18", "Mrk.1.1-15"]`) for a partial text such
  as an MTS pilot. Verse coverage is then counted against the scope, not against every book the text touches.
  (Added 2026-11-25 for the MTS pilot; the bench session wrote it into the pilot's metadata copies.)

- `dialect`: optional, the id of a file in `mts/dialects/` for a home-language text. `standard_target`: the target it is laid beside.
  `passage_checks`: list of passages in `bench/groundtruth/passages/` that people answer for it. (Added 2026-12-04.)

## 3. Output

`python3 -m bench.run <id> [<id> ...]` writes `bench/text/results/<id>.json` and `bench/text/results/summary.json`: scores,
counts and references only. No verse text from any target ever appears in `bench/text/results/`.
