"""Checks that every tile of a picture can be recognised, also in black and white. Needs: pip install pillow

  python3 tools/check-picture.py                        all pictures of the levels
  python3 tools/check-picture.py pictures/x.webp        one picture
  python3 tools/check-picture.py pictures/x.webp 7      a picture without a level yet, cut into 7 by 7"""
import json, os, sys
from PIL import Image, ImageChops, ImageStat
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLAIN, ALIKE, GREY = 12, 10, 12      # a tile needs this much variety, two tiles this much difference, and in black and white one tile of every piece this much variety (0 to 255)
def check(f, n, grids=(), say=True):
    im = Image.open(f).convert('RGB'); out = []; Z = 60
    if im.size[0] != im.size[1]: return ['is not square']
    im = im.resize((n * Z, n * Z), Image.LANCZOS); t = {(y, x): im.crop((x * Z, y * Z, x * Z + Z, y * Z + Z)) for y in range(n) for x in range(n)}
    small = {k: v.resize((12, 12), Image.BOX) for k, v in t.items()}; name = lambda k: f'row {k[0] + 1} column {k[1] + 1}'
    for k, v in t.items():
        s = max(ImageStat.Stat(v).stddev)
        if s < PLAIN: out.append(f'{name(k)} is almost plain ({s:.0f})')
    ks = list(small); near = []
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            d = sum(ImageStat.Stat(ImageChops.difference(small[a], small[b])).mean) / 3; near.append(d)
            if d < ALIKE: out.append(f'{name(a)} and {name(b)} look the same ({d:.0f})')
    grey = {k: ImageStat.Stat(v.convert('L')).stddev[0] for k, v in t.items()}; least = 255
    for nr, g in enumerate(grids):
        by = {}
        for y, r in enumerate(g.split()):
            for x, k in enumerate(r): by.setdefault(k, []).append((y, x))
        for k, c in by.items():
            m = max(grey[q] for q in c); least = min(least, m)
            if m < GREY: out.append(f'the piece at {name(c[0])} of letter set {nr + 1} is almost plain in black and white ({m:.0f})')
    if say: print(f'{f}: plainest tile {min(max(ImageStat.Stat(v).stddev) for v in t.values()):.0f}, most similar pair {min(near):.0f}' + (f', plainest piece in black and white {least:.0f}' if grids else ''))
    return out
if __name__ == '__main__':
    L = json.load(open('content/levels.json', encoding='utf8')); F = {s['id']: s['frame'] for s in json.load(open('content/seasons.json', encoding='utf8'))}; A = sys.argv[1:]; bad = 0
    todo = [(l['picture'], F[l.get('season', 'verao')], [s['grid'] for s in l['sets']]) for l in L if not A or l['picture'] in A] or [(A[0], int(A[1]) if len(A) > 1 else 6, [])]
    for q in todo:
        for p in check(*q): bad += 1; print('  PROBLEM:', p)
    print(f'{len(todo)} picture(s). ' + ('Every tile can be recognised.' if not bad else f'{bad} problem(s)')); sys.exit(1 if bad else 0)
