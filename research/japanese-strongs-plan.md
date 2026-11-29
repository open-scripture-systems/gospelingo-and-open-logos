# A Strong's concordance for every open Japanese Bible: plan

Written 2026-11-29 by the K5 M1 Air Sonoma lane oss-ja-strongs-1129, after Kentaro asked the same day: "why don't
we just generate a Strong's Concordance for all the Japanese translations?"

Status of everything below: the alignment data is a **machine draft**. No person has checked a single link yet.
Nothing here may be shown or described as verified.

Each fact carries where it came from: "read" means a page or file read on 2026-11-29 (by this lane or its research
worker), "measured" means a command run on this Mac today, "not read" means it was not checked.

## (a) Which Japanese texts are open

| Text | Licence, as stated by the source | Source read | Verdict |
|---|---|---|---|
| フリーダム・バイブル Freedom Bible (eBible.org jpnm), 66 books | "Public Domain", "Last updated 2026-11-25"; copyright page: 「この聖書翻訳には著作権が設定されていません」 and 「これは翻訳の草案です」 | https://ebible.org/find/details.php?id=jpnm , https://ebible.org/jpnm/copyright.htm | Open. A draft its publisher still changes, so every alignment must record the file date it was made from. |
| 口語訳 1954 NT, 1955 OT (seven1m/open-bibles jpn-kougo.osis.xml) | Japan Bible Society: 「1955年発行の『口語訳聖書』については、著作権法に基づき、その著作権の保護期間が終了しています。」 It still protects later corrections: 「『聖書語句訂正一覧（口語訳聖書）』にある単語や文章の著作権は保護されています。」 open-bibles README: "Japanese Kougo (Colloquial) ... Public Domain". | https://www.bible.or.jp/read/bible_copyright.html , https://github.com/seven1m/open-bibles | Open for the 1954/1955 first-edition text. Do not import the JBS correction list or a later printing. Not read: the Agency for Cultural Affairs rule that the 2018 change from 50 to 70 years did not revive terms that had already ended (its page confirms the 70-year change from 2018-12-30; the PDFs did not open). |
| 新改訳 NT 1965 (eBible.org jpn1965), NT only | "The copyright on this New Testament expired on December 31, 2015." | https://ebible.org/find/details.php?id=jpn1965 | Open (NT 1965 first edition only). Not the 新改訳 2017 or 第3版. Candidate third text for the NT. |
| 文語訳: 明治元訳 OT (1887) and 大正改訳 NT (1917) (open-bibles jpn-bungo.osis.xml) | open-bibles README: "Japanese Bungo (Classical) ... Public Domain"; ja.wikisource: "original = {{PD-old}}" | https://github.com/seven1m/open-bibles , ja.wikisource 明治元訳旧約聖書 and 大正改訳新約聖書 | Open. Classical Japanese needs its own guideline notes (文語 verb endings). |
| 電網聖書 Denmo Bible (2002 draft, 13 NT books, from the WEB) | 「以下のすべてのコンテンツは，注記のない限りパブリック・ドメインに置かれます。」 | https://www.cozoh.org/denmo/ | Open, but partial and translated from English, so a weak base for a Greek concordance. |

Not open (no alignment, no import, no build may contain them):

| Text | Rights line read |
|---|---|
| すてぱの訳聖書 STY2026 | Gate closed on 2026-11-29: CC0 appears only in an App Store description, the church site states no licence and every page reads 「© Uniting Church in Japan」. Note: research/licences/sty2026.md on branch oss-sty-1129. |
| 聖書協会共同訳 | 「『聖書 聖書協会共同訳』©︎2018日本聖書協会」 (bible.or.jp page above) |
| 新共同訳 | 「©︎1987,1988共同訳聖書実行委員会 日本聖書協会」 (same page) |
| 新改訳2017 | 「「聖書 新改訳2017」の翻訳・編集・著作権の管理を行っています」 https://www.seisho.or.jp/application/ |
| リビングバイブル | "Copyright © 1978, 2011, 2016 by Biblica, Inc.® ... All rights reserved worldwide." https://www.bible.com/versions/83 |
| 新世界訳 | "著作権 © 2026 Watch Tower Bible and Tract Society of Pennsylvania. All rights reserved." https://www.jw.org/ja/利用規約/ |
| フランシスコ会訳 | Not read (no rights page found). Treated as not open. |

