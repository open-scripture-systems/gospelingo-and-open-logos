# Benchmark results, December 2026: ten passages

Written 2026-12-05. Open texts and this project's machine drafts only. No licensed text (ESV, NIV, NLT, NET,
STEPANO) was read or scored; why is in [licensed-versions.md](licensed-versions.md).

Until now the benchmark compared texts on one passage at a time (John 3:16-21, John 1:1-18). This run scores ten
passages that each test something different, with the scorers that already existed: chrF closeness between texts
(`bench/text/engine/similarity.py`), readability (`bench/text/engine/readability.py`) and, for the New Testament,
length per Greek word (the NA28 count behind `faithfulness.length_ratio_pointers`). No new metric was made.

- Passages and why each was chosen: [bench/groundtruth/passages-wide.json](../../bench/groundtruth/passages-wide.json)
- Every number, passage by passage: [bench/text/results/wide/passages-wide.md](../../bench/text/results/wide/passages-wide.md)
  (and `.json`, with the sha256 of each input file)
- To run it again: `python3 -m bench.text.wide --texts DIR` (see [bench/README.md](../../bench/README.md))

## The passages, and where they come from

Reuse before inventing: six of the ten come from a published test set or a published list of hard cases (Ruth,
Genesis 5, Numbers 15, Psalm 18, Acts 14, Romans 3), two from published discussion of one debated verse (Isaiah 7,
John 1), and two are the passages of this project's machine drafts. The sources were found and read by a research
subagent of the session that wrote this page; that session did not re-read them (listed as relayed in
[docs/RESEARCH.md](../RESEARCH.md)).

