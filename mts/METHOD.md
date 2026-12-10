# MTS method (pilot 0.1)

MTS (working name "Master Translation System"; the name may change) is a proposal for a translation system
that makes every step visible. Its purpose: in truth and love, remove barriers of language and culture between
anyone and the words of the Bible about Jesus Christ, so that people can hear them. The system serves that
hearing; it does not bring anyone to Jesus by itself (John 6:44; 1 Cor 3:6-7).

**No MTS output is Scripture.** Inspiration belongs to the original words (2 Tim 3:16). Everything MTS produces is
a labelled draft. Human editors and churches decide what, if anything, is used (Acts 15; 1 Tim 3:15).

How a good rendering is judged (base text, literal or natural, key terms, repetition, images, names, added words, what a
dialect edition may change) is in [TRANSLATORS-PREFACE.md](TRANSLATORS-PREFACE.md), with the open questions.

## Four commitments

These come from a biblical check of the plan before any code was written. They bind every stage.

1. **Remove barriers of language and culture, never the offense of the cross.** Sin, repentance, judgment,
   the cross and Christ alone keep their full weight (1 Cor 1:18-25; Gal 5:11; John 14:6).
2. **Keep the history, translate the communication.** The gospel is history (1 Cor 15:3-8; Luke 1:1-4). People,
   places, times and the Jewish setting stay in the text as content. "Decontextualizing" in MTS means making the
   context visible in notes, not removing it. Stripping the history would drift into the old Gnostic error.
3. **Add nothing, take nothing away** (Rev 22:18-19; Deut 4:2). Every rendered word traces to the source; every
   word added for clarity is marked.
4. **Humans decide.** A model drafts; a script checks shape; humans and churches judge faithfulness. A checkpoint
   or score points humans at verses to check. It never replaces their discernment.

## The pipeline

Each stage has an input, an output file and an owner. Every field in the JSON carries an `origin`:
`auto` (computed from open data by a script), `sourced` (a note copied or restated from a named open source, which
it carries with its id and licence), `curated` (from a list in this folder written for MTS, needing review),
`model-draft` (written by a model), `human` (approved by a named reviewer).

| Stage | What it is | Automatic | Model drafts | Human must approve |
|---|---|---|---|---|
| (a) Source text and variants | The Greek base text and every place the editions differ | All of it, from STEPBible TAGNT | Nothing | Which edition is the base text (a project decision); spot checks of the TAGNT tags |
| (b) Source meaning layer | Per clause: each word's lemma, lexical sense, grammar; context notes; creed and cross checkpoints that touch the verse | Words, senses, grammar, clause split, which checkpoints are triggered; context notes built from unfoldingWord and MACULA | The checkpoint questions and the few OSS notes no source covers (curated files) | Every context note and every checkpoint before it is relied on |
| (c) Reader profile | Who the rendering is for: language, reading level, background, register, terms to keep | Nothing | A first draft of a profile | The profile (it decides how far the rendering moves toward the reader) |
| (d) Recontextualized rendering | The text for that reader, with every added word marked, plus notes, choices left open, and an answer to each checkpoint | Shape checks: every verse present, every bracket listed, every checkpoint answered, no forbidden characters | The rendering, notes and checkpoint answers | Everything: wording, notes, each checkpoint answer, each open choice |
| (e) Human review | A named reviewer (and, for use in a church, its leaders) accepts, changes or rejects each verse | Nothing | Nothing | All of it; the reviewer's name goes on the record only by their own hand |

### (a) Source text and variants

`mts/meaning.py` reads STEPBible TAGNT (CC BY 4.0, Tyndale House), which tags every word of eight Greek editions
(NA28, NA27, Tyndale House, SBL, Westcott-Hort, Tregelles, Textus Receptus, Byzantine). The base text is the words
present in the chosen edition (default NA28, `--base Byz` for the Byzantine text). Where an edition reads a different
word, TAGNT gives it in its alternative-reading column; that reading replaces the word for that edition (so `--base Byz`
reads Mark 1:2 "Ὡς γέγραπται ἐν τοῖς προφήταις"). Every word missing from some editions, every alternative reading,
and every word-order difference is listed under `variants` with the editions that have it. Variants are never
silently chosen: the rendering follows the base text and the notes name the other reading where it changes meaning
(for example John 1:18 "only God" or "only Son").

