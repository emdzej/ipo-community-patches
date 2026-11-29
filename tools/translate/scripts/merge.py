# merge.py <memory> chunk.tm...: add the chunks' entries to the memory; an existing key keeps its translation.
import sys, importlib.util
mem, chunks = sys.argv[1], sys.argv[2:]
sp = importlib.util.spec_from_file_location('tm', mem); tm = importlib.util.module_from_spec(sp); sp.loader.exec_module(tm)
head = open(mem, encoding='utf-8').readline()
out, added, conf = {}, 0, 0
for t, base in (('S', tm.S), ('H', tm.H)):
    d = {}
    for l in base.strip('\n').split('\n'):
        d.setdefault(l.split('|')[0].strip(), l)
    for f in sorted(c for c in chunks if c.endswith(f'.{t}.tm')):
        for l in open(f, encoding='utf-8'):
            l = l.rstrip('\n')
            if not l.strip(): continue
            k = l.split('|')[0].strip()
            if k in d:
                if d[k].split('|')[1:] != l.split('|')[1:]: conf += 1
                continue
            d[k] = l; added += 1
    out[t] = d
with open(mem, 'w', encoding='utf-8') as f:
    f.write(head)
    for t in 'SH':
        f.write(f"{t} = r'''\n" + '\n'.join(out[t].values()) + "\n'''\n")
print('memory: S', len(out['S']), 'H', len(out['H']), '| added', added, '| differing duplicates (kept the memory\'s)', conf)
