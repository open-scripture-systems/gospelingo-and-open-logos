# Japanese, Chinese and Urdu Strong's links by word alignment: method and measured accuracy

Written 2026-12-10 by the K20 M4 Pro lane oss-e, after Kentaro asked the same day to fill the Japanese, Chinese and Urdu
columns of the learning app's concordance (data/concordance/) "super well like you did for japanese", documented, with the
best methodology copied and its sources cited.

Result: data/concordance/aligned.tsv, folded into strongs.tsv. Numbers below are from data/concordance/quality.json and
spot-check.tsv, all measured on the M4 Pro on 2026-12-10.

## 1. What was searched before anything was built

| Looked at | What it gave | Used |
|---|---|---|
| The repo: data/kougo-align (Kougo-yaku to Greek, all 27 books), data/jpnm-align (Freedom Bible, Philemon, 2 and 3 John only), research/japanese-strongs-plan.md, research/kougo-alignment-guidelines.md, research/kougo-review-queue-second-check-2026-12-09.md | The only Japanese to Greek word alignment in the repo, its guidelines and its review state | Yes: as the measuring stick, and as the check on the Freedom Bible words |
| Clear-Bible/Alignments (https://github.com/Clear-Bible/Alignments), data CC BY 4.0, code MIT | Languages: arb, asm, ben, eng, fra, hau, hin, por, rus, spa. No Japanese, Chinese or Urdu. Its format records a `process` for each alignment group ("manual" in the examples) and leaves room for a confidence score in `meta` (docs/formats.md) | The idea only: every row here carries its process (`source`) and a `confidence` |
| MACULA Greek (https://github.com/Clear-Bible/macula-greek), CC BY 4.0 | A Chinese gloss for every Greek word: the Cherith Glosses by Andi Wu, CC BY 4.0, in the `mandarin` column (its LICENSE.md, item 5) | Yes: as one Chinese check. The Louw-Nida fields stay unused, as before |
| SIL: sillsdev/machine.py (MIT) and sillsdev/silnlp | machine.py's word alignment job settings (machine/jobs/settings.yaml, default `thot_align`) uses `model_type: eflomal` with `word_alignment_heuristic: grow-diag-final-and`; silnlp lists eflomal among its aligners (silnlp/alignment/config.py) | Yes: eflomal, as SIL uses it. The symmetrisation is stricter here (section 3) |
| eflomal (https://github.com/robertostling/eflomal), GPL-3.0 | Östling, R. and Tiedemann, J. (2016). Efficient word alignment with Markov Chain Monte Carlo. The Prague Bulletin of Mathematical Linguistics 106, 125 to 146. https://ufal.mff.cuni.cz/pbml/106/art-ostling-tiedemann.pdf (cited in eflomal's README) | Yes: the aligner |
| fast_align (Apache-2.0), SimAlign (MIT), awesome-align (BSD-3) | fast_align is an older and weaker model of the same kind; the neural aligners need PyTorch and a 1 GB model | No |
| CC-CEDICT (MDBG, CC BY-SA 4.0) | Chinese to English dictionary | Yes: a Chinese check, local only, not bundled |
| Wiktionary through kaikki.org (https://kaikki.org/dictionary/Urdu/), Wiktionary content CC BY-SA 4.0 | 10,507 Urdu entries with English glosses | Yes: the Urdu check, local only, not bundled |
| fugashi 1.5.2 with unidic-lite 1.0.8 (MIT and BSD-3), jieba 0.42.1 (MIT) | Japanese and Chinese word cutting | Yes |

New code: only scripts/concordance_align.py, which joins these: it writes the parallel texts, calls eflomal, counts how
often each link is made, scores the Kougo-yaku run, applies the threshold and the checks. Nothing above did that join for
these texts.

## 2. Texts

| Side | Text | Licence | Read from |
|---|---|---|---|
| Greek | STEPBible TAGNT, words with Strong's numbers | CC BY 4.0 | data/raw/tagnt-*.txt, by scripts/kougo_align_prep.py (the same words and order as the Kougo-yaku alignment) |
| Japanese, measured | 口語訳 1954 NT (Kougo-yaku), seven1m/open-bibles | Public domain (Japan Bible Society: term ended) | data/raw/jpn-kougo |
| Japanese, shown | Freedom Bible (フリーダム・バイブル), eBible.org jpnm | Public domain (a draft its publisher still changes) | the built Study Workspace text, which is what the app shows |
| Chinese | Biblica® Open Chinese Contemporary Bible™ (Simplified Script), eBible.org cmncbs | CC BY-SA 4.0 | cmncbs_usfm.zip, markup taken off as scripts/learn_pairs.py does |
| Urdu | Biblica® Open Urdu Contemporary Version™, eBible.org urdoucv | CC BY-SA 4.0 | the built Study Workspace text, which is what the app shows |

The whole New Testament of each (7,900 to 7,953 verses) goes to the aligner: a statistical aligner learns which words go
together from the whole corpus, so more verses make better links. Only the 16 New Testament verses of the units are kept.
Verses printed together in a Bible (a joined verse or a verse range) are left out of training. Before a row is written, the
unit verse is compared with frontends/learn/pair-verses.json; a verse that differs is skipped.

## 3. Method

1. Source tokens are Strong's numbers, not Greek word forms. Greek inflects heavily; a lemma-level token gives the aligner
   one item for ἀγαπάω where the forms would give it dozens, and the Strong's number is what the concordance needs.
2. Target tokens: Japanese morphemes from fugashi with unidic-lite, Chinese words from jieba, Urdu words at spaces. For
   Urdu the aligner sees the word without its short-vowel marks (zer, zabar, pesh, shadda, the takhallus sign), since the
   Bible marks some words and not others; the word written back always keeps its marks.
3. eflomal 2.0.0, model 3 (IBM1, HMM and fertility), run 20 times in each direction (Greek to target, target to Greek),
   each with eflomal's default sampling settings.
4. Confidence of a link = the share of the 40 runs that make it. SIL's job symmetrises one run with grow-diag-final-and,
   which adds links for recall. A link that most of the forward and most of the reverse runs make is close to the
   intersection of the two directions, the strict end of that family; it is chosen here because a learner is better served
   by an empty cell than a wrong word.
5. A row (verse and Strong's number) gets the target words linked to that number's Greek words at or above the threshold.
   Words that stand next to each other in the verse become one run. Japanese runs grow the way
   research/kougo-alignment-guidelines.md cuts them: a verb or adjective with its auxiliaries and the て that joins a helping
   verb (愛して下さった), a noun with its honorific prefix (御子).
6. Left empty: grammar words (STOP in scripts/learn_pairs.py), whose measured precision is below the bar; a content word
   linked only to a particle or postposition (the guard of FUNCTION in scripts/import_clear_alignments.py, with Urdu
   postpositions and Chinese particles); cells a reader rejected (rejected.tsv).
7. Checks, recorded in `source` and `check`, never used to fill a cell: Japanese, does the Kougo-yaku alignment link the
   same number in the same verse to a word that shares a kanji or contains the form; Chinese, does a CC-CEDICT definition of
   the form or of a word inside it share an English stem with the Berean words for the number, or does the MACULA Cherith
   gloss for that number in that verse share a character with it; Urdu, the same English test against English Wiktionary.

## 4. Measurement and the threshold

The Kougo-yaku run is scored against data/kougo-align/out, verse by verse, at the level the concordance uses (a verse and a
Strong's number), over all 7,951 verses with a reference:

- right: at least half of the characters the aligner gives are inside the reference run for that number;
- precision: right rows / rows the aligner fills; a row the reference leaves empty counts as wrong;
- recall: right rows / rows the reference fills.

| Threshold | Precision, content words | Recall | Precision, grammar words |
|---|---|---|---|
| 0.50 | 89.7% | 81.2% | 67.8% |
| 0.60 | 92.8% | 78.5% | 79.8% |
| 0.70 | 94.6% | 75.4% | 82.9% |
| **0.75** | **95.3%** (interval 95.1 to 95.5, 51,336 rows) | **73.7%** | 84.5% |
| 0.80 | 96.1% | 71.6% | 85.9% |
| 0.90 | 97.6% | 66.7% | 89.6% |
| 1.00 | 98.8% | 55.8% | 94.1% |

Rule: the lowest threshold from which every higher one has the lower end of its 95% interval at or above 95%. That is 0.75.
The same threshold is used for Chinese and Urdu, which have no reference of their own; that the Japanese figure carries over
is an assumption, tested only by the spot-check below.

For comparison with the usual alignment metric: at 0.5, link by link (a Greek word and one target token, sure where the
token overlaps the reference run), precision 79.4%, recall 41.5%, alignment error rate 0.45. The rate is high because every
reference link counts as sure and the reference runs span several morphemes where the aligner links one; the row-level
figure above is the one that matches how the app uses the data.

**What the measurement is and is not.** The reference is a machine draft: a language model wrote it to the guidelines and a
second machine read checked its review queue (188 links, 0 found wrong). No link has a human verdict; the 50-link human
review sample in the repo is unanswered. So 95.3% is agreement between two independent machine methods (a statistical
aligner and a guided language model), which is strong evidence that both are mostly right where they agree, but it is not
human-checked precision. The task brief called the Kougo-yaku alignment hand-checked; the repo says it is not.

## 5. Spot-check

30 Chinese and 30 Urdu rows drawn with seed 20261210 from the rows above the threshold (spot-check.tsv), before any
rejection. Read against the Greek by K20 M4 Pro, a language model, not a person.

| | Right | Partial | Wrong | A lexicon script confirms |
|---|---|---|---|---|
| Chinese | 29 | 0 | 1 (不是 for οὐδέ in John 1:3, the second negative of 没有一样不是) | 26 |
| Urdu | 26 | 3 (noun part of a verb phrase: ایمان, سزا; نہیں as the negative of the phrase) | 1 (debts and debtors swapped in Matthew 6:12) | 18 |

A lexicon miss is "not confirmed", never "wrong": English Wiktionary has only 10,507 Urdu entries, and Bible senses
(بخشش, gift; شاگرد, disciple) are often missing. The wrong rows, the other half of the Urdu swap and one Chinese row seen
while reading (进 for φαίνει in John 1:5) are in rejected.tsv and left empty.

## 6. Coverage

Of the 97 New Testament rows of the unit verses that are not grammar words: Japanese 83 (66 confirmed by the Kougo-yaku
alignment), Chinese 66 (60 confirmed), Urdu 81 (51 confirmed). The Old Testament verses (Genesis 1:1, Psalm 23:1 to 4) are
empty in these three languages.

## 7. Known limits

- No human has checked any of it. The next step that would change that: two readers answer the repo's 50-link Kougo-yaku
  review sample (scripts/review_samples.py), and a reader of Chinese and of Urdu each answers spot-check.tsv.
- The threshold is calibrated on Japanese only.
- eflomal is a sampler with no fixed seed; cells near the threshold can come or go on a rerun (229 of 239 cells the same
  between two batches of 10 runs).
- The Freedom Bible is a draft that eBible.org still changes; the alignment is of the text built on 2026-12-10.
- Only the New Testament is aligned. An Old Testament run would use STEPBible TAHOT (Hebrew with Strong's numbers) as the
  source side, and has no Hebrew reference alignment in the repo to measure it against.

## 8. To run it again

    python3 -m venv .venv && .venv/bin/pip install eflomal==2.0.0 fugashi unidic-lite jieba
    .venv/bin/python scripts/concordance_align.py all      # EFLOMAL=<path to eflomal-align> if it is not on PATH
    python3 scripts/learn_pairs.py --refresh

CC-CEDICT goes in data/concordance/.work/cedict_ts.u8 and the kaikki.org Urdu file in
data/concordance/.work/kaikki-urdu.jsonl (or CEDICT= and KAIKKI_UR=); without them the checks are skipped. On macOS with
Apple clang, eflomal 2.0.0 does not build (no OpenMP): build it from the sdist with Homebrew LLVM, `CC=$(brew --prefix
llvm)/bin/clang`, and in src/Makefile change `LDFLAGS=-lm -lgomp -fopenmp` to link `-lomp` from `$(brew --prefix llvm)/lib`.