**Word order.** TAGNT lists words in one line order and marks a word that an edition places elsewhere with a
displacement (`»2`, `«4`). `meaning.edition_words()` applies them by a rule measured on 2026-11-28 against printed
texts for every verse of Mark, Luke and John whose words match (`mts/check_word_order.py`): a word marked `»N` passes
N words, one marked `«N` passes N-1, and a mark that is the same on every edition is ignored (Mark 1:13 "forty days"
carries `»1` on all eight, yet SBLGNT reads τεσσεράκοντα ἡμέρας). The SBL order then matches SBLGNT in 2,230 of 2,231
such verses and the Byz order matches Robinson-Pierpont 2005 (the edition TAGNT's Byz is based on, public domain) in
2,181 of 2,213. Because the misses are real, `--base Byz` takes the order from Robinson-Pierpont 2005 itself wherever
the words match, allowing spelling-only differences (εὐθὺς and εὐθέως), which it lists. Each verse says how its order
was found in `stage_a.word_order` (`checked` true, false, or null when no edition is marked). In the pilot passages
every Byz verse matches Robinson-Pierpont 2005, three of them with one spelling difference each (Mark 1:10, 1:13, John
1:17). The NA28 order has no printed open text to check against; NA28 base texts of the pilot did not change.

### (b) Source meaning layer (the "decontextualize" step, done by making context visible)

For every clause (split at the Greek full stop, raised dot and question mark): each word's form, lemma, Strong's
number, lexical sense, its gloss in context and its grammar in plain English, all from TAGNT. Added to that:

- **Context notes** (`mts/context_notes.json`, CC BY-SA 4.0): the meaning, historical, cultural and Old Testament
  background a first reader shared and a modern reader lacks. Notes sit beside the text; they never enter it.
  `mts/build_context_notes.py` builds the file from open sources, and every note names its source, id and licence:
  1. **unfoldingWord Translation Notes** (TN). All verse notes are kept except those whose support reference is only
     about target-language grammar form (passive voice, pronouns, abstract nouns, singular or plural "you",
     inclusive "we", quotation layout and similar; the list is `tn_dropped_support_refs` in the file). A dropped-kind
     note is still kept when it points to another chapter or book, because then it carries context (Mark 1:14 points
     to Mark 6:17-29 for who arrested John).
  2. **unfoldingWord Translation Words** (TW), joined to the verse by **Translation Words Links** (TWL): the
     definition of each key term, name or other term, shortened to its first paragraph and first three points.
  3. **MACULA Greek** (SBLGNT syntax trees, CC BY 4.0): which words are the predicate and subject of a clause with a
     predicate noun or adjective (John 1:1 "God" as predicate, "the Word" as subject), verb phrases built from a form
     of "to be" plus a participle (John 1:9), and who each pronoun refers to (Mark 1:2 "your" is the Jesus of 1:1).
     The sentences are OSS wording over MACULA data. MACULA's base is SBLGNT, so each word is aligned to the NA28
     base by accent-free form or lemma; words that do not align are listed in `macula_not_aligned` and left out.
     MACULA's Louw-Nida `ln` and `domain` fields come from UBS MARBLE ("used with permission"), are not openly
     licensed, and are not used or copied.
  4. **OSS notes** (`mts/oss_notes.json`): only points none of the above covers for these verses, each shown as
     "OSS note, not sourced" (10 in the pilot: Luke's historian's preface, "in order" in Luke 1:3, the Gen 1:1 echo
     and the grammar of "the Word was God" in John 1:1, the other reading of John 1:9, the tabernacle behind
     "dwelt", Elijah's clothing, the Old Testament echoes in Mark 1:10-11, the forty days). The Bible references
     they point to are checked against OpenBible.info cross references and the vote count, or "not linked", is
     recorded beside the note.
  The file records the passages it covers and the upstream commits it was built from (`upstream`: en_tn, en_twl,
  en_tw, macula-greek); a rebuild from those commits reproduced the pilot notes exactly on 2026-11-28. John 3:16-21
  was added for the Japanese seeker profile (63 notes, all sourced, no OSS notes); it has stage (a) and (b) only.
  Lexical senses already come from TAGNT, so a hand note that only restated a word's sense was dropped rather than
  kept. Where a sourced note reads a verse differently from the hand note it replaced, the difference goes to the
  reviewer list in `pilot/CHECKS.md` (John 1:17).
- **Checkpoints** (`mts/checkpoints.json`): questions from the Apostles' and Nicene Creeds and from the cross
  commitments (sin and repentance, Christ alone, the Son is God, the Word not made, real incarnation, the Trinity,
  the Jewish setting without contempt, add nothing). Each is triggered by verse, by a Greek word in the verse, or by
  a proper-noun tag. The trigger is automatic; the list is curated and must be owned by humans. Triggers can fire
  falsely (John 1:13 "flesh" fires the incarnation checkpoint); the drafter and reviewer say so. Creed lines are
  quoted exactly from Creeds.json (commit 2ae21a4, texts marked Public Domain there). Each checkpoint names the
  unfoldingWord key-term articles that cover the same ground (`twl_keyterms`), and `keyterm_crosscheck` lists where
  TWL and the triggers disagree; one is a real gap for a reviewer (Mark 1:11 "my beloved Son" does not fire
  NIC-SON-IS-GOD). No existing dataset of creed-keyed translation checkpoints was found, so the questions themselves
  are OSS-written.

### (b2) Passage context

Stage (b) works word by word. `mts/passage_context.py` adds what can only be seen across the passage, for one passage and
the scene before it (the frame, given by hand, for example John 2:23 to 3:15 for John 3:16-21).

**Which meaning of "context".** The context of the Bible passage: what the first hearers knew and what the passage itself
builds up. Not the reader's own town. Local information goes into notes and study guides and never into the text (project
decision, 2026-12-04). The output keeps an empty `reader_local_context` list with that rule.

| What was missing | What is loaded now | Source and licence |
|---|---|---|
| Historical setting | Book and chapter introductions; customs and groups named in the scene | unfoldingWord Translation Notes and Words, CC BY-SA 4.0 |
| Place, time, people | Names and time words in the frame; coordinates of places | STEPBible TAGNT and TIPNR, CC BY 4.0 |
| Key terms of the passage as a list | Each term once, with its verses | unfoldingWord Translation Words Links, CC BY-SA 4.0 |
| Repetition | Every content word said more than once, per verse, and words of one root | counted from TAGNT; roots from Abbott-Smith in STEPBible TBESG, CC BY 4.0 |
| The argument | Every linking word in order | TAGNT |
| Figures of speech | Each figure, with what the preface asks of a draft | unfoldingWord Translation Notes |
| Author's style | Words this author uses clearly more than the rest of the New Testament (log-likelihood) | counted from TAGNT |
| Who is speaking | Where the quotation marks of five texts close | WEB, BSB, ULT, Freedom Bible, Kougo-yaku (the marks only) |
| What a listener should understand | Questions and answers per verse | unfoldingWord Translation Questions, CC BY-SA 4.0 |

Left out on purpose: the English descriptions in TIPNR, because the file itself says they are adapted from the output of a
language model; a model reading a model's summary is not a source. Not covered: history outside the Bible (no open source with
a link per verse was found), the sound of the Greek, and the history of interpretation.

