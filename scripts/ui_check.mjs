#!/usr/bin/env node
// UI check for the Open Word Study site: the anti-slop gate.
//
// Built on the layout-check sweep (~/.claude/skills/layout-check, the same one Veru-365 runs in `make check`) and the
// Veru-365 catalogue guard (frontend/scripts/check-i18n-keys.mjs: an English string left in another language's page
// is a defect, not a style choice). layout-check already covers horizontal scroll, text over text, cards and axe; this
// adds the faults that made pages look machine-made on 2026-11-24:
//
//   clipped     text cut off by its own box or by a parent that hides overflow (chart labels under bars)
//   wrapped     a short label (button, tab, chart label, icon caption) broken onto a second line (ホー / ム)
//   iconText    an icon or image box covering text that is not its own (home icon over its label)
//   covered     text whose visible pixels are under another element (a bar, a badge, another line of text)
//   overlap     two text boxes from different elements on top of each other (layout-check's rule)
//   hscroll     the page is wider than the window
//   mixedHead   in Japanese mode, a heading or chart title that mixes Japanese with an English word (「… Jesus …」)
//   untranslated in Japanese mode, interface text in English that is not marked lang="en" (or another language)
//
// Usage:
//   node --experimental-websocket scripts/ui_check.mjs <base-url> [--pages /,/join/,...] [--ja both|only|off]
//        [--widths 320,375,...] [--out dir] [--json file] [--wait ms]
// Without --pages it checks DEFAULT_PAGES below (about 25 minutes). Exit 1 on any hit.
// Each hit gets a cropped screenshot in <out>/hits/. Runs on Node 22+, or Node 20 with --experimental-websocket.
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import os from 'node:os';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const opt = k => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : undefined; };
const base = args.find(a => /^https?:/.test(a));
if (!base) { console.error('usage: node scripts/ui_check.mjs <base-url> [--pages /,/join/] [--ja both|only|off]'); process.exit(2); }
const WIDTHS = (opt('widths') || '320,375,414,768,1024,1280,1440,1920,2560').split(',').map(Number);
const OUT = opt('out') || path.join(os.tmpdir(), 'ows-ui-check'); fs.mkdirSync(path.join(OUT, 'hits'), { recursive: true });
const WAIT = +(opt('wait') || 3000);
const JA = opt('ja') || 'both';
export const DEFAULT_PAGES = ['/', '/workshop/', '/join/', '/workspace/', '/word-study/', '/hebrew/', '/wheel/', '/companion/',
  '/workbench/', '/lens/', '/finder/', '/factbook/', '/compare/', '/reader/', '/sources/', '/updates/', '/languages/', '/languages/nagoya/', '/languages/mikawa/', '/lessons/', '/why/', '/revival/', '/gospel-japanese/', '/lab/translation-benchmark/', '/lab/translation-system/', '/design/', '/jpnm-review/', '/review-send/'];
const PAGES = (opt('pages') || '').split(',').filter(Boolean);
const pages = PAGES.length ? PAGES : DEFAULT_PAGES;
const targets = [];
for (const p of pages) {
  if (JA !== 'only') targets.push({ page: p, lang: 'en', url: base.replace(/\/$/, '') + p });
  if (JA !== 'off') targets.push({ page: p, lang: 'ja', url: base.replace(/\/$/, '') + p + (p.includes('?') ? '&' : '?') + 'lang=ja' });
}

// A page that is not there has no faults to find, so it must stop the run (2026-12-04: another server on the port passed as ours).
for (const t of targets) {
  const status = await fetch(t.url).then(r => r.status, e => String(e.cause?.code || e));
  if (status !== 200) { console.error(`${t.url} answers ${status}: is the right build served at ${base}?`); process.exit(2); }
}

