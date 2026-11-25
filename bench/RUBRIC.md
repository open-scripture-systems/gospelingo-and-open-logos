# Biblical Benchmark (BB): rubric

Version 0.1, 2026-11-25. Draft written by an AI tool for the people who keep OSS; every method and every ground-truth
item is open to correction by them.

BB is one family with two benchmarks (Kentaro's decision, 2026-11-25) on one shared ground-truth layer
(`bench/groundtruth/`: creed and cross checkpoints, the verse reference format, the labels scripture / added /
conflicts, the human-review design):

- **BB-Text** (`bench/text/`): translations, verse by verse. Engine `bench/text/engine/`, runner
  `python3 -m bench.run`. Dimensions 1 to 6 below.
- **BB-Screen** (`bench/screen/`): screen adaptations, scene by scene. Planned; see the last section.

## Purpose and limits

BB makes the trade-offs of each translation visible: how easy it is to read, how it keeps the original setting, how
natural it is for its readers, and where it may soften or change what the creeds confess. It serves readers,
translators and churches who decide; it does not decide for them.

Bounds, from the OSS biblical check (2026-11-25) and the OSS faith statement:

1. Barriers of language and culture may be removed; the offense of the cross may not (1 Cor 1:18-25, Gal 5:11). BB
   flags renderings that soften sin, repentance, the cross, Christ alone and judgment.
2. Keep the history and make the context visible (1 Cor 15:3-8, Luke 1:1-4). Removing a historical name or custom is
   recorded as a context loss even when it reads more easily.
3. Add nothing, take nothing away (Rev 22:18-19, Deut 4:2). Faithfulness is its own dimension (below).
4. No machine heresy score. The "possible heresy" dimension is answered by people; the engine only lays verses side by
   side and points at them (1 John 4:1, Acts 17:11, Acts 15, 1 Tim 3:15).
5. Publish scores, never the text of copyrighted Bibles (Rom 13:7). Results hold numbers and verse references only.
6. No single total. The six dimensions are never added into one number: a paraphrase for new readers and a literal
   study text are good at different things, and a ranking would hide exactly the trade-off BB exists to show.

## Where BB stands among existing work, and what it reuses

Landscape scan: hub `docs/research/oss-bb/landscape-2026-11-25.md` (session bb-outreach). Tools that check one
team's draft exist (SIL AQuA, Greek Room, unfoldingWord translationCore); benchmarks that rate chatbot answers against
Christian criteria exist (Fide AI FMG-Bench, TGC, Gloo). No public, reproducible rating across finished
translations, none in Japanese, and no creed-keyed checklist applied to translation text was found. BB builds that,
and borrows the rest:

| Reused | Licence | Used for |
|---|---|---|
| FOBAI Basic Principles (2017) and UBS COTP "Quality in Bible Translation" (2023): accurate, clear, natural, acceptable | published papers, cited | BB's dimensions are mapped onto these terms (table below) instead of a new vocabulary |
| Fide AI FMG-Bench doctrine tiers (primary / secondary / tertiary) | CC BY 4.0 data and docs | every creed and cross item carries `"tier": "primary"`; only primary-tier items are checked in 0.1. Its fields map onto BB's: expected behaviours = `keep`, disallowed failure modes = `softening`, grounding anchors = `ref`. Credit: Fide AI, FMG-Bench, https://github.com/FideAI/fmg-bench |
| STEPBible TAGNT and TAHOT, and the BSB, ULT and UST word alignments already built into this repo (`src/ows/build.py`) | CC BY 4.0; public domain; CC BY-SA 4.0 | alignment coverage, Greek notes |
| unfoldingWord's {brace} marking of supplied words, KJV italics (`transChange`) | as the texts | marked additions |
| New General Service List 1.2 | CC BY-SA 4.0 | English rare-word share |
| Unicode Unihan `kJoyoKanji` (the 2010 常用漢字表) | Unicode License v3 | Japanese non-常用 share |
| Flesch-Kincaid grade and reading ease (published formulas, 1948/1975) | formulas | English readability |
| Apostles' and Nicene Creeds, Schaff, *The Creeds of Christendom* (1877) | public domain | creed checkpoints |

Built new, and why: the scorers are short stdlib Python because this repo uses no third-party packages (so no
textstat, SudachiPy or sacrebleu). sacrebleu's BLEU/chrF need a reference translation and score closeness to it,
which does not rate a finished Bible on its own terms; SudachiPy would allow Japanese word-level rarity and is the
first candidate if the stdlib rule is relaxed. jReadability (Lee and Hasebe) is the established Japanese readability
formula, but its terms are research and education only, so it is not built in. Next reuse to add, instead of writing
new code: Clear Bible MACULA and Clear Alignments (CC BY 4.0) and SIL's aligners (sil-machine: IBM 1-4, HMM,
FastAlign; MIT) for faithfulness on texts with no alignment here (WEB, KJV, JPNM); and the creed and cross checks
imported as Scripture Forge community-checking questions, so answers come back as Paratext notes (hub
`docs/research/oss-bb/paratext-scripture-forge-2026-11-25.md`). Both need the stdlib-only rule relaxed or a separate
optional step, which is Kentaro's call.

