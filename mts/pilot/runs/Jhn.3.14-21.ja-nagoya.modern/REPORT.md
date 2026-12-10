# Pilot run: Jhn.3.14-21 for ja-nagoya

**DRAFT, NOT SCRIPTURE. A machine draft that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made by `mts/run_report.py` from the files in this folder. Who saw what is in `mts/roles/README.md`. The standard text beside the draft is the フリーダム・バイブル (Japanese Freedom Bible) (Public Domain); no drafting or checking role saw it.

**What did not go as planned in this run:**

- This run applies the register "modern mixed" decided on 2026-12-10 (mts/METHOD.md, Register: modern mixed): a speaker in their 20s to 40s, mostly standard Japanese, the dialect in endings, copula, negation, a few common verbs and the respectful style. It is set in the profile and the dialect file, and drafter version 3, dialect checker version 2 and adversarial reader version 2 apply it. The earlier run aimed at a speaker of about 60.
- Other inputs changed on 2026-12-10 by a person's decision, relayed by the project's master session: the key term for God in home editions is 神, not 神さま (keyterms/ja.json, preface Q3, Q12, Q13); the profile's register lists the person's answers to the questions about the first drafts (decided_wording, accepted_either), so the drafter and the checkers saw them.
- The base text is SBL, not Byz, on the master's decision of 2026-12-10 (the MACULA ids and Open Logos alignments are SBLGNT). Stage (b) and (b2) were built from data already here with meaning.py --base SBL and passage_context.py --base SBL, with no new code. The SBL words are those STEPBible TAGNT tags for that edition; their order is TAGNT's line order, which TAGNT marks as undisplaced in all eight verses, and was not checked against a printed SBLGNT. The text differs from Byz in 3:15 (ἐν αὐτῷ, without μὴ ἀπόληται ἀλλ᾽), 3:16 and 3:17 (without αὐτοῦ) and the order of 3:19 (αὐτῶν πονηρὰ).
- Because the base text changed, the source brief is new: a fresh source reader wrote it in the Nagoya run (Jhn.3.14-21.ja-nagoya.modern), and the Osaka and West Mikawa runs reuse it. The earlier runs used the Byz brief of the earlier Nagoya run.
- Each model role was a fresh agent on claude-opus-5-5, handed only this message, the same for every role: "Read the file <prompt path> and do exactly what it says. That file is your whole task. Open no other file and run no command except what you need to read that file and to write your answer. The file is long: read it in parts if you need to. Write your answer, only the JSON it asks for, to <answer path>, and nothing else. Then reply with the single word done." The session that started the agents had read the Greek and the earlier runs; it wrote no role's answer and changed none. No audit.json was written: the agents' transcripts were not read for this run.
- No editor changed a verse, so there is no recheck.
- Steps that differ from the earlier Nagoya run: a new source reader (above); drafter version 3 and editor version 2 in place of version 1; the back-translator and the adversarial reader on claude-opus-5-5 in place of claude-sonnet-5-5. The person's choice of 2026-12-04 for 3:19 (行いが悪だった) did not need to be put in again: the drafter wrote 悪だった itself.
- After the roles, the K20 M4 Pro master session chose wording under its standing rule to decide without waiting (person.json, pipeline.py decide): in 3:19 the link that said "and yet" becomes a plain "and", and the written link for "for" in 3:16 and 3:17 becomes a spoken one, as in the Osaka draft. A fresh recheck-person agent called 3:16 and 3:17 the same and 3:19 worse, because the source brief reads this kai as an "and yet" turn. So the gate stays closed on 3:19, where the doctrine reader and the recheck disagree; a person has to choose between them.
- The session that wrote the decision file first listed the wrong bracketed word under "added" in 3:17. It corrected that list before any role read the file; the log keeps both lines of the decision (log.jsonl), and no verse text changed.

## The draft beside a standard text

**Jhn.3.14**

