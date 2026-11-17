/* Study workspace, the panels: one Bible panel per text, the Greek interlinear, the parallel view, Word Study,
 * Notes, and Sources. Each registers itself with WS.panel(); the core loads the texts a panel names.
 */
(function () {
  'use strict';
  var WS = window.WS, esc = WS.esc, state = WS.state, T = WS.T;
  function t(k) { return WS.t(k); }

  Object.assign(T, {
    greek: { en: 'Greek interlinear', ja: 'ギリシア語 逐語' },
    parallel: { en: 'Japanese and English', ja: '日英対照' }, word: { en: 'Word Study', ja: '語の研究' },
    sources: { en: 'Sources and licences', ja: '出典とライセンス' },
    pickWord: { en: 'Click a Greek word to study it.', ja: 'ギリシア語の語をクリックしてください。' },
    inNT: { en: 'in the New Testament', ja: '新約全体' },
    naCount: { en: 'NA28 as tagged by TAGNT', ja: 'TAGNT による NA28 の数' },
    thisForm: { en: 'This form', ja: 'この語形' }, forms: { en: 'Forms', ja: '語形' },
    byBook: { en: 'By book', ja: '書ごとの出現数' },
    occ: { en: 'Where it occurs in', ja: '出現箇所：' },
    rend: { en: 'How the Kougo-yaku renders it', ja: '口語訳での訳語' },
    rendOff: {
      en: 'Hidden. The Japanese renderings come from a machine alignment that no person has checked. Switch on "Unverified alignment" to see the draft.',
      ja: '非表示です。訳語は人が確認していない機械アラインメントによるものです。「未検証アラインメント」をオンにすると下書きを表示します。'
    },
    draftTag: { en: 'DRAFT, unverified', ja: '下書き・未検証' },
    linkedN: { en: 'links shown', ja: '表示リンク' }, heldN: { en: 'shown unlinked', ja: '未リンク表示' },
    noRend: { en: 'No rendering is shown for this word.', ja: 'この語の訳語は表示しません。' },
    export: { en: 'Export notes', ja: 'ノートを書き出す' },
    notesHint: { en: 'Saved in this browser only. No account.', ja: 'このブラウザにのみ保存されます。アカウント不要。' }
  });

  function verseNumbers() { var out = []; for (var v = 1; v <= WS.lastVerse(); v++) out.push(v); return out; }
  function heading(extra) { return '<h2>' + esc((extra ? extra + ' · ' : '') + WS.bookName() + ' ' + state.ch) + '</h2>'; }

  /* ---------- Bible panel: any one text ---------- */
  function bible(el, params) {
    var id = params.text;
    return {
      texts: function () { return [id]; },
      render: function () {
        var info = WS.textInfo(id);
        el.innerHTML = heading(WS.textName(id)) + verseNumbers().map(function (v) {
          var html = WS.verseHTML(id, v);
          if (!html) return '';
          return '<p class="vs ' + WS.textClass(id) + '" lang="' + info.lang + '" data-verse="' + v + '"><span class="vn">' + v + '</span>' + html + '</p>';
        }).join('');
      }
    };
  }

  /* ---------- Greek interlinear ---------- */
  function greek(el) {
    return {
      texts: function () { return ['grc']; },
      render: function () {
        el.innerHTML = heading('SBLGNT') + verseNumbers().map(function (v) {
          var gv = WS.verse('grc', v);
          if (!gv) {
            var p = WS.pointer('grc', v);
            return p ? '<div class="il" data-verse="' + v + '"><span class="vn">' + v + '</span><span class="vp">' + esc(t('seeVerse') + ' ' + p) + '</span></div>' : '';
          }
          return '<div class="il" data-verse="' + v + '"><span class="vn">' + v + '</span>' + WS.notSbl(gv) + gv.w.map(function (w) {
            if (!w.i) return '<span class="iw"><span class="s" lang="grc">' + esc(w.t) + '</span></span>';
            var l = state.align && !w.x ? WS.linkFor(v, w.i) : null;
            return '<button class="iw" data-v="' + v + '" data-i="' + w.i + '" data-s="' + esc(w.s) + '" data-g="' + v + ':' + w.i + '">' +
              '<span class="s" lang="grc">' + esc(w.t) + '</span><span class="g">' + esc(w.g) + '</span>' +
              '<span class="m">' + esc(w.s) + ' ' + esc(w.m) + '</span>' +
              (!state.align ? '' : !l ? '<span class="j">&nbsp;</span>' :
                l.u ? '<span class="j un" title="' + esc(WS.stateText(l)) + '">' + (state.lang === 'en' ? 'unlinked' : '未リンク') + '</span>' :
                  '<span class="j st-' + l.st + '" lang="ja" title="' + esc(WS.stateText(l)) + '">' + esc(l.ja) + '</span>') + '</button>';
          }).join('') + '</div>';
        }).join('');
      }
    };
  }

  /* ---------- parallel: the texts side by side, one row a verse ---------- */
  function parallel(el) {
    function cols() { return state.lang === 'en' ? ['grc', 'bsb'] : state.lang === 'ja' ? ['kougo', 'grc'] : ['kougo', 'grc', 'bsb']; }
    return {
      texts: cols,
      render: function () {
        var c = cols();
        var html = '<div class="par" style="grid-template-columns:repeat(' + c.length + ',1fr)">' +
          c.map(function (id) { return '<div class="hd">' + esc(WS.textName(id)) + '</div>'; }).join('');
        verseNumbers().forEach(function (v) {
          c.forEach(function (id) {
            html += '<div class="' + WS.textClass(id) + '" lang="' + WS.textInfo(id).lang + '" data-verse="' + v + '"><span class="vn">' + v + '</span>' +
              (WS.verseHTML(id, v) || '<span class="vp">' + esc(t('noVerse')) + '</span>') + '</div>';
          });
        });
        el.innerHTML = heading() + html + '</div>';
      }
    };
  }

  /* ---------- Word Study ---------- */
  function formText(code) {
    var f = WS.morph[code] || {};
    return ['pos', 'tense', 'voice', 'mood', 'person', 'case', 'number', 'gender'].map(function (k) { return f[k]; }).filter(Boolean).join(', ');
  }
  function word(el) {
    el.classList.add('ws');
    var shownBook = null, bookRefs = null;
    function occBook() { return shownBook || state.book; }
    el.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-go]');
      if (b) { var p = b.dataset.go.split(':'); WS.go(occBook(), +p[0], +p[1]); return; }
      var k = ev.target.closest('[data-book]');
      if (k) { shownBook = k.dataset.book; WS.emit('word', null); return; }
      if (ev.target.closest('[data-flag-on]')) WS.setAlign(true);
    });
    WS.on(function (kind) { if (kind === 'chapter') shownBook = null; });
    return {
      onWord: true,
      texts: function () { return state.word ? ['grc'] : []; },
      ready: function () {
        var e = state.strong && WS.lex[state.strong];
        if (!e) { bookRefs = null; return Promise.resolve(); }
        if (!e.bk[occBook()]) shownBook = Object.keys(e.bk).sort(function (a, b) { return WS.manifest.order.indexOf(a) - WS.manifest.order.indexOf(b); })[0];
        var book = occBook();
        return WS.refs(book).then(function (r) { bookRefs = { book: book, list: r[state.strong] || [] }; });
      },
      render: function () {
        var s = state.strong, e = s && WS.lex[s];
        if (!e) { el.innerHTML = '<p>' + esc(t('pickWord')) + '</p>'; return; }
        var list = bookRefs && bookRefs.book === occBook() ? bookRefs.list : [], seen = {}, order = [];
        list.forEach(function (r) { if (!seen[r]) { seen[r] = 0; order.push(r); } seen[r]++; });
        var cur = null;
        if (state.word) {
          var p = state.word.split(':'), gv = WS.verse('grc', +p[0]);
          cur = gv && gv.w.filter(function (w) { return w.i === +p[1]; })[0];
        }
        var html = '<h2 lang="grc">' + esc(e.l) + '</h2><div class="meta">' + esc(s) + ' · ' + esc(e.g) + ' · ' + e.n + ' ' + esc(t('inNT')) +
          (e.na !== e.n ? ' (' + esc(t('naCount')) + ': ' + e.na + ')' : '') + '</div>';
        if (cur) {
          var l = state.align && !cur.x ? WS.linkFor(+state.word.split(':')[0], cur.i) : null;
          html += '<section><h3>' + esc(t('thisForm')) + '</h3><span class="t-gr" lang="grc">' + esc(cur.t) + '</span> · ' + esc(cur.g) + ' · <code>' + esc(cur.m) + '</code> ' + esc(formText(cur.m)) +
            (l ? '<div class="here">' + (l.u ? '' : '<span class="t-ja jl st-' + l.st + '" lang="ja">' + esc(l.ja) + '</span> ') + '<span class="state">' + esc(WS.stateText(l)) + '</span></div>' : '') + '</section>';
        }
        html += '<section><h3>' + esc(t('rend')) + '</h3>';
        var all = WS.lexAlign(), la = state.align && all && all[s];
        if (!state.align) html += '<p>' + esc(t('rendOff')) + '</p><button class="btn" data-flag-on="1">' + esc(t('flag')) + '</button>';
        else if (!la || !la.r.length) html += '<div class="draft"><span class="tag">' + esc(t('draftTag')) + '</span> · ' + esc(t('noRend')) + (la && la.held ? ' ' + esc(t('heldN')) + ' ' + la.held : '') + '</div>';
        else {
          var max = la.r.length ? la.r[0].n : 1;
          html += '<div class="draft"><span class="tag">' + esc(t('draftTag')) + '</span> · ' + esc(t('linkedN')) + ' ' + la.linked + (la.held ? ' · ' + esc(t('heldN')) + ' ' + la.held : '') +
            '<div class="rend">' + la.r.map(function (r) {
              return '<span class="ja" lang="ja">' + esc(r.ja) + '</span><span class="n">' + r.n + '</span><span class="bar" style="width:' + Math.max(2, Math.round(100 * r.n / max)) + '%" title="' + esc(r.refs.join(', ')) + '"></span>';
            }).join('') + '</div></div>';
        }
        html += '</section><section><h3>' + esc(t('byBook')) + '</h3><div class="chips books">' + WS.manifest.order.filter(function (b) { return e.bk[b]; }).map(function (b) {
          return '<button data-book="' + b + '"' + (b === occBook() ? ' aria-pressed="true"' : ' aria-pressed="false"') + '>' + esc(WS.bookName(b, true)) + ' <b>' + e.bk[b] + '</b></button>';
        }).join('') + '</div></section>';
        html += '<section><h3>' + esc(t('occ') + ' ' + WS.bookName(occBook(), true)) + ' (' + list.length + ')</h3><div class="chips">' + order.map(function (r) {
          return '<button data-go="' + r + '">' + r + (seen[r] > 1 ? ' ×' + seen[r] : '') + '</button>';
        }).join('') + '</div></section>';
        html += '<section><h3>' + esc(t('forms')) + ' (' + e.f.length + ')</h3><div class="chips">' + e.f.map(function (code) { return '<span class="chip" title="' + esc(formText(code)) + '">' + esc(code) + '</span>'; }).join('') + '</div></section>';
        el.innerHTML = html;
      }
    };
  }

  /* ---------- Notes: plain text in this browser, one note a chapter, exportable ---------- */
  function notes(el) {
    el.classList.add('notes');
    var key = function () { return 'ws.notes.' + state.book + '.' + state.ch; };
    el.addEventListener('input', function (ev) { if (ev.target.tagName === 'TEXTAREA') WS.store.set(key(), ev.target.value); });
    el.addEventListener('click', function (ev) {
      if (!ev.target.closest('[data-export]')) return;
      var out = [];
      WS.manifest.order.forEach(function (code) {
        var b = WS.manifest.books[code];
        for (var c = 1; c <= b.chapters; c++) {
          var n = WS.store.get('ws.notes.' + code + '.' + c, '');
          if (n) out.push('# ' + b.en + ' ' + c + '\n\n' + n);
        }
      });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([out.join('\n\n')], { type: 'text/plain' }));
      a.download = 'study-notes.txt'; a.click();
    });
    return {
      render: function () {
        el.innerHTML = heading(t('notes')) + '<textarea aria-label="' + esc(t('notes')) + '"></textarea>' +
          '<p class="small">' + esc(t('notesHint')) + '</p><button class="btn" data-export="1">' + esc(t('export')) + '</button>';
        el.querySelector('textarea').value = WS.store.get(key(), '');
      }
    };
  }

  /* ---------- Sources and licences, straight from the manifest ---------- */
  function sources(el) {
    return {
      render: function () {
        el.innerHTML = '<h2>' + esc(t('sources')) + '</h2><table class="src"><thead><tr><th>Source</th><th>Used for</th><th>Licence</th><th>Credit</th></tr></thead><tbody>' +
          WS.manifest.sources.map(function (s) {
            return '<tr class="' + (s.unverified ? 'unv' : '') + '"><td>' + (s.url ? '<a href="' + esc(s.url) + '" rel="noopener" target="_blank">' + esc(s.name) + '</a>' : esc(s.name)) +
              '</td><td>' + esc(s.used) + '</td><td>' + (s.license_url ? '<a href="' + esc(s.license_url) + '" rel="noopener" target="_blank">' + esc(s.license) + '</a>' : esc(s.license)) +
              '</td><td>' + esc(s.credit) + (s.changes ? '<br>Changes: ' + esc(s.changes) : '') + '</td></tr>';
          }).join('') + '</tbody></table>';
      }
    };
  }

  WS.panel({ id: 'kougo', component: 'bible', params: { text: 'kougo' }, text: 'kougo', group: 'texts', build: bible });
  WS.panel({ id: 'bsb', component: 'bible', params: { text: 'bsb' }, text: 'bsb', group: 'texts' });
  WS.panel({ id: 'sblgnt', component: 'bible', params: { text: 'grc' }, text: 'grc', group: 'original' });
  WS.panel({ id: 'greek', component: 'greek', title: 'greek', group: 'original', build: greek });
  WS.panel({ id: 'parallel', component: 'parallel', title: 'parallel', group: 'study', build: parallel });
  WS.panel({ id: 'word', component: 'word', title: 'word', group: 'study', build: word });
  WS.panel({ id: 'notes', component: 'notes', title: 'notes', build: notes });
  WS.panel({ id: 'sources', component: 'sources', title: 'sources', group: 'about', build: sources });
})();
