"""The "Draft numbers so far" section of the Translation Benchmark page (frontends/home/lab-benchmark.html).

Switched OFF. Publishing numbers about named translations is Kentaro's decision, so `SHOW_BENCH_RESULTS = False` keeps
the section, its Japanese strings and the sentence it replaces out of the site. True adds the section before "Who
decides", and the page's two lines "No ratings are published here" / "No rating is published yet" are reworded (see
`REWORD`), because with the switch on they would no longer be true.

What goes in: only texts whose licence allows publishing (`can_publish_text`), only numbers computed by the engine from
the text (never a verse, never a human answer), the six dimensions side by side and never added, the dimension that only
people can answer shown as unrated. No ranking, no verdict words. Source: bench/text/results/<id>.json.
"""
import glob
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(ROOT, 'bench', 'text', 'results')

SHOW_BENCH_RESULTS = False

ANCHOR = '<h2>Who decides</h2>'
REWORD = (
    ('<p>What exists today: this proposal, the six dimensions below, and the open questions. No ratings are published here.</p>',
     '<p>What exists today: this proposal, the six dimensions below, the open questions, and draft numbers for texts that are free to use.</p>'),
    ('A rating is published only together with its ground truths, its method and their sources, so it can be checked and repeated. No rating is published yet.',
     'A rating is published only together with its ground truths, its method and their sources, so it can be checked and repeated. The draft numbers below are measurements, not ratings.'),
)

JA = {
    'Draft numbers so far': 'これまでの測定値（下書き）',
    'These are draft measurements, not ratings.': 'これは下書きの測定値で、評価ではありません。',
    'Each number measures the text. It does not judge it.': '数字は本文を測ったもので、良し悪しを決めるものではありません。',
    'The six dimensions are side by side and are never added together.': '6つの観点は並べて示し、足し合わせることはしません。',
    'Compare readability only within one language.': '読みやすさは、同じ言語の中だけで比べてください。',
    'Only texts that are free to use are shown. No verse text is shown.': '自由に使える本文だけを載せています。聖句の本文は載せていません。',
    'Readability': '読みやすさ',
    'Usability': '使いやすさ',
    'Preservation of the original context': '原文の背景を保っているか',
    'Target context': '読者の言葉への自然さ',
    'Faithfulness': '原文に忠実か（加えず、省かず）',
    'Possible doctrinal error': '教理上の誤りの可能性',
    'New Testament sample, grade level (Flesch-Kincaid)': '新約聖書の標本、学年水準（フレッシュ・キンケイド）',
    'Words per sentence': '1文あたりの語数',
    'Share of uncommon words': '一般的でない語の割合',
    'Kanji share of characters': '文字に占める漢字の割合',
    'Characters per sentence': '1文あたりの文字数',
    'Share of kanji outside the 2010 Joyo list': '2010年常用漢字表にない漢字の割合',
    'Mean length of a kanji run, in characters': '漢字が続く長さの平均（文字数）',
    'Commas per sentence': '1文あたりの読点の数',
    'Verse numbering complete, New Testament': '節番号がそろっている割合（新約聖書）',
    'Marks the words the translators added': '訳者が補った語に印をつけている',
    'Open licence for the text': '本文は自由に使える',
    'Yes': 'はい',
    'No': 'いいえ',
    'Standard names and customs kept': '標準的な名前や習慣がそのまま残っている割合',
    'Archaic words, share of words': '古い語形の割合',
    'Classical forms per 100 sentences': '100文あたりの文語の形',
    'Greek words linked in the word alignment': '語の対応づけで英語とつながったギリシャ語の割合',
    'Greek content words with no link (a pointer, not a count of omissions)': 'つながらないギリシャ語の内容語の割合（省略の数ではなく目印）',
    'Share of the text marked as added by the translators': '訳者が補ったと印のある部分の割合',
    'Verses far shorter or longer than the rest, per Greek word': 'ギリシャ語1語あたりで極端に短い、または長い節の数',
    'Not measured': '測定していません',
    'Not rated yet. Only people can answer this.': 'まだ評価していません。これは人にしか答えられません。',
    'How these were measured': '測り方',
    'Readability, English: Flesch-Kincaid grade, and the New General Service List 1.2 for common words.': '読みやすさ（英語）：フレッシュ・キンケイドの学年水準と、一般的な語の表（New General Service List 1.2）。',
    'Readability, Japanese: kanji share, the 2010 Joyo kanji list, and the run lengths of Tateisi, Ono and Yamada (1988).': '読みやすさ（日本語）：漢字の割合、2010年の常用漢字表、立石・小野・山田（1988）の文字の連の長さ。',
    'Original context: 25 verses that name a person, custom or place, checked for the standard name.': '原文の背景：人・習慣・場所の名前が出る25の節で、標準的な名前が残っているかを確認。',
    'Faithfulness: the open word alignments of the Berean Standard Bible and unfoldingWord, against the STEPBible Greek text.': '忠実さ：Berean Standard Bible と unfoldingWord の語の対応づけを、STEPBible のギリシャ語本文と照らして確認。',
    'A word with no link is a pointer for a person to read. Many alignments are partly machine made.': 'つながらない語は、人が読んで確かめるための目印です。対応づけの多くは一部が機械で作られています。',
    'Doctrinal error: no machine score exists. People answer a list of creed and cross checks, and no person has yet.': '教理上の誤り：機械による点数はありません。信条と十字架についての確認項目に人が答えますが、まだ誰も答えていません。',
}


