"""Checks the "Finished when" list of the design document in a phone-sized browser: every button, message, saving, offline, updates, the map.
It plays the first district of summer; tools/play-all.py plays all levels, tools/check-seasons.py checks everything that came with the seasons.
The names of the checks are those from before the seasons. Where a rule changed, the check asks for the new rule.
Run from the project folder: python3 tools/play-test.py [folder for screenshots]"""
import tempfile
from phone import *
import phone
class Phone(phone.Phone):
    """The game ignores a second tap for 0.4 seconds. This phone waits that long before every tap, as a calm finger does."""
    def __init__(s, *a, **k): super().__init__(*a, **k); click = s.p.click; s.p.click = lambda *b, **c: (s.calm(), click(*b, **c))[1]
    def calm(s):
        if s.js("()=>!!window.__e"): s.p.wait_for_function("Date.now()>window.__e('Math.max(quiet,still_)')", polling=30)
        else: s.wait(450)
    def swipe(s, *a, **k): s.calm(); super().swipe(*a, **k)
    def drag(s, *a, **k): s.calm(); super().drag(*a, **k)

def updates(br):
    """An update on a copy of the website: what is downloaded, what happens when the connection drops or the server hands out an old file."""
    tmp = tempfile.mkdtemp(); site = f'{tmp}/jogo'; shutil.copytree(ROOT, site, ignore=shutil.ignore_patterns('content', '__pycache__')); shutil.copytree(f'{ROOT}/content', f'{site}/content')
    asked = []; broken = set(); stale = {}
    class U(H):
        def do_GET(s):
            p = s.path.split('?')[0].rsplit('/jogo/', 1)[-1]; asked.append(p)
            if p in broken: s.send_error(503); return
            if p in stale: s.send_response(200); s.send_header('Content-Type', 'text/javascript'); s.send_header('Content-Length', str(len(stale[p]))); s.end_headers(); s.wfile.write(stale[p]); return
            super().do_GET()
    v = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(U, directory=tmp)); threading.Thread(target=v.serve_forever, daemon=True).start(); url = f'http://127.0.0.1:{v.server_port}/jogo/'
    c = br.new_context(viewport={'width': 390, 'height': 700}); READY = "document.getElementById('ready').textContent!==''"; stored = "caches.open('palavras-de-portugal-files').then(c=>c.keys()).then(k=>k.map(q=>new URL(q.url).pathname.split('/jogo/')[1]))"
    def visit(ms=1500): p = c.new_page(); p.on('pageerror', lambda e: errors.append(str(e))); p.goto(url); p.wait_for_timeout(ms); return p
    def change(word, line):
        open(f'{site}/content/corrections.txt', 'a', encoding='utf8').write(f'{word}: {line}\n'); q = subprocess.run([sys.executable, 'tools/build.py'], cwd=site, capture_output=True, text=True); assert q.returncode == 0, q.stdout
    mean = "w=>MEANINGS[w]"; N = open(f'{ROOT}/sw.js').read().split('const FILES')[1].split('}')[0].count('": "'); LAST = re.findall(r'"([^"]+)": "', open(f'{ROOT}/sw.js').read().split('const FILES')[1].split('}')[0])[-1]
    # the first visit breaks off at the last picture, the second one continues
    broken.add(LAST); p = visit(500)
    for _ in range(600):
        if LAST in asked: break
        p.wait_for_timeout(200)
    p.wait_for_timeout(1200); half = p.evaluate(stored); r1 = p.evaluate(READY); p.close(); broken.clear(); asked.clear(); p = visit(500); p.wait_for_function(READY, timeout=30000); p.wait_for_timeout(500); again = [a for a in asked if a == LAST]; full = p.evaluate(stored)
    ok('U1. A first download that breaks off keeps what it has and continues at the next visit', len(half) == len(full) - 1 and not r1 and len(again) >= 1 and len(full) == N, f'{len(half)} files kept, then {len(full)}'); p.close(); p = visit(800); p.close()
    # one corrected meaning: only that file is downloaded, and it is used at the next start
    asked.clear(); change('obter', 'primeira correcao'); p = visit(2500); during = p.evaluate(mean, 'obter'); got = sorted(set(asked)); p.close(); p = visit(800); after = p.evaluate(mean, 'obter'); n = len(p.evaluate(stored)); p.close()
    ok('U2. After correcting one meaning, a phone downloads only that file and uses it at the next start', got == ['meanings.js', 'sw.js'] and after == 'primeira correcao' and n == N, f'downloaded {got}, first "{during}", next start "{after}"')
    # the server still hands out the old file for a while: the new version has to wait
    stale['meanings.js'] = open(f'{site}/meanings.js', 'rb').read(); change('obter', 'segunda correcao'); p = visit(2000); p.close(); p = visit(800); old = p.evaluate(mean, 'obter'); p.close(); stale.clear(); p = visit(2500); p.close(); p = visit(800); new = p.evaluate(mean, 'obter')
    ok('U3. A half-finished update never starts: the old version keeps working until every file is right', old == 'primeira correcao' and new == 'segunda correcao', f'meanwhile "{old}", then "{new}"'); p.close(); c.close(); v.shutdown(); v.server_close(); shutil.rmtree(tmp)

def journey(f, tag):
    seen = []
    for i, stop in enumerate(FIRST):
        f.find_all(); f.shot(f'{tag}{i+1}-picture'); f.picture(); f.shot(f'{tag}{i+1}-arrival')
        seen.append((f.js("document.getElementById('et').textContent"), f.js("document.getElementById('ef').textContent"), f.cur()['done']))
        f.p.click('#next'); f.wait(500)
        if f.js("document.getElementById('map').classList.contains('open')"): f.wait(2600); f.shot(f'{tag}{i+1}-map')
    return seen

