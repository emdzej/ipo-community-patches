# Build EN / PL patch JSON from a ui-only+headers init (as JSON) and a TM module.
import json, re, sys, importlib.util
init, tmpath, lang, out = sys.argv[1:5]
spec = importlib.util.spec_from_file_location('tm', tmpath); tm = importlib.util.module_from_spec(spec); spec.loader.exec_module(tm)
col = {'en': 1, 'pl': 2}[lang]
def table(txt):
    t = {}
    for line in txt.strip('\n').split('\n'):
        p = line.split('|')
        if len(p) == 6: p = ['|'.join(p[0:2]), '|'.join(p[2:4]), '|'.join(p[4:6])]  # a '|' in every column
        assert len(p) == 3, line
        t[p[0].strip()] = p
    return t
S, H = table(tm.S), table(tm.H)
d = json.load(open(init))
def tr(v, t, what):
    k = v.strip()
    if k not in t: raise SystemExit(f'missing {what}: {v!r}')
    new = t[k][col]
    lead = v[:len(v) - len(v.lstrip())]; trail = v[len(v.rstrip()):]
    new = lead + new.strip() + trail if new.strip() else v
    if lang == 'pl' and re.search(r'[^\x00-\x7f°]', new): raise SystemExit(f'non-ASCII in PL: {new!r}')
    return new
patches = []
for p in d['patches']:
    n = tr(p['value'], S, 'string')
    if n != p['value']:
        patches.append({'index': p['index'], 'type': 'string', 'value': n, 'notes': (p.get('notes', '') + f"\nOriginal: {p['value']!r}").strip()})
headers = []
for h in d.get('headers', []):
    n = tr(h['value'], H, 'label')
    if n != h['value']:
        headers.append({'kind': h['kind'], 'parent': h['parent'], 'slot': h['slot'], 'value': n, 'notes': f"Original: {h['value']!r}"})
d['patches'], d['headers'] = patches, headers
json.dump(d, open(out, 'w'), ensure_ascii=False)
print(lang, len(patches), 'strings,', len(headers), 'labels')
