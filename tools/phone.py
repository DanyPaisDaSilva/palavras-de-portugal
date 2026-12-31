"""A phone-sized browser that plays the game with a finger: used by play-test.py, play-all.py and check-seasons.py."""
import json, os, re, subprocess, sys, threading, functools, http.server, unicodedata, shutil
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = next((a for a in sys.argv[1:] if '/' in a), os.environ.get('SHOTS'))      # where pictures of the screens go
ALL = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('levels.js','utf8');console.log(JSON.stringify(new Function(s+';return {STOPS,SEASONS,DISTRICTS}')()))"], cwd=ROOT))
STOPS, SEASONS, DISTRICTS = ALL['STOPS'], ALL['SEASONS'], ALL['DISTRICTS']
SUMMER = [q for q in STOPS if q['season'] == 'verao']; AUTUMN = [q for q in STOPS if q['season'] == 'outono']; NEWS = [q for q in SUMMER if q.get('replaces')]
season = lambda q: next(z for z in SEASONS if z['id'] == q['season'])
MEAN = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('meanings.js','utf8');console.log(JSON.stringify(new Function(s+';return MEANINGS')()))"], cwd=ROOT))
THREE = [next(q for q in STOPS if q['id'] == i) for i in ('bucaco', 'luso', 'coimbra')]      # a tiny game, for the checks on moving levels and finishing districts
FIRST = [q for q in SUMMER if q['district'] == STOPS[0]['district']]; F = len(FIRST)
plain = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w) if not unicodedata.combining(c)).upper()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self): self.send_header('Cache-Control', 'no-store'); super().end_headers()
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=os.path.dirname(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/{os.path.basename(ROOT)}/'      # a subfolder, like GitHub Pages
KEY = 'palavras-de-portugal'; results = []; errors = []
def ok(name, good, proof=''):
    results.append((name, bool(good))); print(('PASS ' if good else 'FAIL ') + name + (f'  [{proof}]' if proof else ''), flush=True)

HINTS = 2
def rec(done=True, **k): return {'set': 0, 'done': done, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': HINTS, 'tail': 0, 'tips': [], **k}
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
    w = {'v': 3, 'cur': cur or (done[-1]['id'] if done else STOPS[0]['id']), 'sound': True, 'seenW': True, 'seenP': True, 'opened': [], 'seen': [], 'told': [], 'turns': 0, 'stops': {q['id']: rec() for q in done}}
    if AUTUMN and all(q['id'] in w['stops'] for q in SUMMER): w['opened'] = ['outono']; w['seen'] = ['outono']
    more = k.pop('stops', {}); w.update(k); w['stops'].update(more); return w
def lines_of(w): t = json.dumps(w, ensure_ascii=False); return t

def HOOKED():          # the game with a way in for the tests: __e runs a line inside it
    t = open(f'{ROOT}/game.js', encoding='utf8').read().rstrip(); assert t.endswith('}'); return t[:-1] + ';window.__e=s=>eval(s)}'
# a sign, a padlock or the flag: false when there is none, true when it can be seen, 'hidden' when it is there but can't be seen
SEEN = "e=>!e?false:[...e.querySelectorAll('rect,path,circle')].every(x=>{const r=x.getBoundingClientRect();return Math.max(r.width,r.height)>2&&x.checkVisibility({opacityProperty:true,visibilityProperty:true})})||'hidden'"
class Phone:
    def __init__(s, br, w=390, h=700, sw='block', sharp=2, **k):
        s.c = br.new_context(viewport={'width': w, 'height': h}, has_touch=True, device_scale_factor=sharp, service_workers=sw, **k); s.p = s.c.new_page()
        s.p.on('pageerror', lambda e: errors.append(str(e)))
        s.p.add_init_script("window.__osc=0;const f=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__osc++;return f.call(this)}")
        if sw == 'block': s.p.add_init_script('delete Navigator.prototype.serviceWorker')      # played online, like on a phone that can\'t store files
        if sw == 'block': s.p.route('**/game.js', lambda q: q.fulfill(body=HOOKED(), content_type='text/javascript'))
        s.cd = s.c.new_cdp_session(s.p)
    def go(s, wait=500): s.p.goto(URL); s.p.wait_for_timeout(wait); s.off(); return s
    def off(s): s.js("()=>{document.getElementById('map').className='';document.getElementById('home').classList.remove('open');document.getElementById('loading').classList.remove('open')}")      # the game opens on the home screen: put it away, whatever level is under it
    def reload(s, wait=500): s.p.reload(); s.p.wait_for_timeout(wait); s.off()
    def js(s, e, *a): return s.p.evaluate(e, *a)
    def wait(s, ms): s.p.wait_for_timeout(ms)
    def shot(s, n):
        if OUT: os.makedirs(OUT, exist_ok=True); s.p.screenshot(path=f'{OUT}/{n}.png')
    def T(s, t, x=0, y=0): s.cd.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if t == 'touchEnd' else [{'x': x, 'y': y}]})
    def st(s): return s.js("k=>{const c=[0,1].map(i=>JSON.parse(localStorage.getItem(k+'-'+i))).filter(Boolean).sort((a,b)=>b.n-a.n)[0];return JSON.parse(c.data)}", KEY)
    def cur(s): w = s.st(); return w['stops'][w['cur']]
    def e(s, x): return s.js("x=>window.__e(x)", x)
    def open(s, w=None, wait=700, old=None):
        """Opens the game as she would: on the home screen. w: progress to start with. old: a record of localStorage from an older version."""
        s.p.goto(URL); s.wait(150)
        if w is not None or old is not None:
            s.js("localStorage.clear()"); s.write(w) if w is not None else s.js("d=>{for(const k in d)localStorage.setItem(k,d[k])}", old); s.p.reload()
        s.wait(wait); return s
    def calm(s): pass                                                                       # play-test.py waits here until the game listens to taps again
    def again(s, wait=700): s.p.reload(); s.wait(wait)                                     # closed and opened again
    def text(s, q): return s.js("q=>document.querySelector(q)?.innerText.trim().replace(/\\s*\\n+\\s*/g,' ')??null", q)
    def on(s): return s.js("()=>{const h=document.getElementById('home'),m=document.getElementById('map');return document.getElementById('loading').classList.contains('open')?'load':h.classList.contains('open')?'home':m.classList.contains('all')?'map':m.classList.contains('dist')?'district':m.classList.contains('one')?'large':document.getElementById('app').dataset.phase}")
    def cards(s): return s.js("q=>{const seen=eval(q);return [...document.querySelectorAll('.season')].map(c=>({name:c.querySelector('p').firstChild.textContent,small:c.querySelector('small').textContent,lock:seen(c.querySelector('.lk')),sign:seen(c.querySelector('.sign')),img:c.querySelector('img')?.getAttribute('src')??null}))}", SEEN)
    def write(s, w, v=3): w = {**w, 'v': v} if v > 2 else w; s.js('''([k,t])=>{const s=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)};for(const i of [0,1])localStorage.setItem(k+'-'+i,JSON.stringify({v:%d,n:Date.now(),sum:s(t),data:t}))}''' % v, [KEY, json.dumps(w)])
    def put(s, whole={}, **k):
        w = s.st(); w.update(whole); w['stops'][w['cur']].update(k); w['seen'] = w.get('opened', []); s.write(w); s.reload()
    def msg(s): return s.js("document.getElementById('msg').textContent")
    def meaning(s): return s.js("(m=>m.className==='mean'?[m.children[0].textContent,m.children[1].textContent]:null)(document.getElementById('msg'))")
    def phase(s): return s.js("document.getElementById('app').dataset.phase")
    def spots(s, w):
        L = s.js("[...document.querySelectorAll('.let')].map(l=>{const r=l.getBoundingClientRect();return [l.textContent,r.x+r.width/2,r.y+r.height/2]})"); u = []; q = []
        for ch in plain(w):
            i = next(i for i, l in enumerate(L) if l[0] == ch and i not in u); u.append(i); q.append(L[i][1:])
        return q
    def swipe(s, w, wait=1050, up=True):
        q = s.spots(w); s.T('touchStart', *q[0]); [s.T('touchMove', *a) for a in q[1:]]
        if up: s.wait(60); s.T('touchMove', q[-1][0] + 1, q[-1][1]); s.T('touchEnd'); s.wait(wait)      # the finger rests before it leaves: after a swipe that takes no time, Chrome ignores the next tap
    def set(s): w = s.st(); return next(q for q in STOPS if q['id'] == w['cur'])['sets'][w['stops'][w['cur']]['set']]
    def cells(s): return pieces(s.set())
    def words(s): return iter(answers(s.set()))
    def drag(s, i, off=0, up=True):
        a = s.cells()[i]; r = min(v[0] for v in a); k = min(v[1] for v in a); h = max(v[0] for v in a) - r + 1; w = max(v[1] for v in a) - k + 1
        cx, cy, bx, by, z = s.js("""i=>{const r=[...document.querySelectorAll('.piece')[i].querySelectorAll('u')].map(u=>u.getBoundingClientRect()),b=document.getElementById('board').getBoundingClientRect(),m=(f,k)=>Math[f](...r.map(a=>a[k]));return [(m('min','left')+m('max','right'))/2,(m('min','top')+m('max','bottom'))/2,b.x,b.y,b.width/Math.sqrt(document.getElementById('board').children.length)]}""", i)
        s.T('touchStart', cx, cy); x = bx + (k + w / 2) * z + off; y = by + (r + h) * z + 34
        for q in range(1, 9): s.T('touchMove', cx + (x - cx) * q / 8, cy + (y - cy) * q / 8)
        if up: s.T('touchEnd'); s.wait(620)
    def find_all(s):
        for w in s.words(): s.swipe(w)
        s.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); s.wait(500)
    def picture(s):
        for i in range(len(s.cells())): s.drag(i)
        s.p.wait_for_function("document.getElementById('app').dataset.phase==='end'", timeout=5000); s.wait(700)
    lit = lambda s: s.js("[...document.querySelectorAll('#board i')].map((e,i)=>e.className||getComputedStyle(e).backgroundColor!=='rgb(243, 247, 255)'?i:-1).filter(i=>i>=0)")
    showing = lambda s: s.js("getComputedStyle(document.getElementById('show')).display!=='none'")
    label = lambda s: s.js("document.getElementById('hint').innerText.trim().split(/\\s+/)")

