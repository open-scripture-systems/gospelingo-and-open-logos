# MTS pilot sample ("Claude-en" sample): DRAFT, NOT SCRIPTURE

Three passages (Luke 1:1-4, John 1:1-18, Mark 1:1-15), each rendered for two readers: `en-general` (English,
general reader) and `ja-seeker` (Japanese, seeker with no church background). 37 verses per reader.

**These are drafts of a method, not a Bible translation.** No human editor or church has reviewed them. Do not
quote them as Scripture.

## How they were made

- Stage (a) and (b): `mts/meaning.py` from STEPBible TAGNT, base text NA28 (files in `stage_b/`).
- Stage (c): `mts/profiles/`.
- Stage (d): **No Claude API credentials were available in the pilot session, so `render.py` was not called.**
  The drafts in `drafts/` were written by hand in a Claude Code session (Claude Opus 5.5) following
  `mts/prompts/render_v1.md` with the same inputs and output shape, then checked with `render.validate()`.
  Running `render.py` on the same inputs later will give different wording; compare them.
- Stage (e): blank review sheets in `review/` (one per passage and reader); no reviewer is named and no verse is
  reviewed yet (`python3 -I mts/review.py status`).
- John 3:16-21 was added at stage (a) and (b) only (`stage_b/Jhn.3.16-21.json`), for the Japanese seeker profile;
  no draft was written for it there. Its home-language runs are in `runs/` (below).

## Files

| File | What it is |
|---|---|
| `mts-en-general.jsonl`, `mts-ja-seeker.jsonl` | BB input in the bench/FORMAT.md shape: `{"ref", "text", "added"}`, plain text, `added` = character spans [start, end) of every word added for clarity |
| `mts-en-general.marked.jsonl`, `mts-ja-seeker.marked.jsonl` | The same verses with added words shown in brackets, for people |
| `bench-targets/` | BB metadata (`kind: mts-draft`, `can_publish_text: false` until Kentaro decides) |
| `SIDE-BY-SIDE.md` | Every stage for every verse: Greek, variants, word table, notes, checkpoints, both drafts |
| `CHECKS.md` | Every creed and cross checkpoint answered per draft; at the top, everything a human must confirm |
| `drafts/` | Stage (d) as JSON, in the prompt's output shape |
| `stage_b/` | Stage (a)+(b) as JSON |
| `review/` | Stage (e): blank review sheets, how to fill them in, and (once a reviewer imports one) `decisions.jsonl` |
| `build_pilot.py` | Rebuilds the JSONL and markdown from `stage_b/` and `drafts/` |

## Questions for Kentaro and the reviewers (pilot level)

