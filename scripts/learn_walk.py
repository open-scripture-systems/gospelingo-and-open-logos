"""Walk the learning app in a headless browser: onboarding, all of Reading lesson 1, all of Speaking lesson 1 with its
conversation, the script choice, Translating, the verifier page; in English and Japanese at 375 and 1280 wide, and larger
text once. Checks as it goes (sideways scroll, 44 pixel targets, state labels, what is saved, what the feedback form
receives) and saves screenshots. Silent: the browser is muted and speech only records its calls (scripts/quiet_browser.py).

    python3 scripts/learn_walk.py http://127.0.0.1:8795 OUT_DIR [en-375 ja-1280 ...]

Needs the built site served at the address (scripts/build_site.py --draft, then python3 -m http.server) and Playwright.
"""
import os, sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quiet_browser import launch, quiet

BASE = sys.argv[1].rstrip('/')
OUT = os.path.join(sys.argv[2], '')
os.makedirs(OUT, exist_ok=True)
only = sys.argv[3:]  # e.g. en-375
ORDER_JS = '''() => {
  const D = JSON.parse(document.getElementById('lr-data').textContent);
  const tiles = [...document.querySelectorAll('#lr-pool .ows-tile')].map(b => b.dataset.t);
  const key = a => a.slice().sort().join('|');
  const cands = [];
  D.verses.forEach(v => { const t = v.pieces.map(p => p.text); for (let i = 0; i + tiles.length <= t.length; i++) cands.push(t.slice(i, i + tiles.length)); });
  D.speaking.forEach(L => L.phrases.forEach(p => cands.push(p.parts.map(x => x[0]))));
  const hit = cands.find(c => c.length === tiles.length && key(c) === key(tiles));
  return hit || null; }'''
problems = []
def note(tag, msg):
    problems.append('%s: %s' % (tag, msg)); print('PROBLEM', tag, msg, flush=True)

def checks(page, tag, where):
    w = page.evaluate('() => [document.documentElement.scrollWidth, innerWidth]')
    if w[0] > w[1] + 1: note(tag, 'sideways scroll at %s: %s > %s' % (where, w[0], w[1]))
    small = page.evaluate('''() => [...document.querySelectorAll('#lr-app button, #lr-app a.ows-btn, #lr-app select, #lr-app a.ows-step, #lc-app button, #lc-app select, #lc-app summary')].filter(e => { const r = e.getBoundingClientRect(); if (!r.width) return false; const a = getComputedStyle(e, '::after'); const h = Math.max(r.height, parseFloat(a.height) || 0), wd = Math.max(r.width, parseFloat(a.width) || 0); return h < 43.5 || wd < 43.5; }).map(e => (e.id || e.className) + ' ' + Math.round(e.getBoundingClientRect().width) + 'x' + Math.round(e.getBoundingClientRect().height)).slice(0, 4)''')
    if small: note(tag, 'target under 44 at %s: %s' % (where, small))
    # on a phone nothing fixed in place may lie over a heading, a button or a link of the app
    over = page.evaluate('''() => { if (innerWidth > 600) return [];
      const fixed = [...document.querySelectorAll('body *')].filter(e => { const s = getComputedStyle(e); return s.position === 'fixed' && s.display !== 'none' && s.visibility !== 'hidden' && e.getBoundingClientRect().width > 0; });
      const out = [];
      document.querySelectorAll('#lr-app h2, #lr-app h3, #lr-app button, #lr-app a, #lr-app select, #lc-app h3, #lc-app button, #lc-app a, #lc-app summary, #lc-app select').forEach(t => {
        const r = t.getBoundingClientRect(); if (!r.width || !r.height) return;
        fixed.forEach(f => { if (f.contains(t)) return; const x = f.getBoundingClientRect();
          if (!(r.right <= x.left || r.left >= x.right || r.bottom <= x.top || r.top >= x.bottom)) out.push((f.className || f.tagName) + ' over ' + (t.id || t.className || t.tagName) + ' "' + t.textContent.trim().slice(0, 20) + '"'); }); });
      return out.slice(0, 3); }''')
    if over: note(tag, 'a fixed element lies over the app at %s: %s' % (where, over))
    if page.evaluate("() => { const f = document.querySelector('.owsfb-btn'); if (!f) return false; const fixed = getComputedStyle(f).position === 'fixed'; return innerWidth <= 600 ? fixed : !fixed; }"):
        note(tag, 'the Feedback button is fixed on a phone, or not fixed on a wide screen, at %s' % where)

