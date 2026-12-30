"""Runs every check on the version in this folder and prints one line for each: its name, passed or failed, and what was measured.

  python3 tools/check-all.py results/               everything, about 2 to 3 hours. results/ gets the full list and the pictures of the screens
  python3 tools/check-all.py results/ --continue    goes on after a run that was stopped, as long as no file has changed since

The names (L1, N7, T6 ...) are those of the list "Step 4: autumn" in the design document. Checks a person has to do by looking are not here."""
import hashlib, json, os, re, subprocess, sys, threading, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); OUT = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith('--')), 'results')); os.makedirs(OUT, exist_ok=True)
MUST = {'L': 10, 'U': 5, 'H': 9, 'C': 13, 'S': 9, 'N': 17, 'O': 13, 'D': 8, 'R': 9, 'B': 6, 'T': 12}
EXPECT = [f'{g}{i}' for g, n in MUST.items() for i in range(1, n + 1)] + ['V3', 'V4', 'V5', 'V6', 'V8', 'V9', 'X5', 'X8', 'X9', 'X11', 'X13', 'E1', 'E2', 'E3', 'E4']
def version():
    """One name for exactly these files, whatever git thinks of them."""
    h = hashlib.sha256()
    for d, ds, fs in sorted(os.walk('.')):
        ds[:] = sorted(x for x in ds if x not in ('.git', '__pycache__'))
        for f in sorted(fs): h.update(os.path.join(d, f).encode()); h.update(open(os.path.join(d, f), 'rb').read())
    return h.hexdigest()[:12]
def git(*a): r = subprocess.run(['git', *a], capture_output=True, text=True); return r.stdout.strip() if r.returncode == 0 else ''
PARTS = [('build', ['tools/build.py', '--check']), ('pictures', ['tools/check-picture.py'])] + [(g, ['tools/check-seasons.py', g, OUT + '/']) for g in ('L', 'U', 'H', 'C', 'S', 'N', 'O', 'D', 'R', 'B', 'B5', 'T', 'X', 'V', 'E')] + [('older', ['tools/play-test.py', OUT + '/older/']), ('play verao', ['tools/play-all.py', '3', 'verao', OUT + '/levels/']), ('play outono', ['tools/play-all.py', '3', 'outono', OUT + '/levels/'])]
V = version(); LOG = f'{OUT}/parts.json'; done = {}
if '--continue' in sys.argv and os.path.exists(LOG):
    old = json.load(open(LOG)); done = old['parts'] if old['version'] == V else {}
    if not done: print('The files have changed since that run, so everything starts again.')
print(f'Version {V}' + (f', commit {git("rev-parse", "--short", "HEAD")} on {git("branch", "--show-current")}' + (' with changes that are not committed' if git('status', '--porcelain') else '') if git('rev-parse', 'HEAD') else ''), flush=True)
lock = threading.Lock()
def stream(parts):
    for name, cmd in parts:
        if name in done: continue
        t = time.time(); r = subprocess.run([sys.executable, *cmd], capture_output=True, text=True)
        with lock:
            done[name] = {'ok': r.returncode == 0, 'out': r.stdout + (r.stderr[-1500:] if r.returncode else ''), 'seconds': round(time.time() - t)}
            json.dump({'version': V, 'parts': done}, open(LOG, 'w')); print(f'  {name}: {done[name]["seconds"]} s' + ('' if r.returncode == 0 else '  (something failed)'), flush=True)
# the older checks mostly wait, so they run next to the others
side = threading.Thread(target=stream, args=([q for q in PARTS if q[0] == 'older'],)); side.start(); stream([q for q in PARTS if q[0] != 'older']); side.join()
lines = {}; last = lambda p: [x for x in done[p]['out'].strip().splitlines() if x.strip()][-1]
for name, p in done.items():
    if name in ('build', 'pictures', 'older') or name.startswith('play'): continue
    for l in p['out'].splitlines():
        m = re.match(r'(PASS|FAIL) ([A-Z]\d+|[A-Z]\d?)\. (.*)', l)
        if m: lines.setdefault(m[2], []).append((m[1], m[3]))
older = [l for l in done['older']['out'].splitlines() if l.startswith(('PASS ', 'FAIL '))]; played = [last('play verao'), last('play outono')]
lines['E1'] = [('PASS' if done['older']['ok'] else 'FAIL', f'The 38 older checks pass  [{last("older")}]')]
lines['T6'] = [('PASS' if done['play verao']['ok'] and done['play outono']['ok'] else 'FAIL', f'All levels of both seasons were played to the end with both sets of letters  [{" / ".join(played)}]')]
for n in EXPECT: lines.setdefault(n, [('FAIL', 'this check did not run')])
order = sorted(lines, key=lambda n: (EXPECT.index(n) if n in EXPECT else 999, n)); text = [f'Version {V}', '']
text += [f'{"PASS" if done[p]["ok"] else "FAIL"} {p}: {last(p)}' for p in ('build', 'pictures')] + ['']
text += [f'{a} {n}. {b}' for n in order for a, b in lines[n]] + ['', 'The older checks:'] + older
bad = [x for x in text if x.startswith('FAIL')]; text += ['', f'{sum(all(a == "PASS" for a, _ in lines[n]) for n in EXPECT)} of {len(EXPECT)} checks passed, {sum(l.startswith("PASS") for l in older)} of {len(older)} older checks' + (f'. Failed: {len(bad)} lines' if bad else '')]
same = version() == V; text += ['No file changed during the run.' if same else 'FAIL: files changed during the run.']
open(f'{OUT}/list.txt', 'w', encoding='utf8').write('\n'.join(text) + '\n'); print('\n'.join(text)); sys.exit(0 if not bad and same else 1)
