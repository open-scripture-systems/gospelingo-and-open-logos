# Lesson packs

**The guide for volunteers is the page [Gospel lessons in your language](https://open-scripture-systems.github.io/lessons/)**
(source `frontends/home/lessons.html`): safety, what to write, where Bible verses come from, who must check it, and how to
propose it. It is written only there. This file is about the file format.

On GitHub, too: never put the name, place, church, email or photo of a person who helped or checked into a pack, a file name, a
commit, an issue or a pull request. GitHub shows the account and the time, and what was pushed cannot be fully taken back.

A pack says where it stands, in `review.status`: **draft** (nobody has checked it), **in review** (people are checking it, and the
note says what is left) or **checked** (a person has checked every phrase and every verse; a computer does not count).

## The file

For whoever puts a volunteer's text into a pack. Start from what the guide page asks for.

1. Copy the folder `lessons/template` and name the copy after your lessons, such as `lessons/gospel-mylanguage`.
2. Open `pack.json` in a plain text editor. On a Mac, TextEdit changes straight quotation marks to curly ones, which breaks the
   file: turn off "Smart quotes" in its settings first. Save as UTF-8.
3. Replace every text in `[[` `]]`. Keep the quotation marks, commas and brackets around it as they are.
4. Check it. It tells you in plain words what to fix, and where:

       python3 scripts/check_lessons.py lessons/gospel-mylanguage/pack.json

   "Fix" must be put right. "Later" can wait. For example:

       Fix: Lesson 1, phrase 3 ("good-morning"): the meaning is missing. Write in English what the phrase means.

Wherever you see `{"en": "...", "ja": "..."}`, write the English and leave `"ja"` empty: every page of the site is in English
and Japanese, and the group adds the Japanese.

| Field | What goes in it |
|---|---|
| `id` | A short name in small English letters with hyphens. Every lesson and every phrase has one too, and no two are the same. Do not change it later: a learner's progress hangs on it. |
| `title`, `description` | The name of the lessons, and one sentence on who they are for. |
| `language` `code` | The international code of the language, such as `ja` for Japanese. Look it up at [iso639-3.sil.org](https://iso639-3.sil.org/). It is not a country code. |
| `language` `name`, `listener` | "Japanese", and "a Japanese listener". They are used in sentences such as "How do you say this in Japanese?" |
| `language` `direction` | `ltr` if it is written from left to right, `rtl` if from right to left. |
| `language` `pronunciation` | What you call the line that shows the sound, such as "romaji". Write `""` if there is no such line. |
| `language` `speech` | The code of the voice a phone reads this language with, such as `ja-JP`. Write `""` if there is none: the Listen buttons are then left out. |
| `licence` | `MIT`, for what you wrote yourself. |
| `review` | `status` is `draft`, `in review` or `checked`. `note` tells the visitor what is not checked yet. |
| `bible` | `version`, `licence`, `source` (web address), and `credit`: the line shown on the page, as the licence asks for it. Without verses, take out `bible` and `verses`. |
| `verses` | Each verse once: `ref` (`Jhn.3.16`), `reference` ("John 3:16"), the whole `text`, the same text cut into `pieces` with their meaning, if you like some `words` worth learning and a note on what a listener may `hear`, and `checked_by`. |
| `lessons` | `title`, `goal`, `note`, `phrases`, and the `ref` of each verse it uses. |
| a phrase | `text`, `meaning`, `pronunciation` if you have that line, `reading` if your language has a second, easier script (like kana in Japanese), `parts` if you like, and `checked_by`. |
| `checked_by` | `""` until a person has checked it, then a role with a number, such as `speaker 1`. Never a name. |

The checker cannot know if a phrase is natural, if a verse is copied correctly or if a licence is really open. Only people can.

## For programmers

- The player is one file for every language, `frontends/gospel-japanese/index.html`. `scripts/lesson_pack.py` puts a pack into it.
  Anything that belongs to one language goes in the pack, not in the player.
- `make check` checks every `lessons/*/pack.json` and the Japanese pack, `frontends/gospel-japanese/lessons.json`.
- A pack in `lessons/` is not on the site. To publish one: every page text has its Japanese, its Bible version is in `SOURCES.md`,
  then add a page for it in `scripts/build_site.py`, the way `gospel-japanese` is done. That is a release decision of its own.
- `language.fonts` (optional) names the font tokens of `design/tokens.css` for `text` and `verse`; without it the page font is used.
- Only the Japanese pack has `verse_cards` (its verses come from the checked cards of the Study Workspace), `pronunciations` (the
  romaji of each piece of such a card) and `pronounce` (a script that makes romaji for the single words of a card). The checker
  refuses them in a proposed pack.
- Meanings are in English, because the lessons are for English speakers.
