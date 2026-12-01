# Hebrew reader feedback, 2026-12-01

A reader of Biblical Hebrew and Aramaic sent six notes on the Hebrew word study and the reader. This file gives each
note a verdict and says what changed. The reviewer and the original text are kept out of this repository.

Verdicts: **done** (in this release), **partly done** (what is in, what is not), **open** (needs data or a decision).

| # | Note | Verdict | What changed or why not |
|---|------|---------|-------------------------|
| 1 | The Forms list splits one form by its cantillation accent, and lists a maqqef form as a separate form. | done | Forms are merged on the letters and vowels only (`ows.hebrew.plain_form`): accents and the maqqef are removed before grouping. |
| 2a | A sense gloss is shown as the meaning of the word (an entry shows "hearing" for a word that means "ear"). | done | The card shows the lexical gloss first and the sense after it ("ear: hearing"), names the word the entry is a sense of, and lists the sibling entries. Telling idiomatic English apart from the word's own meaning for every word is not possible from open data alone. |
| 2b | The Hebrew alignment reads left to right and is hard to follow; read right to left with the English under each word. | partly done | The reader has an "Original word order" option: Hebrew right to left, English under each word. Highlights that move between the English line and the Hebrew words are not built yet. |
| 3 | Transliteration misses qamets hatuf and silent shewa, and aleph and ayin look alike. | done | Reader letters now come from `hebrew-transliteration` (MIT, pinned 2.11.0, SBL style): for example bə·ʾoz·nay and ša·ʿar. Qal perfects are passed with `qametsQatan: false` because the library's word list misreads them. A run over all 113,378 forms gave 1 error. |
| 4 | Aramaic words are labelled Hebrew, and Aramaic and Hebrew forms of one word are shown as unrelated. | done | The word class line says Hebrew or Aramaic. A relation line links an Aramaic entry to the Hebrew word it renders (for example the Aramaic words for "earth" link to the Hebrew one), and "Other entries" lists the twins. Source: TBESH relations. |
| 5 | Show part of speech, and related words from the same root (a noun and its verb). | partly done | Part of speech is shown. Root families across different Strong's numbers are not in TBESH; they need another open source (OpenScriptures HebrewLexicon and STEPBible's coming lexicon are the first to check). Not shipped. |
| 6 | Glosses keep Hebrew order ("in ears their"). | done | Form glosses are put in English order: a possessive suffix moves before its noun and the Aramaic article moves to the front (`ows.hebrew.english_order`). |

## Open

- Synced highlights between the English and the Hebrew words in the reader (2b).
- Root families across Strong's numbers (5): search open lexicons first, then decide.

## Sources

- TBESH (STEPBible, CC BY 4.0): gloss, word class and relation columns only. The "Meaning" column is not used.
- hebrew-transliteration (MIT), pinned in `scripts/translit/package.json`.
