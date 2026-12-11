# Freedom Bible (jpnm): book names in the file headers, and Bible references in the notes

**Suggestions only. Nothing here has been sent to eBible.org. A person decides what, if anything, goes to the editor.**

Source: the jpnm USFM files of 2026-11-25 (copr.htm date), `data/raw/jpnm/usfm/`, the same files the review tables
use. Found by the K5 M1 Air oss-content lane on 2026-12-09 while building the review data for all 27 books.

## 1. Book names in the headers (`\h`, `\toc1`, `\toc2`, `\toc3`)

Method: read the `\h`, `\toc1`, `\toc2` and `\toc3` lines of all 66 files and compare books that come in pairs or sets
(1 and 2 Samuel, 1 and 2 Chronicles, the numbered letters). This is the same kind of check as the Paratext basic
checks on book names; Paratext was not run here (it does not run on this Mac). The site does not read these lines
(`scripts/` has no `\toc` reader), so nothing on our pages changes; this is for the editor only.

### 1a. Four short names (`\toc3`) are in Latin letters

| Book | `\toc3` now | The set it belongs to |
|---|---|---|
| 2 Samuel | 2Sa | 1 Samuel: サムエル第一 |
| 1 Kings | 1Ki | |
| 2 Kings | 2Ki | |
| 2 Chronicles | 2Ch | 1 Chronicles: 代上 |

Every other `\toc3` is in Japanese. Suggestion: Japanese short names for these four, in the style the editor picks
for the rest (see 1c).

### 1b. Paired letters use two title styles

`\h` and `\toc2` (the running title):

| Pair | First | Second |
|---|---|---|
| Thessalonians | テサロニケ人への手紙第一 | テサロニケ人への第二の手紙 |
| Timothy | テモテへの手紙第一 | テモテへの第二の手紙 |
| Peter | ペテロの手紙第一 | ペテロの第二の手紙 |

The other sets are each consistent within themselves: コリント人への第一の手紙 / 第二の手紙, ヨハネの手紙第一 / 第二 / 第三,
サムエル記第一 / 第二, 列王記第一 / 第二. Counted over all eleven numbered letters, `\h` has 手紙第N in six and 第Nの手紙
in five. Suggestion: make each pair match; which of the two styles is the editor's choice.

2 Chronicles has `歴代誌 第二` (with a space) in `\h`, `\toc1` and `\toc2`, while 1 Chronicles has `歴代誌上`.
Suggestion: one style for the pair (歴代誌上 / 歴代誌下, or 歴代誌第一 / 歴代誌第二), without the space.

### 1c. Short names (`\toc2`, `\toc3`) mix three ways of writing the number

- `\toc3`, Arabic numeral first: 2コリ, 1テサ, 1テモ, 2テモ, 1ペテ, 2ペテ, 1ヨハ
- `\toc3`, kanji numeral first: 一コリ, 二テサ, 二ヨハ, 三ヨハ
- `\toc3`, after the name: サムエル第一, 代上
- `\toc2`: ペテロ第一 and 2ペテロ; 1ヨハネ and ヨハネ第二, ヨハネ第三

So 1 and 2 Corinthians, 1 and 2 Thessalonians, and the three letters of John each mix styles inside one set.
Suggestion: one way of writing the number in short names.

Related, on our own site (not jpnm): the site uses three short-name styles too (コリント第一 / コリント一 / Ⅰコリント);
that naming choice is open with the site lane and is not part of this suggestion.

## 2. Bible references inside the New Testament notes

Method: every `\f ... \f*` note in the 27 New Testament files whose text cites a chapter and verse (other than its own
`\fr` anchor). 8 notes do. Each cited place was read in the jpnm text itself.

| Note at | Cites | Result |
|---|---|---|
| Matthew 23:5 | 申命記6:8 | right (binding the words on the hand and forehead) |
| Matthew 27:35 | 詩篇22:18, ヨハネの福音書19:24 | right |
| Mark 16:9 | マルコ16:9-20 | right |
| John 3:3 | ヨハネ3:7 | right (the same word ἄνωθεν) |
| John 8:11 | ヨハネ7:53 to 8:11 | right |
| Romans 14:26 | ローマ16:24 | right (TR order) |
| Romans 16:25 | ローマ14:24-26 | right (TR order) |
| Revelation 2:17 | 出エジプト記11:7-9 | wrong book: Exodus 11:7 to 9 in jpnm is about the dogs and Pharaoh; the description of manna is 民数記11:7-9 (jpnm: マナはコリアンダーの種のようで) |

The Revelation 2:17 slip is already a row in the review (`data/jpnm-review/findings/REV-02.jsonl`, name-number,
high). New here: the World English Bible note at the same verse also reads "See Exodus 11:7-9" (read on
ebible.org/eng-web/REV02.htm through a fetch on 2026-12-09, not checked against a WEB file in this repository), so the
slip most likely came over from the WEB, and one correction could serve both texts.
