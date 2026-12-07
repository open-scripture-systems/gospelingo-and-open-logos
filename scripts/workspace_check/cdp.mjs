import { spawn } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import os from 'node:os';
export function findChrome() {
  if (process.env.CHROME) return process.env.CHROME;
  const c = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'];
  const pw = path.join(os.homedir(), 'Library/Caches/ms-playwright');
  if (fs.existsSync(pw)) for (const d of fs.readdirSync(pw).filter(d => d.startsWith('chromium-')).sort().reverse())
    c.unshift(path.join(pw, d, 'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing'));
  return c.find(p => fs.existsSync(p));
}
export const sleep = ms => new Promise(r => setTimeout(r, ms));
export async function launch() {
  const port = 9600 + Math.floor(Math.random() * 300);
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'wbchk-'));
  const chrome = spawn(findChrome(), ['--headless=new', '--disable-gpu', '--mute-audio', '--hide-scrollbars', '--autoplay-policy=user-gesture-required', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' });
  const getJSON = p => new Promise((r, j) => http.get(`http://127.0.0.1:${port}${p}`, res => { let d = ''; res.on('data', c => d += c); res.on('end', () => r(JSON.parse(d))); }).on('error', j));
  let list; for (let i = 0; i < 60 && !list; i++) { try { list = await getJSON('/json'); } catch { await sleep(250); } }
  const ws = new WebSocket(list.find(t => t.type === 'page').webSocketDebuggerUrl);
  let id = 0; const pend = {}; const events = [];
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  ws.addEventListener('message', ev => { const d = JSON.parse(ev.data); if (d.id && pend[d.id]) pend[d.id](d); else events.push(d); });
  await new Promise(r => ws.addEventListener('open', r));
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
  // No sound from automated runs (Kentaro, 2026-12-07): --mute-audio does not silence speechSynthesis on macOS, so speak() and
  // media play() are replaced before any page script runs; calls are kept in window.__silenced.
  await send('Page.addScriptToEvaluateOnNewDocument', { source: '(() => { try { const log = window.__silenced = []; if (window.speechSynthesis) { const s = window.speechSynthesis; s.speak = function (u) { log.push(["speak", u && u.text]); setTimeout(() => { try { u.dispatchEvent(new Event("end")); } catch (e) {} }, 0); }; } if (window.HTMLMediaElement) HTMLMediaElement.prototype.play = function () { log.push(["play", this.currentSrc || this.src]); return Promise.resolve(); }; } catch (e) {} })();' });
  const evalJS = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); return r.result?.result?.value ?? { error: r.result?.exceptionDetails?.exception?.description || JSON.stringify(r.result) }; };
  const shot = async (file) => { const s = await send('Page.captureScreenshot', { format: 'jpeg', quality: 60 }); fs.writeFileSync(file, Buffer.from(s.result.data, 'base64')); };
  return { send, evalJS, shot, events, close: () => { try { ws.close(); } catch {} chrome.kill(); } };
}
