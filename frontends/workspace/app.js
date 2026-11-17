/* Study workspace: tiles of tabs (dockview-core), a left rail, one command box, Japanese and English side by side.
 * Every panel reads the same data layer (data/, built by scripts/build_workspace.py) and follows one link set:
 * the shared `state` below. The Kougo-yaku alignment is a machine draft that no person has checked, so its
 * files are fetched only after the reader switches the "unverified alignment" flag on. The flag is off on
 * every page load and is never saved.
 */
(function () {
  'use strict';
  var DV = window['dockview-core'];
  var $ = function (id) { return document.getElementById(id); };

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* private window */ } }
  };

  var narrowQ = window.matchMedia('(max-width: 900px)');
  function narrow() { return narrowQ.matches; }

  /* ---------- text ---------- */
  var T = {
    cmd: { en: 'John 1:14, ヨハネ 1:14, G3056, or a word', ja: 'ヨハネ 1:14、John 1:14、G3056、または語' },
    layout: { en: 'Layout', ja: 'レイアウト' },
    flag: { en: 'Unverified alignment', ja: '未検証アラインメント' },
    banner: {
      en: 'Draft: an unverified machine alignment of the Kougo-yaku to the Greek is showing. No person has checked it. Do not quote or share it.',
      ja: '下書き：口語訳とギリシア語の機械アラインメント（未検証）を表示中です。人による確認はまだです。引用や共有はしないでください。'
    },
    library: { en: 'Library', ja: 'ライブラリ' }, guides: { en: 'Guides', ja: 'ガイド' },
    notes: { en: 'Notes', ja: 'ノート' }, layouts: { en: 'Layouts', ja: 'レイアウト' },
    guidesSoon: { en: 'Not built yet.', ja: '未実装です。' },
    kougo: { en: 'Kougo-yaku (1954)', ja: '口語訳（1954）' }, bsb: { en: 'BSB (English)', ja: 'BSB（英語）' },
    sblgnt: { en: 'SBLGNT text', ja: 'SBLGNT 本文' }, greek: { en: 'Greek interlinear', ja: 'ギリシア語 逐語' },
    parallel: { en: 'Japanese and English', ja: '日英対照' }, word: { en: 'Word Study', ja: '語の研究' },
    sources: { en: 'Sources and licences', ja: '出典とライセンス' },
    L_passage: { en: 'Passage study', ja: '聖書箇所の研究' }, L_word: { en: 'Word study', ja: '語の研究' },
    L_nichiei: { en: 'Japanese and English', ja: '日英対照' }, reset: { en: 'Reset this layout', ja: 'このレイアウトを初期化' },
    pickWord: { en: 'Click a Greek word to study it.', ja: 'ギリシア語の語をクリックしてください。' },
    inNT: { en: 'in the New Testament', ja: '新約全体' }, inBook: { en: 'in John', ja: 'ヨハネ' },
    thisForm: { en: 'This form', ja: 'この語形' }, forms: { en: 'Forms in John', ja: 'ヨハネでの語形' },
    occ: { en: 'Where it occurs in John', ja: 'ヨハネでの出現箇所' },
    rend: { en: 'How the Kougo-yaku renders it', ja: '口語訳での訳語' },
    rendOff: {
      en: 'Hidden. The Japanese renderings come from a machine alignment that no person has checked. Switch on "Unverified alignment" to see the draft.',
      ja: '非表示です。訳語は人が確認していない機械アラインメントによるものです。「未検証アラインメント」をオンにすると下書きを表示します。'
    },
    draftTag: { en: 'DRAFT, unverified', ja: '下書き・未検証' },
    export: { en: 'Export notes', ja: 'ノートを書き出す' },
    notesHint: { en: 'Saved in this browser only. No account.', ja: 'このブラウザにのみ保存されます。アカウント不要。' },
    onlyJohn: { en: 'Only John is built in this first increment.', ja: 'この段階ではヨハネによる福音書のみです。' },
    notFound: { en: 'Nothing found for', ja: '見つかりません：' },
    found: { en: 'matches; showing', ja: '件。表示中：' }
  };
  function t(key) {
    var e = T[key];
    if (state.lang === 'en') return e.en;
    if (state.lang === 'ja') return e.ja;
    return e.ja + ' · ' + e.en;
  }

  /* ---------- shared state (link set A) ---------- */
  var state = { book: 'Jhn', ch: 1, v: 1, strong: null, word: null, lang: store.get('ws.lang', 'both'), align: false };
  var subs = [];
  function on(fn) { subs.push(fn); return function () { subs.splice(subs.indexOf(fn), 1); }; }
  function emit(kind, origin) { subs.slice().forEach(function (fn) { fn(kind, origin); }); }

  /* ---------- data layer ---------- */
  var manifest = null, lex = {}, lexAlign = null, chapters = {}, aligns = {};
  function getJSON(path) { return fetch('data/' + path).then(function (r) { if (!r.ok) throw new Error(path + ' ' + r.status); return r.json(); }); }
  function loadChapter() {
    var key = state.book + '/' + state.ch;
    var jobs = [];
    if (!chapters[key]) jobs.push(getJSON(key + '.json').then(function (d) { chapters[key] = d; }));
    if (state.align && !aligns[key]) jobs.push(getJSON(key + '.align.json').then(function (d) { aligns[key] = d.verses; }));
    if (state.align && !lexAlign) jobs.push(getJSON('lex.align.json').then(function (d) { lexAlign = d.strongs; }));
    return Promise.all(jobs);
  }
  function chapter() { return chapters[state.book + '/' + state.ch]; }
  function links(v) { return state.align ? ((aligns[state.book + '/' + state.ch] || {})[v] || []) : []; }
  function plainJa(verse) { return verse.ja.map(function (s) { return s[0]; }).join(''); }
  function jaFor(verse, i) {
    var ls = links(verse.v), text = plainJa(verse);
    for (var k = 0; k < ls.length; k++) if (ls[k].g.indexOf(i) >= 0) return ls[k].sp.map(function (p) { return text.slice(p[0], p[1]); }).join('…');
    return '';
  }

  /* ---------- helpers ---------- */
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function bookName() { var b = manifest.books[state.book]; return state.lang === 'en' ? b.en : state.lang === 'ja' ? b.ja : b.ja + ' / ' + b.en; }
  function say(msg) { $('status').textContent = msg || ''; }

  function go(ch, v, origin) {
    var changed = ch !== state.ch;
    state.ch = ch; state.v = v || 1;
    if (changed) { state.word = null; }
    return loadChapter().then(function () { emit(changed ? 'chapter' : 'verse', origin); syncChrome(); });
  }
  function selectVerse(v, origin) { if (state.v !== v) { state.v = v; emit('verse', origin); } }
  function selectWord(v, i, strong, origin) {
    state.v = v; state.word = i ? v + ':' + i : null; state.strong = strong;
    ensurePanel('word');
    emit('word', origin);
  }

  /* ---------- verse rendering shared by panels ---------- */
  function jaHTML(verse) {
    var ls = links(verse.v);
    if (!ls.length) {
      return verse.ja.map(function (s) { return s[1] ? '<ruby>' + esc(s[0]) + '<rt>' + esc(s[1]) + '</rt></ruby>' : esc(s[0]); }).join('');
    }
    var owner = [];
    ls.forEach(function (l, n) { l.sp.forEach(function (p) { for (var c = p[0]; c < p[1]; c++) owner[c] = n; }); });
    var at = 0, out = '';
    verse.ja.forEach(function (seg) {
      var text = seg[0], inner = '', start = 0;
      for (var c = 1; c <= text.length; c++) {
        if (c === text.length || owner[at + c] !== owner[at + start]) {
          var n = owner[at + start], piece = esc(text.slice(start, c));
          if (n === undefined) inner += piece;
          else {
            var l = ls[n];
            inner += '<span class="jl" data-v="' + verse.v + '" data-i="' + l.g[0] + '" data-s="' + esc(l.s[0]) + '" data-g="' +
              l.g.map(function (i) { return verse.v + ':' + i; }).join(' ') + '">' + piece + '</span>';
          }
          start = c;
        }
      }
      out += seg[1] ? '<ruby>' + inner + '<rt>' + esc(seg[1]) + '</rt></ruby>' : inner;
      at += text.length;
    });
    return out;
  }
  function grHTML(verse) {
    return verse.gr.map(function (w) {
      if (!w.i) return esc(w.t);
      return '<span class="gw" data-v="' + verse.v + '" data-i="' + w.i + '" data-s="' + esc(w.s) + '" data-g="' + verse.v + ':' + w.i + '">' + esc(w.t) + '</span>';
    }).join(' ');
  }
  function textHTML(verse, id) { return id === 'kougo' ? jaHTML(verse) : id === 'bsb' ? esc(verse.en) : grHTML(verse); }
  var CLS = { kougo: 't-ja', bsb: 't-en', sblgnt: 't-gr' };
  var LANG = { kougo: 'ja', bsb: 'en', sblgnt: 'grc' };

  function paint(root) {
    root.querySelectorAll('.hit,.same').forEach(function (n) { n.classList.remove('hit', 'same'); });
    if (state.strong) root.querySelectorAll('.gw[data-s="' + state.strong + '"],.iw[data-s="' + state.strong + '"]').forEach(function (n) { n.classList.add('same'); });
    if (state.word) root.querySelectorAll('[data-g~="' + state.word + '"]').forEach(function (n) { n.classList.add('hit'); });
    root.querySelectorAll('.cur').forEach(function (n) { n.classList.remove('cur'); });
    root.querySelectorAll('[data-verse="' + state.v + '"]').forEach(function (n) { n.classList.add('cur'); });
  }
  function reveal(root) {
    var n = root.querySelector('[data-verse="' + state.v + '"]');
    if (n && n.scrollIntoView) n.scrollIntoView({ block: 'nearest' });
  }
  function wireClicks(root, self) {
    root.addEventListener('click', function (ev) {
      var w = ev.target.closest('[data-i]');
      if (w) { selectWord(+w.dataset.v, +w.dataset.i, w.dataset.s, self); return; }
      var v = ev.target.closest('[data-verse]');
      if (v) selectVerse(+v.dataset.verse, self);
    });
  }

  /* ---------- panels ---------- */
  function makePanel(build) {
    return function () {
      var el = document.createElement('div');
      el.className = 'pane';
      el.tabIndex = 0;  /* a scrolling region must be reachable by keyboard */
      var self = {}, off = null;
      return {
        element: el,
        init: function (p) {
          var params = p.params || {};
          var api = build(el, params, self);
          wireClicks(el, self);
          api.render();
          off = on(function (kind, origin) {
            if (kind === 'chapter' || kind === 'lang' || kind === 'align' || (api.onWord && kind === 'word')) api.render();
            else paint(el);
            if (origin !== self && kind !== 'lang') reveal(el);
          });
        },
        dispose: function () { if (off) off(); }
      };
    };
  }

  var COMPONENTS = {
    bible: makePanel(function (el, params) {
      return {
        render: function () {
          var ch = chapter(); if (!ch) return;
          el.innerHTML = '<h2>' + esc(bookName() + ' ' + state.ch) + '</h2>' + ch.verses.map(function (v) {
            return '<p class="vs ' + CLS[params.text] + '" lang="' + LANG[params.text] + '" data-verse="' + v.v + '"><span class="vn">' + v.v + '</span>' + textHTML(v, params.text) + '</p>';
          }).join('');
          paint(el);
        }
      };
    }),
    greek: makePanel(function (el) {
      return {
        render: function () {
          var ch = chapter(); if (!ch) return;
          el.innerHTML = '<h2>SBLGNT · ' + esc(bookName() + ' ' + state.ch) + '</h2>' + ch.verses.map(function (v) {
            return '<div class="il" data-verse="' + v.v + '"><span class="vn">' + v.v + '</span>' + v.gr.map(function (w) {
              if (!w.i) return '<span class="iw"><span class="s" lang="grc">' + esc(w.t) + '</span></span>';
              var j = state.align ? jaFor(v, w.i) : '';
              return '<button class="iw" data-v="' + v.v + '" data-i="' + w.i + '" data-s="' + esc(w.s) + '" data-g="' + v.v + ':' + w.i + '">' +
                '<span class="s" lang="grc">' + esc(w.t) + '</span><span class="g">' + esc(w.g) + '</span>' +
                '<span class="m">' + esc(w.s) + ' ' + esc(w.m) + '</span>' +
                (state.align ? '<span class="j" lang="ja">' + (j ? esc(j) : '&nbsp;') + '</span>' : '') + '</button>';
            }).join('') + '</div>';
          }).join('');
          paint(el);
        }
      };
    }),
    parallel: makePanel(function (el) {
      return {
        render: function () {
          var ch = chapter(); if (!ch) return;
          var cols = state.lang === 'en' ? ['sblgnt', 'bsb'] : state.lang === 'ja' ? ['kougo', 'sblgnt'] : ['kougo', 'sblgnt', 'bsb'];
          var html = '<div class="par" style="grid-template-columns:repeat(' + cols.length + ',1fr)">' +
            cols.map(function (c) { return '<div class="hd">' + esc(t(c)) + '</div>'; }).join('');
          ch.verses.forEach(function (v) {
            cols.forEach(function (c) {
              html += '<div class="' + CLS[c] + '" lang="' + LANG[c] + '" data-verse="' + v.v + '"><span class="vn">' + v.v + '</span>' + textHTML(v, c) + '</div>';
            });
          });
          el.innerHTML = html + '</div>';
          paint(el);
        }
      };
    }),
    word: makePanel(function (el) {
      el.classList.add('ws');
      el.addEventListener('click', function (ev) {
        var b = ev.target.closest('[data-go]');
        if (b) { var p = b.dataset.go.split(':'); go(+p[0], +p[1]); }
        if (ev.target.closest('[data-flag-on]')) { $('alignFlag').checked = true; setAlign(true); }
      });
      return {
        onWord: true,
        render: function () {
          var s = state.strong, e = s && lex[s];
          if (!e) { el.innerHTML = '<p>' + esc(t('pickWord')) + '</p>'; return; }
          var refs = (e.refs || {})[state.book] || [], seen = {}, order = [];
          refs.forEach(function (r) { if (!seen[r]) { seen[r] = 0; order.push(r); } seen[r]++; });
          var cur = null;
          if (state.word) {
            var p = state.word.split(':'), ch = chapter();
            var verse = ch && ch.verses.filter(function (v) { return v.v === +p[0]; })[0];
            cur = verse && verse.gr.filter(function (w) { return w.i === +p[1]; })[0];
          }
          var formOf = function (code) { var f = e.forms.filter(function (x) { return x.code === code; })[0] || {}; return ['pos', 'tense', 'voice', 'mood', 'person', 'case', 'number', 'gender'].map(function (k) { return f[k]; }).filter(Boolean).join(', '); };
          var html = '<h2 lang="grc">' + esc(e.l) + '</h2><div class="meta">' + esc(s) + ' · ' + esc(e.g) + ' · ' + e.nt + ' ' + esc(t('inNT')) + ' · ' + refs.length + ' ' + esc(t('inBook')) + '</div>';
          if (cur) html += '<section><h3>' + esc(t('thisForm')) + '</h3><span class="t-gr" lang="grc">' + esc(cur.t) + '</span> · ' + esc(cur.g) + ' · <code>' + esc(cur.m) + '</code> ' + esc(formOf(cur.m)) + '</section>';
          html += '<section><h3>' + esc(t('rend')) + '</h3>';
          var la = state.align && lexAlign && lexAlign[s];
          if (!state.align) html += '<p>' + esc(t('rendOff')) + '</p><button class="btn" data-flag-on="1">' + esc(t('flag')) + '</button>';
          else if (!la) html += '<div class="draft"><span class="tag">' + esc(t('draftTag')) + '</span> 0</div>';
          else {
            var max = la.r.length ? la.r[0].n : 1;
            html += '<div class="draft"><span class="tag">' + esc(t('draftTag')) + '</span> · ' + la.linked + ' / ' + la.total +
              '<div class="rend">' + la.r.map(function (r) {
                return '<span class="ja" lang="ja">' + esc(r.ja) + '</span><span class="n">' + r.n + '</span><span class="bar" style="width:' + Math.max(2, Math.round(100 * r.n / max)) + '%" title="' + esc(r.refs.join(', ')) + '"></span>';
              }).join('') + '</div></div>';
          }
          html += '</section><section><h3>' + esc(t('occ')) + ' (' + refs.length + ')</h3><div class="chips">' + order.map(function (r) {
            return '<button data-go="' + r + '">' + r + (seen[r] > 1 ? ' ×' + seen[r] : '') + '</button>';
          }).join('') + '</div></section>';
          html += '<section><h3>' + esc(t('forms')) + '</h3><div class="chips">' + e.forms.map(function (f) { return '<span class="chip" title="' + esc(formOf(f.code)) + '">' + esc(f.code) + '</span>'; }).join('') + '</div></section>';
          el.innerHTML = html;
        }
      };
    }),
    notes: makePanel(function (el) {
      el.classList.add('notes');
      var key = function () { return 'ws.notes.' + state.book + '.' + state.ch; };
      el.addEventListener('input', function (ev) { if (ev.target.tagName === 'TEXTAREA') store.set(key(), ev.target.value); });
      el.addEventListener('click', function (ev) {
        if (!ev.target.closest('[data-export]')) return;
        var out = [];
        for (var c = 1; c <= manifest.books[state.book].chapters; c++) {
          var n = store.get('ws.notes.' + state.book + '.' + c, '');
          if (n) out.push('# ' + manifest.books[state.book].en + ' ' + c + '\n\n' + n);
        }
        var a = document.createElement('a');
        a.href = URL.createObjectURL(new Blob([out.join('\n\n')], { type: 'text/plain' }));
        a.download = 'study-notes.txt'; a.click();
      });
      return {
        render: function () {
          el.innerHTML = '<h2>' + esc(t('notes') + ' · ' + bookName() + ' ' + state.ch) + '</h2><textarea aria-label="' + esc(t('notes')) + '"></textarea>' +
            '<p class="small">' + esc(t('notesHint')) + '</p><button class="btn" data-export="1">' + esc(t('export')) + '</button>';
          el.querySelector('textarea').value = store.get(key(), '');
        }
      };
    }),
    sources: makePanel(function (el) {
      return {
        render: function () {
          el.innerHTML = '<h2>' + esc(t('sources')) + '</h2><table class="src"><thead><tr><th>Source</th><th>Used for</th><th>Licence</th><th>Credit</th></tr></thead><tbody>' +
            manifest.sources.map(function (s) {
              return '<tr class="' + (s.unverified ? 'unv' : '') + '"><td>' + (s.url ? '<a href="' + esc(s.url) + '" rel="noopener" target="_blank">' + esc(s.name) + '</a>' : esc(s.name)) +
                '</td><td>' + esc(s.used) + '</td><td>' + (s.license_url ? '<a href="' + esc(s.license_url) + '" rel="noopener" target="_blank">' + esc(s.license) + '</a>' : esc(s.license)) +
                '</td><td>' + esc(s.credit) + (s.changes ? '<br>Changes: ' + esc(s.changes) : '') + '</td></tr>';
            }).join('') + '</tbody></table>';
        }
      };
    })
  };

  /* ---------- library items ---------- */
  var ITEMS = [
    { id: 'kougo', component: 'bible', params: { text: 'kougo' }, title: 'kougo' },
    { id: 'bsb', component: 'bible', params: { text: 'bsb' }, title: 'bsb' },
    { id: 'greek', component: 'greek', params: {}, title: 'greek' },
    { id: 'sblgnt', component: 'bible', params: { text: 'sblgnt' }, title: 'sblgnt' },
    { id: 'parallel', component: 'parallel', params: {}, title: 'parallel' },
    { id: 'word', component: 'word', params: {}, title: 'word' },
    { id: 'notes', component: 'notes', params: {}, title: 'notes' },
    { id: 'sources', component: 'sources', params: {}, title: 'sources' }
  ];
  var ITEM = {}; ITEMS.forEach(function (i) { ITEM[i.id] = i; });
  function title(id) {
    var e = T[ITEM[id].title];  /* a phone tab has room for one language */
    return (narrow() && state.lang === 'both' ? e.ja : t(ITEM[id].title)) + ' · A';
  }  /* A: every panel follows link set A in this increment */

  /* The tab: a title and a mouse-only x. Dockview's own tab nests a focusable button inside role=tab, which
   * screen readers cannot reach reliably, so the close control here is not focusable and Delete does the same. */
  function makeTab() {
    var el = document.createElement('div'), off = null;
    el.className = 'tab';
    return {
      element: el,
      init: function (p) {
        el.dataset.panel = p.api.id;
        var name = document.createElement('span'), x = document.createElement('span');
        name.textContent = p.title || p.api.title || '';
        x.className = 'tabx'; x.textContent = '×'; x.setAttribute('aria-hidden', 'true');
        x.addEventListener('pointerdown', function (ev) { ev.stopPropagation(); });
        x.addEventListener('click', function (ev) { ev.stopPropagation(); p.api.close(); });
        el.appendChild(name); el.appendChild(x);
        off = p.api.onDidTitleChange(function (e) { name.textContent = e.title; });
      },
      dispose: function () { if (off) off.dispose(); }
    };
  }

  var dock = null, applying = false, currentLayout = store.get('ws.layoutName', 'nichiei');
  function add(id, position) {
    var it = ITEM[id];
    return dock.addPanel({ id: id, component: it.component, params: it.params, title: title(id), position: position });
  }
  function ensurePanel(id) {
    var p = dock.getPanel(id);
    if (p) { if (!p.api.isActive && id !== 'word') p.api.setActive(); else if (id === 'word' && !p.api.isVisible) p.api.setActive(); return p; }
    var g = dock.activeGroup;
    return add(id, id === 'word' && dock.panels.length ? { referencePanel: dock.panels[dock.panels.length - 1].id, direction: 'right' } : (g ? { referenceGroup: g.id } : undefined));
  }
  var DEFAULTS = {
    nichiei: function () {
      add('kougo'); add('greek', { referencePanel: 'kougo', direction: 'right' });
      add('bsb', { referencePanel: 'greek', direction: 'right' }); add('word', { referencePanel: 'bsb', direction: 'below' });
    },
    passage: function () {
      add('bsb'); add('kougo', { referencePanel: 'bsb', direction: 'within' });
      add('parallel', { referencePanel: 'bsb', direction: 'right' }); add('word', { referencePanel: 'parallel', direction: 'right' });
      add('notes', { referencePanel: 'word', direction: 'below' });
      dock.getPanel('bsb').api.setActive();
    },
    word: function () {
      add('greek'); add('word', { referencePanel: 'greek', direction: 'right' });
      add('kougo', { referencePanel: 'greek', direction: 'below' }); add('notes', { referencePanel: 'word', direction: 'below' });
    }
  };
  /* Phone: the same panels as tabs in two stacked tiles (texts above, study below), as Logos and AndBible do.
   * A phone layout is saved under its own key so it never overwrites the desktop arrangement. */
  var PHONE = {
    nichiei: [['kougo', 'greek', 'bsb'], ['word', 'notes']],
    passage: [['bsb', 'kougo', 'parallel'], ['word', 'notes']],
    word: [['greek', 'kougo'], ['word', 'notes']]
  };
  function layoutKey(name) { return 'ws.layout.' + name + (narrow() ? '.phone' : ''); }
  function phoneLayout(name) {
    PHONE[name].forEach(function (ids, row) {
      ids.forEach(function (id, n) {
        add(id, n ? { referencePanel: ids[0], direction: 'within' } : (row ? { referencePanel: PHONE[name][0][0], direction: 'below' } : undefined));
      });
      dock.getPanel(ids[0]).api.setActive();
    });
  }
  function applyLayout(name, fresh) {
    applying = true;
    currentLayout = name; store.set('ws.layoutName', name);
    var saved = fresh ? null : store.get(layoutKey(name), null);
    dock.clear();
    var ok = false;
    if (saved) { try { dock.fromJSON(saved); ok = dock.panels.length > 0; } catch (e) { dock.clear(); } }
    if (!ok) (narrow() ? phoneLayout : DEFAULTS[name])(name);
    applying = false;
    retitle();
    if (!saved) store.set(layoutKey(name), dock.toJSON());
  }
  function retitle() { dock.panels.forEach(function (p) { if (ITEM[p.id]) p.api.setTitle(title(p.id)); }); }

  /* ---------- chrome ---------- */
  function syncChrome() {
    document.documentElement.lang = state.lang === 'en' ? 'en' : 'ja';
    $('cmdBox').placeholder = t('cmd');
    $('chLabel').textContent = bookName() + ' ' + state.ch + ':' + state.v;
    $('layLabel').textContent = t('layout');
    $('flagLabel').textContent = t('flag');
    $('draftBanner').hidden = !state.align; $('draftBanner').textContent = t('banner');
    document.querySelectorAll('#langSeg button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.lang === state.lang)); });
    var pick = $('layoutPick');
    pick.innerHTML = ['nichiei', 'passage', 'word'].map(function (n) { return '<option value="' + n + '">' + esc(t('L_' + n)) + '</option>'; }).join('');
    pick.value = currentLayout;
    var b = manifest.books[state.book], grid = '';
    for (var c = 1; c <= b.chapters; c++) grid += '<button data-ch="' + c + '"' + (c === state.ch ? ' aria-current="true"' : '') + ' aria-label="' + esc(b.en + ' ' + c) + '">' + c + '</button>';
    $('rail').innerHTML = '<h2>' + esc(t('library')) + '</h2>' +
      ITEMS.filter(function (i) { return i.id !== 'notes'; }).map(function (i) { return '<button class="item" data-open="' + i.id + '">' + esc(t(i.title)) + '</button>'; }).join('') +
      '<div class="small">' + esc(bookName()) + '</div><div class="chgrid">' + grid + '</div>' +
      '<h2>' + esc(t('guides')) + '</h2><div class="small">' + esc(t('guidesSoon')) + '</div>' +
      '<h2>' + esc(t('notes')) + '</h2><button class="item" data-open="notes">' + esc(t('notes')) + '</button>' +
      '<h2>' + esc(t('layouts')) + '</h2>' + ['nichiei', 'passage', 'word'].map(function (n) { return '<button class="item" data-layout="' + n + '">' + esc(t('L_' + n)) + '</button>'; }).join('') +
      '<button class="item" data-reset="1">' + esc(t('reset')) + '</button>';
  }
  function setAlign(onNow) {
    state.align = onNow;
    loadChapter().then(function () { syncChrome(); emit('align'); }).catch(function (e) { state.align = false; $('alignFlag').checked = false; say(String(e.message || e)); syncChrome(); emit('align'); });
  }

  /* ---------- command box ---------- */
  var BOOKS = { jhn: 'Jhn', john: 'Jhn', jn: 'Jhn', joh: 'Jhn', 'ヨハネ': 'Jhn', 'ヨハネによる福音書': 'Jhn', 'ヨハネ福音書': 'Jhn', 'ヨハネの福音書': 'Jhn' };
  function bare(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/ς/g, 'σ'); }
  function command(raw) {
    var q = raw.trim().replace(/[０-９]/g, function (d) { return String.fromCharCode(d.charCodeAt(0) - 0xFEE0); });
    if (!q) return;
    say('');
    var m = q.match(/^[Gg]\s?(\d{1,4})([A-Za-z]?)$/);
    if (m) {
      var base = 'G' + ('0000' + m[1]).slice(-4), key = lex[base + m[2].toUpperCase()] ? base + m[2].toUpperCase() : Object.keys(lex).filter(function (k) { return k.indexOf(base) === 0; })[0];
      if (!key) return say(t('notFound') + ' ' + q + '. ' + t('onlyJohn'));
      return selectWord(state.v, null, key);
    }
    m = q.match(/^(?:(.*?)[\s.]*)?(\d+)(?:\s*[:.：章]\s*(\d+))?\s*節?$/);
    if (m) {
      var name = (m[1] || '').trim().replace(/\.$/, '').toLowerCase();
      var book = name ? BOOKS[name] : state.book;
      if (!book) return say(t('onlyJohn'));
      var ch = +m[2], max = manifest.books[book].chapters;
      if (ch < 1 || ch > max) return say(t('notFound') + ' ' + q);
      var v = Math.min(+m[3] || 1, manifest.books[book].verses[ch]);
      return go(ch, v);
    }
    var nq = bare(q), hits = Object.keys(lex).filter(function (k) {
      var e = lex[k];
      return bare(e.l) === nq || e.g.toLowerCase().split(/[\/,; ]+/).indexOf(nq) >= 0 ||
        (state.align && lexAlign && lexAlign[k] && lexAlign[k].r.some(function (r) { return r.ja === q; }));
    }).sort(function (a, b) { return lex[b].nt - lex[a].nt; });
    if (!hits.length) return say(t('notFound') + ' ' + q);
    selectWord(state.v, null, hits[0]);
    if (hits.length > 1) say(hits.length + ' ' + t('found') + ' ' + lex[hits[0]].l + ' (' + hits.slice(0, 8).join(', ') + ')');
  }

  /* ---------- start ---------- */
  function start() {
    var dark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    dock = DV.createDockview($('dock'), {
      theme: dark ? DV.themeDark : DV.themeLight,
      createComponent: function (o) { return COMPONENTS[o.name](); },
      defaultTabComponent: 'tab',
      createTabComponent: function () { return makeTab(); }
    });
    /* Delete on a focused tab closes it (the x in the tab is for the mouse; the rail reopens anything). */
    $('dock').addEventListener('keydown', function (ev) {
      if (ev.key !== 'Delete') return;
      var tab = ev.target.closest && ev.target.closest('.dv-tab'), mine = tab && tab.querySelector('[data-panel]');
      var p = mine && dock.getPanel(mine.dataset.panel);
      if (p) p.api.close();
    });
    var setRail = function () { $('rail').hidden = narrow(); $('railToggle').setAttribute('aria-expanded', String(!narrow())); };
    setRail();
    narrowQ.addEventListener('change', function () { setRail(); applyLayout(currentLayout); });
    dock.onDidLayoutChange(function () { if (!applying) store.set(layoutKey(currentLayout), dock.toJSON()); });
    syncChrome();
    applyLayout(currentLayout);

    $('cmd').addEventListener('submit', function (ev) { ev.preventDefault(); command($('cmdBox').value); });
    $('prevCh').addEventListener('click', function () { if (state.ch > 1) go(state.ch - 1, 1); });
    $('nextCh').addEventListener('click', function () { if (state.ch < manifest.books[state.book].chapters) go(state.ch + 1, 1); });
    $('langSeg').addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-lang]'); if (!b) return;
      state.lang = b.dataset.lang; store.set('ws.lang', state.lang); syncChrome(); retitle(); emit('lang');
    });
    $('layoutPick').addEventListener('change', function (ev) { applyLayout(ev.target.value); });
    $('alignFlag').addEventListener('change', function (ev) { setAlign(ev.target.checked); });
    $('railToggle').addEventListener('click', function () {
      var r = $('rail'); r.hidden = !r.hidden; $('railToggle').setAttribute('aria-expanded', String(!r.hidden));
    });
    $('rail').addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      if (b.dataset.open) { var p = ensurePanel(b.dataset.open); if (p) p.api.setActive(); }
      else if (b.dataset.ch) go(+b.dataset.ch, 1);
      else if (b.dataset.layout) { applyLayout(b.dataset.layout); syncChrome(); }
      else if (b.dataset.reset) applyLayout(currentLayout, true);
      if (narrow() && !b.dataset.ch) { $('rail').hidden = true; $('railToggle').setAttribute('aria-expanded', 'false'); }
    });
    on(function (kind) { if (kind === 'verse' || kind === 'word') $('chLabel').textContent = bookName() + ' ' + state.ch + ':' + state.v; });
    window.workspace = { state: state, go: go, command: command, dock: dock };  /* for tests and the console */
  }

  $('alignFlag').checked = false;
  Promise.all([getJSON('manifest.json'), getJSON('lex.json')]).then(function (r) {
    manifest = r[0]; lex = r[1];
    return loadChapter();
  }).then(start).catch(function (e) {
    say('Data not found. Run: python3 scripts/build_workspace.py (' + (e.message || e) + ')');
  });
})();
