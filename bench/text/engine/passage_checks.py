"""Checks for one passage that a person answers about any translation of it, built from open data and the source brief.

    python3 -m bench.text.engine.passage_checks Jhn.3.16-21 mts/pilot/runs/<run>      # writes bench/groundtruth/passages/<passage>.json

Three kinds, each answered yes, no, ambiguous or na like the creed and cross checks:
  unit         one small piece of meaning in the Greek (from the source reader of an MTS run: a model draft, no person has reviewed it)
  repetition   a word the author says more than once: does the reader hear the same word again? (counted from STEPBible TAGNT, CC BY 4.0)
  image        a figure of speech: is the image still there? (unfoldingWord Translation Notes, CC BY-SA 4.0)
  listener     a question a listener should be able to answer from this text alone (unfoldingWord Translation Questions, CC BY-SA 4.0)

"Agreement with the standard text in meaning" is measured by the same person answering the same units for both texts, side by side. No
model and no similarity number decides it. Standard library only.
"""
import json
import os
import sys

from . import textio

FOLDER = os.path.join(textio.GROUNDTRUTH, 'passages')


def build(context, brief):
    items = []
    for u in brief['units']:
        items.append({'id': 'u-' + u['id'].lower().replace('.', '-'), 'kind': 'unit', 'ref': u['ref'], 'greek': u['greek'],
                      'keep': '%s (%s)' % (u['meaning'], '; '.join(u['must_keep'])),
                      'source': 'model draft (source reader of an MTS run) over STEPBible TAGNT, CC BY 4.0'})
    for e in context['repetition']['lemmas']:
        refs = sorted(e['refs'])
        items.append({'id': 'r-%s-%s' % (context['passage'].lower().replace('.', '-'), e['strong'].lower()), 'kind': 'repetition',
                      'ref': refs[0], 'greek': e['lemma'],
                      'keep': '%s (%s) stands %d times (%s): the reader hears the same word each time' % (
                          e['lemma'], e['sense'], e['count'], ', '.join('%s x%d' % (r, len(e['refs'][r])) for r in refs)),
                      'source': e['source'] + ', ' + e['license']})
    for n, f in enumerate(context['figures'], 1):
        if f['figure'] == '123person':
            continue  # a point about who speaks, not an image
        items.append({'id': 'i-%s-%d' % (context['passage'].lower().replace('.', '-'), n), 'kind': 'image', 'ref': f['ref'], 'greek': f['greek'],
                      'keep': f['asks_of_the_draft'], 'source': '%s, %s' % (f['source_id'], f['license'])})
    for n, q in enumerate(context['comprehension_questions'], 1):
        items.append({'id': 'q-%s-%d' % (context['passage'].lower().replace('.', '-'), n), 'kind': 'listener', 'ref': q['ref'].split('-')[0],
                      'keep': 'After hearing only this text, can a listener answer: %s (%s)' % (q['question'], q['answer']),
                      'source': '%s, %s' % (q['source_id'], q['license'])})
    return {'set': 'passage', 'passage': context['passage'], 'version': '2026-12-04.1',
            'status': 'draft: the units are written by a model and no item has been reviewed by a person yet',
            'license': 'CC BY-SA 4.0 (it contains modified unfoldingWord material)',
            'purpose': ('A person answers each item for a text. For a home-language text the same items are answered for the standard text too, '
                        'so that a difference in meaning shows piece by piece.'),
            'answers': {'yes': 'the text keeps it', 'no': 'lost or changed; the reviewer writes what', 'ambiguous': 'can be heard both ways; why',
                        'na': 'the verse is not in this text'},
            'items': items}


def load(passage):
    with open(os.path.join(FOLDER, passage + '.json'), encoding='utf8') as f:
        return json.load(f)


def main(argv=None):
    a = argv or sys.argv[1:]
    passage, run = a
    with open(os.path.join(run, 'run.json'), encoding='utf8') as f:
        man = json.load(f)
    with open(os.path.join(textio.ROOT, 'mts', man['context']), encoding='utf8') as f:  # the context of the base text the run used
        ctx = json.load(f)
    with open(os.path.join(run, 'outputs', '01-source-reader.json'), encoding='utf8') as f:
        brief = json.load(f)
    data = build(ctx, brief)
    os.makedirs(FOLDER, exist_ok=True)
    with open(os.path.join(FOLDER, passage + '.json'), 'w', encoding='utf8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('%d items -> %s' % (len(data['items']), os.path.join(FOLDER, passage + '.json')))


if __name__ == '__main__':
    main()
