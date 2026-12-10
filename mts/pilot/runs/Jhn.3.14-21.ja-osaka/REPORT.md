# Pilot run: Jhn.3.14-21 for ja-osaka

**DRAFT, NOT SCRIPTURE. A machine draft that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

Made by `mts/run_report.py` from the files in this folder. Who saw what is in `mts/roles/README.md`. The standard text beside the draft is the フリーダム・バイブル (Japanese Freedom Bible) (Public Domain); no drafting or checking role saw it.

**What did not go as planned in this run:**

- Each model role was a fresh agent (claude-opus-5-5) that was given the path of its prompt file and of its answer file, with a few lines of instructions beside them (next point). The agents were started by one session that had itself read the Greek, the West Mikawa run and its hand-over before the run; that session wrote no role's answer and changed none. The back-translator and the adversarial reader ran on claude-opus-5-5, not on claude-sonnet-5-5 as in the West Mikawa run, so the drafter and the blind readers are the same model.
- The message that handed each agent its prompt carried a few lines beyond the prompt file, so the log notes "told to open only its prompt file" say less than happened. Every role was told to open nothing else, to return only JSON and to use no dash characters. The drafter was also told that the Japanese must be natural, serious Osaka speech and that "added" holds the brackets. The editor was also told that there were 80 findings, the pipeline's own refusal rules (one decision per finding, an edit's before is an exact span of the verse, a fix to the record goes in revised_verses only, a disagreement has two sides), and that question_for_a_person is written in plain Japanese for a speaker of Osaka speech. The accuracy checker, the doctrine reader and the recheck were reminded to answer every unit, checkpoint or edit.
- The dialect reference (dialects/ja-osaka.json) was written by the same session just before the run, from Wikipedia pages read only through a fetch tool that summarises them, and from Osaka atlas facts relayed from the Nagoya and East Mikawa references. No speaker has read it.
- The adversarial reader changed its own answer once before handing it in: it replaced ほんま with 本当 in one of its own example phrases (audit.json shows the command).

## The draft beside a standard text

**Jhn.3.14**

| | |
|---|---|
| Draft | そして、モーセが荒れ野で蛇を上げたように、人の子も、そのように上げられんならん。 |
| First draft, before the editor | そして、モーセが荒れ野で蛇を上げたように、人の子も、そのように上げられなあかん。 |
| フリーダム・バイブル (Japanese Freedom Bible) | モーセが荒野で蛇を上げたように、人の子も上げられなければなりません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | And, just as Moses lifted up the snake in the wilderness, the Son of Man too, in that same way, has to be lifted up. |
| Note | モーセが荒れ野で蛇を上げた出来事は民数記21章にある。イスラエルの歴史の中の本当の出来事として語られている。 |
| Note | 民数記21章8〜9節では、モーセは青銅で蛇を作って竿の上に掲げ、蛇にかまれた人はそれを見上げて生きた。「蛇を上げた」は、その蛇を竿の上に高く掲げたことを言う。神々へのお供えを上げることではない。 |
| Note | 「人の子」は、福音書の中でイエスが自分のことを指して使う呼び名。ここでは「よその子」や「人間の子ども」という意味ではない。 |
| Note | 「上げられる」は、蛇のように高く上げられることと、高められることの両方に読める。同じ動詞が二度使われている。 |
| Note | 誰が話しているかについて：多くの訳は21節までイエスの言葉とし、口語訳は15節で言葉を閉じる。この下書きはかぎかっこを付けない。 |

**Jhn.3.15**

| | |
|---|---|
| Draft | それは、［人の子］を信じる人がみんな、滅びるんやなくて、永遠のいのちを持つためや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | That is so that all the people who believe in [the Son of Man], instead of perishing, will have eternal life. |
| Note | ここの底本（ビザンチン本文）には「滅びるのではなく」があり、16節と同じ言葉になっている。ネストレ・アーラント28版などにはこの言葉がない。 |
| Note | 他の写本では「彼にあって永遠のいのちを持つ」とも読める。 |
| Note | 「永遠のいのち」は、生まれ変わりをくり返すことでも、この体のまま死なないことでもない。終わりのないいのちとも、来るべき時代のいのちとも読め、その両方とも読める。「滅びる」は、家や国が絶えることではなく、ここでは一人ひとりの人について言われている。 |

**Jhn.3.16**