| | |
|---|---|
| Draft | そして、モーセが荒れ野で蛇を上げたように、人の子も、そのように上げられんといかん。 |
| フリーダム・バイブル (Japanese Freedom Bible) | モーセが荒野で蛇を上げたように、人の子も上げられなければなりません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | And, just as Moses lifted up the snake in the wild land, the son of man too, in that same way, must be lifted up. |
| Note | モーセが荒れ野で青銅の蛇を竿の上に掲げた出来事（民数記21章）を指す。 |
| Note | 「上げられる」は、十字架の上に上げられることと、高く上げられて栄光を受けることの両方に読める（ヨハネ12:32-33参照）。 |
| Note | 「人の子」はイエスが自分を指して使う呼び名で、「ある人の子ども」という意味ではない。 |

**Jhn.3.15**

| | |
|---|---|
| Draft | それは、信じとる人がみんな、［人の子］にあって永遠のいのちを持つためだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | That is so that all the people who are believing may have eternal life in [the son of man]. |
| Note | 「［人の子］にあって」は「人の子に結ばれて」という意味。ギリシア語の「彼にあって」は「信じる」にかかるとも読め、その場合は「［人の子］を信じとる人がみんな、永遠のいのちを持つ」となる。 |
| Note | ビザンティン本文などは「彼を信じる者が一人も滅びず、永遠のいのちを持つ」と16節と同じ形で読む。この下書きはSBL本文に従う。 |

**Jhn.3.16**

| | |
|---|---|
| Draft | なんでかっていうと、神は世の中をこんなふうに愛したんだわ。それで、ひとり子を与えたんだ。それは、［ひとり子］を信じとる人がみんな、滅びるんじゃなくて、永遠のいのちを持つためだ。 |
| First draft, before the editor | というのは、神は世の中をこんなふうに愛したんだわ。それで、ひとり子を与えたんだ。それは、［ひとり子］を信じとる人がみんな、滅びるんじゃなくて、永遠のいのちを持つためだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神は世をこれほどまでに愛し、そのひとり子をお与えになりました。それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | That is because God loved the world in this way, you know. And so he gave his only child. That is so that all the people who are believing in [the only child] do not perish, but have eternal life. |
| Note | ここで「神」は、すべてを造った唯一の神を指す。多くの神々の一つではない。 |
| Note | 「こんなふうに」は、14節の「そのように」と同じ語。神の愛し方が、子が上げられることと結びついている。「これほどまでに」と程度の意味に読む人もいる。 |
| Note | 「ひとり子」は「ただひとりの、比べるもののない子」とも「ひとりだけ生まれた子」とも訳される。 |
| Note | ギリシア語には引用符がない。16節から21節がイエスの言葉の続きか、ヨハネの説明かは、学者や訳によって分かれる。 |
| Note | ビザンティン本文は「自分のひとり子」と「自分の」を加える。 |

**Jhn.3.17**

| | |
|---|---|
| Draft | なんでかっていうと、神が［自分の］子を世の中に送ったのは、世の中をさばくためじゃない。そうじゃなくて、［神の子］によって世の中が救われるためだ。 |
| First draft, before the editor | というのも、神が［自分の］子を世の中に送ったのは、世の中をさばくためじゃない。そうじゃなくて、［神の子］によって世の中が救われるためだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神が御子を世に遣わされたのは、世を裁くためではなく、御子を通して世が救われるためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | That is also because the reason God sent [his own] child into the world is not to judge the world. Not that, but so that the world may be saved by [the child of God]. |
| Note | 「さばく」はここでは、有罪の判決を下すという意味。17節から19節まで同じ語が続く。 |
| Note | 神は子を確かに送った。否定されているのは送った目的の「さばくため」のほう。 |
| Note | ビザンティン本文は「自分の子」と読む。SBL本文にはこの語がないので［　］で示した。 |

**Jhn.3.18**

| | |
|---|---|
| Draft | ［神の子］を信じとる人は、さばかれん。けど、信じとらん人は、もうさばかれとる。神のひとり子の名前を信じとらんからだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 御子を信じる者は裁かれません。信じない者はすでに裁かれています。神のひとり子の名を信じていないからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | The person who is believing in [the child of God] is not judged. But the person who is not believing has already been judged. Because he is not believing in the name of God's only child. |
| Note | 「もうさばかれとる」は、判決がすでに出ていて、その下にいるという意味。17節が先に、神は救うために子を送ったと言っている。 |
| Note | 「名前」は、その人そのもの、その人が誰であるかを表す。 |

