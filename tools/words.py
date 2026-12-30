"""Everything the tools know about words: which ones are accepted, which ones are everyday words, and how hard a set of letters is."""
import collections, functools, gzip, json, math, os, random, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
problems = []; bad = problems.append
plain = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w) if not unicodedata.combining(c))
def lines(f):
    for l in open('content/' + f, encoding='utf8').read().splitlines():
        if l.strip() and not l.startswith('#'): yield l
def table(f, need):
    for l in lines(f):
        c = [x.strip() for x in l.split('|')]
        if len(c) < need or not all(c[:need]): bad(f'content/{f}: this line needs {need} parts between "|": {l}')
        else: yield c

# 1. what is known about words
DICT = {}                                            # word: how common, its verbs, its other kinds
for l in lines('dictionary.tsv'): w, z, v, o = l.split('\t'); DICT[w] = (float(z), v.split(',') if v else [], o)
SENSES = json.load(gzip.open('content/wiktionary.json.gz', 'rt', encoding='utf8'))
never, vulgar, first, daily, isverb = set(), set(), set(), set(), {}
for l in lines('words.txt'):
    l = l.split('#')[0].strip()
    if l[0] == '+': DICT.setdefault(l[1:].strip(), (9, [], 'hand'))
    elif l[0] == '-': never.add(l[1:].strip())
    elif l[0] == '=': first.add(l[1:].strip())
    elif l[0] == '!': vulgar.update(l[1:].split())
    elif l[0] == '*': daily.update(l[1:].split())
    elif '>' in l: w, v = l.split('>'); isverb[w.strip()] = v.strip()
    else: bad(f'content/words.txt: unknown line: {l}')
def based(word, words, f):                           # is the Wiktionary sense that a line is based on really there?
    if words == '-': return ''
    if words == '1913': return '1913'
    other, _, part = words.rpartition(': ') if ': ' in words else ('', '', words)
    s = next((g for _, _, g in SENSES.get(other or word, []) if part in g), None)
    if s is None: bad(f'content/{f}: Wiktionary has no sense with "{part}" for "{other or word}"')
    return s or ''
MEAN, HOW = {}, {}
for c in table('meanings.tsv', 3):
    if c[0] in MEAN: bad(f'content/meanings.tsv: "{c[0]}" is there twice')
    MEAN[c[0]] = c[2]; HOW[c[0]] = based(c[0], c[1], 'meanings.tsv')
GLOSS = {}
for c in table('verbs.tsv', 3): GLOSS[c[0]] = c[2]; based(c[0], c[1], 'verbs.tsv')
FIXED = {}
for l in lines('corrections.txt'):
    w, _, m = l.partition(':')
    if not m.strip(): bad(f'content/corrections.txt: write it as "word: meaning": {l}')
    FIXED[w.strip()] = m.strip()

# 2. the accepted words of each set of letters
def coarse(w):                                       # vulgar in every sense Wiktionary gives: not in this game
    if w in vulgar or vulgar & set(DICT[w][1]) or w.endswith('s') and w[:-1] in vulgar: return True
    s = SENSES.get(w); return bool(s) and w not in MEAN and all(re.search(r'vulgar|obscene|chulo|calão', t, re.I) for _, t, _ in s)
by = collections.defaultdict(list)
for w, (z, _, _) in DICT.items():
    if w not in never and not coarse(w): by[plain(w)].append(w)
SHOW = {p: max(ws, key=lambda w: (w in first, w in MEAN, DICT[w][0], w)) for p, ws in by.items()}
bits = lambda p: sum(1 << i for i in {ord(x) - 97 for x in p})
READY = [(bits(p), collections.Counter(p), p) for p in SHOW]
@functools.lru_cache(None)
def accepted(letters):
    have = collections.Counter(letters.lower()); no = ~bits(letters.lower())
    return tuple(p for b, c, p in READY if not b & no and len(p) <= len(letters) and all(have[x] >= n for x, n in c.items()))
def singular(p):                                     # the word a plural belongs to, if there is one
    if p.endswith('s') and len(p) > 3 and SHOW.get(p) not in MEAN:
        for q in (p[:-1], p[:-2] if p.endswith('es') else '', p[:-2] + 'm' if p.endswith('ns') else '', p[:-2] + 'l' if p.endswith('is') else '', p[:-1] + 'l' if p.endswith('is') else '', p[:-3] + 'ao' if p.endswith(('oes', 'aes')) else ''):
            if len(q) > 2 and q in SHOW: return q

