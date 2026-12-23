"""Checks that every tile of a picture can be recognised. Needs: pip install pillow

  python3 tools/check-picture.py                 all pictures of the levels
  python3 tools/check-picture.py picture.jpg     one picture"""
import json, os, sys
from PIL import Image, ImageChops, ImageStat
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLAIN, ALIKE = 12, 10          # a tile needs this much variety, and two tiles this much difference (0 to 255)
def check(f):
    im = Image.open(f).convert('RGB'); out = []
    if im.size[0] != im.size[1]: return ['is not square']
    im = im.resize((360, 360), Image.LANCZOS); t = {(y, x): im.crop((x * 60, y * 60, x * 60 + 60, y * 60 + 60)) for y in range(6) for x in range(6)}
    small = {k: v.resize((12, 12), Image.BOX) for k, v in t.items()}; name = lambda k: f'row {k[0] + 1} column {k[1] + 1}'
    for k, v in t.items():
        s = max(ImageStat.Stat(v).stddev)
        if s < PLAIN: out.append(f'{name(k)} is almost plain ({s:.0f})')
    ks = list(small); near = []
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            d = sum(ImageStat.Stat(ImageChops.difference(small[a], small[b])).mean) / 3; near.append(d)
            if d < ALIKE: out.append(f'{name(a)} and {name(b)} look the same ({d:.0f})')
    print(f'{f}: plainest tile {min(max(ImageStat.Stat(v).stddev) for v in t.values()):.0f}, most similar pair {min(near):.0f}'); return out
bad = 0
for f in sys.argv[1:] or [l['picture'] for l in json.load(open('content/levels.json', encoding='utf8'))]:
    for p in check(f): bad += 1; print('  PROBLEM:', p)
print('Every tile can be recognised.' if not bad else f'{bad} problem(s)'); sys.exit(1 if bad else 0)
