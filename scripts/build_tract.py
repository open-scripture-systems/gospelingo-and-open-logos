"""The tract card: a gift card for a new friend met while playing a mobile creature game.

Front: the good news of Jesus printed on the card itself, as Kentaro approved it (data/tract/gospel.json). No URL, no QR
code and no site name: on 2026-12-06 he chose the gospel on the card over a code that sends people to our own page.
Back: a type matchup cheat sheet. Two sizes, the Japanese business card (meishi, 91 x 55 mm) and the Japanese postcard
(hagaki, landscape 148 x 100 mm), in Japanese and in English. Each card is one PDF (page 1 front, page 2 back) and one
PNG per side at 300 dpi.

    python3 scripts/build_tract.py            write frontends/tract/cards/

Each size has a list of front layouts, richest first. The build measures each in Chrome with the card font and uses the
first whose text stays inside the card in both languages at the fixed sizes (body text at least 7 pt, Japanese at least 7.5 pt); nothing is
shrunk to fit. The choice is written to frontends/tract/cards/layout.json.

The cards name no game, company, character, logo or official icon, and use no official type colors (meaning is shown
by symbols). Type facts: PokeAPI's type table (data/tract/pokeapi, BSD 3-Clause, credited in SOURCES.md and NOTICE.md,
never on the card), with the mobile game's multipliers (1.6, 0.625, 0.390625). The multipliers are game facts, kept here
as constants (no game data file is copied into this repo); tests/test_tract.py checks the mapping and known matchups.
Font: BIZ UDPGothic (SIL Open Font License), fetched into data/raw/fonts by this script. Japanese line breaks: BudouX.
Needs Google Chrome or Chromium to measure and print ($CHROME picks one).
"""
import csv, glob, html, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'tract', 'pokeapi')
GOSPEL = os.path.join(ROOT, 'data', 'tract', 'gospel.json')
OUT = os.path.join(ROOT, 'frontends', 'tract')
FONTS = os.path.join(ROOT, 'data', 'raw', 'fonts')
FONT_URL = 'https://github.com/google/fonts/raw/main/ofl/bizudpgothic/BIZUDPGothic-%s.ttf'


