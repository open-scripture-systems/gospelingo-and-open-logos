# Biblical Benchmark (BB)

Rates Bible translations on six dimensions, side by side, never as one total: readability, usability, preservation
of original context, target context, possible heresy (human review only) and faithfulness. Humans validate and
maintain it; the engine lays out the evidence.

- `RUBRIC.md`: every dimension, how it is measured, what is automatic and what is human-rated, how to re-run.
- `FORMAT.md`: the input format (one JSONL per translation plus `targets/<id>.json`).
- `groundtruth/`: creed checkpoints, offense-of-the-cross checks, context markers, the passage sample, versification.
- `engine/`: importers, scorers, review-sheet generator (Python, stdlib only).
- `results/`: scores and verse references only (`summary.md` is the table).

Run:

    scripts/fetch_data.sh                                  # open sources into data/raw, data/ows.sqlite
    python3 -m bench.engine.importers                      # data/bench-texts/<id>.jsonl (gitignored)
    python3 -m bench.run --all                             # bench/results/
    python3 -m bench.engine.review kjv web bsb --set creeds   # review sheet for people to answer

The importer reads `data/raw` and `data/ows.sqlite` by default; `--raw`, `--db` and `--jpnm` point it elsewhere
(read only). The first run (2026-11-25) read the sources from another checkout of this repo that had them.

Texts of targets never enter git: `data/bench-texts/` is gitignored, and results carry no verse text (a test checks
this).
