"""Two pages for people who grew up with a speech: one to mark a draft line by line, one to say everyday sentences their own way.

  python3 -I mts/family_pages.py sheet mts/pilot/runs/Jhn.3.16-21.ja-nagoya     # SHEET.html in the run folder
  python3 -I mts/family_pages.py read copied.txt answers.json                    # what came back from the second page
  python3 -I mts/family_pages.py sentences ja-nagoya out.html                   # the 30 sentences and 24 words of dialects/family-sentences.ja.json

The pages are made for a phone and for reading aloud. They send nothing and record nothing themselves: a recording is made with the phone's own recorder and
its name is written beside the line, so voices stay with the family. What people type is kept in that browser only, and a button copies it as text that
bench/text/engine/dialect.py (the sheet) and `read` here (the sentences) understand. People give a code and not their name, and no tool fills it in. Standard library only.
"""
import argparse, html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline as pl  # noqa: E402
import review  # noqa: E402

LABEL_JA = '機械の下書きです。人はまだ確かめていません。聖書本文ではありません。'
MARKS = ('言う', '言うけど少し変', '言わない', '笑ってしまう')  # the same words as ANSWERS in bench/text/engine/dialect.py
PLACE = {'ja-nagoya': '名古屋', 'ja-mikawa-west': '西三河', 'ja-osaka': '大阪'}
E = html.escape

CSS = ''':root{--bg:#f6f7f5;--paper:#fff;--fg:#20261f;--soft:#5b6558;--line:#c9d0c5;--accent:#2f5d46;--accent-fg:#fff;--warn-bg:#fbeede;--warn:#7a3c06}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#161a16;--paper:#1f241f;--fg:#e8ece6;--soft:#a7b1a3;--line:#3d463b;--accent:#8fc7a6;--accent-fg:#10231a;--warn-bg:#3a2810;--warn:#f3c893;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#161a16;--paper:#1f241f;--fg:#e8ece6;--soft:#a7b1a3;--line:#3d463b;--accent:#8fc7a6;--accent-fg:#10231a;--warn-bg:#3a2810;--warn:#f3c893;color-scheme:dark}
body{font:1rem/1.75 "Hiragino Sans","Noto Sans JP",system-ui,sans-serif;background:var(--bg);color:var(--fg);margin:0}
main{max-width:42rem;margin:0 auto;padding-block:1.2rem 4rem;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:1.1rem}
h1{font-size:1.45rem;line-height:1.4;margin:0;text-wrap:balance}h2{font-size:1.1rem;margin:1rem 0 0}p{margin:0}.soft{color:var(--soft);font-size:.9rem}
.label{background:var(--warn-bg);color:var(--warn);padding:.6rem .8rem;font-weight:600}
fieldset{border:1px solid var(--line);background:var(--paper);margin:0;padding:.7rem .9rem .9rem;display:grid;gap:.55rem;min-width:0}legend{color:var(--soft);font-size:.85rem;padding:0 .3rem}
.t{font-size:1.2rem;line-height:1.9}.marks{display:flex;flex-wrap:wrap;gap:.4rem}.marks label{border:1px solid var(--line);padding:.4rem .7rem;cursor:pointer}
.marks label:has(input:checked){background:var(--accent);color:var(--accent-fg);border-color:var(--accent)}input[type=radio]{accent-color:var(--accent)}
textarea,input[type=text]{font:inherit;width:100%;box-sizing:border-box;background:var(--bg);color:var(--fg);border:1px solid var(--line);padding:.45rem .6rem}textarea{min-height:3rem}
button{font:inherit;font-weight:600;background:var(--accent);color:var(--accent-fg);border:0;padding:.7rem 1.1rem;cursor:pointer;justify-self:start}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}details>summary{cursor:pointer;font-weight:600}details[open]{display:grid;gap:1rem}ol{margin:0;padding-left:1.3rem}
@media print{body{font-size:11px;line-height:1.5;background:#fff}main{gap:.4rem;padding:0}button,.screen{display:none}fieldset{break-inside:avoid;padding:.3rem .5rem;gap:.2rem}.t{font-size:13px}textarea{min-height:1.5rem}}'''

