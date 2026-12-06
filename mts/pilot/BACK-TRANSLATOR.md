# Which back-translator? Local Qwen or a strong model (2026-12-05 and 06)

**DRAFT, NOT SCRIPTURE. The texts back-translated here are machine drafts.** 機械の下書きです。聖書本文ではありません。

[CHECKER-NOISE.md](CHECKER-NOISE.md) found that the back-translation moves the checking more than the accuracy checker itself does. So
the back-translator is now chosen on evidence. The rule from the master session was: the cheapest choice whose spread stays within
2 meaning units. It turned out that the spread alone is not enough, because the local model was steady in its units and often
wrong in the one place that matters.

## What was compared

The same two blind back-translation prompts (the numbered Japanese lines only), for the final texts of two runs:

| Text | Prompt |
|---|---|
| Nagoya, John 3:14-21 | `runs/Jhn.3.14-21.ja-nagoya.final-v1/prompts/04-back-translator.txt` |
| West Mikawa, John 3:14-21 | `runs/Jhn.3.14-21.ja-mikawa-west.final-v1/prompts/04-back-translator.txt` |

| Back-translator | Samples per text | How |
|---|---|---|
| (a) Local Qwen3.5-9B, 4-bit | 7 (one recorded earlier, six new) | `mlx_lm.server` on the M4 Pro, the usual sampling (temperature 0.7, as `mts/ask_model.py` sends) |
| (b) Claude Sonnet | 3 | separate agents |

- **Majority of three** for each model: every set of three samples. For each line, the version whose negative count most of the
  three share.
- **Errors against the source** (`mts/bt_compare.py`): for each line, the English negative words against the Greek negators of
  that verse (STEPBible TAGNT, by Strong's number). This is the error a script can see in a blind back-translation: a lost or added
  "not". Every flagged line was read by hand; all were real errors.
- **Meaning units:** the accuracy checker (Claude Opus) read each text once with a Sonnet back-translation in its prompt. Earlier,
  with a Qwen back-translation, it had read the same texts six times ([CHECKER-NOISE.md](CHECKER-NOISE.md)).

All samples and results: `noise/bt/nagoya/`, `noise/bt/west/` (`RESULT.json`, `qwen-timing.json`).

## Results

**Errors against the Greek** (the Greek of John 3:14-21 has 8 negators in five verses):

| Back-translator | Nagoya: samples with an error | West Mikawa: samples with an error | Where |
|---|---|---|---|
| Qwen, single | 4 of 7 | 5 of 7 | every error is 3:20: "so that their deeds might be exposed" for 暴かれんように / あばかれんように, "might NOT be exposed" |
| Qwen, majority of 3 | 22 of 35 sets | 30 of 35 sets | the same line |
| Sonnet, single | 0 of 3 | 0 of 3 | |
| Sonnet, majority of 3 | 0 of 1 | 0 of 1 | |

A majority does not save Qwen here: the wrong answer is the more common one, so the vote picks it. The earlier test at temperature 0
(CHECKER-NOISE.md) gave the same wrong line three times out of three.

**Meaning units kept** (accuracy checker, out of 38):

| Back-translation in the prompt | Nagoya | West Mikawa |
|---|---|---|
| Qwen (six checker answers, CHECKER-NOISE.md) | 37 to 38 | 36 to 38 |
| Sonnet (one checker answer) | 38, no major finding | 38, no major finding |

The meaning-unit count stays within 2 with either back-translator. That is why the spread alone would have picked Qwen. The checker
mostly reads Qwen's lost "not" as the back-translator's mistake, not the draft's (six of six times in CHECKER-NOISE.md). But in the
rerun it read the same kind of error as a major finding once. A back-translation that is wrong more often than right in a line
makes the checker's job a coin toss there.

**Cost and time** (one back-translation of eight verses):

| | Qwen, local | Sonnet, agent |
|---|---|---|
| Time | 13 to 23 s (median about 15 s), after about a minute to load the model | about 15 s |
| Tokens | about 800 in, 530 to 840 out, on this computer, no account | about 88,000 per answer, counted by the agent harness; most of it is the agent's own start-up, not the prompt |
| Other | 6 to 9 GB of memory while loaded; the Mac warned of memory pressure once with two runs open | none on this computer |
| Shape refusals | 17 in the reruns (it writes the line number as a number) | none |

## Decision

**The default back-translator is the strong model (Claude Sonnet), one answer.**

- It is the cheapest choice that keeps the meaning-unit spread within 2 and makes no error against the source in the samples here
  (0 of 6).
- Qwen is cheaper but fails the second test: 9 of 14 samples lost the same "not", and a majority of three did not fix it.

**In the code:** `mts/ask_model.py` no longer lists the back-translator in `LOCAL_OK`.

- A local model is refused for every role unless `--any-role` is given, and the log then says it is not a measured local role.
- Qwen stays useful as a second voice, in a run folder of its own, as `docs/mts/local-qwen.md` describes. Its answers are a
  different model family, and that is worth having beside the main back-translation, not in its place.

## Limits

- Two texts of one passage, and one place (3:20) where Qwen fails. Another passage may fail elsewhere or nowhere.
- The script sees negatives only. A back-translation can also turn who-does-what round or drop a name; those were not counted here.
- Three Sonnet samples per text: zero errors in six is good evidence for this line, not a rate.
- The token figure for Sonnet includes the agent start-up. A plain model call would be far smaller, but it is not available on this
  computer while the claude CLI is logged out (item 4).
