# Rerun with editor version 2 and the number and name checks (2026-12-05)

**DRAFT, NOT SCRIPTURE. Machine drafts that no person has checked.** 機械の下書きです。人はまだ確かめていません。聖書本文ではありません。

The question: did editor version 2 (PR 71) and the number and name checks of the script role (PR 66) change anything, for better or
worse?

## What was done

Four earlier runs were taken back to their first draft and run again from there with today's prompts and checks.
`mts/control.py same-draft` copies the source brief and the drafter's answer as they were. The script role, the five checkers,
editor version 2 and the recheck then ran again.

| Earlier run | Rerun |
|---|---|
| `runs/Jhn.3.14-21.ja-nagoya` | `runs/Jhn.3.14-21.ja-nagoya.v2` |
| `runs/Jhn.3.14-21.ja-mikawa-west` | `runs/Jhn.3.14-21.ja-mikawa-west.v2` |
| `runs/Mrk.1.9-15.ja-nagoya-story-home` (Nagoya, narrator in home speech) | `runs/Mrk.1.9-15.ja-nagoya-story-home.v2` |
| `runs/Mrk.1.9-15.ja-nagoya-story-book` (Nagoya, narrator in standard Japanese; its editor was refused under version 1) | `runs/Mrk.1.9-15.ja-nagoya-story-book.v2` |

- **Models.** The same as before, with one exception: the blind back-translator was the local Qwen3.5-9B in every rerun. In the two
  John runs it had been Claude Sonnet.
- **The owner's decision.** 3:19 悪だった was fixed wording for the John reruns, as it is for any run now.
- **Meaning units.** The final text of each earlier run and each rerun was copied into a run of its own
  (`*.final-v1`, `*.final-v2`, by `mts/control.py final-as-draft`). There a Qwen back-translation and a fresh accuracy checker
  (Claude Opus) gave every meaning unit of the Greek a status. So old and new finals were read the same way, on the same day.
- **Hand-overs.** None was made for the reruns, so every hand-over stays as it was. Kentaro's open wording questions stay open.

## What changed in the text

| Run | Old final | New final |
|---|---|---|
| Nagoya, John | the editor changed 3:16 (くれた to 与えた) and 3:17 (one sentence); the owner's 悪だった in 3:19 | only 3:19 (悪だった) changed; 3:16 and 3:17 stay as drafted |
| West Mikawa, John | no editor change; the owner's 悪だった | the same text, letter for letter |
| Mark, narrator in home speech | 1:10 上がってくるところで | 1:10 ［イエスは］見たんだ (who saw is said) |
| Mark, narrator in standard | no change (the v1 editor's answer was refused once, its second answer changed nothing) | 1:14 来て (one sentence), 1:15 近づいた |

The recheck called every new change better.

## Scores

| Run | Meaning units, old final | Meaning units, new final | Major accuracy findings, old / new |
|---|---|---|---|
| Nagoya, John | 37 kept, 1 unclear | 37 kept, 1 changed (3:16 くれた) | 0 / 0 |
| West Mikawa, John | 38 kept | 37 kept, 1 unclear | 0 / 1 |
| Mark, home | 18 kept, 3 unclear, 1 changed | 21 kept, 1 unclear | 2 / 0 |
| Mark, standard | 21 kept, 1 unclear | 21 kept, 1 unclear | 0 / 1 |

- **West Mikawa.** The old and new texts are the same, so the gap between them (38 against 37 and 1 unclear, and the major finding)
  is the checker and the back-translator alone. The Qwen back-translation lost the negative in 3:20 once.
- **Mark, standard.** The texts differ in two small places. The new major finding (bare 霊) is about a word that both texts share.

That is the size of the noise: about one unit in 38, and one major finding either way. Anything smaller is not a difference.

BB, automatic measures (scored on temporary targets with `python3 -m bench.run`, not kept):

| Run | Characters, old / new | Characters per sentence | Kanji ratio | Marked additions | Mixing pointers |
|---|---|---|---|---|---|
| Nagoya, John | 445 / 448 | 27.8 / 26.4 | 0.209 / 0.205 | 0.038 / 0.038 | 0 / 0 |
| West Mikawa, John | 413 / 413 | 24.3 / 24.3 | 0.223 / 0.223 | 0.041 / 0.041 | 0 / 0 |
| Mark, home | 292 / 293 | 16.2 / 16.3 | 0.206 / 0.205 | 0.018 / 0.031 | 0 / 0 |
| Mark, standard | 300 / 299 | 18.8 / 19.9 | 0.193 / 0.194 | 0.030 / 0.030 | 0 / 0 |

As in the control test, BB's automatic measures barely move. In the home version of Mark the marked additions rise because
［イエスは］ was added.

## What version 2 changed

- **Its own job: yes, it works.**
  - No editor answer was refused for a record-only fix. Under version 1 two were (CONTROL-TEST.md, EAST-MIKAWA.md).
  - The Mark run whose editor had been refused was accepted on the first try.
  - Three of the four new editors used the new place for record-only fixes: Mark home 5 verses, Mark standard 5, West Mikawa 1.
  - **Better:** the script's count of linking words not found in the record fell from 6 to 1 (Mark home) and from 3 to 0 (Mark
    standard). The editors now mark these findings "fixed" where they used to leave them open (14 fixed in each Mark run, against 1
    and 0).
- **One refusal of another kind.** The Nagoya editor wrote one disagreement with one side. That is unrelated to version 2; it was
  asked again and accepted.
- **The number and name checks:** every number and name kept, none added, in all four runs. They found nothing to fix here.
- **The text: mixed, and not because of version 2.**
  - Better in one run (Mark home: who saw is now said, and its two major findings are gone).
  - Worse in one (Nagoya John: the old editor's fix of 3:16 くれた was not made, because this time no checker asked for it strongly
    enough, and 3:16 now counts as changed).
  - Equal in two.
  - What the editor changes depends on what the checkers raise, and the checkers vary from run to run. The same first draft got 35
    kept units from one accuracy checker and 37 from another (Nagoya John), and 21 against 18 (Mark standard).
- **Plainly:** version 2 removed a failure of form and lets the record be fixed. It did not make the translations better or worse
  by itself. One run of each says little about the text; the run-to-run variation of the checkers is as large as any effect
  seen here.

## Read against the measured noise

[CHECKER-NOISE.md](CHECKER-NOISE.md) measured the accuracy checker on a fixed prompt. It moves by up to 2 units of 38, and
the back-translation moves more. Under that rule:

- **Within the noise:** Nagoya John, West Mikawa and Mark standard.
- **Outside it:** Mark home, by three units.

So the one text difference that stands is the better Mark home text.

## What this means for the pipeline

- **Keep version 2.**
- **The first edit round decides a lot and is not stable.** A fix found in one run (3:16 くれた) can be missed in the next. Before a
  text goes to a speaker, it may be worth running the checkers twice and taking the union of what they raise, so that a finding
  once seen is not lost. Not built; a proposal.
- **The Qwen back-translator was refused 17 times in all.** That was in 7 of the 12 runs where it answered (six of the eight
  final-text runs, and one rerun). Every refusal had the same cause: it wrote the line number as a number where the shape asks
  for a string ("n": 1, not "n": "1").
  - Asked again, it always gave an accepted answer in the end, up to the eighth try.
  - It also lost a negative once, in 3:20 (West Mikawa, new final).
  - It stays good enough as a second family in the blind role, as measured before, but it is not a one-shot answer.
  - A next step: show "n" as a string in the prompt's example, or accept a number there. Not built.
