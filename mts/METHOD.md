# MTS method (pilot 0.1)

MTS (working name "Master Translation System"; the name may change) is a proposal for a translation system
that makes every step visible. Its purpose: in truth and love, remove barriers of language and culture between
anyone and the words of the Bible about Jesus Christ, so that people can hear them. The system serves that
hearing; it does not bring anyone to Jesus by itself (John 6:44; 1 Cor 3:6-7).

**No MTS output is Scripture.** Inspiration belongs to the original words (2 Tim 3:16). Everything MTS produces is
a labelled draft. Human editors and churches decide what, if anything, is used (Acts 15; 1 Tim 3:15).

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
present in the chosen edition (default NA28, `--base Byz` for the Byzantine text). Every word missing from some
editions, every alternative reading, and every word-order difference is listed under `variants` with the editions
that have it. Word order follows TAGNT line order (the NA28 order); where another edition orders words
differently (for example the Byzantine text in Mark 1:5), its positions are listed and not yet applied, so a
`--base Byz` text can be out of order in those places. Variants are never silently chosen: the rendering follows the base text and the notes name the
other reading where it changes meaning (for example John 1:18 "only God" or "only Son").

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

### (e) Human review

Pending for every verse in the pilot. A reviewer works from `pilot/SIDE-BY-SIDE.md` (all stages per verse) and
`pilot/CHECKS.md` (every checkpoint answer, with the list of what must be confirmed at the top). A future version
records each decision with the reviewer's own name, by the reviewer's own action.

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

**Per stage**

| Stage | Reused | New in MTS, and why |
|---|---|---|
| (a) Source text and variants | STEPBible TAGNT (eight editions, every variant tagged); MACULA's SBLGNT trees in stage (b) | Nothing new. MTS only lists every variant beside the base text so none is chosen silently. |
| (b) Source meaning layer | TAGNT senses and grammar; unfoldingWord Translation Notes and Translation Words (via TWL) for context notes; MACULA syntax and referents; OpenBible cross references to check OSS notes; Creeds.json for creed lines; unfoldingWord key terms to cross-check checkpoint triggers. BibleProject's word-for-word consistency is the same aim as the per-word layer. | Checkpoints keyed to the Apostles' and Nicene Creeds and to the cross, fired per verse and answered by humans per rendering. No tool found applies creed-keyed questions to translation text verse by verse; the nearest precedent is Biblica's Nicene Creed clause for AI output in general. The few OSS notes are new only because no source covers those points; they are labelled. |
| (c) Reader profile | The translation brief of skopos theory (audience and purpose set first); UST as a text made for one kind of reader; ETEN's "understandable, appropriate, and appealing" | A machine-readable profile handed to the drafting model, which decides how far to move toward one reader while context stays in notes. A project brief is not new; using it per reader on a model draft is. |
| (d) Recontextualized rendering | Model drafting itself (Scripture Forge, Biblica, Codex); marking translator-added words (USFM `\add`, the BSB bracket convention) | Every added word marked as a span on a model draft written for one reader, with an answer to every checkpoint and the open choices listed. Marking added words is not new; MTS should map its spans to `\add` when it exports USFM. |
| (e) Human review | SIL (a designated person responsible; communities decide), ETEN (the church leads every stage), Wycliffe Associates (humans check all AI content), Biblica (native speakers, consultants, community review) | Nothing new in the principle. MTS adds only the record: a per-verse, per-checkpoint answer that a named reviewer accepts or changes by their own hand. |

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
python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --dry-run
python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --out draft.json   # needs the anthropic SDK and credentials
python3 -I mts/pilot/build_pilot.py                      # JSONL for BB, SIDE-BY-SIDE.md, CHECKS.md
python3 -m unittest tests.test_mts
```

`meaning.py` reads `--raw`, then `$MTS_TAGNT_DIR`, then `data/raw`; `build_context_notes.py` reads `--raw`, then
`$MTS_RAW_DIR`, then `data/raw`. Both use only the Python standard library.
