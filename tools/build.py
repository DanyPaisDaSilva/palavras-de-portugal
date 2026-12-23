"""Prepares all the content of the game, and stops with a clear message when something is wrong.

  python3 tools/build.py            writes levels.js, meanings.js, sw.js and content/sources.txt
  python3 tools/build.py --check    changes nothing, only says whether everything is fine and up to date

Needs only Python 3. What you change by hand is in content/: levels.json, meanings.tsv, verbs.tsv, words.txt and corrections.txt."""
import collections, hashlib, json, os, sys
from words import *
CHECK = '--check' in sys.argv
WIDEST = 42      # letters in one line on the smallest iPhone; the play test measures the real width
CORE = ['index.html', 'style.css', 'map.js', 'levels.js', 'meanings.js', 'game.js', 'manifest.webmanifest', 'fonts/baloo-2-latin-600-normal.woff2',
        'fonts/baloo-2-latin-700-normal.woff2', 'fonts/baloo-2-latin-800-normal.woff2', 'icons/icon-180.png', 'icons/icon-192.png', 'icons/icon-512.png']
# 3. the levels
def shapes(name, grid):
    rows = grid.split(); at = {}
    if len(rows) != 6 or any(len(r) != 6 for r in rows): bad(f'{name}: the grid must have 6 rows of 6'); return []
    for y, r in enumerate(rows):
        for x, k in enumerate(r): at.setdefault(k, []).append((y, x))
    seen = set()
    for k, cells in at.items():
        y0 = min(y for y, _ in cells); x0 = min(x for _, x in cells); s = tuple(sorted((y - y0, x - x0) for y, x in cells))
        if any(y > 2 or x > 2 for y, x in s): bad(f'{name}: piece {k} is larger than 3 by 3')
        if s in seen: bad(f'{name}: two pieces have the same shape')
        seen.add(s); todo, got = [cells[0]], {cells[0]}
        while todo:
            y, x = todo.pop()
            for n in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if n in cells and n not in got: got.add(n); todo.append(n)
        if len(got) != len(cells): bad(f'{name}: piece {k} is in two parts')
    return [len(c) for c in at.values()]
LEVELS = json.load(open('content/levels.json', encoding='utf8')); used = {}; report = []
JOURNEY = json.load(open('content/journey.json', encoding='utf8')); order = [d['id'] for d in JOURNEY]
for l in LEVELS:
    if l.get('district') not in order or l.get('place') not in range(1, 7): bad(f'{l["name"]}: needs a district from content/journey.json and a place from 1 to 6')
if not problems: LEVELS.sort(key=lambda l: (order.index(l['district']), l['place']))
if len({(l.get('district'), l.get('place')) for l in LEVELS}) != len(LEVELS): bad('two levels have the same place in a district')
if len({l['id'] for l in LEVELS}) != len(LEVELS): bad('two levels have the same id')
for lv in LEVELS:
    if not os.path.exists(lv['picture']): bad(f'{lv["name"]}: the picture {lv["picture"]} is missing')
    if len(lv['sets']) != 2: bad(f'{lv["name"]}: needs two sets of letters')
    for s in lv['sets']:
        name = f'{lv["name"]} {s["letters"]}'; ps = accepted(s['letters']); plural = {p: singular(p) for p in ps}
        words = [SHOW[p] for p in ps if not plural[p]]; plurals = {p: SHOW[q] for p, q in plural.items() if q}
        hints = s['hints'].split(); size = collections.Counter(shapes(name, s['grid'])); have = collections.Counter(len(h) for h in hints)
        for h in hints:
            if not decent(h): bad(f'{name}: "{h}" is not fit to be a hint')
            if h not in words: bad(f'{name}: the hint "{h}" is not an accepted word')
        for n, k in size.items():
            if have[n] < k: bad(f'{name}: the puzzle needs {k} hint words with {n} letters, there are {have[n]}')
        if size:
            row = next((r for r, z in ROWS.items() if z == dict(size)), None); s['spare'] = spare(s['letters'], size); s['empty'], stuck = trial(s['letters'], size)
            if row is None: bad(f'{name}: the piece sizes are not in the difficulty table')
            if s['spare'] < SPARE: bad(f'{name}: only {s["spare"]:.1f} everyday words for each piece, it needs {SPARE}')
            if stuck > .05: bad(f'{name}: the simulated player got stuck in {stuck:.0%} of the games')
        s['words'] = ' '.join(sorted(words, key=lambda w: (len(w), w)))
        if plurals: s['plurals'] = ' '.join(f'{SHOW[p]}={q}' for p, q in sorted(plurals.items()))
        for w in words: used[w] = 1
        report.append(f'{name:18} {len(words):3} words, pieces ' + ' '.join(f'{k}×{n}' for n, k in sorted(size.items())) + (f', {s["spare"]:.1f} everyday words per piece, {s["empty"]:.1f} pieces left empty by the simulated player' if 'spare' in s else ''))
    a, c = (lv['sets'] + [{}, {}])[:2]
    if 'empty' in a and 'empty' in c and c['empty'] > a['empty'] + .05: bad(f'{lv["name"]}: starting again is harder than the first try ({c["empty"]:.2f} against {a["empty"]:.2f} empty pieces)')

