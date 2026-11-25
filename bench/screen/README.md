# BB-Screen (planned)

Rates screen adaptations of Scripture (The Chosen; Angel Studios' The Book of Acts / Testament) scene by scene.
Nothing is implemented here yet.

Measures named so far (Kentaro's decision, 2026-11-25): scripture share, invented share, conflicts with the text,
chronology, and the share of Jesus's speech that is Gospel text.

The scene schema and first tallies are being written in the hub (private repository claude-master-index):

- `docs/research/oss-bb/chosen/` (session bb-chosen): `METHOD.md`, `scenes.json`, `tallies.json`, `tally.py`
- `docs/research/oss-bb/testament/` (session bb-angel-acts): `scenes.json`, `build.py`

Shared with BB-Text and not to be duplicated here: `../groundtruth/` (creed and offense-of-the-cross checkpoints),
the verse reference format in `../FORMAT.md`, the common labels (scripture / added / conflicts) and the human-review
design (yes / no / ambiguous / na with a note; a `no` is a question for church discernment, never a verdict).

When the schema settles, the code moves here as `screen/engine/`, with results in `screen/results/` (scene
references and counts only, never dialogue transcripts of copyrighted works).
