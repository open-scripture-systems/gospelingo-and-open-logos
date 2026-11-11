# Japanese word study: what exists, what is open, and what is tagged (2026-11-11)

Purpose: a reader opens any Greek word and sees how Japanese Bibles render it, with every verse, the way the English Word Study already works. This note checks what tools and open texts already exist before building. Sources were read on 2026-11-11 with WebFetch and curl; where a claim could not be verified it says so.

## Summary

- No openly licensed Japanese Bible text is tagged to Strong's numbers or aligned word by word to the Greek or Hebrew. This confirms the earlier proposal note (`research/proposal-open-japanese-bible.md`, 2026-11-10).
- One correction to that note: Door43 does have a few Japanese repositories (2026, CC BY-SA 4.0), but they are near-empty stubs with no Bible text and no alignment. "Door43 has no Japanese resources" should read "Door43 has no usable Japanese resources".
- One addition: eBible.org also publishes the 新改訳 1965 New Testament (jpn1965) as public domain. The earlier note did not list it.
- Every Japanese concordance found is print-only or a plain keyword search. None links a Japanese word to its Greek word.
- So the Japanese word study has to build its own link from the Japanese text to the Greek. This build uses a transparent method: a small seed glossary checked letter for letter against each verse, marked automatic and unchecked.

## 1. Japanese Bible word-study tools

| Tool | What it is | Free? | Japanese word linked to Greek? | Source |
|---|---|---|---|---|
| Bible Hub | No Japanese text or concordance; Japanese pages return 404 | free | no | https://biblehub.com/multi/john/3-16.htm |
| 新改訳 concordances (いのちのことば社): ハンディー・コンコルダンス 聖書新改訳2017 (2021), エッセンシャル聖書コンコーダンス (2001) | Japanese word to verse | print, paid | no | https://ndlsearch.ndl.go.jp/en/books/R100000002-I030796094 (exact record pages not confirmed) |
| 聖書語句大辞典 (教文館, 1992) | Concordance by an NCC Japan committee; which translation it indexes was not confirmed | print, paid | no | https://ndlsearch.ndl.go.jp/en/books/R100000001-I25111035167 |
| 口語訳 concordance (新教出版社, 1978) and 文語訳 concordance (1980) | Japanese word to verse | print | no | https://ndlsearch.ndl.go.jp/en/books/R100000002-I000001399859 , https://ci.nii.ac.jp/ncid/BA56935842 |
| 新共同訳 concordance from キリスト新聞社 | Not found | | | |
| 新聖書辞典 (いのちのことば社, 1985), 新聖書大辞典 (キリスト新聞社) | Bible dictionaries by topic | print, paid | no | https://ndlsearch.ndl.go.jp/en/books/R100000002-I000001786723 |
| Logos / Verbum | Sells 新改訳 2003 and 2017. Forum posts say an older Japanese-Greek reverse interlinear NT made for the Japan Bible Society was discontinued | paid | not today | https://www.logos.com/product/36473/shinkaiyaku-japanese-bible , https://community.logos.com/discussion/comment/1354944 |
| Accordance | Sells 新改訳 | paid | Strong's tagging not verified | https://www.accordancebible.com/product/japanese-shinkaiyaku-new-japanese-bible/ |
| Japan Bible Society search (bible.or.jp) | Keyword and verse search of 聖書協会共同訳, 新共同訳, 口語訳 | free | no | https://www.bible.or.jp/read/vers_search.html |
| Greek-Japanese interlinear | None found in print or online. Closest: 山本廣美, ギリシア語新約聖書 (日本語対訳) 私訳 (2023, print), not confirmed as word by word. Works by 織田昭 and 岩隈直 are dictionaries and grammars | | | https://ndlsearch.ndl.go.jp/en/books/R100000002-I032837256 |
| STEPBible | Shows 口語訳 (JapKougo), but its Japanese words carry no Strong's or vocabulary links | free | no | https://www.stepbible.org/?q=version=JapKougo\|reference=Jhn.1 |
| YouVersion | Reads JA1955, 口語訳, 新共同訳, 新改訳第3版, リビングバイブル and others | free | no | https://www.bible.com/languages/jpn |

## 2. Openly licensed Japanese texts

