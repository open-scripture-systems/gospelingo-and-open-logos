"""Japanese, Chinese and Urdu words for the partial Strong's concordance (data/concordance/), by statistical word alignment
of the whole New Testament with eflomal, measured against the repo's Kougo-yaku alignment and checked against open lexicons.
The method, its sources and its measured accuracy are in research/concordance-alignment-method.md; the result is
data/concordance/aligned.tsv, which scripts/learn_pairs.py folds into strongs.tsv.

    python3 scripts/concordance_align.py corpus      write the parallel New Testaments (Greek Strong's numbers | target words)
    python3 scripts/concordance_align.py align       run eflomal on each (needs eflomal-align on PATH, or EFLOMAL=<path>)
    python3 scripts/concordance_align.py evaluate    score the Kougo-yaku run against the Kougo-yaku alignment; pick the threshold
    python3 scripts/concordance_align.py rows        write data/concordance/aligned.tsv for the unit verses, with the checks
    python3 scripts/concordance_align.py all         all four

Only `align` needs software outside the standard library: eflomal 2.0.0 (GPL-3.0, https://github.com/robertostling/eflomal),
and the tokenizers fugashi 1.5 with unidic-lite 1.0.8 (Japanese, MIT and BSD) and jieba 0.42.1 (Chinese, MIT), used by
`corpus`. The work files go to data/concordance/.work/ (gitignored). Inputs: data/raw (scripts/fetch_data.sh) and the built
Study Workspace texts (frontends/workspace/data/t), the same verse text the learning app shows.

Nothing is guessed: a cell is filled only where the aligner links the word in enough of its runs (the threshold, chosen by
measured precision on Japanese), and the filled word is always a run of the verse exactly as printed.
"""
import csv, json, math, os, random, re, subprocess, sys, unicodedata, zipfile
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
RAW = os.path.join(ROOT, 'data', 'raw')
WS_T = os.path.join(ROOT, 'frontends', 'workspace', 'data', 't')
CONC = os.path.join(ROOT, 'data', 'concordance')
WORK = os.path.join(CONC, '.work')
ALIGNED = os.path.join(CONC, 'aligned.tsv')
QUALITY = os.path.join(CONC, 'quality.json')
SPOT = os.path.join(CONC, 'spot-check.tsv')
REJECTED = os.path.join(CONC, 'rejected.tsv')  # cells a reader judged wrong: left empty

# The texts aligned to the Greek. kougo is aligned only to measure the aligner against the Kougo-yaku alignment.
TEXTS = ('kougo', 'jpnm', 'zh', 'ur')
RUNS = 20           # independent eflomal runs per direction; a link's confidence is the share of the 2 x RUNS runs that make it
SEED = 20261210     # the seed of the spot-check draws
NT = ['Mat', 'Mrk', 'Luk', 'Jhn', 'Act', 'Rom', '1Co', '2Co', 'Gal', 'Eph', 'Php', 'Col', '1Th', '2Th', '1Ti', '2Ti', 'Tit',
      'Phm', 'Heb', 'Jas', '1Pe', '2Pe', '1Jn', '2Jn', '3Jn', 'Jud', 'Rev']
USFM_BOOK = {b.upper(): b for b in NT}
USFM_BOOK.update({'MRK': 'Mrk', 'PHP': 'Php', 'JAS': 'Jas', 'JUD': 'Jud'})
PUNCT = set('，。；：！？、“”‘’「」『』（）()《》〈〉…\u2014,.;:!?"\'،۔؛؟٫٬[]·')
URDU_MARKS = re.compile('[\u0610-\u061a\u064b-\u0652\u0670\u0654\u0655]')  # Urdu diacritics: short vowels, shadda, sukun, superscript alef, hamza, takhallus


def strong_of(s):
    """G0025, G2424G, G1161 -> G25, G2424, G1161 (the form of strongs.tsv)."""
    m = re.match(r'([GH])0*(\d+)', s or '')
    return m.group(1) + m.group(2) if m else ''


# ---------------------------------------------------------------- texts

def greek():
    import kougo_align_prep
    verses, _ = kougo_align_prep.read_greek()
    return {r: [strong_of(g['s']) or 'G0' for g in ws] for r, ws in verses.items()}


