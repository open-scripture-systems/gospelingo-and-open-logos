# How to propose lessons in your language

[Gospel Japanese](https://open-scripture-systems.github.io/gospel-japanese/) teaches English speakers the phrases, Bible
verses and questions of a first conversation about Jesus with a Japanese friend. You can propose the same kind of lessons
for another language. This page is for you if you know the language and care about this. You do not need to program.

Nothing you write goes on the site by itself. It stays a draft until people have checked it, and the page says so.

## First, safety

**If being known for this could put you or anyone else in danger, please stop here and do not write to us.** This includes
family or friends in another country. We do not have a safe way to receive such a message yet. This is true for the form,
the feedback button, email and GitHub.

For every language, wherever it is spoken:

- Never write the name, place, church, email or photo of a person who helped or checked. Not in the lessons, not in a message,
  not in a file name, not in GitHub.
- People who check are written as `speaker 1`, `speaker 2`, `reader 1`, `leader 1`. Do not keep a list on GitHub of who they are.
- Do not use a real person's story or name in a phrase. Where a name is needed, choose an ordinary first name.
- Anything you put on GitHub shows your account name and the time. Once it is there, it cannot be fully taken back.

## What you write

Begin small: one lesson of four to six phrases and one Bible verse. You can write it in any document or table, or on paper.
Someone in the group can put it into the file for you. For each lesson we need:

| What | Example from Gospel Japanese |
|---|---|
| A title, and what the learner can say afterwards | "Praying together": offer to pray, ask what to pray for |
| One thing that is good to know about the people or the language | Always ask first before you pray for someone |
| Four to six short phrases, as people really say them | あなたのために祈ってもいいですか。 |
| How each phrase sounds, in English letters, if your language uses another script | Anata no tame ni inotte mo ii desu ka. |
| What each phrase means in English | May I pray for you? |
| If you like, the phrase cut into two to four parts, for the exercise "put the parts in order" | Anata no tame ni / inotte mo / ii desu ka. |
| A Bible verse, copied from a version that is free to use | See the next part |

Write the way you would talk to a friend. If there are a polite and a familiar way to say something, choose the one for a
new friend and say so in the note. If a word such as "God" or "sin" means something else to many listeners, tell the learner.

## Bible verses: where they come from

- Do not translate a verse yourself, and do not let a computer do it. Copy it, letter for letter, from a Bible that churches
  already use in your language.
- The version must be free for everyone to copy: in the public domain, or under an open licence such as CC BY or CC BY-SA. A
  Bible you can read for free on a website or in an app is often **not** free to copy. Look for the copyright page.
  [eBible.org](https://ebible.org/) shows the licence of each of its texts.
- For the verses we need four things: the reference (John 3:16), the name of the version, its licence, and the web address
  where we can read both the text and the licence.
- If you are not sure about the licence, leave the verses out and tell us. Phrases alone are a good start.

What you write yourself (phrases, notes, explanations) is shared like the rest of our work, under the MIT licence: anyone may
use it, also in their own projects. Please do not copy phrases from a textbook, an app or another course.

## Who must check it

| Who | What they check |
|---|---|
| Someone who grew up with the language, and who did not write the lessons. Two people are better. | Every phrase, read aloud: do people say this, is it polite, could it be misunderstood? |
| A pastor or leader of a church that uses the language | What the lessons say about God, Jesus, sin and faith, against our [statement of faith](https://open-scripture-systems.github.io/join/#faith) |
| Anyone careful | Each Bible verse, letter by letter, against its source. The licence. |
| An English speaker who does not know the language | Can a beginner follow it? |

A computer does not count as a checker. The lessons say where they stand:

- **draft**: somebody wrote it, or a computer helped. Nobody has checked it.
- **in review**: people are checking it now. The note on the page says what is still unchecked.
- **checked**: every phrase and every verse has been checked by a person.

## How to send it

Tell us through the [Join us](https://open-scripture-systems.github.io/join/) page which language it is, and that you would like
to write lessons. Please do this before you write many of them: someone may already be working on it. The answer may be no,
or not now.

If you use GitHub, you can also open a pull request with a new folder here, as described below. Please write to us first.

## The file

Skip this part if someone else puts your text into the file.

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
