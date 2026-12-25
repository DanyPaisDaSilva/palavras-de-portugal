"""A phone-sized browser that plays the game with a finger: used by play-test.py and play-all.py."""
import json, os, re, subprocess, sys, threading, functools, http.server, unicodedata, shutil
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = next((a for a in sys.argv[1:] if '/' in a), None)      # where pictures of the screens go
STOPS = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('levels.js','utf8');console.log(JSON.stringify(new Function(s+';return STOPS')()))"], cwd=ROOT))
MEAN = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('meanings.js','utf8');console.log(JSON.stringify(new Function(s+';return MEANINGS')()))"], cwd=ROOT))
THREE = [next(q for q in STOPS if q['id'] == i) for i in ('bucaco', 'luso', 'coimbra')]      # a tiny game, for the checks on moving levels and finishing districts
FIRST = [q for q in STOPS if q['district'] == STOPS[0]['district']]; F = len(FIRST)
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

def before(stop):      # every earlier level finished: a level only opens when the ones before it are done
    return {q['id']: {'set': 0, 'done': True, 'found': [], 'placed': [], 'bonus': [], 'order': [], 'heat': 0, 'hints': 3, 'tips': []} for q in STOPS[:next(i for i, x in enumerate(STOPS) if x['id'] == stop['id'])]}

class Phone:
    def __init__(s, br, w=390, h=700, sw='block', **k):
        s.c = br.new_context(viewport={'width': w, 'height': h}, has_touch=True, device_scale_factor=2, service_workers=sw, **k); s.p = s.c.new_page()
        s.p.on('pageerror', lambda e: errors.append(str(e)))
        s.p.add_init_script("window.__osc=0;const f=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__osc++;return f.call(this)}")
        s.cd = s.c.new_cdp_session(s.p)
    def go(s, wait=500): s.p.goto(URL); s.p.wait_for_timeout(wait); s.off(); return s
    def off(s): s.js("document.getElementById('map').className=''")                     # the game opens on the map: put it away, whatever level is under it
    def reload(s, wait=500): s.p.reload(); s.p.wait_for_timeout(wait); s.off()
    def js(s, e, *a): return s.p.evaluate(e, *a)
    def wait(s, ms): s.p.wait_for_timeout(ms)
    def shot(s, n):
        if OUT: os.makedirs(OUT, exist_ok=True); s.p.screenshot(path=f'{OUT}/{n}.png')
    def T(s, t, x=0, y=0): s.cd.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if t == 'touchEnd' else [{'x': x, 'y': y}]})
    def st(s): return s.js("k=>{const c=[0,1].map(i=>JSON.parse(localStorage.getItem(k+'-'+i))).filter(Boolean).sort((a,b)=>b.n-a.n)[0];return JSON.parse(c.data)}", KEY)
    def cur(s): w = s.st(); return w['stops'][w['cur']]
    def write(s, w): s.js('''([k,t])=>{const s=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)};for(const i of [0,1])localStorage.setItem(k+'-'+i,JSON.stringify({v:2,n:Date.now(),sum:s(t),data:t}))}''', [KEY, json.dumps(w)])
    def put(s, whole={}, **k):
        w = s.st(); w.update(whole); w['stops'][w['cur']].update(k); s.write(w); s.reload()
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
        if up: s.T('touchEnd'); s.wait(wait)
    def set(s): return next(q for q in STOPS if q['id'] == s.st()['cur'])['sets'][s.cur()['set']]
    def cells(s):
        by = {}
        for y, r in enumerate(s.set()['grid'].split()):
            for x, k in enumerate(r): by.setdefault(k, []).append((y, x))
        return sorted(by.values(), key=len)
    def words(s):
        need = [len(c) for c in s.cells()]; hs = s.set()['hints'].split()
        for n in need: w = next(h for h in hs if len(h) == n); hs.remove(w); yield w
    def drag(s, i, off=0, up=True):
        a = s.cells()[i]; r = min(v[0] for v in a); k = min(v[1] for v in a); h = max(v[0] for v in a) - r + 1; w = max(v[1] for v in a) - k + 1
        cx, cy, bx, by, z = s.js("""i=>{const r=[...document.querySelectorAll('.piece')[i].querySelectorAll('u')].map(u=>u.getBoundingClientRect()),b=document.getElementById('board').getBoundingClientRect(),m=(f,k)=>Math[f](...r.map(a=>a[k]));return [(m('min','left')+m('max','right'))/2,(m('min','top')+m('max','bottom'))/2,b.x,b.y,b.width/6]}""", i)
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
    f.p.touchscreen.tap(*f.js("d=>{const q=new DOMPoint(MAP.districts[d].x,MAP.districts[d].y).matrixTransform(document.getElementById('pt').getScreenCTM());return [q.x,q.y]}", d)); f.wait(300)
state = lambda f, d: f.js("d=>[...document.querySelector(`[data-d=${d}]`).classList].pop()", d)
def scan(f):
    """What the map shows for every level: its text and whether it has a picture. Starts and ends on the whole map."""
    out = {}
    for d in dict.fromkeys(q['district'] for q in f.js("STOPS")):
        tap(f, d); here = f.js("document.getElementById('map').classList.contains('dist')"); cards = f.js("[...document.querySelectorAll('#grid>*')].map(c=>[c.textContent.trim(),!!c.querySelector('img')])") if here else [['Ainda por descobrir', False]] * 6
        for q in f.js("STOPS"):
            if q['district'] == d: out[q['id']] = cards[q['place'] - 1]
        if here: f.p.click('#back'); f.wait(150)
    return [out[q['id']] for q in f.js("STOPS")]
def album(f): f.p.click('#bMap'); f.wait(350); return scan(f)
def big(f, i):
    if not f.js("document.getElementById('map').classList.contains('open')"): f.p.click('#bMap'); f.wait(350)
    tap(f, STOPS[i]['district']); f.p.click(f'[data-i="{i}"]'); f.wait(300)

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
