"""Read and write benchmark inputs (see bench/FORMAT.md)."""
import json
import os
import re

from . import refs

TEXT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # bench/text (BB-Text)
BENCH = os.path.dirname(TEXT)                                         # bench (shared ground truth)
ROOT = os.path.dirname(BENCH)
TEXTS = os.environ.get('BB_TEXTS') or os.path.join(ROOT, 'data', 'bench-texts')
TARGETS = os.path.join(TEXT, 'targets')
GROUNDTRUTH = os.path.join(BENCH, 'groundtruth')
RESULTS = os.path.join(TEXT, 'results')
REVIEWS = os.path.join(TEXT, 'reviews')

REQUIRED = ('id', 'name', 'language', 'year', 'publisher', 'licence', 'can_publish_text')
KINDS = ('translation', 'screen-adaptation', 'mts-draft')
ID_RE = re.compile(r'^[a-z0-9-]+$')


def load_target(tid, targets_dir=None):
    path = os.path.join(targets_dir or TARGETS, tid + '.json')
    with open(path, encoding='utf8') as f:
        meta = json.load(f)
    validate_target(meta)
    if meta['id'] != tid:
        raise ValueError('%s: id %r does not match file name' % (path, meta['id']))
    return meta


def validate_target(meta):
    missing = [k for k in REQUIRED if k not in meta]
    if missing:
        raise ValueError('target %r missing fields: %s' % (meta.get('id'), ', '.join(missing)))
    if not ID_RE.match(meta['id']):
        raise ValueError('target id must match [a-z0-9-]+: %r' % meta['id'])
    if not isinstance(meta['can_publish_text'], bool):
        raise ValueError('can_publish_text must be true or false')
    if meta.get('kind', 'translation') not in KINDS:
        raise ValueError('kind must be one of %s' % ', '.join(KINDS))


def text_path(tid, texts_dir=None):
    return os.path.join(texts_dir or TEXTS, tid + '.jsonl')


def load_text(path):
    """Return an ordered dict ref -> record. Records keep optional fields (added, omitted, merged_into)."""
    out = {}
    with open(path, encoding='utf8') as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            try:
                ref = refs.norm(rec['ref'])
            except (KeyError, ValueError) as e:
                raise ValueError('%s line %d: %s' % (path, n, e))
            rec['ref'] = ref
            rec['text'] = rec.get('text') or ''
            if ref in out:
                # Duplicate verse: keep both pieces in order (some files split a verse around a heading).
                if rec['text']:
                    if out[ref]['text']:
                        out[ref]['text'] = (out[ref]['text'] + ' ' + rec['text']).strip()
                    else:
                        out[ref] = rec
            else:
                out[ref] = rec
    return out


def write_text(path, records):
    """records: iterable of (ref, text) or dicts. Writes in canonical book order."""
    rows = []
    for r in records:
        rec = dict(r) if isinstance(r, dict) else {'ref': r[0], 'text': r[1]}
        rec['ref'] = refs.norm(rec['ref'])
        rows.append(rec)
    rows.sort(key=lambda r: refs.sort_key(r['ref']))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf8') as f:
        for rec in rows:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    return len(rows)


def load_json(name, folder=None):
    with open(os.path.join(folder or GROUNDTRUTH, name), encoding='utf8') as f:
        return json.load(f)