def tap(f, d):
    """Taps the middle of a district on the map."""
    f.calm()
    x, y = f.js("d=>{const q=new DOMPoint(MAP.districts[d].x,MAP.districts[d].y).matrixTransform(document.getElementById('pt').getScreenCTM());return [q.x,q.y]}", d)
    f.T('touchStart', x, y); f.wait(70); f.T('touchEnd'); f.wait(300)
state = lambda f, d: f.js("d=>[...document.querySelector(`[data-d=${d}]`).classList].pop()", d)
def scan(f):
    """What the map shows for every level of the season it shows: its text and whether it has a picture. Starts and ends on the whole map."""
    out = {}; S = f.js("()=>STOPS.filter(q=>q.season===document.documentElement.dataset.season)"); n = max(q['place'] for q in S)
    for d in dict.fromkeys(q['district'] for q in S):
        tap(f, d); here = f.js("document.getElementById('map').classList.contains('dist')"); cards = f.js("[...document.querySelectorAll('#grid>*')].map(c=>[c.textContent.trim(),!!c.querySelector('img')])") if here else [['Ainda por descobrir', False]] * n
        for q in S:
            if q['district'] == d: out[q['id']] = cards[q['place'] - 1]
        if here: f.p.click('#back'); f.wait(450)
    return [out[q['id']] for q in S]
