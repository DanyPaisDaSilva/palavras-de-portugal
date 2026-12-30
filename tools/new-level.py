"""Proposes the letters and pieces for a new level. You choose the place, this does the rest.

  python3 tools/new-level.py outono guarda 4 castanha muralha      autumn, level 4 of Guarda, with words that suit the place
  python3 tools/new-level.py verao faro 1                          summer, level 1 of Faro, any letters
  python3 tools/new-level.py outono guarda 4 --letters observar novidade      exactly these letters: first try, starting again

How hard the level has to be follows from the season, the district and the place in the district (TABLE in tools/words.py).
Prints both sets of letters, ready for content/levels.json. tools/build.py checks them again."""
import sys
from words import *
if len(sys.argv) < 4 or not sys.argv[3].isdigit(): sys.exit(__doc__)
SEASONS = {z['id']: z for z in json.load(open('content/seasons.json', encoding='utf8'))}; name, district, place = sys.argv[1], sys.argv[2], int(sys.argv[3]); theme = sys.argv[4:]
if name not in SEASONS or district not in SEASONS[name]['route'] or not 1 <= place <= SEASONS[name]['levels']: sys.exit(f'No level {place} of {district} in {name}. Seasons: {", ".join(SEASONS)}. Districts: {", ".join(SEASONS["verao"]["route"])}.')
Z = SEASONS[name]; N = Z['frame']; rows = [z for _, z in TABLE[name]]; row, _ = row_of(Z, place, Z['route'].index(district))
used = {''.join(sorted(s['letters'])) for l in json.load(open('content/levels.json', encoding='utf8')) for s in l['sets']}
def share(p, z): return plays(p, z, Z['feathers'], 600)                         # how often the simulated player finishes
def good(p, k, s=False):
    z = rows[k]; key = ''.join(sorted(p.upper()))
    if len(p) != max(z) or ('s' in p and not s) or key in used or spare(p, z) < ENOUGH[name]: return None
    v = share(p, z); return (v, p, k) if v >= PASS[name] else None
pool = {}
for p in sorted(SHOW, key=lambda p: -DICT[SHOW[p]][0]):                         # everyday base words, the most common first
    if len(p) in {max(z) for z in rows} and DICT[SHOW[p]][0] >= 3.6 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)), p)
seed = random.Random(' '.join([name, district, str(place)] + theme))
def search(ks, easiest=0, unlike=()):
    ps = list(pool.values()); seed.shuffle(ps); out = []
    for p in ps:
        if p in unlike: continue
        g = next((g for k in ks for g in [good(p, k, True)] if g and g[0] >= easiest), None)
        if g: out.append(g)
        if len(out) == 6: break
    return out
if '--letters' in theme:
    a, b = [(share(plain(w), rows[row]), plain(w), row) for w in theme[theme.index('--letters') + 1:]][:2]
else:
    first = [g for w in theme if plain(w) in SHOW and proper(SHOW[plain(w)]) for g in [good(plain(w), row, True)] if g]
    if theme and not first: print('No theme word has the right length and enough everyday words, so the letters are neutral.\n')
    a = max(first or search([row])); back = search(range(row, -1, -1), a[0], (a[1],)) or search(range(row, -1, -1), 0, (a[1],)); b = min(back, key=lambda g: len(set(g[1]) & set(a[1])))      # starting again: other letters, and not harder
def pieces(z, seed_):
    r = random.Random(seed_); want = [n for n, k in z.items() for _ in range(k)]
    while True:
        free = {(y, x) for y in range(N) for x in range(N)}; out = []; r.shuffle(want)
        for n in want:
            near = lambda c: [q for q in ((c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)) if q in free]
            s = [min(sorted(free), key=lambda c: (len(near(c)), r.random()))]
            while len(s) < n:
                ys, xs = [c[0] for c in s], [c[1] for c in s]; f = [q for c in s for q in near(c) if q not in s and max(ys + [q[0]]) - min(ys + [q[0]]) < 3 and max(xs + [q[1]]) - min(xs + [q[1]]) < 3]
                if not f: break
                s.append(r.choice(f))
            if len(s) < n: break
            free -= set(s); out.append(s)
        else:
            if len({tuple(sorted((y - min(c[0] for c in s), x - min(c[1] for c in s)) for y, x in s)) for s in out}) == len(out):
                g = {c: 'ABCDEFGHIJKL'[i] for i, s in enumerate(sorted(out, key=lambda s: -len(s))) for c in s}; return ' '.join(''.join(g[y, x] for x in range(N)) for y in range(N))
def hints(p, z):                                                                 # the most common words, two or three more than there are pieces
    ps = sorted((q for q in everyday(p) if decent(SHOW[q])), key=lambda q: -DICT[SHOW[q]][0]); out = [SHOW[p]]
    for n, k in z.items():
        if n < max(z): out += [SHOW[q] for q in ps if len(q) == n and not (set(DICT[SHOW[q]][1]) and SHOW[q] not in MEAN)][:k + 3]
        have = [w for w in out if len(plain(w)) == n]; out += [SHOW[q] for q in ps if len(q) == n and SHOW[q] not in out][:max(0, k - len(have))]
    return ' '.join(sorted(out, key=len))
print(',\n'.join('   {"letters": "%s",\n    "grid": "%s",\n    "hints": "%s"}' % (p.upper(), pieces(rows[k], p), hints(p, rows[k])) for _, p, k in (a, b)))
for n, (v, p, k) in (('first try', a), ('starting again', b)): print(f'{n}: {SHOW[p]}, {spare(p, rows[k]):.1f} everyday words for each piece, the simulated player finishes {v:.0%}', file=sys.stderr)
