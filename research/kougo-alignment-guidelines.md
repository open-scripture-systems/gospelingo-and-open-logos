# Draft word alignment: Greek New Testament to the 1954 Kougo-yaku (口語訳)

Status: machine draft. Not reviewed by a person. Not published on the site.

The same rules apply to the Freedom Bible (eBible.org jpnm): its batches are in `data/jpnm-align/batches/`, its
output goes in `data/jpnm-align/out/`, and the scripts take `--text jpnm`. Read `JA:` as that text's verse.

## What a batch file holds

`data/kougo-align/batches/<BOOK>-<nn>.txt`. For each verse:

```
## Jhn.1.14
JA: そして言は肉体となり、わたしたちのうちに宿った。...
1 Καὶ G2532 = And
2 ὁ G3588 = the
3 λόγος G3056 = Word
...
```

`JA:` is the 口語訳 verse exactly as printed (reading marks removed). Each numbered line is one Greek word
from STEPBible's TAGNT: number, word, Strong's number, English gloss. `(not in NA)` marks words found only in
the Textus Receptus or other editions. The 口語訳 follows a Nestle text, so those words usually have no Japanese.

## What to write

`data/kougo-align/out/<BOOK>-<nn>.tsv`. One line per verse, in the same order, every verse present.
Fields are separated by a TAB. First field: the verse reference. Then one field per link:

```
Jhn.1.14	1=そして	3=言	4=肉体	5=となり	7=宿った	8=のうちに	9=わたしたち	...
```

- `N=text`: Greek word N is carried by this Japanese text.
- `N+M=text`: several Greek words together are carried by one Japanese expression (for example a verb and its
  particle, a Greek idiom, a preposition with its pronoun when Japanese fuses them).
- `text` must be copied exactly from the JA line, as one unbroken run of characters. Never change, correct,
  reorder or normalize the Japanese. Do not include 「」、。 unless they are inside the run.
- If the same Japanese text appears more than once in the verse and you mean the 2nd or later one, add `#2`,
  `#3`: `8=言#2`. No mark means the first one.
- Broken run: when one Greek word is carried by Japanese that is split by other words, join the pieces with
  `|`: `31=共に|あずかる者`. Each piece may carry its own `#n`. Use this only when the pieces truly belong to
  the one Greek word.
- Neighbouring verse: the 口語訳 sometimes moves a phrase into the verse before or after. When the Japanese for
  a Greek word of this verse stands in a verse at most two away, add `@` and that verse:
  `Php.2.16	1=言葉@Php.2.15	2=いのち@Php.2.15	3=堅く持って@Php.2.15`. The neighbouring verse's JA line may be
  in the batch before or after yours; if you cannot see it, leave the word out.
- Prefer runs of two or more characters. Link a single kana (`と`, `に`, `で`) only when it clearly and
  separately carries a Greek preposition or conjunction, and count its `#n` over every place that character
  occurs in the JA line, including inside other words.
- When a Greek word occurs twice but the Japanese says it once, link the pair together (`17+36=あなたがた`)
  only if both truly point to that one word; otherwise link the nearer one. When one Greek word is said twice
  in Japanese, use `|`.
- Copy the JA line as printed even where it looks like a misprint.
- A Greek word that has no Japanese carrying it is simply left out. A verse where nothing can be linked is the
  reference alone on its line.
- Each Greek number appears at most once in a line.

## How to decide

1. Link meaning, not position. Japanese word order is very different from Greek.
2. Take the smallest Japanese run that carries the Greek word. For nouns, the noun without its particle
   (`言`, not `言は`). For verbs and adjectives, the whole inflected form with its auxiliaries
   (`宿った`, `満ちていた`, `言われた`, `なかった` when the Greek negative is linked together with the verb).
3. Articles (G3588) are usually left out. Link an article only when the Japanese has a word for it
   (`この`, `その`, `あの`), or when the article stands alone as a noun ("those who", `...者`).
4. Prepositions and conjunctions: link them when a Japanese particle or word clearly carries them
   (`ἐν` → `のうちに`, `によって`, `で`; `καί` → `そして`, `また`, `と`; `γάρ` → `というのは`, `からである`;
   `δέ` → `しかし`, `さて`). If Japanese shows it only through sentence structure, leave it out.
5. Pronouns: link when the Japanese has the pronoun or its referent word in that place (`彼`, `あなたがた`,
   `わたし`, `その`). Japanese often drops pronouns; then leave them out. If the 口語訳 names the person where
   Greek has a pronoun (`αὐτός` → `イエス`), link it.
6. Negatives: link `οὐ`, `μή` to the negative ending together with the verb when they cannot be separated
   (`3+4=知らない`), or alone when Japanese has a separate word.
7. Honorific and humble forms belong to the verb's run (`言われた`, `お与えになった`).
8. One Japanese run may be the target of two separate links only when it truly carries both Greek words and
   they are not one expression; prefer `N+M=` in that case.
9. Words marked `(not in NA)`: link only if the Japanese clearly has them (some verses are printed in
   brackets in the 口語訳).
10. When unsure whether a Greek word is carried, leave it out. A missing link is better than a wrong one.

## After writing

Run `python3 -I scripts/kougo_align_check.py <BOOK>-<nn>` and fix every error it prints, then run it again
until it prints `OK`.
