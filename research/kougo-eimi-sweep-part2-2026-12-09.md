# Kougo-yaku alignment: εἰμί left unlinked where the 口語訳 has a である form (2026-12-09, part 2)

**A machine read by the K5 M1 Air oss-content lane. Not a reviewer verdict.**

Part 2 of the sweep in `research/kougo-eimi-sweep-2026-12-09.md` (#53, which has the method and part 1). This PR
reads the other 68 of the 108 verses, each against its Greek line (Robinson-Pierpont words in the gitignored batch
files) and its existing links, by the same rule: a link is added only when the form plainly carries that εἰμί as
the predicate; when unsure, the word stays unlinked (guideline 10). Greek checked against the batch line for every
row below.

## 25 changes: 23 links added, 2 links joined

| Verse | Greek | Change |
|---|---|---|
| Eph 5:23 | 17 ἐστὶν (αὐτός ἐστιν σωτὴρ τοῦ σώματος) | `17=であられる` |
| Heb 12:7 | 12 ἐστιν (τίς γάρ ἐστιν υἱὸς) | `12=あるだろうか` |
| Jas 3:15 | 2 ἐστὶν (οὐκ ἔστιν αὕτη ἡ σοφία) | `1=ではなくて` joined to `1+2=ではなくて` (guideline 6, the negative with its verb) |
| Jas 5:11 | 16 ἐστιν (πολύσπλαγχνός ἐστιν ὁ κύριος) | `16=である#2` |
| Jhn 1:27 | 2 ἐστιν (αὐτός ἐστιν ὁ ὀπίσω μου ἐρχόμενος) | `2=であって` |
| Jhn 6:71 | 13 ὢν (εἷς ὢν ἐκ τῶν δώδεκα) | `13=でありながら` |
| Jhn 11:2 | 1 ἦν (ἦν δὲ Μαρία ἡ ἀλείψασα) | `1=であって` |
| Jhn 17:22 | 15 ἐσμεν (καθὼς ἡμεῖς ἕν ἐσμεν) | `15=である` |
| Jhn 18:16 | 16 ἦν (ὃς ἦν γνωστὸς τῷ ἀρχιερεῖ) | `16=である` |
| Jud 1:16 | 2 εἰσιν (οὗτοί εἰσιν γογγυσταί) | `2=であり` |
| Luk 24:48 | 3 ἐστε (ὑμεῖς δέ ἐστε μάρτυρες) | `3=である` |
| Mat 1:20 | 30 ἐστιν (ἐκ πνεύματός ἐστιν ἁγίου) | `30=のである` |
| Mat 10:10 | 19 ἐστιν (ἄξιος γὰρ ὁ ἐργάτης ... ἐστιν) | `19=である` |
| Mat 13:21 | 9 ἐστιν (πρόσκαιρός ἐστιν) | `9=であって` |
| Mrk 5:13 | 27 ἦσαν (ἦσαν δὲ ὡς δισχίλιοι) | `27=であった` |
| Mrk 10:24 | 19 ἐστιν (πῶς δύσκολόν ἐστιν) | `19=であろう` (ことであろう) |
| Php 1:8 | 4 ἐστιν (μάρτυς γάρ μου ἐστιν ὁ θεός) | `4=である` (神である) |
| Rev 13:18 | 22 ἐστὶν (ὁ ἀριθμὸς αὐτοῦ ἐστιν χξϛ) | `22=である#3` (六百六十六である) |
| Rev 21:16 | 11 ἐστίν (τοσοῦτόν ἐστιν ὅσον) | `12=同じである` joined to `11+12=同じである` (guideline 8) |
| Rev 22:13 | 2 εἰμί (ἐγώ εἰμι τὸ Α καὶ τὸ Ω) | `2=であり` (アルパであり) |
| Rom 10:1 | 18 ἐστιν (ἡ δέησις ... ἐστιν εἰς σωτηρίαν) | `18=である` |
| Rom 10:6 | 20 ἔστιν (τοῦτ᾽ ἔστιν) | `20=である` |
| Rom 10:7 | 8 ἔστιν (τοῦτ᾽ ἔστιν) | `8=である` |
| Rom 10:8 | 19 ἔστιν (τοῦτ᾽ ἔστιν τὸ ῥῆμα) | `19=である` |
| Tit 1:6 | 3 ἐστιν (εἴ τίς ἐστιν ἀνέγκλητος ... ἀνήρ) | `3=であって` |

## 43 left unlinked

- The 口語訳 renders the infinitive or participle with a particle, or gives it no word: Php 3:8 (損と思っている),
  Rev 2:2 (使徒と自称して), Rom 12:3, Rom 14:14, Tit 3:11 (知りつつ), Rom 9:26.
- The predicate is an adjective with no copula, or the form belongs to another word: Rev 4:11 (ふさわしいかた),
  Rev 14:4, Rom 9:7 (だからといって carries ὅτι), Rom 14:4 (からである carries γάρ).
- The verse is longer in the Byzantine text than in the 口語訳's base, so the words have no Japanese: Rom 11:6.
- The である attaches to a different phrase in the Japanese than the εἰμί does in the Greek: Rev 5:5 (ὁ ὢν ἐκ τῆς
  φυλῆς; である sits on ダビデの若枝), Rom 16:7 (εἰσιν ἐπίσημοι; である sits on 人々).
- The rest of candidates 40 to 85 were read and left as emphasis のである, a plain だ, or not clear enough: Eph 5:27,
  Gal 1:7, Heb 5:5, Heb 7:5, Heb 11:4, Heb 11:16, Heb 12:21, Jas 3:17, Jhn 4:9, Jhn 5:30, Jhn 6:10, Jhn 8:16,
  Jhn 8:53, Jhn 8:54, Jhn 9:19, Jhn 13:11, Jhn 15:5, Jhn 20:15, Luk 7:12, Luk 9:20, Luk 9:48, Luk 22:70, Mat 7:27,
  Mat 10:20, Mat 12:4, Mat 12:7, Mat 18:1, Mrk 7:15, Mrk 9:21, Mrk 10:8.

`python3 -I scripts/kougo_align_check.py --all` prints OK for every batch after the change. Each edited line was
diffed against main: only the 23 additions and 2 joins, links still in order of their first word number.
