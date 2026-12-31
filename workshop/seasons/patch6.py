F='/home/claude/palavras-de-portugal/tools/phone.py';t=open(F,encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r('''"""A phone-sized browser that plays the game with a finger: used by play-test.py and play-all.py."""''','''"""A phone-sized browser that plays the game with a finger: used by play-test.py, play-all.py and check-seasons.py."""''')
r('''OUT = next((a for a in sys.argv[1:] if '/' in a), None)''','''OUT = next((a for a in sys.argv[1:] if '/' in a), os.environ.get('SHOTS'))''')
r('''STOPS = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('levels.js','utf8');console.log(JSON.stringify(new Function(s+';return STOPS')()))"], cwd=ROOT))''',
'''ALL = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('levels.js','utf8');console.log(JSON.stringify(new Function(s+';return {STOPS,SEASONS,DISTRICTS}')()))"], cwd=ROOT))
STOPS, SEASONS, DISTRICTS = ALL['STOPS'], ALL['SEASONS'], ALL['DISTRICTS']
SUMMER = [q for q in STOPS if q['season'] == 'verao']; AUTUMN = [q for q in STOPS if q['season'] == 'outono']; NEWS = [q for q in SUMMER if q.get('replaces')]
season = lambda q: next(z for z in SEASONS if z['id'] == q['season'])''')
r('''def before(stop):      # every earlier level finished: a level only opens when the ones before it are done
    return {q['id']: {'set': 0, 'done': True, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 3, 'tips': []} for q in STOPS[:next(i for i, x in enumerate(STOPS) if x['id'] == stop['id'])]}''',
'''HINTS = 2
def rec(done=True, **k): return {'set': 0, 'done': done, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': HINTS, 'tips': [], **k}
def before(stop):      # every earlier level finished: a level only opens when the ones before it are done
    return {q['id']: rec() for q in STOPS[:next(i for i, x in enumerate(STOPS) if x['id'] == stop['id'])]}
def pieces(s):         # the pieces of a set of letters as the game numbers them: from few to many letters
    by = {}
    for y, r in enumerate(s['grid'].split()):
        for x, k in enumerate(r): by.setdefault(k, []).append((y, x))
    return sorted(by.values(), key=len)
def answers(s):        # one hint word for every piece
    hs = s['hints'].split(); out = []
    for c in pieces(s): w = next(h for h in hs if len(h) == len(c)); hs.remove(w); out.append(w)
    return out
def whole(stop, k=0, **more):      # a level that was played to the end
    a = answers(stop['sets'][k]); return rec(True, set=k, found=[[i, plain(w)] for i, w in enumerate(a)], placed=list(range(len(a))), **more)
def world(done, cur=None, **k):    # progress: these levels are finished. Seasons open as the game would open them
    w = {'v': 3, 'cur': cur or (done[-1]['id'] if done else STOPS[0]['id']), 'tail': 0, 'sound': True, 'seenW': True, 'seenP': True, 'opened': [], 'seen': [], 'told': [], 'turns': 0, 'stops': {q['id']: rec() for q in done}}
    if AUTUMN and all(q['id'] in w['stops'] for q in SUMMER): w['opened'] = ['outono']; w['seen'] = ['outono']
    more = k.pop('stops', {}); w.update(k); w['stops'].update(more); return w
def lines_of(w): t = json.dumps(w, ensure_ascii=False); return t''')
r('''        s.cd = s.c.new_cdp_session(s.p)''','''        if sw == 'block': s.p.route('**/game.js', lambda q: q.fulfill(body=HOOKED(), content_type='text/javascript'))
        s.cd = s.c.new_cdp_session(s.p)''')
r('''class Phone:''','''def HOOKED():          # the game with a way in for the tests: __e runs a line inside it
    t = open(f'{ROOT}/game.js', encoding='utf8').read().rstrip(); assert t.endswith('}'); return t[:-1] + ';window.__e=s=>eval(s)}'
class Phone:''')
r('''    def off(s): s.js("document.getElementById('map').className=''")                     # the game opens on the map: put it away, whatever level is under it''',
'''    def off(s): s.js("()=>{document.getElementById('map').className='';document.getElementById('home').classList.remove('open');document.getElementById('load').classList.remove('open')}")      # the game opens on the home screen: put it away, whatever level is under it''')
r('''    def write(s, w): s.js(''','''    def e(s, x): return s.js("x=>window.__e(x)", x)
    def open(s, w=None, wait=700, old=None):
        """Opens the game as she would: on the home screen. w: progress to start with. old: a record of localStorage from an older version."""
        s.p.goto(URL); s.wait(150)
        if w is not None or old is not None:
            s.js("localStorage.clear()"); s.write(w) if w is not None else s.js("d=>{for(const k in d)localStorage.setItem(k,d[k])}", old); s.p.reload()
        s.wait(wait); return s
    def again(s, wait=700): s.p.reload(); s.wait(wait)                                     # closed and opened again
    def text(s, q): return s.js("q=>document.querySelector(q)?.innerText.trim().replace(/\\\\s*\\\\n+\\\\s*/g,' ')??null", q)
    def on(s): return s.js("()=>{const h=document.getElementById('home'),m=document.getElementById('map');return document.getElementById('load').classList.contains('open')?'load':h.classList.contains('open')?'home':m.classList.contains('all')?'map':m.classList.contains('dist')?'district':m.classList.contains('one')?'large':document.getElementById('app').dataset.phase}")
    def cards(s): return s.js("[...document.querySelectorAll('.season')].map(c=>({name:c.querySelector('p').firstChild.textContent,small:c.querySelector('small').textContent,lock:!!c.querySelector('.lk'),sign:!!c.querySelector('.sign'),img:c.querySelector('img')?.getAttribute('src')??null}))")
    def write(s, w, v=3): w = {**w, 'v': v} if v > 2 else w; s.js(''')
r("JSON.stringify({v:2,n:Date.now(),sum:s(t),data:t}))}''', [KEY, json.dumps(w)])","JSON.stringify({v:%d,n:Date.now(),sum:s(t),data:t}))}''' % v, [KEY, json.dumps(w)])")
r('''        w = s.st(); w.update(whole); w['stops'][w['cur']].update(k); s.write(w); s.reload()''','''        w = s.st(); w.update(whole); w['stops'][w['cur']].update(k); w['seen'] = w.get('opened', []); s.write(w); s.reload()''')
r('''    def cells(s):
        by = {}
        for y, r in enumerate(s.set()['grid'].split()):
            for x, k in enumerate(r): by.setdefault(k, []).append((y, x))
        return sorted(by.values(), key=len)
    def words(s):
        need = [len(c) for c in s.cells()]; hs = s.set()['hints'].split()
        for n in need: w = next(h for h in hs if len(h) == n); hs.remove(w); yield w''','''    def cells(s): return pieces(s.set())
    def words(s): return iter(answers(s.set()))''')
r('b.width/6]}""", i)','b.width/Math.sqrt(document.getElementById(\'board\').children.length)]}""", i)')
open(F,'w',encoding='utf8').write(t)
