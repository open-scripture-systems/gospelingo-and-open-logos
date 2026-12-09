# Freedom Bible (jpnm) suggestions: John

**AI helped draft every row below. Each row needs a person to check it against the Greek before anything is sent to eBible.org.**

- Translation under review: jpnm (Japanese Freedom Bible, public domain, ebible.org/jpnm, source files dated 2026-08-19).
- Master text: Greek Byzantine text (Robinson-Pierpont 2018, public domain). Numbers like G2112 are Strong's numbers.
- Cross-check only: 口語訳 1955.
- Format per row is the one eBible's editor asked for: translation, book, chapter, verse, current reading, better reading. A one-line reason and a confidence follow.
- Confidence: high, medium, or check-with-a-native-reader.
- Scope: only omissions, additions, mistranslations, names and numbers, key-term consistency, and typos. No style preferences.
- Per-verse tables used for the review: `data/jpnm-review/`. Built by `scripts/jpnm_review_table.py`; this file by `scripts/jpnm_suggestions.py`.

Rows: 27 (high 8, medium 18, check-with-a-native-reader 1). Chapters covered: 1, 2, 3, 4, 5, 6, 7.

## John 1

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 1 | 18 | ギリシャ語の「μονογενη」から来ており | ギリシャ語の「μονογενης」から来ており | GRK has the nominative μονογενης (G3439); the footnote cites the accusative form μονογενη, which does not occur in this verse. | medium |
| jpnm | John | 1 | 20 | 彼は隠さず、はっきりと「私はキリストではない」と告白した。 | 彼は告白して否まず、「私はキリストではない」と告白した。 | ουκ ηρνησατο (G720) means 'did not deny', not 'did not hide', and the first ωμολογησεν (G3670) 'he confessed' is merged away. | medium |
| jpnm | John | 1 | 23 | 『荒野で叫ぶ者の声、主の道をまっすぐにせよ』という者である。 | 『主の道をまっすぐにせよと荒野で叫ぶ者の声』である。 | εγω φωνη (G1473 G5456) says John is the voice itself, not 'the one of whom it is said'. | check-with-a-native-reader |
| jpnm | John | 1 | 27 | その方は私の後から来られるが、私より先におられたので、私にまさる方である。 | その方は私の後から来られるが、私にまさる方である。 | GRK 1:27 has only ος εμπροσθεν μου γεγονεν (G1715 G1096); the clause 'because he was before me' (οτι πρωτος μου ην, G4413) belongs to 1:15 and 1:30 and is not in this verse. | high |
| jpnm | John | 1 | 29 | 「見よ」は「ἰδοὺ」に由来し | 「見よ」は「ἴδε」に由来し | The footnote names ιδου (G2400), but GRK here has ιδε (G2396), so the footnote misstates the Greek word. | high |
| jpnm | John | 1 | 32 | 私は、聖霊が鳩のように天から降り | 私は、御霊が鳩のように天から降り | GRK has το πνευμα (G4151) with no αγιον (G40), so 聖 is added; WEB also reads 'the Spirit'. | medium |
| jpnm | John | 1 | 33 | 『聖霊が降って、ある人の上にとどまるのを見たなら | 『御霊が降って、ある人の上にとどまるのを見たなら | The first mention is το πνευμα (G4151) without αγιον (G40); only the later εν πνευματι αγιω is 'Holy Spirit', so 聖 is added here. | medium |

## John 2

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 2 | 19 | 私は三日でこれを建て直します。 | 私は三日でこれを起こします。 | εγερω (G1453) means raise up, not rebuild; the same verb is rendered 起こす in 2:20 and becomes よみがえる (ηγερθη G1453) in 2:22, so 建て直す breaks the link. | medium |
| jpnm | John | 2 | 20 | それを三日で起こすのですか。 | あなたはそれを三日で起こすのですか。 | The emphatic pronoun συ (G4771) with και (G2532), contrasting you with forty-six years of building, is untranslated. | medium |
| jpnm | John | 2 | 25 | 人についてだれかにあかししてもらう必要はなかった。 | また、人についてだれかにあかししてもらう必要もなかったからである。 | και οτι (G2532 G3754) makes this a second reason why Jesus did not entrust himself (2:24), but JPNM renders it as a plain statement. | medium |

## John 3

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 3 | 25 | あるユダヤ人たち | あるユダヤ人 | The Byzantine text reads μετα ιουδαιου (G2453, genitive singular), a Jew, but JPNM marks a plural with たち; WEB differs here. | high |
| jpnm | John | 3 | 34 | 神は限りなく聖霊をお与えになるからである。 | 神は限りなく霊をお与えになるからである。 | The Greek has only το πνευμα (G4151), the Spirit, with no αγιον (G40), and the chapter renders πνευμα as 霊 in 3:5, 3:6 and 3:8. | medium |

