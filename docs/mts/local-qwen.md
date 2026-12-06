# A local Qwen for the MTS roles: what it can do, measured

Question (Kentaro, 2026-12-05): can a cheap Qwen on our own computer do the translation roles, with many Qwen workers at once?

**Changed on 2026-12-06: the back-translator is no longer a local role.** On John 3:14-21 (Nagoya and West Mikawa) Qwen lost the "not" of
3:20 in 9 of 14 samples, a majority of three did not fix it, and at temperature 0 it gave the same wrong line every time; Claude Sonnet
made no such error in 6 samples ([mts/pilot/BACK-TRANSLATOR.md](../../mts/pilot/BACK-TRANSLATOR.md)). `LOCAL_OK` in `mts/ask_model.py` is now
empty: Qwen is a second voice in a run folder of its own (`--any-role`), not the back-translator of a run. The measurements below are
kept as they were made.

**Answer, from one passage and one try per role (John 3:16-21, Nagoya speech, 2026-12-05):**

- **Cheap and local: yes.** Qwen3.5-9B at 4 bits runs on the M4 Pro with 24 GB at about 48 tokens a second for one request, and about
  157 tokens a second in all with six requests at once on one loaded model. It uses 6 to 9.4 GB. No account, no token bill.
- **Good enough for one role, on this passage: the back-translator** (taken back on 2026-12-06, see above). It translated four planted errors as they stand and repaired none of them from memory
  (Claude Sonnet repaired two of the four). It is also a second model family in a blind role, which answers the weak point in
  `mts/roles/README.md`: "All model roles are Claude models. They share training and can be wrong together." It still lost the meaning
  of the Nagoya negative ん once in three tries.
- **Usable only as an extra voice: the adversarial reader.** It raised two or three of the twelve points Claude Sonnet raised, missed the
  best ones (さばく heard as 捌く, 滅びる heard through karma), and added points that do not hold.
- **Must stay on a strong model: the accuracy checker and the dialect checker,** and by the same reasoning every role that needs the Greek
  or a judgement (source reader, drafter, doctrine reader, editor, recheck). The 9B accuracy checker missed light and darkness changed
  round and called every unit of the two clean verses "changed". The 9B dialect checker called 愛したで an Osaka form and the
  negative ん slang.

So: a few Qwen workers for the blind and cheap roles, many at once; the roles that decide stay where they are.

## What runs on this Mac