**Jhn.3.19**

| | |
|---|---|
| Draft | そして、さばきというのは、こういうことだ。光が世の中に来とる。そして、人は光より闇のほうを愛した。自分たちの行いが悪だったで。 |
| First draft, before the editor | そして、さばきというのは、こういうことだ。光が世の中に来とる。それなのに、人は光より闇のほうを愛した。自分たちの行いが悪だったで。 |
| フリーダム・バイブル (Japanese Freedom Bible) | その裁きとは、光が世に来たのに、人々が光よりも闇を愛したということです。彼らの行いが悪かったからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | And, judgment is this kind of thing. Light has come into the world. Even so, people loved darkness more than light. Because their own deeds were evil. |
| Note | 「光」は、世に来た子を指すとも、神の真実が明らかになることの像とも読める。どちらも含むと読む人も多い。 |
| Note | 「愛した」は16節で神が世の中を愛したのと同じ語。ここでは人が闇のほうを愛した。 |
| Note | 「人」は男だけでなく、人間一般を指す。 |

**Jhn.3.20**

| | |
|---|---|
| Draft | なぜかというと、悪いことをしとる人はみんな、光を憎んで、光のところに来ん。自分の行いがあばかれんようにだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 悪を行う者は皆、光を憎み、自分の行いが明るみに出されないように、光のもとへ来ません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | The reason is, all the people who are doing bad things hate the light and do not come to the light. So that their own deeds will not be exposed. |
| Note | 「あばかれる」は、明るみに出されて、悪いと示されることを指す。 |
| Note | 19節の「悪」と20節の「悪いこと」は、ギリシア語でも別の語。 |

**Jhn.3.21**

| | |
|---|---|
| Draft | けど、真理を行っとる人は、光のところに来る。自分の行いが、神にあって行われたもんだと、はっきり表されるようにだ。 |
| フリーダム・バイブル (Japanese Freedom Bible) | しかし、真理を行う者は、自分の行いが神にあってなされたことが明らかになるように、光のもとへ来ます。」 |
| Back-translation of the first draft, by a reader who saw only the Japanese | But the person who is doing the truth comes to the light. So that it may be clearly shown that his own deeds are things done in God. |
| Note | 「真理を行う」は、本当のことを言うだけでなく、真実なことを生き方として行うこと。 |
| Note | 「神にあって」は、神と結ばれて、神の力によって、神のみこころに沿って、という意味に読める。 |
| Note | 「ように」の後の「〜と」は「〜だから」とも読める（行いが神にあってなされたので、表に出せる）。 |

The back-translator recognized the text. Its own words: The lines read like a regional (Nagoya-style) rendering of a well-known Bible passage about Moses lifting up the snake and God loving the world. Knowing it may pull an English reader toward familiar words; I kept literal choices instead ('child' not 'Son', 'son of man' only where 人の子 stands, 'in this way' for こんなふうに, 'perish' only for 滅びる, 'doing the truth'), and translated only what the Japanese says.

## Numbers

These count what the roles wrote. They are not a score, and fewer findings do not mean a better draft.

| What | Count |
|---|---|
| meaning units | 25 |
| units by status first draft | kept 25 |
| findings by role | shape-and-terms 13; back-translator 19; accuracy-checker 9; doctrine-reader 11; adversarial-reader 12; dialect-checker 3 |
| findings | 67 |
| editor decisions | fixed 2; not-a-problem 40; open-disagreement 25 |
| verses edited | 0 |
| open disagreements | 12 |
| script counts first draft | key term places 53; key term places kept 53; linking words 24; linking words not found 8; added spans 5; characters 407; dialect forms 22; dialect forms sourced 20; dialect forms unsure 2; dialect marker hits 0; negatives in greek 7; negatives found in draft 9; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script counts final text | key term places 53; key term places kept 53; linking words 24; linking words not found 7; added spans 5; characters 413; dialect forms 22; dialect forms sourced 20; dialect forms unsure 2; dialect marker hits 0; negatives in greek 7; negatives found in draft 11; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script findings final text | 15 |
| answers refused | 0 |
| models | K20 M4 Pro master session, claude-opus-5-5 |
| longest run shared with an existing text in characters | bungo 4; jpnm 14; kougo 11 |
| for comparison longest run two published texts share | bungo and jpnm 5; bungo and kougo 6; jpnm and kougo 11 |
| open choices the drafter listed itself | 30 |
| dialect forms by status first draft | shared-with-neighbors 14 |

