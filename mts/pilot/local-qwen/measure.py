"""Run one MTS role prompt through a local MLX model and record speed, memory, shape check and answer.

usage: measure.py MODEL RUN_DIR ROLE OUT_JSON [--think] [--max N]
"""
import json, os, sys, time

# Run from a Python that has mlx-lm (pip install mlx-lm); RUN_DIR is a folder under mts/pilot/runs. Not part of make check.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import pipeline, render  # noqa: E402
import mlx.core as mx  # noqa: E402
from mlx_lm import load, stream_generate  # noqa: E402
from mlx_lm.sample_utils import make_sampler  # noqa: E402

model_id, run, rid, out = sys.argv[1:5]
think = '--think' in sys.argv
mx_tokens = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 8000
prompt_text = open(pipeline.prompt_path(run, rid), encoding='utf-8').read()

t0 = time.time()
model, tok = load(model_id)
load_s = time.time() - t0
msgs = [{'role': 'user', 'content': prompt_text}]
prompt = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False, enable_thinking=think)
mx.random.seed(0)
sampler = make_sampler(temp=0.7 if not think else 0.6, top_p=0.8 if not think else 0.95, top_k=20)
text, last = '', None
t1 = time.time()
for r in stream_generate(model, tok, prompt, max_tokens=mx_tokens, sampler=sampler):
    text += r.text
    last = r
wall = time.time() - t1
answer = text.split('</think>')[-1].strip() if '</think>' in text else text.strip()
try:
    data = render.parse_json_reply(answer)
    problems = pipeline.answer_problems(run, rid, data)
except ValueError as e:
    data, problems = None, ['not JSON: %s' % e]
res = {'model': model_id, 'role': rid, 'run': os.path.basename(run), 'thinking': think,
       'load_s': round(load_s, 1), 'wall_s': round(wall, 1),
       'prompt_tokens': last.prompt_tokens, 'prompt_tps': round(last.prompt_tps, 1),
       'generation_tokens': last.generation_tokens, 'generation_tps': round(last.generation_tps, 1),
       'peak_memory_gb': round(last.peak_memory, 2), 'finish': last.finish_reason,
       'accepted': not problems, 'problems': problems, 'answer': data, 'raw': text if problems else None}
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('answer', 'raw')}, ensure_ascii=False))
