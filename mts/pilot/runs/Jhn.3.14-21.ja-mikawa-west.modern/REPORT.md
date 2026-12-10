# Pilot run: Jhn.3.14-21 for ja-mikawa-west

**DRAFT, NOT SCRIPTURE. A machine draft that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made by `mts/run_report.py` from the files in this folder. Who saw what is in `mts/roles/README.md`. The standard text beside the draft is the フリーダム・バイブル (Japanese Freedom Bible) (Public Domain); no drafting or checking role saw it.

**What did not go as planned in this run:**

- This run applies the register "modern mixed" decided on 2026-12-10 (mts/METHOD.md, Register: modern mixed): a speaker in their 20s to 40s, mostly standard Japanese, the dialect in endings, copula, negation, a few common verbs and the respectful style. It is set in the profile and the dialect file, and drafter version 3, dialect checker version 2 and adversarial reader version 2 apply it. The earlier run aimed at a speaker of about 60.
- Other inputs changed on 2026-12-10 by a person's decision, relayed by the project's master session: the key term for God in home editions is 神, not 神さま (keyterms/ja.json, preface Q3, Q12, Q13); the profile's register lists the person's answers to the questions about the first drafts (decided_wording, accepted_either), so the drafter and the checkers saw them.
- The base text is SBL, not Byz, on the master's decision of 2026-12-10 (the MACULA ids and Open Logos alignments are SBLGNT). Stage (b) and (b2) were built from data already here with meaning.py --base SBL and passage_context.py --base SBL, with no new code. The SBL words are those STEPBible TAGNT tags for that edition; their order is TAGNT's line order, which TAGNT marks as undisplaced in all eight verses, and was not checked against a printed SBLGNT. The text differs from Byz in 3:15 (ἐν αὐτῷ, without μὴ ἀπόληται ἀλλ᾽), 3:16 and 3:17 (without αὐτοῦ) and the order of 3:19 (αὐτῶν πονηρὰ).
- Because the base text changed, the source brief is new: a fresh source reader wrote it in the Nagoya run (Jhn.3.14-21.ja-nagoya.modern), and the Osaka and West Mikawa runs reuse it. The earlier runs used the Byz brief of the earlier Nagoya run.
- Each model role was a fresh agent on claude-opus-5-5, handed only this message, the same for every role: "Read the file <prompt path> and do exactly what it says. That file is your whole task. Open no other file and run no command except what you need to read that file and to write your answer. The file is long: read it in parts if you need to. Write your answer, only the JSON it asks for, to <answer path>, and nothing else. Then reply with the single word done." The session that started the agents had read the Greek and the earlier runs; it wrote no role's answer and changed none. No audit.json was written: the agents' transcripts were not read for this run.
- No editor changed a verse, so there is no recheck.
- Steps that differ from the earlier West Mikawa run: drafter version 3 and editor version 2 in place of version 1; the back-translator and the adversarial reader on claude-opus-5-5 in place of claude-sonnet-5-5. The person's choice of 2026-12-04 for 3:19 (行いが悪だった) did not need to be put in again: the drafter wrote 悪だった itself, and the firmer must in 3:14 (上げられんといかん) is the drafter's.
- After the roles, the K20 M4 Pro master session chose wording under its standing rule to decide without waiting (person.json, pipeline.py decide): in 3:17 the added "his own" before the Son becomes an added "God's", so the title stands as in the other drafts (the key term 子 of the run's term map stays; 口語訳 has 御子); in 3:19 the link that said "even though" becomes a plain "and"; and the written link for "for" in 3:16, 3:17 and 3:20 becomes a spoken one, as in the Osaka draft. A fresh recheck-person agent called 3:16, 3:17 and 3:20 the same and 3:19 worse, because the source brief reads this kai as an "and yet" turn. So the gate stays closed on 3:19, where the doctrine reader and the recheck disagree; a person has to choose between them. The point on 3:17 is settled.

## The draft beside a standard text

**Jhn.3.14**

| | |
|---|---|
| Draft | そして、モーセが荒れ野で蛇を上げたのと同じように、人の子も上げられんといかん。 |
| フリーダム・バイブル (Japanese Freedom Bible) | モーセが荒野で蛇を上げたように、人の子も上げられなければなりません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | And, in the same way that Moses lifted up the snake in the wilderness, the Son of Man too must be lifted up. |
| Note | The serpent is the bronze snake Moses set on a pole in the wilderness (Numbers 21:8-9). Source: the Greek and the Old Testament reference. |
| Note | 上げる here can mean both raised on a pole (pointing to the cross) and raised to honor; the Greek word carries both. Source: source brief, ambiguities. |
| Note | 人の子 (the Son of Man) is a title Jesus uses for himself, not 'a human child'. |

**Jhn.3.15**

| | |
|---|---|
| Draft | それは、信じとる人がみんな、［人の子］にあって永遠のいのちを持つためだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | That is so that the people who believe, all of them, may have eternal life in [the Son of Man]. |
| Note | The Byzantine text and the Textus Receptus read 'everyone who believes in him should not perish but have eternal life', as in verse 16. This draft follows SBL. Source: STEPBible TAGNT variants. |
| Note | にあって may go with 持つ (has life in him) or with 信じとる (believes in him); the Greek allows both. |

**Jhn.3.16**

| | |
|---|---|
| Draft | なんでかっていうと、神はこんなふうに世の中を愛して、ひとり子を与えたんだ。［ひとり子］を信じとる人がみんな、滅びるんじゃなくて、永遠のいのちを持つためだ。 |
| First draft, before the editor | というのも、神はこんなふうに世の中を愛して、ひとり子を与えたんだ。［ひとり子］を信じとる人がみんな、滅びるんじゃなくて、永遠のいのちを持つためだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神は世をこれほどまでに愛し、そのひとり子をお与えになりました。それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | For, God loved the world in this way, and gave the only child. So that the people who believe in [the only child], all of them, do not perish but have eternal life. |
| Note | 神 here is the one God who made all things, not one of many gods. |
| Note | ひとり子 renders a Greek word that means 'only, unique, one of a kind'; older readings take it as 'only begotten'. Source: source brief, ambiguities. |
| Note | Some Greek manuscripts (the Byzantine text) read 'his only Son'. This draft follows SBL. |
| Note | Whether Jesus is still speaking here or John comments is not settled by the Greek; no quotation mark is opened (P12, Q4). |

**Jhn.3.17**

| | |
|---|---|
| Draft | なんでかっていうと、神が［神の］子を世の中に送ったのは、世の中をさばくためじゃなくて、世の中が［子］を通して救われるためだ。 |
| First draft, before the editor | というのも、神が［自分の］子を世の中に送ったのは、世の中をさばくためじゃなくて、世の中が［子］を通して救われるためだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神が御子を世に遣わされたのは、世を裁くためではなく、御子を通して世が救われるためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | For, the reason God sent [his own] child into the world was not to judge the world, but so that the world would be saved through [the child]. |
| Note | さばく here, as in verse 18, means the verdict of guilt; the Greek uses one word for judge and condemn. Source: preface Q9. |
| Note | The Byzantine text reads 'his Son' here; ［自分の］ happens to match it, but in this draft it is an added word. |

**Jhn.3.18**

| | |
|---|---|
| Draft | ［ひとり子］を信じとる人は、さばかれん。けど、信じとらん人は、もうさばかれとる。神のひとり子の名前を信じとらんからだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 御子を信じる者は裁かれません。信じない者はすでに裁かれています。神のひとり子の名を信じていないからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | The person who believes in [the only child] is not judged. But the person who does not believe has already been judged. Because [they] do not believe the name of God's only child. |
| Note | もう (already): the judgment is not only in the future; the one who does not believe stands under it now. Verse 17 says God sent the Son to save. Source: preface Q14. |
| Note | 名前 stands for the person and who he is. |

**Jhn.3.19**

| | |
|---|---|
| Draft | さばきっていうのは、こういうことだ。光が世の中に来とる。そして、人は光より闇のほうを愛した。自分らの行いが悪だったでだ。 |
| First draft, before the editor | さばきっていうのは、こういうことだ。光が世の中に来とるのに、人は光より闇のほうを愛した。自分らの行いが悪だったでだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | その裁きとは、光が世に来たのに、人々が光よりも闇を愛したということです。彼らの行いが悪かったからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | Judgment is this kind of thing. Even though the light has come into the world, people loved the darkness more than the light. Because their own deeds were evil. |
| Note | 光 may point to the Son who came into the world and also to God's truth shown openly; the Greek allows both. The image is kept as light. |
| Note | 愛した is the same word as God's love in verse 16, now turned toward darkness. |

**Jhn.3.20**

| | |
|---|---|
| Draft | なんでかっていうと、悪いことをやっとる人はみんな、光を憎んで、光のところへ来ん。自分の行いがあばかれんようにだ。 |
| First draft, before the editor | というのも、悪いことをやっとる人はみんな、光を憎んで、光のところへ来ん。自分の行いがあばかれんようにだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 悪を行う者は皆、光を憎み、自分の行いが明るみに出されないように、光のもとへ来ません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | For, everyone who is doing bad things hates the light and does not come to the light. So that their own deeds will not be exposed. |
| Note | あばかれる: exposed and so shown to be wrong; the Greek word holds both. |

**Jhn.3.21**

| | |
|---|---|
| Draft | けど、真理を行う人は、光のところへ来る。自分の行いが神にあってなされたもんだと、明らかになるようにだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | しかし、真理を行う者は、自分の行いが神にあってなされたことが明らかになるように、光のもとへ来ます。」 |
| Back-translation of the first draft, by a reader who saw only the Japanese | But the person who does the truth comes to the light. So that it becomes clear that their own deeds are things done in God. |
| Note | 神にあって means done in God: in fellowship with him, by his help, and in keeping with his will; the Greek leaves which open. Source: preface Q13. |
| Note | 真理を行う is doing what is true and faithful, not only telling the truth. |
| Note | ὅτι may also be read 'because': the deeds can be shown openly because they were done in God (なされたもんだで). This draft takes 'that', what becomes plain. Source: source brief, ambiguities. |

The back-translator recognized the text. Its own words: I recognized this as a passage from the Gospel of John (chapter 3, the 'God so loved the world' passage). That may pull me toward familiar English wording, for example 'Son of Man', 'only begotten', 'believe in the name'. I tried to resist this: I wrote 'only child', 'believe the name' (as the Japanese says with を), 'in this way' rather than 'so', and 'the world' for 世の中 even though it leans to 'society'. Where I may still have smoothed the wording from memory, it is most likely in line 1 ('Son of Man' as a title) and line 4 ('his own' child).

## Numbers

These count what the roles wrote. They are not a score, and fewer findings do not mean a better draft.

| What | Count |
|---|---|
| meaning units | 25 |
| units by status first draft | kept 25 |
| findings by role | shape-and-terms 6; back-translator 17; accuracy-checker 9; doctrine-reader 12; adversarial-reader 12; dialect-checker 3 |
| findings | 59 |
| editor decisions | fixed 2; open-disagreement 30; not-a-problem 27 |
| verses edited | 0 |
| open disagreements | 17 |
| script counts first draft | key term places 53; key term places kept 53; linking words 24; linking words not found 4; added spans 5; characters 380; dialect forms 14; dialect forms sourced 11; dialect forms unsure 3; dialect marker hits 0; negatives in greek 7; negatives found in draft 9; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script counts final text | key term places 53; key term places kept 53; linking words 24; linking words not found 4; added spans 5; characters 392; dialect forms 14; dialect forms sourced 11; dialect forms unsure 3; dialect marker hits 0; negatives in greek 7; negatives found in draft 12; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script findings final text | 9 |
| answers refused | 0 |
| models | K20 M4 Pro master session, claude-opus-5-5 |
| longest run shared with an existing text in characters | bungo 4; jpnm 15; kougo 9 |
| for comparison longest run two published texts share | bungo and jpnm 5; bungo and kougo 6; jpnm and kougo 11 |
| open choices the drafter listed itself | 26 |
| dialect forms by status first draft | shared-with-neighbors 12 |

## Open disagreements

Nothing here was averaged. The draft keeps the wording it had, and a person answers.

### D1, Jhn.3.14, Jhn.3.16: οὕτως stands in 3:14 (同じように ... も) and 3:16 (こんなふうに) with two different Japanese words, so the echo is not heard.

- shape-and-terms: The Greek says οὕτως twice; P4 says a repeated word is heard again, and the draft does not record it as one term.
- drafter: In 3:14 οὕτως completes the comparison with Moses (同じように ... も); in 3:16 こんなふうに takes the manner reading, which can point back to 3:14, while こんなに would take degree. The Greek allows both readings.
- back-translator: こんなふうに can be read as 'so much' or 'in this way'; the Japanese leans to manner.
- In the draft now: 3:14 同じように、人の子も ... ; 3:16 神はこんなふうに世の中を愛して
- Question: 14節の「同じように」と16節の「こんなふうに」は、ギリシャ語では同じ言葉です。同じ言葉にそろえたほうがいいですか、今のままでいいですか。

### D2, Jhn.3.16: ὥστε (an actual result) is carried only by the て form 愛して、ひとり子を与えたんだ.

- accuracy-checker: ὥστε marks the giving as the result of the love; て joins two acts in sequence, so the result link is softer (P2). Suggests 愛して、それで or ほど.
- shape-and-terms: Of four links in the Greek, three are named and found in the draft.
- drafter: て carries the link and 与えたんだ states that the giving happened; the drafter asked a reviewer to check that it reads as real. ほど would also pick the degree reading of οὕτως, which D1 leaves open.
- In the draft now: 神はこんなふうに世の中を愛して、ひとり子を与えたんだ。
- Question: 「世の中を愛して、ひとり子を与えたんだ」で、愛したから与えた、と聞こえますか。それとも「愛して、それで与えたんだ」のように言ったほうがいいですか。

### D3, Jhn.3.19: καὶ rendered のに ('even though'), and δέ at the start of the verse with no word of its own. (a person has decided this, see below)

- doctrine-reader: The Greek has a plain 'and'; のに is a chosen concessive reading, defensible but unmarked, and δέ has no counterpart. Either use a joining form (光が世の中に来とって、人は ...) or keep のに and say in a note that the Greek has 'and'.
- shape-and-terms: Of five links in the Greek, three are named and found in the draft.
- drafter: The source brief says this καὶ carries an 'and yet' turn: the light came and still they chose darkness. δέ is a mild link, carried by starting a new sentence.
- In the draft now: さばきっていうのは、こういうことだ。光が世の中に来とるのに、人は光より闇のほうを愛した。
- Question: 「光が世の中に来とるのに」の「のに」でいいですか。それとも「来とって」のように、ただつなぐ言い方のほうがいいですか。

### D4, Jhn.3.14: How 蛇を上げた and 人の子も上げられんといかん are heard aloud.

- adversarial-reader: 上げる is heard as making an offering (お供えを上げる), so 蛇を上げた can sound like snake worship; and 上げられる can be heard as the potential 'be able to lift', so the Son seems to lift something. Suggests 高く上げた, ［棒の上に］, 掲げた, or 高く上げられんといかん.
- key-term list and drafter: 上げる is the listed key term for ὑψόω, and the same verb must stand for Moses and for the Son (P3, P4). The passive is in 上げられ, the 3:14 note gives Numbers 21:8-9 and the pole, and the drafter lists 高く上げられる as leaning to 'exalted'.
- In the draft now: そして、モーセが荒れ野で蛇を上げたのと同じように、人の子も上げられんといかん。
- Question: 「蛇を上げた」「人の子も上げられんといかん」を聞いて、お供えを上げる意味や、「持ち上げることができる」の意味に聞こえますか。「高く上げる」と言ったほうがわかりやすいですか。

### D5, Jhn.3.17: ［自分の］子 for the title 'the Son'. (a person has decided this, see below)

- doctrine-reader: 自分の子 is an everyday family phrase, 'his own kid', so the title reads weaker than ひとり子 in 3:16 and 神のひとり子 in 3:18. Options: ［ひとり］子 or ［神の］子, marked, as Q12 allows. A speaker judges whether it is heard as a title.
- drafter: ［自分の］ is added so that bare 子 is not heard as 'a kid', and it is marked; the note says it matches the Byzantine 'his' but is an added word here. The drafter lists ［ひとり］子 or 神の子 as the other options.
- accuracy-checker: The bracket matches another edition's reading; drop it or keep it with a variant note (that note is in the draft).
- In the draft now: 神が［自分の］子を世の中に送ったのは
- Question: 「神が［自分の］子を世の中に送った」の「自分の子」は、ふつうの家の子どものように聞こえますか。「ひとり子」や「神の子」のほうがいいですか。

### D6, Jhn.3.18: ［ひとり子］ for αὐτὸν at the start of 3:18.

- accuracy-checker: The Greek has only αὐτὸν, pointing back to υἱὸν in 3:17; ひとり子 brings μονογενής forward from later in the verse, while Q12 asks for whichever word the Greek has just said. Suggests ［子］ or leaving the object out.
- drafter: Q12 names そのひとり子 or 神の子 as the ways to name him, and the draft uses ［ひとり子］ for the same pronoun in 3:16, marked as added. Leaving the object out is listed in uncertain.
- In the draft now: ［ひとり子］を信じとる人は、さばかれん。
- Question: 18節の初めは「［ひとり子］を信じとる人は」のままでいいですか。「［子］を信じとる人は」か、「信じとる人は」だけのほうがいいですか。

### D7, Jhn.3.18: 名前を信じとらん for εἰς τὸ ὄνομα.

- accuracy-checker: εἰς τὸ ὄνομα is trust into the name, the person; 名前を信じる is heard as believing the name itself. Suggests 名前を信じて頼っとらん or a note; a person decides.
- back-translator: With を it reads 'does not believe the name', not 'believe in the name'.
- drafter: 名前 and 信じる are listed key terms, and the 3:18 note says 名前 stands for the person and who he is.
- In the draft now: 神のひとり子の名前を信じとらんからだ。
- Question: 「神のひとり子の名前を信じとらん」は、その人そのものを信じていない、という意味に聞こえますか。それとも名前だけの話に聞こえますか。

### D8, Jhn.3.18, Jhn.3.19: The reason ending: からだ in 3:18, 悪だったでだ in 3:19.

- dialect-checker: No source describes で for because followed by だ at the end of a sentence; and 3:18 uses から where 3:19 uses で. Which is natural, and should they match?
- adversarial-reader: 悪だったでだ is stiff and the stacked でだ sounds forced; a local in their 20s to 40s would say 悪かったで or 悪かったからだ. The switch from からだ in 3:18 stands out.
- back-translator: Reads でだ as 'it is because', regional で plus だ.
- drafter: で for because is sourced (M08), but the ending でだ is marked unsure, with からだ as the other option. 悪（悪だった） is the listed key term for πονηρός, kept apart from 悪いこと (φαῦλος), so 悪かった would change a key term (P3).
- In the draft now: 3:18 信じとらんからだ。 3:19 自分らの行いが悪だったでだ。
- Question: 理由を言う文の終わりは「〜でだ」と「〜からだ」のどちらが自然ですか。18節（信じとらんからだ）と19節（悪だったでだ）はそろえたほうがいいですか。

### D9, Jhn.3.21: 真理を行う人.

- adversarial-reader: 真理 brings オウム真理教 to mind for a Japanese family, and 'do the truth' is not said at home, so it sounds like a sect slogan. If 真理 is fixed, add a short note; otherwise ask a speaker about plain words such as ほんとのことをやっとる人.
- back-translator: Literally 'does the truth'; odd in Japanese as in English, left literal.
- key-term list and drafter: 真理 is the listed key term for ἀλήθεια (P3), and the 3:21 note says 真理を行う is doing what is true and faithful, not only telling the truth. 真理に生きる would narrow the idiom.
- In the draft now: けど、真理を行う人は、光のところへ来る。
- Question: 「真理を行う人」は、家族に読んで意味がわかりますか。変な宗教の言葉のように聞こえますか。

### D10, Jhn.3.15, Jhn.3.21: にあって and なされたもんだ (ἐν αὐτῷ, ἐν θεῷ ἐστιν εἰργασμένα).

- accuracy-checker: εἰργασμένα is of the same family as ἔργα; 行い and なされた share no root, so the echo is lost (P4). Suggests 行われたもん.
- adversarial-reader: にあって and なされた are written Bible language that nobody says at home, and なされたもん sounds half sermon and half kitchen. Ask a speaker about 神と一緒にやったもん or 神によってやったもん, with the readings of ἐν in a note.
- drafter: 行われた keeps the family but clashes with 真理を行う. 神にあって follows Q13 because it can only mean the one God and leaves the three readings open; 一緒に or によって would each pick one.
- In the draft now: 3:15 ［人の子］にあって永遠のいのちを持つ; 3:21 自分の行いが神にあってなされたもんだと
- Question: 「神にあってなされたもんだ」は、家で話す言葉として意味が通じますか。「行われたもん」や「やったもん」のほうがいいですか。

### D11, Jhn.3.18: The tone of けど、信じとらん人は、もうさばかれとる。

- adversarial-reader: In plain home speech it lands as a verdict on the people at the table, and もう with とる sounds like a finished fact about them. A note on 3:17 may be enough, or a calmer ending such as もうさばかれとるんだ.
- rules P13 and Q14, and the drafter: Judge keeps its full weight and is not softened; verse 17 stands before it, and the 3:18 note says what 'already' means and points to 3:17.
- In the draft now: けど、信じとらん人は、もうさばかれとる。
- Question: 「信じとらん人は、もうさばかれとる」は、冷たく責める言い方に聞こえますか。「もうさばかれとるんだ」のほうが落ち着いて聞こえますか。

### D12, Jhn.3.16: 与えた with no receiver.

- adversarial-reader: 与える needs a receiver in daily speech; without one a listener who thinks of many gods hears a child handed over as a sacrifice and asks 'to whom?'. Consider ［世の中に］与えた or a note that the gift is to the world.
- drafter and source brief: The Greek gives no receiver, and ἔδωκεν can mean gave as a gift or gave up to death; adding ［世の中に］ would pick the first. The drafter lists 差し出した as the other option.
- In the draft now: ひとり子を与えたんだ。
- Question: 「ひとり子を与えたんだ」を聞いて、誰に与えたのかわからなくて気になりますか。

### D13, Jhn.3.15, Jhn.3.16: How 永遠のいのち is heard.

- adversarial-reader: A listener hears never dying in the body, or an endless round of rebirth, which sounds like a threat. Keep the term and add a note that it is life with God that death does not end.
- key-term list and rule P11: 永遠のいのち is the listed key term. A note must name its source and must not settle a question on which churches differ; the profile lists what notes may explain, and this is not among them.
- In the draft now: 永遠のいのちを持つ (3:15, 3:16), with no note on its meaning
- Question: 「永遠のいのち」と聞いて、何を思いますか。意味を説明する注があったほうがいいですか。

### D14, Jhn.3.17, Jhn.3.18, Jhn.3.19: さばく written in kana.

- adversarial-reader: Heard aloud, さばく is also 捌く, cutting up a fish, the use most heard in a kitchen; a cousin may joke after もうさばかれとる. Ask whether 裁かれん in kanji, or context, is enough.
- key-term list: さばく and さばき are the listed key terms (Q9), written in kana; the drafter may not vary them (P3).
- In the draft now: さばく, さばかれん, さばかれとる, さばき
- Question: 「もうさばかれとる」を聞いて、魚をさばく意味が浮かびますか。漢字で「裁かれとる」と書いたほうがいいですか。

### D15, Jhn.3.19: 人は光より闇のほうを愛した.

- adversarial-reader: 愛した with 闇 as object sounds like an anime villain to a younger listener, and 闇 brings 闇バイト to mind, so the charge loses weight. Keep the words, and ask whether 闇のほうが好きだった or a note helps.
- rules P4, P5 and Q6: 愛した must echo God's love in 3:16, and 光 and 闇 stay images. Q6 leaves it to a speaker whether 愛する can be said aloud.
- In the draft now: 人は光より闇のほうを愛した。
- Question: 「人は光より闇のほうを愛した」は、家族に読んで真面目に聞こえますか。

### D16, Jhn.3.16, Jhn.3.17, Jhn.3.20: というのも at the start of three verses.

- adversarial-reader: Three というのも sound like excuses or a lecture; in 3:20 悪いことをやっとる人 sounds like criminals, so the family hears it as about others. Check aloud whether one can be だって or dropped.
- rules P2 and P4, and the drafter: Each is γάρ in the Greek; links between sentences stay close to the Greek and a repeated word is heard again.
- In the draft now: というのも、 (3:16, 3:17, 3:20)
- Question: 16節、17節、20節の初めに「というのも」が三回あるのは、言い訳のように聞こえますか。

### D17, whole passage: Density of とる and ん across the passage.

- dialect-checker: とる and ん come in about nine places; no famous endings, no respectful dialect verbs. The density looks light to middle, but a speaker should say whether repeated とる starts to sound put on.
- profile register: The register modern mixed asks for the dialect mainly in endings, copula and negation, with ん, とる and で named; only speakers judge naturalness (D5).
- In the draft now: 信じとる, 信じとらん, さばかれとる, 来とる, やっとる, さばかれん, 来ん, いかん
- Question: 全体として、家で落ち着いて話している言葉に聞こえますか。「とる」が続いてわざとらしく聞こえるところはありますか。

## What the editor changed

Nothing.

## What a person decided

3:17 というのも、神が［自分の］子を becomes なんでかっていうと、神が［神の］子を. 3:19 来とるのに becomes 来とる。そして. 3:16 and 3:20 というのも become なんでかっていうと. Everything else is kept. (K20 M4 Pro master session, 2026-12-10; Answers of 2026-12-10 by the K20 M4 Pro master session, under its standing rule to decide without waiting, relayed to this session: in 3:17 the Son is named as a title (［神の］子, keeping the key term 子 of the run's term map; 口語訳 has 御子), the contrast in 3:19 goes (のに becomes a plain そして, as the Greek has kai), and the written link というのも becomes a spoken one, as in the Osaka draft.)

- Jhn.3.16: というのも、神は → なんでかっていうと、神は (it answers )
- Jhn.3.17: というのも、神が［自分の］子を → なんでかっていうと、神が［神の］子を (it answers doctrine-reader-1, doctrine-reader-3, accuracy-checker-1, accuracy-checker-5)
- Jhn.3.19: 来とるのに、人は → 来とる。そして、人は (it answers doctrine-reader-2, doctrine-reader-4)
- Jhn.3.20: というのも、悪いこと → なんでかっていうと、悪いこと (it answers )

A new reader with the Greek looked at it: Jhn.3.16: same. γὰρ 'for' is still rendered as an explaining link: なんでかっていうと says 'the reason is', as というのも did. The link to 3:14-15 is kept, nothing is added or lost. The change is register only, and it is used the same way in 3:17 and 3:20, so the three γὰρ links still sound alike.; Jhn.3.17: same. Two changes. γὰρ: なんでかっていうと for というのも, same as 3:16. τὸν υἱὸν: the Greek has 'the Son' with no possessive, so both ［自分の］ and ［神の］ are added words, and both stay marked. ［神の］子 follows Q12 and cannot be heard as anyone's son but God's, while 自分の was also clear here. The cost is that 神が［神の］子を says 神 twice and comes close to the title 'Son of God', which the Greek keeps for 3:18 (τοῦ μονογενοῦς υἱοῦ τοῦ θεοῦ); the brackets show it is not in this verse. No key term, repetition or link is broken: 世の中 three times, さばく, and the οὐ ... ἀλλ᾽ purpose contrast all stand.; Jhn.3.19: worse. Greek: ὅτι τὸ φῶς ἐλήλυθεν εἰς τὸν κόσμον, καὶ ἠγάπησαν οἱ ἄνθρωποι μᾶλλον τὸ σκότος ἢ τὸ φῶς. The source brief says this καὶ carries an 'and yet' turn: the light came and still people chose darkness. 来とるのに kept that turn; 来とる。そして、 is a plain 'and then' and drops it. The split also makes a new sentence, so it is less clear that both clauses together are what αὕτη ... ἡ κρίσις ὅτι points to; a reader can take the judgment to be only 'the light has come'. The perfect ἐλήλυθεν (来とる), 愛した as the echo of 3:16, and 光 and 世の中 are all kept.; Jhn.3.20: same. γὰρ 'for' explaining 3:19 is still an explaining link with なんでかっていうと, the same as というのも. The rest of the verse is unchanged, and the mirror with 3:21 (来ん / 来る, あばかれん / 明らかになる) stands.
- Finding, Jhn.3.19 (minor): The 'and yet' turn of καὶ is lost, and splitting the sentence loosens the tie of both clauses to ἡ κρίσις ὅτι.
- Finding, Jhn.3.17 (question): The added ［神の］ is marked and allowed by Q12, but it says 神 twice in a row and sounds close to the title 'Son of God', which the Greek uses in 3:18, not here.

Nobody has said yes to the draft as a whole: no speaker and no reader of Greek has checked it.

## Words where real usage is not known

No published description was found for these, or it describes other speech. A model's feeling is not a source.

| Verse | In the draft | Standard | Why unsure | Who says so |
|---|---|---|---|---|
| Jhn.3.18 | 信じとらん | 信じていない | とる with ん for an ongoing and settled not-believing; the reference marks it inference for Mikawa. | drafter: no source |
| Jhn.3.19 | 悪だったでだ | 悪だったからだ | で for because is sourced; closing a reason sentence with でだ is not described in the reference. | drafter: no source |
| Jhn.3.20 | あばかれんように | あばかれないように | Negative purpose built from ん; the reference marks it inference, though the register accepts あばかれんようにだ as natural. | drafter: no source |

## Mixing and caricature

- The dialect checker named no form of another place.
- Caricature risk, whole: とる and ん appear in about nine places across eight lines (信じとる, 信じとらん, さばかれとる, 来とる, やっとる, さばかれん, 来ん, いかん); no famous endings (じゃん, だら, りん), no respectful dialect verbs, no sound spelling.. The forms are the common grammar the register asks for and the density looks light to middle. A question for a speaker: does the whole read as calm home speech, or does the repeated とる start to sound put on? （全体として、家で落ち着いて話している言葉に聞こえますか。「とる」が続いてわざとらしく聞こえるところはありますか。）
- Caricature risk, 6: the sentence ending 悪だったでだ. No source describes で for because followed by だ at the end of a sentence; an unusual ending can stand out to a speaker. Asked as a question, not a finding.

## What a listener understood

The adversarial reader saw only the draft and the reader profile. It retold it like this:

> Long ago Moses lifted up a snake in the wild land, and in the same way someone called 人の子 has to be lifted up, so that everyone who believes gets a life that never ends. God loved the world so much that he gave his only child, so that whoever believes in that child does not perish but gets that never ending life. God did not send the child to judge the world but so the world could be saved through him; whoever believes is not judged, and whoever does not believe is judged already, because they do not believe the name of God's only child. The judgment is that light came into the world and people loved the dark more, because what they did was bad. People doing bad things hate the light and stay away so they are not exposed, but people who do the truth come to the light so it shows that what they did was done in God.
