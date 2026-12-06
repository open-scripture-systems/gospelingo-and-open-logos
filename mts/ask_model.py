"""Send role prompts to a model on this computer and record the answers, several at a time.

pipeline.py calls no model: it writes a prompt file and records an answer. This script is one optional way to get the answer: it
sends the prompt file to a local server that speaks the OpenAI chat API (mlx_lm.server, Ollama, llama.cpp's llama-server) and
hands the reply to pipeline.record(), so the log carries the model's name, the time and the sha256 of prompt and answer as for
any other answer. Nothing about the roles changes: the same prompt, the same shape check, the same refusals.

  python3 -m mlx_lm server --model mlx-community/Qwen3.5-9B-4bit --port 8080      # in another terminal (pip install mlx-lm)
  python3 -I mts/ask_model.py RUN2 back-translator adversarial-reader --any-role --model ...   # a second voice, in a run folder of its own

- Roles named together run at the same time (one thread each); the server batches them on one loaded model. Name only roles whose
  inputs are already there: prepare() refuses otherwise.
- Only roles in LOCAL_OK are accepted, because those are the ones measured as good enough on a small model
  (docs/mts/local-qwen.md). Since 2026-12-05 there are none: the back-translator was taken off after it lost the "not" of John 3:20 in
  9 of 14 samples (mts/pilot/BACK-TRANSLATOR.md). --any-role overrides that, and the log says so in its note.
- Only a server on this computer (127.0.0.1, ::1, localhost) is accepted, unless --remote is given.
- A refused answer is kept in refused/ by pipeline.record(); the role is asked again up to --tries times.

Standard library only. Tests use a stub server; nothing here imports a model library.
"""
import argparse, json, os, sys, threading, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline  # noqa: E402

# No role is good enough on a small model alone. The back-translator was, on John 3:16-21 (docs/mts/local-qwen.md), and was taken off
# on 2026-12-05: on John 3:14-21 it lost the negative of 3:20 in 9 of 14 samples, and a majority of three did not fix it
# (mts/pilot/BACK-TRANSLATOR.md). A local model is still welcome as a second voice, in a run folder of its own, with --any-role.
LOCAL_OK = ()
LOOPBACK = ('127.0.0.1', '::1', 'localhost')
_log_lock = threading.Lock()


def chat(endpoint, model, prompt, think=False, max_tokens=8000, timeout=1800):
    """One request to an OpenAI-style /chat/completions endpoint; returns (text, usage)."""
    body = {'model': model, 'messages': [{'role': 'user', 'content': prompt}], 'max_tokens': max_tokens,
            'temperature': 0.6 if think else 0.7, 'top_p': 0.95 if think else 0.8, 'top_k': 20, 'presence_penalty': 1.5,
            'chat_template_kwargs': {'enable_thinking': think}}
    # The non-thinking sampling the Qwen3.5 model card recommends (presence_penalty 1.5 among it); it stopped the endless repeats seen in the measurements.
    # No seed: mlx_lm.server serves a request with a seed on its own, so the roles would no longer run in one batch.
    req = urllib.request.Request(endpoint.rstrip('/') + '/chat/completions', data=json.dumps(body).encode('utf-8'),
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode('utf-8'))
    choice = data['choices'][0]
    text = choice['message'].get('content') or ''
    if '</think>' in text:  # a reasoning model's thoughts are not part of the answer
        text = text.split('</think>', 1)[1]
    return text.strip(), dict(data.get('usage') or {}, finish_reason=choice.get('finish_reason'))


def ask(run, rid, endpoint, model, think=False, tries=2, note=''):
    """Prepare the prompt, ask the model, record the answer. Returns a summary dict."""
    with _log_lock:
        path = pipeline.prepare(run, rid)
    with open(path, encoding='utf-8') as f:
        prompt = f.read()
    tries_done, problems, usage = 0, ['not asked'], {}
    while problems and tries_done < tries:
        tries_done += 1
        text, usage = chat(endpoint, model, prompt, think=think)
        with _log_lock:
            problems = pipeline.record(run, rid, text, model, note=note)
    return {'role': rid, 'accepted': not problems, 'tries': tries_done, 'problems': problems, 'usage': usage}


def check_endpoint(endpoint, remote=False):
    host = urllib.parse.urlparse(endpoint).hostname
    if host not in LOOPBACK and not remote:
        raise ValueError('%s is not on this computer; give --remote to send prompts there' % host)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    ap.add_argument('roles', nargs='+')
    ap.add_argument('--model', required=True, help='the model name the server knows; it goes into the log as written')
    ap.add_argument('--endpoint', default='http://127.0.0.1:8080/v1')
    ap.add_argument('--think', action='store_true', help='let a reasoning model think first (slower; off by default)')
    ap.add_argument('--tries', type=int, default=2)
    ap.add_argument('--any-role', action='store_true', help='allow a role that was not measured as good enough on a small model')
    ap.add_argument('--remote', action='store_true', help='allow a server that is not on this computer')
    a = ap.parse_args(argv)
    check_endpoint(a.endpoint, a.remote)
    for rid in a.roles:
        if pipeline.role(rid)['kind'] != 'model':
            ap.error('%s is not done by a model' % rid)
        if rid not in LOCAL_OK and not a.any_role:
            ap.error('%s stays on a strong model (docs/mts/local-qwen.md); --any-role to try anyway' % rid)
    note = 'local model' + (', thinking' if a.think else '') + ('; not a measured local role' if set(a.roles) - set(LOCAL_OK) else '')
    with ThreadPoolExecutor(max_workers=len(a.roles)) as pool:
        results = list(pool.map(lambda rid: ask(a.run, rid, a.endpoint, a.model, a.think, a.tries, note), a.roles))
    for r in results:
        print(json.dumps(r, ensure_ascii=False))
    return 0 if all(r['accepted'] for r in results) else 1


if __name__ == '__main__':
    sys.exit(main())
