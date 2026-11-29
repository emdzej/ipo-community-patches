# menufix.py <patch.json> <en|pl> <menu_short.txt>: shorter text for function-key labels (kind menu_item) only.
# The same German is often also a LINE name, which keeps the memory's longer text.
import json, sys
f, lang, short = sys.argv[1:4]; col = {'en': 1, 'pl': 2}[lang]
t = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(short, encoding='utf-8') if l.strip() and not l.startswith('#')}
d = json.load(open(f, encoding='utf-8')); n = 0
for h in d.get('headers', []):
    orig = h['notes'].split("Original: ", 1)[1].strip("'\"")
    k = orig.strip()
    if h['kind'] == 'menu_item' and k in t:
        lead = orig[:len(orig) - len(orig.lstrip())]; trail = orig[len(orig.rstrip()):]
        new = lead + t[k][col] + trail
        if new != h['value']: h['value'] = new; n += 1
json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
if n: print(lang, 'short key labels:', n)
