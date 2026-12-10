"""Pages that show a first draft in a dialect (languages/nagoya/, languages/mikawa/), built from the hand-over file of its
run (mts/pilot/runs/<run>/HANDOVER.json). The text is read from the file as it is and never typed here, so a draft that changes
or is withheld changes or stops the build. The label stands beside the text, the words that are not in the Greek keep their
brackets, the notes and the local guide stay apart from the text.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(ROOT, 'mts', 'pilot', 'runs')
PAGES = {  # site folder -> (run, English name, Japanese name)
    'languages/nagoya': ('Jhn.3.14-21.ja-nagoya.modern', 'Nagoya dialect', '名古屋弁'),
    'languages/mikawa': ('Jhn.3.14-21.ja-mikawa-west.modern', 'West Mikawa dialect', '西三河弁'),
}
esc = lambda s: html.escape(s, quote=False)
jdate = lambda d: '%d年%d月%d日' % tuple(int(x) for x in d.split('-'))


def load(run):
    with open(os.path.join(RUNS, run, 'HANDOVER.json'), encoding='utf8') as f:
        d = json.load(f)
    assert d['withheld'] is False and not d['withheld_because'], (run, 'is withheld: it must not be shown')
    assert d['label']['native'] and d['label']['en'] and d['status'] == 'machine draft, not checked by people', run
    assert all(v['status'] == d['status'] and v['origin'] == 'model-draft' for v in d['verses']), run
    assert d['standard_text']['licence'] == 'Public Domain', run
    return d


def both(tag, en, ja, attrs=''):
    """One element in each language; the page shows the reader's."""
    return '<%s class="ows-en" lang="en"%s>%s</%s>\n<%s class="ows-ja" lang="ja"%s>%s</%s>\n' % (tag, attrs, en, tag, tag, attrs, ja, tag)


