# Pilot run: Jhn.3.14-21 for ja-osaka

**DRAFT, NOT SCRIPTURE. A machine draft that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made by `mts/run_report.py` from the files in this folder. Who saw what is in `mts/roles/README.md`. The standard text beside the draft is the フリーダム・バイブル (Japanese Freedom Bible) (Public Domain); no drafting or checking role saw it.

**What did not go as planned in this run:**

- This run applies the register "modern mixed" decided on 2026-12-10 (mts/METHOD.md, Register: modern mixed): a speaker in their 20s to 40s, mostly standard Japanese, the dialect in endings, copula, negation, a few common verbs and the respectful style. It is set in the profile and the dialect file, and drafter version 3, dialect checker version 2 and adversarial reader version 2 apply it. The earlier run aimed at a speaker of about 60.
- Other inputs changed on 2026-12-10 by a person's decision, relayed by the project's master session: the key term for God in home editions is 神, not 神さま (keyterms/ja.json, preface Q3, Q12, Q13); the profile's register lists the person's answers to the questions about the first drafts (decided_wording, accepted_either), so the drafter and the checkers saw them.
- The base text is SBL, not Byz, on the master's decision of 2026-12-10 (the MACULA ids and Open Logos alignments are SBLGNT). Stage (b) and (b2) were built from data already here with meaning.py --base SBL and passage_context.py --base SBL, with no new code. The SBL words are those STEPBible TAGNT tags for that edition; their order is TAGNT's line order, which TAGNT marks as undisplaced in all eight verses, and was not checked against a printed SBLGNT. The text differs from Byz in 3:15 (ἐν αὐτῷ, without μὴ ἀπόληται ἀλλ᾽), 3:16 and 3:17 (without αὐτοῦ) and the order of 3:19 (αὐτῶν πονηρὰ).
- Because the base text changed, the source brief is new: a fresh source reader wrote it in the Nagoya run (Jhn.3.14-21.ja-nagoya.modern), and the Osaka and West Mikawa runs reuse it. The earlier runs used the Byz brief of the earlier Nagoya run.
- Each model role was a fresh agent on claude-opus-5-5, handed only this message, the same for every role: "Read the file <prompt path> and do exactly what it says. That file is your whole task. Open no other file and run no command except what you need to read that file and to write your answer. The file is long: read it in parts if you need to. Write your answer, only the JSON it asks for, to <answer path>, and nothing else. Then reply with the single word done." The session that started the agents had read the Greek and the earlier runs; it wrote no role's answer and changed none. No audit.json was written: the agents' transcripts were not read for this run.
- No editor changed a verse, so there is no recheck.
- Steps that differ from the earlier Osaka run: the back-translator and the adversarial reader ran on claude-opus-5-5 as before; the handing message carried nothing beyond the prompt file (the earlier run told the drafter and the editor more). No person decision was put in with pipeline.py decide and there is no recheck-person: the draft already has every wording the person chose (んならん in 3:14, はる for what God does with 遣わしはったのは in 3:17, 信じへん, ほんで for そして, no というのも), so there was nothing to change.
- The earlier JUDGED.json about 蛇を上げた was not copied: in this run the adversarial reader raises the same reading as a major point (adversarial-reader-5), the editor calls it not a problem, and it does not stop the gate, so there is nothing for a judgement to open.

## The draft beside a standard text

**Jhn.3.14**

| | |
|---|---|
| Draft | ほんで、モーセが荒れ野で蛇を上げたのと同じように、人の子も上げられんならん。 |
| フリーダム・バイブル (Japanese Freedom Bible) | モーセが荒野で蛇を上げたように、人の子も上げられなければなりません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | So, in the same way that Moses lifted up the snake in the wilderness, the Son of Man too has to be lifted up. |
| Note | モーセが荒れ野で蛇を上げた話は民数記21章にある出来事です。 |
| Note | 「上げられる」はギリシア語で、柱の上に上げられること（十字架を指す）と、高められることの両方に読めます。 |
| Note | 「人の子」はイエスがご自分を呼ぶ呼び名で、ただの「人間」という意味ではありません。 |

**Jhn.3.15**