# 4. their meanings
def verb(w):
    vs = DICT[w][1]
    return isverb.get(w) or (max(vs, key=lambda v: (plain(v)[:2] == plain(w)[:2], -vs.index(v))) if vs else None)
OUT, look = {}, []; count = collections.Counter()
for w in sorted(used, key=lambda w: (plain(w), w)):
    v = verb(w)
    if w in FIXED: OUT[w] = FIXED[w]; count['corrected'] += 1
    elif w in MEAN:
        OUT[w] = MEAN[w]; src = HOW[w]; count['written for the game' if not src else 'from the 1913 dictionary' if src == '1913' else 'from Wiktionary'] += 1
        look.append((0 if not src else 1, w, OUT[w], 'Cândido de Figueiredo, 1913' if src == '1913' else 'Wikcionário: ' + src))
    elif v and v != w:                               # an infinitive needs a real meaning
        OUT[w] = f'forma do verbo {v}' + (f' ({GLOSS[v]})' if v in GLOSS else ''); count['verb forms'] += 1
    else:
        bad(f'"{w}" has no meaning. Add a line to content/meanings.tsv. Wiktionary says: ' + (' / '.join(g[:70] for _, _, g in SENSES.get(w, [])[:4]) or 'nothing')); continue
    if len(OUT[w]) > WIDEST: bad(f'"{w}": the meaning has {len(OUT[w])} letters, at most {WIDEST} fit on one line: {OUT[w]}')
for w in FIXED:
    if w not in used: print(f'note: content/corrections.txt has "{w}", which no level uses')

if problems:
    print('\n'.join('PROBLEM: ' + p for p in problems)); print(f'\n{len(problems)} problem(s). Nothing was written.'); sys.exit(1)

# 5. the files for the phone
js = lambda x: json.dumps(x, ensure_ascii=False)
new = {'levels.js': '/* Made by tools/build.py: change content/levels.json, not this file. */\n/* the districts in the order of the journey */\nconst DISTRICTS = [\n' + ',\n'.join('  { ' + ', '.join(f'{k}: {js(d[k])}' for k in ('id', 'name', 'at', 'done')) + ' }' for d in JOURNEY) + '\n];\nconst STOPS = [\n' + ',\n'.join(
    '{ id: %s, district: %s, place: %s, name: %s, title: %s, picture: %s,\n  fact: %s,\n  sets: [\n' % tuple(js(l[k]) for k in ('id', 'district', 'place', 'name', 'title', 'picture', 'fact')) + ',\n'.join('    { ' + ',\n      '.join(f'{k}: {js(s[k])}' for k in ('letters', 'grid', 'hints', 'words', 'plurals') if k in s) + ' }' for s in l['sets']) + '\n  ] }' for l in LEVELS) + '\n];\n',
  'meanings.js': '/* Made by tools/build.py: change content/corrections.txt, not this file.\n   Meanings adapted (shortened and simplified) from Wikcionário, the Portuguese Wiktionary, by its authors:\n   https://pt.wiktionary.org (each word has its own page there). Licence of this file: CC BY-SA 4.0,\n   https://creativecommons.org/licenses/by-sa/4.0/ */\nconst MEANINGS = {\n' + ',\n'.join(f'{js(w)}: {js(m)}' for w, m in OUT.items()) + '\n};\n'}
finger = lambda f: hashlib.sha256(new[f].encode() if f in new else open(f, 'rb').read()).hexdigest()[:16]
files = {f: finger(f) for f in CORE + [l['picture'] for l in LEVELS]}
new['sw.js'] = open('tools/sw.template.js', encoding='utf8').read().replace('__FILES__', json.dumps(files, indent=2))
new['content/sources.txt'] = 'Where every meaning comes from. Nobody has to read this. To change a meaning, write "word: new meaning" in content/corrections.txt.\n' + ''.join(
    f'\n== {h} ==\n' + ''.join(f'{w}: {m}\n' + (f'      {s}\n' if i else '') for k, w, m, s in look if k == i) for i, h in enumerate(['Written for the game, everyday words without a good entry', 'Based on a dictionary']))
old = {f: open(f, encoding='utf8').read() if os.path.exists(f) else '' for f in new}; stale = [f for f in new if new[f] != old[f]]
print('\n'.join(report)); print(f'{len(OUT)} different words: ' + ', '.join(f'{n} {k}' for k, n in count.items()))
print(f'{len(files)} files on the phone, {sum(len(new[f].encode()) if f in new else os.path.getsize(f) for f in files) / 1024:.0f} KB')
if CHECK:
    print('Not up to date, run python3 tools/build.py: ' + ', '.join(stale) if stale else 'Everything is fine and up to date.'); sys.exit(1 if stale else 0)
for f in stale: open(f, 'w', encoding='utf8', newline='\n').write(new[f])
print('Written: ' + (', '.join(stale) or 'nothing, everything was up to date'))