| Passage | Tests | Named by |
|---|---|---|
| Ruth 1:1-14 | Old Testament story: names, kinship, dialogue | Test book in the eBible corpus paper ([Akerman et al. 2023](https://arxiv.org/abs/2304.09919)) and on an [NLLB fine-tune card](https://huggingface.co/DavidCBaines/ebible_m2o-nllb600m-nde) |
| Genesis 5:6-20 | names and exact numbers | unfoldingWord translationAcademy v24, Numbers ([PDF](https://cdn.door43.org/en/ta/v24/pdf/en_ta_v24.pdf)) |
| Numbers 15:1-10 | law with units and fractions | translationAcademy, Fractions; an eBible test book |
| Psalm 18:43-50 | poetry and metaphor | translationAcademy, Metaphor; an eBible test book |
| Isaiah 7:10-17 | prophecy with a debated word (*almah*, 7:14) | [Isaiah 7:14](https://en.wikipedia.org/wiki/Isaiah_7:14) and its sources; a creed check |
| Acts 14:8-18 | New Testament story with names of gods | translationAcademy, Names |
| Romans 3:21-31 | a chain of argument; *pistis Christou* (3:22) | eBible test book; [Dixon 2020](https://thescholarship.ecu.edu/handle/10342/8697) |
| John 1:1-18 | a hard verse: only God or only Son (1:18) | [UBS TIPs on John 1:18](https://tips.translation.bible/story/translation-commentary-on-john-118/); creed checks |
| Mark 1:1-15 | gospel story | the passage the English and Japanese pilot drafts cover |
| John 3:14-21 | gospel | the passage of the labelled Nagoya and West Mikawa drafts |

No published Bible test set was found from ETEN, Serval or Scripture Forge, and SIL AQuA and Greek Room name no test
passages. Amos 4 (an eBible test book) was left out because Isaiah 7 already covers prophecy.

## The one table

chrF of the first text scored against the second, 0 to 100, where 100 is the same wording. FK is the Flesch-Kincaid
grade of the passage alone. A dash means the text has no verse there (ULT and UST are New Testament only; the drafts
cover only their own passages).

| Passage | Genre | KJV vs ASV | WEB vs BSB | KJV vs BSB | UST vs BSB | Freedom vs Kougo | Bungo vs Kougo | Machine draft vs its closest open text | FK grade BSB / WEB / KJV |
|---|---|---|---|---|---|---|---|---|---|
| Rut.1.1-14 | narrative | 88.2 | 55.7 | 51.5 | - | 33.6 | 16.6 | - | 6.0 / 4.6 / 6.9 |
| Gen.5.6-20 | genealogy | 93.0 | 57.8 | 36.0 | - | 39.1 | 29.5 | - | 5.4 / 7.0 / 16.2 |
| Num.15.1-10 | law | 71.1 | 57.6 | 47.2 | - | 25.4 | 21.7 | - | 15.3 / 24.4 / 15.9 |
| Psa.18.43-50 | poetry | 71.2 | 58.9 | 46.6 | - | 25.4 | 14.9 | - | 5.9 / 4.2 / 7.8 |
| Isa.7.10-17 | prophecy | 86.0 | 55.6 | 43.3 | - | 34.9 | 18.4 | - | 6.3 / 5.3 / 8.7 |
| Act.14.8-18 | narrative | 77.4 | 55.7 | 47.8 | 40.2 | 35.7 | 16.0 | - | 6.8 / 9.6 / 10.4 |
| Rom.3.21-31 | epistle | 67.4 | 67.2 | 49.5 | 28.6 | 33.5 | 19.5 | - | 5.1 / 5.8 / 6.8 |
| Jhn.1.1-18 | gospel | 79.3 | 68.4 | 52.1 | 37.4 | 34.9 | 17.6 | English pilot 75.2 (ULT); Japanese pilot 45.0 (Freedom) | 4.4 / 3.7 / 5.4 |
| Mrk.1.1-15 | gospel | 79.8 | 62.7 | 58.2 | 36.4 | 46.0 | 22.5 | English pilot 77.1 (ULT); Japanese pilot 50.0 (Freedom) | 6.4 / 6.5 / 10.7 |
| Jhn.3.14-21 | gospel | 80.1 | 57.5 | 53.2 | 36.1 | 36.4 | 15.1 | Nagoya 27.6, West Mikawa 28.2 (both Freedom) | 9.5 / 7.3 / 9.9 |

Texts: BSB, WEB, KJV, ASV, ULT and UST in English; the Kougo-yaku (Kougo), the Meiji-Taisho Bungo-yaku (Bungo) and
the Japanese Freedom Bible (Freedom) in Japanese; and four machine drafts of this project (the English and Japanese
pilot drafts, and the labelled Nagoya and West Mikawa drafts). English and Japanese are never compared with each other.

## What the numbers show

- **Family lines.** The ASV is a revision of the KJV, and the two are the closest English pair in eight of the ten
  passages (67 to 93 in either direction). The genealogy is highest (93.0) because a fixed pattern of names and
  numbers leaves little to change. In Psalm 18 and Romans 3 the ASV is closer to the WEB, its own modern revision
  (75.4 and 72.0), than to the KJV (73.1 and 69.6).
- **Literal and meaning-based texts come apart.** UST, written to give the meaning in plain words, is 19 to 40
  against the BSB in either direction, and uses 1.7 to 2.9 English words per Greek word where the others use 1.1 to
  1.5. Romans 3, the densest argument, is where it moves furthest (28.6 and 18.6, 2.89 words per Greek word).
- **The genre changes the numbers.** In Numbers 15 every English text has long law sentences (FK 15 to 34; the ASV's
  34.1 comes from having only three sentence-ending marks in ten verses); in the narratives and the gospels the same
  texts sit at 4 to 11.
- **The Japanese texts are further apart than the English ones.** Kougo and Freedom are 25 to 47 against each
  other, and Bungo, in classical Japanese, 15 to 34 against Kougo. Character n-grams of two different scripts and
  styles overlap less, so a Japanese chrF cannot be read on the English scale.
- **The two dialect drafts are close to each other (70.2 and 67.1) and far from standard Japanese (23 to 28).**
  Both were made by the same pipeline from the same source brief, which alone would make them close, and their
  distance from Kougo and Freedom mixes dialect forms with ordinary differences in wording. Nothing here says
  whether a speaker would accept either one; that is answered only by speakers (`bench/RUBRIC.md`, naturalness).

## What the numbers do not show

- **chrF is not quality.** It measures how close two wordings are. A faithful translation that chose other words
  scores low, and a copy of a poor translation would score high against it.
- **The English pilot draft is closest to ULT (75 to 77).** The pilot was drafted in a Claude Code session from the
  Greek meaning layer (`mts/prompts/render_v1.md`, stage b), with the instruction not to imitate any copyrighted
  Bible; it was made before the separate roles of `mts/roles/roles.json`. The closeness could come from following the
  Greek word order as ULT does, from English glosses in the meaning layer, or from what the model remembers of
  published Bibles. This run did not check which, nor what that meaning layer held at the time.
- **Not every column measures the translation.** Some numbers come from the scorer:
  - Bungo's Old Testament has a sentence-ending mark in only 1 of 10,815 verses checked in this file, so its
    characters per sentence (317 to 740) and classical forms per 100 sentences (500 to 800) in the Old Testament
    passages are artefacts of the sentence counter.
  - In Genesis 5:6-20 the BSB writes numbers as digits (15 of them) and the KJV, ASV and WEB spell them out. That alone moves FK grade,
    rare-word share and chrF.
  - In Numbers 15:4-5 the Kougo and Bungo files join two verses into one; the scorer joins those verses in every text
    it compares with them, so no verse is compared with half of another.
- **No doctrine or accuracy finding.** The debated verses (Isaiah 7:14, Romans 3:22, John 1:18) are in the set so
  that a person can read them; the automatic numbers do not say how any text rendered them. The creed and cross
  checks in `bench/groundtruth/` are still unrated by people.
- **One text file per id.** BSB, WEB, KJV, ULT, UST, Kougo, Bungo and Freedom were built by this repo's importer
  (`python3 -m bench.text.engine.importers`) from `scripts/fetch_data.sh` sources; ASV (public domain) came from the
  hub's private folder. The earlier [John 1:1-18 compare](../../bench/text/results/compare/Jhn.1.1-18.md) read the
  hub's own copies of BSB, WEB and KJV, so its numbers differ from these by up to 1.5 points. The sha256 of every input
  file is in the results JSON.
- **Nothing here is on the public site.** The Translation Benchmark page exists, but numbers about named translations
  stay off it until the maintainer decides (`scripts/bench_section.py`, `SHOW_BENCH_RESULTS = False`).
