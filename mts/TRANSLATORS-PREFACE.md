# Translators' preface: how we translate

Version 0.1, 2026-12-04. Written by a model for the people who will own it. **No person has approved it yet.** Every
rule marked "open" is a question with a recommendation, not a decision. When a person decides, the rule gets the date
and the person's own name, written by that person.

A Bible usually tells its reader at the front how it was translated. This page does that for texts drafted with the
Translation System (MTS). It is written so that a reader who knows no Greek can hold a draft against it.
[METHOD.md](METHOD.md) says how the system works; this page says what a good rendering is. Each rule has a number so
that a checker can say which rule a verse breaks.

## What this is, and is not

- Every text made with MTS is a **machine draft**. It is not Scripture and not a Bible translation until people who
  know the language and the Greek have worked through it, and churches decide whether to use it.
- The purpose is that a person can hear the words in the language spoken at home. It is not to replace the Bibles
  churches already use. A home-language text is read beside a standard one.
- Four commitments stand over every rule here: remove barriers of language and never the offense of the cross; keep the
  history and put explanation in notes; add nothing and take nothing away; people decide (see METHOD.md).

## The rules

**P1. Base text.** We translate the Greek, not another translation. The words come from STEPBible TAGNT (CC BY 4.0), which tags
every word of eight editions. One edition is the base of a whole text, and the text says which: the first pilot passages follow
Nestle-Aland 28, the home-language passages follow the Byzantine text (Robinson-Pierpont 2005). Where Greek editions differ in
meaning, the text follows its base and a note gives the other reading. Nobody picks a reading silently. (Open: Q1.)

**P2. Where we stand between literal and natural.** The sentence follows the grammar of the reader's language: its word
order, its endings, its way of joining clauses. The words that carry the message stay close to the Greek: key terms
(P3), repeated words (P4), images (P5) and the links between sentences ("for", "so that", "but"). So the form of the
sentence is free and the content of the sentence is not. A rendering that sounds right but loses a "for" or merges two
images is sent back. (Open: Q2.)

**P3. Key terms.** A key term has one rendering in one edition, written in [keyterms/ja.json](keyterms/ja.json) with the
reason. A drafter may not vary it for style. If the context needs another word, the drafter uses the listed word, writes
the problem in `uncertain`, and a person changes the list for the whole edition or allows one exception by verse.

**P4. Repetition is kept.** When the author says the same word again, the reader hears the same word again. In John
3:16-21 "world" comes five times, "light" five times, "judge" and "judgment" four times; "love" in verse 16 comes back in
verse 19, where people loved the darkness. Changing the second one to "liked" would hide what John does. The system
computes the repeated words of each passage, and a script checks them in the draft.

**P5. Images stay images.** Light stays light and darkness stays darkness. The text does not explain an image ("light"
does not become "the truth") and does not replace it with a local one. If a reader may miss the image, a note helps.

**P6. People, places, times, money and measures.** They stay in the text as they are, because the gospel is history.
Denarius, stadion and the third hour are kept, with the meaning in a note. Local places, foods, money or sayings never
enter the text. Information about the reader's own town belongs in notes and study guides (decided by the project's
owner, 2026-12-04).

**P7. Names** use the forms readers already meet in common Japanese Bibles: イエス, ヨハネ, ニコデモ, エルサレム. A dialect
edition does not change a name.

**P8. God's name and the word for God.** In the New Testament the Greek says *theos* and *kyrios*. *Theos* is one fixed
word per edition and always means the one Creator. *Kyrios* is 主 when it speaks of God or of Jesus as Lord. Where it
stands for the divine name in an Old Testament quotation, a note says so. The Hebrew name itself (Old Testament) is not
decided, since MTS has no Old Testament text yet. (Open: Q3.)

**P9. Men, women, people.** Where the Greek means people, the text says people (*anthropoi* is 人々 or 人, not 男). Where it
means men or women, it says so. Father, Son and the masculine Greek of Jesus and God are not made neutral. Japanese
often needs no pronoun; we leave it out rather than choose one.

**P10. Added words are marked.** A word that is not in the Greek and is there to explain goes in ［full-width brackets］ (or
[square brackets] in English). Words that Japanese grammar needs, such as particles and endings, are not marked. An
explanation longer than a few words does not go in the text at all; it is a note.

**P11. Notes.** A note may give another reading of the Greek, another possible meaning, the background, or the plain
meaning of an image. It names its source. It never preaches and never settles a question on which churches that hold
the creeds differ.

