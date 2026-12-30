"""Breaks six rules on purpose, each in a copy of the game, and shows that a check notices it (P4 in the design document).

  python3 tools/check-the-checks.py [hints feathers lock sign grey old]"""
import os, re, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BREAK = {      # name: what goes wrong, file, right, wrong, the group of checks
    'hints': ('every puzzle starts with 3 hints instead of 2', 'game.js', 'HINTS=2;', 'HINTS=3;', 'D'),
    'feathers': ('every letter of a bonus word is a feather, instead of every two', 'game.js', 'pairs=w.length>>1', 'pairs=w.length', 'R'),
    'lock': ('autumn is open from the start', 'game.js', 'const isOpen=z=>z===SEASONS[0]||W.opened.includes(z.id)', "const isOpen=z=>z===SEASONS[0]||z.id==='outono'||W.opened.includes(z.id)", 'S'),
    'sign': ('the exclamation mark is missing', 'game.js', "const SIGN='<g ", "const SIGN='<g visibility=\"hidden\" ", 'N'),
    'grey': ('the pieces have their colours from the start', 'style.css', 'grayscale(1)', 'grayscale(0)', 'B'),
    'old': ('feathers from before the seasons are not halved', 'game.js', ':k>>1;d.v=3', ':k;d.v=3', 'O')}
want = [a for a in sys.argv[1:] if a in BREAK] or list(BREAK); missed = 0
for k in want:
    what, f, right, wrong, g = BREAK[k]; tmp = tempfile.mkdtemp(); site = os.path.join(tmp, 'palavras-de-portugal'); shutil.copytree(ROOT, site, ignore=shutil.ignore_patterns('.git', '__pycache__'))
    t = open(f'{site}/{f}', encoding='utf8').read(); assert t.count(right) >= 1, f'{f} has no "{right}" any more'; open(f'{site}/{f}', 'w', encoding='utf8').write(t.replace(right, wrong))
    b = subprocess.run([sys.executable, 'tools/build.py'], cwd=site, capture_output=True, text=True); assert b.returncode == 0, b.stdout[-500:]
    r = subprocess.run([sys.executable, 'tools/check-seasons.py', g], cwd=site, capture_output=True, text=True); red = re.findall(r'(?m)^FAIL ([A-Z]\d+)', r.stdout); green = len(re.findall(r'(?m)^PASS', r.stdout)); good = bool(red); missed += not good
    print(f'{"PASS" if good else "FAIL"} {k}: {what} -> {", ".join(red) or "nothing"} failed, {green} others in group {g} passed', flush=True); shutil.rmtree(tmp)
print(f'{len(want) - missed} of {len(want)} mistakes were noticed'); sys.exit(1 if missed else 0)