function findChrome() {
  if (process.env.CHROME) return process.env.CHROME;
  const c = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium'];
  const pw = path.join(os.homedir(), 'Library/Caches/ms-playwright');
  if (fs.existsSync(pw)) for (const d of fs.readdirSync(pw).filter(d => d.startsWith('chromium-')).sort().reverse())
    c.unshift(path.join(pw, d, 'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing'),
      path.join(pw, d, 'chrome-mac/Chromium.app/Contents/MacOS/Chromium'));
  return c.find(p => fs.existsSync(p));
}
const sleep = ms => new Promise(r => setTimeout(r, ms));

// Runs inside the page. Returns a list of hits, each with a kind, a description and a box in document coordinates.
const PROBE = String(async function probe(lang) {
  document.documentElement.style.scrollBehavior = 'auto';
  const W = innerWidth, hits = [];
  const CJK = /[぀-ヿ㐀-鿿ｦ-ﾟ]/;
  // Words that stay in Latin letters in Japanese text on purpose: translation and data names, units, brand.
  const KEEP = /^(BSB|ULT|UST|KJV|WEB|ASV|YLT|LSV|NET|LXX|MT|NA28|SBLGNT|TR|OSHB|BHS|JPNM|STEP|STEPBible|Bible|Strong|Strong's|Strongs|TBESG|TBESH|TAHOT|TAGNT|OpenGNT|MorphGNT|OSIS|USFM|GitHub|CC|BY|SA|PD|CSV|JSON|PDF|URL|AI|Open|Word|Study|Scripture|Systems|Freedom|Greek|Hebrew|unfoldingWord|Tyndale|Logos|eBible|org|com|io|vs?)$/i;
  const vis = el => { const s = getComputedStyle(el); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0.05; };
  const label = el => (el.id ? '#' + el.id : el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '')) + ' "' + (el.textContent || el.alt || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 40) + '"';
  const box = r => ({ l: r.left + scrollX, t: r.top + scrollY, r: r.right + scrollX, b: r.bottom + scrollY });
  // A link inside a sentence of a list item wraps like the words around it; it is not a label.
  const inSentence = el => { const li = el.tagName === 'A' && el.closest('li'); return !!li && el.parentNode === li && [...li.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim().length > 12); };
  const seen = new Set();
  const hit = (kind, el, msg, r) => { const k = kind + '|' + label(el) + '|' + msg; if (seen.has(k)) return; seen.add(k); hits.push({ kind, el: label(el), msg, box: box(r || el.getBoundingClientRect()) }); };
  // Hide fixed overlays (toasts, feedback buttons) but keep sticky headers.
  for (const el of document.querySelectorAll('body *')) if (getComputedStyle(el).position === 'fixed') { el.setAttribute('data-uc-hidden', el.style.display || ''); el.style.display = 'none'; }
  const H = () => document.documentElement.scrollHeight;
  for (let y = 0; y < H() && y < 30000; y += Math.round(innerHeight * 0.8)) { scrollTo(0, y); await new Promise(r => setTimeout(r, 80)); }
  scrollTo(0, 0); await new Promise(r => setTimeout(r, 400));
  if (document.documentElement.scrollWidth > W + 1) {
    const wide = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > W + 1 && r.width > 0 && vis(e); })
      .filter(e => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) if (/(hidden|auto|scroll|clip)/.test(getComputedStyle(a).overflowX)) return false; return true; });
    if (wide.length) hit('hscroll', wide[0], 'page is ' + document.documentElement.scrollWidth + 'px wide in a ' + W + 'px window');
  }
  // Text pieces: one per text node line, with the element that owns it.
  // Content of a closed <details> is not painted but still reports boxes; only its summary is on screen.
  const shut = el => { const d = el.closest('details:not([open])'); return !!d && !el.closest('summary'); };
  const skip = el => el.closest('.sr-only,.visually-hidden,[aria-hidden=true],script,style,noscript,[hidden],template,textarea,code,pre') || shut(el);
  const texts = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = walker.nextNode());) {
    const t = n.textContent.trim(); if (!t) continue;
    const el = n.parentElement; if (!el || skip(el) || !vis(el)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    const rects = [...rg.getClientRects()].filter(r => r.width > 1 && r.height > 1);
    if (rects.length) texts.push({ el, node: n, text: t, rects });
  }
  // Visible box of an element: the intersection of every ancestor that hides or scrolls overflow.
  // Cut box: only ancestors that hide overflow and do not scroll, up to the first scroller (scrolled-away text is fine).
  const scrolls = a => { const o = getComputedStyle(a); return (/(auto|scroll)/.test(o.overflow + o.overflowX + o.overflowY) || /scroll/i.test(typeof a.className === 'string' ? a.className : '')) && (a.scrollHeight > a.clientHeight + 1 || a.scrollWidth > a.clientWidth + 1); };
  const visOf = el => { let c = { l: -1e9, t: -1e9, r: 1e9, b: 1e9 }; for (let a = el; a && a !== document.documentElement; a = a.parentElement) { const o = getComputedStyle(a); if (/(hidden|auto|scroll|clip)/.test(o.overflow + o.overflowX + o.overflowY)) { const r = a.getBoundingClientRect(); c = { l: Math.max(c.l, r.left), t: Math.max(c.t, r.top), r: Math.min(c.r, r.right), b: Math.min(c.b, r.bottom) }; } } return c; };
  const cutOf = el => { let c = { l: -1e9, t: -1e9, r: 1e9, b: 1e9 }; for (let a = el; a && a !== document.documentElement; a = a.parentElement) { if (a !== el && scrolls(a) || a === el && getComputedStyle(a).textOverflow === 'ellipsis') { if (a === el) continue; break; } const o = getComputedStyle(a); if (/(hidden|clip)/.test(o.overflow + o.overflowX + o.overflowY)) { const r = a.getBoundingClientRect(); c = { l: Math.max(c.l, r.left), t: Math.max(c.t, r.top), r: Math.min(c.r, r.right), b: Math.min(c.b, r.bottom) }; } } return c; };
  const cap = (r, c) => ({ left: Math.max(r.left, c.l), top: Math.max(r.top, c.t), right: Math.min(r.right, c.r), bottom: Math.min(r.bottom, c.b) });
  const real = r => r.right - r.left > 2 && r.bottom - r.top > 2;
  const inter = (a, b) => Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left)) * Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
  const area = r => (r.right - r.left) * (r.bottom - r.top);
  const related = (a, b) => a === b || a.contains(b) || b.contains(a);
  // Ruby (furigana) line boxes reach into the line above without any glyph touching; leave them to the eye.
  const rubyish = el => !!(el.closest('ruby') || el.querySelector('ruby'));
  for (const t of texts) {
    const c = cutOf(t.el);
    for (const r of t.rects) {
      const v = cap(r, c), lost = 1 - Math.max(0, area(v)) / area(r);
      if (lost > 0.12 && lost < 0.98 && r.width > 4 && real(v)) { hit('clipped', t.el, Math.round(lost * 100) + '% of "' + t.text.slice(0, 24) + '" is cut off', r); break; }
    }
    // Wrapped short label: up to 8 characters in a control, label or chart, split over two or more lines.
    const tops = [...new Set(t.rects.map(r => Math.round(r.top)))];
    const isLabel = t.el.closest('button,a,label,th,summary,[role=tab],[role=button],nav,figcaption,legend,select,option,dt') || /label|tag|chip|badge|pill|btn|tab|axis|bar|name/i.test(t.el.className || '');
    if (tops.length > 1 && t.text.length <= 8 && isLabel && !t.el.closest('p') && !inSentence(t.el)) hit('wrapped', t.el, '"' + t.text + '" breaks over ' + tops.length + ' lines', t.el.getBoundingClientRect());
    t.vis = visOf(t.el);
  }
  // Covered: walk the page a screen at a time; at points along each visible line the top element must be the text's own.
  const hdr = [...document.querySelectorAll('header,[class*=header],[class*=topbar]')].filter(e => /sticky|fixed/.test(getComputedStyle(e).position));
  for (let y = 0, steps = 0; y < H() && steps < 16; y += Math.round(innerHeight * 0.9), steps++) {
    scrollTo(0, y); await new Promise(r => setTimeout(r, 30));
    for (const t of texts) {
      if (t.done || rubyish(t.el) || hdr.some(h => h.contains(t.el))) continue;
      const vb = visOf(t.el);
      for (const r0 of t.el.isConnected ? (() => { const rg = document.createRange(); rg.selectNodeContents(t.node); return [...rg.getClientRects()]; })() : []) {
        const r = cap(r0, vb); if (!real(r) || r.top < 0 || r.bottom > innerHeight) continue;
        t.done = true; let bad = null;
        for (const fx of [0.1, 0.3, 0.5, 0.7, 0.9]) {
          const x = r.left + (r.right - r.left) * fx, yy = (r.top + r.bottom) / 2; if (x < 0 || x >= W) continue;
          const top = document.elementFromPoint(x, yy);
          if (!top || related(top, t.el) || rubyish(top) || hdr.some(h => h.contains(top))) continue;
          const ts = getComputedStyle(top);
          // A label placed on purpose over a chart drawn in SVG or canvas is not covered.
          const chart = top.closest('svg,canvas'); if (chart && chart.getBoundingClientRect().width > 120) continue;
          if (ts.backgroundColor !== 'rgba(0, 0, 0, 0)' || ts.backgroundImage !== 'none' || top.tagName === 'IMG' || chart || (top.innerText || '').trim()) { bad = top; break; }
        }
        if (bad) { hit('covered', t.el, '"' + t.text.slice(0, 24) + '" is under ' + label(bad), r0); break; }
      }
    }
  }
  scrollTo(0, 0); await new Promise(r => setTimeout(r, 100));
  for (const t of texts) { const rg = document.createRange(); rg.selectNodeContents(t.node); t.rects = [...rg.getClientRects()].map(r => cap(r, visOf(t.el))).filter(real); }
  // Text over text (layout-check rule), visible parts only.
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
    const a = texts[i], b = texts[j]; if (related(a.el, b.el) || rubyish(a.el) || rubyish(b.el)) continue;
    let done = false;
    for (const ra of a.rects) { for (const rb of b.rects) { const x = inter(ra, rb); if (x > 20 && x > 0.25 * Math.min(area(ra), area(rb))) { hit('overlap', a.el, 'text on top of ' + label(b.el), ra); done = true; break; } } if (done) break; }
  }
  // Icons and images over text that is not theirs.
  const icons = [...document.querySelectorAll('svg,img,[class*=icon],[class*=logo],[class*=mark]')].filter(e => vis(e) && !skip(e) && !e.parentElement?.closest('svg'));
  for (const ic of icons) {
    const ir = cap(ic.getBoundingClientRect(), visOf(ic)); if (!real(ir) || ir.right - ir.left < 6 || ir.bottom - ir.top < 6) continue;
    for (const t of texts) { if (related(ic, t.el)) continue; for (const r of t.rects) if (inter(ir, r) > 12) { hit('iconText', t.el, '"' + t.text.slice(0, 20) + '" runs into ' + label(ic), r); break; } }
  }
  if (lang === 'ja') {
    const langOf = el => (el.closest('[lang]')?.getAttribute('lang') || 'ja').toLowerCase();
    const words = s => (s.match(/[A-Za-z][A-Za-z'’]+/g) || []).filter(w => w.length >= 3 && !KEEP.test(w.replace(/[’']s$/, '')));
    // Mixed headings: a heading or chart title in Japanese with a stray English word.
    for (const h of document.querySelectorAll('h1,h2,h3,h4,h5,h6,caption,legend,[class*=title],[class*=chart] > strong,[role=heading]')) {
      if (!vis(h) || skip(h) || langOf(h).startsWith('en')) continue;
      // Words inside a child marked with another language are fine (a name given in Greek or English on purpose).
      const clone = h.cloneNode(true); clone.querySelectorAll('[lang]:not([lang^=ja])').forEach(e => e.remove());
      const s = clone.textContent.replace(/\s+/g, ' ').trim();
      if (CJK.test(s) && words(s).length) hit('mixedHead', h, 'Japanese heading with English "' + words(s).join(' ') + '"');
    }
    // Untranslated: interface text in English with no lang mark, in the parts of the page that are not Scripture or data.
    const UI = 'button,label,summary,th,legend,option,nav a,header a,h1,h2,h3,h4,h5,h6,[role=tab],[role=button],.hint,.lede,.lead,.intro,figcaption';
    for (const t of texts) {
      const el = t.el; if (!el.closest(UI) || /[\u0370-\u03ff\u1f00-\u1fff\u0590-\u05ff]/.test(el.closest(UI).textContent) || langOf(el) !== 'ja' && !langOf(el).startsWith('ja')) continue;
      if (CJK.test(t.text) || /\b[GH]\d{3,5}\b/.test(t.text)) continue;
      const w = words(t.text);
      if (w.length >= 2) hit('untranslated', el, 'English text on the Japanese page: "' + t.text.slice(0, 50) + '"');
    }
    for (const el of document.querySelectorAll('input[placeholder],[aria-label],[title]')) {
      if (!vis(el) || skip(el) || langOf(el).startsWith('en')) continue;
      for (const a of ['placeholder', 'aria-label', 'title']) { const v = el.getAttribute(a); if (v && !CJK.test(v) && !/[\u0370-\u03ff\u1f00-\u1fff\u0590-\u05ff]|\b[GH]\d{3,5}\b/.test(v) && words(v).length >= 2) hit('untranslated', el, a + ' in English: "' + v.slice(0, 50) + '"'); }
    }
  }
  for (const el of document.querySelectorAll('[data-uc-hidden]')) { el.style.display = el.getAttribute('data-uc-hidden'); el.removeAttribute('data-uc-hidden'); }
  return hits;
});

