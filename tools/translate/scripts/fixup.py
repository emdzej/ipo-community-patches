# fixup.py <memory> chunk.tm...: review and consistency fixes, applied in place to the memory and the chunks.
# Every term fix goes here (never edit the memory by hand); rules must be safe to run again.
import re, sys
def fix(g, e, pl):
    if re.search(r'\b(HL|HR)\b', g): pl = re.sub(r'\bTL\b', 'LT', re.sub(r'\bTP\b', 'PT', pl))   # rear left/right: LT/PT
    if 'Hebelgeber' in g: pl = pl.replace('dzwigniowy', 'plywakowy')                               # fuel-level lever sender
    pl = pl.replace('EWS dziewiczy', 'EWS fabrycznie nowy')
    pl = re.sub(r'\bjoba\b|\bjobu\b|\bjoby\b', 'zadania', re.sub(r'\bjob\b', 'zadanie', pl))      # no "job" slang in Polish
    for a, b in (('Tryb tasmy', 'Tryb prod.'), ('tryb tasmy', 'tryb produkcyjny'),                  # Bandmode = production-line mode
                 ('Tr.tas.wyl', 'Tr.prod.wy'), ('Tr.tas.ust', 'Tr.prod.us'),
                 ('zmiennika', 'przemiennika'),                                                      # Wandler = przemiennik momentu
                 ('odciecia paliwa w hamowaniu', 'odciecia paliwa przy hamowaniu')):
        pl = pl.replace(a, b)
    for a, b in (('Band mode', 'Prod. mode'), ('band mode', 'production mode'), ('Band m.off', 'Prod.m.off'), ('Band m.set', 'Prod.m.set')):
        e = e.replace(a, b)
    return e, pl
n = 0
for f in sys.argv[1:]:
    out = []
    for l in open(f, encoding='utf-8'):
        p = l.rstrip('\n').split('|')
        if len(p) == 3 and not l.startswith('#'):
            e, pl = fix(*p)
            if (e, pl) != (p[1], p[2]): n += 1; l = '|'.join((p[0], e, pl)) + '\n'
        out.append(l)
    open(f, 'w', encoding='utf-8').writelines(out)
print('fixup:', n, 'entries changed')
