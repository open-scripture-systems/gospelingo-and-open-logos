"""Inline demo-data.json into the wheel template -> frontends/wheel/dist/index.html (one self-contained page)."""
import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tpl = open(os.path.join(root, 'frontends/wheel/template.html'), encoding='utf8').read()
data = open(os.path.join(root, 'frontends/demo-data.json'), encoding='utf8').read().replace('</', '<\\/')
out = os.path.join(root, 'frontends/wheel/dist/index.html')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf8').write(tpl.replace('/*DATA*/null', data))
print(out, os.path.getsize(out))
