# check.py chunk.txt...: a translated chunk (chunk.S.tm / chunk.H.tm) covers every key, has 3 fields, ASCII-only EN/PL, short key labels.
import sys, re
bad = 0
def say(m):
    global bad; bad += 1; print(m)
for src in sys.argv[1:]:
    base = src[:-4]; inp = [l.rstrip('\n').split('\t') for l in open(src, encoding='utf-8') if l.strip()]
    for t in 'SH':
        want = [x for x in inp if x[0] == t]
        try: out = [l.rstrip('\n') for l in open(f'{base}.{t}.tm', encoding='utf-8') if l.strip()]
        except FileNotFoundError:
            if want: say(f'{base}.{t}.tm missing')
            continue
        if len(out) != len(want): say(f'{base}.{t}: {len(out)} lines, want {len(want)}')
        got = {}
        for i, l in enumerate(out):
            p = l.split('|')
            if len(p) != 3: say(f'{base}.{t}:{i+1} fields {len(p)}: {l}'); continue
            got[p[0].strip()] = p
            for j, lang in ((1, 'EN'), (2, 'PL')):
                if re.search(r'[^\x00-\x7f°]', p[j]): say(f'{base}.{t}:{i+1} non-ASCII {lang}: {p[j]}')
        for x in want:
            k = x[1].strip()
            if k not in got: say(f'{base}.{t} missing key: {x[1]!r}'); continue
            if t == 'H' and 'menu_item' in x[2]:
                for j, lang in ((1, 'EN'), (2, 'PL')):
                    if len(got[k][j].strip()) > max(10, len(k) + 2): say(f'{base}.H long {lang} key label ({len(got[k][j].strip())}): {k!r} -> {got[k][j]!r}')
print('check:', bad, 'problems')
sys.exit(1 if bad else 0)
