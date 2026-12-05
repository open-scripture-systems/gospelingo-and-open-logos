"""chrF: character n-gram F-score between a text and a reference text (stdlib only).

Method: Popovic, M. (2015), "chrF: character n-gram F-score for automatic MT evaluation", WMT 2015.
Formula and defaults follow sacrebleu's CHRF (Post 2018, https://github.com/mjpost/sacrebleu, Apache-2.0):
character orders 1 to 6, beta 2, whitespace removed, case kept, statistics summed over all verses (corpus level),
then precision and recall averaged over the orders that have counts and combined into one F-score. sacrebleu itself is not a dependency
because the BB engine is stdlib only; tests pin this port to sacrebleu's numbers.

A chrF score says how close two wordings are on the surface. It is not a quality score: a faithful translation can
score low against a reference that chose other words.
"""
from collections import Counter

CHAR_ORDER = 6
BETA = 2


def _ngrams(text, n):
    return Counter(text[i:i + n] for i in range(len(text) - n + 1))


def _prep(text):
    return ''.join(text.split())


def stats(hyp, ref, order=CHAR_ORDER):
    """Per order: [hyp n-grams, ref n-grams, matches]."""
    h, r = _prep(hyp), _prep(ref)
    out = []
    for n in range(1, order + 1):
        hn, rn = _ngrams(h, n), _ngrams(r, n)
        out.append([sum(hn.values()), sum(rn.values()), sum((hn & rn).values())])
    return out


def score_from_stats(st, beta=BETA):
    """sacrebleu 2.x default (eps_smoothing off): average precision and recall over the orders with counts, then F."""
    factor = beta ** 2
    prec = rec = 0.0
    orders = 0
    for hyp_len, ref_len, match in st:
        if hyp_len > 0 and ref_len > 0:
            prec += match / hyp_len
            rec += match / ref_len
            orders += 1
    if not orders:
        return 0.0
    prec, rec = prec / orders, rec / orders
    if prec + rec == 0:
        return 0.0
    return round(100 * (1 + factor) * prec * rec / (factor * prec + rec), 2)


def chrf(pairs, order=CHAR_ORDER, beta=BETA):
    """pairs: iterable of (hypothesis, reference) strings, one per verse. Returns a corpus chrF in 0..100."""
    acc = [[0, 0, 0] for _ in range(order)]
    for hyp, ref in pairs:
        for a, s in zip(acc, stats(hyp, ref, order)):
            for i in range(3):
                a[i] += s[i]
    return score_from_stats(acc, beta)