The unfoldingWord and STEPBible files are read at pinned commits, so a rebuild gives the same file
(`tests/test_mts_context.py` checks it when the data is present). `render.py --context FILE` sends the short form of this
file and the key-term list with prompt version 2 (`prompts/render_v2.md`); version 1 is unchanged.

### (c) Reader profile

`mts/profiles/*.json`. The pilot has two: `en-general` (an adult general reader of English) and `ja-seeker` (a
Japanese adult with no church background, who hears 神 as one of many kami). A profile is a decision about how far
to move toward a reader, so it is a human decision.

### (d) Recontextualized rendering

`mts/prompts/render_v1.md` turns stage (b) plus a profile into stage (d) through `mts/render.py`
(model `claude-opus-5-5`, adaptive thinking, streaming). The prompt carries the four commitments as rules. Output
per verse: `text` (added words in `[ ]` for English, `［ ］` for Japanese; Japanese words needed only for grammar are
not marked), `added`, `notes`, `checkpoint_answers`, `uncertain`. `render.validate()` checks the shape. It cannot
check faithfulness, and the output says so.

**Several roles instead of one prompt (2026-12-04).** Stage (d) can now be done by separate roles with written hand-offs:
source reader, drafter, a consistency script, back-translator who sees only the draft, accuracy checker, doctrine reader, dialect
checker, adversarial reader, an editor who writes down every disagreement, and a recheck. `mts/roles/README.md` says what each sees
and when it stops; `mts/pipeline.py` enforces it and logs the run. `render.py` stays as the one-prompt way.

