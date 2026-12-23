"""Plays every level twice, with both sets of letters, on the smallest iPhone screen, and measures on the way whether everything fits.
  python3 tools/play-all.py [number of phones at the same time] [folder for a picture of every arrival]
  python3 tools/play-all.py guarda viseu        only these districts"""
import multiprocessing as mp
from phone import *
def play(f, stop, k, bad):
    """One level with one set of letters: words, picture, arrival."""
    fit = lambda where: bad.extend((stop['id'], k, where, x) for x in f.js(FIT))
    s = f.set(); assert s['letters'] == stop['sets'][k]['letters'], f'letters {s["letters"]}'; assert f.js("document.getElementById('name').textContent") == stop['name'], 'name'
    fit('words'); ws = list(f.words())
    for n, w in enumerate(ws):
        if n == len(ws) - 1: f.wait(700); fit('found')
        f.swipe(w, 260); got = [x[1] for x in f.cur()['found']]; assert plain(w) in got, f'{w} not accepted'
        if n < len(ws) - 1 and n % 3 == 0: f.p.wait_for_function("document.getElementById('msg').className==='mean'", timeout=5000); assert f.meaning() == [w, MEAN[w]], f'meaning of {w}: {f.meaning()}'
    f.wait(500); f.p.touchscreen.tap(190, 320); f.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); f.wait(500); fit('picture'); f.picture(); fit('arrival')
    got = f.js("[document.getElementById('et').textContent,document.getElementById('ef').textContent]"); assert got == [stop['title'], stop['fact']], f'arrival {got}'
    assert f.cur()['done'] and f.js("async s=>{const i=new Image();i.src=s;await i.decode();return i.naturalWidth}", stop['picture']) == 900, 'picture'
def worker(first, last, q):
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=shutil.which('google-chrome') or None); f = Phone(br, 375, 667).go()
        blank = {'set': 0, 'done': False, 'found': [], 'placed': [], 'bonus': [], 'miss': {}, 'order': [], 'heat': 0, 'hints': 3, 'tip': None}
        f.write({'cur': STOPS[first]['id'], 'here': STOPS[first]['district'], 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {**{x['id']: {**blank, 'done': True} for x in STOPS[:first]}, STOPS[first]['id']: blank}}); f.p.reload(); f.wait(600)
        for i in range(first, last):
            stop = STOPS[i]; bad = []; why = ''
            try:
                play(f, stop, 0, bad); f.shot(f'{i:03}-{stop["id"]}'); f.p.click('#next'); f.wait(500); end = i + 1 == len(STOPS)
                if stop['place'] == 6:
                    f.wait(3200); t = f.js("document.getElementById('tell').textContent"); want = 'Percorreste Portugal inteiro!' if end else 'Próxima paragem: '; assert t.startswith(want), t; f.shot(f'{i:03}-map'); tap(f, stop['district']); bad.extend((stop['district'], 'district', x) for x in f.js(FIT)); f.shot(f'{i:03}-district')
                    if f.js("document.querySelectorAll('#grid img').length") != 6: bad.append((stop['district'], 'pictures missing'))
                    f.p.click('#back'); f.wait(200)
                    if not end: f.p.click('#cont'); f.wait(500)
                if not end: assert f.st()['cur'] == STOPS[i + 1]['id'], 'next level'
                big(f, i); f.p.click('#again'); f.wait(600); play(f, stop, 1, bad); f.p.click('#next'); f.wait(500)
                if not end:                                                      # back to the level she had reached
                    if f.js("document.getElementById('map').classList.contains('open')"): f.p.click('#cont'); f.wait(500)
                    assert f.st()['cur'] == STOPS[i + 1]['id'], 'back to the next level'
            except Exception as e:
                why = f'{type(e).__name__}: {str(e).splitlines()[0]}'; f.shot(f'{i:03}-problem'); n = min(i + 1, len(STOPS) - 1); w = f.st(); w.update(cur=STOPS[n]['id'], here=STOPS[n]['district']); w['stops'][stop['id']] = {**blank, 'done': True}; w['stops'][STOPS[n]['id']] = blank; f.write(w); f.p.reload(); f.wait(600)
            q.put((i, why, bad, list(errors))); errors.clear()
        br.close()
ONLY = [a for a in sys.argv[1:] if a in {s['district'] for s in STOPS}]
if __name__ == '__main__':
    n = int(next((a for a in sys.argv[1:] if a.isdigit()), 3)); q = mp.Queue(); D = [i for i, s in enumerate(STOPS) if s['place'] == 1] + [len(STOPS)]; cut = [D[round(j * (len(D) - 1) / n)] for j in range(n + 1)]; jobs = [*zip(cut, cut[1:])]
    if ONLY: jobs = [(a, b) for a, b in zip(D, D[1:]) if STOPS[a]['district'] in ONLY]
    total = sum(b - a for a, b in jobs); W = [mp.Process(target=worker, args=(a, b, q)) for a, b in jobs]; [w.start() for w in W]; wrong = 0
    for k in range(total):
        i, why, bad, err = q.get(timeout=300); wrong += bool(why or bad or err); print(f'{k + 1:3} of {total}  ' + ('PASS ' if not (why or bad or err) else 'FAIL ') + STOPS[i]['name'] + (f'  {why} {bad[:4]} {err[:2]}' if why or bad or err else ''), flush=True)
    [w.join() for w in W]; print(f'\n{total - wrong} of {total} levels can be played to the end with both sets of letters'); sys.exit(1 if wrong else 0)