Why people, not a metric, decide at the top end: in a study of expert ratings of machine translations of Ancient
Greek prose, no automatic metric told apart the high-quality translations (arXiv 2602.24119). BB's numbers point;
human validators judge.

Mapping to the agency quality terms (provisional: the full mapping onto FOBAI 2017, UBS COTP 2023 and Biblica's 2026
AI policy is being written in the hub, `docs/research/oss-bb/quality-vocabulary-2026-11-25.md`; this table will take
its terms when it lands):

| FOBAI / UBS term | BB dimension |
|---|---|
| accurate (no distortion, best original text, historical context) | 6 faithfulness, 3 original context, 5 possible heresy |
| clear | 1 readability |
| natural | 4 target context |
| acceptable / appropriate (community use) | 2 usability, and the human parts of 4 and 5 |

## How anyone re-runs and verifies it

1. `scripts/fetch_data.sh` downloads the open sources (STEPBible TAGNT/TAHOT, BSB tables, ULT, UST, WEB, KJV,
   口語訳, 文語訳, JPNM) and builds `data/ows.sqlite`.
2. `python3 -m bench.text.engine.importers` turns them into `data/bench-texts/<id>.jsonl` (format: `bench/FORMAT.md`).
   Any other text, including a copyrighted one you own, can be put in the same format by hand.
3. `python3 -m bench.run <id> ...` writes `bench/text/results/<id>.json`, `summary.json` and `summary.md`.
4. Each result records `input.sha256` (the JSONL that was scored), `input.text_source` (which pipeline made it),
   `groundtruth_sha256` (every ground-truth file) and `engine_version`. Same hashes and engine version: same numbers. Tests: `python3 -m unittest discover -s tests`.

Reference lists shipped with the engine (`bench/text/data/`):

| File | What | Source and licence |
|---|---|---|
| `ngsl-1.2-forms.txt` | 2,809 headwords of the New General Service List 1.2, all 10,121 listed forms | Browne, Culligan, Phillips (2013), newgeneralservicelist.com, CC BY-SA 4.0 |
| `joyo-kanji-2010.txt` | 常用漢字表 (2010 Cabinet notice), 2,136 characters, plus 4 common variant forms | Unicode Unihan database, field kJoyoKanji, Unicode License v3 |
| `groundtruth/versification-kjv.json` | verses per chapter, 66 books, 31,102 verses | counted from the public-domain KJV |

## Dimension 1. Readability

**Definition.** How much effort the text asks of a reader of its language: sentence length, word length and how far
its vocabulary is from everyday words.

**Measured on** the fixed passage sample (`groundtruth/sample.json`, 24 passages, 223 verses: law, narrative,
poetry, wisdom, prophecy, gospel, epistle, apocalyptic; 122 OT and 101 NT verses), reported for all, OT, NT and by
genre. Also on the whole text, chapter by chapter, for each testament present. Sentences are counted across verse
breaks inside one passage (verses are not sentences), never across passages. A passage that ends mid-sentence counts
one more sentence.

**Compare like with like.** Readability is comparable only within one language and one testament on the sample.
Several targets have only the NT (ULT, UST here), so the summary shows NT and OT columns separately and the sample
coverage next to them.

English (automatic):
- Words: runs of letters, with an inner apostrophe kept (`God's`, `don't`).
- Sentences: a run of `.`, `!` or `?` (with any closing quote or bracket) followed by a space or the end.
- Syllables: heuristic. Count vowel groups (`a e i o u y`), minus one for a silent final `e` (not `-le`, `-ee`,
  `-ye`), minus one for a silent `-es`/`-ed` (not after t, d, s, c, z, g, x, sh, ch), at least one. It miscounts
  some words (`created` gets 2); the error is the same for every translation.
