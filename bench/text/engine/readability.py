"""Readability scorers, English and Japanese. Stdlib only; every rule is written out in bench/RUBRIC.md.

Scorers take passages: a list of lists of verse texts, each inner list one contiguous passage in order. Sentences
are counted across verse breaks inside a passage, never across passages.
"""
import os
import re

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')

_cache = {}


def _lines(name):
    with open(os.path.join(DATA, name), encoding='utf8') as f:
        return [l.rstrip('\n') for l in f if l.strip() and not l.startswith('#')]


def ngsl_forms():
    if 'ngsl' not in _cache:
        _cache['ngsl'] = frozenset(_lines('ngsl-1.2-forms.txt'))
    return _cache['ngsl']


def joyo():
    if 'joyo' not in _cache:
        s = set()
        for l in _lines('joyo-kanji-2010.txt'):
            if l.startswith('= '):
                s.update(l[2:].split())
            else:
                s.add(l.strip())
        _cache['joyo'] = frozenset(s)
    return _cache['joyo']


def _r(x, n=2):
    return None if x is None else round(x, n)


# ---------------------------------------------------------------- English

WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")
SENT_END = re.compile(r"[.!?]+[\"'’”)\]]*(?=\s|$)")
ARCHAIC = frozenset('thee thou thy thine ye hath doth dost hast shalt wilt wouldest shouldest canst couldest '
                    'art unto saith sayest verily begat begot spake brethren whosoever wherefore thereof hither '
                    'thither yonder lo nay yea ere wist'.split())
NOT_ETH = frozenset('teeth beneath seth japheth elizabeth bethel nazareth heth'.split())


def syllables(word):
    """Heuristic: vowel groups (a e i o u y), minus a silent final e, minus a silent -es/-ed; at least 1."""
    w = re.sub(r'[^a-z]', '', word.lower())
    if not w:
        return 0
    n = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and not w.endswith(('le', 'ee', 'ye')) and n > 1:
        n -= 1
    if re.search(r'(es|ed)$', w) and not re.search(r'(tes|des|ted|ded|ses|ces|zes|ges|xes|shes|ches)$', w) and n > 1:
        n -= 1
    return max(n, 1)


def _en_tokens(text):
    """Yield (word, sentence_initial)."""
    start = True
    ends = [m.end() for m in SENT_END.finditer(text)]
    ei = 0
    for m in WORD.finditer(text):
        while ei < len(ends) and ends[ei] <= m.start():
            start = True
            ei += 1
        yield m.group(0), start
        start = False


def english(passages):
    forms = ngsl_forms()
    words = sents = syl = 0
    lower_seen = set()
    toks = []
    for verses in passages:
        text = ' '.join(t for t in verses if t)
        if not text.strip():
            continue
        n_s = len(SENT_END.findall(text))
        if not re.search(r'[.!?][\"\'’”)\]]*\s*$', text):
            n_s += 1  # a passage that ends mid-sentence still holds one more sentence
        sents += max(n_s, 1)
        for w, initial in _en_tokens(text):
            toks.append((w, initial))
            if w[0].islower():
                lower_seen.add(w.lower())
    content = rare = archaic = 0
    for w, initial in toks:
        words += 1
        syl += syllables(w)
        base = re.sub(r"['’]s$", '', w).lower()
        base = base.replace('’', "'")
        capital = w[0].isupper()
        if capital and base not in lower_seen and not (initial and base in forms):
            continue  # proper noun (or the divine name LORD): not counted for rarity
        content += 1
        if base not in forms:
            rare += 1
        if base in ARCHAIC or (base.endswith('eth') and len(base) > 4 and not base.endswith('ieth')
                               and base not in NOT_ETH and base not in forms):
            archaic += 1
    if not words:
        return None
    wps = words / sents
    spw = syl / words
    return {
        'words': words,
        'sentences': sents,
        'words_per_sentence': _r(wps),
        'syllables_per_word': _r(spw, 3),
        'flesch_kincaid_grade': _r(0.39 * wps + 11.8 * spw - 15.59),
        'flesch_reading_ease': _r(206.835 - 1.015 * wps - 84.6 * spw),
        'rare_word_share': _r(rare / content, 4) if content else None,
        'archaic_form_share': _r(archaic / content, 4) if content else None,
        'counted_for_rarity': content,
    }


# ---------------------------------------------------------------- Japanese

def is_kanji(c):
    o = ord(c)
    return (0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0xF900 <= o <= 0xFAFF
            or 0x20000 <= o <= 0x3134F)


def is_kana(c):
    o = ord(c)
    return 0x3041 <= o <= 0x309F or 0x30A0 <= o <= 0x30FF or 0x31F0 <= o <= 0x31FF


JA_SENT_END = re.compile(r'[。！？!?]+[」』）)]*')
CLASSICAL = re.compile(r'[ゐゑヰヱ]|なりき|なりけり|けり[。、]|たまふ|給ふ|給へ|給ひ|べし[。、]|ざる|ずや|せり[。、]|なる者|あらざ|をり[。、]')


def japanese(passages):
    j = joyo()
    chars = kanji = kana = non_joyo = sents = classical = 0
    for verses in passages:
        text = ''.join(t for t in verses if t)
        if not text:
            continue
        n_s = len(JA_SENT_END.findall(text))
        if not re.search(r'[。！？!?][」』）)]*$', text):
            n_s += 1
        sents += max(n_s, 1)
        classical += len(CLASSICAL.findall(text))
        for c in text:
            if is_kanji(c):
                kanji += 1
                chars += 1
                if c not in j:
                    non_joyo += 1
            elif is_kana(c) or c == '々' or c.isalnum():
                chars += 1
                if is_kana(c):
                    kana += 1
    if not chars:
        return None
    return {
        'characters': chars,
        'sentences': sents,
        'chars_per_sentence': _r(chars / sents, 1),
        'kanji_ratio': _r(kanji / chars, 4),
        'kanji': kanji,
        'non_joyo_kanji_share': _r(non_joyo / kanji, 4) if kanji else None,
        'classical_markers_per_100_sentences': _r(100.0 * classical / sents, 1),
    }


def score(language, passages):
    lang = (language or '').split('-')[0].lower()
    if lang == 'en':
        return english(passages)
    if lang == 'ja':
        return japanese(passages)
    return None