1. Base text: NA28 (used here) or the Byzantine text (used as master in the repo's JPNM review)? `meaning.py --base Byz`
   switches the words and follows the Robinson-Pierpont 2005 word order (see METHOD.md); the drafts would change at Mark 1:2, 1:10-11, 1:14, John 1:16, 1:18 and others.
2. Mark 1:2: TAGNT tags ἰδοὺ ("look") as absent from NA28 but present in NA27 and every other edition. NA27 and NA28
   normally agree in Mark, so this tag looks wrong. Not rendered here; check a printed NA28.
3. Japanese register: です・ます for a seeker (used here) or the plain である style of most Bibles?
4. Japanese key terms for a seeker: 神 (with a note) for the one God; ことば or 言; 人となって or a bodily word for
   "became flesh" (John 1:14); 「よい知らせ」 or 「福音」; 洗礼 or バプテスマ; ［神の］霊 or 御霊. A native reader decides.
5. Context notes now come from unfoldingWord Translation Notes and Translation Words and MACULA Greek (each note names
   its source); 10 points neither covers stay as "OSS note, not sourced" in mts/oss_notes.json and need a reviewer.
   The checkpoint questions are still model drafts (creed lines quoted from Creeds.json). Who owns them, and are the
   Apostles' and Nicene Creeds the right shared ground truths?
6. The name "Master Translation System".

## Runs of the role pipeline (`runs/`, since 2026-12-04)

**DRAFT, NOT SCRIPTURE**, like everything here. A run folder holds `run.json` (its inputs), `prompts/` and `outputs/` (what each role got and wrote), `log.jsonl` (who, when,
hashes) and the files made from them by `mts/run_report.py`.

| Run | What it is | State |
|---|---|---|
| `Jhn.3.16-21.ja-nagoya` | draft translation into Nagoya speech, Byzantine base text | finished; 12 questions for people; withheld from any page by its own checkers |
| `Jhn.3.14-21.ja-nagoya` | second Nagoya draft, two verses earlier, with the first run's three questions answered by a model's recommendation that no person has confirmed (preface Q12 to Q14) | finished; the editor changed two verses and a new reader called both better; 12 questions. It was withheld for one word, "evil" in 3:19; the project's owner chose 行いが悪だった (`person.json`), a new reader with the Greek called it better, and the hand-over is open, labelled as a machine draft. Deviations are in its `run.json` |
| `Jhn.3.14-21.ja-mikawa-west` | draft into West Mikawa speech from the same source brief | finished; nothing edited by the editor; 12 questions; the same word, the same decision; hand-over open, labelled as a machine draft |
| `Jhn.3.14-21.ja-osaka` | draft into Osaka speech (2026-12-10) from the same source brief, every model role a fresh agent given only its prompt; the reference `dialects/ja-osaka.json` rests on Wikipedia read through a summary and on relayed atlas facts | finished; the editor changed one word (なされた to 行われた, a new reader called it better); 17 questions. **Withheld** by its own gate: the adversarial reader hears 蛇を上げた as making an offering, and the editor left it to a person (D1). Deviations are in its `run.json` |
| `Jhn.3.14-21.ja-osaka.modern` | Osaka again (2026-12-10) in the register "modern mixed" (METHOD.md), on the SBL text, with 神 and the person's answers to the first draft in the profile; every model role a fresh agent given only its prompt | finished; the editor changed nothing; the gate is open, labelled as a machine draft. It stands in the Osaka review set in place of the first Osaka run. Deviations are in its `run.json` |
| `Jhn.3.14-21.ja-nagoya.modern` | Nagoya again, the same way; its source reader wrote the SBL brief that the other two reuse | finished; the editor changed nothing; **withheld** by its own gate on 3:19. The doctrine reader said それなのに adds a contrast to a plain "and"; the K20 M4 Pro master session chose そして (and a spoken なんでかっていうと for というのは and というのも), and a new reader with the Greek called the 3:19 change worse, because the source brief reads that "and" as "and yet". A person chooses |
| `Jhn.3.14-21.ja-mikawa-west.modern` | West Mikawa again, the same way | finished; the editor changed nothing; **withheld** by its own gate on 3:19. The master session chose ［神の］子 in 3:17 (settled: a new reader called it the same), そして for のに in 3:19 and a spoken なんでかっていうと for というのも; the new reader called the 3:19 change worse, as in Nagoya. A person chooses |
| `Jhn.3.16-21.ja-nagoya.commentary` | notes beside the Freedom Bible for a reader in Nagoya | notes the checker did not support are left out |
| `Jhn.3.14-21.ja-mikawa-west.commentary` | notes beside the Freedom Bible for a reader in West Mikawa, with the one local note from `guides/` | 25 written, 21 supported by the checker and kept, 4 left out with the reason |
| `Jhn.3.16-21.ja-nagoya.planted` | TEST ONLY: the same draft with four errors planted, to see which roles find them | `RESULT.md` there |
| `Jhn.3.16-21.ja-nagoya.stopped` | the first start, with share-alike notes in the drafter's input and the NA28 text | stopped for the licence; the reason is in its `run.json`; its draft was not read and is not used |

Narration test (2026-12-05): [NARRATION-TEST.md](NARRATION-TEST.md), Mark 1:9-15 for Nagoya, the narrator in home speech or in standard Japanese. Machine drafts; speakers judge.

Control test (2026-12-05): [CONTROL-TEST.md](CONTROL-TEST.md), the role pipeline against one good prompt on John 3:14-21 for Nagoya, checked by the same roles and scored with BB.

East Mikawa (2026-12-05): [EAST-MIKAWA.md](EAST-MIKAWA.md), the first draft of John 3:14-21 from the sourced East Mikawa reference, beside West Mikawa.

Rerun with editor v2 (2026-12-05): [RERUN-V2.md](RERUN-V2.md), four earlier drafts run again from their first draft with editor version 2 and the number and name checks, old and new finals scored the same way.

Checker noise (2026-12-05): [CHECKER-NOISE.md](CHECKER-NOISE.md). The accuracy checker was given the same prompt six times on two texts; it moved by up to 2 of 38 units. A majority of three halves that; a fixed temperature for Qwen made it steady and wrong. Differences are reported against this from now on.

Back-translator (2026-12-06): [BACK-TRANSLATOR.md](BACK-TRANSLATOR.md). Local Qwen against Claude Sonnet on the same two prompts; Qwen lost the "not" of John 3:20 in 9 of 14 samples, Sonnet in none of 6. The default is the strong model; Qwen is a second voice only.
