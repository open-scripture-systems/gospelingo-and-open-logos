"""mts/ask_model.py: role prompts sent to a local OpenAI-style server, answers recorded through pipeline.record(). A stub server, no model."""
import contextlib, http.server, io, json, os, sys, tempfile, threading, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'mts'))
sys.path.insert(0, os.path.join(ROOT, 'tests'))
import ask_model  # noqa: E402
import pipeline as pl  # noqa: E402
from test_mts_pipeline import ANSWERS, PASSAGE, WHEN, fake_draft  # noqa: E402


class Stub(http.server.BaseHTTPRequestHandler):
    """Answers each role from ANSWERS, after a thought for a reasoning model. bad_first: roles whose first answer is broken."""
    seen, bad_first, lock = [], set(), threading.Lock()

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        prompt = body['messages'][0]['content']
        rid = 'back-translator' if 'BACK-TRANSLATOR' in prompt else 'adversarial-reader' if 'ADVERSARIAL' in prompt else 'accuracy-checker'
        with Stub.lock:
            Stub.seen.append((rid, body))
            broken = rid in Stub.bad_first
            Stub.bad_first.discard(rid)
        text = '{"verses": ' if broken else '<think>hm</think>\n' + json.dumps(ANSWERS[rid], ensure_ascii=False)
        out = json.dumps({'choices': [{'message': {'content': text}, 'finish_reason': 'stop'}],
                          'usage': {'prompt_tokens': 10, 'completion_tokens': 5}}).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *a):
        pass


class AskModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Stub)
        cls.endpoint = 'http://127.0.0.1:%d/v1' % cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        Stub.seen.clear()
        Stub.bad_first.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.run = os.path.join(self.tmp.name, 'r')
        pl.new_run(self.run, PASSAGE, 'ja-seeker', decisions='pilot/review/none.jsonl')
        for rid, data in (('source-reader', ANSWERS['source-reader']), ('drafter', fake_draft())):
            pl.prepare(self.run, rid)
            self.assertEqual(pl.record(self.run, rid, json.dumps(data, ensure_ascii=False), 'test-model', when=WHEN), [])

    def tearDown(self):
        self.tmp.cleanup()

    def main(self, *args):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return ask_model.main(list(args))

    def test_two_roles_at_once_are_recorded_with_the_model_name(self):
        code = self.main(*[self.run, 'back-translator', 'adversarial-reader', '--model', 'qwen-test', '--endpoint', self.endpoint, '--any-role'])
        self.assertEqual(code, 0)
        self.assertEqual(pl.output(self.run, 'back-translator'), ANSWERS['back-translator'])
        self.assertEqual(pl.output(self.run, 'adversarial-reader'), ANSWERS['adversarial-reader'])
        entries = [e for e in pl.read_log(self.run) if e['author'] == 'qwen-test']
        self.assertEqual(sorted(e['role'] for e in entries), ['adversarial-reader', 'back-translator'])
        self.assertTrue(all(e['accepted'] and e['note'] == 'local model; not a measured local role' for e in entries))
        self.assertEqual(pl.verify(self.run), [])
        # the server got exactly the prompt file, thinking off
        for rid, body in Stub.seen:
            with open(pl.prompt_path(self.run, rid), encoding='utf-8') as f:
                self.assertEqual(body['messages'][0]['content'], f.read())
            self.assertEqual(body['chat_template_kwargs'], {'enable_thinking': False})

    def test_a_broken_answer_is_refused_kept_and_asked_again(self):
        Stub.bad_first.add('back-translator')
        self.assertEqual(self.main(*[self.run, 'back-translator', '--model', 'qwen-test', '--endpoint', self.endpoint, '--any-role']), 0)
        log = [e for e in pl.read_log(self.run) if e['role'] == 'back-translator']
        self.assertEqual([e['accepted'] for e in log], [False, True])
        self.assertTrue(os.path.exists(os.path.join(self.run, 'refused', '04-back-translator-1.txt')))

    def test_a_role_that_must_stay_strong_is_refused_unless_asked(self):
        for rid in ('accuracy-checker', 'adversarial-reader', 'back-translator'):  # back-translator since 2026-12-05
            with self.assertRaises(SystemExit):
                self.main(*[self.run, rid, '--model', 'q', '--endpoint', self.endpoint])
        self.assertEqual(Stub.seen, [])

    def test_no_role_is_local_by_default_now(self):
        self.assertEqual(ask_model.LOCAL_OK, ())
        self.assertEqual(self.main(*[self.run, 'back-translator', '--model', 'q', '--endpoint', self.endpoint, '--any-role']), 0)
        self.assertEqual(pl.read_log(self.run)[-1]['note'], 'local model; not a measured local role')

    def test_only_this_computer_unless_remote(self):
        with self.assertRaises(ValueError):
            self.main(*[self.run, 'back-translator', '--model', 'q', '--endpoint', 'http://example.org/v1', '--any-role'])
        ask_model.check_endpoint('http://example.org/v1', remote=True)
        for ok in ('http://127.0.0.1:8080/v1', 'http://localhost:11434/v1', 'http://[::1]:8080/v1'):
            ask_model.check_endpoint(ok)

    def test_the_script_role_is_not_sent_to_a_model(self):
        with self.assertRaises(SystemExit):
            self.main(*[self.run, 'shape-and-terms', '--model', 'q', '--endpoint', self.endpoint, '--any-role'])


if __name__ == '__main__':
    unittest.main()
