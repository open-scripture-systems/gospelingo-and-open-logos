# Narration test: should the narrator speak the dialect too? (Mark 1:9-15, Nagoya speech)

**DRAFT, NOT SCRIPTURE. Two machine drafts that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made 2026-12-05. John 3 is almost all speech, so it could not answer this question. A story passage can.

## Why Mark 1:9-15

- **It has both kinds of sentence.** Five of its seven verses are narration: the baptism, the torn heavens, the wilderness,
  John handed over, Jesus coming to Galilee. Two verses hold speech: the voice from heaven (1:11) and the first words of Jesus
  in Mark (1:15).
- **It is short.** Seven verses, so a speaker can read both versions aloud in a few minutes.
- **It is less famous than John 3:16**, so a blind back-translation is better evidence. Neither back-translator named Mark;
  both said it was Matthew.
- **The open study data were already there.** Its context notes, checkpoints and frame (Mark 1:1-8) existed from the stage b work.

## How the two drafts were made

- The same Greek (Byzantine order, STEPBible TAGNT) and the same source brief (one source-reader answer, reused).
- The same preface, key terms and dialect reference. The same models in every role.
- Two reader profiles that differ in one field, `narration`:
  - [`ja-nagoya-story-home`](../profiles/ja-nagoya-story-home.json): the whole text is told by one person of about 60 at home,
    narration included.
  - [`ja-nagoya-story-book`](../profiles/ja-nagoya-story-book.json): the story parts are plain standard written Japanese, as
    a storybook is read aloud. Only what people say inside the story is in home speech.

Every role ran on each draft, as in the John runs.

| Role | Who answered |
|---|---|
| back-translator | the local Qwen3.5-9B (`mts/ask_model.py`), a second model family in a blind role |
| editor and recheck | Claude Opus |
| other checkers | Claude Opus or Sonnet, as in the John runs |

Run folders: [`runs/Mrk.1.9-15.ja-nagoya-story-home`](runs/Mrk.1.9-15.ja-nagoya-story-home/REPORT.md) and
[`runs/Mrk.1.9-15.ja-nagoya-story-book`](runs/Mrk.1.9-15.ja-nagoya-story-book/REPORT.md).

The key terms for this passage are new (`mts/keyterms/ja.json`, scope `Mrk.1.9-15.Byz`). They are a model's proposal, and
no person has decided any of them.

## The two drafts

| Verse | Narrator speaks home speech | Narrator in standard Japanese |
|---|---|---|
| 1:9 | そのころのことだわ。イエスがガリラヤのナザレから来て、ヨルダン［川］でヨハネから洗礼を受けた。 | そのころのことだった。イエスがガリラヤのナザレから来て、ヨルダン［川］でヨハネから洗礼を受けた。 |
| 1:10 | そしたら、水から上がってくるところで、すぐ、見たんだ。天が引き裂かれていって、霊が鳩のように自分の上に降りてくるのを。 | そしてすぐ、水から上がって来るところで、天が裂けていくのを、そして霊が鳩のように自分の上に降りて来るのを見た。 |
| 1:11 | すると、天から声がした。「おまえはわたしの子だ。愛する［子］、わたしが喜んどる［子］だ。」 | そして、天から声がした。「おまえこそ、わたしの愛する子だ。おまえのことを、わたしは喜んどる。」 |
| 1:12 | それからすぐ、霊が［イエス］を荒れ野へ追い出すんだ。 | そしてすぐ、霊が［イエス］を荒れ野へ追い出す。 |
| 1:13 | そして四十日、そこの荒れ野におって、サタンに試されとった。それに、獣と一緒におった。そして天使たちが仕えとった。 | そして［イエス］は四十日のあいだそこの荒れ野にいて、サタンに試されていた。また、野の獣たちといっしょにいた。そして、天使たちが［イエス］に仕えていた。 |
| 1:14 | ヨハネが引き渡されてからのことだ。イエスはガリラヤに来て、神さまの国の福音を知らせとった。 | さて、ヨハネが引き渡されたあと、イエスはガリラヤに来た。神さまの国の福音を知らせ、 |
| 1:15 | そうやって、こう言っとった。「時が満ちたんだ。神さまの国が近づいたんだ。悔い改めなさい。そして福音を信じなさい。」 | そしてこう言った。「時が満ちとる。そして、神さまの国が近づいとる。悔い改めるんだ。そして、福音を信じるんだ。」 |

