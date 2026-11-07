"""Build the wheel page in several original visual treatments, one self-contained file each.

Each variant is a design study for a conversation with an audience (a ministry, an app, a school). None uses
another organisation's logo, artwork or wording, and each page says it is not made by or affiliated with them.
Colours are chosen for the study and are not official brand colours.

Usage: python3 scripts/build_variants.py [name ...]   -> frontends/wheel/dist/<name>.html
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_SL = ['#2f62ad', '#c27a1f', '#23897a', '#a63f6f', '#6d7d22', '#7d52b8', '#b54d33', '#9aa3ae']
BASE_SD = ['#6f9be0', '#e0a24f', '#4fc0ad', '#dc77a6', '#a8bb4d', '#ad8ae6', '#e58466', '#5f6874']

V = {
    'base': dict(title='Word Wheel', eyebrow='', fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500',
                 display='"Gentium Book Plus", serif', body='"IBM Plex Sans", system-ui, sans-serif',
                 L=('#f3f5f7', '#ffffff', '#1c2430', '#4a5566', '#d9dee5', '#2f5fb3'),
                 D=('#12161c', '#1a2028', '#e6eaf0', '#a4aebb', '#2c3540', '#8fb3ff'), sl=BASE_SL, sd=BASE_SD, extra='', who=''),
    'illustrated': dict(title='Word Wheel, Illustrated', eyebrow='Design study: a story-first look',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Archivo:wght@500;700;800&family=IBM+Plex+Mono:wght@400;500',
                 display='"Archivo", system-ui, sans-serif', body='"Archivo", system-ui, sans-serif',
                 L=('#eef0ea', '#fbfcf8', '#1f2a24', '#56625a', '#cfd6cc', '#1f6f5c'),
                 D=('#141a17', '#1c2420', '#e8ede6', '#a9b5ac', '#2e3a33', '#7fd0b8'),
                 sl=['#1f6f5c', '#d39b2a', '#3d5f8c', '#b55a3c', '#7c8f3a', '#8a5a9e', '#4a8f9c', '#a0a89f'],
                 sd=['#5cc2a6', '#ebbd5c', '#7fa3d6', '#e0896a', '#b3c76a', '#c193d6', '#7cc6d2', '#5c665f'],
                 extra='h1 { font-size: 40px; font-weight: 800; letter-spacing: -.01em; text-transform: uppercase; }\n'
                       '.panel { border: 2px solid var(--ink); border-radius: 4px; box-shadow: 5px 5px 0 var(--rule); }\n'
                       'h2 { font-weight: 800; text-transform: uppercase; letter-spacing: .03em; font-size: 16px; }',
                 who='an illustrated, story-first Bible teaching ministry such as BibleProject'),
    'reading-app': dict(title='Word Wheel, Reading App', eyebrow='Design study: inside a Bible reading app',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Figtree:wght@400;600;800&family=IBM+Plex+Mono:wght@400;500',
                 display='"Figtree", system-ui, sans-serif', body='"Figtree", system-ui, sans-serif',
                 L=('#f2f2f2', '#ffffff', '#121212', '#5c5c5c', '#e3e3e3', '#c4362c'),
                 D=('#0d0d0d', '#1b1b1b', '#f2f2f2', '#a8a8a8', '#2e2e2e', '#ff7a6e'),
                 sl=['#c4362c', '#2a6fdb', '#1d9a6c', '#d98b1a', '#7b4fd6', '#2b9bb5', '#b8457e', '#a3a3a3'],
                 sd=['#ff7a6e', '#77a7ff', '#55d1a0', '#f2b457', '#ad8bff', '#6cd0e6', '#ef86b8', '#5c5c5c'],
                 extra='.grid { grid-template-columns: minmax(0, 1fr); max-width: 640px; margin: 0 auto; }\n'
                       '.panel { border: 0; border-radius: 22px; box-shadow: 0 1px 2px rgba(0,0,0,.06), 0 8px 24px rgba(0,0,0,.05); }\n'
                       '.seg { border-radius: 999px; } .wrap > header, .controls { max-width: 640px; margin-inline: auto; }\n'
                       'h1 { font-weight: 800; font-size: 30px; } h2 { font-weight: 800; }',
                 who='a Bible reading app with a broad, everyday audience such as YouVersion'),
    'acts2': dict(title='Word Wheel, Acts 2 Berkeley', eyebrow='Design study: for a church small group',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Literata:opsz,wght@7..72,400;7..72,700&family=Nunito+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;500',
                 display='"Literata", Georgia, serif', body='"Nunito Sans", system-ui, sans-serif',
                 L=('#eef2ef', '#ffffff', '#1b2b24', '#4f6158', '#d3ddd7', '#2c6e4f'),
                 D=('#111915', '#18221d', '#e4ece7', '#a1b2a8', '#2a3831', '#7cc9a2'),
                 sl=['#2c6e4f', '#c08a2d', '#3b6aa0', '#a8503d', '#6f8a35', '#7d5aa6', '#3f8f8f', '#9eaaa3'],
                 sd=['#6fc49a', '#e5b765', '#82abe0', '#e08a76', '#adc66d', '#b89ae0', '#78cccc', '#5d6a63'],
                 extra='', who='a local church small group (Acts 2 Network Berkeley)'),
    'gateway': dict(title='Word Wheel, Gateway', eyebrow='Design study: for a seminary Greek class',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Crimson+Pro:wght@500;700&family=Source+Sans+3:wght@400;600&family=IBM+Plex+Mono:wght@400;500',
                 display='"Crimson Pro", Georgia, serif', body='"Source Sans 3", system-ui, sans-serif',
                 L=('#eff2f6', '#ffffff', '#0e2238', '#4b5b6e', '#d5dde7', '#0e3a66'),
                 D=('#0c131c', '#141e2a', '#e5ebf2', '#a0adbd', '#28364a', '#8ab8ec'),
                 sl=['#0e3a66', '#c39a2e', '#2f8a7e', '#9c4a5c', '#6a7f2c', '#6c58a8', '#b5603a', '#9ba5b1'],
                 sd=['#6ea4dc', '#e8c15e', '#62c4b7', '#dc8598', '#aec462', '#a895e2', '#e8946b', '#5d6876'],
                 extra='h1 { font-size: 34px; }', who='Gateway Seminary students and faculty'),
    'biola': dict(title='Word Wheel, Biola', eyebrow='Design study: for a seminary Greek class',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Libre+Franklin:wght@400;600;800&family=IBM+Plex+Mono:wght@400;500',
                 display='"Libre Franklin", system-ui, sans-serif', body='"Libre Franklin", system-ui, sans-serif',
                 L=('#f4f3f3', '#ffffff', '#1d1f2b', '#565866', '#e0dddd', '#a3172f'),
                 D=('#151418', '#1e1d22', '#ecebef', '#aaa8b3', '#33313a', '#ff8a9c'),
                 sl=['#a3172f', '#1f3a68', '#c68a1e', '#2a8a72', '#6d4fa8', '#3d7fae', '#7f8a2c', '#a6a3a3'],
                 sd=['#ff8a9c', '#7c9de0', '#ecb75a', '#5fcbae', '#ab90e8', '#79b9e6', '#bcc666', '#5f5d64'],
                 extra='h1 { font-weight: 800; letter-spacing: -.01em; } h2 { font-weight: 800; }', who='Biola University and Talbot School of Theology students and faculty'),
    'southern': dict(title='Word Wheel, Southern', eyebrow='Design study: for a seminary Greek class',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Cormorant+Garamond:wght@600;700&family=Source+Sans+3:wght@400;600&family=IBM+Plex+Mono:wght@400;500',
                 display='"Cormorant Garamond", Georgia, serif', body='"Source Sans 3", system-ui, sans-serif',
                 L=('#f3f3f1', '#ffffff', '#141414', '#555552', '#dcdcd7', '#7a5c12'),
                 D=('#101010', '#1a1a19', '#efefec', '#a9a9a4', '#30302e', '#e2c26f'),
                 sl=['#141414', '#a6801f', '#2f6d8a', '#8f3b3b', '#5f7a3a', '#5b4b8a', '#3e8a7a', '#a5a5a0'],
                 sd=['#e8e8e4', '#e2c26f', '#71b0cf', '#d98080', '#a4c27e', '#a796d9', '#78c9b8', '#5a5a57'],
                 extra='h1 { font-size: 40px; font-weight: 700; } h2 { font-size: 22px; }', who='Southern Baptist Theological Seminary students and faculty'),
    'southeastern': dict(title='Word Wheel, Southeastern', eyebrow='Design study: for a seminary Greek class',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Source+Sans+3:wght@400;600&family=IBM+Plex+Mono:wght@400;500',
                 display='"Source Serif 4", Georgia, serif', body='"Source Sans 3", system-ui, sans-serif',
                 L=('#eef3f8', '#ffffff', '#0f2740', '#4a5d72', '#d2deea', '#0b4a86'),
                 D=('#0b141e', '#121e2b', '#e4ecf4', '#9fb0c2', '#25374a', '#86bdf0'),
                 sl=['#0b4a86', '#4aa3d8', '#c58b2a', '#2d8a6a', '#94456a', '#6c5aa8', '#a85a3a', '#9aa8b5'],
                 sd=['#86bdf0', '#8fd0f5', '#e8b865', '#62c9a4', '#da86ad', '#a99ae6', '#e08e6c', '#5b6876'],
                 extra='', who='Southeastern Baptist Theological Seminary students and faculty'),
    'midwestern': dict(title='Word Wheel, Midwestern', eyebrow='Design study: for a seminary Greek class',
                 fonts='Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Merriweather+Sans:wght@400;700;800&family=IBM+Plex+Mono:wght@400;500',
                 display='"Merriweather Sans", system-ui, sans-serif', body='"Merriweather Sans", system-ui, sans-serif',
                 L=('#f2f3f5', '#ffffff', '#16202e', '#525c6a', '#dadee4', '#22406e'),
                 D=('#10141a', '#181e26', '#e7ebf0', '#a5adb9', '#2c3440', '#8db0ea'),
                 sl=['#22406e', '#b98a2a', '#7a2e3a', '#2f8478', '#6a7d2c', '#5f52a0', '#3b7fa8', '#9ea5b0'],
                 sd=['#8db0ea', '#e3b860', '#d98493', '#64c4b6', '#adc265', '#a597e2', '#78b9e2', '#5e6672'],
                 extra='body { font-size: 14.5px; } h1 { font-weight: 800; }', who='Midwestern Baptist Theological Seminary students and faculty'),
}


def tokens(v):
    def block(p, s, dark):
        names = ('paper', 'sheet', 'ink', 'ink-2', 'rule', 'focus')
        out = ' '.join('--%s: %s;' % (n, c) for n, c in zip(names, p))
        out += ' ' + ' '.join('--s%d: %s;' % (i + 1, c) for i, c in enumerate(s[:7])) + ' --s0: %s;' % s[7]
        return out + (' color-scheme: dark;' if dark else '')
    common = ('--greek: "Gentium Book Plus", "Gentium Plus", "Times New Roman", serif; --display: %s; --body: %s; '
              '--mono: "IBM Plex Mono", ui-monospace, Menlo, monospace;' % (v['display'], v['body']))
    return (':root { %s %s }\n@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { %s } }\n'
            ':root[data-theme="dark"] { %s }\n' % (block(v['L'], v['sl'], False), common,
                                                    block(v['D'], v['sd'], True), block(v['D'], v['sd'], True)))


def build(name):
    v = V[name]
    s = open(os.path.join(ROOT, 'frontends/wheel/template.html'), encoding='utf8').read()
    a, b = s.index('/*TOKENS*/'), s.index('/*END TOKENS*/') + len('/*END TOKENS*/')
    s = s[:a] + tokens(v) + s[b:]
    s = s.replace('/*TITLE*/Word Wheel', v['title']).replace('/*H1*/Word Wheel', 'Word Wheel')
    s = s.replace('/*EYEBROW*/', v['eyebrow'])
    s = s.replace('/*EXTRA*/', 'h1, h2 { font-family: var(--display); }\nbody { font-family: var(--body); }\n' + v['extra'])
    s = s.replace('href="https://fonts.googleapis.com/css2?family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap"',
                  'href="https://fonts.googleapis.com/css2?family=%s&display=swap"' % v['fonts'])
    who = ('This is a design study made for a conversation with %s. It is not made by or affiliated with them, '
           'and its colours are chosen for the study, not official. ' % v['who']) if v['who'] else ''
    s = s.replace('/*FORNOTE*/', who)
    data = open(os.path.join(ROOT, 'frontends/demo-data.json'), encoding='utf8').read().replace('</', '<\\/')
    s = s.replace('/*DATA*/null', data)
    assert '/*' not in s.split('<script>')[0].replace('/* Layout', ''), 'unfilled marker'
    out = os.path.join(ROOT, 'frontends/wheel/dist/%s.html' % name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf8').write(s)
    return out


if __name__ == '__main__':
    for n in sys.argv[1:] or list(V):
        print(build(n))