| | |
|---|---|
| Draft | それは、信じてる人がみんな、［人の子］にあって永遠のいのちを持つためや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | That is so that everyone who is believing will have eternal life in [the Son of Man]. |
| Note | 「人の子にあって」は、ギリシア語では「永遠のいのちを持つ」にかかるとも、「信じる」にかかるとも読めます。 |
| Note | ビザンチン本文などでは、この節は16節と同じく「彼を信じる者が滅びることなく、永遠のいのちを持つため」となっています。 |

**Jhn.3.16**

| | |
|---|---|
| Draft | 神はこのように世の中を愛しはって、ひとり子を与えはったんやから。それは、［ひとり子］を信じてる人がみんな、滅びるんやなくて、永遠のいのちを持つためや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神は世をこれほどまでに愛し、そのひとり子をお与えになりました。それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | Because God loved the world in this way and gave the only child. That is so that everyone who is believing in [the only child] will not perish, but will have eternal life. |
| Note | ここで「神」は、すべてを造られたただひとりの神のことです。 |
| Note | 「このように」のギリシア語（οὕτως）は、「このようなしかたで」とも「これほどまでに」とも読めます。14節の「同じように」と同じ言葉です。 |
| Note | 「ひとり子」は、ギリシア語で「ただひとりの、比べるもののない」とも「ひとりだけ生まれた」とも読める言葉です。 |
| Note | 「与えた」は、世に送ったことと、十字架の死に渡したことの両方に読めます。 |
| Note | 16節から21節が、イエスがニコデモに話し続けている言葉なのか、ヨハネの言葉なのかは、聖書によって分かれます。ギリシア語にかぎかっこはありません。 |
| Note | ビザンチン本文では「彼のひとり子」となっています。 |

**Jhn.3.17**

| | |
|---|---|
| Draft | なんでかって、神が子を世の中に遣わしはったのは、世の中をさばくためやなくて、［ひとり子］を通して世の中が救われるためやから。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神が御子を世に遣わされたのは、世を裁くためではなく、御子を通して世が救われるためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | Why? Because God's sending the child into the world was not in order to judge the world, but so that the world would be saved through [the only child]. |
| Note | 「さばく」はギリシア語で一つの言葉です。ここでは有罪の判決を下すという意味で使われています。 |
| Note | ビザンチン本文では「彼の子」となっています。 |

**Jhn.3.18**

| | |
|---|---|
| Draft | ［ひとり子］を信じてる人は、さばかれへん。けど、信じへん人は、もうさばかれてる。神のひとり子の名前を信じてへんからや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 御子を信じる者は裁かれません。信じない者はすでに裁かれています。神のひとり子の名を信じていないからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | A person who is believing in [the only child] is not judged. But a person who does not believe has already been judged. It is because they are not believing in the name of God's only child. |
| Note | 「もうさばかれてる」は、さばきが先のことだけではなく、信じないままでいる今すでにその下にある、という意味です。17節の言葉がその前に立っています。 |
| Note | 「名前」は、その方ご自身と、その方がだれであるかを表します。 |

**Jhn.3.19**

| | |
|---|---|
| Draft | ほんで、さばきは、こういうことや。光が世の中に来てるのに、人々は光より闇のほうを愛した。自分たちの行いが悪やったからや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | その裁きとは、光が世に来たのに、人々が光よりも闇を愛したということです。彼らの行いが悪かったからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | So, the judgment is this kind of thing. Even though the light has come into the world, people loved darkness more than the light. It is because their own deeds were evil. |
| Note | 「光」は、世に来られた御子を指すとも、神が真理を現されることの像とも読めます。 |
| Note | 「光より闇のほうを愛した」は、光を退けて闇を選んだとも、光より闇を多く愛したとも読めます。 |
| Note | ビザンチン本文では、この節の語順が少し違いますが、意味は同じです。 |

**Jhn.3.20**

| | |
|---|---|
| Draft | なんでかって、悪いことをしてる人はみんな、光を憎んで、光のところに来えへん。自分の行いがあばかれへんためや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 悪を行う者は皆、光を憎み、自分の行いが明るみに出されないように、光のもとへ来ません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | Why? Because everyone who is doing bad things hates the light and does not come to the place of the light. It is so that their own deeds will not be exposed. |
| Note | 「あばかれる」は、明るみに出されて、悪いと示されることです。 |

**Jhn.3.21**

