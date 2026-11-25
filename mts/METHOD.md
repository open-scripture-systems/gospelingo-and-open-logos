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
`auto` (computed from open data by a script), `curated` (from a reviewed list in this folder), `model-draft`
(written by a model), `human` (approved by a named reviewer).

| Stage | What it is | Automatic | Model drafts | Human must approve |
|---|---|---|---|---|
| (a) Source text and variants | The Greek base text and every place the editions differ | All of it, from STEPBible TAGNT | Nothing | Which edition is the base text (a project decision); spot checks of the TAGNT tags |
| (b) Source meaning layer | Per clause: each word's lemma, lexical sense, grammar; context notes; creed and cross checkpoints that touch the verse | Words, senses, grammar, clause split, which checkpoints are triggered | Context notes and the checkpoint list itself (curated files) | Every context note and every checkpoint before it is relied on |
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

- **Context notes** (`mts/context_notes.json`): the historical, cultural and Old Testament background a first
  reader shared and a modern reader lacks (what "Christ" meant, why Elijah's clothing matters, the tabernacle behind
  "dwelt"). Notes sit beside the text; they never enter it.
- **Checkpoints** (`mts/checkpoints.json`): questions from the Apostles' and Nicene Creeds and from the cross
  commitments (sin and repentance, Christ alone, the Son is God, the Word not made, real incarnation, the Trinity,
  the Jewish setting without contempt, add nothing). Each is triggered by verse, by a Greek word in the verse, or by
  a proper-noun tag. The trigger is automatic; the list is curated and must be owned by humans. Triggers can fire
  falsely (John 1:13 "flesh" fires the incarnation checkpoint); the drafter and reviewer say so.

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
python3 -I mts/meaning.py Mrk.1.1-15 --out mts/pilot/stage_b/Mrk.1.1-15.json
python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --dry-run
python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --out draft.json   # needs the anthropic SDK and credentials
python3 -I mts/pilot/build_pilot.py                      # JSONL for BB, SIDE-BY-SIDE.md, CHECKS.md
python3 -m unittest tests.test_mts
```

`meaning.py` reads `--raw`, then `$MTS_TAGNT_DIR`, then `data/raw`. It uses only the Python standard library.
