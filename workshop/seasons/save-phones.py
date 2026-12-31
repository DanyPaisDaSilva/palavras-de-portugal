"""Really plays the version that was online on 30 December 2026 and saves the progress for the test phones."""
import sys; sys.argv = [sys.argv[0]]; sys.path.insert(0, '/home/claude/online/palavras-de-portugal/tools')
from phone import *
import time
TO = '/home/claude/work/seasons/phones/'
def keep(f, name):
    d = f.js("()=>Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)]))"); json.dump(d, open(TO + name + '.json', 'w'), ensure_ascii=False)
    w = f.st(); print('SAVED', name, sum(bool(q.get('done')) for q in w['stops'].values()), 'finished, cur', w['cur'], 'tail', w['tail'], 'sound', w['sound'], 'found', len(w['stops'][w['cur']]['found']), 'hints', w['stops'][w['cur']]['hints'], flush=True)
def swipe(f, w): f.swipe(w, 240)
def finish(f, words):
    for w in words: swipe(f, w)
    for k in range(3):                                 # a swipe that the rooster's show swallowed is made again
        f.wait(500); got = [x[1] for x in f.cur()['found']]; miss = [w for w in f.words() if plain(w) not in got] if len(got) < len(f.cells()) else []
        if not miss: break
        f.wait(3500); [swipe(f, w) for w in miss]
    f.wait(450); f.p.touchscreen.tap(190, 320)
    f.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); f.wait(450); f.picture()
def onward(f):
    f.p.click('#next'); f.wait(400)
    if f.js("document.getElementById('map').classList.contains('open')"): f.wait(300); f.p.click('#cont') if f.js("getComputedStyle(document.getElementById('cont')).display!=='none'") else None; f.wait(400)
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=shutil.which('google-chrome') or None); f = Phone(br, 390, 797, accept_downloads=True); f.p.goto(URL); f.wait(600); t0 = time.time(); LAST = TO + 'last.json'; begin = 0
    if os.path.exists(LAST):
        d = json.load(open(LAST)); f.js("d=>{localStorage.clear();for(const k in d)localStorage.setItem(k,d[k])}", d); f.p.reload(); f.wait(700); begin = next(i for i, q in enumerate(STOPS) if q['id'] == f.st()['cur']); print('goes on at', begin, flush=True)
    f.p.click('#cont'); f.wait(600)
    for i, stop in enumerate(STOPS):
        if i < begin: continue
        json.dump(f.js("()=>Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)]))"), open(LAST, 'w'), ensure_ascii=False)
        assert f.st()['cur'] == stop['id'], (f.st()['cur'], stop['id'])
        ws = list(f.words())
        if i == 3: keep(f, 'three')                       # three finished, the fourth only opened
        if i == 5: keep(f, 'five')                        # five finished
        if i == 10:
            for w in ws[:3]: swipe(f, w)
            f.wait(900); keep(f, 'MIDDLE'); ws = ws[3:]
        if i == 60:
            f.p.click('#hint'); f.wait(700)
            for w in ws[:2]: swipe(f, w)
            b = next(w for w in f.set()['words'].split() if len(w) == 3); f.swipe(b, 1500); keep(f, 'HALF'); ws = ws[2:]
        if i == 119:
            f.wait(300); keep(f, 'ALMOST')
            # 8 letters in the tail: a word of 3 and a word of 5 letters when no piece needs them any more
            five = [w for w in ws if len(w) == 5]; [swipe(f, w) for w in five]; used = set(five)
            have = f.st()['tail']; accepted_ = f.set()['words'].split(); pick = []
            want = (8 - have) % 9; three = [w for w in accepted_ if len(w) == 3]; more5 = [w for w in accepted_ if len(w) == 5 and w not in used]
            plan = {5: [5], 8: [3, 5], 2: [3, 3, 5]}[want]
            for n in plan: w = (three if n == 3 else more5).pop(); f.swipe(w, 1500); pick.append(w)
            print('bonus words', pick, 'tail', f.st()['tail'], flush=True); ws = [w for w in ws if w not in used]
        if i % 7 == 2 and i not in (60, 119):              # now and then a bonus word, as she does
            b = next((w for w in f.set()['words'].split() if len(w) == 3), None)
            if b: f.swipe(b, 900 if f.st()['tail'] < 6 else 5500)
        finish(f, ws)
        if i % 10 == 0: print(i, stop['id'], round(time.time() - t0), 's', flush=True)
        if i == 59:                                        # an empty tail before the 61st level, so 3 letters are there afterwards
            pass
        if i < 119: onward(f)
    f.p.click('#next'); f.wait(3500); f.shot('x') if OUT else None
    f.p.click('#back') if f.js("getComputedStyle(document.getElementById('back')).display!=='none'") else None
    f.js("document.getElementById('bSound').onclick()"); f.wait(300); keep(f, 'DONE')
    if not f.js("document.getElementById('map').classList.contains('open')"): f.p.click('#bMap'); f.wait(400)
    # the backup file, made with the hidden button
    x = f.js("(r=>[r.x+40,r.y+15])(document.getElementById('mh').getBoundingClientRect())"); f.p.mouse.move(*x); f.p.mouse.down(); f.wait(3300); f.p.mouse.up(); f.js("navigator.canShare=()=>false")
    with f.p.expect_download() as dl: f.p.click('#keep')
    dl.value.save_as(TO + 'DONE-backup.json'); f.wait(300); f.p.click('#leave') if f.js("document.getElementById('copy').classList.contains('open')") else None
    # a replay of the snow picture, half done
    big(f, next(i for i, q in enumerate(STOPS) if q['id'] == 'estrela')); f.p.click('#again'); f.wait(700); [swipe(f, w) for w in list(f.words())[:3]]; f.wait(900); keep(f, 'DONE-replay'); print('errors', errors, round(time.time() - t0))