**P12. Who is speaking.** Quotation marks are the editor's, since Greek has none. Where editors differ about where a
speech ends, the text opens no new quotation mark inside the disputed part and a note says who differs. (Open: Q4, John
3:16-21.)

**P13. Weight.** A warm voice does not make a hard sentence soft. Judge, perish, evil, hate, sin and repent keep their
full weight. Nor does the text become harsher than the Greek.

**P14. No other Bible is copied, and the licence stays open.** A drafter works from the Greek, the open study data and this page. It does not see
any existing Japanese translation. An open text (public domain) is laid beside the draft only afterwards, for people and
for the checkers. No copyrighted translation goes into a prompt, a build or this repository. The roles that write text get the
Greek word data (CC BY 4.0) and no share-alike notes; those go to the checking side (`mts/roles/README.md`). The dialect file they get restates single
facts, with credit, from papers, a grammar atlas with research terms and Wikipedia (CC BY-SA). Which licence a text may have is for a person who knows
licences to look at and for people to decide.

## What a dialect edition may and may not change

A dialect edition is the same translation of the same Greek, in the grammar and everyday words of one place.

| May change | May not change |
|---|---|
| Verb endings, the copula, negative forms, particles at the end of a clause | Which sentences there are, and how they are joined (P2) |
| Everyday words that the place really says differently | Key terms, unless the list gives a dialect form with a reason (P3) |
| How respect is shown, as decided for the edition (Q5) | Names, places, times, money and measures (P6, P7) |
| Spelling that shows local sound, if readers can read it aloud without help | The number of times a word is repeated (P4), and the images (P5) |
| | The weight of judgment, sin and promise (P13) |

More rules for a dialect text:

- **D1. No caricature.** No form is used because it is famous. A form is used because a speaker would say it here. A text
  with a famous ending on every sentence is wrong even if each ending is real.
- **D2. One place.** A form from a neighboring dialect or from television is a mistake, even when it feels "dialect".
  Forms that several dialects share are fine.
- **D3. No jokes.** The dialect is there so that the words come close, not so that they amuse.
- **D4. Every dialect form has a source or a question mark.** A form comes from a published description, which is named,
  or it is listed as unsure. A model's own feeling for a dialect is not a source.
- **D5. Speakers judge.** Only people who grew up with the speech can say it is natural. No tool gives a naturalness
  score, and a model's opinion about naturalness is recorded as a question for them.

## How a decision is made

1. Several separate readers work on a draft, and each writes down what they found (the roles are described in
   `mts/roles/README.md`). One reader sees only the draft and translates it back, so that a lost meaning shows.
2. The editor may correct a plain mistake once. Where two readers disagree, the editor does not look for the middle. The
   disagreement is written down with both reasons, and it stays open.
3. People answer each open disagreement. How a verse sounds and what it means are judged apart: wording is fixed only when somebody
   said yes to each, and nobody says no. What people fixed stands above every role, and later drafts must follow it.
4. Use in a church is decided by that church's leaders.

All the roles are played by language models made by one company. They can be wrong together. That is why their agreement
is never counted as approval.

## Open questions

Each has a recommendation. Until a person answers, drafts follow the recommendation and say so.

