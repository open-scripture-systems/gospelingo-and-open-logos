# Known gaps in the learning app

Plain list of what is thin or unchecked, so a volunteer can find it. The page for checking single items is `/learn/check/`.

- **The conversation in Speaking lesson 1 is thin.** Three of its four replies repeat the friend's own line. It uses only
  phrases already in the pack (`scripts/learn_pack.py`, `CONVERSATIONS`), and the pack has few lines a friend would say.
  Lessons 2, 4 and 5 have no conversation for the same reason.
- **Which line answers which, in both conversations, has not been checked by a Japanese speaker.**
- **The order tiles in Speaking have no readings.** The pack gives each part its romaji but no kana, so in hiragana and
  kanji mode a tile shows the pack text as it is, with no furigana.
- **All Japanese interface text was written by a machine and is unchecked**: the string tables in `index.html`,
  `check.html` and `common.js`, the page texts, the lesson "why" lines and the names of the tracks.
  Since 2026-12-10 every fixed string of those tables is listed for a Japanese reader at `/learn/check/?set=ui`, with the
  English it came from and the findings of the MTS register and key-term checks (`mts/review_sets.py`). The page texts
  outside the tables and the lesson lines are not in that list yet.
- **The home-dialect drafts (Nagoya, West Mikawa; John 3:14-21) have not been read by a speaker.** Their verses and the
  run's questions for people are listed at `/learn/check/?set=nagoya` and `?set=mikawa`, read from each run's
  `HANDOVER.json`. East Mikawa is withheld by its run and is not listed.
- **The prayer prompts at the end of each Reading lesson were written by a machine and are unchecked**, in English and
  in Japanese (`scripts/learn_pack.py`, `READING`).
- **The speaking phrases, their romaji and the lesson notes are the Gospel Japanese pack's draft**; no native speaker has
  checked them. Each one shows "Draft" in the app.
- **"Study this verse in Open Logos" opens the Study Workspace, not the verse.** The workspace address takes a word
  (`?word=`) or a shared study, not a verse.
- **Fill the gap in romaji or hiragana**: where a word is read differently inside its piece, the whole piece is the gap.
- **Voice memos cannot be sent yet.** The form address in `check.json` is empty. When it is filled (`voice_form`, with
  `item_entry` and `language_entry` for the two questions), the form opens with the item and its language filled in.
  That form makes Google ask for sign-in and records the checker's address.
- **Reading and Translating use the Freedom Bible (フリーダム・バイブル, eBible.org jpnm), and its verse cards are a machine
  draft** (`cards-jpnm.json`): the cuts, readings, romaji, English meanings, word lists and "what a Japanese listener hears"
  notes were made by a computer on 2026-12-08 and no person has checked them. The verse text itself is read from the built
  Freedom Bible and is not typed or changed. The cards have no links to the Greek or Hebrew (no alignment exists).
- **Readings the computer was unsure of** (it gave the common reading; a Japanese reader should confirm each):
  ひとり子 as ひとりご (not ひとりこ), 御名 as みな, 主 as しゅ, この方 as このかた (not このほう), 初め as はじめ,
  聖なる as せいなる, 天におられる as てんにおられる, and the romaji "oatae ni narimashita" and "seinaru mono to saremasu you ni".
- **Reading unit 2, the Lord's Prayer (Matthew 6:10 to 13), added 2026-12-09, is the same machine draft** (`cards-jpnm.json`):
  cuts, readings, romaji, meanings, words, "hear" notes, and the unit's lesson lines and prayer prompts (`READING2` in
  `scripts/learn_pack.py`). A second opinion on the readings came from a morphological analyser (SudachiPy with
  SudachiDict full, Apache 2.0); it agreed on every reading except 御心, which it reads おこころ while the card gives the
  Bible reading みこころ. A Japanese reader should confirm みこころ, みくに (御国), おいめ (負い目), ひごと (日ごと) and the
  romaji "aamen", and whether the English of Matthew 6:12 and 6:13, which follows the Japanese order, reads well piece by piece.
- **Reading unit 3, John 1:1 to 5, added 2026-12-09, is the same machine draft** (cards, lesson lines and prayer prompts in
  `READING3`). The analyser (SudachiPy, SudachiDict full) agreed on every reading except 方 in この方, which it reads ほう; the
  cards give かた, the reading for a person. A Japanese reader should confirm この方 (このかた), 打ち勝たなかった (うちかたなかった)
  and whether "the Word" for 言葉 in the English meanings is clear.
