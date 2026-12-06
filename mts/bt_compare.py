"""Which back-translator? Errors against the Greek, spread between samples, and a majority of three, for one draft.

    python3 -I mts/bt_compare.py RUN LABEL=ANSWER.json [LABEL=ANSWER.json ...]     # labels like qwen-1, sonnet-2

The blind back-translator sees only the numbered Japanese lines. What it can get wrong against the source and a script can see is the
polarity of a line: a "not" lost or added. So each back-translation line is held against the Greek verse of that line: the number of
negators in the Greek (pipeline.NEGATORS, by Strong's number) against the English negative words in the back-translation. A line where
they differ is an error to look at; an English paraphrase can also differ (a "not ... but" turned into "rather than"), so the lines
are listed for a person to read. Lines a model marks as unclear do not change the count.

A majority of three, for a back-translation: for each line, the version whose English negative count is the most common of the three
(the first such version if there is a tie). Every set of three samples of one model is taken.
Standard library only.
"""
import argparse, itertools, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline as pl  # noqa: E402
import render  # noqa: E402

EN_NEG = re.compile(r"\b(?:not|no|never|neither|nor|nothing|nobody|none|without|cannot)\b|n't\b", re.I)


def greek_negators(run):
    man = pl.load(os.path.join(run, 'run.json'))
    sb = pl.load(os.path.join(HERE, man['stage_b']))
    return [sum(w['strong'] in pl.NEGATORS for c in v['stage_b']['clauses'] for w in c['words']) for v in sb['verses']]


def lines(answer):
    return {str(v['n']): v['back_translation'] for v in answer['verses']}


def errors(answer, greek):
    """[line number] where the English negative count differs from the Greek negator count of that verse."""
    got = lines(answer)
    return [i + 1 for i, g in enumerate(greek) if len(EN_NEG.findall(got.get(str(i + 1), ''))) != g]


def majority(answers):
    """A back-translation made of, for each line, the version whose negative count most of the answers share."""
    out = []
    for i in range(len(answers[0]['verses'])):
        texts = [lines(a).get(str(i + 1), '') for a in answers]
        counts = [len(EN_NEG.findall(t)) for t in texts]
        best = max(set(counts), key=counts.count)
        out.append({'n': str(i + 1), 'back_translation': texts[counts.index(best)], 'unclear_words': []})
    return {'verses': out}


def compare(run, labelled):
    greek = greek_negators(run)
    by_model = {}
    single = {}
    for label, answer in labelled.items():
        e = errors(answer, greek)
        single[label] = e
        by_model.setdefault(label.rsplit('-', 1)[0], []).append(answer)
    maj = {}
    for model, answers in by_model.items():
        if len(answers) >= 3:
            sets = [errors(majority(list(t)), greek) for t in itertools.combinations(answers, 3)]
            maj[model] = {'sets': len(sets), 'lines_with_an_error': [len(s) for s in sets], 'sets_without_error': sum(not s for s in sets)}
    return {'greek_negators_per_line': greek, 'single': single,
            'single_by_model': {m: {'answers': len(a), 'lines_with_an_error': [len(single[l]) for l in labelled if l.rsplit('-', 1)[0] == m],
                                    'answers_without_error': sum(not single[l] for l in labelled if l.rsplit('-', 1)[0] == m)}
                                for m, a in by_model.items()},
            'majority_of_three': maj}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    ap.add_argument('answers', nargs='+', help='LABEL=PATH; the label before the last dash names the model')
    a = ap.parse_args(argv)
    labelled = {}
    for item in a.answers:
        label, path = item.split('=', 1)
        with open(path, encoding='utf-8') as f:
            labelled[label] = render.parse_json_reply(f.read())
    print(json.dumps(compare(a.run, labelled), ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
