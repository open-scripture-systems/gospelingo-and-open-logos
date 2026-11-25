// Per-book check of the Study Workspace for the 27 New Testament books (--ot: the 39 Old Testament books, Hebrew), at phone (390) and desktop (1280) width.
// Usage: node --experimental-websocket books.mjs <base url ending /workspace/> <out dir> [BookCode ...]
import { launch, sleep } from './cdp.mjs';
import fs from 'node:fs';
const argv = process.argv.slice(2), OT = argv.includes('--ot'), [base, out, ...only] = argv.filter(a => a !== '--ot');
fs.mkdirSync(out, { recursive: true });
const NT = ['Mat','Mrk','Luk','Jhn','Act','Rom','1Co','2Co','Gal','Eph','Php','Col','1Th','2Th','1Ti','2Ti','Tit','Phm','Heb','Jas','1Pe','2Pe','1Jn','2Jn','3Jn','Jud','Rev'];
const OTB = ['Gen','Exo','Lev','Num','Deu','Jos','Jdg','Rut','1Sa','2Sa','1Ki','2Ki','1Ch','2Ch','Ezr','Neh','Est','Job','Psa','Pro','Ecc','Sng','Isa','Jer','Lam','Ezk','Dan','Hos','Jol','Amo','Oba','Jon','Mic','Nam','Hab','Zep','Hag','Zec','Mal'];
const books = only.length ? only : OT ? OTB : NT;
const ORIG = OT ? 'hbo' : 'grc';
const results = {};
const b = await launch();
async function open(w, h) {
  await b.send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 768 });
  await b.send('Page.navigate', { url: base + '?lang=ja' }); await sleep(3500);
}
const DATA = (book) => `(async()=>{
  const m = WS.manifest.books['${book}'], bad = [];
  let verses = 0;
  for (let ch = 1; ch <= m.chapters; ch++) {
    WS.go('${book}', ch, 1);
    await WS.load(['${ORIG}','kougo','bsb']);
    for (let v = 1; v <= m.verses[ch]; v++) {
      verses++;
      const g = WS.verse('${ORIG}', v), k = WS.verse('kougo', v), e = WS.verse('bsb', v);
      const ptr = (id) => { const n = WS.manifest.notes['${book}.'+ch+'.'+v]; return !!(n && n[id]); };  // a pointer to where the words are counts as handled
      if ((!g || !(g.w||[]).length) && !ptr('${ORIG}')) bad.push(ch+':'+v+' no original');
      if ((!k || !JSON.stringify(k).length > 2) && !ptr('kougo')) bad.push(ch+':'+v+' no Kougo');
      if ((!e || !String(e).trim()) && !ptr('bsb')) bad.push(ch+':'+v+' no BSB');
    }
  }
  return {chapters: m.chapters, verses, bad: bad.slice(0, 20), nbad: bad.length};
})()`;
const RENDER = (book, ch) => `(async()=>{
  WS.go('${book}', ${ch}, 1); await new Promise(r=>setTimeout(r,2200));
  const W = innerWidth, de = document.documentElement;
  const groups = [...document.querySelectorAll('.dv-groupview')].map(g => { const r = g.getBoundingClientRect(); return {l:r.left,t:r.top,w:r.width,h:r.height,txt:g.innerText.trim().length, name:g.innerText.trim().slice(0,12).replace(/\\n/g,' ')}; });
  const tabs = [...document.querySelectorAll('.dv-tab')].map(t=>t.textContent.trim().slice(0,14));
  if (${OT}) { WS.ensurePanel('greek'); await new Promise(r=>setTimeout(r,600));
    const ob = document.querySelector('[data-open-alt=hebrew]'); if (ob) { ob.click(); await new Promise(r=>setTimeout(r,1500)); } }
  const words = document.querySelectorAll('.jl, .gw, .hw, [data-s]').length;
  const first = ${OT} ? document.querySelector('.hw[data-hs]') : document.querySelector('[data-s^=G], [data-s]');
  let wordOk = null;
  if (first) { first.click(); await new Promise(r=>setTimeout(r,1200));
    const wp = [...document.querySelectorAll('.dv-groupview')].map(g=>g.innerText).find(t=>${OT} ? /H\\d{4}/.test(t) : (/G\\d{3,4}/.test(t) && /語句研究|Word Study/.test(t)));
    wordOk = !!wp; }
  const sw = de.scrollWidth;
  const overlaps = []; for (let i=0;i<groups.length;i++) for (let j=i+1;j<groups.length;j++) { const a=groups[i], c=groups[j]; const ix=Math.max(0,Math.min(a.l+a.w,c.l+c.w)-Math.max(a.l,c.l)), iy=Math.max(0,Math.min(a.t+a.h,c.t+c.h)-Math.max(a.t,c.t)); if (ix*iy>200) overlaps.push(a.name+' x '+c.name); }
  const offscreen = groups.filter(g => g.l < -1 || g.l + g.w > W + 1 || g.w < 120 || g.h < 60).map(g=>g.name);
  return { W, sw, hscroll: sw > W + 1, groups: groups.length, tabs, words, wordOk, overlaps, offscreen, empty: groups.filter(g=>g.txt<5).map(g=>g.name), at: WS.state.book+' '+WS.state.ch };
})()`;
for (const book of books) {
  const r = { book };
  b.events.length = 0;
  await open(1280, 900);
  r.data = await b.evalJS(DATA(book));
  if (!r.data || r.data.chapters == null) { console.log('retry', book, JSON.stringify(r.data).slice(0, 200)); await sleep(3000); r.data = await b.evalJS(DATA(book)); }
  if (r.data.error) console.log('DATA ERROR', book, String(r.data.error).slice(0, 300));
  const last = r.data.chapters || 1;
  r.desk = []; r.phone = [];
  for (const ch of [1, last]) {
    await open(1280, 900);
    r.desk.push(await b.evalJS(RENDER(book, ch)));
    await b.shot(`${out}/${book}-${ch}-1280.jpg`);
  }
  for (const ch of [1, last]) {
    await open(390, 812);
    r.phone.push(await b.evalJS(RENDER(book, ch)));
    await b.shot(`${out}/${book}-${ch}-390.jpg`);
  }
  r.errors = b.events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Log.entryAdded' && e.params.entry.level === 'error' && !/favicon/.test(e.params.entry.url || '')) || (e.method === 'Runtime.consoleAPICalled' && e.params.type === 'error')).map(e => JSON.stringify(e.params).slice(0, 200)).slice(0, 5);
  const probs = [];
  if (r.data.nbad) probs.push('data: ' + r.data.nbad + ' missing ' + r.data.bad.slice(0, 4).join(', '));
  for (const [k, arr] of [['desk', r.desk], ['phone', r.phone]]) for (const x of arr) {
    if (x.error) probs.push(k + ' error ' + x.error.slice(0, 100)); else {
      if (x.hscroll) probs.push(`${k} ${x.at} h-scroll ${x.sw}>${x.W}`);
      if (x.overlaps.length) probs.push(`${k} ${x.at} overlaps ${x.overlaps}`);
      if (x.offscreen.length) probs.push(`${k} ${x.at} offscreen ${x.offscreen}`);
      if (x.empty.length) probs.push(`${k} ${x.at} empty ${x.empty}`);
      if (!x.words) probs.push(`${k} ${x.at} no words`);
      if (x.wordOk === false) probs.push(`${k} ${x.at} word tap shows no study panel`);
    }
  }
  if (r.errors.length) probs.push('console errors: ' + r.errors.length + ' ' + r.errors[0]);
  r.problems = probs;
  results[book] = r;
  console.log(book.padEnd(4), r.data.chapters + 'ch ' + r.data.verses + 'v', probs.length ? 'PROBLEMS: ' + probs.join(' ; ') : 'ok');
}
fs.writeFileSync(`${out}/results.json`, JSON.stringify(results, null, 1));
b.close();