- Flesch-Kincaid grade = 0.39 x words per sentence + 11.8 x syllables per word - 15.59. Flesch reading ease is also
  reported.
- Rare-word share: share of words not found among the NGSL 1.2 forms. Proper nouns are left out: a capitalised word
  is skipped unless the same word appears in lower case somewhere in the scored text, or it starts a sentence and is
  an NGSL form. So names and the divine name LORD do not count as rare. Bias to know: NGSL is modern general English,
  so core biblical words (righteousness, covenant, sin, repent) count as rare in every translation alike, and
  archaic forms (thee, hath) count as rare, which is true for a modern reader.

Japanese (automatic):
- Characters: kanji, kana, 々 and letters or digits; punctuation and spaces are not counted. Furigana is dropped.
- Sentences: a run of `。！？` (with any closing bracket).
- Kanji ratio: kanji / characters.
- Characters per sentence.
- Non-常用 kanji share: kanji outside the 2010 常用漢字表 / all kanji. The 4 common variants Unihan maps to a 常用
  character (剥, 𠮟 and so on) count as 常用. Bias to know: 文語訳 is keyed in old character forms (旧字体: 萬, 禮),
  which are outside the list even when the word is easy, so its share is high partly for that reason.
- No Japanese word-frequency list is used: there is no public-domain list that can be shipped and checked, so a
  rare-word share for Japanese is not reported.

Human (unrated in 0.1): read-aloud tests with real readers of the target group.

## Dimension 2. Usability

**Definition.** Can a reader and a church actually use the text: find a verse, see what the translator added, quote
it, build on it, get it in a usable form.

Automatic (reported as facts, not weighted): verse numbering complete per testament (from faithfulness verse
coverage), marks added words (yes/no), open text licence (`can_publish_text`), machine-readable source known.

Human (unrated in 0.1): layout and paragraphing, footnotes, cross references, study helps, print and app availability.

## Dimension 3. Preservation of original context

**Definition.** Does the reader still meet the world the text was written in: the people, places, coins, feasts,
parties and words of Israel and the first-century church. MTS rule: keep the history, make the context visible.

Automatic: `groundtruth/context-markers.json`, 25 verses where the Greek or Hebrew names such a thing (denarius,
Passover, Pharisees, Talitha koum, Gabbatha, corban, circumcision, atonement ...). For each, a case-insensitive
pattern of the standard English and Japanese names is matched against the verse. Rule (in the file): kept means
the standard name or a transliteration, old spellings included; a description or a modern equivalent is a miss. Reported: share kept, the refs that
missed, the refs absent from the target. A miss is not an error by itself: "a day's wage" for denarius may serve a
new reader; BB shows the choice so the trade-off is seen, and a person reads each miss.

Human (unrated in 0.1): are history and setting kept and, where changed, explained in a note?

## Dimension 4. Target context

**Definition.** Is the text natural for the people it is for, today: their idiom, register, the terms their culture
knows, with no foreign or archaic barrier that is not in the original.

Automatic proxies: archaic-form share (English: thee, thou, ye, hath, unto, -eth verb forms and similar, listed in
`readability.py`); classical-form markers per 100 sentences (Japanese: historical kana ゐ ゑ, なりき, けり, 給ふ, べし,
ざる and similar). Both are rough; they measure distance from today's language, not quality. Readability (dimension
1) is also part of target context.

Human (unrated in 0.1): naturalness ratings by native readers of the target group, per passage of the sample.

## Dimension 5. Possible heresy (human review only)

**Definition.** Does the rendering keep what the historic creeds confess and the offense of the cross, or does it
weaken or change it?

There is no automatic score, by design. The engine builds review sheets; people answer them.

- `groundtruth/creeds.json`: every article of the Apostles' and Nicene Creeds (traditional public-domain English, as
  in Schaff, *The Creeds of Christendom*, 1877), with 43 verse checks (John 1:1, 1:14, 1:18, 20:28; Phil 2:6;
  Col 1:16, 2:9; Titus 2:13; Heb 1:8; Rom 9:5; 1 Cor 15:3-6; Luke 24:39; Matt 28:19 ...). Each says what a faithful
  rendering must keep. Article "he descended into hell" has no checks: orthodox churches read it differently.