def decent(w):                                       # fit to be a hint or the letters of a level: no sense at all is vulgar, not even a rare one
    return w not in ('peido', 'coirão', 'cio', 'parir', 'mera') and not any(re.search(r'vulgar|obscen|chulo|calão|tabu', t, re.I) for _, t, _ in SENSES.get(w, []))
def proper(w):                                       # a word on its own, not just a form of a verb or a name
    return decent(w) and (w in DICT[w][1] or bool(DICT[w][2]))

# 3. how hard a set of letters is. sizes: letters in a word -> how many pieces need such a word
EVERYDAY = 3.8                                       # this common or more. The list leans towards Brazil, so words.txt adds everyday words from Portugal
SPARE = 1.5                                          # everyday words for every piece
ROWS = {'1': {6: 1, 5: 2, 4: 5}, '2-4': {7: 1, 5: 1, 4: 6}, '5-6': {7: 1, 5: 5, 4: 1}}      # summer's difficulty table: level in the district
TABLE = {'verao': [(1, ROWS['1']), (4, ROWS['2-4']), (6, ROWS['5-6'])],                      # every season: up to this level in the district, these pieces
         'outono': [(1, {8: 1, 6: 1, 5: 3, 4: 5}), (4, {8: 1, 6: 1, 5: 7}), (7, {8: 1, 6: 3, 5: 3, 4: 2})],
         'inverno': [(1, {8: 1, 6: 1, 5: 7}), (5, {8: 1, 6: 3, 5: 3, 4: 2}), (8, {8: 1, 7: 1, 6: 2, 5: 2, 4: 3})],
         'primavera': [(2, {9: 1, 7: 1, 6: 2, 5: 4, 4: 4}), (6, {9: 1, 6: 5, 5: 5}), (9, {9: 1, 7: 3, 6: 2, 5: 2, 4: 3})]}
PASS = {'verao': .90, 'outono': .90, 'inverno': .85, 'primavera': .80}                       # so many games the player below must finish without starting again
ENOUGH = {'verao': 1.5, 'outono': 1, 'inverno': 1, 'primavera': 1}                           # everyday words for every piece
def row_of(season, place, number):                   # number: how many districts come before this one. The first two of a new season are the easiest
    rows = TABLE[season['id']]; k = 0 if season['id'] != 'verao' and number < 2 else next(i for i, (last, _) in enumerate(rows) if place <= last or i == len(rows) - 1); return k, rows[k][1]
@functools.lru_cache(None)
def everyday(letters): return [p for p in accepted(letters) if not singular(p) and (DICT[SHOW[p]][0] >= EVERYDAY or SHOW[p] in daily)]
def spare(letters, sizes):                           # everyday words per piece, for the word length where they are scarcest. The longest word is what hints are for
    have = collections.Counter(len(p) for p in everyday(letters)); return min(have[n] / k for n, k in sizes.items() if n < max(sizes))
def trial(letters, sizes, times=2000):
    """A player who overlooks a quarter of the everyday words, and finds one in ten of the others. Returns how many pieces stay empty
    on average, and how often more than 3 do, which is when 3 hints may not be enough."""
    known = set(everyday(letters)); words = [(len(p), .75 if p in known else .1) for p in accepted(letters) if len(p) > 3 and not singular(p)]; r = random.Random(letters); total = stuck = 0
    for _ in range(times):
        found = collections.Counter(n for n, c in words if r.random() < c); left = sum(max(0, k - found[n]) for n, k in sizes.items()); total += left; stuck += left > 3
    return total / times, stuck / times
SEES = {3: .65, 4: .65, 5: .5, 6: .38, 7: .28, 8: .2, 9: .12}                                # how often she finds an everyday word with so many letters ...
RARE = {3: .08, 4: .08, 5: .08, 6: .04, 7: .04, 8: .04, 9: .04}                              # ... and any other word
def plays(letters, sizes, feathers, times=2000):
    """A player from autumn on. She starts with 2 hints and an empty tail, every 2 letters of a bonus word are a feather, and a full tail is a hint.
    A missing word costs all the hints it takes until only 2 of its letters are hidden. Returns how often she finishes without starting again."""
    known = set(everyday(letters)); words = [(len(p), (SEES if p in known else RARE)[len(p)]) for p in accepted(letters) if not singular(p)]; r = random.Random(letters.lower()); good = 0
    for _ in range(times):
        found = [n for n, c in words if r.random() < c]; r.shuffle(found); need = dict(sizes); tail = 0
        for n in found:
            if not any(need.values()): break
            if need.get(n): need[n] -= 1
            else: tail += n // 2
        good += 2 + tail // feathers >= sum(k * (n - 3) for n, k in need.items())
    return good / times
