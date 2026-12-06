"""Throughput of N concurrent requests of the same role prompt against one local server. usage: workers.py PROMPT_FILE N [N ...]"""
import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

prompt = open(sys.argv[1], encoding='utf-8').read()


def one(i):
    body = {'model': 'mlx-community/Qwen3.5-9B-4bit', 'messages': [{'role': 'user', 'content': prompt}], 'max_tokens': 3000,
            'temperature': 0.7, 'top_p': 0.8, 'top_k': 20, 'presence_penalty': 1.5,
            'chat_template_kwargs': {'enable_thinking': False}}
    req = urllib.request.Request('http://127.0.0.1:8080/v1/chat/completions', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    t = time.time()
    d = json.loads(urllib.request.urlopen(req, timeout=1800).read())
    return d['usage']['completion_tokens'], time.time() - t, d['choices'][0]['finish_reason']


for n in map(int, sys.argv[2:]):
    t = time.time()
    with ThreadPoolExecutor(n) as p:
        rs = list(p.map(one, range(n)))
    wall = time.time() - t
    toks = sum(r[0] for r in rs)
    print(json.dumps({'workers': n, 'wall_s': round(wall, 1), 'completion_tokens': toks, 'combined_tps': round(toks / wall, 1),
                      'per_request_s': [round(r[1], 1) for r in rs], 'finish': [r[2] for r in rs]}))
