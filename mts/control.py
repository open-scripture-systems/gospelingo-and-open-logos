"""The single-prompt control: does the role pipeline give a better draft than one good prompt?

    python3 -I mts/pipeline.py new RUN_C Jhn.3.14-21 ja-nagoya --open-text jpnm --brief-from pilot/runs/RUN_P --variant drafter=single-prompt
    python3 -I mts/control.py final-as-draft mts/pilot/runs/RUN_P RUN_F     # the pipeline's final text, as a draft to check again
    (then the same checking roles on RUN_C and RUN_F: back-translator, accuracy-checker, doctrine-reader, dialect-checker, adversarial-reader)
    python3 -I mts/control.py compare RUN_C RUN_F                          # findings by role and severity, script counts
    python3 -I mts/control.py bench RUN_C TARGET_ID                        # the control's text for the benchmark (data/bench-texts/TARGET_ID.jsonl)

The control (RUN_C) gets one prompt in the drafter's place (mts/roles/single-prompt_v1.md): the drafter's inputs without the source
brief, and the instruction to read, draft and check itself. RUN_F holds the text the role pipeline ended with (drafter, editor and any
person's decision). Both are then read by the same checking roles with the same models, so their findings can be set side by side.
The source brief is copied into both only because the accuracy checker gives a status to each of its units; the control never saw it.

A finding count is not a quality measure (mts/roles/README.md), and one passage is one passage. Standard library only.
"""
import argparse, copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline as pl  # noqa: E402

CHECKERS = ('back-translator', 'accuracy-checker', 'doctrine-reader', 'dialect-checker', 'adversarial-reader')


def final_as_draft(src, out, when=None):
    """A run folder whose draft is the final text of the run src, ready for the checking roles."""
    if os.path.exists(out):
        raise ValueError('%s exists' % out)
    man = pl.load(os.path.join(src, 'run.json'))
    draft = copy.deepcopy(pl.output(src, 'drafter'))
    final = {v['ref']: v for v in pl.current_verses(src)}
    draft['verses'] = [copy.deepcopy(final[v['ref']]) for v in draft['verses']]
    note = 'the final text of %s (drafter, editor and any person\'s decision), copied as a draft to be checked again beside the single-prompt control' % os.path.basename(os.path.normpath(src))
    pl.dump(dict({k: v for k, v in man.items() if k != 'deviation'}, copied_from=os.path.basename(os.path.normpath(src)),
                 label='CONTROL TEST. ' + man['label']), os.path.join(out, 'run.json'))
    for rid, data in (('source-reader', pl.output(src, 'source-reader')), ('drafter', draft)):
        pl.dump(data, pl.output_path(out, rid))
        pl.log(out, {'role': rid, 'version': pl.role(rid)['version'], 'type': 'script', 'author': 'mts/control.py', 'timestamp': when or pl.now(),
                     'accepted': True, 'problems': [], 'note': 'copied from %s' % os.path.basename(os.path.normpath(src)) if rid == 'source-reader' else note,
                     'output_sha256': pl.sha(json.dumps(data, ensure_ascii=False, sort_keys=True))})
    return out


def same_draft(src, out, when=None):
    """A run folder that starts from the first draft of the run src (its source brief and its drafter's answer, as they were), so the
    roles after the drafter can be run again with today's prompts and checks: for example editor version 2 and the number and name
    checks (mts/pilot/RERUN-V2.md)."""
    if os.path.exists(out):
        raise ValueError('%s exists' % out)
    man = pl.load(os.path.join(src, 'run.json'))
    name = os.path.basename(os.path.normpath(src))
    pl.dump(dict({k: v for k, v in man.items() if k != 'deviation'}, copied_from=name, label='RERUN. ' + man['label']), os.path.join(out, 'run.json'))
    for rid in ('source-reader', 'drafter'):
        data = pl.output(src, rid)
        pl.dump(data, pl.output_path(out, rid))
        pl.log(out, {'role': rid, 'version': pl.role(rid)['version'], 'type': 'script', 'author': 'mts/control.py', 'timestamp': when or pl.now(),
                     'accepted': True, 'problems': [], 'note': 'copied from %s, the %s as it was there' % (name, 'first draft' if rid == 'drafter' else 'source brief'),
                     'output_sha256': pl.sha(json.dumps(data, ensure_ascii=False, sort_keys=True))})
    return out


def summary(run):
    """Findings of the checking roles and the script, by role and by severity (or by kind where a role gives no severity), the
    accuracy checker's unit statuses, and the script's counts."""
    by = {}
    for f in pl.finding_list(run):
        key = f.get('severity') or f.get('category', '')
        by.setdefault(f['role'], {}).setdefault(key, 0)
        by[f['role']][key] += 1
    units = {}
    for u in pl.output(run, 'accuracy-checker')['units']:
        units[u['status']] = units.get(u['status'], 0) + 1
    return {'findings_by_role': by, 'findings': sum(sum(d.values()) for d in by.values()),
            'major_or_critical': sum(d.get('major', 0) + d.get('critical', 0) for d in by.values()),
            'units': units, 'script_counts': pl.latest_script_result(run)['counts']}


def bench(run, target, texts_dir=None):
    """The control's text as benchmark input: RUN/bench.jsonl, and a copy in data/bench-texts (not in git) under the target's id.
    run_report.py is not used, because a control run has no editor and its drafts file would overwrite the pipeline run's."""
    import run_report
    rows = run_report.bench_rows(run)
    texts = texts_dir or os.path.join(os.path.dirname(HERE), 'data', 'bench-texts')
    os.makedirs(texts, exist_ok=True)
    for path in (os.path.join(run, 'bench.jsonl'), os.path.join(texts, target + '.jsonl')):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
    return len(rows)


def compare(control, final):
    return {os.path.basename(os.path.normpath(r)): summary(r) for r in (control, final)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('final-as-draft'); p.add_argument('src'); p.add_argument('out')
    p = sub.add_parser('same-draft'); p.add_argument('src'); p.add_argument('out')
    p = sub.add_parser('compare'); p.add_argument('control'); p.add_argument('final')
    p = sub.add_parser('bench'); p.add_argument('run'); p.add_argument('target')
    a = ap.parse_args(argv)
    if a.cmd == 'final-as-draft':
        print(final_as_draft(a.src, a.out))
    elif a.cmd == 'same-draft':
        print(same_draft(a.src, a.out))
    elif a.cmd == 'bench':
        print('%d verses written' % bench(a.run, a.target))
    else:
        print(json.dumps(compare(a.control, a.final), ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