SCRIPT = '''<script>(function(){var key=document.title,store=key+' '+(document.querySelector('main').dataset.version||''),fs=[].slice.call(document.querySelectorAll('[data-k]')),done=document.getElementById('done');
function val(e){return e.type==='radio'?(e.checked?e.value:''):e.value.trim()}
function save(){try{var o={};fs.forEach(function(e){if(val(e))o[e.id]=val(e)});localStorage.setItem(store,JSON.stringify(o))}catch(x){}}
try{var o=JSON.parse(localStorage.getItem(store)||'{}');fs.forEach(function(e){if(e.type==='radio')e.checked=(o[e.id]===e.value);else if(o[e.id])e.value=o[e.id]})}catch(x){}
document.addEventListener('input',save);
document.getElementById('copy').onclick=function(){var out=[key],by={},order=[];fs.forEach(function(e){var k=e.dataset.k,p=e.dataset.p||'c';if(!by[k]){by[k]={};order.push(k)}if(val(e))by[k][p]=val(e).replace(/\\s+/g,' ')});
order.forEach(function(k){var b=by[k];if(b.m||b.c)out.push(k+' : '+(b.m||'')+(b.c?' / '+b.c:''));if(b.r)out.push(k+' 録音 : '+b.r)});
out.push('呼び名と日付: '+document.getElementById('who').value.trim());var s=out.join('\\n'),a=document.getElementById('copied');a.value=s;a.hidden=false;
function shown(t){done.textContent=t}if(navigator.clipboard)navigator.clipboard.writeText(s).then(function(){shown('コピーしました。このまま家族のチャットなどに貼れます。')},function(){a.select();shown('下の文を選んでコピーしてください。')});else{a.select();shown('下の文を選んでコピーしてください。')}}})();</script>'''


def line_key(verse):
    """The verse and a short hash of its wording, so that an answer stays with the words the speaker had in front of them."""
    return '%s#%s' % (verse['ref'], review.draft_sha(verse)[:8])