def _pct(v):
    return None if v is None else '%.1f%%' % (100 * v)


def _num(v):
    return None if v is None else '%.1f' % v


def load_results(results_dir=RESULTS):
    out = []
    for p in sorted(glob.glob(os.path.join(results_dir, '*.json'))):
        if os.path.basename(p) == 'summary.json':
            continue
        with open(p, encoding='utf8') as f:
            r = json.load(f)
        if (r.get('can_publish_text') is True and r.get('kind') == 'translation'
                and r.get('engine_version', '0') >= '0.2.0'
                and r['dimensions']['faithfulness']['verse_coverage'].get('scope') in (None, 'every book present')):
            out.append(r)
    return sorted(out, key=lambda r: (r['language'], r['id']))


def _row(label, value):
    v = value if value is not None else 'Not measured'
    return '<dt>%s</dt><dd>%s</dd>' % (html.escape(label), html.escape(v))


def _dim(name, rows):
    return '<div class="bbdim"><h4>%s</h4><dl>%s</dl></div>' % (html.escape(name), ''.join(_row(l, v) for l, v in rows))


def card(r):
    d = r['dimensions']
    lang = r['language'].split('-')[0]
    s = (d['readability'].get('sample') or {}).get('NT') or {}
    fa = d['faithfulness']
    align = fa['alignment_coverage']
    omit = fa.get('omission_pointers') or {}
    lr = fa.get('length_ratio_pointers') or {}
    if lang == 'en':
        read = [('New Testament sample, grade level (Flesch-Kincaid)', _num(s.get('flesch_kincaid_grade'))),
                ('Words per sentence', _num(s.get('words_per_sentence'))),
                ('Share of uncommon words', _pct(s.get('rare_word_share')))]
        target = [('Archaic words, share of words', _pct(s.get('archaic_form_share')))]
    else:
        rf = s.get('run_features') or {}
        read = [('Kanji share of characters', _pct(s.get('kanji_ratio'))),
                ('Characters per sentence', _num(s.get('chars_per_sentence'))),
                ('Share of kanji outside the 2010 Joyo list', _pct(s.get('non_joyo_kanji_share'))),
                ('Mean length of a kanji run, in characters', _num(rf.get('mean_kanji_run'))),
                ('Commas per sentence', _num(rf.get('tooten_per_sentence')))]
        target = [('Classical forms per 100 sentences', _num(s.get('classical_markers_per_100_sentences')))]
    use = d['usability']['automatic']
    cm = d['original_context']['context_markers']
    faith = [('Greek words linked in the word alignment', _pct(align.get('share'))),
             ('Greek content words with no link (a pointer, not a count of omissions)', _pct(omit.get('unlinked_share'))),
             ('Share of the text marked as added by the translators',
              _pct(fa['marked_additions'].get('share')) or _pct(fa.get('bracketed_additions', {}).get('share'))),
             ('Verses far shorter or longer than the rest, per Greek word',
              None if lr.get('status') != 'measured' else str(lr['verses_below_z_minus3'] + lr['verses_above_z_3']))]
    dims = [
        _dim('Readability', read),
        _dim('Usability', [('Verse numbering complete, New Testament', _pct(use.get('verse_numbering_complete_NT'))),
                           ('Marks the words the translators added', 'Yes' if (use.get('marks_added_words') or fa.get('bracketed_additions', {}).get('status') == 'measured') else 'No'),
                           ('Open licence for the text', 'Yes' if use.get('open_text_licence') else 'No')]),
        _dim('Preservation of the original context', [('Standard names and customs kept', _pct(cm.get('share_kept')))]),
        _dim('Target context', target),
        _dim('Faithfulness', faith),
        '<div class="bbdim"><h4>Possible doctrinal error</h4><p>Not rated yet. Only people can answer this.</p></div>',
    ]
    name = r['name']
    return ('<li class="ows-card bbcard"><h3 lang="%s">%s</h3>%s</li>' % (r['language'], html.escape(name), ''.join(dims)))