const port = 9600 + Math.floor(Math.random() * 300);
const chrome = spawn(findChrome(), [...(process.env.CI ? ['--no-sandbox'] : []), '--headless=new', '--disable-gpu', '--mute-audio', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${path.join(os.tmpdir(), 'uc-' + port)}`, 'about:blank'], { stdio: 'ignore' });
const getJSON = p => new Promise((r, j) => http.get(`http://127.0.0.1:${port}${p}`, res => { let d = ''; res.on('data', c => d += c); res.on('end', () => r(JSON.parse(d))); }).on('error', j));
let list; for (let i = 0; i < 60 && !list; i++) { try { list = await getJSON('/json'); } catch { await sleep(250); } }
const ws = new WebSocket(list.find(t => t.type === 'page').webSocketDebuggerUrl);
let id = 0; const pend = {}; const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
ws.addEventListener('message', ev => { const d = JSON.parse(ev.data); if (d.id && pend[d.id]) pend[d.id](d); });
await new Promise(r => ws.addEventListener('open', r));
await send('Page.enable'); await send('Runtime.enable');
// No sound from automated runs (Kentaro, 2026-12-07). --mute-audio does not silence speechSynthesis on macOS (the text goes to
// the system speech service), so speak() and media play() are replaced before any page script runs; calls are kept in window.__silenced.
await send('Page.addScriptToEvaluateOnNewDocument', { source: '(() => { try { const log = window.__silenced = []; if (window.speechSynthesis) { const s = window.speechSynthesis; s.speak = function (u) { log.push(["speak", u && u.text]); setTimeout(() => { try { u.dispatchEvent(new Event("end")); } catch (e) {} }, 0); }; } if (window.HTMLMediaElement) HTMLMediaElement.prototype.play = function () { log.push(["play", this.currentSrc || this.src]); return Promise.resolve(); }; } catch (e) {} })();' });

const all = []; const KINDS = ['hscroll', 'clipped', 'wrapped', 'iconText', 'covered', 'overlap', 'mixedHead', 'untranslated'];
const slug = s => s.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'root';
for (const tg of targets) {
  for (const w of WIDTHS) {
    const h = w < 768 ? 812 : w < 1280 ? 1024 : w >= 1920 ? 1200 : 900;
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 768 });
    await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: process.env.UC_SCHEME || 'dark' }] });
    // Each page starts clean: the site remembers the language and text size in localStorage.
    await send('Storage.clearDataForOrigin', { origin: new URL(tg.url).origin, storageTypes: 'local_storage,session_storage' });
    await send('Page.navigate', { url: tg.url }); await sleep(WAIT);
    // A page that never settles (a dialog, an endless loader) counts as an error after 120 s instead of hanging the run.
    await send('Page.handleJavaScriptDialog', { accept: true }).catch?.(() => {});
    const r = await Promise.race([send('Runtime.evaluate', { expression: `(${PROBE})(${JSON.stringify(tg.lang)})`, returnByValue: true, awaitPromise: true }),
      sleep(120000).then(() => ({ result: { exceptionDetails: { exception: { description: 'probe timed out after 120 s' } } } }))]);
    const hits = r.result?.result?.value;
    if (!Array.isArray(hits)) { all.push({ ...tg, width: w, kind: 'error', el: '', msg: (r.result?.exceptionDetails?.exception?.description || JSON.stringify(r)).slice(0, 200) }); continue; }
    // Same element and kind across widths is one fault; keep a shot for the first width only.
    for (const x of hits) {
      const key = [tg.page, tg.lang, x.kind, x.el].join('|');
      const prev = all.find(a => a.key === key);
      if (prev) { prev.widths.push(w); continue; }
      const pad = 40, clip = { x: Math.max(0, x.box.l - pad), y: Math.max(0, x.box.t - pad), width: Math.min(900, x.box.r - x.box.l + 2 * pad), height: Math.min(500, x.box.b - x.box.t + 2 * pad), scale: 1 };
      let shot = '';
      if (clip.width > 4 && clip.height > 4) {
        const s = await send('Page.captureScreenshot', { format: 'png', clip, captureBeyondViewport: true });
        if (s.result?.data) { shot = path.join(OUT, 'hits', `${slug(tg.page)}-${tg.lang}-${w}-${x.kind}-${all.length}.png`); fs.writeFileSync(shot, Buffer.from(s.result.data, 'base64')); }
      }
      all.push({ key, page: tg.page, lang: tg.lang, width: w, widths: [w], kind: x.kind, el: x.el, msg: x.msg, shot });
    }
  }
  if (opt('json')) fs.writeFileSync(opt('json'), JSON.stringify(all, null, 2));
  const mine = all.filter(a => a.page === tg.page && a.lang === tg.lang);
  console.error(`${tg.page} ${tg.lang}: ${mine.length} hit${mine.length === 1 ? '' : 's'}`);
}
chrome.kill();
const count = k => all.filter(a => a.kind === k).length;
console.log('| Page | Lang | ' + KINDS.join(' | ') + ' | Total |');
console.log('|---|---|' + KINDS.map(() => '---').join('|') + '|---|');
for (const tg of targets) { const m = all.filter(a => a.page === tg.page && a.lang === tg.lang); console.log(`| ${tg.page} | ${tg.lang} | ` + KINDS.map(k => m.filter(a => a.kind === k).length).join(' | ') + ` | ${m.length} |`); }
console.log('| **all** | | ' + KINDS.map(count).join(' | ') + ` | **${all.length}** |`);
for (const a of all) console.log(`- ${a.page} [${a.lang}] ${a.kind} at ${a.widths.join(',')}: ${a.el}: ${a.msg}${a.shot ? '  (' + path.relative(OUT, a.shot) + ')' : ''}`);
if (opt('json')) fs.writeFileSync(opt('json'), JSON.stringify(all, null, 2));
console.log(`\n${all.length} hit${all.length === 1 ? '' : 's'}. Shots: ${OUT}/hits`);
process.exit(all.length ? 1 : 0);
