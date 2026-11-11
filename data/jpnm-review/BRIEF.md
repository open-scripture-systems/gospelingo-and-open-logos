# Reviewer brief: Japanese Freedom Bible (jpnm) against the Byzantine Greek

You review ONE chapter file in this folder (for example `MRK-01.md`). Each verse has:
- `GRK`: Robinson-Pierpont Byzantine Greek, each word followed by its Strong's number and parsing. This is the master text. Do not judge jpnm by the Nestle-Aland / critical text; where Byzantine and critical texts differ, Byzantine wins.
- `JPNM`: the Freedom Bible text under review (footnotes shown as `JPNM-NOTE`).
- `KOUGO`: 口語訳 1955, only a cross-check. It follows a critical text, so it can differ from the Byzantine text; never treat a difference from KOUGO as an error by itself.

Read every verse, Greek word by word against the Japanese. Flag ONLY real, checkable issues:
1. `omission`: a Greek word, phrase or clause in GRK with no counterpart in JPNM (ordinary Japanese dropping of pronouns, articles, και/δε, or historic-present smoothing does NOT count).
2. `addition`: Japanese content with no basis in GRK (ordinary explicit subjects or objects that Japanese grammar needs do NOT count), including readings that follow the critical text against the Byzantine.
3. `mistranslation`: wrong word sense, wrong tense/voice/mood/number/person where it changes meaning, wrong subject or object, singular/plural errors that matter.
4. `name-number`: wrong proper name, place, number, or unit.
5. `key-term`: an inconsistent or wrong rendering of a key term (愛 G25/G26/G5368, 真理 G225, 主 G2962, 神の国 G932+G2316, 人の子 G5207+G444, 福音 G2098, 罪 G266, 信仰/信じる G4102/G4100, 弟子 G3101, etc.).
6. `typo`: typo, wrong kanji, broken punctuation or quotation marks, duplicated or garbled text, half-width/full-width mistakes, a footnote that states something false about the Greek.

Do NOT flag: style, register, word order, a legitimate translation choice you would have made differently, honorific level, or theology. No commentary. If unsure whether something is an error, either leave it out or mark it `check-with-a-native-reader`.

Confidence:
- `high`: the Greek plainly requires the change and the fix is unambiguous (e.g. a clause is missing, a number is wrong, an obvious typo).
- `medium`: likely an error, but a defensible translation choice cannot be ruled out.
- `check-with-a-native-reader`: depends on Japanese nuance or naturalness.

Before you finish, re-check every finding a second time against GRK and delete any that does not hold. Fewer solid rows beat many weak ones. A clean chapter may have few findings; that is fine.

Output: write a JSON Lines file `findings/<BOOK>-<CH>.jsonl` in this folder (for example `findings/MRK-01.jsonl`), one object per line:
{"book":"MRK","chapter":1,"verse":2,"category":"omission","current":"<EXACT substring copied from the JPNM line, long enough to locate, usually a phrase or the sentence>","better":"<the replacement for exactly that substring>","reason":"<one line in plain English citing the Greek word(s) with Strong's number, e.g. 'ευθεως (G2112) is untranslated'>","confidence":"high"}

Rules for the fields: `current` must be copied character for character from the JPNM line (it will be checked by script). `better` must be natural Japanese in the same style (plain だ/である style, same vocabulary as the surrounding text) and change only what is needed. `reason` is one sentence, facts only, with Strong's numbers as G####. No em dashes or en dashes anywhere. If the chapter has no findings write an empty file.

Your final message: the count of findings by confidence and the 3 most important ones, nothing else.