STYLE = ('<style>.bbgrid { list-style: none; padding: 0; margin: 16px 0 0; display: grid; gap: 14px; }'
         '.bbcard h3 { margin: 0 0 8px; } .bbdim { margin-top: 12px; } .bbdim h4 { margin: 0; font-size: 15px; color: var(--ink-2); }'
         '.bbdim dl { margin: 4px 0 0; display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 2px 16px; font-size: 15px; }'
         '.bbdim dd { margin: 0; text-align: right; font-variant-numeric: tabular-nums; } .bbdim p { margin: 4px 0 0; font-size: 15px; }'
         '.bbdim dt { overflow-wrap: anywhere; }</style>')


def section(results_dir=RESULTS):
    rs = load_results(results_dir)
    if not rs:
        return ''
    out = ['<h2>Draft numbers so far</h2>', STYLE,
           '<div class="status" role="note"><p>These are draft measurements, not ratings.</p>'
           '<p>Each number measures the text. It does not judge it.</p></div>',
           '<p>The six dimensions are side by side and are never added together.</p>',
           '<p>Compare readability only within one language.</p>',
           '<p>Only texts that are free to use are shown. No verse text is shown.</p>']
    for lang in ('en', 'ja'):
        cards = [card(r) for r in rs if r['language'].split('-')[0] == lang]
        if cards:
            out.append('<ul class="ows-cards bbgrid">%s</ul>' % ''.join(cards))
    out.append('<h3 style="margin-top:28px">How these were measured</h3><ul class="list">'
               '<li>Readability, English: Flesch-Kincaid grade, and the New General Service List 1.2 for common words.</li>'
               '<li>Readability, Japanese: kanji share, the 2010 Joyo kanji list, and the run lengths of Tateisi, Ono and Yamada (1988).</li>'
               '<li>Original context: 25 verses that name a person, custom or place, checked for the standard name.</li>'
               '<li>Faithfulness: the open word alignments of the Berean Standard Bible and unfoldingWord, against the STEPBible Greek text.</li>'
               '<li>A word with no link is a pointer for a person to read. Many alignments are partly machine made.</li>'
               '<li>Doctrinal error: no machine score exists. People answer a list of creed and cross checks, and no person has yet.</li>'
               '<li><a href="../../sources/">Sources and licences</a></li></ul>')
    return '\n  '.join(out) + '\n\n  '


def apply(page_html, results_dir=RESULTS):
    """The page with the section added; unchanged while SHOW_BENCH_RESULTS is False."""
    if not SHOW_BENCH_RESULTS:
        return page_html
    sec = section(results_dir)
    assert page_html.count(ANCHOR) == 1, 'benchmark page has no single "Who decides" heading to put the numbers before'
    for old, new in REWORD:
        assert old in page_html, old[:50]
        page_html = page_html.replace(old, new)
    return page_html.replace(ANCHOR, sec + ANCHOR)


def ja_strings():
    """Japanese strings for the section, merged into i18n/ja.json by the build only while the switch is on."""
    return dict(JA) if SHOW_BENCH_RESULTS else {}