| | Question | Recommendation, and why |
|---|---|---|
| Q1 | Base text: Nestle-Aland 28, or the Byzantine text (Robinson-Pierpont 2005)? | The Byzantine text for editions that are given away. It is in the public domain, so nothing stands behind a free text; the Freedom Bible review in this repository uses it; and the publisher of eBible.org [recommends the Majority Text](https://ebible.org/translation/BibleTranslationPointers.pdf) for new translations. The case for NA28 is real too: most Japanese New Testaments of the last 70 years follow that line of editions. Either way the other reading goes in a note. In John 3:16-21 the words differ only in "his" Son (3:16 and 3:17), plus one change of word order in 3:19. |
| Q2 | Between literal and natural: is "free sentence, fixed words" (P2) the right place? | Yes for a home-language text. It is read aloud, so the sentence must be sayable, and it is read beside a standard Bible, so the words must match up. |
| Q3 | *Theos* in a home-language edition: 神 or 神さま? And in standard Japanese? | Decided by the project lead on 2026-12-10: 神 in every edition, home editions included, as in the church Bibles (口語訳, 新改訳) and the register "modern mixed" (METHOD.md). 神さま only where someone speaks to God, or where a line is clearly conversational. Before that the recommendation was 神さま at home, because most speakers do not say bare 神 aloud; the earlier runs keep it. Both need a note that this is the one God who made all things. |
| Q4 | Is John 3:16-21 still Jesus speaking to Nicodemus, or John's own words? | Give no quotation mark and a note. The WEB, BSB, ULT and Freedom Bible keep Jesus speaking to verse 21; the Kougo-yaku ends his speech at verse 15. For tone, draft it as one person telling another, which fits both. |
| Q5 | How does a dialect edition speak of God and Jesus: plain verbs, or local respectful verbs? | Plain verbs in the first draft, with the respectful form listed beside each. The Greek has no respect forms, and this is where caricature comes in most easily. A speaker should hear both and choose. |
| Q6 | *Agapao*: 愛する, or a word people say at home such as 大事にする? | 愛する, in both verse 16 and verse 19, because the echo must stand. A speaker says whether 愛する can be said aloud in the dialect at all. |
| Q7 | *Kosmos*: 世, この世 or 世の中? | 世 in standard Japanese. 世の中 at home, because it is the word people say, and it can be used all five times. |
| Q8 | *Monogenes*: "only begotten", "one and only", or "unique"? | ひとり子. It is the word Japanese Bibles share, and it decides nothing the Greek leaves open. A note gives the two readings. |
| Q9 | *Krino*: "judge" or "condemn"? | さばく every time (verses 17 and 18 twice) and さばき in verse 19. The Greek uses one word, and the context shows that it is the verdict of guilt. A note says so. |
| Q10 | How strong should a dialect edition be? | What a speaker of about 60 says at home to family, not the oldest forms. Young readers still follow it, and older readers do not find it foreign. |
| Q11 | Who owns this page, the key-term list and the creed and cross checkpoints? | A named person for each language edition, with the checkpoints owned by church leaders. |
| Q12 | How does a home edition say "him" when the Greek points back to the Son? その子 is heard as "that kid" (first Nagoya run). | Japanese leaves a pronoun out where the Son is plain. Where he must be named, say そのひとり子 or 神の子 (神さまの子 in the runs before 2026-12-10, Q3), whichever the Greek has just said, and mark a word that the Greek does not have there. Not その子, and not そのかた, which can be heard as the Father. |
| Q13 | What does a home edition say for *en theo*, "in God", in John 3:21? 神さまの中で can be heard as "among the gods" (first Nagoya run). | 神にあって (神さまにあって in the runs before 2026-12-10, Q3). It is not everyday speech, but it can only mean the one God and decides nothing the Greek leaves open. A note says it in plain words. |
| Q14 | "Already judged" (John 3:18) can sound like a threat at a family table. Soften it? | No (P13). It is what the Greek says, and verse 17 stands before it. A note may say what "already" means. |

## What other prefaces say, and what we took from them

Read on 2026-12-04; only facts are restated here.

- [English Standard Version preface](https://www.esv.org/preface/): "essentially literal", one English word for an
  important recurring word where it can, connecting words mostly kept, LORD for the divine name, notes treated as part of the
  translation, more than 100 people under one oversight committee. We took the fixed words and the kept connections.
- [New International Version](https://www.biblegateway.com/versions/New-International-Version-NIV-Bible/): several layers
  of committees and tests with readers. We took the idea of several separate readings and a test with real readers. The
  publisher's own page could not be opened.
- [World English Bible FAQ](https://ebible.org/eng-web/webfaq.htm): nearer to formal than to dynamic equivalence, public
  domain, one senior editor who answers to others, changes proposed by anyone and checked before they enter. We took the
  open door for corrections with a gate before the text.
- [日本聖書協会, 翻訳方針前文](https://www.bible.or.jp/wp-content/uploads/2021/03/transl_policy.pdf) (decided 2009-10-06): the
  purpose (reading in worship) and the reader (a person who finished compulsory schooling) are named first. We took that
  order: purpose and reader before style. Ours are different: the home, and one place.
- [新改訳, 翻訳理念](https://www.seisho.or.jp/aboutus/philosophy-of-translation/): faithful to the original, suited to each
  kind of literature and to the Japanese of the time, no excessive paraphrase, and to be revised again.
- None of the pages we could read says what happens when translators disagree. This page does (see above), because a
  reader of a machine draft needs to know it most.
