# Kougo-yaku alignment: Greek content words with no link (2026-12-09)

**A machine read by the K5 M1 Air oss-content lane. Not a reviewer verdict: a link counts as checked only when a named
reader of the Greek marks it on a review sheet.**

## Why this class

The review sheets (`scripts/review_samples.py`) draw links at random, so they estimate how many links are wrong. They
cannot see a link that is missing. The queue already read (`research/kougo-review-queue-second-check-2026-12-09.md`,
188 links, 0 wrong) is also made of links. This note reads the other side: Greek nouns, verbs, adjectives and adverbs
that the draft left with no Japanese at all.

Guideline 10 (`research/kougo-alignment-guidelines.md`) prefers a missing link to a wrong one, so most of these
should be unlinked. The question is how many are not.

## Method

`python3 -I scripts/kougo_unlinked.py --sample 60 --seed 20261209` (new, reuses `kougo_align_check.load_batch`):
every Greek word of the 171 batches, its link state from `data/kougo-align/out`, and its part of speech from the
STEPBible TAGNT morphology in `data/ows.sqlite`, matched in order by Strong's number. 11,017 of 142,094 words found
no morphology match this way and are left out of the classes below (their part of speech is unknown, not their link).

| Part of speech | Unlinked | Of | Share |
|---|---|---|---|
| Noun | 154 | 27,072 | 0.6% |
| Verb | 702 | 26,507 | 2.6% |
| Adjective | 117 | 7,911 | 1.5% |
| Adverb | 129 | 2,189 | 5.9% |
| Content words in all | 1,102 | 63,679 | 1.7% |
| Article (for comparison) | 16,972 | 19,235 | 88.2% |

Counts are before the four changes below. The verbs are mostly εἰμί (338 unlinked) and γίνομαι as "it came to pass"
(73), which the 口語訳 rarely says in words.

Of all 2,412 εἰμί, the draft links 1,984 (82%), most often to である (349), であった (104), であって (61), なのである (30),
ではないか (10). It links the plain だ / のだ / なのだ only 12 times.

## The 60 read (seeded sample of the 1,102)

Each was read against its verse's Greek (the batch line) and the 口語訳 line.

- 50: right to be unlinked. The 口語訳 has no word for it: ἐγένετο "it came to pass" (Luk 2:6, 6:6, 18:35 and
  others), periphrastic ἦν with a participle (Luk 6:12, Act 8:13, Mat 9:36), πᾶς where the 口語訳 has no "every"
  (Mat 12:36, 1Pe 3:15, Mat 2:16), λέγουσα after 願った (Mrk 6:25), words the 口語訳 does not have because its base
  text lacks them (Rev 18:2 the third φυλακὴ παντὸς θηρίου, Col 3:6 τῆς ἀπειθείας, Mrk 14:68 ἀλέκτωρ ἐφώνησεν).
- 6: εἰμί carried only by a plain だ, のだ or な (Heb 5:13 幼な子なのだから, Jhn 13:11 きれいなのではない, 1Co 3:18
  知者だと, Luk 21:31 近いのだ, Act 16:38 ローマ人だ, Luk 23:2 キリストだと). Not wrong under the guidelines; the draft
  leaves the plain だ out almost everywhere, so these match its own practice. Left as they are.
- 4: should change, and changed in this commit:

| Verse | Greek | Change | Why |
|---|---|---|---|
| 1Jn 4:4 | 12 ἐστίν | add `12=なのである` | μείζων ἐστίν ... 大いなる者なのである; the draft links なのである to εἰμί 30 times elsewhere |
| Act 20:35 | 23 μᾶλλον | add `23=方` | μᾶλλον διδόναι ἢ λαμβάνειν: 受けるよりは与える方が; よりは already carries ἢ, 方 carries μᾶλλον |
| Act 9:21 | 10 ἐστιν | `8=ではないか` to `8+10=ではないか` | οὐχ οὗτός ἐστιν: guideline 6, the negative is linked together with its verb |
| Rev 12:6 | 10 ἐκεῖ | `8=そこには` to `8+10=そこには` | ὅπου ἔχει ἐκεῖ τόπον: そこ is ἐκεῖ itself; guideline 8 prefers N+M |

So 3 of the 60 were real misses (Act 20:35, 1Jn 4:4, and Rev 12:6 by the letter of guideline 8) and one a form fix.
3 to 4 in 60 is roughly 5% to 7% of the unlinked content words, so perhaps 50 to 80 of the 1,102; the sample is small
and the range wide. None of the four was a wrong link: all are links the draft could have made and did not.
`python3 -I scripts/kougo_align_check.py 1Jn-02 Act-07 Act-16 Rev-06` prints OK after the change.

## What this means

Missing links are rare (1.7% of content words unlinked, about 1 in 20 of those a real miss), and they cost a reader
less than a wrong link does. A reviewer's time still goes first to the random sheets. A later pass could sweep the
εἰμί cases where the 口語訳 has である or なのである and the draft did not link it, since the draft's own practice is
clear there.
