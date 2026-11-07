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
