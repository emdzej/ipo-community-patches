# index.py <car file> <outdir>: INDEX.md rows for the built patches.
import json, sys
car, out = sys.argv[1:3]
for l in open(car, encoding='utf-8'):
    if not l.strip(): continue
    b, d = l.rstrip('\n').split('|')
    for lang, name in (('en', 'English'), ('pl', 'Polish (no diacritics)')):
        j = json.load(open(f'{out}/{b}.{lang}.json', encoding='utf-8'))
        print(f"| [{b}.{lang}.emdzej](patches/inpa/sgdat/{b}.{lang}.emdzej.patch.yaml) | `{j['original']['name']}` | {name} | cp1252 | {d}: {len(j['patches'])} UI strings + {len(j['headers'])} key labels / LINE names |")
