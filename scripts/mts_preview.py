"""A side-by-side view of one MTS pilot passage for the Translation System page, behind one switch.

SHOW below is the only switch, and it is False. Showing any MTS draft text in public is Kentaro's decision and
touches doctrine (mts/METHOD.md: no MTS output is Scripture; humans and churches decide). While SHOW is False the
build leaves the page exactly as written and nothing here reaches the site.

When SHOW is True, scripts/build_site.py puts section() into lab/translation-system/ before "Related work" (or,
on a page without that heading, before "Who decides"). For each verse of PASSAGE it shows: the Greek base text
(STEPBible TAGNT, CC BY 4.0), the context notes from open sources with each one's source and licence, the two
drafts with added words in brackets, the checkpoints the drafter answered, and who has reviewed the verse
(read from mts/pilot/review/decisions.jsonl by mts/review.py; today nobody).

    python3 scripts/mts_preview.py            # print the section to stdout, to read it without building
"""
import html, json, os, re, sys

SHOW = False  # the one switch: Kentaro decides whether any MTS draft text appears on the public site

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MTS = os.path.join(ROOT, 'mts')
PASSAGE = 'Luk.1.1-4'
TITLE = 'Luke 1:1-4'
PROFILES = (('en-general', ('Draft for a general English reader', '一般の英語の読者向けの下書き'), 'en'),
            ('ja-seeker', ('Draft for a Japanese reader with no church background', '教会に通ったことのない日本の読者向けの下書き'), 'ja'))
LICENCES = {'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0/',
            'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/'}


def load(*parts):
    with open(os.path.join(*parts), encoding='utf-8') as f:
        return json.load(f)


def reviewers():
    sys.path.insert(0, MTS)
    import review  # mts/review.py
    return review.status()


def e(s):
    return html.escape(s or '', quote=True)


def bi(en, ja, tag='span'):
    """Both languages in the page (design/components.md): the language switch shows one. en and ja are HTML."""
    return '<%s class="ows-en">%s</%s><%s class="ows-ja" lang="ja">%s</%s>' % (tag, en, tag, tag, ja, tag)


def verse_label(ref):
    book, ch, vs = ref.split('.')
    return '%s %s:%s' % ({'Luk': 'Luke', 'Jhn': 'John', 'Mrk': 'Mark'}[book], ch, vs)


def note_html(n):
    lic = '<a href="%s">%s</a>' % (LICENCES[n['license']], e(n['license'])) if n['license'] in LICENCES else e(n['license'])
    src = '<a href="%s">%s</a>' % (e(n['source_url']), e(n['source'])) if n.get('source_url') else e(n['source'])
    return ('<li><p><b>%s</b> %s</p><p class="ows-note-small">%s, %s, %s</p></li>'
            % (e(n['about']), e(n['note']), src, e(n['source_id']), lic))


def section():
    stage_b = load(MTS, 'pilot', 'stage_b', PASSAGE + '.json')
    notes = load(MTS, 'context_notes.json')['by_ref']
    drafts = {pid: {v['ref']: v for v in load(MTS, 'pilot', 'drafts', '%s.%s.json' % (PASSAGE, pid))['verses']}
              for pid, _, _ in PROFILES}
    status = reviewers()
    names = {c['id']: c['name'] for c in load(MTS, 'checkpoints.json')['checkpoints']}
    out = ['<h2 id="trial">%s</h2>' % bi('A trial passage: ' + TITLE, '試しの箇所：ルカ 1:1-4'),
           '<div class="ows-draft" role="note">%s</div>' % bi(
               'Draft. Not Scripture. A model drafted these renderings and no person has checked them yet. Do not '
               'quote them as Scripture.',
               '下書きです。聖書本文ではありません。この訳文はAIが作った下書きで、まだだれも確認していません。'
               '聖書として引用しないでください。', 'p'),
           bi('Each verse shows the stages side by side: the Greek, the notes from open sources that make the context '
              'visible, two drafts for two readers, the checks the drafter answered, and who has reviewed it.',
              '各節に、段階を並べて示します。ギリシャ語、背景を見えるようにするオープンな資料の注、二人の読者向けの'
              '二つの下書き、下書きを作った側が答えた確認項目、そしてだれがレビューしたかです。', 'p'),
           '<p><span class="ows-label ows-label-added">%s</span> %s</p>' % (bi('Added', '加えた語'), bi(
               'Words in [brackets] are not in the Greek. They were added for clarity.',
               '［ ］の中の語はギリシャ語にはありません。分かりやすくするために加えた語です。'))]
    for v in stage_b['verses']:
        ref = v['ref']
        out.append('<h3>%s</h3>' % verse_label(ref))
        out.append('<blockquote class="ows-verse"><p lang="grc">%s</p><cite>%s</cite></blockquote>' % (
            e(v['stage_a']['base_text'].replace('¶', '')),
            bi('Greek base text: NA28 as tagged in STEPBible TAGNT (CC BY 4.0)',
               'ギリシャ語の底本：STEPBible TAGNT のタグによる NA28（CC BY 4.0）')))
        n = notes.get(ref, [])
        out.append('<div class="ows-note"><p><b>%s</b></p><ul class="list">%s</ul></div>' % (
            bi('Context notes from open sources (%d)' % len(n), 'オープンな資料による背景の注（%d件、英語）' % len(n)),
            ''.join(note_html(x) for x in n)))
        for pid, label, lang in PROFILES:
            d = drafts[pid][ref]
            out.append('<div class="ows-draft"><p><span class="ows-label ows-label-draft">%s</span> %s</p>'
                       '<p lang="%s">%s</p></div>' % (bi('Draft', '下書き'), bi(*label), lang, e(d['text'])))
        cps = sorted({a['id'] for pid, _, _ in PROFILES for a in drafts[pid][ref]['checkpoint_answers']})
        out.append('<p class="ows-note-small">%s %s</p>' % (
            bi('Checkpoints the drafter answered (not yet checked by a person):',
               '下書きを作った側が答えた確認項目（まだ人が確認していません）：'),
            e('; '.join(names.get(c, c) for c in cps))))
        who = sorted({x for pid, _, _ in PROFILES for x in status.get((ref, pid), {}).get('reviewers', [])})
        out.append('<p class="ows-note-small">%s</p>' % (
            bi('Reviewed by: ', 'レビューした人：') + (e(', '.join(who)) if who else bi('nobody yet', 'まだいません'))))
    out.append('<p class="ows-note-small">%s</p>' % bi(
        'The context notes are a modified derivative of unfoldingWord Translation Notes and Translation Words (CC BY-SA '
        '4.0) and use MACULA Greek (CC BY 4.0). Notes marked "OSS note, not sourced" are written by Open Scripture '
        'Systems and not yet reviewed. The drafts have no licence yet.',
        '背景の注は unfoldingWord Translation Notes と Translation Words（CC BY-SA 4.0）を改変したもので、MACULA Greek'
        '（CC BY 4.0）も使っています。「OSS note, not sourced」とある注は Open Scripture Systems が書いたもので、'
        'まだレビューされていません。下書きのライセンスはまだ決まっていません。'))
    return '\n  '.join(out) + '\n'


def insert(page):
    """The page with the section added, when SHOW is True; the page unchanged otherwise."""
    if not SHOW:
        return page
    for anchor in ('<h2>Related work</h2>', '<h2>Who decides</h2>'):
        if anchor in page:
            return page.replace(anchor, section() + '\n  ' + anchor, 1)
    raise ValueError('Translation System page has neither "Related work" nor "Who decides"')


if __name__ == '__main__':
    sys.stdout.write(section())