| | |
|---|---|
| Draft | けど、真理を行う人は、光のところに来る。自分の行いが、神にあって行われたもんやと明らかにされるためや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | しかし、真理を行う者は、自分の行いが神にあってなされたことが明らかになるように、光のもとへ来ます。」 |
| Back-translation of the first draft, by a reader who saw only the Japanese | But a person who does the truth comes to the place of the light. It is so that it will be made clear that their own deeds are things done in God. |
| Note | 「真理を行う」は、本当のことを言うだけでなく、真実なことを生き方として行うことです。 |
| Note | 「神にあって」は、神と結ばれて、神の力によって、神のみこころに従って、のどれとも読めます。ここでの神は、すべてを造られたただひとりの神です。 |
| Note | 「〜もんやと」は「〜ということが」とも「〜からこそ」とも読めます。 |

The back-translator recognized the text. Its own words: I recognized this as a Kansai (Osaka) style rendering of John 3:14-21 from the Bible. I tried to translate only the Japanese in front of me and not fill in from familiar English versions. Places where memory could pull: 'Son of Man', 'eternal life', 'only child' (I did not write 'only begotten Son' and kept 'child' for 子), 'lifted up', and 'does the truth' in line 8, which I left literal. In line 4 the text says plain 子 'the child' where a familiar version says 'his Son'; I kept 'the child'. Words like 'whoever' and 'should not perish' from familiar versions were not used; I followed the Japanese wording ('everyone who is believing', 'will not perish').

## Numbers

These count what the roles wrote. They are not a score, and fewer findings do not mean a better draft.

| What | Count |
|---|---|
| meaning units | 25 |
| units by status first draft | kept 25 |
| findings by role | shape-and-terms 14; back-translator 18; accuracy-checker 12; doctrine-reader 10; adversarial-reader 12; dialect-checker 7 |
| findings | 73 |
| editor decisions | fixed 3; not-a-problem 37; open-disagreement 33 |
| verses edited | 0 |
| open disagreements | 14 |
| script counts first draft | key term places 53; key term places kept 53; linking words 24; linking words not found 5; added spans 4; characters 389; dialect forms 24; dialect forms sourced 21; dialect forms unsure 3; dialect marker hits 3; negatives in greek 7; negatives found in draft 8; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script counts final text | key term places 53; key term places kept 53; linking words 24; linking words not found 4; added spans 4; characters 389; dialect forms 24; dialect forms sourced 21; dialect forms unsure 3; dialect marker hits 3; negatives in greek 7; negatives found in draft 8; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script findings final text | 14 |
| answers refused | 0 |
| models | claude-opus-5-5 |
| longest run shared with an existing text in characters | bungo 4; jpnm 11; kougo 9 |
| for comparison longest run two published texts share | bungo and jpnm 5; bungo and kougo 6; jpnm and kougo 11 |
| open choices the drafter listed itself | 28 |
| dialect forms by status first draft | shared-with-neighbors 3; described-for-this-place 19; no-source-found 5 |

## Open disagreements

Nothing here was averaged. The draft keeps the wording it had, and a person answers.

### D1, Jhn.3.17-18: How the Son is named where the Greek has a pronoun or bare 'the Son': 神が子を ... ［ひとり子］を通して (3:17) and ［ひとり子］を信じてる人 (3:18). Findings: accuracy-checker-3, -4, -6, doctrine-reader-1, -2, back-translator-8.

- accuracy-checker: In 3:17 the Greek has just said τὸν υἱὸν, not μονογενής, so ［ひとり子］ adds 'only'; in 3:18 it adds 'only' before the Greek says it. Q12 says to name him by what the Greek has just said. Use ［神の子］ in both places.
- doctrine-reader: The bracket brings μονογενής over from 3:16; it is true and marked, so nothing is hidden. Reviewers should choose between ［子］, matching τὸν υἱὸν, and keeping ［ひとり子］ for clarity at home. Bare 子 after 神が may be heard as 'a child'.
- back-translator: I heard 子 'the child' and ［ひとり子］ 'the only child' as two different words in one line and kept them apart.
- drafter: Kept 子 for τὸν υἱὸν and ［ひとり子］ for the pronoun, and listed ［ひとり子］ or ［神の］子 as other options for 子.
- In the draft now: なんでかって、神が子を世の中に遣わしはったのは、世の中をさばくためやなくて、［ひとり子］を通して世の中が救われるためやから。 / ［ひとり子］を信じてる人は、さばかれへん。
- Question: 17節と18節でイエスを指す［　］の中は、「ひとり子」「神の子」「子」のどれにすると、聞いて同じ一人の方だとわかりますか。

