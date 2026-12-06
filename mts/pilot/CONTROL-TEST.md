# Control test: the role pipeline against one good prompt (John 3:14-21, Nagoya speech)

**DRAFT, NOT SCRIPTURE. Machine drafts that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made 2026-12-05. The question has been open since the first run ([docs/RESEARCH.md](../../docs/RESEARCH.md), still open 2): do the
separate roles give a better draft, or would one good prompt do as well? Outside work found that a strong model reviewing its own
draft changed little ([mts/roles/README.md](../roles/README.md), weak points).

## What was compared

| | The role pipeline | The control |
|---|---|---|
| Run | [`runs/Jhn.3.14-21.ja-nagoya`](runs/Jhn.3.14-21.ja-nagoya/REPORT.md), from 2026-12-04 | [`runs/Jhn.3.14-21.ja-nagoya.control`](runs/Jhn.3.14-21.ja-nagoya.control/) |
| How the text was made | Separate model calls: source reader, drafter, five checkers, editor, recheck, then a person's decision and a recheck of it | One prompt ([`roles/single-prompt_v1.md`](../roles/single-prompt_v1.md)) that reads the Greek, drafts and checks itself |
| Inputs | the drafter's | the drafter's, without the source brief |
| The owner's decision (3:19 悪だった) | used | used, as the drafter gets it |
| Model | Claude Opus for the drafter | Claude Opus |

The pipeline's final text was then copied into a run of its own,
[`runs/Jhn.3.14-21.ja-nagoya.final-check`](runs/Jhn.3.14-21.ja-nagoya.final-check/) (`mts/control.py final-as-draft`). Both texts were
then read by the same checking roles and models:

- the script;
- a back-translator (Claude Sonnet);
- the accuracy and doctrine readers (Claude Opus);
- the dialect checker (Claude Opus);
- the adversarial reader (Claude Sonnet).

These are new answers on both sides, so the pipeline text is not judged by its own earlier checkers. In the code, the control is a
*variant* of the drafter in `mts/roles/roles.json`: another prompt in that role's place, with the same output shape, logged as such.

## The two texts

| Verse | Role pipeline (final) | One prompt |
|---|---|---|
| 3:14 | そして、モーセが荒れ野で蛇を高く上げたのと同じで、人の子も、そんなふうに高く上げられなければならん。 | そして、モーセが荒れ野で蛇を上げたのと同じように、人の子も上げられんといかん。 |
| 3:15 | それは、［人の子］を信じる人ならだれでも、滅びてまうんじゃなくて、永遠のいのちを持つためだ。 | それは、［人の子を］信じる人が誰でも、滅びるんじゃなくて、永遠のいのちを持つためだ。 |
| 3:16 | というのも、神さまは、そんなふうに世の中を愛したで、自分の子を、ひとり子を与えたんだ。それは、［そのひとり子］を信じる人ならだれでも、滅びてまうんじゃなくて、永遠のいのちを持つためだ。 | というのも、神さまは世の中をそれほど愛したんだ。それで、自分のひとり子を与えた。それは、［ひとり子を］信じる人が誰でも、滅びるんじゃなくて、永遠のいのちを持つためだ。 |
| 3:17 | というのも、神さまが自分の子を世の中に送ったのは、世の中をさばくためじゃなくて、世の中が、［神さまの子］を通して救われるためだ。 | 神さまが自分の子を世の中に送ったのは、世の中をさばくためじゃなくて、世の中が［神さまの子］によって救われるためだで。 |
| 3:18 | ［神さまの子］を信じる人は、さばかれん。でも、信じとらん人は、もうさばかれとる。神さまのひとり子の名前を、信じとらんからだ。 | ［ひとり子を］信じる人は、さばかれん。けど、信じん人は、もうさばかれとる。神さまのひとり子の名前を信じとらんからだ。 |
| 3:19 | そのさばきというのは、こういうことだ。光が世の中に来とる。そして、人々は、光よりも闇のほうを愛した。その人たちの行いが、悪だったからだ。 | さばきというのは、こういうことだ。光が世の中に来とって、人は光よりも闇のほうを愛したんだわ。自分たちの行いが悪だったからだ。 |
| 3:20 | なぜかと言うと、悪いことをしとる人はだれでも、光を憎むからだ。そして、自分の行いが暴かれんように、光のほうには来ん。 | というのも、悪いことをしとる人は誰でも、光を憎んで、光のところへ来ん。自分の行いが明るみに出されんようにだ。 |
| 3:21 | でも、真理を行う人は、光のほうに来る。それは、その人の行いが、神さまにあって行われたものだと、はっきり見えるようになるためだ。 | けど、真理を行っとる人は、光のところへ来る。自分の行いが、神さまにあってしたことだと、明らかになるためだ。 |

