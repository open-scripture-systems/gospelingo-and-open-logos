/* Shared by the learning app (index.html) and its verifier page (check.html). scripts/learn_pack.py puts this file into
   both pages. It holds what both need: the two-language helper, the state label, the device voice (the same Web Speech
   code as the lesson player, frontends/gospel-japanese/index.html), the recorder, and the way a text is sent through
   the site's own feedback form (site_parts.FEEDBACK, window.owsFeedback). */
window.owsLearn = (function () {
  'use strict';
  var root = document.documentElement, JA = root.classList.contains('owsja');
  var S = {
    draft: ['Draft', '下書き'], open: ['Open to correction', '訂正歓迎'], review: ['In review', '確認中'], checked: ['Checked by a person', '人が確認済み'],
    listen: ['Listen', '聞く'], slow: ['Slowly', 'ゆっくり'],
    rec: ['Record yourself', '自分の声を録音する'], stop: ['Stop recording', '録音を止める'], again: ['Record again', 'もう一度録音する'],
    recording: ['Recording. Read it aloud, then stop.', '録音中です。声に出して読み、終わったら止めてください。'],
    recKept: ['Your recording stays on this device, in this page only. It is gone when you leave the page. Nothing is uploaded.', '録音はこの端末のこのページの中だけにあり、ページを離れると消えます。どこにも送信されません。'],
    recNo: ['The microphone could not be used. Check that this page is allowed to use it.', 'マイクを使えませんでした。このページにマイクの使用が許可されているか確かめてください。'],
    yours: ['Your recording', 'あなたの録音'], saveFile: ['Save the recording as a file', '録音をファイルとして保存する'],
    sentPanel: ['The feedback form is open with your text in it. Read it, then press Send there.', 'ご意見フォームに文面を入れて開きました。確かめてから、フォームの「送信」を押してください。'],
    copied: ['The feedback form is not connected in this copy of the site, so nothing was sent. Your text was copied; it is also in the box below.', 'このサイトの写しにはご意見フォームがつながっていないため、送信されていません。文面をコピーしました。下の枠にもあります。'],
    notCopied: ['The feedback form is not connected in this copy of the site, so nothing was sent. Your text is in the box below; copy it from there.', 'このサイトの写しにはご意見フォームがつながっていないため、送信されていません。文面は下の枠にあります。そこからコピーしてください。'],
    yourText: ['Your text', 'あなたの文面'],
    kept: ['Copied. Nothing was sent. Your text is also in the box below.', 'コピーしました。何も送信されていません。下の枠にも文面があります。'],
    notKept: ['Nothing was sent. Your text is in the box below; copy it from there.', '何も送信されていません。文面は下の枠にあります。そこからコピーしてください。']
  };
  function T(k) { return S[k][JA ? 1 : 0]; }
  function B(o) { return o ? o[JA ? 'ja' : 'en'] : ''; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function stateLabel(st) {
    var k = st === 'checked' || st === 'review' || st === 'open' ? st : 'draft';
    return '<span class="ows-state' + (k === 'draft' || k === 'open' ? '' : ' ows-state-' + k) + '">' + T(k) + '</span>';
  }

  /* ---------- the device's own voice (Web Speech API); the pages work without one. A page with two languages (the
     verifier page with Urdu items) makes a second voice with a scope: that voice answers only the buttons that carry
     data-voice with its scope, and the first voice only the buttons that carry none. ---------- */
  function voice(speech, onChange, scope) {
    scope = scope || '';
    var mine = function (b) { return (b.getAttribute('data-voice') || '') === scope; };
    var v = null, synth = speech ? window.speechSynthesis : null, RX = new RegExp('^' + String(speech || 'x').split('-')[0] + '(-|_|$)', 'i'), told = false;
    function tell() { [].forEach.call(document.querySelectorAll('[data-say]'), function (b) { if (mine(b)) b.disabled = !v; }); if (onChange) onChange(!!v, told); }
    function pick() {
      if (!synth) return;
      var vs = synth.getVoices().filter(function (x) { return RX.test(x.lang); });
      v = vs.filter(function (x) { return x.localService; })[0] || vs[0] || null;
      if (v || synth.getVoices().length) told = true;
      tell();
    }
    if (synth) {
      pick();
      if (synth.addEventListener) synth.addEventListener('voiceschanged', pick);
      setTimeout(function () { if (!v) { pick(); told = true; tell(); } }, 1500);
    } else { told = true; setTimeout(tell, 0); }
    function speak(text, slow) {
      if (navigator.webdriver) { (window.__spoken = window.__spoken || []).push({ text: text, lang: speech }); return; }  /* a browser driven by a test never speaks; a person's browser is not affected */
      if (!synth || !v) return;
      synth.cancel();
      var u = new SpeechSynthesisUtterance(text); u.lang = speech; u.voice = v; u.rate = slow ? 0.6 : 0.9;
      synth.speak(u);
    }
    document.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('[data-say]');
      if (b && !b.disabled && mine(b)) speak(b.getAttribute('data-say'), b.hasAttribute('data-slow'));
    });
    return { speak: speak, has: function () { return !!v; }, on: !!speech, scope: scope };
  }
  function sayButtons(vc, text) {
    if (!vc.on) return '';
    var d = esc(text) + (vc.scope ? '" data-voice="' + esc(vc.scope) : ''), off = vc.has() ? '' : ' disabled';
    return '<div class="lr-say"><button type="button" class="ows-btn" data-say="' + d + '"' + off + '>' + T('listen') + '</button>' +
           '<button type="button" class="ows-btn" data-say="' + d + '" data-slow="1"' + off + '>' + T('slow') + '</button></div>';
  }

  /* ---------- record yourself and play it back (MediaRecorder). In memory only; null where the browser cannot ---------- */
  function canRecord() { return !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder); }
  function recorder(opts) {
    opts = opts || {};
    if (!canRecord()) return null;
    var box = document.createElement('div'), rec = null, chunks = [], url = '';
    box.className = 'lr-rec';
    box.innerHTML = '<div class="lr-say"><button type="button" class="ows-btn" data-rec aria-pressed="false">' + T('rec') + '</button></div>' +
      '<p class="lr-small" data-rec-status role="status">' + T('recKept') + '</p>' +
      '<p hidden data-rec-out><span class="lr-small">' + T('yours') + '</span><audio controls></audio></p>' +
      (opts.save ? '<p hidden data-rec-save><a class="ows-btn" download>' + T('saveFile') + '</a></p>' : '');
    var btn = box.querySelector('[data-rec]'), status = box.querySelector('[data-rec-status]'), out = box.querySelector('[data-rec-out]'),
        audio = box.querySelector('audio'), save = box.querySelector('[data-rec-save]');
    btn.addEventListener('click', function () {
      if (rec && rec.state === 'recording') { rec.stop(); return; }
      navigator.mediaDevices.getUserMedia({ audio: true }).then(function (stream) {
        chunks = [];
        rec = new MediaRecorder(stream);
        rec.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
        rec.onstop = function () {
          stream.getTracks().forEach(function (t) { t.stop(); });
          var type = rec.mimeType || 'audio/webm', blob = new Blob(chunks, { type: type });
          if (url) URL.revokeObjectURL(url);
          url = URL.createObjectURL(blob);
          audio.src = url; out.hidden = false;
          if (save) {
            var a = save.querySelector('a');
            a.href = url; a.setAttribute('download', (opts.name || 'recording') + (/mp4|aac/.test(type) ? '.m4a' : /ogg/.test(type) ? '.ogg' : '.webm'));
            save.hidden = false;
          }
          btn.textContent = T('again'); btn.setAttribute('aria-pressed', 'false'); status.textContent = T('recKept');
          if (opts.onRecorded) opts.onRecorded();
        };
        rec.start();
        btn.textContent = T('stop'); btn.setAttribute('aria-pressed', 'true'); status.textContent = T('recording');
      }, function () { status.textContent = T('recNo'); });
    });
    return box;
  }

  /* ---------- send a text through the site's feedback form. The form's own panel opens with the text in it, so the
     reader sees what goes, and where, before pressing Send. A copy of the site with no form connected has no panel:
     the text is then copied and shown, and the page says that nothing was sent. ---------- */
  function send(text, out) {
    if (typeof window.owsFeedback === 'function') {
      window.owsFeedback(text);
      if (out) out.innerHTML = '<p role="status">' + T('sentPanel') + '</p>';
      return 'panel';
    }
    keep(text, out, 'copied', 'notCopied');
    return 'copy';
  }
  /* ---------- copy a text and show it, sending nothing: the way that needs no form and no sign-in at all ---------- */
  function keep(text, out, ok, no) {
    function show(done) {
      if (!out) return;
      out.innerHTML = '<p role="status">' + T(done ? ok : no) + '</p><label class="lr-small" for="lr-copy">' + T('yourText') + '</label><textarea id="lr-copy" class="lr-text" readonly rows="6"></textarea>';
      out.querySelector('textarea').value = text;
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { show(true); }, function () { show(false); });
    else show(false);
  }
  function copy(text, out) { keep(text, out, 'kept', 'notKept'); return 'copy'; }
  /* ---------- the address of the verifier's Google Form (frontends/learn/check.json), with the item and its language filled
     in. v is {form, entry, lang}: the viewform address and the names of two of its questions (entry.123456). An address that
     is not a Google Form gives '' (the form is not open); a question name that is not entry.<digits> is left out. ---------- */
  function formHref(v, id, lang) {
    var form = v && /^https:\/\/docs\.google\.com\/forms\//.test(v.form || '') ? v.form : '', q = [];
    if (!form) return '';
    function add(entry, value) { if (/^entry\.\d+$/.test(entry || '') && value) q.push(encodeURIComponent(entry) + '=' + encodeURIComponent(value)); }
    add(v.entry, id); add(v.lang, lang);
    return q.length ? form + (form.indexOf('?') < 0 ? '?' : '&') + 'usp=pp_url&' + q.join('&') : form;
  }

  return { JA: JA, T: T, B: B, esc: esc, stateLabel: stateLabel, voice: voice, sayButtons: sayButtons, canRecord: canRecord, recorder: recorder, send: send, copy: copy, formHref: formHref };
})();