### D2, Jhn.3.16: οὕτως at the start of 3:16: このように (manner) or a degree word such as それほど. Findings: adversarial-reader-9, back-translator-6 (and the それほど in adversarial-reader-3).

- drafter: このように for manner, echoing 同じように in 3:14, because the source brief says reading οὕτως only as 'so much' loses the link to the lifting up; こんなにも listed as the other option.
- accuracy-checker: Keep このように, with a note giving the degree reading (the note is now added).
- adversarial-reader: Right after the snake line, このように sounds as if God's love were like the snake being lifted; a listener cannot tell manner from degree. Say それほど or こんなに if the meaning is 'so much'.
- In the draft now: 神はこのように世の中を愛しはって
- Question: 16節の始めは「神はこのように世の中を愛しはって」と「神はそれほど世の中を愛しはって」の、どちらが聞いて意味が伝わりますか。

### D3, Jhn.3.16: The ὥστε link and the sentence-final んやから for γὰρ in 愛しはって、ひとり子を与えはったんやから。 Findings: accuracy-checker-9, adversarial-reader-3, back-translator-7.

- accuracy-checker: ὥστε makes the giving the actual result of the love; the て-form is heard as two acts in a row. Put a result word such as それで before ひとり子を, if a speaker finds it natural.
- adversarial-reader: Ending with んやから sounds like a parent pressing a point ('he gave his only child, you know'); make it a plain statement and let the next sentence carry the link.
- back-translator: The first sentence ends as a reason with no main clause it attaches to.
- drafter: んやから carries the 'for' (γὰρ), which P2 keeps; listed なんでかって as an opener and ひとり子を与えはったほど愛しはった as other options.
- In the draft now: 神はこのように世の中を愛しはって、ひとり子を与えはったんやから。
- Question: 16節の「…ひとり子を与えはったんやから。」という終わり方は、家で聞いて押しつけるように聞こえますか。

### D4, Jhn.3.15: Which word ἐν αὐτῷ goes with, and whether 信じてる gets an object. Findings: accuracy-checker-7, adversarial-reader-8, back-translator-4.

- accuracy-checker: Tying 'in him' to having life is the more likely reading of ἐν in the base text; keep it, with a note on the other reading (the note is there).
- adversarial-reader: 信じてる人 has no object, so 'believes what' is open and it sounds like a new religion's pitch; give it the object, ［人の子を］信じてる人, and add a note that 永遠のいのち is life with God, not rebirth.
- back-translator: The line does not say whether 'in [the Son of Man]' goes with believing or with having; the word order puts it with having.
- In the draft now: それは、信じてる人がみんな、［人の子］にあって永遠のいのちを持つためや。
- Question: 15節は「信じてる人がみんな、［人の子］にあって永遠のいのちを持つ」と「［人の子］を信じてる人がみんな、永遠のいのちを持つ」の、どちらがわかりやすいですか。

### D5, Jhn.3.15, Jhn.3.21: にあって for ἐν in ［人の子］にあって and 神にあって. Findings: adversarial-reader-6, back-translator-17.

- drafter: Follows the Q13 recommendation, 神にあって: not everyday speech, but it can only mean the one God and decides nothing the Greek leaves open; a note says it in plain words.
- adversarial-reader: にあって is written church Japanese that no one in their 20s to 40s says at home; use a spoken form such as とつながって or によって.
- back-translator: 神にあって has two meanings, 'in God' or 'with, by God'; I kept 'in'.
- In the draft now: ［人の子］にあって永遠のいのちを持つ / 神にあって行われたもんや
- Question: 「［人の子］にあって」「神にあって」という言い方は、家で聞いて意味がわかりますか。

### D6, Jhn.3.15: Base text of the edition: SBL as given to this run, or the Byzantine text that P1 names for home-language passages. Finding: accuracy-checker-12.

- accuracy-checker: P1 says home-language passages follow the Byzantine text (εἰς αὐτὸν μὴ ἀπόληται ἀλλ᾽ in 3:15, 'his' Son in 3:16 and 3:17); a person must confirm which base this edition uses.
- drafter: Followed the base text given in the input (SBL), with notes giving the Byzantine reading in 3:15, 3:16 and 3:17. Q1 is still open.
- In the draft now: それは、信じてる人がみんな、［人の子］にあって永遠のいのちを持つためや。
- Question: この大阪の版は、SBL（ネストレ系）の本文とビザンチン本文の、どちらにもとづきますか。