### (e) Human review

`mts/review.py sheet <passage> <profile>` writes a CSV sheet (any spreadsheet app opens it) with one row per verse:
the Greek, the draft with added words in brackets, the words added, the checkpoints answered and the choices left
open, the name of the Greek edition the draft was made from, then empty columns for the reviewer: `judged` (how it sounds, what it means, doctrine or church use), `decision` (accept, change, reject), `verse_after`, `reason` (needed for
change and reject), `checking_level` (optional, 1 team, 2 community, 3 church leaders, as in unfoldingWord's
Translation Academy), `date` and `reviewer_name`. `mts/review.py import <sheet>` appends each valid row to
`pilot/review/decisions.jsonl` (append-only) and lists every refused row with its reasons. Field names follow
translationCore's checkData records (`contextId`, `userName`, `modifiedTimestamp`, `verseBefore`, `verseAfter`); only
the names are used, not its GPL code. Each decision carries the sha of the draft it was made on, so a sheet made for
an older draft is refused and a decision on an older draft does not count for a newer one.

**A reviewer's name is written only by their own hand.** Sheets are written with the name empty, the tool has no
option to supply a name, and the importer refuses an empty name. It also refuses a few names that are wholly a tool's, which catches slips and proves nothing. One blank
sheet per draft is in `pilot/review/`; no decision exists yet (`mts/review.py status`: no verse of the 96 drafted has an answer).

## Home-language texts (2026-12-04)

John 3:16-21 is the first passage for a home language, Nagoya speech. What is different from the first pilot:

- **Base text:** Byzantine (Robinson-Pierpont 2005 order), because these editions are meant to be given away (preface Q1). Files with `.Byz` in `pilot/stage_b`
  and `pilot/context`.
- **Licence kept open:** the roles that write text get the Greek word data (CC BY 4.0), no share-alike notes and no existing Bible. Their dialect file restates single facts, with
  credit, from sources that are not all open (preface P14), so nobody should call a text CC0 before someone who knows licences has looked.
- **A dialect file** (`dialects/ja-nagoya.json`, long form `.md`): each form with its published source and a confidence letter, what neighbors share, what is
  caricature, what no source says. `dialects/ja-mikawa-west.json` is prepared the same way for West Mikawa, and `dialects/ja-mikawa-east.json` (long form `.md`) for East Mikawa. `dialects/ja-osaka.json` (long form `.md`, 2026-12-10) is prepared for Osaka from Wikipedia pages read through a summary and from Osaka atlas facts relayed from the Nagoya and East Mikawa files; its run of John 3:14-21 is withheld by its own gate until a person answers its first question.
- **The run** is in `pilot/runs/Jhn.3.16-21.ja-nagoya` with every prompt and answer; `REPORT.md` there shows the draft beside the Freedom Bible. 86 findings,
  no word changed, 12 open questions. It is **withheld** from any page until a person has answered the ones about the Son and about "in God".
- **The second runs** are John 3:14-21, for Nagoya and for West Mikawa (`pilot/runs/Jhn.3.14-21.*`). They start two verses earlier, because "so" in 3:16 points back to the
  Son of Man being lifted up. The doctrine reader has no serious point left about the Son or about "in God"; it
  still asks whether 人の子 is heard as a title. Those wordings follow a model's recommendation that no person has confirmed. The accuracy checker calls 35 of 38 pieces of meaning kept in the Nagoya
  draft and 37 of 38 in the Mikawa one. Both were withheld for one word: 行いが悪かった for "their works were evil" can be heard as bad manners. The project's
  owner chose 行いが悪だった on 2026-12-04. A new reader with the Greek called the change better in both drafts, and the gate opened. That is a decision about one word: no speaker and no
  reader of Greek has checked either draft, and the label says so. In the Mikawa draft every dialect form is shared with Nagoya: nothing in it would tell a listener that it is Mikawa, and that is what the published descriptions allow.
- **The other product**, notes beside the Freedom Bible, is in `pilot/runs/Jhn.3.16-21.ja-nagoya.commentary`.
- **Local guides** (`guides/`) carry what is about the reader's own place, apart from the text and apart from the notes on the passage.
- **No person has read any of it.** The pages for the family are `SHEET.html` and `SENTENCES.html` in the run folder.

## Register: modern mixed (2026-12-10)

