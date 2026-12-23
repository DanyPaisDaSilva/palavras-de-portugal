"""Proposes the letters and pieces for a new level. You choose the place, this does the rest.

  python3 tools/new-level.py 5-6 cartola bengala fitas doutor      level 5 or 6 in its district, with words that suit the place
  python3 tools/new-level.py 1                                     level 1, any letters
  python3 tools/new-level.py 1 --letters aberto marido             exactly these letters: first try, starting again

Prints both sets of letters, ready for content/levels.json. tools/build.py checks them again."""
import sys
from words import *
row, theme = sys.argv[1], sys.argv[2:]; used = {''.join(sorted(s['letters'])) for l in json.load(open('content/levels.json', encoding='utf8')) for s in l['sets']}
def good(p, row, s=False):
    z = ROWS[row]; key = ''.join(sorted(p.upper()))
    if len(p) != max(z) or ('s' in p and not s) or key in used or spare(p, z) < SPARE: return None
    empty, stuck = trial(p, z); return None if stuck > .05 else (empty, p)
first = [g for g in (good(plain(w), row, True) for w in theme if plain(w) in SHOW and proper(SHOW[plain(w)])) if g]
pool = {}
for p in sorted(SHOW, key=lambda p: -DICT[SHOW[p]][0]):                         # everyday base words, the most common first
    if len(p) in (6, 7) and DICT[SHOW[p]][0] >= 4 and proper(SHOW[p]): pool.setdefault(''.join(sorted(p)), p)
rows = ['1', '2-4', '5-6']; easier = rows[:rows.index(row) + 1]; seed = random.Random(' '.join([row] + theme))
def search(rs, most):
    ps = [p for p in pool.values() if any(len(p) == max(ROWS[r]) for r in rs)]; seed.shuffle(ps); out = []
    for p in ps:
        for r in rs[::-1]:
            g = good(p, r)
            if g and g[0] <= most: out.append((*g, r)); break
        if len(out) == 6: break
    return out
fixed = None
if '--letters' in theme:
    fixed = [(trial(p, ROWS[r])[0], p, r) for p in theme[1:] for r in [row if len(p) == max(ROWS[row]) else '1']]; a, b = fixed
elif first: a = (*min(first), row)
else: a = max(search([row], 9)); print('No theme word has enough everyday words, so the letters are neutral.' if theme else '', end='\n' if theme else '')
if not fixed: b = min(x for x in search(easier, a[0]) if len(set(x[1]) & set(a[1])) < 5)      # starting again: other letters, and never harder
def pieces(z, name):
    r = random.Random(name); want = [n for n, k in z.items() for _ in range(k)]
    while True:
        free = {(y, x) for y in range(6) for x in range(6)}; out = []; r.shuffle(want)
        for n in want:
            near = lambda c: [q for q in ((c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)) if q in free]
            s = [min(sorted(free), key=lambda c: (len(near(c)), r.random()))]
            while len(s) < n:
                f = [q for c in s for q in near(c) if q not in s]
                if not f: break
                s.append(r.choice(f))
            ys, xs = [c[0] for c in s], [c[1] for c in s]
            if len(s) < n or max(ys) - min(ys) > 2 or max(xs) - min(xs) > 2: break
            free -= set(s); out.append(s)
        else:
            if len({tuple(sorted((y - min(c[0] for c in s), x - min(c[1] for c in s)) for y, x in s)) for s in out}) == len(out):
                g = {c: 'ABCDEFGH'[i] for i, s in enumerate(sorted(out, key=lambda s: -len(s))) for c in s}; return ' '.join(''.join(g[y, x] for x in range(6)) for y in range(6))
def hints(p, z):                                                                 # the most common words, two or three more than there are pieces
    ps = sorted((q for q in everyday(p) if decent(SHOW[q])), key=lambda q: -DICT[SHOW[q]][0]); out = [SHOW[p]]
    for n, k in z.items():
        if n < max(z): out += [SHOW[q] for q in ps if len(q) == n and not (set(DICT[SHOW[q]][1]) and SHOW[q] not in MEAN)][:k + 3] or []
        have = [w for w in out if len(plain(w)) == n]; out += [SHOW[q] for q in ps if len(q) == n and SHOW[q] not in out][:max(0, k - len(have))]
    return ' '.join(sorted(out, key=len))
print(',\n'.join('   {"letters": "%s",\n    "grid": "%s",\n    "hints": "%s"}' % (p.upper(), pieces(ROWS[r], p), hints(p, ROWS[r])) for _, p, r in (a, b)))
for n, (e, p, r) in (('first try', a), ('starting again', b)): print(f'{n}: {SHOW[p]}, {spare(p, ROWS[r]):.1f} everyday words per piece, the simulated player leaves {e:.2f} pieces empty', file=sys.stderr)
