# Reading mode for learners of Bible Japanese: proposal (nothing built)

Date: 2026-12-01. A proposal only. No code, no build and no page was changed. "Read" means a file or page read
today; "measured" means a command run today on this Mac. Repo files were read from `origin/main` (commit 94fc114,
2026-11-30) unless a line says "this checkout" (branch `kougo-strongs-alignment-draft`).

## Recommendation in one paragraph

Most of a reading mode is already in the Study Workspace. Do not build a reader, a furigana engine or a dictionary.
Add one small panel, a **verse card**, that shows one verse piece by piece (Japanese piece, reading, English, the
Greek or Hebrew word behind it) and a short word list under it, and ship it first for **four starter verses
only**, with every piece checked by a person. Widen to other verses later, as the alignment review goes on.

## What already exists in the Workshop

| Piece | State | Source |
|---|---|---|
| Kougo-yaku text with a reading on every kanji run, all 66 books | Live | `scripts/build_workspace.py` lines 6 and 157; live file `workspace/data/t/kougo/Gen/1.json` returned `["神","かみ"]` (measured). Source file has 278,970 readings, 5,201 distinct (measured, this checkout) |
| Furigana on and off | Live | `frontends/workspace/app.js` lines 744 and 785; `app.css` line 334 |
| Search by reading (めぐみ finds 恵み) | Live | `frontends/workspace/search.js` lines 3 and 33 |
| Japanese word linked to its Greek word, New Testament | Live behind the "unverified alignment" switch, off on every load | `app.js` lines 5 to 7 and 289 to 310; live `workspace/data/align/Jhn/3.json` says `"status":"unverified"` (measured) |
| English (BSB) words that render each Greek word | Live | `SOURCES.md`, row "Berean translation tables"; `panels.js` line 152 |
| Greek word card: form, lemma, gloss, katakana reading | Live | `frontends/workspace/wordmenu.js`, `kana.js` |
| Reading plan a teacher shares as a link or file | Live | `frontends/workspace/readplan.js` lines 1 to 4 |

Missing today: the reading and meaning of the Japanese word itself when it is tapped, a piece by piece view, a word
list for a passage, and any link from Old Testament Japanese to Hebrew (the draft alignment is New Testament only,
`app.js` line 183).

## What exists outside (searched 2026-12-01)

| Thing | Licence | Reuse? |
|---|---|---|
| Babel: Multilingual Bible (iOS; EN, JA, ZH, Greek, Hebrew side by side, tap a word to light its matches, furigana switch). The closest product found. https://apps.apple.com/us/app/babel-multilingual-bible/id6824765895 | Closed app | No. Shows the idea is wanted. It teaches no word list and gives no readings card. Not installed or tested |
| LDS Quad / Gappon (line by line JA and EN with furigana) https://apps.apple.com/us/app/japanese-lds-quad/id1178952951 ; Japanese English Audio Bible; Equipd Bible | Closed apps | No. Readers, not learning tools |
| "The Word of God Meets Japanese" (30 verses with furigana and Christian word lists) on https://sakitonihongo.aweb.page (page found by search on 2026-12-01) | A course, not data (price and terms not checked) | No. Closest in shape to the starter set proposed here |
| JMdict, Japanese to English dictionary. https://www.edrdg.org/edrdg/licence.html (read: CC BY-SA 4.0); JSON form https://github.com/scriptin/jmdict-simplified (CC BY-SA 4.0) | CC BY-SA 4.0, share-alike | Yes, for version 2, in its own files like the ULT and UST (`SOURCES.md`, Decisions). Not needed for version 1 |
| JmdictFurigana https://github.com/Doublevil/JmdictFurigana | CC BY-SA, same as JMdict | No. Its README says it is for single words and discourages use over whole sentences. Our text already carries readings |
| JLPT levels: Jonathan Waller's lists, as packaged in https://github.com/stephenmk/yomitan-jlpt-vocab (README: CC BY source; repo CC BY-SA 4.0) | CC BY / CC BY-SA 4.0 | Maybe, version 2: a level tag on a word. JLPT publishes no official list, so levels are a guide |
| Word splitting: Sudachi https://github.com/WorksApplications/sudachi.rs (Apache-2.0), kuromoji.js https://github.com/takuyaa/kuromoji.js (Apache-2.0, last push 2023) | Apache-2.0 | Sudachi at build time for version 2. Nothing in the browser. Dictionary licences inside each tool were not read |
| Pop-up dictionaries: Yomitan https://github.com/themoeway/yomitan , 10ten https://github.com/birchill/10ten-ja-reader | GPL-3.0 | Not as code (GPL does not fit the MIT repo). They already work on our pages for a learner who has one installed, because the text is real text |
| ejdict-hand, English to Japanese https://github.com/kujirahand/EJDict | Public domain (README) | Yes, for the reverse case, version 2 |

