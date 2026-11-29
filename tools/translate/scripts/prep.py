# prep.py <memory> <initdir> <outprefix> <chunksize> IPO...: unique strings/labels the memory lacks, with context, in chunks.
import json, sys, importlib.util
mem, initdir, pre, n, ipos = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5:]
sp = importlib.util.spec_from_file_location('tm', mem); tm = importlib.util.module_from_spec(sp); sp.loader.exec_module(tm)
def keys(t):  # same key rule as gen.py: a line with 6 fields has a '|' in every column
    out = set()
    for l in t.strip('\n').split('\n'):
        p = l.split('|')
        out.add(('|'.join(p[0:2]) if len(p) == 6 else p[0]).strip())
    return out
S, H = keys(tm.S), keys(tm.H)
s, h = {}, {}
for ipo in ipos:
    d = json.load(open(f'{initdir}/{ipo}.json'))
    for p in d['patches']:
        k = p['value'].strip()
        if k and k not in S and k not in s: s[k] = f"{ipo}: {(p.get('notes') or '').splitlines()[0] if p.get('notes') else ''}"
    for x in d.get('headers', []):
        k = x['value'].strip()
        if k and k not in H and k not in h: h[k] = f"{ipo}: {x['kind']} in {x['parent']}"
items = [('S', k, c) for k, c in s.items()] + [('H', k, c) for k, c in h.items()]
for i in range(0, len(items), n):
    with open(f'{pre}{i//n:02d}.txt', 'w', encoding='utf-8') as f:
        for t, k, c in items[i:i+n]: f.write(f'{t}\t{k}\t{c}\n')
print(len(s), 'strings', len(h), 'labels', (len(items)+n-1)//n, 'chunks')
