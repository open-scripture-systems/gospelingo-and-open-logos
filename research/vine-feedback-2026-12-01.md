# Hebrew reader feedback, 2026-12-01

A reader of Biblical Hebrew and Aramaic sent six notes on the Hebrew word study and the reader. This file gives each
note a verdict and says what changed. The reviewer and the original text are kept out of this repository.

All six notes are done. They went live on 2026-12-01 in two releases (PR 35, then PR 36 for 2b and 5).

| # | Note | Verdict | What changed or why not |
|---|------|---------|-------------------------|
| 1 | The Forms list splits one form by its cantillation accent, and lists a maqqef form as a separate form. | done | Forms are merged on the letters and vowels only (`ows.hebrew.plain_form`): accents and the maqqef are removed before grouping. |
| 2a | A sense gloss is shown as the meaning of the word (an entry shows "hearing" for a word that means "ear"). | done | The card shows the lexical gloss first and the sense after it ("ear: hearing"), names the word the entry is a sense of, and lists the sibling entries. Telling idiomatic English apart from the word's own meaning for every word is not possible from open data alone. |
| 2b | The Hebrew alignment reads left to right and is hard to follow; read right to left with the English under each word. | done | The reader has an "Original word order" option: Hebrew right to left, English under each word, and the English sentence under the verse. Pointing at or tapping a word lights it in both lines, and tapping a word in the English sentence opens the Hebrew word it renders. |
| 3 | Transliteration misses qamets hatuf and silent shewa, and aleph and ayin look alike. | done | Reader letters now come from `hebrew-transliteration` (MIT, pinned 2.11.0, SBL style): for example bə·ʾoz·nay and ša·ʿar. Qal perfects are passed with `qametsQatan: false` because the library's word list misreads them. A run over all 113,378 forms gave 1 error. |
| 4 | Aramaic words are labelled Hebrew, and Aramaic and Hebrew forms of one word are shown as unrelated. | done | The word class line says Hebrew or Aramaic. A relation line links an Aramaic entry to the Hebrew word it renders (for example the Aramaic words for "earth" link to the Hebrew one), and "Other entries" lists the twins. Source: TBESH relations. |
| 5 | Show part of speech, and related words from the same root (a noun and its verb). | done | Part of speech is shown. A "Words from the same root" box lists up to eight other words filed under the same BDB root, each with its part of speech, names last (for example the noun for peace with the verb "to complete"). Source: Open Scriptures Hebrew Bible lexical index (CC BY 4.0). |
| 6 | Glosses keep Hebrew order ("in ears their"). | done | Form glosses are put in English order: a possessive suffix moves before its noun and the Aramaic article moves to the front (`ows.hebrew.english_order`). |

## Open

None of the six. Telling idiomatic English apart from a word's own meaning for every word (2a) is still beyond what open data gives.

## Sources

- TBESH (STEPBible, CC BY 4.0): gloss, word class and relation columns only. The "Meaning" column is not used.
- Open Scriptures Hebrew Bible lexical index (CC BY 4.0), pinned in `scripts/fetch_data.sh`: root grouping, Strong's numbers and part of speech only.
- hebrew-transliteration (MIT), pinned in `scripts/translit/package.json`.