def built(text, ref):
    book, ch, n = ref.split('.')
    p = os.path.join(WS_T, text, book, ch + '.json')
    if not os.path.exists(p):
        return ''
    with open(p, encoding='utf8') as f:
        v = json.load(f)['v'].get(n)
    if v is None:
        return ''
    return v if isinstance(v, str) else ''.join(seg[0] for seg in v)


def target_verses(text, refs):
    if text == 'kougo':
        import kougo_align_prep
        ja, joined = kougo_align_prep.read_kougo()
        back = {o: t for t, o in kougo_align_prep.BOOKS}
        skip = {o for rest in joined.values() for o in rest} | set(joined)  # verses printed together: left out of training
        out = {}
        for key, t in ja.items():
            b, ch, v = key.split('.')
            if b in back and key not in skip and t:
                out['%s.%s.%s' % (back[b], ch, v)] = t
        return out
    if text in ('jpnm', 'ur'):
        folder = 'jpnm' if text == 'jpnm' else 'urd'
        return {r: t for r in refs for t in [built(folder, r)] if t}
    if text == 'zh':
        import learn_pairs
        out = {}
        with zipfile.ZipFile(os.path.join(RAW, 'cmncbs-usfm', 'cmncbs_usfm.zip')) as z:
            for name in z.namelist():
                m = re.match(r'\d+-([1-3A-Z]{3})cmncbs\.usfm$', os.path.basename(name))
                if not m or m.group(1) not in USFM_BOOK:
                    continue
                book = USFM_BOOK[m.group(1)]
                t = z.read(name).decode('utf8')
                for cm in re.finditer(r'\\c (\d+)\b(.*?)(?=\\c \d|\Z)', t, flags=re.S):
                    for vm in re.finditer(r'\\v (\d+)(?:-(\d+))?\s(.*?)(?=\\v \d|\Z)', cm.group(2), flags=re.S):
                        if vm.group(2):
                            continue  # a verse range printed as one: left out of training
                        s = learn_pairs.strip_usfm(vm.group(3)).replace(' ', '')
                        if s:
                            out['%s.%s.%s' % (book, cm.group(1), vm.group(1))] = s
        return out
    raise SystemExit(text)


_TAGGER = None


def tokens(text, lang):
    """[(surface, start, end, pos)] covering the words of a verse, punctuation left out. pos is the UniDic part of speech for
    Japanese (pos1/pos2), '' otherwise. The aligner sees norm(surface)."""
    global _TAGGER
    out = []
    if lang == 'ja':
        if _TAGGER is None:
            import fugashi
            _TAGGER = fugashi.Tagger()
        at = 0
        for w in _TAGGER(text):
            s = w.surface
            i = text.find(s, at)
            if i < 0:
                continue
            at = i + len(s)
            if all(c in PUNCT or unicodedata.category(c).startswith('P') for c in s):
                continue
            out.append((s, i, at, '%s/%s' % (w.feature.pos1, w.feature.pos2)))
    elif lang == 'zh':
        import jieba
        jieba.setLogLevel(60)
        for s, i, j in jieba.tokenize(text):
            if s.strip() and not all(c in PUNCT or unicodedata.category(c).startswith('P') for c in s):
                out.append((s, i, j, ''))
    else:
        for m in re.finditer(r'\S+', text):
            s, i, j = m.group(0), m.start(), m.end()
            while s and (s[-1] in PUNCT or unicodedata.category(s[-1]).startswith('P')):
                s, j = s[:-1], j - 1
            while s and (s[0] in PUNCT or unicodedata.category(s[0]).startswith('P')):
                s, i = s[1:], i + 1
            if s:
                out.append((s, i, j, ''))
    return out


def norm(s, lang):
    if lang == 'ur':
        s = URDU_MARKS.sub('', unicodedata.normalize('NFC', s)).replace('یٔ', 'ی').replace('ي', 'ی')
    return s.replace(' ', '_') or '_'


LANG = {'kougo': 'ja', 'jpnm': 'ja', 'zh': 'zh', 'ur': 'ur'}


