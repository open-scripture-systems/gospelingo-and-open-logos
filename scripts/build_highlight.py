"""Inline frontends/passages.json into the Grammar Lens template -> frontends/highlight/dist/index.html."""
import os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tpl = open(os.path.join(root, 'frontends/highlight/template.html'), encoding='utf8').read()
data = open(os.path.join(root, 'frontends/passages.json'), encoding='utf8').read().replace('</', '<\\/')
out = os.path.join(root, 'frontends/highlight/dist/index.html')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf8').write(tpl.replace('/*DATA*/null', data))
print(out, os.path.getsize(out))