## John 4

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 4 | 3 | 再びガリラヤへ向かわれた。 | ガリラヤへ向かわれた。 | The Byzantine text has απηλθεν εις την γαλιλαιαν (G565 G1056) with no παλιν (G3825); 再び follows the critical reading. WEB also has no again here. | high |
| jpnm | John | 4 | 14 | 決して再び渇きません。 | いつまでも決して渇きません。 | εις τον αιωνα (G1519 G165), forever, is untranslated and replaced by 再び, which has no Greek basis (παλιν G3825 is not in this clause). | medium |
| jpnm | John | 4 | 45 | それでもガリラヤに着くと | そこでガリラヤに着くと | ουν (G3767) is inferential or resumptive (so, then), not concessive; それでも (nevertheless) adds a contrast the Greek does not state. | medium |

## John 5

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 5 | 36 | その業自体が、父が私を遣わされたことをあかししているからです。 | その業自体が、父が私を遣わされたことを、私についてあかししているからです。 | περι εμου (G4012 G1473) after μαρτυρει (G3140) is untranslated. | medium |

## John 6

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 6 | 15 | 再びただ一人で山へ退かれた。 | ただ一人で山へ退かれた。 | The Byzantine text has ανεχωρησεν εις το ορος αυτος μονος (G402 G3735 G3441) with no παλιν (G3825); 再び follows the critical reading. | high |
| jpnm | John | 6 | 21 | そこで彼らは喜んでイエスを舟に迎え入れた。 | そこで彼らは喜んでイエスを舟に迎え入れようとした。 | ηθελον λαβειν (G2309 G2983) is imperfect 'they were willing/wanted to receive', not a completed 'they received'. | medium |
| jpnm | John | 6 | 42 | どうして今、『私は天から下って来た』と言うのか。 | どうして、『私は天から下って来た』と言うのか。 | The Byzantine text reads πως ουν λεγει ουτος (G4459 G3767 G3004) with no νυν (G3568); 今 follows the critical reading. | high |
| jpnm | John | 6 | 58 | 私たちの先祖がマナを食べて死んだのとは違います。 | あなたがたの先祖がマナを食べて死んだのとは違います。 | GRK has οι πατερες υμων (G3962 G4771), 'your fathers', as in 6:49; 私たちの changes the person. | high |
| jpnm | John | 6 | 65 | 父から与えられなければ | 私の父から与えられなければ | The Byzantine text has εκ του πατρος μου (G3962 G1473), 'from my Father'; dropping μου follows the critical reading. | medium |
| jpnm | John | 6 | 71 | シモン・イスカリオテの子ユダ | シモンの子イスカリオテのユダ | GRK has τον ιουδαν σιμωνος ισκαριωτην, with ισκαριωτην (G2469) accusative agreeing with Judas, so Iscariot names Judas, not Simon (the genitive ισκαριωτου is the critical reading). | high |

## John 7

| Translation | Book | Chapter | Verse | Current reading | Better reading | Reason (Greek, Strong's) | Confidence |
|---|---|---|---|---|---|---|---|
| jpnm | John | 7 | 26 | もしかすると、指導者たちは、この人が本当にキリストだと知っているのだろうか。 | もしかすると、指導者たちは、この人がまことにキリストであることを本当に知っているのだろうか。 | The Byzantine text has αληθως (G230) twice, with εγνωσαν (G1097) and with ο χριστος (G5547); JPNM renders only one. | medium |
| jpnm | John | 7 | 39 | 受けようとしていた聖霊について | 受けようとしていた御霊について | The first mention is του πνευματος (G4151) with no αγιον (G40); only the following clause has πνευμα αγιον, so 聖 is added here. | medium |
| jpnm | John | 7 | 40 | 群衆の多くはこれらの言葉を聞いて | 群衆の多くはその言葉を聞いて | GRK has the singular τον λογον (G3056) with no demonstrative; これらの言葉 follows the critical reading των λογων τουτων. | medium |
| jpnm | John | 7 | 42 | ダビデの村ベツレヘムから来ると | ダビデがいた村ベツレヘムから来ると | οπου ην δαυιδ (G3699 G1510 G1138), where David was, is reduced to ダビデの村, dropping the clause. | medium |
| jpnm | John | 7 | 50 | 以前、夜にイエスのもとへ来た | 夜にイエスのもとへ来た | The Byzantine text has ο ελθων νυκτος (G2064 G3571) with no προτερον (G4386); 以前 adds the critical reading on top of the Byzantine one. | medium |
