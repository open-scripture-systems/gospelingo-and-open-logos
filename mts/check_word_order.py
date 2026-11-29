"""Measure how well mts/meaning.py puts TAGNT words in each edition's own order, against printed texts.

For every verse of Mark, Luke and John whose words (accent- and punctuation-free) are the same in both, compare
the order meaning.edition_words() gives with:
  SBL  SBLGNT (CC BY 4.0, Society of Biblical Literature and Logos Bible Software), data/raw/sblgnt/<Book>.txt
  Byz  Robinson-Pierpont 2005 (public domain), data/raw/byz-rp2005/<BOOK>.csv
Both are fetched by scripts/fetch_data.sh. Standard library only. Prints one JSON object.

Usage: python3 -I mts/check_word_order.py [--raw DIR]
"""
import argparse, csv, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meaning  # noqa: E402

BOOKS = (('Mrk', 'Mark', 'MAR', 16), ('Luk', 'Luke', 'LUK', 24), ('Jhn', 'John', 'JOH', 21))


def sblgnt(raw, name):
    out = {}
    path = os.path.join(raw, 'sblgnt', name + '.txt')
    if not os.path.exists(path):
        return out
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            m = re.match(r'^\S+ (\d+):(\d+)\t(.*)', line)
            if m:
                out[(int(m.group(1)), int(m.group(2)))] = [t for t in (meaning.bare(x) for x in m.group(3).split()) if t]
    return out


def rp2005(raw, code):
    out = {}
    path = os.path.join(raw, 'byz-rp2005', code + '.csv')
    if not os.path.exists(path):
        return out
    with open(path, encoding='utf-8') as f:
        for r in csv.DictReader(f):
            out[(int(r['chapter']), int(r['verse']))] = [t for t in (meaning.bare(x) for x in r['text'].split()) if t]
    return out


def measure(raw):
    result = {}
    for tagnt, sbl_name, rp_code, chapters in BOOKS:
        words = meaning.read_words(raw, tagnt, (1, 1), (chapters, 999))
        by_verse = {}
        for w in words:
            by_verse.setdefault((w['ch'], w['vs']), []).append(w)
        for edition, printed in (('SBL', sblgnt(raw, sbl_name)), ('Byz', rp2005(raw, rp_code))):
            r = result.setdefault(edition, {'same_words': 0, 'order_matches': 0, 'misses': []})
            for key, vw in sorted(by_verse.items()):
                ref = printed.get(key)
                if not ref:
                    continue
                mine = [meaning.bare(w['greek']) for w in meaning.edition_words(vw, edition)]
                if sorted(mine) != sorted(ref):
                    continue
                r['same_words'] += 1
                if mine == ref:
                    r['order_matches'] += 1
                else:
                    r['misses'].append('%s.%d.%d' % (tagnt, key[0], key[1]))
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--raw', default=os.path.join(meaning.ROOT, 'data', 'raw'))
    a = ap.parse_args(argv)
    print(json.dumps(measure(a.raw), ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