with sync_playwright() as p:
    exe = shutil.which('google-chrome') or None; br = p.chromium.launch(executable_path=exe)
    # 1 + 10: the whole journey, then every stop again with the other letters
    f = Phone(br).go(); a0 = album(f); f.shot('album-start'); f.p.click('#cont'); f.wait(200); f.shot('stop1-words')
    seen = journey(f, 'stop'); a1 = scan(f); f.shot('album-full')
    first = [x[0] == s['title'] and x[1] == s['fact'] and x[2] for x, s in zip(seen, FIRST)]; again = []; kept = []
    for i, stop in enumerate(FIRST):
        big(f, i)
        if i == 0: f.shot('album-large')
        f.p.click('#again'); f.wait(600); l = f.set()['letters']; f.swipe(next(f.words())); kept.append([c[1] for c in album(f)][:F])      # one word of the replay, then a look at the map
        big(f, i); goes_on = f.text('#again'); f.p.click('#again'); f.wait(600); same = f.set()['letters'] == l and len(f.cur()['found']) == 1; f.find_all(); f.picture(); again.append(l == stop['sets'][1]['letters'] and same and goes_on == 'Continuar' and f.cur()['done']); f.p.click('#next'); f.wait(500)
    ok('1. The first district is playable to the end with both letter sets', all(first) and all(again) and len(first) == len(again) == F == 6, f'first {first}, other letters {again}')
    ok('11. The map shows finished and missing levels; replaying removes nothing', a0[0][1] is False and [c[0] for c in a0[1:]] == ['Ainda por descobrir'] * (len(SUMMER) - 1) and all(c[1] for c in a1[:F]) and not any(c[1] for c in a1[F:]) and all(all(k) for k in kept), f'start {a0[:3]}, end {a1[:F + 1]}')
    f.c.close()
    # 2
    r = subprocess.run([sys.executable, 'tools/build.py', '--check'], cwd=ROOT, capture_output=True, text=True)
    ok('2. Every word fits its letters and the pieces cover 36 tiles in summer and 49 in autumn, 520 sets', r.returncode == 0 and r.stdout.count(' words, pieces ') == len(STOPS) * 2 == 520 and all(len(s['grid'].replace(' ', '')) == season(q)['frame'] ** 2 for q in STOPS for s in q['sets']), r.stdout.strip().splitlines()[-1])
    # 3: the rooster
    f = Phone(br).go(); f.put(hints=1); lamp = lambda: f.js("[...document.querySelectorAll('#galo .fe path')].filter(e=>e.getAttribute('fill')!=='#e4dcc6').length"); log = []
    f.swipe('bar', 1300); log.append((lamp(), f.st()['tail'], f.cur()['hints'])); f.put({'tail': 4}, hints=1, bonus=[]); f.swipe('ora', 6500); log.append((lamp(), f.st()['tail'], f.cur()['hints'], f.label()))
    f.put({'tail': 4}, hints=2, bonus=[]); f.swipe('ator', 6500) if 'ator' not in f.set()['hints'].split() else f.swipe('era', 6500); log.append((f.cur()['hints'],)); f.put({'tail': 2}, hints=3, bonus=[]); f.swipe('ter', 1300); log.append((lamp(), f.st()['tail'], f.cur()['hints'])); f.put(hints=12); f.shot('hints-12'); log.append((lamp(), f.st()['tail'], f.cur()['hints'], f.label()))
    ok('3. Bonus words: one feather for every 2 letters, 5 feathers give one hint, no limit on hints', log == [(1, 1, 1), (0, 0, 2, ['Dica', '2']), (3,), (3, 3, 3), (3, 3, 12, ['Dica', '12'])], str(log))
    # 4: the show
    f.put({'tail': 4}, hints=1, bonus=[]); f.swipe('bar', 0); f.p.wait_for_function("getComputedStyle(document.getElementById('show')).display!=='none'"); t = f.js('performance.now()')
    for i in range(4): f.wait(560); f.shot(f'show{i+1}')
    f.p.wait_for_function("getComputedStyle(document.getElementById('show')).display==='none'"); full = f.js('performance.now()') - t
    f.put({'tail': 4}, hints=1, bonus=[]); f.swipe('ato', 0); f.p.wait_for_function("getComputedStyle(document.getElementById('show')).display!=='none'"); f.wait(400); f.calm(); f.p.touchscreen.tap(195, 300); f.wait(250); skipped = not f.showing() and f.cur()['hints'] == 2 and f.label() == ['Dica', '2']
    f.put({'tail': 4}, hints=1, bonus=[]); f.swipe('ora', 60); f.swipe('obra', up=False); f.wait(3000); held = f.showing(); f.T('touchEnd'); f.wait(500); after = f.showing(); got = any(x[1] == 'OBRA' for x in f.cur()['found'])
    ok('4. The hint show plays in full, can be skipped, and waits for her finger', 2300 < full < 3900 and skipped and not held and after and got, f'{full/1000:.1f} s, skipped {skipped}, during swipe {held}, after {after}')
    f.c.close()
    # 5
    f = Phone(br).go(); f.swipe('obra'); o = f.cur()['order']; same = 0
    for _ in range(25):
        f.p.click('#mix'); n = f.cur()['order']; same += n == o; o = n
    f.wait(600); f.shot('shuffled'); ok('5. Baralhar changes the order every time and keeps found words', same == 0 and len(f.cur()['found']) == 1, '25 shuffles')
    # 5b: read the plate as she sees it, for every set of letters: new, shuffled, and saved by an older version that began with the longest word
    g = Phone(br).go(); told = []; seen = 0
    READ = "()=>[...document.querySelectorAll('.let')].map(l=>[(Math.atan2(parseFloat(l.style.top)-50,parseFloat(l.style.left)-50)+7)%(2*Math.PI),l.textContent]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join('')"
    for q in SUMMER:
        for k in (0, 1):
            long5 = [w for w in map(plain, q['sets'][k]['words'].split()) if len(w) > 4]; n = len(q['sets'][k]['letters'])
            for how, order in (('new', []), ('old save', list(range(n)))):
                g.write({'cur': q['id'], 'here': q['district'], 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {**before(q), q['id']: {'set': k, 'done': False, 'found': [], 'placed': [], 'bonus': [], 'order': order, 'heat': 0, 'hints': 2, 'tips': []}}}); g.reload(60)
                for z in range(4 if how == 'new' else 1):
                    if z: g.js("()=>{window.__e('quiet=still_=0');document.getElementById('mix').onclick()}")
                    a = g.js(READ); seen += 1
                    if sorted(a) != sorted(q['sets'][k]['letters']) or any(w in x + x for w in long5 for x in (a, a[::-1])): told.append((q['id'], how, a))
    ok('5b. The letters never spell a word of 5 letters or more around the plate, in any of the 240 summer sets', told == [], f'{seen} plates read, {len(told)} give a word away {told[:4]}'); g.c.close()
    # 6
    f.put(tips=[], hints=2); lab = []; got = lambda: f.js("[...document.querySelectorAll('#labels span:not(.word)')].map(e=>e.textContent).filter(x=>!x.includes('letras')).map(x=>x.split('\u2009'))"); shown = []
    for k in range(2):
        lab.append(f.label()); f.p.click('#hint'); f.wait(700); shown.append(got()); f.shot('hint-1') if k == 0 else None
    f.wait(500); lab.append(f.label()); f.shot('no-hints'); b = f.st(); f.p.click('#hint'); f.wait(600); f.shot('question'); f.p.click('#no'); f.wait(600); same = f.st() == b; f.p.click('#hint'); f.wait(600); f.p.click('#yes'); f.wait(700); c = f.cur()
    ok('6. With no hints left: Recomeçar, Não changes nothing, Sim brings new letters and 2 hints', lab == [['Dica', '2'], ['Dica', '1'], ['Recomeçar']] and same and c['set'] == 1 and c['hints'] == 2 and not c['found'] and f.st()['cur'] == 'bucaco' and [len(x) for x in shown] == [1, 2] and all(sum(c != '_' for c in w) == 2 and w[0] != '_' and w[1] != '_' for x in shown for w in x), f'{lab}, hints shown {shown[-1]}')
    # 6b: the first hint shows two letters, each later one a single letter: first every missing word gets a hint, then a word gets another while more than 2 of its letters are hidden
    q = list(f.words()); shows = lambda: [sum(c != '_' for c in w) for w in got()]; f.put(found=[[j, plain(w)] for j, w in enumerate(q[:-2])], hints=6, tips=[]); lens = [len(w) for w in q[-2:]]; steps = [([], f.label())]
    for _ in range(5): f.p.click('#hint'); f.wait(900); steps.append((shows(), f.label()))
    f.shot('hint-again'); lit = len(f.js("[...document.querySelectorAll('.let.tip')].map(e=>1)")); f.reload(300); kept = shows(), f.label(); f.p.click('#hint'); f.wait(500); asks = f.js("document.getElementById('ask').classList.contains('open')"); f.p.click('#no'); f.wait(500); f.swipe(q[-2]); last = f.js("[...document.querySelectorAll('#labels .word')].length"), f.label()
    f.put(tips=[], tip=[len(q) - 1, q[-1], len(q[-1])]); old = shows(), f.label(); f.put(tips=[[len(q) - 1, q[-1]]]); older = shows(), f.label()
    ok('6b. Hints go on, first 2 letters, then one at a time, until a word hides 2 letters', lens == [5, 6] and steps == [([], ['Dica', '6']), ([2], ['Dica', '5']), ([2, 2], ['Dica', '4']), ([3, 2], ['Dica', '3']), ([3, 3], ['Dica', '2']), ([3, 4], ['Recomeçar'])] and 0 < lit <= 2 and kept == ([3, 4], ['Recomeçar']) and asks and last == (len(q) - 1, ['Recomeçar']) and old == older and old[0] == [2], f'{lens} {steps} lit {lit}, reopened {kept}, asks {asks}, then {last}, older saves {old} {older}')
    # 6c: in every set of letters, with hints to spare: every word ends with 1 or 2 hidden letters, no tap shows more than 2, and the labels fit on the small screen
    e = Phone(br, 375, 667).go(); wrong = []; taps = 0
    for s in STOPS:
        for k in (0, 1):
            e.write({'cur': s['id'], 'here': s['district'], 'tail': 0, 'sound': False, 'seenW': True, 'seenP': True, 'stops': {**before(s), s['id']: {'set': k, 'done': False, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 99, 'tips': []}}}); e.reload(60)
            r = e.js("""()=>{const L=()=>[...document.querySelectorAll('#labels span')].map(e=>e.textContent.includes('letras')?0:e.textContent.split('\u2009').filter(c=>c!=='_').length),b=document.getElementById('hint'),out=[];let a=L();
              while(!b.classList.contains('none')&&out.length<60){window.__e('quiet=0');b.onclick();const z=L(),d=z.map((x,i)=>x-a[i]).filter(Boolean);out.push(d);a=z}
              return {steps:out,hidden:[...document.querySelectorAll('#labels span')].map(e=>e.textContent.split('\u2009').filter(c=>c==='_').length),texts:[...document.querySelectorAll('#labels span')].map(e=>e.textContent)}}"""); taps += len(r['steps']); e.wait(500); fit = e.js(FIT)          # half a second: the letters grow into place first
            if any(d not in ([2], [1]) for d in r['steps']) or any(x != 2 for x in r['hidden']) or fit or len(r['texts']) != len(set(s['sets'][k]['grid'].replace(' ', ''))): wrong.append((s['id'], k, r, fit))
            if s['id'] in ('bucaco', 'luso') and k == 0: e.shot(f'all-hints-{s["id"]}')
    ok('6c. The hints stop with 2 letters hidden in every word, in all 520 sets, and still fit on the smallest screen', wrong == [], f'{taps} hints, {len(wrong)} wrong {str(wrong[:2])[:600]}'); e.c.close(); f.put(found=[], hints=2, tips=[])
    # 7
    f.find_all(); q = f.cells()[1]; want = sorted(y * 6 + x for y, x in q); off = 140 if min(x for _, x in q) < 3 else -140
    hidden = f.js("['','::before','::after'].every(q=>[document.getElementById('board'),...document.querySelectorAll('#board i')].every(e=>getComputedStyle(e,q||null).backgroundImage==='none'))"); f.shot('empty-frame')
    f.drag(1, up=False); a = f.lit(); f.T('touchMove', 195, 640); f.T('touchEnd'); f.wait(500)
    for _ in range(4): f.drag(1, off); a += f.lit()
    f.shot('four-misses'); f.reload(500); a += f.lit(); missed = f.cur()['placed']; f.drag(1); a += f.lit(); f.c.close()
    # the hand of the very first puzzle shows how to drag, not where the piece goes: its piece ends in the middle of the frame, whatever the piece
    f = Phone(br).go(); w = f.st(); w['seenW'] = True; f.write(w); f.reload(); f.find_all(); f.wait(3300); g = []
    for _ in range(12): g.append(f.js("(()=>{const e=document.querySelector('.ghost');if(!e)return null;const q=[...e.querySelectorAll('u')].map(u=>u.getBoundingClientRect()),b=document.getElementById('board').getBoundingClientRect(),m=(f,k)=>Math[f](...q.map(r=>r[k]));return [Math.round((m('min','left')+m('max','right'))/2-b.x-b.width/2),Math.round((m('min','top')+m('max','bottom'))/2-b.y-b.height/2)]})()")); f.wait(400)
    g = [x for x in g if x]; middle = any(abs(x) < 6 and abs(y) < 6 for x, y in g)
    ok('7. No help in the picture: the frame gives nothing away, nothing lights up after 4 misses, and the hand only shows how to drag', hidden and a == [] and missed == [] and middle, f'lit {a}, hand\'s piece from the middle {g[:8]}'); f.c.close()
    # 8: a made-up stop whose letters do allow plurals
    f = Phone(br); L = open(f'{ROOT}/levels.js').read(); L = L[:L.index('const STOPS')] + "const STOPS=" + json.dumps([{**STOPS[0], 'sets': [{'letters': 'AMIGOS', 'grid': STOPS[0]['sets'][0]['grid'], 'hints': 'mago goma soma sigo mais amigo gosma amigos', 'words': 'som mago goma soma sigo mais amigo gosma', 'plurals': 'magos=mago amigos=amigo gomas=goma'}] * 2}] + STOPS[1:])
    f.p.route('**/meanings.js', lambda r: r.fulfill(body='const MEANINGS={"mago":"homem que faz magia"}', content_type='text/javascript')); f.p.route('**/levels.js', lambda r: r.fulfill(body=L, content_type='text/javascript')); f.go(); f.swipe('magos', 2000); a = f.cur()['found']; pm = f.meaning(); f.swipe('mago', 300); m = f.msg(); f.swipe('goma'); f.swipe('gomas', 300); m2 = f.msg(); b = f.cur()['found']
    ok('8. A plural never fills its own piece', pm == ['mago', 'homem que faz magia'] and [x[1] for x in a] == ['MAGO'] and m == m2 == 'Já encontraste essa' and [x[1] for x in b] == ['MAGO', 'GOMA'], f'magos -> {a}, then mago: {m}; no hint is a plural'); f.c.close()
    # step 1 of the design document: meanings and hints
    words = {w for q in STOPS for x in q['sets'] for w in x['words'].split()}; wide = []
    for w in (375, 390, 430):
        f = Phone(br, w, 667).go(); wide += f.js("""async()=>{await document.fonts.load('600 17px "Baloo 2"');await document.fonts.load('800 20px "Baloo 2"');const m=document.getElementById('msg'),o=[];m.className='mean';for(const [k,v] of Object.entries(MEANINGS)){m.innerHTML='<b></b><span></span>';m.children[0].textContent=k;m.children[1].textContent=v;if(m.scrollWidth>m.clientWidth||m.children[1].getBoundingClientRect().bottom>m.getBoundingClientRect().bottom+1)o.push([innerWidth,k,m.scrollWidth,m.scrollHeight])}return o}"""); f.c.close()
    ok('M1. Every accepted word has a meaning that fits on one line at 375 wide', words == set(MEAN) and all(MEAN.values()) and not wide, f'{len(words)} words, {len(MEAN)} meanings, too wide {wide[:8]}')
    f = Phone(br, 375, 667).go(); m = []; good = lambda w: [w, MEAN[w]]
    f.swipe('obter', 2000); m.append(f.meaning() == good('obter')); f.shot('meaning-piece'); f.wait(9000); m.append(f.meaning() == good('obter')); f.p.click('#mix'); f.wait(300); m.append(f.meaning() == good('obter'))
    f.swipe('rato', up=False); f.wait(120); m.append(f.meaning() is None and f.msg() == 'RATO'); f.T('touchEnd'); f.wait(2000); m.append(f.meaning() == good('rato'))
    f.swipe('bar', 300); m.append(f.msg() == 'Boa! Mais 1 pena para o galo'); f.wait(2500); m.append(f.meaning() == good('bar')); f.shot('meaning-bonus'); f.swipe('obter', 300); m.append(f.msg() == 'Já encontraste essa'); f.wait(1800); m.append(f.meaning() == good('obter')); f.swipe('bar', 2000); m.append(f.meaning() == good('bar'))
    f.put({'tail': 4}, hints=2); f.swipe('ato', 7000); m.append(not f.showing() and f.meaning() == good('ato'))
    ok('M2. The meaning appears by itself after piece words, bonus words, words found before and a rooster show, and stays', all(m), str(m))
    spot = lambda w, y='top': f.js("([w,y])=>{const l=[...document.querySelectorAll('#labels span')].find(l=>l.textContent===w),r=l.getBoundingClientRect();return [r.x+r.width/2,y==='top'?r.top-35:r.top+12]}", [w, y]); t = []
    f.calm(); f.p.touchscreen.tap(*spot('obter')); f.wait(400); t.append(f.meaning() == good('obter')); f.calm(); f.p.touchscreen.tap(*spot('rato', 'label')); f.wait(400); t.append(f.meaning() == good('rato')); f.calm(); f.p.touchscreen.tap(*spot('5 letras')); f.wait(300); t.append(f.meaning() == good('rato'))
    ok('M3. Tapping a filled piece or its word shows the meaning again; an empty piece does nothing', all(t), str(t)); f.c.close()
    times = []
    for tapped in (False, True):
        f = Phone(br).go(); need = list(f.words()); f.put(found=[[j, plain(q)] for j, q in enumerate(need[:-1])], tips=[]); f.swipe(need[-1], 0); f.p.wait_for_function("document.getElementById('msg').className==='mean'"); a = f.js('performance.now()'); right = f.meaning() == good(need[-1]) and f.phase() == 'words'; f.shot('meaning-last')
        if tapped: f.wait(300); f.p.touchscreen.tap(195, 330)
        f.p.wait_for_function("document.getElementById('app').dataset.phase==='pic'"); times.append((right, round(f.js('performance.now()') - a))); f.c.close()
    ok('M4. The last meaning stays about 3 seconds before the picture, and a tap moves on', times[0][0] and times[1][0] and 2700 < times[0][1] < 3700 and times[1][1] < 900, str(times))
    f = Phone(br).go(); f.put({'tail': 4}, hints=5); f.swipe('ato', 0); f.p.wait_for_function("getComputedStyle(document.getElementById('show')).display!=='none'", timeout=2500); f.wait(5000); five = f.cur()['hints'], f.label()
    f.put(found=[[j, plain(q)] for j, q in enumerate(f.words())], placed=list(range(8)), done=True); f.p.click('#next'); f.wait(400); nxt = f.st()['cur'], f.cur()['hints'], f.label()
    ok('M5. With 5 hints the show still starts at once and gives a 6th; the next puzzle starts with 2 again', five == (6, ['Dica', '6']) and nxt == ('luso', 2, ['Dica', '2']), f'{five}, next {nxt}'); f.c.close()
    f = Phone(br).go(); f.swipe('obra'); f.put({'tail': 9}, hints=3); f.wait(600); came = f.showing(); f.wait(5000); old = came, f.cur()['hints'], f.st()['tail'], f.label(), [x[1] for x in f.cur()['found']]
    ok('M6. Progress from the older version stays, and a tail with more than 5 feathers gives its hint and keeps the rest', old == (True, 4, 4, ['Dica', '4'], ['OBRA']), str(old)); f.c.close()
    # the save: the old format, a damaged copy, both damaged, and levels that move
    f = Phone(br).go(); f.js("localStorage.clear()"); old = {'cur': 1, 'tail': 4, 'sound': False, 'seenW': True, 'seenP': True, 'stops': {'bucaco': {'set': 0, 'done': True, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 3, 'tips': []}, 'luso': {'set': 0, 'done': False, 'found': [[0, 'LIMA']], 'placed': [], 'bonus': ['MIA'], 'miss': {}, 'order': [], 'heat': 2, 'hints': 2, 'tips': []}}}
    f.js("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(old)]); f.reload(600); w = f.st(); from1 = w['cur'] == 'luso' and w['tail'] == 2 and w['sound'] is False and w['stops']['bucaco']['done'] and w['stops']['luso']['found'] == [[0, 'LIMA']] and w['stops']['luso']['hints'] == 2 and 'lima' in f.js("document.getElementById('labels').innerText")
    f.swipe('real'); f.swipe('mina', 1300); f.js("k=>{const n=i=>JSON.parse(localStorage.getItem(k+'-'+i)).n,i=n(0)>n(1)?0:1;localStorage.setItem(k+'-'+i,localStorage.getItem(k+'-'+i).slice(0,-40))}", KEY); f.reload(600); w = [x[1] for x in f.cur()['found']]; one = 'LIMA' in w and 'REAL' in w and f.st()['stops']['bucaco']['done']
    f.js("k=>{for(const i of [0,1]){const c=JSON.parse(localStorage.getItem(k+'-'+i));c.data=c.data.replace('LIMA','LIMO');localStorage.setItem(k+'-'+i,JSON.stringify(c))}}", KEY); f.reload(600); both = f.phase() == 'words' and f.js("document.getElementById('name').textContent") != ''
    ok('S1. The save survives an older format and a damaged copy, and the game always starts', from1 and one and both, f'older format {from1}, one damaged copy {one}, both damaged {both}'); f.c.close()
    f = Phone(br).go(); f.put({'cur': 'luso', 'stops': {'bucaco': {**old['stops']['bucaco']}, 'luso': old['stops']['luso']}}); L = open(f'{ROOT}/levels.js', encoding='utf8').read(); extra = {**THREE[2], 'id': 'novo', 'name': 'Novo'}
    f.p.route('**/levels.js', lambda r: r.fulfill(body=L[:L.index('const STOPS')] + 'const STOPS=' + json.dumps([{**THREE[1], 'place': 1}, {**extra, 'district': 'aveiro', 'place': 2}, {**THREE[0], 'place': 3}, THREE[2]]), content_type='text/javascript')); f.reload(600); al = album(f); m1 = f.js("document.getElementById('name').textContent"); f.p.click('#cont'); f.wait(300); ok('S2. Moving and adding levels changes nothing she has done', m1 == 'Luso' and f.cur()['found'] == [[0, 'LIMA']] and [a[0] for a in al] == ['ContinuarLuso', 'Ainda por descobrir', 'Buçaco', 'Ainda por descobrir'] and al[2][1], str(al)); f.c.close()
    f = Phone(br, 375, 667).go(); album(f); credit = f.js("(e=>[e.textContent,e.getBoundingClientRect().bottom<=innerHeight,e.getBoundingClientRect().height>0])(document.getElementById('credit'))"); ok('S3. The map credits Wikcionário', credit == ['Significados adaptados do Wikcionário (CC BY-SA)', True, True], str(credit)); f.c.close()
    # the map
    J = f'{ROOT}/content/journey.json'; J = json.load(open(J, encoding='utf8')); done = {**old['stops']['bucaco']}; fresh = {**old['stops']['bucaco'], 'done': False}
    f = Phone(br, 375, 667).go(); f.p.click('#bMap'); f.wait(400); st0 = {d['id']: state(f, d['id']) for d in J}; hits = []
    for d in J:
        tap(f, d['id']); t = f.js("document.getElementById('tell').textContent"); v = f.js("document.getElementById('map').className"); title = f.js("document.getElementById('mh').textContent")
        hits.append(title == 'Aveiro' and 'dist' in v if d['id'] == 'aveiro' else t == f"{d['name']}: ainda por descobrir")
        if 'dist' in v: f.p.click('#back'); f.wait(150)
    f.p.click('#cont'); f.wait(200); shut = f.phase() == 'words' and not f.js("document.getElementById('map').classList.contains('open')")
    ok('K1. On the smallest screen a tap in every one of the 20 districts picks the right one; only the current one opens', all(hits) and st0 == {**{d['id']: 'shut' for d in J}, 'aveiro': 'now'} and shut, f'{sum(hits)} of 20 taps, states {set(st0.values())}'); f.c.close()
    LV = open(f'{ROOT}/levels.js', encoding='utf8').read(); f = Phone(br); f.p.route('**/levels.js', lambda r: r.fulfill(body=LV[:LV.index('const STOPS')] + 'const STOPS=' + json.dumps(THREE), content_type='text/javascript')); f.go(); f.put({'cur': 'luso', 'here': 'aveiro', 'stops': {'bucaco': done, 'luso': {**fresh}}}); f.put(found=[[j, plain(q)] for j, q in enumerate(f.words())], placed=list(range(8)), done=True); f.p.click('#next'); f.wait(300); a = state(f, 'aveiro'), state(f, 'coimbra'); f.wait(4500); b = state(f, 'aveiro'), state(f, 'coimbra'), f.js("document.getElementById('tell').textContent"); f.p.click('#cont'); f.wait(500); c = f.js("document.getElementById('name').textContent")
    ok('K2. With no level left in Aveiro, Continuar shows the map, Coimbra starts to glow, and Continuar starts it', a[1] == 'shut' and b == ('full', 'now', 'Próxima paragem: Coimbra') and c == 'Coimbra', f'{a} -> {b} -> {c}'); f.c.close()
    LV = open(f'{ROOT}/levels.js', encoding='utf8').read(); FULL = [{**THREE[k % 3], 'id': f'{d["id"]}{k}', 'district': d['id'], 'place': k + 1} for d in J for k in range(6)]
    f = Phone(br, 375, 667); f.p.route('**/levels.js', lambda r: r.fulfill(body=LV[:LV.index('const STOPS')] + 'const STOPS=' + json.dumps(FULL), content_type='text/javascript')); f.go()
    f.write({'cur': 'aveiro5', 'here': 'aveiro', 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {f'aveiro{k}': done for k in range(5)}}); f.reload(500); Q = FULL[5]['sets'][0]; sizes = sorted(len(v) for v in {k: [c for c in Q['grid'].replace(' ', '') if c == k] for k in set(Q['grid'].replace(' ', ''))}.values()); hs = Q['hints'].split(); ws = []
    for n in sizes: w = next(h for h in hs if len(h) == n); hs.remove(w); ws.append(w)
    w = f.st(); w['stops']['aveiro5'] = {**done, 'found': [[j, plain(q)] for j, q in enumerate(ws)], 'placed': list(range(len(ws)))}; f.write(w); f.reload(600); f.p.click('#next'); f.wait(500); t1 = f.js("document.getElementById('tell').textContent"); f.wait(1200); a = state(f, 'aveiro'); f.wait(2600); b = state(f, 'coimbra'), f.js("document.getElementById('tell').textContent"); tap(f, 'aveiro'); six = f.js("document.querySelectorAll('#grid img').length")
    f.write({'cur': 'viseu5', 'here': 'viseu', 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {q['id']: done for q in FULL}}); f.reload(500); f.p.click('#bMap'); f.wait(400); end = {state(f, d['id']) for d in J}, f.js("document.getElementById('tell').textContent"); f.shot('map-everything')
    ok('K3. A finished district says so, fills with colour and the next one glows; after the last level the whole of Portugal is done', t1 == 'Completaste o distrito de Aveiro!' and a == 'full' and b == ('now', 'Próxima paragem: Coimbra') and six == 6 and end == ({'full'}, 'Percorreste Portugal inteiro!'), f'{t1} {a} {b} {six} {end}'); f.c.close()
    # the saved copy
    f = Phone(br, accept_downloads=True).go(); f.swipe('obra'); f.put({'tail': 3}); f.p.click('#bMap'); f.wait(300); x = f.js("(r=>[r.x+40,r.y+15])(document.getElementById('mh').getBoundingClientRect())"); f.p.mouse.move(*x); f.p.mouse.down(); f.wait(1200); early = f.js("document.getElementById('copy').classList.contains('open')"); f.wait(2200); f.p.mouse.up(); late = f.js("document.getElementById('copy').classList.contains('open')"); f.shot('copy')
    f.js("navigator.canShare=()=>false")
    with f.p.expect_download() as dl: f.p.click('#keep')
    path = f'/tmp/{dl.value.suggested_filename}'; dl.value.save_as(path); f.c.close(); g = Phone(br).go()
    def give(p): g.p.set_input_files('#file', p); g.wait(300); return g.js("document.getElementById('cp').textContent")
    open('/tmp/not-a-copy.json', 'w').write('{"game":"x"}'); no = give('/tmp/not-a-copy.json'); b4 = g.st(); q1 = give(path); g.p.click('#leave'); g.wait(200); same = g.st() == b4; give(path); g.p.click('#keep'); g.wait(600); w = g.st(); g.reload(500); keptcopy = g.st() == w and w['tail'] == 3 and [x[1] for x in w['stops']['bucaco']['found']] == ['OBRA'] and 'obra' in g.js("document.getElementById('labels').innerText")
    ok('K4. A saved copy brings everything back on an empty phone, asks first, and refuses other files', not early and late and no == 'Este ficheiro não é uma cópia deste jogo.' and q1.startswith('Queres repor esta cópia?') and same and keptcopy, f'opens after 3 s {late}, asked "{q1}", Não keeps everything {same}, restored {keptcopy}'); g.c.close()
    # 9
    f = Phone(br).go(); look = lambda: (f.st(), f.phase(), f.js("[...document.querySelectorAll('.piece:not(.ghost) .got')].map(e=>e.textContent).join('')+[...document.querySelectorAll('#labels span')].map(e=>e.textContent).join('|')+document.querySelectorAll('.placed').length+document.getElementById('hint').innerText+document.getElementById('name').textContent+[...document.querySelectorAll('.let')].map(l=>l.style.left+l.textContent).join()+getComputedStyle(document.getElementById('app')).getPropertyValue('--hot')")); same = []
    def reopen(): a = look(); f.p.close(); f.p = f.c.new_page(); f.cd = f.c.new_cdp_session(f.p); f.go(700); b = look(); same.append(a == b)
    reopen(); f.swipe('obra'); f.swipe('ato'); f.p.click('#mix'); f.p.click('#hint'); f.wait(1500); reopen()
    for w in f.words(): f.swipe(w) if plain(w) not in [x[1] for x in f.cur()['found']] else None
    f.p.wait_for_function("document.querySelectorAll('.piece.img').length===8", timeout=16000); f.wait(500); reopen(); f.drag(0); f.drag(2); f.drag(1, 140); reopen(); [f.drag(i) for i in (1, 3, 4, 5, 6, 7)]; f.wait(1500); reopen(); f.p.click('#next'); f.wait(500); f.swipe('lima'); reopen()
    ok('9. Closing and reopening brings back the same state', all(same) and len(same) == 6, f'6 moments: {same}'); f.c.close()
    # 12
    f = Phone(br).go(); f.swipe('obra'); a = f.js('__osc'); f.p.click('#bSound'); f.js('__osc=0'); f.swipe('arte'); f.swipe('bar', 1200); f.p.click('#mix'); f.wait(300); b = f.js('__osc'); f.reload(500); f.swipe('rato'); c = f.js('__osc'); mute = f.st()['sound'] is False; f.p.click('#bSound'); f.wait(200); f.swipe('ator'); d = f.js('__osc')
    ok('12. The sound button silences everything and is remembered', a > 0 and b == 0 and c == 0 and mute and d > 0, f'tones with sound {a}, off {b}, off after reopening {c}, on again {d}'); f.c.close()
    # 13
    bad = []; SOME = {max(STOPS, key=lambda q: len(q[k]))['id'] for k in ('name', 'title', 'fact')} | {q['id'] for q in STOPS[::15]}
    for w, h in ((375, 667), (390, 844), (393, 852), (430, 932)):
        f = Phone(br, w, h).go()
        for i, stop in enumerate(STOPS):
            if stop['id'] not in SOME:
                if w == 375:                                                     # every fact has to fit on the smallest screen
                    f.write({'cur': stop['id'], 'here': stop['district'], 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {**before(stop), stop['id']: {'set': 0, 'done': False, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 3, 'tips': []}}}); need = list(f.words())
                    f.put(found=[[j, plain(q)] for j, q in enumerate(need)], placed=list(range(len(need))), done=True); f.wait(700); bad += [(w, h, stop['id'], 'arrival', x) for x in f.js(FIT)]
                continue
            for k in (0, 1):
                s = {'set': k, 'done': False, 'found': [], 'placed': [], 'bonus': ['X'], 'order': [], 'heat': 3, 'hints': 2, 'tips': []}
                f.put({'cur': stop['id'], 'stops': {**{q['id']: {**s, 'bonus': [], 'done': True} for q in STOPS[:i]}, stop['id']: s}, 'seenW': True, 'seenP': True}); f.wait(100); need = list(f.words())
                last = max(need, key=len); f.put(tips=[[len(need) - 1, last, len(last) - 1]]); bad += [(w, h, stop['id'], k, 'words', x) for x in f.js(FIT)]
                if w == 375: f.shot(f'fit-{stop["id"]}-{k}')
                f.put(found=[[j, plain(q)] for j, q in enumerate(need[:-1])], hints=0, tips=[]); bad += [(w, h, stop['id'], k, 'found', x) for x in f.js(FIT)]
                if w == 375: f.shot(f'fit-{stop["id"]}-{k}-found')
                f.put(found=[[j, plain(q)] for j, q in enumerate(need)]); f.wait(900); bad += [(w, h, stop['id'], k, 'picture', x) for x in f.js(FIT)]
                f.put(placed=list(range(len(need))), done=True); f.wait(900); bad += [(w, h, stop['id'], k, 'arrival', x) for x in f.js(FIT)]
        d0 = {'set': 0, 'done': True, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 3, 'tips': []}; f.write({'cur': STOPS[F]['id'], 'here': STOPS[F]['district'], 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {q['id']: d0 for q in FIRST}}); f.reload(500)
        album(f); bad += [(w, h, 'album', x) for x in f.js(FIT)]; f.shot(f'album-{w}'); tap(f, 'aveiro'); bad += [(w, h, 'district', x) for x in f.js(FIT)]; bad += [(w, h, 'picture not square', x) for x in f.js("[...document.querySelectorAll('#grid img,#grid svg')].map(i=>{const r=i.getBoundingClientRect();return Math.round(r.width/r.height*100)}).filter(x=>x<97||x>103)")]; f.shot(f'district-{w}'); f.p.click('[data-i="1"]'); f.wait(400); bad += [(w, h, 'large', x) for x in f.js(FIT)]; f.shot(f'large-{w}'); f.c.close()
        f = Phone(br, w, h).go(); f.put(hints=0); f.p.click('#hint'); f.wait(200); bad += [(w, h, 'question', x) for x in f.js(FIT)]; f.c.close()
    ok('13. Everything fits, nothing scrolls or overlaps, buttons at least 44 x 44, 4 screen sizes', not bad, f'{len(bad)} problems {bad[:12]}')
    # the opening screen, and meanings she can read again
    f = Phone(br, 375, 667); f.p.goto(URL); f.wait(700); home = lambda: [f.on(), f.text('#play')]; h1 = home(); f.p.click('#play'); f.wait(1700); hand = f.js("+getComputedStyle(document.getElementById('hand')).opacity"); ws = list(f.words())
    for w in ws[:2]: f.swipe(w, 500)
    f.p.reload(); f.wait(700); h2 = home(); f.p.click('#play'); f.wait(500); back = len(f.cur()['found']) == 2 and f.on() == 'words'
    ok('H1. The game always opens on the home screen; the button leads to where she was', h1[0] == 'home' and h1[1].startswith('Começar') and h2[0] == 'home' and h2[1].startswith('Continuar') and hand == 1 and back, f'first {h1}, later {h2}')
    seen = []
    for k in (0, 1): r = f.js("k=>{const r=document.querySelectorAll('#labels .word')[k].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}", k); f.calm(); f.p.touchscreen.tap(*r); f.wait(200); seen.append(f.meaning())
    ok('H2. Tapping a found word shows its meaning again', seen == [[w, MEAN[w]] for w in ws[:2]], str(seen))
    odd = []
    for stop in STOPS:
        f.write({'cur': stop['id'], 'here': stop['district'], 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'stops': {**before(stop), stop['id']: {'set': 0, 'done': False, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 3, 'tips': []}}}); need = list(f.words())
        f.put(found=[[j, plain(q)] for j, q in enumerate(need)], placed=list(range(len(need))), done=True); f.p.click('#bMap'); f.wait(150); tap(f, stop['district']); f.p.click(f'[data-i="{STOPS.index(stop)}"]'); f.wait(150)
        chips = f.js("[...document.querySelectorAll('#bw button')].map(b=>b.textContent)"); f.p.click('#bw button >> nth=-1'); t = f.js("document.getElementById('bf').innerText.split('\\n')"); f.p.click('#bw button >> nth=-1'); again = f.js("document.getElementById('bf').textContent") == stop['fact']; low = f.js("(()=>{const r=document.getElementById('again').getBoundingClientRect();return r.bottom<=innerHeight+1&&r.height>=44})()")
        bad = [x for x in f.js(FIT) if 'album scrolls' not in x and ' outside' not in x]
        if chips != need or t != [need[-1], MEAN[need[-1]]] or not again or not low or bad: odd.append((stop['id'], chips == need, t, again, low, bad))
    ok('H3. Every one of the 260 finished pictures lists its words with their meanings', not odd, str(odd[:3])); f.shot('large-words'); f.c.close()
    # 15: every text can be read, in light and in dark mode: its colour against what is really behind it, on every screen
    READABLE = """()=>{const P=s=>{const v=(s.match(/[\\d.]+/g)||[0,0,0,0]).map(Number);return [v[0],v[1],v[2],v.length>3?v[3]:1]},mix=(a,b)=>[0,1,2].map(i=>a[i]*a[3]+b[i]*(1-a[3])).concat(1),lum=c=>{const v=c.slice(0,3).map(x=>x/255).map(x=>x<=.03928?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};
      const out=[];let n=0;for(const e of document.querySelectorAll('body *')){if(e.closest('svg,script,style')||![...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim()))continue;const r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2;if(!r.width||x<0||y<0||x>innerWidth||y>innerHeight)continue;
        const s=getComputedStyle(e);if(s.visibility==='hidden')continue;const chain=[];for(let q=e;q;q=q.parentElement)chain.unshift(q);let op=1,bg=[255,255,255,1];for(const q of chain){const c=getComputedStyle(q);op*=+c.opacity;bg=mix(P(c.backgroundColor),bg)}if(op<.05)continue;
        const top=[...document.querySelectorAll('.ask.open,#map.open')].pop();if(top&&!top.contains(e))continue;n++;const c=P(s.color);c[3]*=op;const f=mix(c,bg),[a,b]=[lum(f),lum(bg)].sort((p,q)=>q-p),k=(a+.05)/(b+.05);if(k<4.5)out.push([e.id||e.className||e.tagName,e.textContent.trim().slice(0,24),+k.toFixed(1)])}for(const e of document.querySelectorAll('#map.all #pt .far')){n++;const [a,b]=[lum(P(getComputedStyle(e).fill)),lum(P(getComputedStyle(document.getElementById('sea')).backgroundColor))].sort((p,q)=>q-p),k=(a+.05)/(b+.05);if(k<4.5)out.push(['map name',e.textContent,+k.toFixed(1)])}return [n,out]}"""
    dim = []; looked = 0
    for mode in ('light', 'dark'):
        r = Phone(br).go(); r.p.emulate_media(color_scheme=mode); q = list(r.words()); r.put(found=[[j, plain(w)] for j, w in enumerate(q[:-2])], hints=2, tips=[[len(q) - 1, q[-1], 2]]); r.wait(1500)
        def look(where):
            global looked
            n, low = r.js(READABLE); looked += n; dim.extend((mode, where, *x) for x in low); r.shot(f'read-{mode}-{where}')
        look('puzzle'); r.js("document.querySelector('#labels .word').click()"); r.wait(400); look('meaning')
        r.js("document.getElementById('ask').classList.add('open')"); r.wait(300); look('question'); r.js("document.getElementById('ask').classList.remove('open')")
        r.js("document.getElementById('copy').classList.add('open')"); r.wait(300); look('copy'); r.js("document.getElementById('copy').classList.remove('open')")
        r.p.click('#bMap'); r.wait(900); look('map'); r.write({**r.st(), 'stops': {**before(STOPS[2]), STOPS[0]['id']: {**before(STOPS[2])[STOPS[0]['id']], 'found': [[j, plain(w)] for j, w in enumerate(q)]}}}); r.reload(500); big(r, 0); r.wait(500); look('finished'); r.js("document.querySelector('#bw button').click()"); r.wait(300); look('finished-meaning'); r.c.close()
    ok('15. Every text is easy to read on every screen, in light and dark mode', not dim and looked > 150, f'{looked} texts measured, too faint: {dim[:12]}')
    # 14
    code = open(f'{ROOT}/game.js', encoding='utf8').read() + open(f'{ROOT}/index.html', encoding='utf8').read() + ' '.join(q['title'] + ' ' + q['fact'] for q in STOPS); need = ['Desliza o dedo pelas letras', 'Arrasta as peças para a imagem', 'Já encontraste essa', 'Encontraste todas as palavras!', 'Ganhaste uma dica', 'Queres recomeçar com letras novas?', 'A imagem fica a mesma.', 'Sim, recomeçar', 'Não, continuar', 'Ainda por descobrir', 'Percorreste Portugal inteiro!', 'para o galo', 'Pronto para jogar sem internet', 'Baralhar', 'Jogar outra vez', 'Estás', 'Próxima paragem:', 'ainda por descobrir', 'Guardar cópia', 'Repor cópia', 'Queres repor esta cópia? O progresso atual é substituído.', 'Có-có-ró-có!', 'Boa!', 'Muito bem!', 'Que bonito!', 'Excelente!', 'Maravilha!']
    formal = re.findall(r'\b(você|Deslize|Arraste|Quer |Encontrou|Ganhou|Conseguiu|Arrastar as|Deslizar o)\b', code); ok('14. Every text is European Portuguese and says tu', not formal and all(t in code for t in need), f'{len(need)} texts found, formal forms: {formal}')
    # 10: offline, last because the server is really switched off
    f = Phone(br, sw='allow').go(); f.p.wait_for_function("document.getElementById('ready').textContent!==''", timeout=60000); ready = f.js("document.getElementById('ready').textContent")
    updates(br)
    srv.shutdown(); srv.server_close(); f.c.set_offline(True); f.p.close(); f.p = f.c.new_page(); f.p.on('pageerror', lambda e: errors.append(str(e))); f.cd = f.c.new_cdp_session(f.p); f.go(900)
    f.js("AudioContext.prototype.createOscillator=(f=>function(){window.__osc=(window.__osc||0)+1;return f.call(this)})(AudioContext.prototype.createOscillator);0")
    fonts = f.js("document.fonts.ready.then(()=>[...document.fonts].filter(x=>x.status==='loaded').length)"); seen = journey(f, 'offline'); pics = f.js("Promise.all(STOPS.map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth);i.onerror=()=>r(0);i.src=s.picture})))"); osc = f.js('window.__osc'); f.shot('album-offline'); big(f, 0); f.p.click('#again'); f.wait(600); w0 = next(f.words()); f.swipe(w0, 2000); off = f.meaning() == [w0, MEAN[w0]]
    ok('10. With the internet off (server stopped), the first district can be finished with pictures, fonts and sounds, and all 260 pictures are there', len(seen) == F and all(x[2] for x in seen) and pics == [900] * len(STOPS) and fonts >= 2 and osc > 100 and off, f'meaning shown {off}, "{ready}", {len(pics)} pictures, fonts {fonts}, tones {osc}'); f.c.close()
    ok('No script errors in the whole run', not errors, str(errors[:3])); br.close()
print(f'\n{sum(g for _, g in results)} of {len(results)} checks passed'); sys.exit(0 if all(g for _, g in results) else 1)
