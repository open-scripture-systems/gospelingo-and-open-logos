"""Senses for the Word Study pages from the United Bible Societies open dictionaries, in their own share-alike files.

Source: https://github.com/ubsicap/ubs-open-license (CC BY-SA 4.0), English files:
  UBS Dictionary of New Testament Greek (UBSGreekNTDic v1.1), Louw-Nida based, and
  UBS Dictionary of Biblical Hebrew (UBSHebrewDic v0.9.4), SDBH based.
Read from data/raw/lexicon/ubs-greek-en.json and ubs-hebrew-en.json (scripts/fetch_data.sh).

Written to frontends/study/ubs/g/<first three characters>.json and frontends/study/ubs/h/..., which the site build copies
to word-study/ubs/ and hebrew/ubs/. These files are adapted from the UBS dictionaries and so are CC BY-SA 4.0 themselves;
they are kept apart from every other data file so nothing else takes that condition (like the ULT and UST rings).

Per Strong's number: a list of senses, each [domain, definition, [glosses], number of references, Louw-Nida code].
Changes made here: only the fields above are kept (the comments, which quote modern translations, are left out);
the dictionary's link markup is reduced to the word it shows; senses of one Strong's number are listed in file order.
"""
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw', 'lexicon')
OUT = os.path.join(ROOT, 'frontends', 'study', 'ubs')
FILES = {'g': 'ubs-greek-en.json', 'h': 'ubs-hebrew-en.json'}


def plain(t):
    """The dictionary's inline codes, as text: {L:word<...>} is the word, {S:...} {N:...} {A:...} {D:...} are dropped."""
    t = re.sub(r'\{L:([^<{}]*)(?:<[^>{}]*>)?\}', r'\1', t or '')
    t = re.sub(r'\{[A-Za-z]+:[^{}]*\}', '', t)
    t = re.sub(r'\[[a-z]\]', '', t)                       # sense letters after a linked word
    t = re.sub(r'\s+([,.;:)])', r'\1', re.sub(r'\s+', ' ', t)).strip()
    return re.sub(r'\(\s*\)', '', t).strip(' ;,')


def senses(entry):
    out = []
    for b in entry.get('BaseForms') or []:
        for m in b.get('LEXMeanings') or []:
            s = next((x for x in m.get('LEXSenses') or [] if x.get('LanguageCode') == 'en'), None)
            if not s or s.get('AIGenerated'):              # nothing machine-made is shown as the dictionary's own
                continue
            dom = (m.get('LEXSubDomains') or m.get('LEXDomains') or [{}])[0].get('Domain', '')
            definition = plain(s.get('DefinitionShort') or s.get('DefinitionLong') or '')
            glosses = [plain(g) for g in s.get('Glosses') or [] if plain(g)]
            if definition or glosses:
                out.append([plain(dom), definition, glosses, len(m.get('LEXReferences') or []), m.get('LEXEntryCode') or ''])
    return out


def load(path):
    by = defaultdict(list)
    with open(path, encoding='utf-8-sig') as f:
        for e in json.load(f):
            ss = senses(e)
            for code in e.get('StrongCodes') or []:
                if re.match(r'^[GH]\d{4}$', code) and ss:
                    by[code].extend(x for x in ss if x not in by[code])
    return by


def main():
    total = {}
    for lang, name in FILES.items():
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            print('no', os.path.relpath(path, ROOT), '(run scripts/fetch_data.sh): the Word Study pages will have no Senses box')
            continue
        by = load(path)
        buckets = defaultdict(dict)
        for k, v in by.items():
            buckets[k[:3]][k] = v
        out = os.path.join(OUT, lang)
        os.makedirs(out, exist_ok=True)
        for old in os.listdir(out):
            os.remove(os.path.join(out, old))
        for b, d in buckets.items():
            with open(os.path.join(out, b + '.json'), 'w', encoding='utf8') as f:
                json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        total[lang] = (len(by), sum(len(v) for v in by.values()))
    print('UBS senses:', ', '.join('%s %d words %d senses' % (k, a, b) for k, (a, b) in total.items()))


if __name__ == '__main__':
    main()