These are the texts after the editor. In the home version the editor changed one verse (1:10), and a fresh model reader called
the change better. The book version had no changes.

## What the numbers show

| | Narrator in home speech | Narrator in standard |
|---|---|---|
| Regional forms the drafter declared, in narration | 10 | 0 |
| The same, inside quoted speech | 3 | 6 |
| Findings by all checking roles | 50 | 51 |
| Questions left for people | 18 | 18 |
| Verses the editor changed | 1 | 0 |
| Key-term places kept (script) | 34 of 34 | 34 of 34 |
| Longest run shared with an existing Japanese Bible | 12 characters (Kougo-yaku, Freedom Bible) | 12 (Kougo-yaku) |
| Hand-over | withheld | withheld |

The book drafter kept the line it was asked to keep: no regional form in a narrating sentence. The home drafter spread the
regional forms through the whole telling (とった, おった, だわ, んだ). In 1:15 it then gave Jesus standard commands
(悔い改めなさい), where the book drafter gave home commands (悔い改めるんだ). So the two versions differ in more than the
narrator: a family will hear Jesus differently in each.

Neither count says which is right. Only speakers can (D5).

## What the checkers raised that matters for this question

- **霊 alone may be heard as a ghost** (accuracy checker, home run, a major finding that withholds the hand-over). The blind
  Qwen back-translator wrote "a spirit" for the home version, and "the Spirit" for the book version. The key term 霊 is a
  model's proposal. 聖霊 and 御霊 are listed as alternatives. A person decides.
- **Both kinds of command in 1:15 drew a warning, from opposite sides.**
  - Book run: the adversarial reader (a major finding) says 悔い改めるんだ sounds like a parent or teacher scolding. The
    doctrine reader adds that on the page ～んだ can also read as an explanation ("it is that one repents"), where the Greek
    has plain imperatives.
  - Home run: the adversarial reader says 悔い改めなさい, after a long plain telling, breaks the home register.
  - So the narrator choice also moves the problem in Jesus' words.
- **引き渡される with no one who hands over** (adversarial reader, home run): a listener may hear "turned in to the police"
  or "handed over like a package". The key term keeps the Greek passive; a note may say what happened to John.
- **The blind back-translator turned the voice from heaven round** in the home version: "the [child] who pleases me" for
  わたしが喜んどる［子］. The accuracy checker kept the unit and did not raise it; the session found it when reading the
  outputs. The added ［子］ may make the line harder to hear. The book version, 「おまえのことを、わたしは喜んどる」, came
  back the right way round.

## What a speaker is asked

Read both columns aloud, the home one first, then the book one.

1. どちらが、家の人が聖書の話をしてくれているように聞こえますか。それとも、どちらも違いますか。
2. 地の文（語りの部分）が名古屋の言葉だと、ふざけているように聞こえるところはありますか。
3. 15節のイエスの言葉は、「悔い改めなさい」と「悔い改めるんだ」の、どちらが自然ですか。

## Honest limits

- **One passage, one try per version, one dialect.** Two drafts by one model family are not two witnesses.
- **No speaker has heard either version.** Everything above is a measurement of what models wrote.
- **The editor of the book run was asked twice.** Its first answer listed changes that touched only notes on the verses
  (term_map, links), not the verse text, and the pipeline refused it. The refused answer is in that run's `refused/`; the log
  line of the second answer says why.
- **Mark 1:9-15 has only two speech verses**, so the quoted-speech side of the test is thin. A passage with a longer
  conversation (for example Mark 5:35-43) would test it better.
