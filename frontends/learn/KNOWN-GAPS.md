# Known gaps in the learning app

Plain list of what is thin or unchecked, so a volunteer can find it. The page for checking single items is `/learn/check/`.

- **The conversation in Speaking lesson 1 is thin.** Three of its four replies repeat the friend's own line. It uses only
  phrases already in the pack (`scripts/learn_pack.py`, `CONVERSATIONS`), and the pack has few lines a friend would say.
  Lessons 2, 4 and 5 have no conversation for the same reason.
- **Which line answers which, in both conversations, has not been checked by a Japanese speaker.**
- **Kanji with furigana looks small on a desktop screen** when the step shows a single word.
- **The order tiles in Speaking have no readings.** The pack gives each part its romaji but no kana, so in hiragana and
  kanji mode a tile shows the pack text as it is, with no furigana.
- **All Japanese interface text was written by a machine and is unchecked**: the string tables in `index.html`,
  `check.html` and `common.js`, the page texts, the lesson "why" lines and the names of the tracks.
- **The prayer prompts at the end of each Reading lesson were written by a machine and are unchecked**, in English and
  in Japanese (`scripts/learn_pack.py`, `READING`).
- **The speaking phrases, their romaji and the lesson notes are the Gospel Japanese pack's draft**; no native speaker has
  checked them. Each one shows "Draft" in the app.
- **"Study this verse in Open Logos" opens the Study Workspace, not the verse.** The workspace address takes a word
  (`?word=`) or a shared study, not a verse.
- **Fill the gap in romaji or hiragana**: where a word is read differently inside its piece, the whole piece is the gap.
- **Voice memos cannot be sent yet.** The form address in `check.json` is empty.
