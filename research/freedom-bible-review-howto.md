# How to review a Freedom Bible suggestion (for Kentaro)

The easiest way: the review page (private claude.ai artifact, built from `frontends/jpnm-review/`) shows each row with the Greek word by word, the five checks below, and Keep, Fix or Drop buttons. Start with Mark 1.

AI drafted every row. A row is ready to send only after a person has done the steps below. Mark 1 takes about 10 minutes.

## What was done, in plain words
1. Three texts were downloaded: the Japanese Freedom Bible (jpnm) from eBible.org, the Byzantine Greek (Robinson-Pierpont, the text Michael Johnson named as master), and the 口語訳 1955.
2. A script lined them up verse by verse in `data/jpnm-review/`. One file per chapter. Each verse has four lines:
   - `GRK`: the Greek. Every word is followed by its Strong's number and grammar code.
   - `JPNM`: the Freedom Bible. This is the text under review.
   - `KOUGO`: 口語訳, only for comparison. It follows a different Greek text, so it can differ.
   - `WEB`: the World English Bible, Johnson's own English translation. It mostly follows the Byzantine text.
3. An AI reviewer read each chapter, Greek word against Japanese, and wrote down only checkable problems: something missing, something added, a wrong word, a wrong name or number, a typo. No style opinions.
4. A second pass re-read the rows and dropped weak ones. The rows are in `research/freedom-bible-suggestions-mark.md`.

## Why most rows say "follows the critical text"
There are two main families of Greek New Testament text. The Byzantine text is what most later manuscripts have (the KJV family is close to it). The critical text (Nestle-Aland) is what the 口語訳, 新改訳 and ESV follow. They differ by a few words in many verses. The Freedom Bible says it follows the Byzantine text, but in many places its Japanese matches the critical text instead. Those places are most of the rows.

## How to check one row (example: Mark 1:2)
1. Open `data/jpnm-review/MRK-01.md` and find `## MRK 1:2`.
2. Read the row's reason. It names a Greek word and a number: εμπροσθεν σου, G1715.
3. Find `1715` in the GRK line. It is there, at the very end of the verse. So the Greek has it.
4. Look up what G1715 means: open Word Study on the site, or biblehub.com/greek/1715.htm. It means "before, in front of".
5. Read the WEB line. It ends "who will prepare your way before you". So the English has it too.
6. Read the JPNM line: 彼はあなたの道を整える。 There is no 前に in that sentence. So the Japanese is missing it. The row is right.
7. Read the "better reading" out loud in Japanese: 彼はあなたの前に、あなたの道を整える。 Ask: is it natural, and does it change only what is needed? This step is yours. You read Japanese; the AI's Japanese is the weakest part.
8. Decide: keep, fix the Japanese, or drop.

## Three quick tests that catch a bad row
- The Strong's number in the reason is not in the GRK line. Drop the row.
- WEB and KJV both read like the current Japanese. Do not send it as a correction. Ask Johnson as a question instead (this happened at Mark 1:23 and 1:38).
- The better reading sounds stiff or changes more than the reason covers. Fix the Japanese or mark it for a native reader.

## What to send, and how much
- Send a few rows at a time, the ones where the Greek and the WEB both disagree with the Japanese. Those are the easiest for Johnson to confirm.
- Add rough English in brackets after each Japanese line, since Johnson's friend is the translator and he may not read Japanese.
- Wait for his answer before sending more. His answer on format and on the WEB question decides how the rest of Mark is sent.

## Confidence labels
- `high`: the Greek plainly has or lacks the words, and the fix is small.
- `medium`: probably right, but a translator could defend the current wording.
- `check-with-a-native-reader`: the Greek point is fine but the Japanese needs a native ear.

## Edition check (added 2026-11-11)
`scripts/jpnm_evidence.py` checks each row's "follows the critical text" claim against STEPBible TAGNT, which marks each Greek word's editions. Mark: 45 rows make that claim; 34 are confirmed at a cited word; 11 are not, mostly word-order claims (10:19, 10:34) and verb-number claims (3:19) that TAGNT does not track. The page labels each row.

## Rebuilding
`bash scripts/fetch_data.sh` (downloads), `python3 -I scripts/jpnm_review_table.py MRK JHN` (verse tables), `python3 -I scripts/jpnm_suggestions.py MRK JHN` (suggestion files), `python3 -I scripts/jpnm_evidence.py MRK` (edition check and page data).
