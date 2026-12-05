"""Write a draft as USFM, the format Paratext, eBible.org and most Bible tools read, and read it back.

  python3 -I mts/usfm.py mts/pilot/runs/Jhn.3.16-21.ja-nagoya          # writes DRAFT.usfm in the run folder

Added words become \\add ...\\add*, notes become footnotes (\\f + \\fr 3.16 \\ft ...\\f*), and the label stands in \\rem lines and in the first note, so that it cannot
be lost when someone copies the file. Who or what wrote each verse stays in the run folder (log.jsonl, HANDOVER.json); USFM has no marker for it.
Markers as in https://docs.usfm.bible/usfm/3.1/ . Standard library only.
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_context_notes as bcn  # noqa: E402
import pipeline as pl  # noqa: E402
import render  # noqa: E402

LABEL_FOOTNOTE = '機械の下書きです。人はまだ確かめていません。聖書本文ではありません。'


def to_usfm(passage, name, verses, label=pl.LABEL, remarks=()):
    book = passage.split('.')[0]
    out = ['\\id %s %s' % (bcn.USFM[book], name), '\\usfm 3.0', '\\ide UTF-8', '\\rem %s' % label] + ['\\rem %s' % r for r in remarks]
    chapter = None
    for n, v in enumerate(verses):
        _, c, vs = v['ref'].split('.')
        if c != chapter:
            out += ['\\c %s' % c, '\\p']
            chapter = c
        text = render.BRACKETS.sub(lambda m: '\\add %s\\add*' % m.group(0)[1:-1], v['text'])
        notes = ([LABEL_FOOTNOTE] if n == 0 else []) + list(v.get('notes', []))
        out.append('\\v %s %s%s' % (vs, text, ''.join('\\f + \\fr %s.%s \\ft %s\\f*' % (c, vs, x) for x in notes)))
    return '\n'.join(out) + '\n'


def from_usfm(text):
    """[{'ref', 'text' with added words in brackets, 'notes'}]: enough to check that nothing is lost on the way."""
    book = {v: k for k, v in bcn.USFM.items()}[re.search(r'^\\id (\w+)', text, re.M).group(1)]
    out, chapter = [], None
    for line in text.splitlines():
        m = re.match(r'\\c (\d+)', line)
        if m:
            chapter = m.group(1)
        m = re.match(r'\\v (\d+) (.*)', line)
        if m:
            notes = re.findall(r'\\f \+ \\fr \S+ \\ft (.*?)\\f\*', m.group(2))
            body = re.sub(r'\\f \+ .*?\\f\*', '', m.group(2))
            out.append({'ref': '%s.%s.%s' % (book, chapter, m.group(1)), 'text': re.sub(r'\\add (.*?)\\add\*', r'［\1］', body),
                        'notes': [n for n in notes if n != LABEL_FOOTNOTE]})
    return out


def run_usfm(run):
    man = pl.load(os.path.join(run, 'run.json'))
    base = 'Byzantine (Robinson-Pierpont 2005)' if man['base'] == 'Byz' else man['base']
    return to_usfm(man['passage'], 'MTS draft, %s' % man['profile'], pl.current_verses(run), label=man['label'],
                   remarks=['Greek base text: %s, words as tagged in STEPBible TAGNT (CC BY 4.0)' % base, 'Licence of this draft: not decided',
                            'Made by mts/pipeline.py, run %s' % os.path.basename(os.path.normpath(run))])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    run = ap.parse_args(argv).run
    path = os.path.join(run, 'DRAFT.usfm')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(run_usfm(run))
    print(path)


if __name__ == '__main__':
    main()