Existing Japanese Strong's data found in the search: Lexicon Omnium Gentium (https://zenodo.org/records/19099634,
"cc-by-4.0") has Japanese glosses for Strong's entries "produced via LLM translation"; it has no verse alignment, so
it is not a concordance. No openly licensed Japanese text tagged with Strong's numbers and no Japanese interlinear
was found. Print concordances exist (for example a 1978 口語訳 concordance, 新教出版社) and are not open.

## (b) What the pipeline covers today, and how good it is

Pipeline (unchanged in method): `scripts/kougo_align_prep.py` makes one batch of about 900 Greek words per file from
STEPBible TAGNT (CC BY 4.0) and the Japanese verse; an aligner (a language model following
`research/kougo-alignment-guidelines.md`) writes `N=Japanese run` links; `scripts/kougo_align_check.py` refuses any
link whose run is not in the unaltered verse, any Greek number used twice, any missing verse; `kougo_concordance.py`
and `build_workspace.py --draft-alignment` turn the checked file into the concordance and the workspace's labelled
draft links. Both scripts now take `--text jpnm` (this PR); the Kougo-yaku stays the default and its build is byte
for byte the same (measured: `cmp` of the built file against the release worktree's copy).

| Text | Books | Verses | Greek words | Linked | Linked, articles left out |
|---|---|---|---|---|---|
| 口語訳 NT (first pass and second read, 2026-11-14) | 27 of 27, 171 of 171 batches | 7,955 | 142,095 | 103,563 (72.9%) | 101,193 of 121,341 (83.4%) |
| Freedom Bible NT (this PR, pilot) | Phm, 2Jn, 3Jn: 3 of 171 batches | 52 of 7,952 | 819 of 142,044 | 593 (72.4%) | 589 of 720 (81.8%) |
| Same three books in the 口語訳, for comparison | 3 | 53 | 819 | 624 (76.2%) | 614 of 720 (85.3%) |

All measured on this Mac. The Freedom Bible's four missing verses are the four the Greek has only in the Textus
Receptus (Luk 17:36, Act 8:37, 15:34, 24:7). Its KJV numbering is mapped to the Greek (Rom 14:24-26 to 16:25-27,
2Co 13:12-14, 3Jn 1:15 inside 1:14, Rev 12:18 inside 13:1), the same mapping the workspace uses.

**Measured quality: none.** The only human check set in the repository, `data/kougo-align/review/
alignment-review-sample-50.csv` (and its hub copy), has 50 of 50 verdicts empty (read today). There is no
`reviewed-state.json` yet. The share linked above is coverage, not precision. The pilot was also read once by the
same kind of model that wrote it (three wrong-occurrence links were found and fixed, for example 2Jn 1:9 と in
とどまる instead of 父と); that is a self-check, not a review.

Smallest honest check set: the 50-link random sample that already exists, answered by two Greek readers through the
review page, and `scripts/settle_reviews.py` for disagreements. At 50 links a precision near 85% is known only to
about plus or minus 10 points (95%); 200 links bring that to about plus or minus 5. Draw the same 50 for the Freedom
Bible once a few more books are aligned (`scripts/draw_review_sample.py`).

## (c) Aligners, with evidence

| Option | Licence (read) | Tried on this Mac | Fit |
|---|---|---|---|
| Current: model draft plus the mechanical checker | repo code | Yes: full 口語訳 NT, Freedom Bible pilot | Handles Japanese inflection and particles without a tokenizer; output is checked for form, not meaning. Keep it as the drafter. |
| eflomal (robertostling/eflomal) | GPL-3.0 | `pip install eflomal` fails: `clang: error: unsupported option '-fopenmp'` (Apple clang has no OpenMP). Not worked around. | Fast statistical aligner; good as an independent second opinion that flags links where the two disagree for a person. Try on the M4 Pro if libomp is there (not checked). |
| fast_align (clab/fast_align) | Apache-2.0 | Not tried (needs a cmake build) | Older, weaker than eflomal; same role. |
| SimAlign (cisnlp/simalign), awesome-align (neulab/awesome-align) | MIT, BSD-3-Clause | Not tried (need PyTorch and a multilingual model of about 1 GB) | Neural, no training; better suited to the M4 Pro. |
| SIL Machine (sillsdev/machine.py), optional Thot | MIT; sil-thot LGPL-3.0 | Not tried | What Scripture Forge uses; already named as the next step in bench/RUBRIC.md. |
| Tokenizer for the statistical aligners: fugashi with unidic-lite | MIT, MIT | Installed in a scratch venv and ran on a Freedom Bible line | Needed only by the statistical aligners. 近代文語UniDic and 中古和文UniDic for the 文語訳 are CC BY-NC-SA 4.0 (https://clrd.ninjal.ac.jp/unidic/download_all.html): local use only, never bundled. |
| Clear-Bible Alignments | data CC BY 4.0, code MIT | Not tried | Its format and review tools are a model for ours; which languages it covers was not read. |

No aligner is a verifier. A second aligner only chooses which links a person looks at first.

## (d) The Old Testament with Hebrew Strong's

- Hebrew side: STEPBible TAHOT (CC BY 4.0, "STEPBible Data Repository **CC BY 4.0**"), already fetched by
  `scripts/fetch_data.sh`; 231,761 word lines on this Mac (measured), about 1.6 times the NT. OpenScriptures morphhb
  (lemma and morphology CC BY 4.0, WLC text public domain) and Clear-Bible MACULA Hebrew (CC BY 4.0) are the checks
  and the syntax source. openscriptures/strongs states GPL 3.0 in package.json; use STEPBible's extended Strong's
  numbers (already in TAHOT) instead of copying that file.
- Japanese side: 口語訳 1955 OT (in the same open-bibles file; it starts at Gen 1:1, read), the Freedom Bible OT
  (39 books), the 明治元訳 OT (文語).
- Work: `kougo_align_prep.py` gains a Hebrew reader (TAHOT lines) and OT book table; the guidelines gain Hebrew
  notes (prefixes ב ל כ ו as separate words, the object marker את usually unlinked, construct chains). About 260
  batches per text at the current size.

## (e) Compute and time

- Prep and check are tiny: preparing all 171 Freedom Bible batches took 1.2 s, checking and building 0.08 s on this
  M1 Air with 8 GB (measured). The cost of the current method is model time, not the Mac.
- The 口語訳 NT first pass and second read were committed on 2026-11-14 (git history). The three pilot batches here
  took part of one session. A full text is 171 NT batches; a sensible pace is 10 to 20 batches per lane session,
  then a second read, as the 口語訳 had.
- Statistical aligners on about 8,000 verse pairs normally run in minutes on a laptop CPU (not measured here,
  because eflomal does not build on this Mac). Neural aligners want the M4 Pro (more memory, faster GPU); on the
  Air they are possible but slow and would compete with the other lanes.

## (f) Recommended order, and keeping the label honest

1. Get the first human numbers: send the existing 50-link 口語訳 sample to two Greek readers (Join us role "If you
   read Japanese"). Until then every page says 下書き / machine draft, and counts show 0 reviewed.
2. Finish the Freedom Bible NT with the same method: 168 batches left (`kougo_align_prep.py --text jpnm`, write
   `data/jpnm-align/out/<batch>.tsv`, `kougo_align_check.py --text jpnm`), then a second read.
3. Show the Freedom Bible links in the workspace only with the 口語訳's labelling: the same draft banner, the same
   per-link review state, the same review counts, and the source file date. Not done in this PR; the data is not
   read by any build yet, so nothing new is on the site.
4. 新改訳 NT 1965 (jpn1965) as the third NT text, after its file header is read.
5. 文語訳 NT (大正改訳) with 文語 notes in the guidelines.
6. Old Testament (d), one text first (口語訳 1955 OT).
7. A second aligner (c) on the M4 Pro to rank links for review.

Rules that keep it honest: a link is "machine draft" until `settle_reviews.py` marks it agreed by two readers (one
reading the Greek) or settled; a disagreeing second aligner never upgrades or hides a link by itself; review counts
are shown next to every concordance number; a text joins only after its licence line is read and recorded here; the
Freedom Bible alignment records the eBible file date because the text still changes.

## What this lane searched and reused

Searched: the repo's own pipeline, eflomal, fast_align, SimAlign, awesome-align, SIL Machine and Thot, Clear-Bible
Alignments, STEPBible TAGNT and TAHOT, OpenScriptures Strong's and morphhb, MACULA Hebrew, unfoldingWord UGNT and UHB
(CC BY-SA 4.0), MeCab, fugashi, unidic-lite, Sudachi, UniDic including 近代文語 and 中古和文, Lexicon Omnium
Gentium, Japanese concordance searches. Paratext and Scripture Forge interlinear exports were not read.

Reused: the whole existing pipeline (prep, guidelines, checker, concordance), the workspace's Freedom Bible reader
and verse mapping, TAGNT. New: only the `--text` option, the Freedom Bible verse mapping table for the prep, and
the three pilot batches.
