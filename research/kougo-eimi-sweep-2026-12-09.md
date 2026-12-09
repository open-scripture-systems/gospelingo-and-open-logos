# Kougo-yaku alignment: εἰμί left unlinked where the 口語訳 has a である form (2026-12-09, part 1)

**A machine read by the K5 M1 Air oss-content lane. Not a reviewer verdict.**

Follows `research/kougo-unlinked-content-words-2026-12-09.md` (#51), which found that the draft links εἰμί to
である, であった, であって, なのである and the like in 82% of its 2,412 places, and leaves a plain だ unlinked.

## Method

For every verse with an unlinked εἰμί (G1510 or G1511, 471 words in 452 verses), look for a form of である
(なのである, であった, であって, であり, である, ですか, です, ではない, であろう, でした) in the 口語訳 line that no
existing link covers (spans found with `kougo_align_check.locate`). 108 verses have one. Most of those forms are not
the copula of that εἰμί: a sentence-final のである for emphasis, からである carrying γάρ or ὅτι, or a verb's own
ending. So each verse is read against its Greek line and its links, and a link is added only when the form plainly
carries that εἰμί as the predicate and the draft links the same form elsewhere. When unsure, the word stays unlinked
(guideline 10).

## Part 1: the first 40 of the 108 (alphabetical by batch), 7 links added

| Verse | Greek | Added |
|---|---|---|
| 1Co 3:17 | 20 ἐστε (οἵτινές ἐστε ὑμεῖς) | `20=なのだ` (その宮なのだから; 18 ἐστιν is already であり) |
| 1Co 3:22 | 19 ἐστιν (πάντα ὑμῶν ἐστιν) | `19=である` (あなたがたのものである) |
| 1Co 9:2 | 17 ἐστε (ἡ σφραγίς ... ὑμεῖς ἐστε) | `17=なのである` (使徒職の印なのである; 9 εἰμι is already である) |
| 1Co 12:6 | 8 ἐστιν (ὁ δὲ αὐτός ἐστιν θεός) | `8=である` (神は、同じである) |
| 2Th 2:9 | 2 ἐστιν (οὗ ἐστιν ἡ παρουσία κατ᾽ ἐνέργειαν) | `2=のであって` (来るのは、サタンの働きによるのであって) |
| Act 10:39 | 3 ἐσμεν (ἡμεῖς ἐσμεν μάρτυρες) | `3=であります` (証人であります) |
| Act 16:12 | 5 ἐστὶν (ἥτις ἐστὶν πρώτη ... πόλις, κολωνία) | `5=であった` (第一の町で、植民都市であった) |

The other 33 were left: the form is emphasis or another word's ending (1Co 3:5, 1Jn 3:12, 1Ti 5:8, Act 7:38), the
copula is a plain だ (1Co 3:19, 1Co 11:5, 1Jn 5:6, 2Co 10:7), the 口語訳 gives the εἰμί no word (1Jn 4:15, 4:17,
Act 13:33, Act 26:29, Eph 4:21), a participle carried by a particle (Act 9:2, 16:21, 26:21, 28:25, Col 4:11), a
periphrastic form whose verb is already linked (2Co 1:7, 2Co 2:17, Col 1:6, Act 26:26, 2Jn 12), the verse is not in
the 口語訳's base text (1Ti 6:21 subscription), or it was not clear enough (1Jn 5:8, 1Pe 3:20, 1Ti 3:2, 1Ti 6:5,
2Co 10:11, 2Co 12:13, Act 24:15, Col 2:13, Eph 2:19).

`python3 -I scripts/kougo_align_check.py --all` prints OK for every batch after the change.

## Left for part 2 (68 verses)

Eph.5.23, Eph.5.27, Gal.1.7, Heb.5.5, Heb.7.5, Heb.11.4, Heb.11.16, Heb.12.7, Heb.12.21, Jas.3.15, Jas.3.17, Jas.5.11, Jhn.1.27, Jhn.4.9, Jhn.5.30, Jhn.6.10, Jhn.6.71, Jhn.8.16, Jhn.8.53, Jhn.8.54, Jhn.9.19, Jhn.11.2, Jhn.13.11, Jhn.15.5, Jhn.17.22, Jhn.18.16, Jhn.20.15, Jud.1.16, Luk.7.12, Luk.9.20, Luk.9.48, Luk.22.70, Luk.24.48, Mat.1.20, Mat.7.27, Mat.10.10, Mat.10.20, Mat.12.4, Mat.12.7, Mat.13.21, Mat.18.1, Mrk.5.13, Mrk.7.15, Mrk.9.21, Mrk.10.8, Mrk.10.24, Php.1.8, Php.3.8, Rev.2.2, Rev.4.11, Rev.5.5, Rev.13.18, Rev.14.4, Rev.21.16, Rev.22.13, Rom.9.7, Rom.9.26, Rom.10.1, Rom.10.6, Rom.10.7, Rom.10.8, Rom.11.6, Rom.12.3, Rom.14.4, Rom.14.14, Rom.16.7, Tit.1.6, Tit.3.11