## What the same checkers found

| | Role pipeline (final) | One prompt |
|---|---|---|
| Meaning units of the Greek kept (accuracy checker) | 38 of 38 | 35 of 38 |
| Major findings, accuracy checker | 0 | 1: the "for" (γάρ) that ties 3:17 to 3:16 is gone |
| Major findings, adversarial reader | 8 | 8 |
| All findings (count, not a measure of quality) | 60 | 70 |
| Doctrine checkpoints with a concern | 0 (1 "cannot tell") | 1 |
| Key-term places kept (script) | 54 of 54 | 54 of 54 |
| Linking words not found (script) | 0 | 2 |
| Dialect forms marked unsure by the drafter | 1 | 2 |
| Longest run shared with an existing Japanese Bible | 10 characters | 13 (Freedom Bible, 3:20); two published Bibles share 11 |

The three units the control lost:

- **3:16, それほど.** It gives only "so much". It drops "in this way" and the echo of 3:14.
- **3:17.** The "for" is gone, so the verse no longer explains 3:16.
- **3:21, したこと.** It breaks the word family of 行い (ἔργα, εἰργασμένα) and makes the person the doer.

The pipeline's own first draft had lost three units too (35 of 38, `numbers.json` of that run). Its editor fixed them, and a fresh
reader judged each change. The one prompt was told to check itself in the same ways and did not find these.

**Two false alarms:**

- The script counted two negatives in 3:14 of the control, where the Greek has none. 上げられんといかん ("must") is built from two
  negative forms. The negation count cannot tell that from a real "not"; a person reads it.
- The adversarial reader found as many major problems in both texts (8 and 8). Most come from the shared key terms and register, not from the drafting: in both, 人の子 is heard as somebody's child, 神さま as one god
  among many, 永遠のいのち through rebirth, and もうさばかれとる as a family member giving up on you.

## Scored with the benchmark (BB 0.3)

Both texts are targets now: `mts-nagoya-jhn3-14` and `mts-nagoya-jhn3-14-control`
([results](../../bench/text/results/)). BB's automatic measures hardly tell them apart:

| | Role pipeline | One prompt |
|---|---|---|
| Characters per sentence | 27.8 | 25.1 |
| Kanji ratio | 0.209 | 0.229 |
| Marked additions (share, as BB counts it) | 0.038, in 4 verses | 0.043, in 4 verses |
| Mixing pointers (other place, caricature, respect) | 0, 0, 0 | 0, 0, 0 |
| Naturalness (speakers only) | unrated | unrated |

So BB alone would call them equal. The difference shows up only where a reader with the Greek checks meaning unit by meaning
unit. BB has no automatic measure for that in Japanese: it needs an open word alignment, which it does not have yet (RUBRIC,
dimension 6).

## Read against the measured noise

[CHECKER-NOISE.md](CHECKER-NOISE.md) measured the accuracy checker on a fixed prompt: up to 2 units of 38 apart, and no major
finding in twelve answers. The control's 35 against 38, with a major finding about a word only the control lacks, is outside that.

## What this shows, and what it does not

- **Shows:** on this passage, the separate roles caught three losses of meaning that one prompt, told to check itself, kept. The
  catch came from the edit round: a checker with the Greek, an editor bound to answer each finding, and a fresh reader of each
  change. This fits the outside finding that a model reviewing its own draft changes little.
- **Cost:** the pipeline made ten model calls for this text and the control one. The drafts are close in most lines.
- **Does not show:**
  - That this holds for other passages. It is one passage and one try on each side.
  - That the pipeline text sounds better to a family. No speaker has heard either text.
  - That the checkers are right. They are Claude models, the same family as both drafters.
- **Next:** the same test on the Mark 1:9-15 story passage, and a drafter from another model family.