| | |
|---|---|
| Draft | というのも、神さまは世の中をそのように愛しはったから、自分の子を、ひとり子を与えはったんや。それは、［ひとり子］を信じる人がみんな、滅びるんやなくて、永遠のいのちを持つためや。 |
| First draft, before the editor | というのも、神さまは世の中をそのように愛したから、自分の子を、ひとり子を与えたんや。それは、［ひとり子］を信じる人がみんな、滅びるんやなくて、永遠のいのちを持つためや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神は世をこれほどまでに愛し、そのひとり子をお与えになりました。それは、この方を信じる者がだれも滅びることなく、永遠の命を持つためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | Because, God loved the world in that way, so he gave his own child, the only child. That is so that all the people who believe in [the only child], instead of perishing, will have eternal life. |
| Note | 「神さま」は、多くの神々の一つではなく、すべてを造られたただひとりの神を指す。 |
| Note | 「そのように」は14節の「そのように」と同じギリシア語。「このような仕方で」とも「それほどまでに」とも読める。 |
| Note | 「ひとり子」は「ただひとりの子」とも「ひとり生まれた子」とも読める。 |
| Note | 「自分の子」の「自分の」は底本にあり、ネストレ・アーラント28版などにはない。 |

**Jhn.3.17**

| | |
|---|---|
| Draft | というのも、神さまが自分の子を世の中に遣わしはったんは、世の中をさばくためやなくて、世の中が［神さまの子］を通して救われるためやからや。 |
| First draft, before the editor | というのも、神さまが自分の子を世の中に遣わしたんは、世の中をさばくためやなくて、世の中が［神さまの子］を通して救われるためやからや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 神が御子を世に遣わされたのは、世を裁くためではなく、御子を通して世が救われるためです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | Because, the reason God sent his own child into the world is not to judge the world, but so that the world will be saved through [God's child]. |
| Note | 「さばく」はここでは有罪の判決を下すという意味合いが強い。17節、18節の「さばく」と19節の「さばき」は同じ語の仲間。 |
| Note | 神さまは子を遣わした。否定されているのは遣わしたことではなく、その目的である。 |

**Jhn.3.18**

| | |
|---|---|
| Draft | ［神さまの子］を信じる人は、さばかれへん。けど、信じへん人は、もうさばかれてるんや。神さまのひとり子の名前を信じてへんからや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 御子を信じる者は裁かれません。信じない者はすでに裁かれています。神のひとり子の名を信じていないからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | The person who believes in [God's child] is not judged. But the person who does not believe is already judged. It is because they do not believe in the name of God's only child. |
| Note | 「もうさばかれてる」は、さばきがすでに済んでいて、その結果が今も続いていることを言う。17節の「さばくためやなくて」がその前に立っている。 |
| Note | 「名前」は、その方が誰であるか、その方そのものを表す。 |

**Jhn.3.19**

| | |
|---|---|
| Draft | そして、さばきというのは、こういうことや。光は世の中に来てる。そして人は、光よりも闇を愛したんや。その行いが悪やったからや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | その裁きとは、光が世に来たのに、人々が光よりも闇を愛したということです。彼らの行いが悪かったからです。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | And, judgment is this kind of thing. The light has come into the world. And people loved darkness more than the light. It is because their deeds were evil. |
| Note | 「光が来てる」は、来て、今もここにあるということ。光が子を指すと読む人もいる。 |
| Note | 「愛した」は16節で神さまが世の中を愛したのと同じ言葉。 |
| Note | 「光よりも闇を愛した」は、どちらをより多く愛したかという意味のほかに、「光ではなく闇のほうを選んで愛した」という意味にも読める。 |

**Jhn.3.20**

| | |
|---|---|
| Draft | 悪いことをしてる人はみんな、光を憎んで、光のほうに来えへんからや。自分の行いが暴かれへんようにや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | 悪を行う者は皆、光を憎み、自分の行いが明るみに出されないように、光のもとへ来ません。 |
| Back-translation of the first draft, by a reader who saw only the Japanese | It is because everyone who is doing bad things hates the light and does not come toward the light. It is so that their own deeds will not be exposed. |
| Note | 「暴かれる」は、ただ見られることではなく、明るみに出て悪いと責められること。21節の「はっきり見える」とは別の言葉。 |

**Jhn.3.21**

| | |
|---|---|
| Draft | けど、真理を行う人は、光のほうに来る。その人の行いが、神さまにあって行われたもんやと、はっきり見えるようにや。 |
| First draft, before the editor | けど、真理を行う人は、光のほうに来る。その人の行いが、神さまにあってなされたもんやと、はっきり見えるようにや。 |
| フリーダム・バイブル (Japanese Freedom Bible) | しかし、真理を行う者は、自分の行いが神にあってなされたことが明らかになるように、光のもとへ来ます。」 |
| Back-translation of the first draft, by a reader who saw only the Japanese | But the person who does the truth comes toward the light. It is so that it can be clearly seen that that person's deeds are things done in God. |
| Note | 「神さまにあって」は、神さまとつながって、神さまの力によって、神さまの前で、という意味に読める。ふだんの言葉ではないが、ただひとりの神を指す。 |
| Note | 「真理を行う」は、ギリシア語でも珍しい言い方。真理は知るだけでなく行うものとして語られている。 |
| Note | 「〜もんやと、はっきり見える」の「と」にあたるギリシア語は、「〜だから」とも読める。その場合、その人の行いが神さまにあって行われたものだから、光のほうに来る、またははっきり見えるようになる、という意味になる。 |

The back-translator recognized the text. Its own words: The lines read like a passage from the Gospel of John (chapter 3). Knowing it could pull the English toward a familiar Bible wording, for example 'so loved' in line 3 or 'lifted up' in line 1. I tried to translate only what the Japanese says: line 3 keeps 'in that way' and the doubled 'his own child, the only child' because they stand in the text, and line 6 keeps 'has come' from 来てる. 'Son of Man' for 人の子 and 'eternal life' for 永遠のいのち are literal and also match familiar wording.

## Numbers

These count what the roles wrote. They are not a score, and fewer findings do not mean a better draft.

| What | Count |
|---|---|
| meaning units | 38 |
| units by status first draft | kept 38 |
| findings by role | shape-and-terms 23; back-translator 13; accuracy-checker 5; doctrine-reader 11; adversarial-reader 12; dialect-checker 16 |
| findings | 80 |
| editor decisions | fixed 26; not-a-problem 27; open-disagreement 27 |
| verses edited | 1 |
| open disagreements | 17 |
| script counts first draft | key term places 54; key term places kept 54; linking words 25; linking words not found 14; added spans 4; characters 409; dialect forms 25; dialect forms sourced 19; dialect forms unsure 6; dialect marker hits 0; negatives in greek 8; negatives found in draft 8; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script counts final text | key term places 54; key term places kept 54; linking words 25; linking words not found 0; added spans 4; characters 415; dialect forms 26; dialect forms sourced 18; dialect forms unsure 8; dialect marker hits 3; negatives in greek 8; negatives found in draft 9; numbers in greek 0; numbers found in draft 0; names in greek 1; names found in draft 1 |
| script findings final text | 9 |
| answers refused | 0 |
| models | claude-opus-5-5, project lead, relayed by the K20 M4 Pro master |
| longest run shared with an existing text in characters | bungo 4; jpnm 14; kougo 11 |
| for comparison longest run two published texts share | bungo and jpnm 5; bungo and kougo 6; jpnm and kougo 11 |
| open choices the drafter listed itself | 35 |
| recheck | better 1 |
| dialect forms by status first draft | described-for-this-place 17; no-source-found 6; shared-with-neighbors 2 |

## Open disagreements

Nothing here was averaged. The draft keeps the wording it had, and a person answers.

### D1, Jhn.3.14: 蛇を上げた / 上げられなあかん: whether 上げる is heard as making an offering (a person has decided this, see below)

- adversarial-reader: In home speech 上げる is said of offerings (お供えを上げる, 線香を上げる). With snake shrines around Osaka, 蛇を上げた can be heard as snake worship, and the Son of Man as a human offering. Use 高く掲げた or 竿の上に高く上げた, or add ［青銅の蛇を竿に］.
- drafter and key-term list: 上げる is the key term for ὑψόω (P3). The same verb must stand for the snake and for the Son of Man, and it carries both raised high and exalted (units 3.14, easily_lost). Another verb breaks the comparison; a note now tells the Numbers 21 story.
- In the draft now: そして、モーセが荒れ野で蛇を上げたように、人の子も、そのように上げられなあかん。
- Question: 「モーセが荒れ野で蛇を上げたように」と聞いて、お供えを上げる話に聞こえますか。それとも、高く掲げた話に聞こえますか。

### D2, Jhn.3.14: 上げられなあかん: whether なあかん is too light for this solemn must (a person has decided this, see below)

- dialect-checker: あかん is one of the best-known Kansai words (O29); in this heavy line it may sound light.
- adversarial-reader: なあかん is how a parent nags; God's must can sound like a chore. Ask whether ならへん or 上げられることになってる carries the weight better.
- drafter: δεῖ is necessity, and O17 gives なあかん for must with a source (confidence R); 上げられんならん is the other sourced form.
- In the draft now: 上げられなあかん
- Question: この文の「上げられなあかん」は、軽く聞こえますか。「上げられんならん」のほうが合いますか。

### D3, Jhn.3.16: 神さまは世の中をそのように愛したから: そのように for οὕτως and から for ὥστε

- adversarial-reader: After そのように in 3.14, the second そのように is heard as 'in the snake way'; the warmth of 'so much' is lost. Make it plain with それほどまでに or こんなふうに, and say in a note which reading is chosen.
- back-translator: そのように points back, but no earlier manner is in the line, so it is unclear whether it means that much or in that manner.
- doctrine-reader: ὥστε gives a result, and から turns it into a reason; a speaker should say whether a result form (…ほど愛して、それで…) can be said.
- drafter: οὕτως is the same word as in 3.14 and the units ask to keep the echo; それほどまでに gives only degree and closes off manner. から makes the result clear; a note gives both readings of οὕτως.
- In the draft now: というのも、神さまは世の中をそのように愛したから、自分の子を、ひとり子を与えたんや。
- Question: 「神さまは世の中をそのように愛したから」と聞いて、「それほど愛した」と聞こえますか。それとも「さっきの蛇と同じやり方で愛した」と聞こえますか。

### D4, Jhn.3.17, Jhn.3.18, Jhn.3.19: さばく / さばかれへん / さばき in kana

- adversarial-reader: Heard aloud, さばく first means to fillet a fish or to sell off goods; 'to さばく the world' can get a laugh. Write 裁く, or say 罪に定める or 裁きを下す at least the first time.
- drafter and key-term list: さばく is the key term for κρίνω and さばき for κρίσις (Q9, P3); one word family must stand in all four places. A person changes the list, not the drafter.
- In the draft now: さばく (3.17), さばかれへん and さばかれてる (3.18), さばき (3.19)
- Question: 「世の中をさばくためやなくて」と耳で聞いて、魚をさばく話に聞こえますか。

### D5, Jhn.3.19: その行いが悪やったからや: whose deeds, and the word 悪やった

- adversarial-reader: その comes right after 光 and 闇, so the deeds have no clear owner; 悪やった is odd to the ear, and 悪かった sounds like an apology. Say 自分らのやることが悪かったからや.
- back-translator: Who その points to (the people) is inferred, not stated.
- drafter and key-term list: αὐτῶν is their, and その points back to 人, the subject of the sentence before. 行い and 悪（悪だった） are key terms (P3); やること and 悪かった would change them.
- In the draft now: その行いが悪やったからや。
- Question: 「その行いが悪やったからや」と聞いて、だれの行いのことやと思いますか。

### D6, Jhn.3.20, Jhn.3.21: 短い文の終わりの からや と ようにや: 光のほうに来えへんからや。自分の行いが暴かれへんようにや。

- adversarial-reader: A new sentence ends in からや and the next is only a ように piece, so read aloud it sounds broken off. Join it: 自分のやってることがばれへんように、光のほうに来えへんのや.
- dialect-checker: No source describes ようにや at the end of a sentence (3.20 and 3.21); a speaker should say whether it is natural.
- drafter: からや carries γάρ, which explains 3.19, and ようにや keeps the purpose of ἵνα as its own step, parallel in 3.20 and 3.21 (P2 keeps the links).
- In the draft now: 光のほうに来えへんからや。自分の行いが暴かれへんようにや。 (3.20); はっきり見えるようにや。 (3.21)
- Question: 「自分の行いが暴かれへんようにや。」のように「ようにや」で文を終えるのは、ふつうに言いますか。

### D7, Jhn.3.20: 憎んで, 暴かれへん: whether these are home words

- dialect-checker: 憎む and 暴かれる may not be used in home speech; is there a plainer way to say them?
- adversarial-reader: 暴かれる sounds like a tabloid scandal being exposed; ばれへん or 明るみに出えへん would sound less like gossip.
- drafter and key-term list: 憎む is the key term for μισέω (P3) and must keep the full strength of hate (P13). ἐλεγχθῇ is exposure that brings blame, a different verb from はっきり見える in 3.21, and the note says so.
- In the draft now: 光を憎んで、 / 自分の行いが暴かれへんように
- Question: 家で話すとき、「憎む」「暴かれる」と言いますか。言わないなら、どう言いますか。

### D8, Jhn.3.21: 真理を行う人 / 神さまにあって行われたもん (a person has decided this, see below)

- adversarial-reader: にあって is Bible-translation Japanese, and read aloud 神さまにあって can be heard as 神さまに会って, like a vision. 真理を行う sounds like a slogan of a new religion. Use 神さまと一緒にやったことや, and 本当のことをする人 or 真実に生きる人.
- dialect-checker: 真理を行う and 神さまにあって may be too stiff; how would one say them at home?
- drafter: Q13 recommends 神さまにあって because it can only mean the one God; 神さまの中で can be heard as among the gods. 'Does the truth' is unusual in the Greek on purpose and must keep the key term 真理 (easily_lost 3.21). Notes explain both.
- In the draft now: けど、真理を行う人は、光のほうに来る。その人の行いが、神さまにあって行われたもんやと、はっきり見えるようにや。 (なされた was changed to 行われた for the word family, accuracy-checker-4)
- Question: 「真理を行う人」「神さまにあって行われたもん」と耳で聞いて、意味がわかりますか。

### D9, Jhn.3.18: ひとり子の名前を信じてへん

- adversarial-reader: 'Believing in a name' sounds like name magic (お題目, 念仏, 姓名判断). Say ひとり子その人を信じてへん, or note that name means the person.
- dialect-checker: Does 名前を信じる make sense to a listener?
- drafter: The units ask to keep the word name (3.18.u5), and 名前 is a key term (P3). The 3.18 note already says 名前 stands for who he is, the person himself.
- In the draft now: 神さまのひとり子の名前を信じてへんからや。
- Question: 「ひとり子の名前を信じてへん」と聞いて、意味が通じますか。

### D10, Jhn.3.15 to Jhn.3.21: Almost every sentence ends in や, んや or からや

- dialect-checker: No famous words and no forms of other places appear, but the same ending at every line may sound mechanical or overdone (D1 in the dialect rules).
- drafter: や is the plain copula (O01) and んや is used where standard Japanese says んだ (O02); the profile asks for this grammar and for no ねん on every line.
- In the draft now: the endings as drafted
- Question: 全部の文が「や」「んや」「からや」で終わっていますが、わざとらしく聞こえますか。

### D11, Jhn.3.17: 救われるためやからや (や twice in one ending)

- dialect-checker: The stacked copula can sound clumsy rather than local.
- drafter: It joins γάρ (からや) to the purpose (ためや), using O01 and O13; the drafter also noted a speaker may find it heavy.
- In the draft now: 世の中が［神さまの子］を通して救われるためやからや。
- Question: 「救われるためやからや」は言いにくくないですか。

### D12, Jhn.3.15, Jhn.3.16, Jhn.3.17: やなくて or やのうて

- drafter: やなくて, built from the copula や (O01) with なくて, marked unsure.
- dialect-checker: O16 gives やのうて as well (く to う, O24) and no source gives either; a speaker should say which.
- In the draft now: 滅びるんやなくて (3.15, 3.16), さばくためやなくて (3.17)
- Question: 「滅びるんやなくて」と「滅びるんやのうて」、ふだんはどちらを言いますか。

### D13, Jhn.3.17: 遣わしたんは (a person has decided this, see below)

- drafter: ん for の before は is common speech; marked unsure, because the reference describes ん only with や.
- dialect-checker: No source; 遣わしたのは may be better.
- In the draft now: 神さまが自分の子を世の中に遣わしたんは
- Question: 「遣わしたんは」と「遣わしたのは」、ふだんの話し方ではどちらが自然ですか。

### D14, Jhn.3.14, Jhn.3.19: そして

- dialect-checker: そして is left standard; do people say ほんで or そんで?
- drafter: そして keeps the plain and (καί, δέ) with no contrast; the reference calls ほんで shared with Nagoya and an inference for Kansai (O27), and それで safe.
- In the draft now: そして
- Question: この話の中の「そして」は、このままでいいですか。「ほんで」「そんで」と言いますか。

### D15, Jhn.3.16, Jhn.3.17: というのも

- dialect-checker: というのも may sound like written language; do people say なんでかいうと?
- drafter: というのも carries γάρ at the start; ending the sentence with からや is the other option given in uncertain. No source gives a dialect form.
- In the draft now: というのも
- Question: 「というのも」は書き言葉に聞こえますか。家ではどう言いますか。

### D16, Jhn.3.15, Jhn.3.16, Jhn.3.18, Jhn.3.20: みんな, 信じる人, 滅びる

- dialect-checker: These are left standard; are they the same in home speech?
- drafter and key-term list: 信じる and 滅びる are key terms (P3); みんな carries πᾶς, with だれでも as the other option in uncertain. No source gives other dialect forms.
- In the draft now: 信じる人がみんな、滅びるんやなくて
- Question: 「信じる人がみんな」「滅びる」は、家で話すときもこのまま言いますか。

### D17, Jhn.3.16, Jhn.3.17, Jhn.3.19: 世の中

- dialect-checker: Is 世の中 natural here?
- drafter and key-term list: 世の中 is the key term for κόσμος in the home edition (Q7), because people say it and it can stand all five times.
- In the draft now: 世の中
- Question: 「神さまは世の中を愛した」の「世の中」は、自然に聞こえますか。

## What the editor changed

- Jhn.3.21: なされたもん → 行われたもん (rule P4; because of accuracy-checker-4)

A new reader compared each change with the Greek:

- Jhn.3.21: better. εἰργασμένα (from ἐργάζομαι) belongs to the same family as τὰ ἔργα, which the verse renders 行い. With 行われた the reader now hears 行い and 行われた together, so the deeds/done link the brief asks for (Jhn.3.21.u4, easily_lost on 3.21) is kept, where なされた broke it. Meaning is unchanged: the perfect is still kept by 行われたもん (done and standing as done), it is still passive so the person is not praised as the doer, and 神さまにあって still stands before it with its weight. なされた is also a more formal, written word than 行われた, so the change does not move away from home speech. One small cost is noted as a finding: 行う now also renders ποιῶν in the same verse.
- Finding, Jhn.3.21 (question): After the edit one Japanese verb, 行う, renders two Greek verbs in the same verse: ποιῶν (does the truth) and εἰργασμένα (have been done). In the Greek the second verb echoes ἔργα, not ποιῶν. The Japanese now ties doing the truth to the deeds done in God more closely than the Greek wording does. The contrast the brief protects (ποιῶν against πράσσων in 3.20, here 行う against してる) is still kept, so this is not a loss of meaning, only a link the Greek does not make by wording.

## What a person decided

3:14 上げられなあかん becomes 上げられんならん (O17, a firmer must). God takes はる: 愛しはった, 与えはった (3:16), 遣わしはった (3:17). Everything else is kept. (project lead, relayed by the K20 M4 Pro master, 2026-12-10; Answers given on 2026-12-10 to the questions about the Osaka draft: なあかん is too light for the divine must; use はる for what God does; keep 信じへん, やなくて, からや and ようにや.)

- Jhn.3.14: 上げられなあかん → 上げられんならん (it answers dialect-checker-3, adversarial-reader-12, back-translator-1)
- Jhn.3.16: 愛したから、自分の子を、ひとり子を与えたんや → 愛しはったから、自分の子を、ひとり子を与えはったんや (it answers back-translator-5)
- Jhn.3.17: 遣わしたんは → 遣わしはったんは (it answers dialect-checker-6)

A new reader with the Greek looked at it: Jhn.3.14: same. δεῖ is necessity. Both 上げられなあかん and 上げられんならん say must, not will or should, so the necessity stays as strong. The verb 上げる is unchanged, so ὑψόω is still heard twice (ὕψωσεν, ὑψωθῆναι: 上げた, 上げられ), and the passive with no doer stays. The comparison καθὼς ... οὕτως (ように ... そのように) is untouched. Whether んならん is what a speaker of about 60 says at home (Q10), and its source (D4), are for speakers to judge; this role does not judge naturalness.; Jhn.3.16: same. The edit adds the respectful ending はる to the verbs with God as subject: 愛しはった for ἠγάπησεν and 与えはった for ἔδωκεν. The Greek has no respect forms (Q5), but はる adds no content: God is still the one who loves and the one who gives, both are still told as completed facts (aorist), 与える stays give and is still a different verb from 遣わす in 3.17, the result link ὥστε (から) and the order putting the Son before gave are unchanged. One small cost: the love verb in 3.19 (ἠγάπησαν, 愛した) now differs in its ending from 3.16, so the echo is a little less exact. The stem 愛する is kept, so the echo stands. See the finding.; Jhn.3.17: same. 遣わしはった adds only the respectful ending to ἀπέστειλεν, matching 3.16, so God's verbs are treated the same way in both verses. The not still falls on the purpose, not on the sending (遣わしはったんは、... さばくためやなくて), so it does not sound as if God did not send his Son. Send stays a different verb from give, and world still comes three times.
- Finding, Jhn.3.16 (question): The Greek uses the same verb, in the same aorist form apart from the person, for God loving the world and for people loving the darkness. After the edit, God's love has the respectful はる and the people's love does not. The stem 愛する is the same, so the echo is kept, but the endings now mark the two subjects apart, which the Greek does not do. A reader may still hear the irony; this is a question, not a bar.

Nobody has said yes to the draft as a whole: no speaker and no reader of Greek has checked it.

## Words where real usage is not known

No published description was found for these, or it describes other speech. A model's feeling is not a source.

| Verse | In the draft | Standard | Why unsure | Who says so |
|---|---|---|---|---|
| Jhn.3.15 | んやなくて | のではなくて | Carries the sharp turn from perishing to life; O16 is built from O01 and O24 and no source gives it directly. | drafter: no source |
| Jhn.3.16 | んやなくて | のではなくて | Same wording as 3.15. | drafter: no source |
| Jhn.3.17 | 遣わしはったんは | 遣わしたのは | God is the doer: はる (O19). | drafter: no source |
| Jhn.3.17 | ためやなくて | ためではなくて | Not this purpose but that one. | drafter: no source |
| Jhn.3.18 | 信じへん | 信じない | Upper ichidan negative varies by speaker (信じひん). | drafter: no source |
| Jhn.3.20 | 来えへん | 来ない | Negative of 来る varies (けえへん). | drafter: no source |
| Jhn.3.20 | ようにや | ようにだ | Purpose closed with the plain copula; no feature describes や after ように at the end of a sentence. | drafter: no source |
| Jhn.3.21 | ようにや | ようにだ | Purpose, parallel to 3.20; no feature describes や after ように at the end of a sentence. | drafter: no source |
| Jhn.3.15 | 滅びるんやなくて | 滅びるのではなくて | 「滅びるんやなくて」と「滅びるんやのうて」、どちらを使いますか。 | dialect checker: no-source-found |
| Jhn.3.16 | 滅びるんやなくて | 滅びるのではなくて | 2節と同じです。「やなくて」か「やのうて」か教えてください。 | dialect checker: no-source-found |
| Jhn.3.17 | さばくためやなくて | さばくためではなくて | 「ためやなくて」と「ためやのうて」、どちらですか。 | dialect checker: no-source-found |

## Mixing and caricature

- The dialect checker named no form of another place.
- Caricature risk, 2-8: Almost every sentence ends in や, んや or からや (about 14 times in 8 verses); 4, 5, 6 and 7 each end in からや.. No famous words appear, and no Nagoya, Mikawa or Kyoto forms. But the same ending at every line may sound mechanical or overdone. Question for a speaker: 「全部の文が や や からや で終わっていますが、わざとらしく聞こえませんか。」
- Caricature risk, 4: ためやからや (や twice in one ending).. Stacked copula can sound clumsy rather than local. Question for a speaker: 「ここは言いにくくないですか。」
- Caricature risk, 1: なあかん in a solemn line about the Son of Man.. あかん is listed among the best-known Kansai words (O29), though O17 allows なあかん for must. Question for a speaker: 「この重い一文に あかん が入ると軽く聞こえませんか。」

## What a listener understood

The adversarial reader saw only the draft and the reader profile. It retold it like this:

> Long ago a man called Moses held up a snake in the wilderness, and in the same way some 'child of a person' has to be held up too, so that people who trust him do not perish but get a life that never ends. The god (one of the gods, as far as I know) loved the world so much that he gave away his own only child, not to judge the world but so the world would be saved through that child. Whoever trusts the child is not judged, but whoever does not trust his name is already judged. Light came into the world, but people liked darkness better because they were doing bad things and did not want to be found out. People who do what is true come to the light so it is clear their deeds were done 'with god'.