- **Reading unit 4, Psalm 23:1 to 4, added 2026-12-09, is the same machine draft** (`READING4`). The analyser disagreed only
  where the cards use the Bible or the common reading: 主 しゅ (analyser ぬし), 私 わたし (わたくし), 何も なにも (なんも),
  牧場 まきば (ぼくじょう), 御名 みな (ぎょめい). A Japanese reader should confirm まきば, 伏させ (ふさせ), 義 (ぎ) and
  災い (わざわい), and whether the long piece "あなたが私と共におられるからだ。" is too long for a learner.
- **Reading unit 5, Matthew 28:18 to 20, added 2026-12-09, is the same machine draft** (`READING5`). A Japanese reader should
  confirm 行って (いって, not おこなって), 権威 (けんい) and its romaji "ken i" (the app's romaji has letters and spaces only), and バプテスマ as the word to teach beside 洗礼.
- **The English of John 3:16 pieces 5 to 8 follows the Japanese order**, so read one by one the pieces sound odd in
  English ("This is" / "so that those who believe in Him" / "none of them perishing," / "would have eternal life.").
- **Translating with the Freedom Bible**: the screen says it is a draft its translator still revises, and that a
  suggestion goes to the people who maintain the app, who check it against the Greek or Hebrew and may pass good ones on
  to the translator, who chooses. Nothing is sent to the translator by the app, and no suggestion is promised to be used.
- **The 口語訳 (Kougo-yaku) cannot be picked for now.** The Japan Bible Society asked that readings shown with the 口語訳
  match the ruby of the printed edition, and the readings of our 口語訳 cards are volunteer and machine data, not the
  paper ruby. Onboarding lists it as not selectable with a line saying so. Its cards (`frontends/workspace/cards.json`)
  and its code path stay; `SHOW_KOUGO` in `scripts/learn_pack.py` turns it back on once its readings are checked
  against the printed edition. A learner whose saved choice was the 口語訳 is moved to the Freedom Bible: lessons done stay
  done, and a word met in the same verse keeps its place on the review ladder. Suggestions written for 口語訳 pieces stay
  on the device but are not shown with the Freedom Bible pieces, whose wording differs.

## Urdu Reading unit 1 (published as a labelled draft; OWS_URDU=0 builds without it)

**Nothing in the Urdu unit has been seen by a person who reads Urdu.** It is a machine draft (`urdu-unit1.json`). The Bible
text itself is read from the built Open Urdu Contemporary Version and is not typed or changed.

Left out on purpose, because a computer should not guess them:

- **The notes on "what an Urdu listener hears"** (the word for God, how "Son" is heard, "believes in the Son"). They are
  to be written by or with an Urdu reader. Lesson R8 has none.
- **A reading voice.** Only the device's own Urdu voice is used, and most devices have none; then Listen is off and the
  listening questions are left out. No recorded or generated audio is in the app.
- **The four shapes of each letter** (alone, first, middle, last) and the whole letter families. The script cards show
  each letter alone, with its name and sound.
- **"Which letter is it?" (R2) and "compare 3:16 and 3:17" (R7).** These exercise types do not exist in the app yet.
- **Speaking and Translating for Urdu.** Each says in one line that it is not made.
- **No safe way to receive a message from a checker at risk.** On the verifier page every Urdu item, and the "Send all"
  bar when Urdu items are listed, shows the safety note of the languages page above the send buttons, and offers the
  way with no sign-in first (the feedback form, or copying the text and sending nothing). The note asks people at risk
  not to send; it does not make sending safe.
- **The two measures.** No measurement has been run for the Urdu text; both places say "not measured yet".
- **The second word of the verb pairs** (the Urdu for "did", "brings", "gets") and other words of the two verses that are
  not in the word list: they appear only inside pieces, with the meaning of the whole piece.

For the first Urdu reader to look at, most doubtful first:

- **The Roman spelling scheme as a whole** (`roman.rules` in the file): doubled long vowels (aa, ee, oo), capital T for
  the letter said with the tongue curled back, n for a vowel through the nose (men, naheen).
- **Roman words where the text prints no vowel mark and the spelling follows how the word is usually said**: kyonke,
  qadar, dunyaa, waseela (before se it may be said waseele), ke for the word "that", naheen, liye, laae, paae, sunaae.
- **mahabbat** follows the marks printed in the text; many people say it with another first vowel.
- **The meanings given for the small words** ne, se, par, ho, and for bakhsh diyaa ("gave, granted") and halaak
  ("perished, destroyed").
- **Where the two verses are cut**, and the English given for each piece, above all pieces 4 and 5 of John 3:17.
- **The notes on the script**: the letter names in Roman letters, the sounds, and the sentence on the two ways the text
  writes the hamza.
- **The Japanese of every Urdu screen** was written by a machine and is unchecked, like the rest of the app's Japanese.

Known limits of the screens: in Roman-first mode the Urdu line is small and cannot be enlarged by a tap (change the
script in the lesson bar instead); the
single vowel marks on the script cards are drawn on a short line in the Naskh face.

## Installing the app and using it offline (checked 2026-12-07)

How it was checked: `scripts/learn_pwa_check.py`, a silent headless desktop Chromium, against the live site over https
and against a build served from this computer. **No real phone and no simulator was used.** Nothing below says how it
behaves on an iPhone or an Android phone; that is still to be tried by a person.

What was seen:
- The service worker registers, activates and controls `/learn/` and `/learn/check/`. Its scope is `/learn/`; the site
  home is not controlled by it.
- Chromium reports no manifest errors and no installability errors. Name and short name are the app's name, the start
  address and scope are `/learn/`, display is standalone, icons 192 and 512 plus a maskable 512, colors from the tokens.
- Offline, both pages load in English and in Japanese, and the whole of Reading lesson 1 can be done and is saved.
- A new release replaces the cache: the worker's cache name carries a hash of the files it keeps, written by the build.
  Checked on a local build by changing the page and the worker as a release would (`--update`): the first load online
  shows the new page, the old cache is gone, and offline the new page comes back.

Found on the live site and changed here: the first worker did not keep `icon-512.png`, `icon-512-maskable.png` or
`apple-touch-icon.png`, kept the Japanese strings of the header only after a second visit, and had a fixed cache name.
It did not serve a stale page (it asked the network first), but it never cleared anything.

What does not work offline, or was not tried:
- **Web fonts.** The site loads its fonts from Google Fonts. The worker does not keep files from another host, so
  offline the browser uses its own copy if it has one and the device's fonts if not. The page stands either way.
- **The group's mark in the shared header and footer** (`/brand/oss-mark-sm.svg`) is outside `/learn/` and is not kept;
  offline it can be missing.
- **Sending** a suggestion or a checker's mark needs the network (the feedback form is at Google). Offline the form
  says it could not send and keeps the text. Not tried: no test sends anything to the live form.
- **The device voice** offline depends on the device; headless Chromium cannot tell.
- **iOS.** The pages have an apple-touch-icon, `apple-mobile-web-app-capable`, a title and a status bar style, and
  `viewport-fit=cover` with safe-area insets at the left and right. Whether "Add to Home Screen" on an iPhone opens it
  on its own, keeps it offline and shows the right icon was not tried. The bottom safe-area inset is not handled
  apart from the page's own bottom padding.
- **Android install prompt** and the installed window were not tried on a phone.
- Speaking lessons, Translating and the verifier's recording were not walked offline; they use the same page and data.

## Urdu offline (checked 2026-12-07 on a local build)

The Urdu lessons are in the page itself, so they open offline like the Japanese ones. The Nastaliq and Naskh faces come
from Google Fonts and are not kept by the worker: offline, a device that has never loaded them shows the Urdu in its own
Arabic-script font, which is readable but not Nastaliq. The offline check ran the Japanese lesson; an offline walk with
Urdu chosen was not run.

## Spanish and Mandarin Chinese Reading unit 1 (added 2026-12-09, machine drafts)

**Nothing in either unit has been seen by a native speaker.** They are machine drafts (`spanish-unit1.json`, `chinese-unit1.json`),
in the shape of the Urdu unit, and every screen says so in English or Japanese and in the course's own language. The review page
for each is `/learn/check/?course=es` and `/learn/check/?course=zh`. The Bible text is not typed: John 3:16-17 was taken
from a public-domain text (`text-spa.json`: Reina-Valera 1909 from eBible.org, unchanged; `text-cmn.json`: the Chinese Union
Version of 1919 from Chinese Wikisource, changed to simplified characters by OpenCC, with the 1919 comma written as today's
comma and no word changed), with the address and the licence recorded in each file and in NOTICE.md.

Spanish, for a native speaker to check first:

- **The say-it line** (dyos, moon-doh, ee-hoh, oo-nee-heh-nee-toh ...): a rough aid for an English speaker, Latin American
  sounds, no stress marked. It is not a standard spelling.
- **The 1909 wording is older than everyday Spanish**: á with an accent, mas for pero, "de tal manera", "todo aquel que".
  The notes say so; whether the explanations are right needs a reader.
- **Meanings**: unigénito as "only (one and only, only-begotten)", se pierda as "be lost, perish", sea salvo as "be saved",
  condene as "condemn (in the form used after para que)".
- **The spelling notes** (c and z, ll, j and g, h, r, the stress rule), and the Spanish sentence of the draft note.
- **The voice** is the device's Spanish voice (asked for as es-MX); most devices have one.

Mandarin Chinese, for a native reader to check first:

- **Pinyin**: made with pypinyin, then four readings changed by hand: 差 as chāi, 子 in 独生子 as zǐ, 一 in 一切 as yí and
  不 in 不致 as bú (written as spoken, not as in a dictionary). 因为 is yīn wèi, 儿子 is ér zi.
- **Where the verses are cut** (甚至 | 将他的独生子 | 赐给他们; 不是要 | 定世人的罪 | 乃是要) and the English of 将, 叫 and 不致.
- **The edition**: since 2026-12-09 the text is the 1919 wording from Wikisource (神 edition, a wide space before 神; "不至灭亡",
  where the 1988 edition with new punctuation reads "不致灭亡"). The first build used eBible.org's file, which turned out to be
  the 1988 edition, whose public-domain status is disputed; it is no longer used. The simplified characters were made by a
  computer (OpenCC) from Wikisource's traditional text, and the commas are today's, not those of 1919: a reader should check
  that the conversion left every character right (为, 赐, 独, 灭, 儿). Since 2026-12-10 a learner can pick traditional characters,
  which show Wikisource's text as printed (1919 commas); the script cards show each letter in the chosen script.
- **A token is one character**, with the mark after it kept on it, so a blank in "fill the gap" takes its comma with it.
- **The safety note** of the verifier page is shown for Chinese items too, as for Urdu.

**A second opinion on the meanings, from the UBS dictionaries** (2026-12-09). The United Bible Societies' Dictionary of New
Testament Greek has Spanish and Chinese editions under CC BY-SA 4.0 (github.com/ubsicap/ubs-open-license). For the thirteen
Greek words behind the main words of John 3:16-17 its Spanish and simplified Chinese glosses were read beside the units
(none of those senses is flagged as machine-made). They agree with the words the two Bibles use and with the English
meanings given here: Dios / 神 (上帝), mundo / 世界上的人 for 世人, amar / 爱, hijo / 儿子, único or unigénito / 独特的 or 唯一的
for 独生, dar / 给, creer / 相信 for 信, perder or destruir / 失去 or 毁坏 for se pierda and 灭亡, vida eterna / 永恒的生命 for 永生,
enviar / 差遣 for 差, salvar / 拯救 for sea salvo and 得救. Two places to look at: the dictionary's first senses of κρίνω are
"juzgar, decidir" and 判断, 定案, while the verses say condene and 定...罪 (the sense in this context); and for μονογενής it
gives "único" beside "unigénito". Nothing from the dictionaries is copied into the units or shown to learners.

**Spanish Speaking lesson 1** (six phrases: a greeting, "Soy cristiano", two gentle questions, an offer to pray) comes from
the draft lesson pack `lessons/gospel-spanish/pack.json`. The phrases and its note on usted and on how "cristiano" is heard
were written with a computer's help and no Spanish speaker has checked them. It has no say-it line and no conversation yet.

Left out of both, on purpose: Translating, and Speaking for Chinese (each says "not made yet"), notes on what a listener hears, recorded
audio, and more units. More units come only after a native speaker has checked unit 1.