def find_chrome():
    """$CHROME, else Google Chrome, else a Chrome for Testing or Chromium that Playwright installed."""
    c = [os.environ.get('CHROME') or '', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome']
    pw = os.path.expanduser('~/Library/Caches/ms-playwright/chromium-*/chrome-mac*/')
    c += sorted(glob.glob(pw + 'Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing'), reverse=True)
    c += sorted(glob.glob(pw + 'Chromium.app/Contents/MacOS/Chromium'), reverse=True)
    return next(p for p in c if p and os.path.exists(p))


# Game facts, not copied data: the mobile game's type multipliers for the main-series damage factors (percent).
GO = {200: 1.6, 100: 1.0, 50: 0.625, 0: 0.390625}
SYMBOL = {1.6: '◎', 1.0: '', 0.625: '△', 0.390625: '✕'}
SIZES = {'meishi': (91, 55), 'hagaki': (148, 100)}  # millimetres, landscape
DISCLAIMER = '非公式・非売品。どのゲーム会社とも関係ありません。 Unofficial. Not for sale. Not affiliated with any game company.'
MIN_PT = {'ja': 7.5, 'en': 7.0}  # the smallest text allowed on a front

TEXT = {
    'ja': {'list_head': 'こうげきのタイプ → よく効く相手（×1.6）', 'chart_head': 'タイプ相性メモ', 'none': 'なし',
           'rows': 'こうげき', 'cols': 'うける側',
           'legend': '◎ よく効く ×1.6　△ いまひとつ ×0.625　✕ ほとんど効かない ×0.39　空白 ×1',
           'dual': '相手が2つのタイプを持つときは、倍率をかけ合わせます（◎◎ なら ×2.56）。', 'prayer': '祈りの例：'},
    'en': {'list_head': 'Attack type → strong against (×1.6)', 'chart_head': 'Type matchup notes', 'none': 'none',
           'rows': 'Attack', 'cols': 'Target',
           'legend': '◎ strong ×1.6   △ weak ×0.625   ✕ very weak ×0.39   blank ×1',
           'dual': 'If the target has two types, multiply the two (◎◎ is ×2.56).', 'prayer': 'A prayer you could pray:'},
}

# What a front always prints: the title, the four step headings with their references, the last line, and on the
# postcard every verse quoted in full with the Bible's name and licence. Extras on top of that, richest layout first:
# 'bodies' the explanation under every step, 'step4' only the one under step 4 (it carries the lordship line), 'prayer'.
LAYOUTS = {'meishi': [('step4',), ()],
           'hagaki': [('bodies', 'prayer'), ('step4', 'prayer'), ('prayer',), ()]}
PT = {'meishi': {'ja': {'title': 11, 'head': 7.5, 'text': 7.5, 'ref': 7.5}, 'en': {'title': 11, 'head': 7.5, 'text': 7, 'ref': 7}},
      'hagaki': {'ja': {'title': 14, 'head': 9, 'text': 8, 'ref': 7.5}, 'en': {'title': 14, 'head': 9, 'text': 8, 'ref': 7}}}


def phrases(text):
    """Japanese text with a break point (<wbr>) only between phrases, so a line never breaks inside a word such as いのち.
    The phrases come from BudouX (Google, Apache 2.0, https://github.com/google/budoux; pip install budoux==0.7.0)."""
    import budoux
    return '<wbr>'.join(html.escape(x, quote=False) for x in budoux.load_default_japanese_parser().parse(text))


def gospel():
    with open(GOSPEL, encoding='utf8') as f:
        return json.load(f)


def load_chart():
    """The 18 types in id order (normal ... fairy) with Japanese and English names, and the multiplier table."""
    with open(os.path.join(DATA, 'types.csv'), encoding='utf8') as f:
        types = [{'id': int(r['id']), 'key': r['identifier']} for r in csv.DictReader(f) if 1 <= int(r['id']) <= 18]
    names = {}
    with open(os.path.join(DATA, 'type_names.csv'), encoding='utf8') as f:
        for r in csv.DictReader(f):
            names[(int(r['type_id']), {'1': 'ja', '9': 'en'}.get(r['local_language_id']))] = r['name']
    for t in types:
        t['ja'], t['en'] = names[(t['id'], 'ja')], names[(t['id'], 'en')]
    with open(os.path.join(DATA, 'type_efficacy.csv'), encoding='utf8') as f:
        factor = {(int(r['damage_type_id']), int(r['target_type_id'])): int(r['damage_factor']) for r in csv.DictReader(f)}
    ids = [t['id'] for t in types]
    matrix = [[GO[factor[(a, d)]] for d in ids] for a in ids]
    return types, matrix


def strong_against(types, matrix):
    """For each attacking type, the target types it hits for 1.6."""
    return [(t, [types[j] for j, m in enumerate(row) if m == 1.6]) for t, row in zip(types, matrix)]


def fonts():
    os.makedirs(FONTS, exist_ok=True)
    for w in ('Regular', 'Bold'):
        p = os.path.join(FONTS, 'BIZUDPGothic-%s.ttf' % w)
        if not os.path.exists(p):
            subprocess.run(['curl', '-sfL', '-o', p, FONT_URL % w], check=True)
    return {w: 'file://' + os.path.join(FONTS, 'BIZUDPGothic-%s.ttf' % w) for w in ('Regular', 'Bold')}


def style(size, font):
    w, h = SIZES[size]
    return '''<style>
@font-face { font-family: "Card"; src: url("%(r)s"); font-weight: 400; }
@font-face { font-family: "Card"; src: url("%(b)s"); font-weight: 700; }
:root { --ink: #1c1917; --ink-2: #473c39; --sheet: #ffffff; --rule: rgba(71, 60, 57, 0.18); color-scheme: light; }
@page { size: %(w)smm %(h)smm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: var(--sheet); color: var(--ink); font-family: "Card", sans-serif; -webkit-print-color-adjust: exact; }
.face { width: %(w)smm; height: %(h)smm; position: relative; overflow: hidden; break-after: page; padding: %(pad)smm; }
.face:last-child { break-after: auto; }
.front { display: flex; flex-direction: column; }
.front p { line-break: strict; }
.front:lang(ja) p { word-break: keep-all; overflow-wrap: anywhere; }
.front ol { list-style: none; }
.front .ref { color: var(--ink-2); font-weight: 400; white-space: nowrap; }
.front .last { margin-top: auto; }
.foot { position: absolute; left: %(pad)smm; right: %(pad)smm; bottom: %(foot)smm; color: var(--ink-2); line-height: 1.25; }
</style>''' % {'r': font['Regular'], 'b': font['Bold'], 'w': w, 'h': h, 'pad': 4 if size == 'meishi' else 6, 'foot': 2.2 if size == 'meishi' else 4}


def front(size, lang, extras=None):
    """The front: the gospel in four steps. extras None means the layout the build chose (frontends/tract/cards/layout.json)."""
    if extras is None:
        extras = chosen_layout()[size][lang]
    g, pt = gospel()[lang], PT[size][lang]
    e = phrases if lang == 'ja' else (lambda x: html.escape(x, quote=False))
    gap = 0.8 if size == 'meishi' else 1.8
    para = '<p class="%s" style="font-size:%spt;line-height:1.42;margin-top:0.4mm"%s>%s</p>'
    items = []
    for i, st in enumerate(g['steps'], 1):
        h = '<p class="head" style="font-weight:700;font-size:%spt;line-height:1.35">%d. %s <span class="ref" style="font-size:%spt">%s</span></p>' % (
            pt['head'], i, e(st['heading']), pt['ref'], e(st['ref_label']))
        body = ''
        if 'bodies' in extras or ('step4' in extras and i == 4):
            body += para % ('body', pt['text'], '', e(st['body']))
        if size == 'hagaki':
            quoted = ('「%s」' if lang == 'ja' else '“%s”') % e(st['verse'])
            body += para % ('verse', pt['text'], ' data-ref="%s"' % st['ref'], quoted)
        items.append('<li style="margin-top:%smm">%s%s</li>' % (gap, h, body))
    prayer = ''
    if 'prayer' in extras:
        prayer = '<p class="prayer" style="font-size:%spt;line-height:1.42;margin-top:%smm"><b>%s</b> %s</p>' % (
            pt['text'], gap, TEXT[lang]['prayer'], e(g['prayer']))
    bible = ''
    if size == 'hagaki':
        bible = '<p class="bible" style="font-size:%spt;line-height:1.3;margin-top:0.8mm;color:var(--ink-2)">%s</p>' % (pt['ref'], e(g['bible']))
    return ('<section class="face front" lang="%s" data-extras="%s">'
            '<p class="title" style="font-weight:700;font-size:%spt;line-height:1.2">%s</p><ol>%s</ol>%s'
            '<p class="last" style="font-size:%spt;line-height:1.4;padding-top:%smm">%s</p>%s</section>') % (
        lang, ' '.join(extras), pt['title'], e(g['title']), ''.join(items), prayer, pt['text'], gap, e(g['last']), bible)


MEASURE = '''<script>addEventListener("load", function () { document.fonts.ready.then(function () {
  var f = document.querySelector(".face"), cs = getComputedStyle(f), r = f.getBoundingClientRect(), over = [];
  var bottom = r.bottom - parseFloat(cs.paddingBottom) + 0.5, right = r.right - parseFloat(cs.paddingRight) + 0.5;
  f.querySelectorAll("p, li, span, b").forEach(function (x) { var b = x.getBoundingClientRect();
    if (b.bottom > bottom || b.right > right) over.push(x.textContent.slice(0, 24)); });
  var last = f.querySelector(".last"), prev = last.previousElementSibling;
  if (prev && prev.getBoundingClientRect().bottom > last.getBoundingClientRect().top + 0.5) over.push("last line overlaps");
  document.title = over.length ? "OVER " + over.join(" | ") : "FIT"; }); });</script>'''


def fits(size, face, font):
    """(True, 'FIT') when every line of the face stays inside the card's padding, measured in Chrome with the card font."""
    tmp = tempfile.mkdtemp(prefix='tract-fit-')
    try:
        src = os.path.join(tmp, 'f.html')
        open(src, 'w', encoding='utf8').write(page(size, [face], font).replace('</body>', MEASURE + '</body>'))
        out = subprocess.run([find_chrome(), '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                              '--virtual-time-budget=4000', '--dump-dom', 'file://' + src], check=True, capture_output=True, text=True).stdout
        t = re.search(r'<title>(.*?)</title>', out, re.S)
        if not t or t.group(1) == 'card':
            raise RuntimeError('could not measure the %s front' % size)
        return t.group(1) == 'FIT', t.group(1)
    finally:
        shutil.rmtree(tmp)


def chosen_layout():
    with open(os.path.join(OUT, 'cards', 'layout.json'), encoding='utf8') as f:
        return {s: {l: tuple(x) for l, x in v.items()} for s, v in json.load(f).items()}



def back_meishi(lang, types, matrix):
    t = TEXT[lang]
    rows = []
    for a, targets in strong_against(types, matrix):
        rows.append('<div class="r"><b>%s</b><span>%s</span></div>' % (a[lang], ('・' if lang == 'ja' else ', ').join(x[lang] for x in targets) or t['none']))
    small = '5.2pt' if lang == 'ja' else '4.7pt'
    return '''<section class="face back">
<style>.back .h { font-weight: 700; font-size: 6.4pt; }
.back .g { display: grid; grid-template-columns: 1fr 1fr; grid-auto-flow: column; grid-template-rows: repeat(9, auto); column-gap: 2.5mm; margin-top: 1.2mm; }
.back .r { display: grid; grid-template-columns: %s 1fr; align-items: baseline; border-top: 0.2mm solid var(--rule); padding: %s 0; line-height: 1.2; }
.back .r b { font-size: 5.6pt; } .back .r span { font-size: %s; }</style>
<p class="h">%s</p><div class="g">%s</div>
<p class="foot" style="font-size:4.3pt">%s</p></section>''' % ('11.5mm' if lang == 'ja' else '10.5mm', '0.85mm' if lang == 'ja' else '0.5mm', small, t['list_head'], ''.join(rows), DISCLAIMER)


def back_hagaki(lang, types, matrix):
    t = TEXT[lang]
    head = ''.join('<th scope="col"><span>%s</span></th>' % d[lang] for d in types)
    body = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (a[lang], ''.join('<td>%s</td>' % SYMBOL[m] for m in row)) for a, row in zip(types, matrix))
    return '''<section class="face back">
<style>.back .h { font-weight: 700; font-size: 10pt; display: flex; justify-content: space-between; align-items: baseline; }
.back .h small { font-weight: 400; font-size: 6.5pt; color: var(--ink-2); }
.back table { border-collapse: collapse; margin-top: 1.2mm; width: 100%%; table-layout: fixed; }
.back th, .back td { border: 0.15mm solid var(--rule); text-align: center; font-size: 6.6pt; line-height: 1; }
.back td { height: 3.45mm; font-size: 7pt; }
.back tbody th { text-align: left; padding-left: 0.8mm; font-size: 6pt; width: %s; white-space: nowrap; }
.back thead th { height: %s; vertical-align: bottom; padding-bottom: 0.6mm; font-weight: 400; font-size: 5.6pt; }
.back thead th span { %s }
.back tbody tr:nth-child(odd) td, .back tbody tr:nth-child(odd) th { background: var(--rule); }
.back .corner { font-size: 5pt; text-align: left; padding-left: 0.8mm; vertical-align: bottom; width: %s; }</style>
<p class="h">%s <small>%s</small></p>
<table><thead><tr><th class="corner">%s ↓ / %s →</th>%s</tr></thead><tbody>%s</tbody></table>
<p style="font-size:6pt;margin-top:1mm;color:var(--ink-2)">%s</p>
<p class="foot" style="font-size:5.2pt">%s</p></section>''' % (
        '13mm' if lang == 'ja' else '12.5mm', '11mm' if lang == 'ja' else '10mm',
        'writing-mode: vertical-rl; text-orientation: upright; letter-spacing: -0.3pt;' if lang == 'ja' else 'writing-mode: vertical-rl; transform: rotate(180deg);',
        '14mm' if lang == 'ja' else '13.5mm',
        t['chart_head'], t['legend'], t['rows'], t['cols'], head, body, t['dual'], DISCLAIMER)


def page(size, faces, font, lang='ja'):
    return '<!doctype html><html lang="%s"><head><meta charset="utf-8"><title>card</title>%s</head><body>%s</body></html>' % (lang, style(size, font), ''.join(faces))


def chrome(*args):
    # PNG screenshots use the old headless mode: in the new one the window size includes about 87 px of browser frame on
    # this Chromium (128), so the bottom of a card was cut off. $TRACT_HEADLESS overrides it for a Chrome without it.
    mode = os.environ.get('TRACT_HEADLESS') or ('old' if any(a.startswith('--screenshot') for a in args) else 'new')
    subprocess.run([find_chrome(), '--headless=' + mode, '--disable-gpu', '--no-pdf-header-footer', '--hide-scrollbars',
                    '--allow-file-access-from-files', '--run-all-compositor-stages-before-draw', '--virtual-time-budget=4000'] + list(args),
                   check=True, capture_output=True)


def main():
    types, matrix = load_chart()
    font = fonts()
    cards = os.path.join(OUT, 'cards')
    os.makedirs(cards, exist_ok=True)
    layout = {}
    for size in SIZES:
        for extras in LAYOUTS[size]:  # one layout for both languages, so the Japanese and English cards say the same
            ok = True
            for lang in ('ja', 'en'):
                fit, why = fits(size, front(size, lang, extras), font)
                print(size, lang, ' '.join(extras) or '(base)', why[:160])
                ok = ok and fit
            if ok:
                layout[size] = {lang: list(extras) for lang in ('ja', 'en')}
                break
        else:
            sys.exit('%s: even the base layout does not fit at the minimum sizes' % size)
    with open(os.path.join(cards, 'layout.json'), 'w', encoding='utf8') as f:
        json.dump(layout, f, indent=1)
        f.write('\n')
    tmp = tempfile.mkdtemp(prefix='tract-')
    try:
        for size in SIZES:
            w, h = SIZES[size]
            px = (round(w / 25.4 * 96), round(h / 25.4 * 96))
            for lang in ('ja', 'en'):
                f_ = front(size, lang)
                b_ = back_meishi(lang, types, matrix) if size == 'meishi' else back_hagaki(lang, types, matrix)
                name = 'card-%s-%s' % (size, lang)
                src = os.path.join(tmp, name + '.html')
                open(src, 'w', encoding='utf8').write(page(size, [f_, b_], font, lang))
                chrome('--print-to-pdf=' + os.path.join(cards, name + '.pdf'), 'file://' + src)
                for side, face in (('front', f_), ('back', b_)):
                    one = os.path.join(tmp, '%s-%s.html' % (name, side))
                    open(one, 'w', encoding='utf8').write(page(size, [face], font, lang))
                    chrome('--screenshot=' + os.path.join(cards, '%s-%s.png' % (name, side)), '--window-size=%d,%d' % px,
                           '--force-device-scale-factor=3.125', 'file://' + one)  # 3.125 x 96 = 300 dpi
                print(name, layout[size][lang])
    finally:
        shutil.rmtree(tmp)


if __name__ == '__main__':
    sys.exit(main())