- `groundtruth/cross.json`: 30 checks on sin, repentance, the cross, Christ alone and judgment (Rom 3:23, 3:25,
  6:23; Mark 1:15; Acts 17:30; 1 Cor 1:18, 1:23; Gal 5:11; John 14:6; Acts 4:12; 1 Tim 2:5; Eph 2:8-9; John 3:36;
  Heb 9:27; Matt 25:46 ...), with signs of softening.
- Answers: `yes` (kept), `no` (lost; the reviewer writes what), `ambiguous` (a defensible other reading; why), `na`
  (verse absent). Items marked `ambiguous_ok` or `text_critical` (Titus 2:13, Rom 9:5, John 1:18, 1 Tim 3:16,
  Isa 7:14, Heb 1:8) must not be answered `no` only for taking the other reading: orthodox translations differ there in
  good faith.
- Sheets: `python3 -m bench.text.engine.review <id> ...` writes a CSV, each check, each verse, each target side by side,
  with a keyword hint (does a word the check is about appear at all). The hint only points; it is never an answer. A
  target whose text may not be published shows its reference only; `--private` puts full text in
  `data/bench-texts/review/` (gitignored) for a reviewer on this machine.
- Recording answers: `bench/text/reviews/<id>.json`:

      {"target": "kjv",
       "reviews": [{"item": "cr-jhn-1-1", "answer": "yes", "note": "", "reviewer": "initials", "date": "2026-11-30"}]}

  The runner reports answered and unrated counts, the items answered `no`, and items where reviewers disagree. A `no`
  is a question for church discernment, not a finding.

## Dimension 6. Faithfulness (added)

**Definition.** Nothing added and nothing omitted against the Greek and Hebrew.

**Why a sixth dimension.** The five dimensions in the notebook describe how a text reads and what it keeps of two
contexts. None of them asks plainly whether words were added or left out, and Scripture asks exactly that
(Rev 22:18-19; Deut 4:2; Prov 30:6). It is also the check an MTS draft most needs, since a system that rewrites for a
reader can add explanation silently. Keeping it apart from "possible heresy" matters: an omission can be innocent
(a text-critical choice) and an addition can be orthodox, so they are measured, not judged.

Automatic:
- Verse coverage: every verse of each book the target contains, against KJV versification, has text. Verses a
  translation leaves out on text-critical grounds (marked `omitted`) and merged verses are listed separately, not
  counted as missing.
- Marked additions: share of characters the translator marks as supplied (KJV italics, unfoldingWord braces, MTS
  `added` spans). "Not marked" is reported as not measured, never as zero.
- Alignment coverage (BSB, ULT, UST): share of NA28 Greek words (STEPBible TAGNT, NA28 edition) that the open
  word-by-word alignment links to some English word, with the 25 lowest verses listed. This is **not an omission
  count**: ULT and UST follow the UGNT, not NA28, Strong's numbering differs in places, and a meaning-based text
  (UST) renders some words through a phrase linked elsewhere. Low verses are pointers for a person.
- Not measured where no open alignment exists (WEB, KJV, JPNM, 文語訳). The 口語訳 alignment in this repo is an
  unreviewed machine draft that must not be published, so BB does not use it.

Human (unrated in 0.1): verse-by-verse comparison with the Greek and Hebrew on the sample.

## BB-Screen (planned)

Films and series (The Chosen; Angel Studios' The Book of Acts / Testament) are translations into another medium, rated
scene by scene, not verse by verse. Measures named so far: scripture share, invented share, conflicts with the text,
chronology, and the share of Jesus's speech that is Gospel text. The scene schema is being written in the hub,
`docs/research/oss-bb/chosen/` (bb-chosen: METHOD.md, scenes.json, tallies.json) and
`docs/research/oss-bb/testament/` (bb-angel-acts). For The Chosen, Peter T. Chattaway's episode-by-episode scripture
index already exists and is cited and linked, not rebuilt; BB-Screen adds only the grades it does not carry.
BB-Screen shares this rubric's ground truth (creed and cross checkpoints, verse references, labels, review design)
and will live in `bench/screen/` (README only for now).

## What is unrated in 0.1

BB-Screen is not built. In BB-Text: all human parts of all six dimensions, all 43 creed checks and all 30 cross checks for every target. Every ground-truth
item is itself a draft until a person reviews it.