def lesson(page, tag, shots, lang, width, maxsteps=120):
    seen = {'fb': False, 'build': False, 'conv': False, 'wrong': 0, 'right': 0, 'steps': 0, 'kinds': set()}
    for i in range(maxsteps):
        page.wait_for_timeout(120)
        if not page.query_selector('#lr-go'):
            break
        seen['steps'] += 1
        q = (page.inner_text('#lr-body .lr-q') if page.query_selector('#lr-body .lr-q') else '')
        checks(page, tag, 'step "%s"' % q[:40])
        btn = page.query_selector('#lr-go')
        if page.evaluate("() => [...document.querySelectorAll('.lr-chrome')].some(e => e.offsetParent)"): note(tag, 'the page lede or About shows inside a lesson')
        if page.query_selector('#lr-body .lr-gap'):
            seen['kinds'].add('gap')
            if not page.query_selector('#lr-body .lr-big.lr-latin .lr-gap'): note(tag, 'fill the gap is not in romaji for a romaji learner')
        if page.query_selector('#lr-pool'):
            seen['kinds'].add('order')
            order = page.evaluate(ORDER_JS)
            if not order: note(tag, 'no order found for tiles'); return seen
            if 'build' in shots and not seen['build'] and page.query_selector('#lr-body .lr-q') and ('Build' in q or '組み立て' in q):
                first = order[0]
                page.click('#lr-pool .ows-tile[data-t="%s"]' % first)
                page.screenshot(path=OUT + 'build-verse-%s-%s.png' % (lang, width)); seen['build'] = True
                page.click('#lr-ans .ows-tile[data-t="%s"]' % first)
            # keyboard for the first tile: focus and Enter
            for k, t in enumerate(order):
                loc = page.locator('#lr-pool .ows-tile[data-t="%s"]' % t).first
                if k == 0: loc.focus(); page.keyboard.press('Enter')
                else: loc.click()
            if btn.is_disabled(): note(tag, 'check still disabled after tiles')
            btn.click(); page.wait_for_timeout(250)
            if not page.query_selector('.ows-result.is-right'): note(tag, 'order judged wrong: %s' % q)
            else: seen['right'] += 1
            btn.click(); continue
        if page.query_selector('#lr-body .ows-choice'):
            conv = ('friend says' in q) or ('友だちが言います' in q)
            seen['kinds'].add('conversation' if conv else q[:24])
            if not btn.is_disabled(): note(tag, 'check enabled before a choice')
            if conv and 'conv' in shots and not seen['conv']:
                page.screenshot(path=OUT + 'speaking-conversation-%s-%s.png' % (lang, width)); seen['conv'] = True
            page.locator('#lr-body .ows-choice').first.click()
            btn.click(); page.wait_for_timeout(300)
            ok = bool(page.query_selector('.ows-result.is-right'))
            under = page.evaluate('''() => { const f = document.querySelector('.owsfb-btn'), b = document.getElementById('lr-go'); if (!f || !b) return false; const x = f.getBoundingClientRect(), y = b.getBoundingClientRect(); return !(y.right <= x.left || y.left >= x.right || y.bottom <= x.top || y.top >= x.bottom); }''')
            if under: note(tag, 'Continue sits under the Feedback button after a check')
            if not page.query_selector('.ows-result'): note(tag, 'no result note')
            seen['right' if ok else 'wrong'] += 1
            if 'fb' in shots and not seen['fb'] and not ok:
                page.screenshot(path=OUT + 'reading-feedback-%s-%s.png' % (lang, width)); seen['fb'] = True
            if not page.query_selector('.lr-foot .ows-state') or not page.query_selector('.lr-foot a[href*="check/?item="]'): note(tag, 'no state label or check link under a question')
            btn.click(); continue
        # an info step
        seen['kinds'].add('info')
        if not page.query_selector('.lr-foot .ows-state'): note(tag, 'no state label on info step: ' + q)
        btn.click()
    else:
        note(tag, 'lesson did not end in %d steps' % maxsteps)
    return seen