Not found: any open tool or data set that teaches Bible vocabulary to learners of Japanese, and any open
frequency list with a clear licence (the Leeds list repo shows no licence).

## Version 1: the verse card

1. **Verse card panel.** One verse cut into pieces, one row per piece: Japanese, reading, English, and the Greek or
   Hebrew word with its gloss. A tap on a row opens the Word Study that already exists.
2. **Word list** under the card: five words of that verse, with reading and meaning.
3. **Starter set:** Genesis 1:1, Romans 6:23, John 3:16, Matthew 6:9, each with one note on what a Japanese listener hears.
   A reading plan link (existing feature) can carry the four weeks.
4. **Readings switch:** reuse the existing one. No new control.
5. **Both directions on one card.** The card shows Japanese and English side by side, and the interface language
   switch already exists, so a Japanese reader sees the BSB wording, the Japanese and the Greek on the same card.
   A separate "learn Bible English" mode (English word meanings from ejdict-hand, pronunciation) is version 2.

Not in version 1: tapping any word in any chapter. That needs the alignment reviewed (New Testament), a Hebrew
alignment that does not exist (Old Testament), and JMdict for words with no Greek behind them.

**Reused:** Kougo-yaku text and readings, BSB, STEPBible glosses (CC BY 4.0, `NOTICE.md`), the draft links as a first
draft for the three New Testament verses, Word Study, the reading plan, the design system (`design/README.md`,
`ows-` components, header controls). **New:** one data file for the four verses (pieces, word list, insight, each
with a "checked by" name), one panel (about 300 lines of JavaScript), strings in `frontends/i18n/ja.json`, tests.
**Size:** about three to five days of lane work, plus about one hour of Kentaro's time to check roughly 60 pieces.

## Risks

- **Readings are per kanji run, not per word.** John 3:16 in the source is `ひとり<w gloss="こ">子</w>`, so a card
  built by joining parts would read ひとりこ; the word is read ひとりご (measured, this checkout:
  `data/raw/jpn-kougo/jpn-kougo.osis.xml`). The verse text is never changed (moral rights,
  `research/japanese-phase-2-plan.md`, Risks). The card's word readings are a separate hand-checked field.
- **Alignment is a machine draft.** 7,955 verses; 72.9% of Greek words linked; no link checked by a person
  (`research/japanese-strongs-plan.md`, lines 7 and 51). Its pieces are also not learner pieces: John 3:16 splits
  ひとり and 子 into two links, and Matthew 6:9 links 御名 to two Greek words (measured, this checkout:
  `data/kougo-align/kougo-nt-alignment.jsonl`). So version 1 uses it only as a draft for a person to correct.
- **Word splitting.** Japanese has no spaces and the source segments are not words (`["とを",""]`,
  `["された。",""]` in the live Genesis 1 file). Version 1 avoids the problem with hand-cut pieces.
- **Old Japanese.** The Kougo-yaku is 1954 wording (われら, 賜わった). A learner should be told; a church may read
  another translation, and no modern licensed text can be used (`research/japanese-phase-2-plan.md`).
- **Share-alike.** JMdict in version 2 would be the second share-alike source and needs Kentaro's yes.

## The one decision

Start with four starter verses, checked by hand (recommended), or wait until the alignment review allows
tap-any-word across the New Testament.

**Decided (Kentaro, 2026-12-01): start with the four verses.**

## Status, 2026-12-01 (branch `verse-card`, not released)

Built: the panel (`frontends/workspace/vcard.js`), the four cards (`frontends/workspace/cards.json`), styles from the
tokens (`frontends/workspace/app.css`), tests (`tests/test_cards.py`). The public site build leaves the panel out
unless it is named (`scripts/site_parts.py`, `HELD_VCARD`, `--with vcard`). Every card is a draft: `checked_by` is
empty, so the panel shows the draft notice. The word numbers behind each piece started from the machine alignment
and were set by hand to follow the pieces; no person has checked them. Genesis 1:1 was linked by hand to the Hebrew.
The Japanese text of each "What a Japanese listener hears" note is a first draft.