## Open disagreements

Nothing here was averaged. The draft keeps the wording it had, and a person answers.

### D1, Jhn.3.14: How 蛇を上げた and 上げられんといかん are heard when read aloud. Findings: adversarial-reader-1, adversarial-reader-12, back-translator-1.

- adversarial-reader: Read aloud, 上げた is first heard as あげた 'gave' or 'offered', and 上げられん may first be heard as 'cannot be raised' before といかん comes. Use a verb that can only mean raising high, such as 高く掲げた, or 竿の上に上げた, and drop the doubled そのように; or, for the must, 上げられやなかん if a speaker prefers.
- back-translator: Read the line as 'must be lifted up', with 上げる as plain 'raise, lift up'.
- drafter: 上げる is the listed key term for ὑψόω (P3), and the source brief asks for the same verb for the serpent and the Son. 高く上げる would lean toward 'exalted'. ように and そのように render two Greek words, καθὼς and οὕτως. The first note gives the Moses story and the pole. んといかん is marked unsure for a speaker.
- In the draft now: そして、モーセが荒れ野で蛇を上げたように、人の子も、そのように上げられんといかん。
- Question: 14節を声に出して読んだとき、「蛇を上げた」「上げられんといかん」は「高く持ち上げた」「持ち上げられないといけない」とすぐ聞こえますか。それとも「あげた（与えた）」や「上げられない」と聞こえますか。

### D2, Jhn.3.14: Whether a first-time listener knows who 人の子 is. Finding: adversarial-reader-2.

- adversarial-reader: To this listener 人の子 means anyone's child; nothing says it is Jesus. Say so in a note, or add ［イエス］ once at the first mention.
- drafter: 人の子 is kept as a fixed title (source brief, MESSIAH-SON), and the third note of 3:14 already says it is Jesus' name for himself. P10 keeps added words few, and the line may be Jesus' own words (Q4).
- In the draft now: 人の子も、そのように上げられんといかん。 (no ［イエス］; explained in the third note)
- Question: 14節の「人の子」は、注で「イエスが自分を指す呼び名」と説明するだけでわかりますか。それとも本文に［イエス］と足したほうがいいですか。

### D3, Jhn.3.16: οὕτως in 3:16, which repeats οὕτως of 3:14: そのように in 3:14 and こんなふうに in 3:16. Findings: accuracy-checker-7, adversarial-reader-6, back-translator-5.

- accuracy-checker: The same Greek word should be heard twice (P4): use そのように in 3:16 too, or a note.
- adversarial-reader: こんなふうに points forward to 'like this' and the listener gets only それで, so the 'how' is lost. それほどまでに or ここまで makes the 'so much' sense clear.
- back-translator: Heard こんなふうに as manner, 'in this way', with degree also possible.
- drafter: Manner, so that God's love is tied to the lifting up of 3:14; the second note of 3:16 says it is the same word as 14節の「そのように」 and gives the degree reading. The Greek allows both readings.
- In the draft now: 神は世の中をこんなふうに愛したんだわ。
- Question: 16節は「こんなふうに愛した」のままがいいですか。14節と同じ「そのように愛した」がいいですか。それとも「それほどまでに愛した」がいいですか。

### D4, Jhn.3.15, Jhn.3.21: にあって in ［人の子］にあって (3:15) and 神にあって行われた (3:21). Findings: adversarial-reader-5, back-translator-18.