### D7, Jhn.3.17-18: さばく in kana for κρίνω. Finding: adversarial-reader-1.

- adversarial-reader: Heard aloud or read in kana, さばく is first 捌く (filleting a fish, handling a crowd, selling off stock); write 裁く in kanji at least once, or use a spoken form that cannot be mistaken.
- keyterms list: κρίνω is さばく in this edition, every time (Q9), and a drafter or editor may not vary a key term; a person changes the list for the whole edition (P3). A note in 3:17 says it means a verdict of guilt.
- In the draft now: 世の中をさばくためやなくて / さばかれへん / もうさばかれてる
- Question: 「世の中をさばく」「もうさばかれてる」と聞いて、魚をさばくような意味に聞こえますか。

### D8, Jhn.3.18: Whether 信じへん人は、もうさばかれてる。 stands as its own short sentence. Finding: adversarial-reader-2.

- adversarial-reader: Said at home to a family member who does not believe, the short flat line lands as a verdict on the listener and can be quoted alone to threaten; keep the meaning but join it to its reason and to 3:17, with a note.
- drafter: Keeps the full weight of 'already judged' (P13, Q14), with a note that verse 17 stands before it and what 'already' means; no softer form is allowed.
- In the draft now: けど、信じへん人は、もうさばかれてる。神のひとり子の名前を信じてへんからや。
- Question: 18節は「もうさばかれてる。」で文を切るのと、「〜信じてへんからや」まで一つの文につなぐのと、家族に読むならどちらがいいですか。

### D9, Jhn.3.18, Jhn.3.20: れへん heard as passive or as 'cannot': さばかれへん, あばかれへんためや. Findings: adversarial-reader-10, back-translator-10, back-translator-15.

- adversarial-reader: In Osaka れへん also gives inability (the dialect reference O08 agrees), so さばかれへん can be 'cannot be judged' and あばかれへん 'cannot be exposed'; say さばかれることはない and あばかれへんように.
- back-translator: Heard さばかれへん as 'is not judged' (or 'will not be judged') and あばかれへんため as 'so as not to be exposed'.
- drafter: The plain Osaka negative へん on the passive (O04), keeping the passive of κρίνεται and ἐλεγχθῇ and the purpose ἵνα μὴ.
- In the draft now: さばかれへん / 自分の行いがあばかれへんためや
- Question: 「さばかれへん」「あばかれへん」は、「〜されない」と「〜されることができない」のどちらに聞こえますか。

### D10, Jhn.3.19: 悪やった and 人々 in 3:19. Findings: adversarial-reader-12, back-translator-13.

- adversarial-reader: No one says 悪やった; a speaker says 悪かった. 人々 is a written word; say 人は or みんな.
- keyterms list: πονηρός is 悪（悪だった）, kept apart from φαῦλος 悪いこと in 3:20 (P3, and the source brief keeps the two words apart); ἄνθρωπος is 人, and P9 allows 人々 or 人.
- back-translator: Heard 悪やった as 'evil', different from 悪い 'bad' in 3:20, and kept them apart.
- In the draft now: 人々は光より闇のほうを愛した。自分たちの行いが悪やったからや。
- Question: 19節の「自分たちの行いが悪やったからや」は、口で言って自然ですか。

### D11, Jhn.3.21: 真理を行う for ποιῶν τὴν ἀλήθειαν, and the long purpose sentence. Findings: adversarial-reader-11, back-translator-16.

- adversarial-reader: Truth is told or known in Japanese, not done; the second sentence is a long passive that cannot be said in one breath. Say 本当のことに生きる人 and split the purpose.
- drafter: 'Doing the truth' is an action the source brief says to keep; 真理を生きてる narrows the idiom. A note says it means living out what is true, not only telling it.
- back-translator: Literally 'does the truth'; odd in Japanese, and kept odd in English.
- In the draft now: けど、真理を行う人は、光のところに来る。自分の行いが、神にあって行われたもんやと明らかにされるためや。
- Question: 21節の「真理を行う人」は、聞いて意味がわかりますか。

### D12, Jhn.3.17, Jhn.3.20: なんでかって at the start of 3:17 and 3:20. Findings: dialect-checker-2, -4, -6, back-translator-9.

