"""Decode TAHOT Hebrew and Aramaic parsing codes (for example HVqp3ms, Hc/Vqw3ms, HR/Ncfsa).

The letters follow the OpenScriptures Hebrew Morphology Codes table
(https://hb.openscriptures.org/parsing/HebrewMorphologyCodes.html), which the TAHOT header cites. STEPBible adds a
few letters, defined in its own list (TEHMC, Translators Expansion of Hebrew Morphology Codes, CC BY, in the
STEPBible-Data "Morphology codes" folder): verb form "u" is "Conjunction+Imperfective" (all 999 uses in TAHOT follow a
plain "and"), the lower-case "c" prefix is the "Consecutive Conjunction" before sequential verbs, and particle type "c"
is "Conditional" (if, for). A letter neither list defines is never guessed: it is reported as "other (x)" and the raw
code is always kept.
"""
POS = {'A': 'adjective', 'C': 'conjunction', 'D': 'adverb', 'N': 'noun', 'P': 'pronoun', 'R': 'preposition',
       'S': 'suffix', 'T': 'particle', 'V': 'verb'}
STEM_H = {'q': 'qal', 'N': 'niphal', 'p': 'piel', 'P': 'pual', 'h': 'hiphil', 'H': 'hophal', 't': 'hithpael', 'o': 'polel',
          'O': 'polal', 'r': 'hithpolel', 'm': 'poel', 'M': 'poal', 'k': 'palel', 'K': 'pulal', 'Q': 'qal passive',
          'l': 'pilpel', 'L': 'polpal', 'f': 'hithpalpel', 'D': 'nithpael', 'j': 'pealal', 'i': 'pilel', 'u': 'hothpaal',
          'c': 'tiphil', 'v': 'hishtaphel', 'w': 'nithpalel', 'y': 'nithpoel', 'z': 'hithpoel'}
STEM_A = {'q': 'peal', 'Q': 'peil', 'u': 'hithpeel', 'p': 'pael', 'P': 'ithpaal', 'M': 'hithpaal', 'a': 'aphel', 'h': 'haphel',
          's': 'saphel', 'e': 'shaphel', 'H': 'hophal', 'i': 'ithpeel', 't': 'hishtaphel', 'v': 'ishtaphel', 'w': 'hithaphel',
          'o': 'polel', 'z': 'ithpoel', 'r': 'hithpolel', 'f': 'hithpalpel', 'b': 'hephal', 'c': 'tiphel', 'm': 'poel',
          'l': 'palpel', 'L': 'ithpalpel', 'O': 'ithpolel', 'G': 'ittaphal'}
FORM = {'p': 'perfect', 'q': 'sequential perfect', 'i': 'imperfect', 'w': 'sequential imperfect', 'h': 'cohortative',
        'j': 'jussive', 'v': 'imperative', 'r': 'participle active', 's': 'participle passive', 'a': 'infinitive absolute',
        'c': 'infinitive construct', 'u': 'imperfect after and'}
PERSON = {'1': 'first', '2': 'second', '3': 'third'}
GENDER = {'b': 'both', 'c': 'common', 'f': 'feminine', 'm': 'masculine'}
NUMBER = {'d': 'dual', 'p': 'plural', 's': 'singular'}
STATE = {'a': 'absolute', 'c': 'construct', 'd': 'determined'}
MAIN = 'VNAPD'


def _pgn(rest, out, person=True):
    if person and rest[:1] in PERSON:
        out['person'] = PERSON[rest[0]]
        rest = rest[1:]
    if rest[:1] in GENDER:
        out['gender'] = GENDER[rest[0]]
    if rest[1:2] in NUMBER:
        out['number'] = NUMBER[rest[1]]
    if rest[2:3] in STATE:
        out['state'] = STATE[rest[2]]


def decode(code):
    """A dict with pos and, where the code gives them, stem, form, kind, person, gender, number, state, prefix, suffix."""
    out = {'code': code}
    if not code or code[0] not in 'HA':
        out['pos'] = 'unknown'
        return out
    aramaic = code[0] == 'A'
    if aramaic:
        out['language'] = 'Aramaic'
    segs = [s for s in code[1:].split('/') if s]
    if not segs:
        out['pos'] = 'unknown'
        return out
    mi = next((i for i, s in enumerate(segs) if s[0] in MAIN), None)
    if mi is None:  # no verb, noun, adjective, pronoun or adverb: the main part is the last piece that is not a suffix
        mi = max([i for i, s in enumerate(segs) if s[0] != 'S'] or [0])
    main = segs[mi]
    out['pos'] = POS.get(main[0], 'conjunction' if main[0] == 'c' else 'unknown')
    if main[0] == 'V':
        stems = STEM_A if aramaic else STEM_H
        out['stem'] = stems.get(main[1:2], 'other (%s)' % main[1:2])
        t = main[2:3]
        out['form'] = FORM.get(t, 'other (%s)' % t)
        if t in 'rs':
            out['kind'] = 'participle'
            _pgn(main[3:], out, person=False)
        elif t in 'ac':
            out['kind'] = 'infinitive'
        else:
            _pgn(main[3:], out)
    elif main[0] in 'NA':
        if main[0] == 'N' and main[1:2] == 'p':
            out['type'] = 'proper name'
        else:
            _pgn(main[2:], out, person=False)
    elif main[0] == 'P':
        _pgn(main[2:], out)
    before = [POS.get(s[0], 'conjunction' if s[0] == 'c' else '') for s in segs[:mi]]
    if any(before):
        out['prefix'] = ', '.join(b for b in before if b)
    if any(s[0] == 'S' for s in segs[mi + 1:]):
        out['suffix'] = 'yes'
    return out