| Text | Status | Download | Used here |
|---|---|---|---|
| Japanese Freedom Bible (jpnm), full Bible, 2026 draft | Public domain (eBible.org). The notice says it is a translation draft | https://ebible.org/Scriptures/jpnm_usfm.zip , notice https://ebible.org/jpnm/copr.htm | yes, `data/raw/jpnm/` |
| 口語訳 1954/1955 | The Japan Bible Society says its protection period has ended. Two limits: moral rights remain (the text may not be altered), and wording changed in the later revision list is still protected | https://raw.githubusercontent.com/seven1m/open-bibles/master/jpn-kougo.osis.xml ; also CrossWire JapKougo (Public Domain) and a CC0 copy at https://github.com/metastable-void/ja-colloquial . Statement: https://www.bible.or.jp/read/bible_copyright.html | yes, `data/raw/jpn-kougo/` |
| 文語訳: 大正改訳 NT 1917 (1950 printing) with 明治元訳 OT (1953 printing) | CrossWire SWORD module JapBungo v2.0 (2022), "DistributionLicense=Public Domain". The Japan Bible Society's credit line reads ©1887, 1917, 1982 and gives no expiry statement as it does for 口語訳, so its own view is not verified | https://crosswire.org/ftpmirror/pub/sword/packages/rawzip/JapBungo.zip , info https://crosswire.org/sword/modules/ModInfo.jsp?modName=JapBungo ; same text on Wikisource https://ja.wikisource.org/wiki/大正改訳新約聖書 | yes, `data/raw/jpn-bungo/` (NT only) |
| 明治元訳 NT (1880) | Only on Wikisource (1915 and 1904 printings), wikitext with verse templates; no USFM, OSIS or VPL found | https://ja.wikisource.org/wiki/明治元訳新約聖書_(大正4年) | no |
| 新改訳 1965 NT (jpn1965) | Public domain per eBible.org: "The copyright on this New Testament expired on December 31, 2015" | https://ebible.org/Scriptures/jpn1965_usfm.zip , https://ebible.org/jpn1965/copr.htm | not yet; a good next text |
| ラゲ訳 NT 1910 (JapRaguet, Catholic, from the Vulgate) and 電網聖書 (JapDenmo, 2002 draft from the WEB) | Public domain on CrossWire | https://crosswire.org/sword/modules/ModInfo.jsp?modName=JapRaguet , https://crosswire.org/sword/modules/ModInfo.jsp?modName=JapDenmo | no |

## 3. Japanese to Strong's alignment

| Where | Found | Source |
|---|---|---|
| STEPBible-Data | No Japanese files among its 117 files | https://github.com/STEPBible/STEPBible-Data |
| Clear Bible Alignments | Languages: arb, asm, ben, eng, fra, hau, hin, por, rus, spa. No Japanese, none in Open-Bible-TSVs | https://github.com/Clear-Bible/Alignments |
| Door43 / unfoldingWord | 7 Japanese repos (2026, CC BY-SA 4.0), all stubs: for example jpn_tw has two rows with OrigWords empty. No Japanese Bible text, no alignment. Catalog search for lang=ja returns nothing | https://git.door43.org/shower/jpn_tw |
| eBible.org | Strong's-tagged Bibles are marked "w/ Strongs"; no Japanese one is. jpnm and jpn1965 USFM have zero `strong=` attributes (counted) | https://ebible.org/find/ |
| CrossWire | JapKougo, JapBungo, JapRaguet, JapDenmo declare no Strong's (filters: ruby, headings, glosses, footnotes, red letter) | module pages above |
| Biblica Open | Not checked | |

Conclusion: no open alignment exists. Japanese word study must build one, and it should be released as its own open layer, kept apart from the texts.

## How this build finds a rendering

1. Greek: every verse in Mark and John where the Strong's number occurs, from STEPBible TAGNT (`data/ows.sqlite`, tables `word` and `variant_word`), NA28 words plus Byzantine-only words, each verse marked when the word is in one text only.
2. Japanese: the verse in the Freedom Bible, 口語訳 and 文語訳.
3. Seed glossary (`data/ja-seed-glossary.tsv`, 114 Greek words): for each, a few Japanese renderings and their literal spellings, with blockers such as 弟子 so that 子 'son' is not counted inside 'disciple'. A rendering counts in a verse only when one of its spellings is found there, letter for letter; the longest match wins where two overlap.
4. Each verse gets the rendering found, "several found", or "not found". It is automatic and unchecked: a word found in the verse may translate a different Greek word, and a good rendering outside the glossary is missed. Nothing is guessed.
5. `scripts/jpnm_rendering_flags.py` lists Freedom Bible verses where a key term departs from its usual rendering in the same book, as candidate rows for the review (check with a native reader).

The glossary was drafted from common Japanese Bible vocabulary and has not been checked by a native reader yet. That check, and growing it beyond Mark and John, are the next steps.