The project lead decided on 2026-12-10 that a home-language draft is written as people speak now. In his words: "the thing about language
is that it's dynamic. the dialects are partially mixed with mainstream", and "only extremely old people use complete regional dialect.
modern kids are kinda mixed because internet connects so much so languages seem to standardize more." The first drafts aimed at a
speaker of about 60. The register "modern mixed" replaces that:

- The speaker is in their 20s to 40s and talks now.
- Words and grammar are mostly standard Japanese.
- The dialect shows mainly in sentence endings, the copula and negation (や, へん, ん, だら and the like), a few very common verbs, and the
  respectful style (はる in Osaka).
- No old or rural words that a young local would not say. A dialect file marks such forms "avoid for modern mixed".
- No dialect form is forced into every sentence. Standard Japanese stands where a local would use it.
- Where a speaker says "either" about two forms, both are accepted, and the draft keeps its choice.
- The dialect checker and the adversarial reader do not flag a standard form that locals commonly mix in. They flag dialect that is
  too heavy or old-fashioned, as well as dialect that is missing or wrong.

It is set as `register` in each profile and dialect file that uses it (`ja-osaka`, `ja-nagoya`, `ja-mikawa-west`), and the drafter
(version 3), the dialect checker (version 2) and the adversarial reader (version 2) apply it. No source the dialect files opened
describes speakers of that age group: the register is a person's decision, and speakers judge the result. The runs made with it are
`pilot/runs/Jhn.3.14-21.ja-{osaka,nagoya,mikawa-west}.modern`, on the SBL text (SBLGNT as tagged in STEPBible TAGNT), with 神 for God
(preface Q3, decided the same day). The Osaka run passed its gate; the Nagoya and West Mikawa runs are withheld by theirs (`pilot/README.md`).
They are machine drafts, not Scripture, like everything here.

## Where the pilot stands (2026-11-28)

| Stage | State | What is open |
|---|---|---|
| (a) Source text and variants | Built by script for Luke 1:1-4, John 1:1-18, Mark 1:1-15 and John 3:16-21; alternative readings and word order per edition, checked against SBLGNT and Robinson-Pierpont 2005 where possible | Which edition is the base text (a person decides); the Mark 1:2 ἰδοὺ tag (TAGNT marks it absent from NA28 only) is checked against a printed NA28 by a person |
| (b) Source meaning layer | Built by script: 325 context notes for 43 verses, each with source, id and licence; 10 OSS notes labelled; checkpoints fired per verse | Every note and checkpoint is unreviewed; two trigger gaps found (Mark 1:11 Son, and judgment in John 3:16-21, below) |
| (c) Reader profile | Two profiles, model drafts | A person approves each profile, including the Japanese register |
| (d) Rendering (first pilot, 2026-11-28) | 74 verse drafts (37 per reader), written by hand in a session because no API credentials were available; shape-checked by `render.validate()`; `render.py` has not been run | Run `render.py` when credentials exist and compare; no draft for John 3:16-21 was written |
| (e) Human review | Sheets, importer and record format exist and are tested | No reviewer is named and no verse is reviewed; `can_publish_text` stays false |

Open questions for people (none is answered by MTS):