def page(folder):
    run, name, name_ja = PAGES[folder]
    d = load(run)
    with open(os.path.join(RUNS, run, 'run.json'), encoding='utf8') as f:
        base = json.load(f).get('base', 'Byz')
    greek_en, greek_ja = {'SBL': ('the SBL Greek New Testament', 'SBL ギリシア語新約聖書'), 'Byz': ('the Byzantine text', 'ビザンチン型の本文')}[base]
    num = lambda ref: ref.split('.')[2]
    verses = ''
    for v in d['verses']:
        notes = ''.join('<li>%s</li>' % esc(n['text']) for n in v['notes'])
        verses += ('    <li class="ows-card draft-verse" data-sha="%s">\n      <h3>%s</h3>\n'
                   '      <p class="draft-text" lang="ja">%s</p>\n      <p class="ows-muted">%s<span lang="ja">%s</span></p>\n'
                   '      <details class="ows-more"><summary><span class="ows-en" lang="en">Notes, in Japanese</span><span class="ows-ja" lang="ja">注</span><span class="ows-count">%d</span></summary>'
                   '<ul class="facts" lang="ja">%s</ul></details>\n    </li>\n'
                   % (v['draft_sha'], '<span class="ows-en" lang="en">Verse %s</span><span class="ows-ja" lang="ja">%s節</span> <span class="ows-label ows-label-draft"><span class="ows-en" lang="en">Draft</span><span class="ows-ja" lang="ja">下書き</span></span>' % (num(v['ref']), num(v['ref'])),
                      esc(v['text_with_added_words_marked']),
                      '<span class="ows-en" lang="en">Freedom Bible: </span><span class="ows-ja" lang="ja">フリーダム・バイブル：</span>', esc(v['standard_text']), len(v['notes']), notes))
    g = d['local_guide']
    guide = ''
    for n in g['notes']:
        src = '、'.join('<a href="%s">%s</a>' % (html.escape(s['url']), esc(re.sub(r' \(.*\)$', '', s['name']))) for s in n['sources'])
        guide += '<div class="ows-note" lang="ja"><h3>%s</h3><p>%s</p><p class="ows-note-small">%s</p></div>\n' % (esc(n['heading']), esc(n['text']), src)
    questions = ''.join('<li>%s</li>' % esc(q['question']) for q in d['questions_for_people'])
    # The run's own label says how the draft was made; the page says only what a reader needs (Kentaro, 2026-12-10: no
    # notes on how a text was made; the Draft tag stays on dialect drafts).
    label = both('p', 'A first draft. It is not Scripture. Please tell us what is wrong.', '最初の下書きです。聖書本文ではありません。おかしいところを教えてください。')
    return '''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(name)s: John 3:14-21</title>
<style>
/* Layout: one draft passage (scripts/dialect_pages.py). The label first, how it was made, then one card a verse: the draft, the
   standard Japanese, the notes closed. The local guide and the questions for speakers come after, apart from the text. */
* { box-sizing: border-box; }
.crumb { font-size: var(--fs-sm); }
h1 { margin: var(--sp-3) 0 0; }
.ows-card p.draft-text { font: var(--fs-lg)/1.8 var(--ja-sans); color: var(--ink); margin: var(--sp-2) 0 0; max-width: var(--measure); }
.draft-verse .ows-more { margin-top: var(--sp-2); }
.draft-verse .ows-more > summary { padding: 0; }
.draft-verse .ows-more .ows-count { margin-left: 0; }
.ows-note h3 { margin: 0; }
.nobr { white-space: nowrap; }
ul.facts { margin: var(--sp-3) 0 0; padding-left: 1.3em; max-width: var(--measure); display: grid; gap: var(--sp-2); }
.ows-page p.ows-row { margin-top: var(--sp-5); }
</style>

<body class="ows-page">
<div class="wrap">
  <p class="crumb"><a href="../"><span class="ows-en" lang="en">Local languages</span><span class="ows-ja" lang="ja">地域のことば</span></a></p>
  %(h1)s
  <div class="ows-draft" role="note">%(label)s</div>
  %(how)s
  <ol class="ows-cards">
%(verses)s  </ol>
  <section id="guide">
  %(guide_h)s
  <div class="ows-draft" role="note">%(guide_label)s</div>
  %(guide)s
  </section>
  <section id="help">
  %(help)s
  <ul class="facts" lang="ja">%(questions)s</ul>
  <p class="ows-row"><a class="ows-btn" href="../"><span class="ows-en" lang="en">Back to local languages</span><span class="ows-ja" lang="ja">地域のことばに戻る</span></a></p>
  </section>
</div>
''' % {
        'name': name,
        'h1': both('h1', 'John 3:14-21, a first draft in the %s' % name, 'ヨハネ 3:14-21<br>%sの最初の下書き' % name_ja),
        'label': label,
        'how': both('p', ('Made from the Greek on %s. The Greek is ' + greek_en + '. Words in <span class="nobr">［ ］</span> are not in the Greek and were added to make the sentence clear. Under each verse is the Japanese Freedom Bible in standard Japanese, so that you can compare.') % d['date'],
                    ('%sに、ギリシア語から作りました。もとにしたのは' + greek_ja + 'です。<span class="nobr">［ ］</span>の中は、ギリシア語にはなく、文を分かりやすくするために足したことばです。比べられるように、各節の下に共通語のフリーダム・バイブルを置きました。') % jdate(d['date']))
               + both('p', 'Please do not copy or print it as a Bible text. Its licence is not decided yet.', '聖書の本文として写したり印刷したりしないでください。この下書きのライセンスは、まだ決まっていません。'),
        'verses': verses,
        'guide_h': both('h2', 'A local note, apart from the text', '本文とは別の、地域の人への注'),
        'guide_label': both('p', 'A local guide. It is not part of the translation.', '地域のガイドです。聖書の訳文ではありません。'),
        'guide': guide,
        'help': both('h2', 'If you grew up with this speech', 'このことばで育った方へ')
                + both('p', 'Please read it aloud and tell us what is wrong with the feedback button. You do not need to give your name. These are the questions we would like to ask, in Japanese.',
                       '声に出して読み、おかしいところを「ご意見」のボタンから教えてください。お名前はいりません。お聞きしたいのは、次のことです。')
                + both('p', '<strong>If being known for this could put you or anyone else in danger, please do not use the button.</strong>', '<strong>このことで名前が知られると、あなたやほかの人に危険があるかもしれない場合は、ボタンを使わないでください。</strong>'),
        'questions': questions}
