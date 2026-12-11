# A partial Strong's concordance for the learning app

`strongs.tsv` holds, for every Strong's number in the 21 verses of the five Reading units of Gospelingo (/learn/), the
word or words each Bible of the app uses for it. It was made on 2026-12-10 for the verse units of any pair of languages
(scripts/learn_pairs.py): where both languages of a pair have a word for a number in a verse, the app teaches that word,
with the learner's own Bible's word as its meaning. It is partial on purpose: only the verses the units use.

## Columns

| Column | What it holds | Source | Licence |
|---|---|---|---|
| ref | The verse, as the app names it (Gen.1.1, Jhn.3.16) | | |
| strong | The Strong's number, G for Greek and H for Hebrew | Berean interlinear tables; the Palabra de Dios para ti file | |
| original | The Greek or Hebrew word (Nestle base Greek, Westminster Leningrad Codex Hebrew) | Berean interlinear tables, https://berean.bible (data/raw/bsb.tsv) | Public domain |
| en | The Berean Standard Bible words for that number, " \| " between renderings | Berean interlinear tables, BSB version column | Public domain |
| es | The Palabra de Dios para ti words tagged with that number; words next to each other with one number are one rendering | eBible.org spapddpt USFM (\w word\|strong="G1"\w* tags), https://ebible.org/spapddpt/copr.htm | CC BY 4.0, copyright © 2020 Asociacion Biblica Latinoamericana |
| ja | Empty | | |
| zh | Empty | | |
| ur | Empty | | |

The file is shared under CC BY-SA 4.0, since it holds words of these Bibles. Credit the Berean Standard Bible (public
domain) and "The Holy Bible in Spanish, Palabra de Dios para ti translation, copyright © 2020 Asociacion Biblica
Latinoamericana". The Asociacion Biblica Latinoamericana does not necessarily endorse this file.

## How it was built

`python3 scripts/learn_pairs.py --refresh` (needs data/raw, see scripts/fetch_data.sh):

1. The verse list is EN_UNITS in scripts/learn_pack.py.
2. English: every row of bsb.tsv in those verses with a Strong's number and a BSB rendering ("-", "vvv" and empty
   renderings left out, brackets taken off).
3. Spanish: every word of the verse in the USFM file that carries a strong attribute. Words without one are left out.
4. Rows are joined on the verse and the number. Nothing is matched by meaning, spelling or guess.

The app leaves out grammar words (articles, conjunctions, prepositions, pronouns, particles: STOP in learn_pairs.py), and
a word is taught only where its form stands in the verse as a whole word.

## Coverage (2026-12-10)

227 rows (a verse and a number) in 21 verses.

| Language | Rows with a word | Source |
|---|---|---|
| en | 214 | Berean interlinear tables |
| es | 153 | Palabra de Dios para ti Strong's tags |
| ja | 0 | none |
| zh | 0 | none |
| ur | 0 | none |

## Gaps

- Japanese: no openly licensed Japanese text tagged with Strong's numbers was found (research/japanese-strongs-plan.md).
  The repo's Kougo-yaku alignment (data/kougo-align) links the Kougo-yaku, which the app does not show, and is a machine
  draft no person has checked; the Freedom Bible alignment (data/jpnm-align) covers only Philemon, 2 John and 3 John. Neither
  is used.
- Chinese and Urdu: the Open Chinese Contemporary Bible and Open Urdu Contemporary Version files of eBible.org carry no
  Strong's numbers, and no open alignment of them was found.
- Spanish: the Palabra de Dios para ti tags most words, not all (for example amó in John 3:16, and the divine names in
  \nd); untagged words are gaps.
- English: a few Hebrew and Greek words have no BSB rendering of their own in the tables.
- Not used, by the repo's rules: STEPANO, MACULA's Louw-Nida fields.

To fill a gap, add the words of a language from an openly licensed source tagged with Strong's numbers, keep this table
and NOTICE.md up to date, and never fill a cell by guess.