- adversarial-reader: にあって is church translation Japanese; nobody says it at home, and the listener cannot tell 'in', 'through', 'because of' or 'with'. Use ［人の子］とつながって or によって, and 神と一緒にやったもんだ or 神によってやれたもんだ.
- back-translator: 神にあって is 'in God', and could also be heard as 'by God' or 'in union with God'.
- drafter: Follows the Q13 recommendation: 神にあって is not everyday speech, but it can only mean the one God and decides nothing the Greek leaves open; the notes say it in plain words. The suggested wordings each pick one reading of ἐν. The passive follows the Greek perfect passive εἰργασμένα.
- In the draft now: ［人の子］にあって永遠のいのちを持つ (3:15); 神にあって行われたもんだ (3:21)
- Question: 「神にあって行われた」「［人の子］にあって」は、家で読んで意味が通じますか。通じないなら「神とつながって」のような言い方のほうがいいですか。

### D5, Jhn.3.16: The ending だわ in 愛したんだわ. Findings: adversarial-reader-7, dialect-checker-3, back-translator-6.

- adversarial-reader: だわ is the only colored ending in the passage and lands on the most serious line, so it sounds chatty; listeners from outside Nagoya hear it as feminine. If a speaker finds it light, use 愛したんだ.
- dialect-checker: F02 allows だわ once or twice in a passage (confidence C), but on the key sentence it may sound casual to some ears; a question for a speaker.
- back-translator: Heard it as a soft assertion, 'you know', and not as the feminine だわ of standard speech.
- drafter: A plain statement to the listener (F02), used once in the passage; the register allows the dialect to show in sentence endings.
- In the draft now: 神は世の中をこんなふうに愛したんだわ。
- Question: 16節「神は世の中をこんなふうに愛したんだわ」の「だわ」は、あたたかく聞こえますか、軽く聞こえますか。軽いなら「愛したんだ」にしますか。

### D6, Jhn.3.17: The added ［自分の］ in 神が［自分の］子を. Findings: accuracy-checker-1, accuracy-checker-6, back-translator-8.

- accuracy-checker: SBL has τὸν υἱὸν with no 'his'; 'his' is the Byzantine and TR word αὐτοῦ, so another edition's reading enters the text as if it were only a clarifying addition (P1, P10). The back-translator heard 'his own child', which pulls the title toward a family word. Use 神が子を, or keep it with a note.
- back-translator: 子 is heard as plain 'child', here and in ［神の子］; the text does not say 'son'.
- drafter: ［自分の］ is added so that bare 子 is not heard as 'a child' (P10, Q12), it is marked, and the third note of 3:17 gives the Byzantine reading. The drafter asked a person to decide. 子 is the listed key term (P3).
- In the draft now: 神が［自分の］子を世の中に送ったのは
- Question: 17節は「神が［自分の］子を世の中に送った」と「神が子を世の中に送った」のどちらがいいですか。

### D7, Jhn.3.17: 世の中 for κόσμος, said five times in the passage. Findings: adversarial-reader-10, back-translator-7.

- adversarial-reader: 世の中 means society; 世の中をさばく sounds like criticizing society and 世の中が救われる like fixing it. If the key-term list allows, 世の人 or 世の中の人; otherwise a short note.
- back-translator: Heard 世の中 as 'the world' in the sense of society, the world people live in.
- drafter: 世の中 is the listed key term for the home edition (P3, Q7), chosen because people say it and it can stand all five times; the drafter may not vary it.
- In the draft now: 世の中をさばくためじゃない。そうじゃなくて、［神の子］によって世の中が救われるためだ。
- Question: 「世の中をさばく」「世の中が救われる」は、「社会」の話に聞こえますか、それとも「世の人々」の話に聞こえますか。

### D8, Jhn.3.19: それなのに for καὶ in 光が世の中に来とる。それなのに、人は. Findings: doctrine-reader-1, doctrine-reader-3. (a person has decided this, see below)

