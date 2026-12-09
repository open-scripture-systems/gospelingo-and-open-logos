# Kougo-yaku review queue: machine second check (2026-12-09)

The queue in `data/kougo-align/flags.json` lists draft links that most need a person: Greek articles (G3588) and
Japanese that is only a particle. This note is a second machine read of that queue against
`research/kougo-alignment-guidelines.md`. It is not a reviewer verdict: a link counts as checked only when a named
reader of the Greek marks it on a review sheet.

## Particle-only links (48)

All 48 follow the guidelines on a second read. The `#n` counts were checked by hand where the character also sits
inside another word (ひとり in Act 16:9, ひとりよがり in Col 2:23, かがめて in Jhn 20:5).

Two look wrong at first and are right:
- Mat 3:12 and Luk 3:17: から is 殻 (chaff, ἄχυρον G0892) written in kana (からは消えない火で焼き捨てる).

Most of the rest are ὅτε / ὅταν (when) carried by と or てから, μηδέ (nor) carried by も, καίπερ (although) by が,
μόνον (only) by でも, and ἄρα by では.

## Article links (80 of 538 read)

The 80 article links whose Japanese is not a person word (not 人々, かた, 彼ら, イエス and the like) were read. None
is clearly wrong. They fall into patterns the guidelines allow:
- article used as a noun ("the one", "the things"), where the 口語訳 repeats or supplies the noun: 良心 (1Co 10:29),
  手紙 (Col 4:16), 一匹 (Luk 15:4), 様子 (Col 4:7, 4:8), 言葉 (Mat 12:17, 22:31, 27:9).
- article with a phrase, carried by the verb of a relative clause: います in 天にいます父 (Mat 5:16, 6:9 and others),
  おいでになる (Mat 6:6, 6:18), いる (Rom 1:15, Jhn 13:1).
- genitive article with an infinitive of purpose, carried by ため / ために (Luk 2:27, 24:45, Act 5:31).
- genitive of comparison, carried by よりも (Luk 11:26, Mat 12:45, 21:36, 27:64, 2Pe 2:20).

The other article links (491 in the queue file's rows) are mostly a substantive or pronoun article carried by 人々,
かた, 彼ら or a name, which guidelines 3 and 5 allow. A seeded random sample of 60 of them (seed 20261209) was read
against the whole verse's Greek: 60 ok, 0 wrong, 0 unsure, including the four with a `#k` mark (Luk 23:3, Luk 5:33,
Rev 16:2, Mat 20:31). Close calls judged ok: 1Th 2:15 (τῶν pointing back to the Jews of 2:14, restated as
ユダヤ人たち), Heb 12:10 (ὁ δέ named as たましいの父, paired with οἱ μέν as 肉親の父).

## What this means for the review

With 0 errors in 188 queue links read (48 particle, 80 + 60 article), the queue is not where the draft's mistakes
are. A reviewer's time is better spent on the random sheets (`scripts/review_samples.py`), which estimate the error
rate across all links.

## 20-verse review page

`frontends/kougo-review/verses.json`: each of the 20 verses was read link by link; no two links share a span and no
link breaks a guideline.
