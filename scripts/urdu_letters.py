"""A check on Urdu strings: letters of the Arabic table that look like Urdu ones, Latin punctuation, direction marks and
Latin letters. Used by tests/test_learn.py on every Urdu string of the learning app (the verse text as built, its pieces
and words, the letters and marks of the script cards). It says nothing about whether a word is right; only a person who
reads Urdu can.

    from urdu_letters import urdu_letters
    urdu_letters(text)   ->   [(character, problem), ...], empty when nothing is flagged
"""
import re

# Arabic letters that look like Urdu ones, and marks a text should not carry: (character, what to use instead).
URDU_WRONG = {chr(0x064A): chr(0x06CC), chr(0x0643): chr(0x06A9), chr(0x0647): chr(0x06C1), chr(0x0649): chr(0x06CC), '.': chr(0x06D4), ',': chr(0x060C), '?': chr(0x061F)}
DIRECTION_MARKS = [chr(c) for c in (0x200E, 0x200F, 0x202A, 0x202B, 0x202C, 0x202D, 0x202E, 0x2066, 0x2067, 0x2068, 0x2069, 0x061C)]
# The hamza on ye is written two ways in the Urdu Bible text used here: one code point (U+0626), or ye and a hamza above
# (U+06CC U+0654). same() compares two strings with both forms read as one.
HAMZA_YE = chr(0x06CC) + chr(0x0654)


def urdu_letters(text):
    """[(character, problem)] for letters of another script table, Latin punctuation and direction marks in an Urdu string."""
    out = [(c, 'U+%04X, Urdu uses %s (U+%04X)' % (ord(c), w, ord(w))) for c, w in URDU_WRONG.items() if c in text]
    out += [(c, 'direction mark U+%04X: the page sets the direction, not the text' % ord(c)) for c in DIRECTION_MARKS if c in text]
    out += [(c, 'not an Urdu letter or mark') for c in sorted(set(re.findall(r'[A-Za-z]', text)))]
    return out


def same(a, b):
    """True when two Urdu strings are the same once both ways of writing the hamza on ye are read as one."""
    return a.replace(HAMZA_YE, chr(0x0626)) == b.replace(HAMZA_YE, chr(0x0626))
