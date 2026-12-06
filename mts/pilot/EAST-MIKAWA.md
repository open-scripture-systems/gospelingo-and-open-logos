# First East Mikawa draft: John 3:14-21

**DRAFT, NOT SCRIPTURE. A machine draft that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made 2026-12-05, from the sourced reference [`dialects/ja-mikawa-east.json`](../dialects/ja-mikawa-east.json) (PR 65) and the
profile [`profiles/ja-mikawa-east.json`](../profiles/ja-mikawa-east.json). Run folder:
[`runs/Jhn.3.14-21.ja-mikawa-east`](runs/Jhn.3.14-21.ja-mikawa-east/REPORT.md).

## How it was made

- **The same as the Nagoya and West Mikawa drafts of this passage:** the same Greek, the same source brief (reused from the
  Nagoya run), the same key terms (home edition) and the same models.
- **The owner's decision for 3:19 (悪だった) is in it,** as in the other two.
- **The back-translator was the local Qwen3.5-9B,** a second model family in the blind role.

## Beside West Mikawa

| Verse | East Mikawa | West Mikawa (2026-12-04) |
|---|---|---|
| 3:14 | そして、モーセが荒れ野であの蛇を上げたように、そのように人の子も上げられにゃあならん。 | そして、モーセが荒れ野で蛇を上げたように、人の子も、そうやって上げられる必要がある。 |
| 3:19 | さばきっていうのは、こういうことだ。光が世の中に来とる。そして人は、光よりも闇のほうを愛した。自分らの行いが悪だったもんで。 | それで、そのさばきというのは、こういうことだ。光が世の中に来とる。そして人は、光より、闇のほうを愛した。自分たちの行いが悪だったで。 |
| 3:20 | というのも、悪いことをしとる者はだれでも、光を憎んどる。そして、光のところへ来ん。それは、自分の行いが暴かれんためだ。 | というのも、悪いことをしとる人はみんな、光を憎んどって、光のほうへ来ん。自分の行いが、あばかれんようにだ。 |

The other verses differ less; all eight are in the report. Most forms are shared with West Mikawa and Nagoya: とる, ん, もんで.
The profile says so too ("Much of this is the same as in West Mikawa and Nagoya, and that is honest"). The forms the dialect
checker found described for East Mikawa:

- 上げられにゃあならん, for "must" (GAJ 5-206 and 5-208; Ebata 1974);
- けど (GAJ 1-38 and 1-39: Toyohashi and Atsumi; West has けんど).

## What the checkers raised

| | |
|---|---|
| Meaning units kept, first draft | 38 of 38 |
| Findings | 72, and the editor changed no verse |
| Questions left for people | 22 |
| Forms from another place (dialect checker, BB mixing pointers) | none |
| Caricature risks for a speaker to judge | にゃあ in the first line; もんで on the reason in 3:19; the density over the whole |
| Form with no source | 自分ら |
| Hand-over | withheld: two doctrine findings, 3:16 and 3:19 |
| Longest run shared with an existing Japanese Bible | 11 characters (Freedom Bible); two published Bibles share 11 |

The drafter also chose 者 for "the one who", where Nagoya and West Mikawa have 人. 者 sounds written, and a speaker should say
whether it is right at home.

## Limits

- **The reference rests on old speakers.** Its atlas points are men born 1902 to 1916, and it has no point in Toyokawa, Gamagori
  or Shinshiro.
- **No source describes East Mikawa speech in any solemn text.**
- **No speaker has heard this draft.**
- **The editor was asked twice.** Its first answer listed verses as revised whose text did not change, and the pipeline refused
  it; the log line says so. Both times the message that handed over the prompt also restated the pipeline's own rule for edits.
  The editor prompt had no place for a change that touches only the record of a verse. Editor version 2 (PR 71) gives it one,
  and tests/test_mts_editor_shape.py replays both refused answers.