def run(lang, width):
    tag = '%s-%s' % (lang, width)
    with sync_playwright() as p:
        b = launch(p, ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        ctx = quiet(b.new_context(viewport={'width': width, 'height': 800}, permissions=['microphone']))
        page = ctx.new_page()
        page.on('pageerror', lambda e: note(tag, 'page error: %s' % e))
        page.on('console', lambda m: note(tag, 'console %s: %s' % (m.type, m.text)) if m.type == 'error' else None)
        q = '?lang=' + lang
        page.goto(BASE + '/learn/' + q); page.wait_for_selector('#lr-app .ows-choice'); page.wait_for_timeout(1200)
        page.screenshot(path=OUT + 'onboarding-1-%s-%s.png' % (lang, width)); checks(page, tag, 'onboarding 1')
        urdu = page.locator('#lr-app .ows-choice').nth(1); urdu.click(force=True)
        if urdu.get_attribute('aria-pressed') == 'true': note(tag, 'Urdu could be picked')
        for k in range(3):
            page.click('#lr-next'); page.wait_for_timeout(150); checks(page, tag, 'onboarding %d' % (k + 2))
            if k == 1:
                off = page.locator('#lr-app .ows-choice[aria-disabled="true"]').count()
                if off != 2: note(tag, 'expected two Bibles that cannot be picked, got %d' % off)
        page.click('#lr-next'); page.wait_for_timeout(300)
        if '#lesson/read-Gen.1.1' not in page.url: note(tag, 'first lesson did not start: ' + page.url)
        s = lesson(page, tag, ('fb', 'build'), lang, width)
        print(tag, 'reading 1:', {k: (sorted(v) if isinstance(v, set) else v) for k, v in s.items()}, flush=True)
        if not page.query_selector('#lr-app .lr-hear'): note(tag, 'reading end screen has no prayer prompt')
        page.screenshot(path=OUT + 'reading-end-%s-%s.png' % (lang, width)); checks(page, tag, 'reading end')
        page.goto(BASE + '/learn/' + q + '#home'); page.wait_for_selector('.ows-tracks'); page.wait_for_timeout(700)
        page.screenshot(path=OUT + 'home-%s-%s.png' % (lang, width), full_page=True); checks(page, tag, 'home')
        days = page.inner_text('.lr-status')
        if page.evaluate("() => [...document.querySelectorAll('.lr-chrome')].filter(e => e.offsetParent).length") < 2: note(tag, 'the lede and About are missing on the home')
        if not page.evaluate("() => { const b = document.querySelectorAll('.lr-status b')[1]; return !!b && +b.textContent >= 1; }"): note(tag, 'minutes show 0 after a finished lesson')
        if page.locator('.ows-state-checked').count(): note(tag, 'something on the home says checked')
        about = page.inner_text('.wrap')
        if not ('with the wording unchanged' in about or '言葉は変えていません' in about): note(tag, 'the About block lacks the sentence on the Bible text')
        print(tag, 'status:', days.replace('\n', ' | '), flush=True)
        st = page.evaluate("() => JSON.parse(localStorage.getItem('ows-learn'))")
        if not st['done'].get('read-Gen.1.1'): note(tag, 'reading lesson not saved as done')
        page.click('a[href="#reading"]'); page.wait_for_selector('.ows-steps'); checks(page, tag, 'reading track')
        if page.locator('.ows-step.is-done').count() != 1: note(tag, 'done mark missing on reading list')
        page.goto(BASE + '/learn/' + q + '#lesson/read-Gen.1.1'); page.wait_for_selector('#lr-body [data-say]')
        page.evaluate("() => { window.__spoken.length = 0; document.querySelectorAll('#lr-body [data-say]').forEach(b => { b.disabled = false; }); }")
        want = page.get_attribute('#lr-body [data-say]', 'data-say')
        page.click('#lr-body [data-say]')
        said = page.evaluate('() => window.__spoken')
        if said != [{'text': want, 'lang': 'ja-JP'}]: note(tag, 'Listen asked for %r, expected %r in ja-JP' % (said, want))
        if not page.evaluate('() => navigator.webdriver && /record|__spoken/.test(String(window.speechSynthesis.speak))'): note(tag, 'speech is not stubbed in this browser')
        page.goto(BASE + '/learn/' + q + '#speaking'); page.wait_for_selector('.ows-steps'); checks(page, tag, 'speaking track')
        page.locator('.ows-step').first.click(); page.wait_for_timeout(300)
        # change the script in the lesson bar: kanji with furigana, then hiragana, then back
        page.click('#lr-go'); page.wait_for_timeout(150)
        page.select_option('#lr-script', 'kanji'); page.wait_for_timeout(150)
        mode = page.evaluate("() => JSON.parse(localStorage.getItem('ows-learn')).setup.script")
        if mode != 'kanji': note(tag, 'script choice not saved')
        if page.locator('#lr-romaji').is_hidden(): note(tag, 'no romaji button in kanji mode')
        page.select_option('#lr-script', 'kana'); page.wait_for_timeout(150)
        page.click('#lr-romaji'); 
        if not page.locator('.lr-tap').first.is_visible(): note(tag, 'romaji did not show on tap')
        page.select_option('#lr-script', 'romaji'); page.wait_for_timeout(150)
        s = lesson(page, tag, ('conv',), lang, width)
        print(tag, 'speaking 1:', {k: (sorted(v) if isinstance(v, set) else v) for k, v in s.items()}, flush=True)
        if 'conversation' not in s['kinds']: note(tag, 'no conversation in speaking lesson 1')
        page.screenshot(path=OUT + 'speaking-end-%s-%s.png' % (lang, width)); checks(page, tag, 'speaking end')
        rec = page.query_selector('#lr-app [data-rec]')
        if not rec: note(tag, 'no record control on the speaking end screen')
        else:
            rec.click(); page.wait_for_selector('#lr-app [data-rec][aria-pressed="true"]', timeout=8000); page.wait_for_timeout(800); rec.click(); page.wait_for_timeout(700)
            if not page.evaluate("() => { const a = document.querySelector('#lr-app audio'); return !!a && a.src.indexOf('blob:') === 0 && !a.closest('[hidden]'); }"): note(tag, 'recording did not produce playback')
        # kanji mode shows ruby in a Reading lesson
        page.goto(BASE + '/learn/' + q + '#lesson/read-Jhn.3.16'); page.wait_for_selector('#lr-go')
        page.select_option('#lr-script', 'kanji'); page.wait_for_timeout(200)
        if page.locator('#lr-body ruby').count() < 1: note(tag, 'no furigana in kanji mode')
        page.screenshot(path=OUT + 'kanji-furigana-%s-%s.png' % (lang, width))
        page.select_option('#lr-script', 'romaji')
        # translating
        page.goto(BASE + '/learn/' + q + '#translating'); page.wait_for_selector('.ows-steps'); checks(page, tag, 'translating list')
        page.locator('.ows-step').first.click(); page.wait_for_selector('.lr-tr'); page.wait_for_timeout(300)
        page.fill('#lr-n1', '神さまは'); page.wait_for_timeout(100)
        page.screenshot(path=OUT + 'translating-%s-%s.png' % (lang, width), full_page=True); checks(page, tag, 'translating verse')
        if page.locator('.ows-meter').count(): note(tag, 'the meter is shown though measures are held back')
        page.click('#lr-send'); page.wait_for_timeout(400)
        v = page.evaluate("() => { const m = document.getElementById('owsfb-m'); return m ? m.value : null; }")
        if not v or '神さまは' not in v or 'Genesis 1:1' not in v: note(tag, 'feedback panel not prefilled: %r' % v)
        else: print(tag, 'suggestion text in the feedback panel:', v.replace('\n', ' / '), flush=True)
        page.screenshot(path=OUT + 'translating-send-%s-%s.png' % (lang, width))
        page.reload(); page.wait_for_selector('.lr-tr')
        if page.input_value('#lr-n1') != '神さまは': note(tag, 'what was written was not kept')
        # the verifier page, opened from an item
        page.goto(BASE + '/learn/check/' + q + '&item=phrase%3Akonnichiwa'); page.wait_for_selector('.lc-item[open]'); page.wait_for_timeout(900)
        checks(page, tag, 'verifier')
        if page.evaluate("() => [...document.querySelectorAll('.lc-chrome')].some(e => e.offsetParent)"): note(tag, 'the verifier lede shows in the single item view')
        page.click('.lc-item[open] [data-v="stiff"]'); page.fill('.lc-item[open] textarea', 'test comment')
        r = page.query_selector('.lc-item[open] [data-rec]'); 
        if not r: note(tag, 'no voice memo control')
        else:
            r.click(); page.wait_for_selector('.lc-item[open] [data-rec][aria-pressed="true"]', timeout=8000); page.wait_for_timeout(800); r.click(); page.wait_for_timeout(700)
            ok = page.evaluate("() => { const a = document.querySelector('.lc-item[open] [data-rec-save] a'); return !!a && a.href.indexOf('blob:') === 0 && /^check-phrase-konnichiwa\\./.test(a.getAttribute('download')) && !a.closest('[hidden]'); }")
            if not ok: note(tag, 'voice memo has no save link')
        page.screenshot(path=OUT + 'verifier-%s-%s.png' % (lang, width)); checks(page, tag, 'verifier open item')
        page.screenshot(path=OUT + 'verifier-full-%s-%s.png' % (lang, width), full_page=True)
        page.click('.lc-item[open] [data-send]'); page.wait_for_timeout(400)
        v = page.evaluate("() => { const m = document.getElementById('owsfb-m'); return m ? m.value : null; }")
        if not v or 'phrase:konnichiwa' not in v or 'Understandable but stiff' not in v or 'test comment' not in v: note(tag, 'verifier mark not in the feedback panel: %r' % v)
        n = page.locator('.lc-item').count()
        if n != 90: note(tag, 'verifier lists %d items, expected 90' % n)
        txt = page.inner_text('body')
        if '__' in txt: note(tag, 'visible text has a placeholder left')
        if lang == 'ja':
            page.goto(BASE + '/learn/' + q + '#home'); page.wait_for_selector('.ows-tracks'); page.wait_for_timeout(800)
            en = page.evaluate('''() => { const out = []; const w = document.createTreeWalker(document.querySelector('.wrap'), NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { const p = n.parentElement; if (!p || p.closest('script,style,noscript,[lang=en]') || !p.offsetParent) continue; const t = n.nodeValue.trim(); if (/[A-Za-z]{4}/.test(t) && !/[぀-ヿ㐀-鿿]/.test(t)) out.push(t.slice(0, 50)); } return out; }''')
            if en: note(tag, 'English left on the Japanese home: %s' % en[:6])
        if width == 375:
            page.goto(BASE + '/learn/' + q + '&text=large#home'); page.wait_for_selector('.ows-tracks'); page.wait_for_timeout(800)
            checks(page, tag, 'home, larger text'); page.screenshot(path=OUT + 'home-larger-text-%s-%s.png' % (lang, width), full_page=True)
            page.goto(BASE + '/learn/' + q + '&text=large#lesson/read-Rom.6.23'); page.wait_for_selector('#lr-go')
            for k in range(13):
                page.click('#lr-go'); page.wait_for_timeout(120)
                if page.query_selector('#lr-pool') or page.query_selector('#lr-body .ows-choice'):
                    checks(page, tag, 'lesson, larger text, step %d' % k)
                    if page.query_selector('#lr-body .ows-choice'):
                        page.locator('#lr-body .ows-choice').first.click()
            page.screenshot(path=OUT + 'lesson-larger-text-%s-%s.png' % (lang, width))
        if tag == 'en-375':  # dark mode, looked at by a person afterwards: the home and a Reading step
            dark = quiet(b.new_context(viewport={'width': 375, 'height': 800}, color_scheme='dark'))
            dp = dark.new_page()
            dp.goto(BASE + '/learn/?lang=en'); dp.wait_for_selector('#lr-app .ows-choice')
            for k in range(4): dp.click('#lr-next'); dp.wait_for_timeout(150)
            for k in range(5): dp.click('#lr-go'); dp.wait_for_timeout(150)
            dp.locator('#lr-body .ows-choice').first.click(); dp.click('#lr-go'); dp.wait_for_timeout(400)
            dp.screenshot(path=OUT + 'dark-reading-step-en-375.png')
            dp.goto(BASE + '/learn/?lang=en#home'); dp.wait_for_selector('.ows-tracks'); dp.wait_for_timeout(600)
            dp.screenshot(path=OUT + 'dark-home-en-375.png', full_page=True)
            dark.close()
        b.close()

for lang in ('en', 'ja'):
    for width in (375, 1280):
        if only and '%s-%s' % (lang, width) not in only: continue
        try: run(lang, width)
        except Exception as e: note('%s-%s' % (lang, width), 'walk stopped: %r' % e)
print('PROBLEMS: %d' % len(problems)); [print(' -', x) for x in problems]
