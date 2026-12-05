# MTS stage (e): human review sheets

**DRAFT, NOT SCRIPTURE.** Every row in these sheets is a model draft that no human has reviewed yet.

One sheet per passage and reader profile (`sheet-<passage>.<profile>.csv`). Open it in any spreadsheet app. Each
row is one verse: the Greek base text, the draft with added words in brackets, the words added, the checkpoints
the drafter answered, and the choices the drafter left open. `mts/pilot/CHECKS.md` and `mts/pilot/SIDE-BY-SIDE.md`
have the full checkpoint answers and context notes for each verse.

## What the reviewer fills in

| Column | What to write |
|---|---|
| `judged` | what you judged: `sound` (people here would say it), `meaning` (it says what the Greek says), `doctrine` or `church use`. To judge two, fill in two copies of the sheet |
| `decision` | `accept`, `change` or `reject` |
| `verse_after` | for `change`: your wording |
| `reason` | for `change` and `reject`: why (one or two sentences) |
| `checking_level` | optional: `1` translation team, `2` community, `3` church leaders (unfoldingWord Translation Academy checking levels) |
| `date` | the day you decided, `YYYY-MM-DD` |
| `reviewer_name` | your own name, typed by you. Where a name is not safe, a code you choose yourself |

Leave a row empty to skip it. Do not change the other columns; `base_text` names the Greek
edition in the next column, and `draft_sha` ties your decision to the exact draft you read, and a sheet made for an older draft is refused.

**Your name is written only by your own hand.** The sheets are made with the name column empty, the tools have
no way to fill it in, and the importer refuses a row without a person's name. Nobody else, and no tool, may type a
name for you.

## Importing

```
python3 -I mts/review.py import mts/pilot/review/sheet-Luk.1.1-4.ja-seeker.csv
python3 -I mts/review.py status
```

Each valid row becomes one line in `decisions.jsonl` (append-only; field names follow translationCore's checkData
records). Rows with a problem are listed and not written. A decision is advice for the project; use in a church
goes to that church's leaders first.

## 日本語（レビューする方へ）

各行は一節です。`judged` に、何を見たかを書いてください（`sound` ことばの自然さ、`meaning` 意味、`doctrine` 教理、`church use` 教会での使用）。`decision` に `accept`（そのまま）、`change`（修正）、`reject`（不採用）のどれかを書いてください。
`change` のときは `verse_after` に修正した訳文を、`change` と `reject` のときは `reason` に理由を書いてください。
`date` は決めた日（例 2026-12-01）、`reviewer_name` はご自分の名前を、ご自身で入力してください（名前を出せないときは、ご自分で決めた呼び名でかまいません）。
ほかの列は変えないでください。これは下書きであり、聖書本文ではありません。