def album(f):
    f.p.click('#bMap'); f.wait(500)
    if f.on() == 'district': f.p.click('#back'); f.wait(450)      # in a replay the button leads to the pictures of the district
    return scan(f)
def big(f, i):
    if not f.js("document.getElementById('map').classList.contains('open')"): f.p.click('#bMap'); f.wait(500)
    if f.on() == 'district': f.p.click('#back'); f.wait(500)
    tap(f, STOPS[i]['district']); f.wait(200); f.p.click(f'[data-i="{i}"]'); f.wait(500)

# what does not fit, overlaps, or is too small to tap on the screen as it is now
FIT = """()=>{const W=innerWidth,H=innerHeight,o=[],vis=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return s.visibility!=='hidden'&&s.display!=='none'&&r.width>0&&r.height>0&&+s.opacity>.05};
     const album=document.getElementById('map').classList.contains('open'),ask=document.getElementById('ask').classList.contains('open'),root=ask?document.getElementById('ask'):album?document.getElementById('map'):document.getElementById('app');
     if(document.documentElement.scrollHeight>H||document.documentElement.scrollWidth>W)o.push('page scrolls');if(album&&(root.scrollHeight>root.clientHeight||root.scrollWidth>root.clientWidth))o.push('album scrolls '+root.scrollHeight);
     for(const e of root.querySelectorAll('button,h1,h2,p,#labels span,#galo,#board,.piece u,.card')){if(!vis(e)||(!album&&e.closest('#map'))||(!ask&&e.closest('#ask'))||e.closest('#show')||e.id==='ok')continue;const r=e.getBoundingClientRect(),n=e.id||e.className||e.textContent;
      if(r.left<-1||r.top<-1||r.right>W+1||r.bottom>H+1)o.push(n+' outside');if(e.tagName==='BUTTON'&&(r.width<44||r.height<44))o.push(n+' '+Math.round(r.width)+'x'+Math.round(r.height));if(/BUTTON|SPAN|P|H1|H2/.test(e.tagName)&&e.scrollWidth>e.clientWidth+1)o.push(n+' text too wide: '+e.textContent)}
     const boxes=['#name','#labels','#msg','#plate','#galo','#acts','#board','#end','#bMap','#bSound'].map(q=>document.querySelector(q)).filter(e=>vis(e)&&!album).map(e=>[e.id,e.id==='labels'?[...e.children].reduce((a,c)=>{const r=c.getBoundingClientRect();return{left:Math.min(a.left,r.left),right:Math.max(a.right,r.right),top:Math.min(a.top,r.top),bottom:Math.max(a.bottom,r.bottom)}},{left:9e3,right:0,top:9e3,bottom:0}):e.getBoundingClientRect()]);
     for(let i=0;i<boxes.length;i++)for(let j=i+1;j<boxes.length;j++){const[a,r]=boxes[i],[b,q]=boxes[j],x=Math.min(r.right,q.right)-Math.max(r.left,q.left),y=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top),k=[a,b].join();if(x>2&&y>2&&!/name.*(bMap|bSound)|plate,galo|labels,msg/.test(k))o.push(k+' overlap '+Math.round(x)+'x'+Math.round(y))}
     const L=[...document.querySelectorAll('#labels span')].filter(vis);for(const s of L){const g=document.createRange();g.selectNodeContents(s);const r=g.getBoundingClientRect();if(r.width>s.getBoundingClientRect().width+1)o.push('label '+s.textContent)}
     const a=document.getElementById('name'),g=document.createRange();g.selectNodeContents(a);const r=g.getBoundingClientRect(),q=document.getElementById('bMap').getBoundingClientRect();if(!album&&r.left<q.right)o.push('title under Album button');return o}"""