def page(title, body, version=''):
    """A whole document, so that the file opens by itself. tools that publish it take the part inside <body> with the <title> and <style>."""
    return ('<!doctype html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            '<title>%s</title>\n<style>%s</style></head>\n<body><main lang="ja" data-version="%s">\n%s\n</main>%s</body></html>\n' % (E(title), CSS, E(version), '\n'.join(body), SCRIPT))


def end_block(place):
    return ['<h2>最後に</h2>', '<fieldset><legend>呼び名と日付（ご自分で書いてください。本名でなくてかまいません）</legend><input type="text" id="who" data-k="who" data-p="x" placeholder="例：%s1 2026-12-06"></fieldset>' % E(place),
            '<button type="button" id="copy">答えをコピーする</button><p id="done" role="status" class="soft"></p><textarea id="copied" aria-label="コピーする答え" hidden rows="8"></textarea>',
            '<p class="soft">書いたことは、この端末の中にだけ残ります。このページはどこにも送りません。コピーした答えを家族の外に渡すかどうかは、ご自分で決めてください。</p>']


def answer(key, placeholder, rec=True, comment_id=None):
    i = comment_id or key.replace('.', '-')
    out = '<textarea id="c-%s" data-k="%s" aria-label="%s" placeholder="%s"></textarea>' % (i, E(key), E(placeholder), E(placeholder))
    if rec:
        out += '<input type="text" id="r-%s" data-k="%s" data-p="r" aria-label="録音の名前" placeholder="録音したら、その名前（例：録音 3）">' % (i, E(key))
    return out


# Wordings the drafts use on a model's recommendation that no person has confirmed (preface Q6, Q12, Q13). Asked whenever they stand in the text.
OPEN_WORDS = (('W1', '神さまにあって', '「神さまにあって」は教会で使う言い方で、まだ決まっていません。家の言葉なら、どう言いますか。年上の人はどう言うでしょうか。'),
              ('W2', '［', '［　］の中の「そのひとり子」「神さまの子」「人の子」は、だれのことか分かるように足した言葉で、まだ決まっていません。ほかに言い方がありますか。'),
              ('W4', '悪だった', '「行いが悪だった」と、声に出して言えますか。行儀が悪いのではなく、本当に悪いことだ、と聞こえますか。'),
              ('W3', '愛した', '「愛した」は、家で声に出して言えますか。言わないなら、同じ重さで何と言いますか。'))


def questions_of(run):
    """The open questions about the draft as it stands: those a person has decided are left out, and the others quote the wording of today."""
    edits = (pl.person_edits(run) or {'edits': []})['edits']
    out = []
    for d in pl.output(run, 'editor')['disagreements']:
        if d['id'] not in pl.settled_disagreements(run):
            q = d['question_for_a_person']
            for e in edits:
                q = q.replace(e['before'], e['after'])
            out.append({'id': d['id'], 'ref': d['ref'], 'question': q})
    return out


def marking_sheet(run, questions, first=()):
    """questions: [{'id', 'ref', 'question'}]. Those in `first` stand open after the wordings nobody has confirmed; the others wait behind one tap."""
    man = pl.load(os.path.join(run, 'run.json'))
    if man.get('planted_errors'):
        raise ValueError('errors were planted in this run on purpose: it gets no sheet')
    place = PLACE.get(man['profile'], man['profile'])
    verses = pl.current_verses(run)
    b = ['<h1>%sの言葉で、声に出して読む</h1>' % place, '<p class="label">%s</p>' % LABEL_JA,
         '<p>ヨハネの福音書%s章%s節から%s節です。一行ずつ<b>声に出して</b>読み、家でそう言うかどうかで選んでください。正しい意味かどうかは、別の人が確かめます。</p>'
         % (verses[0]['ref'].split('.')[1], verses[0]['ref'].split('.')[2], verses[-1]['ref'].split('.')[2]),
         '<p class="soft">［　］の中は、ギリシャ語にはなく、だれのことか分かるように足した言葉です。</p>' if any(v['added'] for v in verses) else '',
         '<p class="soft screen">録音するときは、スマホの録音アプリで。初めに節の番号を言ってください。録音は送られません。ご家族の手もとに残ります。</p>']
    for v in verses:
        i = v['ref'].replace('.', '-')
        marks = ''.join('<label><input type="radio" id="m-%s-%d" name="m-%s" data-k="%s" data-p="m" value="%s"> %s</label>' % (i, n, i, E(line_key(v)), m, m) for n, m in enumerate(MARKS))
        b.append('<fieldset><legend>%s</legend><p class="t">%s</p><div class="marks">%s</div>%s</fieldset>'
                 % (E(v['ref'].split('.')[-1] + '節'), E(v['text']), marks, answer(line_key(v), '自分ならどう言うか、気になる言葉', comment_id=i)))
    b.append('<p class="soft">語り手の言葉まで全部この土地の言葉にするか、語り手は標準語のままにするかは、物語の箇所で別に聞きます。この箇所には、語り手の文と話す言葉の両方がそろっていないので、ここでは比べられません。</p>')
    words = [{'id': i, 'ref': next(v['ref'] for v in verses if w in v['text']), 'question': q} for i, w, q in OPEN_WORDS if any(w in v['text'] for v in verses)]
    top = [q for i in first for q in questions if q['id'] == i] + words
    rest = [q for q in questions if q['id'] not in first]
    block = lambda q: '<fieldset><legend>%s（%s節）</legend><p>%s</p>%s</fieldset>' % (E(q['id']), E(q['ref'].split('.')[-1]), E(q['question']), answer(q['id'], '答え', rec=False))
    if top:
        b.append('<h2>先に聞きたい%dつ</h2>' % len(top))
        b += [block(q) for q in top]
    if rest:
        b.append('<details><summary>時間があれば、あと%dつ</summary>%s</details>' % (len(rest), ''.join(block(q) for q in rest)))
    b.append('<fieldset><legend>全体</legend><p>聞いた人に、どんな話だったか自分の言葉で言ってもらってください。</p>%s</fieldset>' % answer('全体', '聞いた人の言葉のまま'))
    return page('%sの言葉で読む ヨハネ3章' % place, b + end_block(place), version=' '.join(line_key(v) for v in verses))


def sentence_page(dialect):
    d, place = pl.load(os.path.join(HERE, 'dialects', 'family-sentences.ja.json')), PLACE[dialect]
    b = ['<h1>家ではどう言いますか（%s）</h1>' % place,
         '<p>ふだんの文が%d、言葉が%dあります。家族にふつうに話すときの言い方を、そのまま書くか、録音してください。きれいに直さないでください。「同じ」「言わない」も大事な答えです。</p>' % (len(d['sentences']), len(d['words'])),
         '<ol><li>一人ずつ、相談しないで答える。</li><li>二通りあれば、両方書く。</li><li>録音するなら、初めに番号を言う。</li></ol>',
         '<p class="soft">答えと録音は、ご家族のものです。公開してよいかは、あとで一人ずつ聞きます。公開するときも、名前は出しません。</p>', '<h2>文</h2>']
    for s in d['sentences']:
        b.append('<fieldset><legend>%s　%s</legend><p class="t">%s</p>%s</fieldset>' % (s['id'][1:].lstrip('0'), E(s['about']), E(s['standard']), answer(s['id'], '家での言い方')))
    b.append('<h2>言葉</h2>')
    for w in d['words']:
        b.append('<fieldset><legend>言葉 %s</legend><p class="t">%s</p>%s</fieldset>' % (w['id'][1:].lstrip('0'), E(w['standard']), answer(w['id'], '家での言い方', rec=False)))
    b.append('<fieldset><legend>答えた人のこと（名前のほかに）</legend>%s</fieldset>' % answer('育った町と年代', '例：名古屋市中村区、60代', rec=False, comment_id='town'))
    return page('家ではどう言いますか %s' % place, b + end_block(place))


def read_sentences(text):
    """What the sentence page copied -> {'code', 'date', 'town', 'answers': {id: {'answer', 'recording'}}, 'not_read': [lines]}. Nothing is dropped silently."""
    known = {x['id'] for k in ('sentences', 'words') for x in pl.load(os.path.join(HERE, 'dialects', 'family-sentences.ja.json'))[k]}
    out = {'code': '', 'date': '', 'town': '', 'answers': {}, 'not_read': []}
    for n, line in enumerate(text.splitlines()):
        key, sep, rest = line.partition(':')
        if n == 0 and not sep:  # the title of the page; pasted text can also begin with an answer
            continue
        key, rest = key.strip(), rest.strip().lstrip('/').strip()
        if key == '呼び名と日付':
            out['code'], _, out['date'] = re.sub(r'\s+', ' ', rest).rpartition(' ')
        elif key == '育った町と年代':
            out['town'] = rest
        elif key in known:
            out['answers'].setdefault(key, {})['answer'] = rest
        elif key.endswith(' 録音') and key[:-3] in known:
            out['answers'].setdefault(key[:-3], {})['recording'] = rest
        elif line.strip():
            out['not_read'].append(line)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('sheet'); p.add_argument('run'); p.add_argument('--out')
    p = sub.add_parser('sentences'); p.add_argument('dialect', choices=sorted(PLACE)); p.add_argument('out')
    p = sub.add_parser('read'); p.add_argument('copied', help='text file with what the sentence page copied'); p.add_argument('out', help='JSON file; keep it outside git until the family agrees')
    a = ap.parse_args(argv)
    if a.cmd == 'read':
        with open(a.copied, encoding='utf-8') as f:
            data = read_sentences(f.read())
        pl.dump(data, a.out)
        print('%d answers -> %s; lines not read: %s' % (len(data['answers']), a.out, data['not_read'] or 'none'))
        return
    if a.cmd == 'sheet':
        import run_report
        text, out = marking_sheet(a.run, questions_of(a.run), run_report.first_questions(a.run)), a.out or os.path.join(a.run, 'SHEET.html')
    else:
        text, out = sentence_page(a.dialect), a.out
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    print(out)


if __name__ == '__main__':
    main()