- dialect-checker: It leans toward chatty talk between two people and may sound casual in a calm statement; not in the reference. なんでかというと or なんでかいうたら may be what people say.
- drafter: なんでかって carries γὰρ as a spoken opener; listed no opener, with the final から alone, as the other option.
- back-translator: Heard it as 'the reason why is', introducing an explanation of the line before.
- In the draft now: なんでかって、神が子を世の中に遣わしはったのは… / なんでかって、悪いことをしてる人はみんな…
- Question: 17節と20節の文の頭の「なんでかって」は、家でまじめに話すときに自然ですか。

### D13, Jhn.3.16, Jhn.3.17: やなくて or やのうて in 滅びるんやなくて and さばくためやなくて. Findings: dialect-checker-3, -5.

- dialect-checker: O16 is an inference; no source opened gives either form for Osaka, so a speaker must say which.
- drafter: Chose やなくて and marked it unsure in dialect_forms.
- In the draft now: 滅びるんやなくて / さばくためやなくて
- Question: 「滅びるんやなくて」「さばくためやなくて」と「〜やのうて」、ふだん言うのはどちらですか。

### D14, Jhn.3.15-21: や at the end of almost every sentence. Finding: dialect-checker-1.

- dialect-checker: The register says not to force a dialect form into every sentence; no famous endings appear, but a speaker should say whether the steady や sounds like a performance.
- drafter: や is the plain copula (O01), used where standard Japanese would say だ.
- In the draft now: ためや, からや, ことや and the like at most line ends
- Question: 文の終わりがほとんど全部「や」になっています。続けて聞いて、わざとらしく聞こえませんか。

## What the editor changed

Nothing.

## Words where real usage is not known

No published description was found for these, or it describes other speech. A model's feeling is not a source.

| Verse | In the draft | Standard | Why unsure | Who says so |
|---|---|---|---|---|
| Jhn.3.16 | んやなくて | のではなくて | Not this but that; built from O01 and the reference lists it as unsure (やなくて or やのうて). | drafter: no source |
| Jhn.3.17 | ためやなくて | ためではなくて | Not this but that; the reference lists it as unsure. | drafter: no source |
| Jhn.3.20 | 来えへん | 来ない | The reference gives 来えへん and けえへん for 来る (confidence C); a speaker says which one a person in their 20s to 40s uses. | drafter: no source |
| Jhn.3.16 | 滅びるんやなくて | 滅びるのではなくて | 「滅びるんやなくて」と「滅びるんやのうて」、ふだん言うのはどちらですか。 | dialect checker: no-source-found |
| Jhn.3.17 | なんでかって | なぜなら, というのは | 文の頭の「なんでかって」は、家で落ち着いてまじめに話すときに自然ですか。「なんでかというと」や「なんでかいうたら」のほうが言いますか。 | dialect checker: no-source-found |
| Jhn.3.20 | なんでかって | なぜなら, というのは | 「なんでかって」が4節と7節で二回出ます。くり返しても自然ですか。 | dialect checker: no-source-found |
| Jhn.3.21 | けど | けれど |  | dialect checker: no-source-found |

## Mixing and caricature

- The dialect checker named no form of another place.
- Caricature risk, 2, 3, 4, 5, 6, 7, 8: Almost every sentence ends in や (ためや, からや, ことや; eight times in eight verses).. The register says not to force a dialect form into every sentence. No famous endings, stage forms or sound spelling appear, so the overall risk looks low, but a speaker should say whether the steady や at each line end sounds like a performance. Question: 「文の終わりがほとんど全部「や」になっています。続けて聞いて、わざとらしく聞こえませんか。」
- Caricature risk, 4, 7: なんでかって at the start of two sentences.. It leans toward chatty talk between two people; in a calm statement it may sound casual. Not in the reference, so this is a question, not a finding.

## What a listener understood

The adversarial reader saw only the draft and the reader profile. It retold it like this:

> Just as Moses once lifted up a snake in the wilderness, someone called the son of man has to be lifted up, so that everyone who believes can have a life that never ends. God loved the world so much that he gave his only child, so that people who believe in that child do not perish but have that life. God did not send the child to judge the world but so the world would be saved through him. Whoever believes is not judged, but whoever does not believe is already judged, because they did not believe in the name of God's only child. People loved darkness more than the light because their deeds were bad, and those who do bad things stay away from the light so they are not exposed, while those who do the truth come to the light.
