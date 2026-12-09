"""scripts/ship_site.py decides whether GitHub Pages built a pushed commit from two answers: the builds API and the Actions
runs. The decision is a pure function (pages_verdict), tested here with made-up answers and no network."""
import os, sys, unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
import ship_site  # noqa: E402

SHA, OLD = '10f7d25' + 'a' * 33, '280b7f8' + 'b' * 33


def run(conclusion, status='completed', sha=SHA, name='pages build and deployment', at='2026-12-08T02:08:56Z', n=1):
    return {'name': name, 'head_sha': sha, 'status': status, 'conclusion': conclusion, 'created_at': at, 'run_number': n}


class PagesVerdict(unittest.TestCase):
    v = staticmethod(ship_site.pages_verdict)

    def test_builds_api_right(self):
        self.assertIs(self.v(SHA, (SHA, 'built'), []), True)
        self.assertIs(self.v(SHA, (SHA, 'errored'), []), False)
        self.assertIsNone(self.v(SHA, (SHA, 'building'), []))

    def test_builds_api_mislabelled_but_the_run_succeeded(self):
        """2026-12-08: the build of 10f7d25 was filed under 280b7f8; its Actions run had succeeded."""
        self.assertIs(self.v(SHA, (OLD, 'built'), [run('success')]), True)
        self.assertIs(self.v(SHA, None, [run('success')]), True)

    def test_run_failure(self):
        self.assertIs(self.v(SHA, (OLD, 'built'), [run('failure')]), False)

    def test_cancelled_then_a_later_success_for_the_same_sha(self):
        runs = [run('success', at='2026-12-08T02:10:00Z', n=2), run('cancelled', at='2026-12-08T02:08:56Z', n=1)]
        self.assertIs(self.v(SHA, (OLD, 'built'), runs), True)
        self.assertIsNone(self.v(SHA, (OLD, 'built'), [run('cancelled')]))  # cancelled alone is not a failure: keep waiting
        self.assertIsNone(self.v(SHA, (OLD, 'built'), [run('failure', n=1, at='2026-12-08T02:08:00Z'), run(None, 'in_progress', n=2, at='2026-12-08T02:09:00Z')]))

    def test_nothing_yet(self):
        self.assertIsNone(self.v(SHA, None, []))
        self.assertIsNone(self.v(SHA, (OLD, 'built'), []))
        self.assertIsNone(self.v(SHA, (OLD, 'built'), [run(None, 'in_progress'), run(None, 'queued')]))

    def test_other_runs_do_not_count(self):
        self.assertIsNone(self.v(SHA, (OLD, 'built'), [run('success', sha=OLD), run('success', name='CI')]))
        self.assertIsNone(self.v(SHA, (OLD, 'built'), [run('failure', name='CI')]))


class WaitForPages(unittest.TestCase):
    """wait_for_pages asks both APIs each poll and returns what pages_verdict says (gh and sleep are mocked)."""

    def answers(self, builds, runs_json):
        def fake(cmd, **kw):
            out = builds if 'pages/builds/latest' in cmd[2] else runs_json
            return mock.Mock(returncode=0, stdout=out, stderr='')
        return fake

    def test_mislabelled_build_with_a_successful_run_is_built(self):
        import json
        with mock.patch.object(ship_site.time, 'sleep'), mock.patch.object(ship_site, 'gh_env', return_value={}), \
                mock.patch.object(ship_site.subprocess, 'run', side_effect=self.answers(OLD + ' built\n', json.dumps([run('success')]))) as sp:
            self.assertIs(ship_site.wait_for_pages(SHA, minutes=1), True)
        self.assertIn('actions/runs?head_sha=' + SHA, ' '.join(sp.call_args_list[1][0][0]))

    def test_a_bad_runs_answer_falls_back_to_the_builds_api(self):
        with mock.patch.object(ship_site.time, 'sleep'), mock.patch.object(ship_site, 'gh_env', return_value={}), \
                mock.patch.object(ship_site.subprocess, 'run', side_effect=self.answers(SHA + ' built\n', 'not json')):
            self.assertIs(ship_site.wait_for_pages(SHA, minutes=1), True)


if __name__ == '__main__':
    unittest.main()


class DraftAlignmentOffByDefault(unittest.TestCase):
    """A release leaves the unchecked Kougo-yaku alignment out unless OWS_DRAFT=1 (SOURCES.md: not published until a
    person has checked it and Kentaro says so)."""

    def test_release_builds_without_draft_unless_asked(self):
        src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts', 'ship_site.py'), encoding='utf8').read()
        self.assertIn("draft = ['--draft'] if os.environ.get('OWS_DRAFT') == '1' else []", src)
        self.assertNotIn("== '0' else ['--draft']", src)
