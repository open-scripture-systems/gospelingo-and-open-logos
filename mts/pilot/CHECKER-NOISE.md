# How much do the checkers move when nothing changes? (2026-12-05)

**DRAFT, NOT SCRIPTURE. The texts read here are machine drafts.** 機械の下書きです。聖書本文ではありません。

The rerun ([RERUN-V2.md](RERUN-V2.md)) found the same West Mikawa text scored "38 units kept" once and "37 kept, 1 unclear, 1 major
finding" the next time. If the checkers move that much on their own, small differences between drafts mean nothing. This measures
how much.

## What was done

**The accuracy checker, the same prompt six times.** The text is the final text of each run below, with the same back-translation
and the same inputs, byte for byte. The prompt is the stored `05-accuracy-checker.txt` of that run.

| Text | Prompt |
|---|---|
| West Mikawa, John 3:14-21 | `runs/Jhn.3.14-21.ja-mikawa-west.final-v1/prompts/05-accuracy-checker.txt` (sha256 58302aac...) |
| Nagoya, John 3:14-21 | `runs/Jhn.3.14-21.ja-nagoya.final-v1/prompts/05-accuracy-checker.txt` (sha256 eddb2269...) |

- Each prompt was answered by six separate Claude Opus agents: five new answers and the one already recorded in the run.
- The answers are in `noise/<run>/answer-0.json` to `answer-5.json`. `answer-0` is the recorded one.
- `mts/noise.py` counts the spread. It checks every answer with the pipeline's own shape check, without recording it.

**One cheap fix from published practice, tried two ways:**

- **Majority of three answers** (self-consistency, Wang et al. 2022, arXiv 2203.11171: take the most frequent answer of several
  samples). Every set of three from the six answers was taken, 20 sets per text. A unit's status is the one at least two of the
  three give, and a verse has a major finding if at least two of the three put one on it.
- **A fixed temperature.**
  - The Claude agents used here offer no temperature or seed setting, so this could only be tried on the local Qwen
    back-translator.
  - Its server takes a temperature. A seed is left out on purpose, because `mlx_lm.server` serves a seeded request on its own
    (see `mts/ask_model.py`).
  - The same back-translation prompt was sent three times at the usual sampling (temperature 0.7) and three times at temperature 0
    (`noise/qwen-back-translator-temperature.json`).

## Results

**The accuracy checker, same prompt, single answers:**

| Text | Units kept, out of 38 | Verses with a major finding | Findings |
|---|---|---|---|
| West Mikawa | 36 to 38 (38, 38, 37, 37, 36, 37) | 0 in all six | 5 to 8 |
| Nagoya | 37 to 38 (37, 38, 38, 38, 38, 38) | 0 in all six | 6 to 9 |

The units that moved:

| Text | Unit | How often it was not "kept" |
|---|---|---|
| West Mikawa | 3:18 u1 | 4 of 6, "unclear" |
| West Mikawa | 3:19 u1 | 1 of 6, "changed" |
| Nagoya | 3:20 u4 | 1 of 6, "unclear" |

Every other unit got the same status every time.

**Majority of three, from the same answers:**

| Text | Units kept | Verses with a major finding |
|---|---|---|
| West Mikawa | 37 to 38 (range 1, against 2 for single answers) | 0 |
| Nagoya | 38 in all 20 sets (range 0, against 1) | 0 |

**The Qwen back-translator, same prompt** (West Mikawa 3:20, あばかれんように, "so that it is NOT exposed"):

| Sampling | Answers | Kept the negative |
|---|---|---|
| usual (0.7) | three different answers | 1 of 3 |
| temperature 0 | three answers identical, byte for byte | 0 of 3: each says "so that their deeds might be exposed" |

## What it means

- **The accuracy checker itself is fairly steady.** With the same text and the same back-translation it moves by one unit, at most
  two, out of 38. It never produced a major finding in twelve answers.
- **The bigger source of noise is the back-translation.** The West Mikawa major finding in the rerun came from a back-translation
  that dropped the negative in 3:20.
  - The back-translation used here dropped it too. All six checkers saw that and called it the back-translator's mistake, not the
    draft's: "kept".
  - In the rerun, another back-translation with the same mistake led the checker to "unclear" and a major finding.
  - So the same error in the back-translation can be read either way, depending on the prompt it comes in.
- **A majority of three halves the spread** (2 units to 1, 1 to 0), at three times the cost of the checker. That fits what
  self-consistency reports for other tasks.
- **A fixed temperature is not a fix.** At temperature 0 the Qwen back-translator always gives the same answer, and that answer is
  always wrong in 3:20. Being steady is not the same as being right. It only hides that the model is unsure.

## How differences are reported from now on

- **A difference of two meaning units or fewer out of about 38, in one answer each, is within the noise.** Report it as "no
  measured difference". With a majority of three, the band is one unit.
- **A major finding counts as a difference only if it is about a word that the other text does not share,** and the
  back-translation of both texts carries that word the same way. Otherwise check the back-translation first.
- **Read again under this rule:**
  - [CONTROL-TEST.md](CONTROL-TEST.md): 35 against 38 units, and a major finding (the lost "for" of 3:17) about a word only the
    control lacks. That is outside the noise and stands.
  - [RERUN-V2.md](RERUN-V2.md):
    - Nagoya John (37 and 1 against 37 and 1 changed), West Mikawa (38 against 37 and 1 unclear) and Mark standard (21 and 1 in
      both) are within the noise.
    - Mark home (18 kept and 2 major findings against 21 and none) is outside it by units: three units.
    - Of its two major findings, one (no subject for "saw" in 1:10) is about something only the old text lacked, so it counts.
      The other (bare 霊) is about a word both texts share, so it does not count.

## Limits

- **The measure is narrow:** two texts of the same passage, one checker role, one model. Other roles (doctrine reader, adversarial
  reader) were not measured.
- **Six answers is a small sample.** The ranges are what was seen, not bounds.
- **The cost:** a majority of three takes three Opus answers per text, about 140,000 tokens each here. It is worth it before a text
  goes to people, and not for every trial run.
- **No temperature or seed setting was available for the Claude roles here.** The Claude Agent tool used to run the roles has none,
  so the fixed-temperature test covers only the Qwen back-translator.
