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
