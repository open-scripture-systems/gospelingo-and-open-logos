# Local Qwen measurements, 2026-12-05

Answers of Qwen3.5-4B and Qwen3.5-9B (4-bit, mlx-lm on an Apple M4 Pro with 24 GB) to the role prompts of the Claude runs
`runs/Jhn.3.16-21.ja-nagoya` and `runs/Jhn.3.16-21.ja-nagoya.planted`, byte for byte (each answer file carries the sha256 of its prompt).

- `numbers.json`: speed, memory, whether the pipeline accepted the shape, and the many-workers test.
- `measure.py` (one role prompt through mlx-lm, with speed and memory) and `workers.py` (N requests at once against `mlx_lm.server`): the scripts that made these numbers. They need mlx-lm and are not run by `make check`.
- `answers/`: one file per model, role and run. A refused answer is kept as parsed, with the reasons; one that was not JSON keeps its last 300 characters.

**Every text here is a machine answer about a machine draft. Nothing was read by a person.** What it shows, and the limits, are in
[docs/mts/local-qwen.md](../../../docs/mts/local-qwen.md). The roles sent through `mts/ask_model.py` are in `runs/Jhn.3.16-21.ja-nagoya.local-qwen`.
