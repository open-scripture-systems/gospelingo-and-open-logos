# Japanese site, phase 2: a Japanese translation ring (plan only, not started)

Date: 2026-11-13. Phase 1 (Japanese interface, one strings file) is in `frontends/i18n/ja.json` and
`scripts/build_site.py`. This file is the plan for phase 2. Nothing below is built.

Background and licences: hub file `docs/research/japan-bible-tools-and-reach-2026-11-13.md`.

## Goal

In Japanese mode, show how each Greek or Hebrew word is carried into Japanese, the same way the rings show it
for English. A Japanese reader should not need English to use Word Study, the Word Wheel or the Reader.

## What can be published

| Text | Use | Why |
|---|---|---|
| 口語訳 (NT 1954, OT 1955) | Yes, whole text | The Japan Bible Society says the copyright term has ended. Moral rights remain: show the text exactly, no corrections. Already in `data/raw/jpn-kougo` (seven1m/open-bibles, public domain). |
| 文語訳 (1887, 1917) | Possible later | Public domain, but classical Japanese. Low value for most readers. |
| 新改訳2017, 聖書協会共同訳, 新共同訳 | No | Quotation only (JBS: 250 verses per site, URL reported; 新改訳 needs an application). Not usable as a ring. |
| フリーダム・バイブル (jpnm) | Not yet | Public domain, but a draft under review. Revisit when eBible marks it stable. |

So the ring is 口語訳 only at first.

## The gap: word alignment

No open Japanese text is aligned word by word to Greek or Hebrew, and no open Japanese Bible has Strong's numbers.
The ring needs, for every Greek or Hebrew word, the Japanese word or phrase that carries it. That has to be made.

## Steps

1. **Verse-level first (small, no alignment needed).** Show the 口語訳 verse beside the English in the Reader, in
   the Word Wheel's "Every occurrence" table and in Word Study's verse lists. This is honest, fast, and useful on
   its own. Check verse numbering against the BSB (Psalm titles, 3 John, Revelation 12:18, Malachi 4).
2. **Segment the Japanese.** Japanese has no spaces. Split 口語訳 into words with a morphological analyzer
   (MeCab with UniDic, or Sudachi) and keep the dictionary form of each content word. The 口語訳 file carries
   furigana (`<w gloss="...">`), which helps the analyzer with readings.
3. **Draft alignment by machine.** Align Greek and Hebrew lemmas to Japanese dictionary forms with a statistical
   aligner (eflomal or fast_align) trained on all 31,000 verses, with the English alignment the site already has
   as a pivot to break ties. Keep a confidence score per link.
4. **Label it as a draft.** Every Japanese ring and count says 下書き (machine alignment, not reviewed) until a
   person has checked that word. Low-confidence links are shown as "not aligned", never guessed.
5. **Review by hand, most-used words first.** A review page like the Freedom Bible Review page: one lemma at a
   time, its Japanese renderings and the verses, with keep, fix or drop. Start with the 200 most frequent NT
   lemmas, then the words in the worked examples (σκηνόω, δικαιοσύνη, ἀγάπη, חֶסֶד).
6. **Ship the ring** for reviewed words only, then widen as review goes on.
7. **Give the data back.** Offer the reviewed alignment and any Japanese glosses to STEPBible (CC BY 4.0), where
   it reaches more people than one site.

## Japanese glosses

Word meanings ("to dwell") are English STEPBible glosses. Japanese glosses would have to be written or machine
translated and reviewed. Gbible already has machine-translated Japanese glosses of the same STEPBible lexicons
and says they are unreviewed. Ask to cooperate before making a second unreviewed set.

## Before building

- Talk to the people already serving Japanese readers (原語で聖書検索, Gbible, みんなの聖書) and to the first
  Japanese reader, before step 3. Working with them may serve Japan better than a parallel tool. These contacts
  are Kentaro's to make.
- Confirm with Kentaro and his church leaders that 口語訳 is an acceptable text to show (it is the only open
  modern one, but churches differ on which translation they read).

## Risks

- Alignment quality on particles, honorifics and verbs that Japanese leaves implicit. This is why review comes
  before the ring is shown.
- 口語訳 moral rights: never alter the text, including when highlighting a word inside a verse.
- Size: a Japanese ring adds data to every lexicon entry. Keep it in separate per-word files so English pages do
  not get slower.

## Rough size

Step 1: a day or two. Steps 2 to 4: about a week of work. Step 5: ongoing, a few minutes per lemma for a native
reader.