1. Base text: NA28 (the pilot) or the Byzantine text (the repo's JPNM review uses it as master). `--base Byz` now
   gives the Byzantine words in Robinson-Pierpont 2005 order; the drafts would change at Mark 1:2, 1:10-11, 1:14,
   John 1:16, 1:18 and elsewhere.
2. Mark 1:2: does NA28 read ἰδοὺ? TAGNT says no while NA27 and every other edition say yes.
3. Japanese register for the seeker profile: です・ます (the pilot) or the plain である style of most Bibles.
4. Japanese key terms: 神 with a note, ことば or 言, 人となって or a bodily word in John 1:14, よい知らせ or 福音,
   洗礼 or バプテスマ, ［神の］霊 or 御霊.
5. Checkpoints: who owns them, and whether the Apostles' and Nicene Creeds are the right shared ground truths. Two
   gaps for a person to decide: Mark 1:11 "my beloved Son" does not fire NIC-SON-IS-GOD; and in John 3:16-21 no
   checkpoint fires on judgment (κρίνω G2919, κρίσις G2920) or "perish" (ἀπόλλυμι G0622), though commitment 1 names
   judgment. Adding those words to CROSS-SIN-REPENT, or a new checkpoint, is a doctrinal list change for people.
6. Who reviews (a named Japanese reader and a reader of Greek), at what checking level, and with which church's
   leaders before any use in a church.
7. Whether to show one pilot passage on the Translation System page (`scripts/mts_preview.py`, switch off).
8. The name "Master Translation System".

## Prior work: reused and new

MTS follows the rule of not re-inventing what already exists. Pages below were read on 2026-11-25 unless marked.

**Read for this section**

- SIL: [AI Ethics Statement](https://ai.sil.org/ethics) (undated): a designated person is responsible for every AI
  system, and deployment decisions rest with the affected communities. [Scripture Forge](https://ai.sil.org/projects/scriptureforge)
  makes rough drafts from a project's own earlier translated Scripture; [Serval](https://ai.sil.org/projects/serval)
  offers machine translation as a service; [AQuA](https://ai.sil.org/projects/AQuA) assesses draft quality.
- ETEN Innovation Lab: [FAQ](https://www.etenlab.org/faqs): in church-based translation the local church leads every
  stage; quality is "trustworthy, understandable, appropriate, and appealing"; it links Scripture Forge and
  [Codex](https://github.com/genesis-ai-dev/codex-editor) for drafting and Greek Room and AQuA for checking. (Project
  Catapult write-ups: not opened, the page returned 404.)
- Biblica: ["Redemptive AI"](https://www.biblica.com/articles/redemptive-ai-using-technology-to-serve-the-kingdom/)
  (2026-03-23): AI makes rough first drafts from a narrowed knowledge base; native speakers refine, consultants check
  theology, communities review. Biblica's [AI and ML policy](https://www.biblica.com/?p=31960) (version 1.2, effective
  2026-06-01) asks licensees for output consistent with the Nicene Creed and for meaningful human review (read in an
  earlier OSS scan, not re-read for this section).
- Wycliffe: Wycliffe Associates, ["Church-Owned Artificial Intelligence"](https://biel.wpengine.com/wp-content/uploads/2025/03/Church-Owned-Artificial-Intelligence-at-Wycliffe-Associates-2025-03-19.pdf)
  (revised 2025-03-19; hosting domain not confirmed as official): humans check all AI-generated content and the local
  church keeps ownership of the translation. Wycliffe Global Alliance: a [2025 special report](https://wycliffe.net/2025/05/20/special-report-ai-bible-translation-the-church/)
  on human oversight (earlier OSS scan). No formal AI statement was found from Wycliffe USA.
- BibleProject: its Scholar Team's [Sermon on the Mount translation notes](https://d1bsmz3sdihplr.cloudfront.net/media/SOTM-%20Episode%201/bp-scholarship-team-sermon-on-the-mount-52dfylk.pdf)
  (undated) aim to use the same English word for the same Greek word and accept a "slightly clunky but more literal"
  result; its [study notes article](https://bibleproject.com/articles/study-notes-for-the-bible/) (2021) starts from
  the Greek or Hebrew. No AI statement was found.
- unfoldingWord: [ULT](https://www.unfoldingword.org/ult) (form-centric), [UST](https://www.unfoldingword.org/ust)
  (functional), [Translation Notes](https://www.unfoldingword.org/utn) (historical, cultural and linguistic help for
  translators); all CC BY-SA 4.0.
- USFM 3.0 [`\add`](https://ubsicap.github.io/usfm/characters/index.html): the standard marker for words a translator
  adds for clarity.
- From an earlier OSS landscape scan (not re-read for this section): the Lausanne Movement's
  ["AI in Bible Translation"](https://lausanne.org/global-analysis/ai-in-bible-translation) (October 2025: humans in
  the loop, mother-tongue teams decide) and the UBS COTP paper
  ["Quality in Bible Translation"](https://translation.bible/wp-content/uploads/2026/07/COTP-Position-Paper-Translation.pdf)
  (October 2023: accurate, clear, natural, acceptable) are the principles BB's rubric should cite rather than invent.
  The BSB is CC0 since 2023-04-30 ([terms](https://berean.bible/terms.htm)); its publishers ask that the Berean name
  not be used on altered text. Biblica's policy bars its texts (NIV, JCB) from use like this, so MTS never uses them
  as sources.

**Paratext and Scripture Forge.** A separate OSS evaluation (not yet in this repo) recommends that MTS become a layer
on SIL's [Paratext](https://paratext.org) and [Scripture Forge](https://scriptureforge.org) rather than standalone
code. Stage (a), the checkpoints, the reader profiles and added-word marking stay. `render.py` becomes a second
draft scored next to the Scripture Forge draft. Stage (e) moves to Paratext notes and Scripture Forge community
checking, and any alignment work uses SIL's `sil-machine` library. That decision belongs to the project, and this
section will link the evaluation once it is published.

**Checked again on 2026-11-28, stage by stage.** A research pass read the primary pages and repositories below (all
read 2026-11-28; the full notes with every URL are in the OSS hub). What MTS takes from each:

- **Paratext** ([paratext.org](https://paratext.org)): proprietary, free with registration (licence page not read). Its
  project notes (threads on a verse and selected text, with user, date, status and tags) are the place a Paratext team
  keeps review; the XML is documented by Scripture Forge's open code
  ([NotesFormatter.cs](https://github.com/sillsdev/web-xforge/blob/master/src/SIL.XForge.Scripture/Services/NotesFormatter.cs)).
  There is no accept, change or reject field. Not built yet: an export of MTS decisions to that XML.
- **Scripture Forge** ([sillsdev/web-xforge](https://github.com/sillsdev/web-xforge), MIT): drafting through Serval and
  community checking with questions and answers that can be exported to Paratext as notes. Its question and answer
  model is the pattern for a later comprehension pass.
- **SIL Serval and Machine** ([serval](https://github.com/sillsdev/serval), [machine](https://github.com/sillsdev/machine),
  MIT): pretranslation trained on a team's own text, and word alignment. Alignment could flag Greek words a draft left
  out; not used yet.
- **unfoldingWord** (Translation Notes, Words, Words Links, Questions, Academy; CC BY-SA 4.0): Notes and Words are
  already stage (b). Translation Questions (per-verse comprehension questions) and the Academy's three checking levels
  are reused by name in stage (e) (`checking_level`); the questions themselves are not imported yet.
- **translationCore** ([unfoldingWord/translationCore](https://github.com/unfoldingWord/translationCore), GPL-2.0-or-later):
  per-check JSON records with `contextId`, `userName`, `modifiedTimestamp`, and `verseEdits` with `verseBefore` and
  `verseAfter`. MTS uses these field names for its review record (names only, no code). No published schema was
  found, only the repository's fixtures.
- **Door43** ([git.door43.org](https://git.door43.org)): Gitea and a catalog API that host the unfoldingWord resources;
  the context-note build pins its upstream commits there. Door43 has no Japanese resources (0 entries for `ja`).
- **Greek Room** ([BibleNLP/greek-room](https://github.com/BibleNLP/greek-room), BSD-3; Wildebeest MIT): offline checks
  of the target text (characters, repeated words, quotation marks). A candidate for stage (d) shape checks on Japanese
  drafts; not used yet.
- **Codex editor** ([genesis-ai-dev/codex-editor](https://github.com/genesis-ai-dev/codex-editor), MIT): keeps model text
  and human edits apart per cell, with who validated it. MTS keeps the same separation with `origin` and `draftModel`.

No open schema was found for a per-verse accept, change or reject decision with a reason, so `mts/review.py` builds
that record, on translationCore's field names. Robinson-Pierpont 2005 ([byztxt](https://github.com/byztxt/byzantine-majority-text),
public domain) and SBLGNT ([LogosBible/SBLGNT](https://github.com/LogosBible/SBLGNT), CC BY 4.0) are reused to order and
check stage (a).

**Per stage**

| Stage | Reused | New in MTS, and why |
|---|---|---|
| (a) Source text and variants | STEPBible TAGNT (eight editions, every variant tagged); MACULA's SBLGNT trees in stage (b) | Nothing new. MTS only lists every variant beside the base text so none is chosen silently. |
| (b) Source meaning layer | TAGNT senses and grammar; unfoldingWord Translation Notes and Translation Words (via TWL) for context notes; MACULA syntax and referents; OpenBible cross references to check OSS notes; Creeds.json for creed lines; unfoldingWord key terms to cross-check checkpoint triggers. BibleProject's word-for-word consistency is the same aim as the per-word layer. | Checkpoints keyed to the Apostles' and Nicene Creeds and to the cross, fired per verse and answered by humans per rendering. No tool found applies creed-keyed questions to translation text verse by verse; the nearest precedent is Biblica's Nicene Creed clause for AI output in general. The few OSS notes are new only because no source covers those points; they are labelled. |
| (c) Reader profile | The translation brief of skopos theory (audience and purpose set first); UST as a text made for one kind of reader; ETEN's "understandable, appropriate, and appealing" | A machine-readable profile handed to the drafting model, which decides how far to move toward one reader while context stays in notes. A project brief is not new; using it per reader on a model draft is. |
| (d) Recontextualized rendering | Model drafting itself (Scripture Forge, Biblica, Codex); marking translator-added words (USFM `\add`, the BSB bracket convention) | Every added word marked as a span on a model draft written for one reader, with an answer to every checkpoint and the open choices listed. Marking added words is not new; `mts/usfm.py` writes a draft as USFM with `\add` for added words and footnotes for notes. |
| (e) Human review | SIL (a designated person responsible; communities decide), ETEN (the church leads every stage), Wycliffe Associates (humans check all AI content), Biblica (native speakers, consultants, community review); translationCore's checkData field names; unfoldingWord's checking levels | Nothing new in the principle. MTS adds only the record (`mts/review.py`): a per-verse accept, change or reject with a reason, tied to the exact draft, that a named reviewer writes by their own hand. No open format for that decision was found. |

## What the Biblical Benchmark (BB) will measure, and the trade-offs

BB (built in a sibling session) scores MTS output alongside BSB, ULT, UST, JPNM and others. The pilot is built to
make these trade-offs visible rather than to win any one of them.

| BB dimension | MTS pulls toward | The cost |
|---|---|---|
| Readability | Plain words, short sentences, explained terms (profile) | Every step toward the reader risks losing a word or adding an interpretation; marked additions keep this honest |
| Usability | One clean text plus notes the reader can skip | Context in notes can be skipped; a reader who skips them may misread (for example 神 as a kami) |
| Preservation of original context | History, names, places kept in the text; context in notes; variants listed | Literal history can feel foreign to a seeker; MTS accepts that cost rather than strip it |
| Target context | Profile-specific register and terms (です・ます for the seeker) | Different profiles give different texts; none is "the" Bible, which is why every output is a labelled draft |
| Possible heresy | Creed and cross checkpoints per verse, answered per output | A checkpoint list can be incomplete or wrong; triggers miss and misfire. It points humans to verses, it does not certify them |
| Fidelity (add nothing, take nothing away) | Word-level source layer, bracketed additions, `added` lists | Brackets clutter the text; BB gets both a marked and a plain JSONL so it can score either |

## Decisions that belong to people, not to MTS

- The base text for the project (NA28 in the pilot; the repo's JPNM review uses the Byzantine text as master).
- Each reader profile.
- Every context note and checkpoint, and whether the creeds named here are the right shared ground truths.
- Every rendering. Use in a church goes to that church's leaders first (Heb 13:17).
- The name "Master Translation System" (compare Matt 23:8-10).

## Running it

```
scripts/fetch_data.sh                                    # once: downloads TAGNT into data/raw
python3 -I mts/build_context_notes.py Luk.1.1-4 Jhn.1.1-18 Mrk.1.1-15   # context notes from unfoldingWord and MACULA
python3 -I mts/meaning.py Mrk.1.1-15 --out mts/pilot/stage_b/Mrk.1.1-15.json
python3 -I mts/passage_context.py Jhn.3.16-21 --frame Jhn.2.23-3.15 --out mts/pilot/context/Jhn.3.16-21.json   # stage (b2)
python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --dry-run
python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --out draft.json   # needs the anthropic SDK and credentials
python3 -I mts/pilot/build_pilot.py                      # JSONL for BB, SIDE-BY-SIDE.md, CHECKS.md
python3 -I mts/check_word_order.py                       # word order against SBLGNT and Robinson-Pierpont 2005
python3 -I mts/review.py sheet Luk.1.1-4 ja-seeker       # a blank review sheet; then: review.py import <sheet>, review.py status
python3 -I mts/pipeline.py status mts/pilot/runs/<run>     # the role pipeline, see mts/roles/README.md
python3 -m unittest tests.test_mts tests.test_mts_context tests.test_mts_preface tests.test_mts_pipeline tests.test_mts_nagoya tests.test_mts_preview
```

`meaning.py` reads `--raw`, then `$MTS_TAGNT_DIR`, then `data/raw`; `build_context_notes.py` reads `--raw`, then
`$MTS_RAW_DIR`, then `data/raw`. Both use only the Python standard library.