- doctrine-reader: それなのに ('and yet') adds an explicit contrast where the Greek has καὶ ('and'); P2 keeps links close to the Greek. A plain そして or で may be enough, or the adversative reading may stay with a note.
- drafter: The source brief says this καὶ carries an 'and yet' turn: the light came and still they chose darkness. Plain そして would lose that turn.
- In the draft now: 光が世の中に来とる。それなのに、人は光より闇のほうを愛した。
- Question: 19節「光が世の中に来とる。それなのに、人は…」の「それなのに」は、このままがいいですか、「そして」がいいですか。

### D9, Jhn.3.19: 悪だった in 自分たちの行いが悪だったで. Finding: adversarial-reader-9.

- adversarial-reader: Ordinary speech says 悪かった; 悪だった as a bare noun is stage language, and next to 闇のほうを愛した it sounds like a manga villain. Change to 悪かったで.
- drafter: The key-term list gives πονηρός as 悪（悪だった）, and the drafter may not vary it (P3). 闇 and 光 stay as images (P5) and 愛した must echo 3:16 (P4, Q6); the reader agrees on those.
- In the draft now: 自分たちの行いが悪だったで。
- Question: 19節「自分たちの行いが悪だったで」は、「悪かったで」のほうが自然ですか。

### D10, Jhn.3.20-21: Whether 3:19-21 needs a note against hearing it as salvation by good deeds. Findings: adversarial-reader-3 (and the point of doctrine-reader-10).

- adversarial-reader: A listener who thinks in karma hears a moral sorting: bad people stay away, good people come to the light and earn it. Keep the text and add a note that 'doing the truth' is tied to coming to the light, that is to Jesus, not to earning merit.
- doctrine-reader: On 3:21 readers differ on how far 'done in God' means God's enabling grace, and a note should not settle it (doctrine-reader-10). P11: a note never preaches and never settles a question on which churches differ. The suggested note also decides that the light is Jesus, which the source brief lists as open.
- In the draft now: No new note. The notes of 3:20 and 3:21 stay as they are.
- Question: 20節と21節を読んで、「よい行いをすれば救われる」という意味に聞こえますか。聞こえるなら、そうではないと説明する短い注をつけますか。

### D11, Jhn.3.21: 真理を行っとる for ποιῶν τὴν ἀλήθειαν. Findings: adversarial-reader-11, back-translator-17.

- adversarial-reader: 'Doing truth' is not Japanese; truth is known or said, not done. The listener will guess 'telling the truth' or 'being honest'. Use 真理に従って生きとる人, keeping 真理.
- back-translator: Literally 'doing the truth'; odd in Japanese as in English, kept as it stands.
- drafter: The source brief keeps 'doing the truth' as an action and warns against narrowing it; 行う also keeps the family of 行い and 行われた. The first note of 3:21 says it is more than telling the truth.
- In the draft now: 真理を行っとる人は、光のところに来る。
- Question: 21節「真理を行っとる人」は、家で聞いて意味がわかりますか。わからないなら「真理に従って生きとる人」のほうがいいですか。

### D12, whole passage, Jhn.3.18: How heavy the dialect sounds, in the whole passage and in 3:18. Findings: dialect-checker-1, dialect-checker-2.

- dialect-checker: About fifteen dialect forms in eight verses, almost all とる and ん, with no famous endings, so the risk of caricature looks low; but 3:18 has four forms in one verse and may feel heavier. Only a speaker can say (D5).
- drafter: Uses only the forms the profile names for modern mixed (ん, とる, で, one だわ). The person has already accepted 信じとらん人 and 3:18 with ［神の子］を (accepted_either).
- In the draft now: The whole draft as it stands.
- Question: 全体を読んで、方言がわざとらしい、または重すぎると感じるところはありますか。特に18節はどうですか。

## What the editor changed

Nothing.

## What a person decided

3:19 それなのに becomes そして. 3:16 というのは and 3:17 というのも become なんでかっていうと. Everything else is kept. (K20 M4 Pro master session, 2026-12-10; Answers of 2026-12-10 by the K20 M4 Pro master session, under its standing rule to decide without waiting, relayed to this session: the contrast in 3:19 goes (それなのに becomes a plain そして, as the Greek has kai), and the written link というのも or というのは becomes a spoken one, as in the Osaka draft.)