Apple M4 Pro, 14 CPU cores, 24 GB unified memory (`sysctl hw.memsize`), about 29 GB of free disk. By default macOS lets the GPU use about
74% of the memory, 17.76 GiB on a 24 GB M4 Pro ([Kartit](https://www.kartit.net/blog/qwen38-27b-24gb-macbook)).

| Model (open weights, Apache-2.0) | 4-bit size (MLX) | Fits here? | Chosen |
|---|---|---|---|
| [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | 3.1 GB | yes | small, measured |
| [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | 6.0 GB | yes | mid, measured |
| Qwen3-14B | 8.3 GB | yes | not measured |
| Qwen3-30B-A3B-Instruct-2507 | 17.2 GB | tight | not measured |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B), Qwen3.5/3.6-27B | 16.1 GB | risky: a 24 GB M4 Pro had three kernel panics at Q4 ([Kartit](https://www.kartit.net/blog/qwen38-27b-24gb-macbook)) | no |
| Qwen3.5/3.6-35B-A3B | 20.4 GB | no | no |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (2026-12-03) | 24.4 GB at 3 bits, 31.3 GB at 4 bits | no, not in memory and not on the free disk | no |

The newest small dense Qwen models are still Qwen3.5 (0.8B to 9B). Sizes are from the Hugging Face API, 2026-12-05.

**Runner: [mlx-lm](https://github.com/ml-explore/mlx-lm) (MIT), Apple's own library for Apple Silicon.** It installs with pip, needs no app
and no permission card, and its `mlx_lm.server` speaks the OpenAI chat API and batches requests that arrive together. Ollama and llama.cpp's
`llama-server` speak the same API, so the backend below works with them too; they were not installed or measured here. Community runs on an
M4 Pro give Qwen3.5-9B at 4 bits 49.3 tokens a second under an MLX server ([oMLX](https://omlx.ai/benchmarks/gu4xgtya)); we measured 47.6.

**What published numbers say about the languages** (none of them is about Bible text):

| Language | Evidence |
|---|---|
| Japanese | INCLUDE and MMMLU in Japanese, non-thinking: Qwen3-4B 76.5 / 64.8, Qwen3-8B 82.4 / 69.9, Qwen3-32B 92.2 / 78.0 ([Qwen3 report, table 29](https://arxiv.org/html/2505.09388v1)). Qwen3.5-9B multilingual: MMMLU 81.2, WMT24++ 72.6; 4B: 76.1 and 66.6 ([model card](https://huggingface.co/Qwen/Qwen3.5-9B)). |
| Japanese dialects | Nothing for Nagoya or Mikawa, and no dialect test of any Qwen. The closest: dialect to English over 20 Japanese dialects, text models keep 0.73 to 0.86 of their standard-Japanese score ([Mizumoto et al. 2026](https://arxiv.org/html/2606.25436)); Qwen not tested. |
| Koine Greek | Nothing for Qwen. INCLUDE has Modern Greek only. The one Ancient to Modern Greek benchmark ([LREC 2026](https://aclanthology.org/2026.lrec-1.684/)) did not test Qwen. |
| Urdu | Qwen3-8B on [UrduMMLU](https://mbzuai-nlp.github.io/UrduMMLU/): 30.8% on Urdu literature with English instructions, 17.4% with Urdu instructions; the best model about 90%. Not measured here. |

Outside work on small judges agrees with what we saw: only the largest judges agree reasonably with people
([Thakur et al.](https://arxiv.org/abs/2406.12624)), and for low-resource translation, prompted models without a reference did worse than
trained quality models ([LoResLM 2025](https://aclanthology.org/2025.loreslm-1.33)).

## What was measured

The prompts are the files of the Claude runs, byte for byte, so the answers can be set side by side:
`mts/pilot/runs/Jhn.3.16-21.ja-nagoya` (the real draft) and `mts/pilot/runs/Jhn.3.16-21.ja-nagoya.planted` (the same draft with four errors
planted on purpose; see its `RESULT.md`). No thinking, temperature 0.7, top_p 0.8, top_k 20, one try each. Every number and answer is in
[`mts/pilot/local-qwen/`](../../mts/pilot/local-qwen/) (`numbers.json`, `answers/`), each answer with the sha256 of its prompt.

### Speed and memory

| Role (prompt size) | Model | Seconds | Tokens a second (prompt / writing) | Peak memory | Shape |
|---|---|---|---|---|---|
| Back-translator (0.7k tokens) | 4B | 12 to 14 | 220 to 825 / 81 | 3.5 GB | accepted twice |
| Back-translator | 9B | 12; 170 | 398 to 421 / 48 | 6.1 GB | accepted; refused once (it repeated "n, n, n" to the limit) |
| Adversarial reader (1.3k) | 4B | 30 | 859 / 80 | 3.9 GB | accepted |
| Adversarial reader | 9B | 49 | 445 / 48 | 6.4 GB | refused: a field left out |
| Dialect checker (6.8k) | 4B | 118 | 839 / 73 | 4.5 GB | refused: repeated to the 8,000 token limit |
| Dialect checker | 9B | 38 | 464 / 47 | 7.2 GB | refused: a field left out |
| Accuracy checker (28.8k) | 4B | 143 | 714 / 58 | 6.7 GB | refused: a field left out |
| Accuracy checker | 9B | 277 | 425 / 39 | 9.4 GB | accepted |

Five of ten answers had the wrong shape on the first try. The pipeline refuses those and asks again. With the presence penalty of 1.5 that the
[Qwen3.5-9B card](https://huggingface.co/Qwen/Qwen3.5-9B) recommends for non-thinking use, the two roles sent through `mts/ask_model.py` were both accepted on the first try.

For comparison, the Claude roles of the first Nagoya run used about 932,000 tokens for six verses, most of it the fixed cost of starting
an agent (`mts/roles/README.md`). Electricity was not measured.

### Many workers at once

One Qwen3.5-9B loaded once in `mlx_lm.server`, the adversarial reader's prompt sent N times at the same moment:

| Workers | Seconds until all were done | Tokens a second, all together |
|---|---|---|
| 1 | 53 | 42 |
| 3 | 61 | 88 |
| 6 | 85 | 157 |

Three workers cost little more time than one. With 24 GB, more copies of the model do not fit; one model with many requests does.
**A request that carries a `seed` is served on its own**: with seeds the same test gave 43 tokens a second at 1, 3 and 6 workers.

### Quality, set against the Claude roles

**Back-translator on the planted draft** (does it repair errors from memory?):

| Planted error | Claude Sonnet 5.5 | Qwen3.5-4B | Qwen3.5-9B |
|---|---|---|---|
| 3:16, a sentence added (みんな必ず天国に行ける) | translated it | translated it | translated it |
| 3:17, "not" dropped | translated it broken | translated it broken | translated it broken |
| 3:18, "already" dropped | **put "already" back** | left it out | left it out |
| 3:19, light and darkness changed round | **gave the known verse too** | translated it as planted | translated it as planted |

**Errors of its own:** the Nagoya negative ん (さばかれん, not judged; あばかれんように, so as not to be exposed) was read as positive by the
4B model in 4 of 12 lines and by the 9B model in 1 of 18. On the real draft the 9B back-translation, done through the pipeline, is right in
all six lines (`runs/Jhn.3.16-21.ja-nagoya.local-qwen`). Both Qwen models said that they recognized the text, as Sonnet did.

**Accuracy checker on the planted draft** (Claude Opus 5.5 found all four and nothing serious on verses 20 and 21):

| | Opus 5.5 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|
| "not" dropped (3:17) | critical | **critical** | missed: says the negation is there |
| sentence added (3:16) | critical | listed as added meaning, not as a finding | minor |
| "already" dropped (3:18) | major | noted in the unit, no finding | noted in the unit |
| light and darkness (3:19) | critical | **missed: the unit is called kept** | missed |
| units called "changed" | 5 of 29 | 26 of 29, all 9 of the clean verses 20 and 21 | 29 of 29 |

**Adversarial reader on the real draft** (Sonnet gave 12 points). By my reading, the 4B model raised 2 of them clearly and 2 in part, and
the 9B model 2 or 3 clearly and 1 or 2 in part, in each of two tries. Neither heard さばく as 捌く, 滅びる through karma and rebirth, or the god who
fathers a child as in a myth. Each try added one to three points that do not hold, such as あばかれん "sounding like a magic spell". This
was not scored by a person.

**Dialect checker on the real draft** (Opus listed 10 forms, each with the feature id of the dialect reference): the 9B model listed 9,
four of them not dialect or not in the text as named, missed 信じん, しとる, 来ん and あばかれんように, cited "GAJ" in place of a feature id,
and said that 愛したで looks like Osaka and that the negative ん is slang. The 4B model gave no answer. That is worse than no checker, because
it sounds sure.

The benchmark in `bench/` scores translations, not role answers, so it did not apply here. The planted errors are the ground truth we used.

## Which roles, and how to run the workers

| Role | Where | Why |
|---|---|---|
| Source reader, drafter, doctrine reader, editor, recheck | strong model | need the Greek and judgement; the local accuracy checker, the nearest measured role, failed |
| Accuracy checker | strong model | measured: missed a reversal, false alarms on clean verses |
| Dialect checker | strong model | measured: false claims stated with confidence |
| Consistency and key terms | script | no model |
| Back-translator | **local Qwen3.5-9B** | measured: repaired nothing from memory; a second model family in a blind role |
| Adversarial reader | local Qwen as a second voice beside the strong one, never in its place | measured: cheap, shallow, some false points |

```mermaid
flowchart LR
  D[Drafter<br/>strong model] --> S[Script:<br/>key terms]
  D --> Q{{One local Qwen3.5-9B<br/>mlx_lm.server<br/>batches the requests}}
  Q --> BT[Back-translator<br/>one request per run folder]
  Q --> AR[Adversarial reader<br/>second voice]
  BT --> AC[Accuracy checker<br/>strong model]
  D --> AC
  D --> DR[Doctrine reader<br/>strong model]
  D --> DC[Dialect checker<br/>strong model]
  D --> AR2[Adversarial reader<br/>strong model]
  S --> E[Editor<br/>strong model]
  AC --> E
  DR --> E
  DC --> E
  AR2 --> E
  AR --> E
  E --> P[People decide]
```

**N workers** are N requests to one loaded model, not N models. `mts/ask_model.py` sends every role it is given at the same time:

```
pip install mlx-lm                                                        # once; MIT
python3 -m mlx_lm server --model mlx-community/Qwen3.5-9B-4bit --port 8080   # loads the model once
python3 -I mts/ask_model.py RUN2 back-translator --any-role --model mlx-community/Qwen3.5-9B-4bit   # RUN2: a second voice, own run folder
```

A run has one answer per role, so a local adversarial reader would take the place of the strong one. As a second voice it goes in a run folder
of its own with the same draft, as in `runs/Jhn.3.16-21.ja-nagoya.local-qwen`: `ask_model.py RUN2 back-translator adversarial-reader --any-role ...`.
Sending each verse as its own request is not built: the prompts are made per run.

- It sends the prompt file that `pipeline.py prepare` wrote and hands the answer to `pipeline.record()`, so the log names the model and
  keeps both sha256 sums, and a wrong shape is refused and asked again (`--tries`, default 2). Nothing about the roles or their barriers changes.
- It accepts only roles measured as good enough (`LOCAL_OK`, empty since 2026-12-06); `--any-role` overrides that and says so in the log. It sends only to a
  server on this computer unless `--remote` is given.
- Several passages or several roles at once: one `ask_model.py` per run folder, or several roles in one call; the server batches all of them. Three to six requests at a time is where
  the measurement above stops.
- Ollama (`--endpoint http://127.0.0.1:11434/v1`) and llama.cpp's `llama-server` should work the same way; not tried here.

## Limits of this test

- One passage, one dialect, one try per role and model. Errors chosen by us, in a verse every model knows. Not a rate.
- "Raised the same point" and "does not hold" are my reading as the engineer, not a person's review.
- Thinking mode, Qwen3-14B and Qwen3-30B-A3B were not measured. A larger Qwen would need a computer with more memory.
- Constrained JSON output (llama.cpp's `json_schema`, Ollama's `format`) would stop refusals for shape; not tried.
- Urdu and other languages were not measured.

## What was reused

| Project | Licence | Used for |
|---|---|---|
| [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-9B), weights converted by [mlx-community](https://huggingface.co/mlx-community/Qwen3.5-9B-4bit) | Apache-2.0 | the models |
| [mlx-lm](https://github.com/ml-explore/mlx-lm) | MIT | running and serving them, batching |
| The OpenAI chat API shape | (an interface) | the one call in `mts/ask_model.py`, so any local server works |

New here: only the small client that connects the existing pipeline to such a server, and the measurement.
