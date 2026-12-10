# Unlinked prepositions with a free particle in the draft 口語訳 alignment (2026-12-10)

**A machine read by the K5 M1 Air oss-content lane. Not a reviewer verdict.**

Question: are there Greek prepositions the draft left unlinked although the Japanese line has the usual particle for
them, not yet taken by any link? Guideline 4 of `research/kougo-alignment-guidelines.md` links a preposition only
when a particle or word clearly carries it, and guideline 10 prefers a missing link to a wrong one.

Method (reused: `scripts/kougo_align_check.load_batch` and `locate`, the same reading the checker does). For eight
prepositions, a verse is a candidate when it has exactly one unlinked word of that Strong's number and exactly one
place of the usual particle that no link covers. Each candidate was then read against its Greek line in the batch.

| Strong's | Particle looked for | Linked | Unlinked | Candidates | Kept |
|---|---|---|---|---|---|
| G1223 διά | によって | 602 | 85 | 1 | 1 |
| G1537 ἐκ | から | 739 | 199 | 7 | 1 |
| G0575 ἀπό | から | 498 | 186 | 4 | 0 |
| G5228 ὑπέρ | のために | 143 | 16 | 1 | 0 |
| G4012 περί | について | 265 | 71 | 1 | 0 |
| G1909 ἐπί | の上に | 615 | 294 | 1 | 0 |
| G1519 εἰς | の中に | 1,231 | 572 | 1 | 1 |
| G2596 κατά | によって | | 68 | 1 | 0 |

Kept (Greek checked against the batch line; both words are Byzantine, marked "not in NA", and guideline 9 allows a
link when the Japanese clearly has them):

- Rev 1:5, 11 ἐκ (πρωτότοκος ἐκ τῶν νεκρῶν): `11=の中から` in 死人の中から最初に生れた者.
- 1 Co 14:19, 7 διά (διὰ τοῦ νοός μου λαλῆσαι): `7=によって` in 知性によって語る.
- 2 Pe 2:22, 17 εἰς (εἰς κυλισμὸν βορβόρου, NA28 text): `17=の中に` in どろの中にころがって行く, the way the draft
  already links εἰς to の中に in 39 other places; κυλισμόν and βορβόρου were already linked.

Not kept, 14 of 17 (checked against the Greek line): the free particle belongs to something else.

- から in a verb form, not a preposition: Act 23:34 読んでから, Jhn 6:11 感謝してから, Heb 7:4 だから,
  Rom 11:6 and Heb 4:10 からである (a reason, carried by other words).
- から for a sender or source with no Greek preposition there: Act 15:23 (使徒および長老たちから; the ἐξ is ἐξ
  ἐθνῶν), Heb 7:6 (アブラハムから; the ἐξ is ἐξ αὐτῶν, "not descended from them"), 1 Th 1:1 (テモテから; the
  ἀπό is in χάρις ... ἀπὸ θεοῦ), Tit 3:15 (一同の者から; the ἀπό is in the Byzantine subscription), Luk 11:50
  (アベルの血から; the unlinked ἀπό is ἀπὸ τῆς γενεᾶς ταύτης).
- 2 Co 9:2 そのために is "for that reason", not ὑπὲρ ὑμῶν. 2 Pe 3:16 ほかの聖書についても has no Greek
  preposition (τὰς λοιπὰς γραφάς); περὶ τούτων is elsewhere. Rev 6:2 勝利の上にもなお勝利を is a Japanese
  idiom; the ἐπ᾽ is ἐπ᾽ αὐτόν. Act 25:23 フェストの命によって is κελεύσαντος τοῦ Φήστου; the κατ᾽ is κατ᾽
  ἐξοχήν (the leading men of the city).

Result: this class is nearly clean. 3 links added; the rest of the unlinked prepositions are right to stay unlinked
by this test. A reviewer may still find prepositions carried by other particles (に, で, へ), which this test does
not look at because those particles are too common to pair one to one.

Also tried, with no candidate: ἐν with において and のうちに (743 unlinked, but almost every such verse has more
than one unlinked ἐν, so the one-to-one test does not apply), ἐνώπιον and ἔμπροσθεν with の前に, παρά with のもとに,
κατά with に従って, πρός with に向かって, ἀντί with に代って, χάριν with のために.
