"""Import word alignments from Clear-Bible/Alignments (https://github.com/Clear-Bible/Alignments) for any language.

    python3 scripts/import_clear_alignments.py                 # every folder under data/raw/clear/<lang>/<version>/
    python3 scripts/import_clear_alignments.py spa/RV09        # one

Input per version folder (downloaded by scripts/fetch_data.sh, never edited):
    <SOURCE>-<VERSION>-<process>.json   Scripture Burrito alignment records: source MACULA ids, target token ids
    <SOURCE>-<VERSION>-<process>.toml   licence, copyright and credit of the source text, the target text and the alignment
    nt_<VERSION>.tsv                    the target text cut into tokens (id, source_verse, text, exclude, ...)
The Greek side is MACULA Greek SBLGNT (data/raw/macula/macula-greek-SBLGNT.tsv), whose ids the records use.

Output: data/clear/<lang>/<VERSION>.json (gitignored, rebuilt from the inputs):
    {"meta": {licence and credit lines from the toml, counts},
     "verses": {"BBCCCVVV": [[macula id, greek, lemma, strong, [target words], flag], ...]}}
flag is "" or "check": a content word (noun, verb, adjective, adverb, name) linked only to a short function word of
the target language (an article, a preposition, a conjunction). On the Spanish RV1909 file this catches the verses
where a link sits on the first word of a phrase instead of its head (Heb 11:1, 1 Cor 13:4), which is how the data
reads, not a numbering error on this side (checked 2026-12-10 against the tsv token ids). Pages show flagged links as
"may be off by a word", never as fact.

Licence: Clear's alignment data is CC BY 4.0 (each toml names the copyright holder); MACULA Greek is CC BY 4.0;
the target text has its own licence in the toml (RV1909: public domain).
"""
import csv
import json
import os
import re
import sys
import tomllib
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw', 'clear')
MACULA = os.path.join(ROOT, 'data', 'raw', 'macula', 'macula-greek-SBLGNT.tsv')
OUT = os.path.join(ROOT, 'data', 'clear')

# Short function words per target language: a content word linked only to one of these is flagged "check".
FUNCTION = {
    'spa': {'el', 'la', 'los', 'las', 'lo', 'un', 'una', 'de', 'del', 'a', 'á', 'al', 'en', 'con', 'por', 'para', 'y', 'e',
            'o', 'que', 'se', 'su', 'sus', 'mas', 'pues', 'porque', 'como'},
}
CONTENT = {'noun', 'verb', 'adj', 'adv', 'name'}


def macula_words(path=MACULA):
    out = {}
    with open(path, encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            out[r['xml:id']] = (r['text'], r['lemma'], ('G%04d' % int(r['strong'])) if r['strong'].isdigit() else '', r['class'])
    return out


def flag(cls, words, lang):
    fn = FUNCTION.get(lang)
    if not fn or cls not in CONTENT or not words:
        return ''
    return 'check' if all(w.lower() in fn for w in words) else ''


def import_version(folder, mac):
    lang = os.path.basename(os.path.dirname(folder))
    version = os.path.basename(folder)
    tomls = sorted(f for f in os.listdir(folder) if f.endswith('.toml'))
    if not tomls:
        raise SystemExit('no toml in ' + folder)
    meta = tomllib.load(open(os.path.join(folder, tomls[0]), 'rb'))
    records = json.load(open(os.path.join(folder, tomls[0][:-5] + '.json'), encoding='utf-8-sig'))['records']
    tokens = {}
    for name in os.listdir(folder):
        if name.endswith('.tsv'):
            with open(os.path.join(folder, name), encoding='utf-8') as f:
                for r in csv.DictReader(f, delimiter='\t'):
                    tokens[r['id']] = r['text']
    verses, flags, missing = defaultdict(list), Counter(), 0
    for rec in records:
        for sid in rec.get('source') or []:
            if sid not in mac:
                missing += 1
                continue
            greek, lemma, strong, cls = mac[sid]
            words = [tokens[t] for t in rec.get('target') or [] if t in tokens]
            fl = flag(cls, words, lang)
            flags[fl or 'ok'] += 1
            verses[sid[1:9]].append([sid, greek, lemma, strong, words, fl])
    for v in verses.values():
        v.sort(key=lambda x: x[0])
    al, src, tgt = meta.get('alignment', {}), meta.get('source', {}), meta.get('target', {})
    out = {'meta': {
        'language': lang, 'version': version, 'name': (tgt.get('name') or {}).get('eng', version) if isinstance(tgt.get('name'), dict) else tgt.get('name.eng', version),
        'alignment': {k: al.get(k, '') for k in ('identifier', 'copyright', 'license', 'process', 'scope', 'team')},
        'target_text': {'license': tgt.get('license', ''), 'url': tgt.get('url', ''), 'tokenisation': tgt.get('metadata', {})},
        'source_text': {'identifier': src.get('identifier', ''), 'license': src.get('license', ''), 'copyright': src.get('copyright', '')},
        'credit': 'Word alignment: %s, %s (Clear-Bible/Alignments). Greek: MACULA Greek SBLGNT (CC BY 4.0). Text: %s (%s).' % (
            al.get('copyright', ''), al.get('license', ''), version, tgt.get('license', '')),
        'counts': {'links': sum(flags.values()), 'checked_flag': flags['check'], 'verses': len(verses), 'source_ids_missing': missing}},
        'verses': dict(sorted(verses.items()))}
    os.makedirs(os.path.join(OUT, lang), exist_ok=True)
    path = os.path.join(OUT, lang, version + '.json')
    with open(path, 'w', encoding='utf8') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    return path, out['meta']['counts']


def main(args):
    if not os.path.isdir(RAW):
        print('no', os.path.relpath(RAW, ROOT), '(run scripts/fetch_data.sh): no Clear alignments imported')
        return
    mac = macula_words()
    folders = [os.path.join(RAW, a) for a in args] or sorted(
        os.path.join(RAW, l, v) for l in os.listdir(RAW) if os.path.isdir(os.path.join(RAW, l))
        for v in os.listdir(os.path.join(RAW, l)) if os.path.isdir(os.path.join(RAW, l, v)))
    for folder in folders:
        path, counts = import_version(folder, mac)
        print('clear:', os.path.relpath(path, ROOT), counts)


if __name__ == '__main__':
    main(sys.argv[1:])
