"""Plays every level of every season with both sets of letters, on the smallest iPhone screen, and measures on the way whether everything fits.
  python3 tools/play-all.py [number of phones at the same time] [folder for a picture of every arrival]
  python3 tools/play-all.py guarda viseu outono        only these districts, or only this season"""
import multiprocessing as mp
from phone import *
def play(f, stop, k, bad):
    """One level with one set of letters: words, picture, arrival."""
    fit = lambda where: bad.extend((stop['id'], k, where, x) for x in f.js(FIT))
    s = f.set(); assert s['letters'] == stop['sets'][k]['letters'], f'letters {s["letters"]}'; assert f.js("document.getElementById('name').textContent") == stop['name'], 'name'
    assert f.cur()['hints'] == HINTS, f'hints {f.cur()["hints"]}'; fit('words'); ws = list(f.words())
    for n, w in enumerate(ws):
        if n == len(ws) - 1: f.wait(700); fit('found')
        f.swipe(w, 260); got = [x[1] for x in f.cur()['found']]; assert plain(w) in got, f'{w} not accepted'
        if n < len(ws) - 1 and n % 3 == 0: f.p.wait_for_function("document.getElementById('msg').className==='mean'", timeout=5000); assert f.meaning() == [w, MEAN[w]], f'meaning of {w}: {f.meaning()}'
    f.wait(500); f.p.touchscreen.tap(190, 320); f.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); f.wait(500); fit('picture')
    assert f.js("document.getElementById('board').children.length") == season(stop)['frame'] ** 2, 'frame'; f.picture(); f.p.wait_for_function("document.getElementById('end').getAnimations().every(a=>a.playState==='finished')", timeout=9000); fit('arrival')      # measured when the text has slid into place
    got = f.js("[document.getElementById('et').textContent,document.getElementById('ef').textContent]"); assert got == [stop['title'], stop['fact']], f'arrival {got}'
    assert f.cur()['done'] and f.js("async s=>{const i=new Image();i.src=s;await i.decode();return i.naturalWidth}", stop['picture']) == 900, 'picture'
def onward(f, stop, nxt, where, shots=False):
    """The button after an arrival: the next level, over the map at the end of a district."""
    f.p.click('#next'); f.wait(500)
    if f.on() == 'map':
        f.wait(3000); t = f.text('#tell'); assert t.startswith('Próxima paragem: ' if nxt else 'Percorreste Portugal inteiro!'), t
        if shots: f.shot(where + '-map'); tap(f, stop['district']); assert f.js("document.querySelectorAll('#grid img').length") == season(stop)['levels'], 'pictures of the district'; f.shot(where + '-district'); f.p.click('#back'); f.wait(600)
        if nxt: f.p.click('#cont'); f.wait(600)
    if nxt: assert f.st()['cur'] == nxt['id'], f'next level {f.st()["cur"]}'
def worker(jobs, q):
    with sync_playwright() as p:
        br = None; n_ = 0
        while True:
            try: i = jobs.get(timeout=3)
            except Exception: break
            if n_ % 8 == 0:      # a browser that has played many levels gets slow
                if br: br.close()
                br = p.chromium.launch(executable_path=shutil.which('google-chrome') or None)
            n_ += 1; f = Phone(br, 375, 667, sharp=1)      # fewer dots to draw: three times as fast
            stop = STOPS[i]; bad = []; why = ''; mine = SUMMER if stop['season'] == 'verao' else [z for z in STOPS if z['season'] == stop['season']]; n = mine.index(stop); done = mine[:n] if stop['season'] == 'verao' else SUMMER + mine[:n]; nxt = mine[n + 1] if n + 1 < len(mine) else None; last = not nxt or nxt['district'] != stop['district']; where = f'{i:03}-{stop["id"]}'
            for tries in (1, 2):                                                    # a second try only for a phone that was too slow
                bad.clear(); why = ''
                try:
                    f.open(world(done, stop['id'])); f.p.click('#play'); f.wait(700); assert f.st()['cur'] == stop['id'], f'the button leads to {f.st()["cur"]}'
                    play(f, stop, 0, bad); f.shot(where); onward(f, stop, nxt, where, last)
                    if f.on() not in ('map', 'district'): f.p.click('#bMap'); f.wait(400)
                    if f.on() == 'district': f.p.click('#back'); f.wait(200)
                    tap(f, stop['district']); f.p.click(f'[data-i="{i}"]'); f.wait(800); f.p.click('#again'); f.p.wait_for_function("document.getElementById('app').dataset.phase==='words'&&!document.getElementById('map').classList.contains('open')"); f.wait(500); play(f, stop, 1, bad)
                    f.p.click('#next'); f.wait(500); assert f.on() == 'district', f'after a replay: {f.on()}'                      # and the button on the home screen leads to the level she had reached
                    if nxt: f.again(); f.p.click('#play'); f.wait(600); assert f.st()['cur'] == nxt['id'], f'after a replay the button leads to {f.st()["cur"]}'
                    break
                except Exception as e: why = f'{type(e).__name__}: {str(e).splitlines()[0]}'; f.shot(where + '-problem')
            f.c.close(); q.put((i, why, list(bad), list(errors))); errors.clear()
        if br: br.close()
ONLY = [a for a in sys.argv[1:] if a in {s['district'] for s in STOPS} | {z['id'] for z in SEASONS}]
if __name__ == '__main__':
    n = int(next((a for a in sys.argv[1:] if a.isdigit()), 3)); q = mp.Queue(); jobs = mp.Queue(); D = [a for a in ONLY if a not in {z['id'] for z in SEASONS}]; Z = [a for a in ONLY if a not in D]
    todo = [i for i, s in enumerate(STOPS) if (not D or s['district'] in D) and (not Z or s['season'] in Z)]; [jobs.put(i) for i in todo]; W = [mp.Process(target=worker, args=(jobs, q)) for _ in range(n)]; [w.start() for w in W]; wrong = 0
    for k in range(len(todo)):
        i, why, bad, err = q.get(timeout=600); no = bool(why or bad or err); wrong += no; print(f'{k + 1:3} of {len(todo)}  ' + ('FAIL ' if no else 'PASS ') + STOPS[i]['season'] + ' ' + STOPS[i]['name'] + (f'  {why} {bad[:4]} {err[:2]}' if no else ''), flush=True)
    [w.join() for w in W]; print(f'\n{len(todo) - wrong} of {len(todo)} levels can be played to the end with both sets of letters'); sys.exit(1 if wrong else 0)
