"""How much does a checking role vary when it reads the same prompt again? And does a majority of three answers vary less?

    python3 -I mts/noise.py RUN ANSWER.json [ANSWER.json ...]       # one role prompt answered several times (default: accuracy-checker)

Every answer must be to the same stored prompt (RUN/prompts/05-accuracy-checker.txt): the same draft, the same back-translation, the
same inputs. Answers are checked with pipeline.answer_problems() but not recorded, so the run itself does not change.

Reported for single answers and for the majority of every set of three (self-consistency: Wang et al., "Self-Consistency Improves Chain
of Thought Reasoning in Language Models", 2022, arXiv 2203.11171, which takes the most frequent answer of several samples):
- units kept (out of all meaning units), and how many units get more than one status across answers;
- verses with a major or critical finding. In a majority, a verse counts when at least two of the three answers put a major finding
  on it; the findings themselves are not matched by wording, only by verse.
Standard library only. A finding count is not a quality measure; this measures how far one reader's counts move, nothing else.
"""
import argparse, itertools, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline as pl  # noqa: E402
import render  # noqa: E402

MAJOR = ('major', 'critical')


def load_answer(path):
    with open(path, encoding='utf-8') as f:
        return render.parse_json_reply(f.read())


def verses_of(ref):
    """'Jhn.3.16, Jhn.3.17' or 'Jhn.3.16; Jhn.3.17' or 'Jhn.3.16-17' -> the verse references it names."""
    out = []
    for part in re.split(r'[,;]\s*', ref or ''):
        m = re.fullmatch(r'([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)(?:-(\d+))?', part.strip())
        if m:
            b, c, v1, v2 = m.group(1), m.group(2), int(m.group(3)), int(m.group(4) or m.group(3))
            out += ['%s.%s.%d' % (b, c, v) for v in range(v1, v2 + 1)]
    return out


def reading(data):
    """{unit id: status}, the set of verses with a major finding, and the number of findings."""
    units = {u['id']: u['status'] for u in data['units']}
    majors = {v for f in data['findings'] if f.get('severity') in MAJOR for v in verses_of(f.get('ref', ''))}
    return units, majors, len(data['findings']) + len(data['added_meaning'])


def majority(readings):
    """The reading three (or more) answers agree on: each unit's most frequent status (unclear if none has a majority), and each
    verse that a majority marks as having a major finding."""
    n = len(readings)
    units = {}
    for uid in readings[0][0]:
        statuses = [r[0].get(uid) for r in readings]
        best = max(set(statuses), key=statuses.count)
        units[uid] = best if statuses.count(best) * 2 > n else 'unclear'
    verses = {v for r in readings for v in r[1]}
    majors = {v for v in verses if sum(v in r[1] for r in readings) * 2 > n}
    return units, majors, None


def spread(values):
    return {'min': min(values), 'max': max(values), 'range': max(values) - min(values), 'values': values}


def measure(run, paths, role='accuracy-checker'):
    readings, problems = [], {}
    for p in paths:
        data = load_answer(p)
        bad = pl.answer_problems(run, role, data)
        if bad:
            problems[os.path.basename(p)] = bad
            continue
        readings.append(reading(data))
    if len(readings) < 3:
        raise ValueError('fewer than three valid answers: %s' % problems)
    total = len(readings[0][0])
    kept = lambda r: sum(s == 'kept' for s in r[0].values())
    disputed = sorted(uid for uid in readings[0][0] if len({r[0][uid] for r in readings}) > 1)
    triples = [majority(list(t)) for t in itertools.combinations(readings, 3)]
    return {
        'run': os.path.basename(os.path.normpath(run)), 'answers': len(readings), 'refused': problems, 'units': total,
        'single': {'units_kept': spread([kept(r) for r in readings]),
                   'verses_with_a_major_finding': spread([len(r[1]) for r in readings]),
                   'findings': spread([r[2] for r in readings])},
        'units_with_more_than_one_status': disputed,
        'major_verses_seen_in_any_answer': sorted({v for r in readings for v in r[1]}),
        'majority_of_three': {'sets': len(triples), 'units_kept': spread([kept(t) for t in triples]),
                              'verses_with_a_major_finding': spread([len(t[1]) for t in triples])},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    ap.add_argument('answers', nargs='+')
    ap.add_argument('--role', default='accuracy-checker')
    a = ap.parse_args(argv)
    print(json.dumps(measure(a.run, a.answers, a.role), ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