def corpus():
    os.makedirs(WORK, exist_ok=True)
    G = greek()
    refs = [r for r in G if r.split('.')[0] in NT]
    for text in TEXTS:
        T = target_verses(text, refs)
        lang = LANG[text]
        rows = []
        for r in refs:
            if r in T and G.get(r):
                tk = tokens(T[r], lang)
                if tk:
                    rows.append({'ref': r, 'text': T[r], 'greek': G[r], 'tokens': tk})
        with open(os.path.join(WORK, text + '.jsonl'), 'w', encoding='utf8') as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + '\n')
        with open(os.path.join(WORK, text + '.src'), 'w', encoding='utf8') as s, open(os.path.join(WORK, text + '.trg'), 'w', encoding='utf8') as t:
            for row in rows:
                s.write(' '.join(row['greek']) + '\n')
                t.write(' '.join(norm(x[0], lang) for x in row['tokens']) + '\n')
        print('%s: %d verses, %d target tokens' % (text, len(rows), sum(len(r['tokens']) for r in rows)))


def load(text):
    with open(os.path.join(WORK, text + '.jsonl'), encoding='utf8') as f:
        return [json.loads(l) for l in f]


# ---------------------------------------------------------------- alignment

def align():
    exe = os.environ.get('EFLOMAL') or 'eflomal-align'
    for text in TEXTS:
        src, trg = os.path.join(WORK, text + '.src'), os.path.join(WORK, text + '.trg')
        for k in range(RUNS):
            fwd, rev = os.path.join(WORK, '%s.%d.fwd' % (text, k)), os.path.join(WORK, '%s.%d.rev' % (text, k))
            subprocess.run([exe, '--overwrite', '-m', '3', '-s', src, '-t', trg, '-f', fwd, '-r', rev], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('%s: %d runs' % (text, RUNS))


def confidences(text, n):
    """[{(greek index, token index): share of the 2 x RUNS runs that link them}] per verse (0-based indexes)."""
    counts = [Counter() for _ in range(n)]
    runs = 0
    for k in range(RUNS):
        for d in ('fwd', 'rev'):
            with open(os.path.join(WORK, '%s.%d.%s' % (text, k, d)), encoding='utf8') as f:
                for i, line in enumerate(f):
                    for p in line.split():
                        a, b = p.split('-')
                        counts[i][(int(a), int(b))] += 1
            runs += 1
    return [{k: v / runs for k, v in c.items()} for c in counts]


def extend_ja(tok, idx):
    """A Japanese span grown the way the Kougo guidelines cut a run: a verb or adjective with its auxiliaries and the
    て/で that joins a helping verb, and a noun with its honorific prefix (御, お)."""
    lo, hi = min(idx), max(idx)
    while lo > 0 and tok[lo - 1][3].startswith('接頭辞'):
        lo -= 1
    if tok[hi][3].split('/')[0] in ('動詞', '形容詞', '助動詞'):
        while hi + 1 < len(tok):
            p1, p2 = tok[hi + 1][3].split('/')
            s = tok[hi + 1][0]
            if tok[hi + 1][1] != tok[hi][2]:
                break  # punctuation between
            if p1 == '助動詞' or (p1 in ('動詞', '形容詞') and p2 == '非自立可能') or (p1 == '助詞' and p2 == '接続助詞' and s in ('て', 'で')):
                hi += 1
            else:
                break
    return lo, hi


def spans_for(row, conf, positions, lang, t):
    """The target spans [(start, end, confidence)] the aligner links to the Greek words at these positions, at threshold t.
    Neighbouring linked tokens make one span (one rendering, as Spanish does with "por medio de")."""
    tok = row['tokens']
    picked = {}
    for (a, b), c in conf.items():
        if a in positions and c >= t and b < len(tok):
            picked[b] = max(picked.get(b, 0), c)
    if not picked:
        return []
    groups, cur = [], []
    for b in sorted(picked):
        if cur and (b != cur[-1] + 1 or tok[b][1] != tok[cur[-1]][2]):  # next to each other in the verse, nothing between
            groups.append(cur); cur = []
        cur.append(b)
    if cur:
        groups.append(cur)
    out = []
    for g in groups:
        lo, hi = extend_ja(tok, g) if lang == 'ja' else (g[0], g[-1])
        out.append((tok[lo][1], tok[hi][2], min(picked[b] for b in g)))
    return out


# ---------------------------------------------------------------- evaluation on the Kougo-yaku

def kougo_reference():
    """{ref: {greek index (0-based): set of character offsets}} from data/kougo-align/out, links into a neighbouring verse
    left out."""
    import kougo_align_check as K
    out = {}
    folder = os.path.join(ROOT, 'data', 'kougo-align', 'out')
    for name in sorted(os.listdir(folder)):
        verses = {v['ref']: v for v in K.load_batch(name[:-4])} if os.path.exists(os.path.join(ROOT, 'data', 'kougo-align', 'batches', name[:-4] + '.txt')) else None
        with open(os.path.join(folder, name), encoding='utf8') as f:
            for line in f:
                fields = line.rstrip('\n').split('\t')
                ref = fields[0].strip()
                if not ref:
                    continue
                out[ref] = {}
                for fl in fields[1:]:
                    m = re.match(r'^(\d+(?:\+\d+)*)=(.+?)(?:@([0-9A-Za-z]+\.\d+\.\d+))?$', fl.strip())
                    if not m or m.group(3):
                        continue
                    out[ref].setdefault('_runs', []).append(([int(x) - 1 for x in m.group(1).split('+')], m.group(2)))
    return out


def locate_runs(text, runs):
    import kougo_align_check as K
    ref = {}
    for nums, run in runs:
        spans = K.locate(text, run)
        if isinstance(spans, str):
            continue
        chars = {c for a, b in spans for c in range(a, b)}
        for n in nums:
            ref.setdefault(n, set()).update(chars)
    return ref


STOP = None


def stop():
    global STOP
    if STOP is None:
        import learn_pairs
        STOP = learn_pairs.STOP
    return STOP


def evaluate(write=True):
    rows = load('kougo')
    conf = confidences('kougo', len(rows))
    refs = kougo_reference()
    thresholds = [round(0.05 * k, 2) for k in range(2, 21)]
    tally = {t: Counter() for t in thresholds}
    link = Counter()
    verses = 0
    for row, c in zip(rows, conf):
        R = refs.get(row['ref'])
        if not R:
            continue
        gold = locate_runs(row['text'], R.get('_runs', []))
        verses += 1
        tok = row['tokens']
        # link level (AER with sure = possible = token overlaps the reference run), symmetrised at 0.5
        A = {(a, b) for (a, b), v in c.items() if v >= 0.5 and b < len(tok)}
        S = {(a, b) for a, chars in gold.items() for b, x in enumerate(tok) if chars & set(range(x[1], x[2]))}
        link['A'] += len(A); link['S'] += len(S); link['AS'] += len(A & S)
        # row level: (verse, Strong's number), as the concordance has them
        by = defaultdict(set)
        for i, s in enumerate(row['greek']):
            by[s].add(i)
        for s, pos in by.items():
            content = s not in stop()
            gchars = set().union(*[gold.get(i, set()) for i in pos])
            for t in thresholds:
                sp = spans_for(row, c, pos, 'ja', t)
                pchars = {k for a, b, _ in sp for k in range(a, b)}
                key = 'content' if content else 'grammar'
                if gchars:
                    tally[t][key + ' gold'] += 1
                if pchars:
                    tally[t][key + ' predicted'] += 1
                    if pchars & gchars:
                        tally[t][key + ' touch'] += 1  # lenient: the predicted word touches the reference run
                    if len(pchars & gchars) * 2 >= len(pchars):
                        tally[t][key + ' correct'] += 1  # strict: at least half of the predicted characters are in the reference run
    def pr(T, key):
        p = T[key + ' correct'] / T[key + ' predicted'] if T[key + ' predicted'] else 0
        r = T[key + ' correct'] / T[key + ' gold'] if T[key + ' gold'] else 0
        return round(p, 4), round(r, 4)
    table = []
    for t in thresholds:
        T = tally[t]
        pc, rc = pr(T, 'content')
        pg, rg = pr(T, 'grammar')
        table.append({'threshold': t, 'content_precision': pc, 'content_recall': rc, 'content_predicted': T['content predicted'],
                      'content_gold': T['content gold'], 'content_correct': T['content correct'],
                      'content_touch_precision': round(T['content touch'] / T['content predicted'], 4) if T['content predicted'] else 0, 'grammar_precision': pg, 'grammar_recall': rg})
    target = 0.95
    # the lowest threshold from which every higher one reaches the target with the lower end of its 95% interval
    def low(r):
        p, k = r['content_precision'], r['content_predicted']
        return p - 1.96 * math.sqrt(p * (1 - p) / k) if k else 0
    chosen = 1.0
    for r in reversed(table):
        if low(r) < target:
            break
        chosen = r['threshold']
    n = next(r for r in table if r['threshold'] == chosen)
    p, k = n['content_precision'], n['content_predicted']
    half = 1.96 * math.sqrt(p * (1 - p) / k) if k else 0
    q = {'reference': 'data/kougo-align/out (the Kougo-yaku alignment, all 27 books)', 'verses': verses,
         'aligner': 'eflomal 2.0.0, model 3 (IBM1 + HMM + fertility), %d runs each direction' % RUNS,
         'link_level_at_0.5': {'precision': round(link['AS'] / link['A'], 4), 'recall': round(link['AS'] / link['S'], 4),
                               'aer': round(1 - 2 * link['AS'] / (link['A'] + link['S']), 4)},
         'rows': table, 'precision_target': target, 'threshold': chosen,
         'at_threshold': {'content_precision': p, 'ci95': [round(p - half, 4), round(p + half, 4)], 'content_recall': n['content_recall']}}
    if write:
        with open(QUALITY, 'w', encoding='utf8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(json.dumps({k: v for k, v in q.items() if k != 'rows'}, ensure_ascii=False))
    for r in table:
        print(r)
    return q


# ---------------------------------------------------------------- rows for the unit verses, and the checks

def unit_rows():
    """[(ref, strong)] of strongs.tsv, in order."""
    with open(os.path.join(CONC, 'strongs.tsv'), encoding='utf8') as f:
        return [(r['ref'], r['strong'], r['en']) for r in csv.DictReader(f, delimiter='\t')]


def kougo_forms():
    """{(ref, strong): [Kougo-yaku runs]} from the Kougo-yaku alignment."""
    import kougo_align_prep
    G, _ = kougo_align_prep.read_greek()
    out = defaultdict(list)
    for ref, R in kougo_reference().items():
        for nums, run in R.get('_runs', []):
            for n in nums:
                if n < len(G.get(ref, [])):
                    s = strong_of(G[ref][n]['s'])
                    form = run.replace('|', ' … ')
                    form = re.sub(r'#\d+', '', form)
                    if form not in out[(ref, s)]:
                        out[(ref, s)].append(form)
    return out


def cedict():
    p = os.environ.get('CEDICT') or os.path.join(WORK, 'cedict_ts.u8')
    d = defaultdict(set)
    if not os.path.exists(p):
        return None
    import gzip
    op = gzip.open if p.endswith('.gz') else open
    with op(p, 'rt', encoding='utf8') as f:
        for line in f:
            if line.startswith('#'):
                continue
            m = re.match(r'(\S+) (\S+) \[[^\]]*\] /(.*)/', line)
            if m:
                for w in re.findall(r"[a-z]+", m.group(3).lower()):
                    d[m.group(2)].add(w)
    return d


def kaikki():
    p = os.environ.get('KAIKKI_UR') or os.path.join(WORK, 'kaikki-urdu.jsonl')
    d = defaultdict(set)
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf8') as f:
        for line in f:
            e = json.loads(line)
            w = norm(e.get('word', ''), 'ur')
            for s in e.get('senses', []):
                for g in s.get('glosses', []):
                    d[w].update(re.findall(r"[a-z]+", g.lower()))
    return d


def macula_zh():
    """{(ref, strong): set of Chinese gloss characters} from MACULA Greek (Cherith glosses by Andi Wu, CC BY 4.0)."""
    out = defaultdict(set)
    names = {'MAT': 'Mat', 'MRK': 'Mrk', 'LUK': 'Luk', 'JHN': 'Jhn', 'ACT': 'Act', 'ROM': 'Rom', '1CO': '1Co', '2CO': '2Co', 'GAL': 'Gal',
             'EPH': 'Eph', 'PHP': 'Php', 'COL': 'Col', '1TH': '1Th', '2TH': '2Th', '1TI': '1Ti', '2TI': '2Ti', 'TIT': 'Tit', 'PHM': 'Phm',
             'HEB': 'Heb', 'JAS': 'Jas', '1PE': '1Pe', '2PE': '2Pe', '1JN': '1Jn', '2JN': '2Jn', '3JN': '3Jn', 'JUD': 'Jud', 'REV': 'Rev'}
    with open(os.path.join(RAW, 'macula', 'macula-greek-SBLGNT.tsv'), encoding='utf8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            m = re.match(r'(\S+) (\d+):(\d+)', r['ref'])
            if m and m.group(1) in names and r['mandarin']:
                for n in re.findall(r'\d+', r['strong'] or ''):
                    out[('%s.%s.%s' % (names[m.group(1)], m.group(2), m.group(3)), 'G' + str(int(n)))].update(
                        c for c in r['mandarin'] if '一' <= c <= '鿿')
    return out


ENGLISH_STOP = {'the', 'a', 'an', 'of', 'to', 'in', 'and', 'he', 'his', 'him', 'who', 'that', 'is', 'be', 'will', 'shall', 'not',
                'one', 'on', 'for', 'with', 'it', 'by', 'as', 'at', 'or', 'you', 'your', 'we', 'our', 'they', 'them'}


def stem(w):
    """A light English stem, the same on both sides of a comparison: loved, loves, love -> lov."""
    for suf in ('ing', 'ed', 'es', 's', 'ly'):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[:-len(suf)]
            break
    return w[:-1] if w.endswith('e') and len(w) > 3 else w


def english_stems(text):
    return {stem(x) for x in re.findall(r'[a-z]+', text.lower()) if x not in ENGLISH_STOP}


def lex_agree(form, en, lex, lang):
    """True when an English definition of the form (or of a word inside it) shares a stem with the Berean English words
    for the number; None when there is no lexicon or no English to compare."""
    if lex is None:
        return None
    E = english_stems(en)
    if not E:
        return None
    if lang == 'zh':
        import jieba
        parts = {form} | set(jieba.lcut(form)) | {form[i:i + 2] for i in range(len(form) - 1)} | set(form)
    else:
        ws = [norm(x, 'ur') for x in form.split()]
        parts = set(ws) | {' '.join(ws)}
    for p in parts:
        if {stem(x) for x in lex.get(p, ())} & E:
            return True
    return False


# A content word linked only to these is left empty (the same guard as FUNCTION in scripts/import_clear_alignments.py).
FUNCTION = {
    'ur': set(norm(w, 'ur') for w in 'کو کی کا کے میں سے پر نے تک اَور اور بھی ہے ہیں تھا تھی تھے ہو جو کہ نہ'.split()),
    'zh': set('的 了 着 地 得 在 和 与 及 把 被 对 向 从 到 于 之 而 也 都 就 是 这 那 所 吗 呢 吧 啊'.split()),
}
TEXT_ID = {'jpnm': 'jpnm', 'zh': 'cmn-ccb', 'ur': 'urdoucv'}


def function_only(row, a, b, lang):
    toks = [x for x in row['tokens'] if x[1] >= a and x[2] <= b]
    if not toks:
        return True
    if lang == 'ja':
        return all(x[3].split('/')[0] in ('助詞', '助動詞', '接尾辞', '補助記号') for x in toks)
    return all(norm(x[0], lang) in FUNCTION[lang] for x in toks)


def app_verses():
    """The unit verses as the learning app shows them (frontends/learn/pair-verses.json)."""
    with open(os.path.join(ROOT, 'frontends', 'learn', 'pair-verses.json'), encoding='utf8') as f:
        T = json.load(f)['texts']
    return {'jpnm': T['ja']['verses'], 'zh': T['zh']['verses'], 'ur': T['ur']['verses']}


def rows(q=None):
    if q is None:
        with open(QUALITY, encoding='utf8') as f:
            q = json.load(f)
    t = q['threshold']
    want = unit_rows()
    refs = {r for r, _, _ in want}
    KF = kougo_forms()
    lexicons = {'zh': cedict(), 'ur': kaikki()}
    MZ = macula_zh()
    AV = app_verses()
    out, left = [], Counter()
    for text in ('jpnm', 'zh', 'ur'):
        lang = LANG[text]
        data = load(text)
        conf = confidences(text, len(data))
        by_ref = {row['ref']: (row, c) for row, c in zip(data, conf) if row['ref'] in refs}
        for ref, s, en in want:
            if ref not in by_ref or not s.startswith('G'):
                continue
            row, c = by_ref[ref]
            if row['text'] != AV[text].get(ref):
                left['%s: verse differs from the app' % text] += 1
                continue
            pos = {i for i, g in enumerate(row['greek']) if g == s}
            if not pos:
                continue
            if s in stop():  # grammar words: below the precision bar on Japanese (quality.json), and the app does not teach them
                left[lang + ' grammar word'] += 1
                continue
            sp = spans_for(row, c, pos, lang, t)
            if not sp:
                left[lang + ' below threshold'] += 1
                continue
            if any(function_only(row, a, b, lang) for a, b, _ in sp):
                left[lang + ' only a function word'] += 1
                continue
            forms, seen = [], set()
            for a, b, _ in sorted(sp):
                f = row['text'][a:b]
                assert f in AV[text][ref]
                if f not in seen:
                    seen.add(f); forms.append(f)
            cf = round(min(x for _, _, x in sp), 2)
            checks = []
            if lang == 'ja':
                kf = KF.get((ref, s), [])
                kanji = lambda x: {ch for ch in x if '一' <= ch <= '鿿'}
                if any(kanji(k) & kanji(f) or k in f or f in k for k in kf for f in forms):
                    checks.append('kougo-alignment')
            else:
                if lex_agree(' '.join(forms) if lang == 'ur' else ''.join(forms), en, lexicons[lang], lang):
                    checks.append('cc-cedict' if lang == 'zh' else 'wiktionary')
                if lang == 'zh' and MZ.get((ref, s)) and MZ[(ref, s)] & set(''.join(forms)):
                    checks.append('macula-cherith')
            out.append([ref, s, lang, TEXT_ID[text], ' | '.join(forms), 'eflomal+check' if checks else 'eflomal', '%.2f' % cf,
                        ' '.join(checks) or 'not confirmed'])
    spot_check(out, {(r, s_): e for r, s_, e in want})  # drawn before any reviewed rejection, so the draw does not move
    rejected = set()
    if os.path.exists(REJECTED):
        with open(REJECTED, encoding='utf8') as f:
            rejected = {(r['ref'], r['strong'], r['lang'], r['form']) for r in csv.DictReader(f, delimiter='\t')}
    kept = [r for r in out if (r[0], r[1], r[2], r[4]) not in rejected]
    left['rejected on review'] = len(out) - len(kept)
    out = kept
    with open(ALIGNED, 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['ref', 'strong', 'lang', 'text', 'form', 'source', 'confidence', 'check'])
        w.writerows(out)
    # The Kougo-yaku words of the unit verses from the repo's Kougo-yaku alignment, kept beside the Freedom Bible words
    # (the app shows the Freedom Bible, so these are a record and a check, not taught).
    with open(os.path.join(CONC, 'kougo.tsv'), 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['ref', 'strong', 'kougo'])
        for ref, s, _ in want:
            if KF.get((ref, s)):
                w.writerow([ref, s, ' | '.join(KF[(ref, s)])])
    counts = Counter((r[2], r[5]) for r in out)
    print('aligned.tsv: %d rows; %s' % (len(out), dict(sorted(counts.items()))))
    print('left empty: %s' % dict(sorted(left.items())))


def spot_check(out, english):
    """30 Chinese and 30 Urdu rows drawn with a fixed seed, with the script's lexicon checks and a column for a reader's
    verdict. Verdicts already written in spot-check.tsv are kept when the same row is drawn again."""
    old = {}
    if os.path.exists(SPOT):
        with open(SPOT, encoding='utf8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                old[(r['ref'], r['strong'], r['lang'], r['form'])] = (r['reader'], r['note'])
    rnd = random.Random(SEED)
    drawn = []
    for lang in ('zh', 'ur'):
        pool = [r for r in out if r[2] == lang]
        drawn += sorted(rnd.sample(pool, min(30, len(pool))), key=lambda r: (r[0], r[1]))
    with open(SPOT, 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['ref', 'strong', 'lang', 'form', 'en', 'script_check', 'reader', 'note'])
        for r in drawn:
            v = old.get((r[0], r[1], r[2], r[4]), ('', ''))
            w.writerow([r[0], r[1], r[2], r[4], english.get((r[0], r[1]), ''), r[7], v[0], v[1]])


if __name__ == '__main__':
    step = sys.argv[1] if len(sys.argv) > 1 else ''
    if step in ('corpus', 'all'):
        corpus()
    if step in ('align', 'all'):
        align()
    if step in ('evaluate', 'all'):
        evaluate()
    if step in ('rows', 'all'):
        rows()
    if step not in ('corpus', 'align', 'evaluate', 'rows', 'all'):
        print(__doc__)
