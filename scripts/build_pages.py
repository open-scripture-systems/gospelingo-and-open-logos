"""Inline JSON data into the Grammar Lens and Passage Workbench templates (one self-contained page each)."""
import os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name, data in (('highlight', 'passages.json'), ('guide', 'guides.json'), ('study', 'lexicon.json'), ('factbook', 'factbook.json'), ('browser', 'browser.json'), ('passage', 'passage-guides.json')):
    tpl = open(os.path.join(root, 'frontends', name, 'template.html'), encoding='utf8').read()
    d = open(os.path.join(root, 'frontends', data), encoding='utf8').read().replace('</', '<\\/')
    out = os.path.join(root, 'frontends', name, 'dist', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf8').write(tpl.replace('/*DATA*/null', d))
    print(out, os.path.getsize(out))