- Jhn.3.16: というのは、神は → なんでかっていうと、神は (it answers )
- Jhn.3.17: というのも、神が → なんでかっていうと、神が (it answers )
- Jhn.3.19: それなのに、人は → そして、人は (it answers doctrine-reader-1, doctrine-reader-3)

A new reader with the Greek looked at it: Jhn.3.16: same. γὰρ 'for' opens the verse as an explanation of 3:14-15. というのは and なんでかっていうと both say 'the reason is', so the link is kept and nothing is added or lost. The new form is more spoken, which fits a home edition. It now matches the opener of 3:17, which also renders γὰρ, so the same Greek word is heard as the same Japanese words. οὕτως, ἠγάπησεν, ὁ θεὸς and τὸν κόσμον are untouched.; Jhn.3.17: same. γὰρ 'for' again gives a further explanation. というのも and なんでかっていうと carry the same reason link. The negation οὐ still sits on the purpose (さばくためじゃない), not on the sending, so the change touches nothing else. Small note only: 3:20 renders the same γὰρ as なぜかというと, so the passage now has two forms for one Greek word; this is style, not meaning.; Jhn.3.19: worse. καὶ ἠγάπησαν οἱ ἄνθρωποι: the source brief asks to keep the 'and yet' turn of this καὶ (the light has come, and still people loved the darkness). それなのに said that turn; そして is a plain 'and then' that reads as the next step in a list. そして is closer to the bare word καὶ, so this is not a mistranslation, but the turn is now left to the reader. It also makes two そして in one verse for two different Greek words: δέ in αὕτη δέ ἐστιν ἡ κρίσις and καὶ before ἠγάπησαν, which flattens the line.
- Finding, Jhn.3.19 (minor): The 'and yet' turn between the light having come and people loving the darkness is no longer said; そして reads as a neutral sequence. The verse also now starts two sentences with そして for δέ and καὶ.

Nobody has said yes to the draft as a whole: no speaker and no reader of Greek has checked it.

## Words where real usage is not known

No published description was found for these, or it describes other speech. A model's feeling is not a source.

| Verse | In the draft | Standard | Why unsure | Who says so |
|---|---|---|---|---|
| Jhn.3.14 | 〜んといかん | 〜なければならない | The ん is sourced (F06), but the whole 'must' pattern with いかん is not described in the reference; a speaker should say whether it is natural here. | drafter: no source |
| Jhn.3.20 | あばかれんように | あばかれないように | Built from ん; the reference marks んように as inference. | drafter: no source |

## Mixing and caricature

- The dialect checker named no form of another place.
- Caricature risk, whole passage: Light density: about fifteen dialect forms in eight verses, almost all とる and ん, one だわ, one で for because. No がや, がね, なも, fused spelling, や copula, Kansai はる or Mikawa forms.. As a question for a speaker: 全体を読んで、笑われたり、わざとらしいと感じたりするところはありますか。私の見るかぎり、名物の語尾は使っていないので、caricature の危険は低いと思います。
- Caricature risk, 5: Four dialect forms in one verse: さばかれん, 信じとらん, さばかれとる, 信じとらん.. The verse may feel heavier than the rest. 5節は方言が多すぎると感じますか。
- Caricature risk, 3: だわ on the sentence about God's love.. The reference allows だわ once or twice in a passage (F02, confidence C), but on the key sentence it may sound casual to some ears; a question for a speaker, not a finding.

## What a listener understood

The adversarial reader saw only the draft and the reader profile. It retold it like this:

> Like Moses put a snake up high in the wilderness, a certain 'son of a person' has to be put up high too, so that everyone who believes has a life that never ends. God loved the world so much that he gave his only child, so that people who believe in that child do not perish but have that endless life. God did not send his child to judge the world but so the world would be saved through him. Whoever believes is not judged, but whoever does not believe is already judged, because they do not believe in the name of God's only child. Light has come, but people loved darkness because what they did was bad; people who do bad things avoid the light so they are not exposed, while people who do the truth come to the light so it is clear their deeds were done in God.
