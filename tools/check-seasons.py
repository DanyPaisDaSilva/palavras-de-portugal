"""Checks the seasons: home screen, loading, updates, hints, the rooster, old progress, new levels. One line per check, named as in the design document.

  python3 tools/check-seasons.py            every group
  python3 tools/check-seasons.py H C        only these groups
  SHOTS=folder/ python3 tools/check-seasons.py V       also keeps pictures of the screens

tools/phones/ holds progress that was really played with the version from before the seasons."""
import tempfile, time, random, traceback
from phone import *
CLI = [a for a in sys.argv[1:] if '/' not in a]; PHONES = f'{ROOT}/tools/phones/'; KB = lambda n: f'{n / 1000:.0f} KB'
old = lambda n: json.load(open(PHONES + n + '.json', encoding='utf8'))
def inside(d): c = max((json.loads(v) for k, v in d.items() if k in (KEY + '-0', KEY + '-1')), key=lambda c: c['n']); return json.loads(c['data'])      # the progress in a record of localStorage
SUMS = '''s=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)}'''
def before2(w, tail=None):      # progress as version 2 saved it
    if tail is not None: w = {**w, 'tail': tail}
    t = json.dumps(w, ensure_ascii=False); h = 5381
    for u in t.encode('utf-16-le')[::1] and [int.from_bytes(t.encode('utf-16-le')[i:i + 2], 'little') for i in range(0, 2 * len(t.encode('utf-16-le')) // 2, 2)]: h = ((h * 33) ^ u) & 0xffffffff
    s = ''; n = h
    while n: s = '0123456789abcdefghijklmnopqrstuvwxyz'[n % 36] + s; n //= 36
    return {f'{KEY}-{i}': json.dumps({'v': 2, 'n': 5 + i, 'sum': s or '0', 'data': t}, ensure_ascii=False) for i in (0, 1)}
at = lambda i: next(q for q in STOPS if q['id'] == i)
place = lambda q: f"{season(q)['name']}, {q['name']}"
HALFWAY = lambda q, n=2, k=0, **m: rec(False, set=k, found=[[i, plain(w)] for i, w in enumerate(answers(q['sets'][k])[:n])], **m)
def AUTUMN_PHONE(**k):      # summer 120 of 120, autumn 30 of 140, the 31st level half done
    done = SUMMER + AUTUMN[:30]; q = AUTUMN[30]; w = world(done, q['id'], stops={**{d['id']: whole(d, at=i + 1) for i, d in enumerate(done)}, q['id']: HALFWAY(q, 3, at=999, tail=4)}, turns=999); w.update(k); return w
def made_up(f, stops, seasons=None):      # other levels than the real ones, for one phone
    f.p.unroute('**/levels.js'); f.p.route('**/levels.js', lambda r: r.fulfill(body='const DISTRICTS=%s;const SEASONS=%s;const STOPS=%s;' % tuple(json.dumps(x, ensure_ascii=False) for x in (DISTRICTS, seasons or SEASONS, stops)), content_type='text/javascript')); return f
button = lambda f: f.text('#play') if f.js("getComputedStyle(document.getElementById('play')).display!=='none'&&document.getElementById('home').classList.contains('open')") else None
line = lambda f: f.text('#line_'); told = lambda f: f.text('#tell'); lamp = lambda f, q='#galo': f.js("q=>[...document.querySelectorAll(q+' .fe path')].filter(e=>e.getAttribute('fill')!=='#e4dcc6').length", q)
feathers = lambda f, q='#galo': f.js("q=>document.querySelectorAll(q+' .fe').length", q)
def visible(f):      # how many exclamation marks the map shows, or -1 when one of them can't be seen
    a = f.js("q=>[...document.querySelectorAll('#pt .new')].map(eval(q))", SEEN); return len(a) if all(x is True for x in a) else -1
name = lambda f: f.text('#name'); signs = lambda f: sorted({d['id'] for d in DISTRICTS if d['id'] in f.e("[...new Set(marks(M).map(i=>STOPS[i].district))].filter(d=>d!==goal())")}) if visible(f) else []
glow = lambda f: f.js("[...document.querySelectorAll('.land.now')].map(e=>e.dataset.d)"); flag = lambda f: f.js("(q=>{const g=document.querySelector('.flag');return g&&eval(q)(g)===true?[g.querySelector('text').textContent,g.querySelectorAll('circle.got').length,g.querySelectorAll('circle').length]:null})(" + json.dumps(SEEN) + ")")
def map_of(f, k): f.p.click(f'.season:nth-child({k})'); f.wait(550)
def district(f, d): tap(f, d); f.wait(300); return f.js("q=>{const seen=eval(q);return [...document.querySelectorAll('#grid>*')].map(c=>({text:c.innerText.trim().replace(/\\s*\\n+\\s*/g,' '),img:!!c.querySelector('img'),sign:seen(c.querySelector('.sign')),small:seen(c.querySelector('.sign.small')),go:c.tagName==='BUTTON'}))}", SEEN)
def finish_level(f):      # the open puzzle, from the words to the finished picture, by hand
    have = [x[1] for x in f.cur()['found']]
    for w in f.words():
        if plain(w) not in have: f.swipe(w, 500)
    f.wait(400); f.p.touchscreen.tap(f.p.viewport_size['width'] / 2, 330); f.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); f.wait(450)
    for i in range(len(f.cells())):
        if i not in f.cur()['placed']: f.drag(i)
    f.p.wait_for_function("document.getElementById('app').dataset.phase==='end'", timeout=6000); f.wait(700)
def last_piece(q, k=0): a = answers(q['sets'][k]); return rec(False, set=k, found=[[i, plain(w)] for i, w in enumerate(a)], placed=list(range(1, len(a))), at=9999)      # one piece is missing
def end_with(f, q, w):    # q is finished by its last piece, everything else as in w
    w = {**w, 'cur': q['id'], 'turns': 9999}; w['stops'] = {**w['stops'], q['id']: last_piece(q)}; f.open(w); f.p.click('#play'); f.wait(600); f.drag(0); f.p.wait_for_function("document.getElementById('app').dataset.phase==='end'", timeout=6000); f.wait(700); return f

GROUPS = {}
def group(k):
    def add(fn): GROUPS[k] = fn; return fn
    return add
def check(n, text, good, proof=''): ok(f'{n}. {text}', good, str(proof)[:900])

# ------------------------------------------------------------------ websites that change, break and go offline
def old_site(to):
    """The version from before the seasons: from git, or from the folder in OLD."""
    o = os.environ.get('OLD', '')
    if subprocess.run(['git', 'cat-file', '-e', '80095e9'], cwd=ROOT, capture_output=True).returncode == 0:
        os.makedirs(to); a = subprocess.Popen(['git', 'archive', '80095e9'], cwd=ROOT, stdout=subprocess.PIPE); subprocess.check_call(['tar', 'x', '-C', to], stdin=a.stdout)
    else: shutil.copytree(o, to)
class Site:
    """A web server with a subfolder like GitHub Pages. slow: seconds per file, broken: files that fail (how often), down: no connection at all."""
    def __init__(s, folder, slow=0):
        s.tmp = tempfile.mkdtemp(); s.asked = []; s.sent = []; s.broken = {}; s.down = s.hang = False; s.slow = slow; s.path = folder; me = s
        class U(H):
            def translate_path(h, p): return os.path.join(me.path, p.split('?')[0].split('/jogo/', 1)[-1])
            def do_GET(h):
                p = h.path.split('?')[0].split('/jogo/', 1)[-1] or 'index.html'
                if me.down: h.close_connection = True; h.connection.close(); return
                while me.hang: time.sleep(.2)
                me.asked.append((time.time(), p))
                if me.slow and p.startswith('pictures/'): time.sleep(me.slow)
                if me.broken.get(p, 0) > 0: me.broken[p] -= 1; h.send_error(503); return
                if me.down: h.connection.close(); return
                if p == 'index.html': h.path = '/jogo/index.html'
                super().do_GET(); me.sent.append((time.time(), p))
        s.srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(U, directory='/')); s.srv.daemon_threads = True; s.srv.handle_error = lambda *a: None
        threading.Thread(target=s.srv.serve_forever, daemon=True).start(); s.url = f'http://127.0.0.1:{s.srv.server_port}/jogo/'
    def close(s): s.srv.shutdown(); s.srv.server_close(); shutil.rmtree(s.tmp, ignore_errors=True)
WATCH = """(()=>{window.__log=[];const t0=performance.now();let last='';navigator.serviceWorker?.addEventListener('message',e=>{if(e.data?.full)window.__full=performance.now()-t0});navigator.serviceWorker?.ready.then(()=>window.__ready=performance.now()-t0);
 const go=()=>{const l=document.getElementById('loading'),b=document.querySelector('#lb i'),h=document.getElementById('home');if(l&&b&&h){const s=+(/scaleX\\(([\\d.]+)/.exec(b.style.transform)||[0,0])[1],f=[...document.querySelectorAll('#lg .fe path')],x=[l.classList.contains('open'),s,f.filter(e=>e.getAttribute('fill')!=='#e4dcc6').length,f.length,h.classList.contains('open'),document.getElementById('lt').textContent+' '+document.getElementById('ls').innerText.replace(/\\n/g,' ')];
  if(JSON.stringify(x)!==last){last=JSON.stringify(x);window.__log.push([Math.round(performance.now()-t0),...x])}}requestAnimationFrame(go)};requestAnimationFrame(go)})()"""
STORED = "caches.open('palavras-de-portugal-files').then(c=>c.keys()).then(k=>k.map(q=>decodeURI(new URL(q.url).pathname.split('/jogo/')[1])))"
LOADING = 'A preparar o teu jogo. Só demora da primeira vez. Deixa o jogo aberto.'; NONET = 'Sem internet. Continua assim que houver ligação.'
def visit(c, url, wait=0, script=WATCH):
    p = c.new_page(); p.on('pageerror', lambda e: errors.append(str(e))); p.add_init_script(script); p.goto(url)
    if wait: p.wait_for_timeout(wait)
    return p
home_ = "document.getElementById('home').classList.contains('open')&&!document.getElementById('loading').classList.contains('open')"

@group('L')
def loading(br):
    new = lambda: br.new_context(viewport={'width': 390, 'height': 797}, has_touch=True)
    s = Site(ROOT, .02); c = new(); p = visit(c, s.url, 700); first = p.evaluate("()=>({open:document.getElementById('loading').classList.contains('open'),galo:!!document.querySelector('#lg svg.g'),name:document.querySelector('#loading h2').innerText.replace(/\\n/g,' '),bar:document.getElementById('lb').getBoundingClientRect().width,text:document.getElementById('lt').innerText+' '+document.getElementById('ls').innerText.replace(/\\n/g,' ')})")
    if OUT: p.wait_for_timeout(2500); p.screenshot(path=f'{OUT}/loading.png')
    check('L1', 'NEW opens the game: rooster, name, bar and the loading text', first['open'] and first['galo'] and first['name'] == 'Palavras de Portugal' and first['bar'] > 200 and first['text'] == LOADING, first)
    p.wait_for_function(home_, timeout=120000); log = p.evaluate('window.__log'); on = [x for x in log if x[1]]; bar = [x[2] for x in on]
    check('L2', 'The bar goes from empty to full and never back', bar[0] == 0 and bar[-1] == 1 and bar == sorted(bar) and len(set(bar)) > 20, f'{len(set(bar))} steps from {bar[0]} to {bar[-1]}')
    col = [x[3] for x in on]; check('L3', '5 grey feathers get their colours one by one, all 5 when the bar is full', on[0][4] == 5 and col[0] == 0 and sorted(set(col)) == [0, 1, 2, 3, 4, 5] and col == sorted(col) and all(x[3] == 5 for x in on if x[2] == 1) and all(x[3] == int(x[2] * 5 + .001) for x in on), f'{on[0][4]} feathers, coloured {sorted(set(col))}')
    ready = p.evaluate('window.__ready'); shown = next(x[0] for x in log if not x[1] and x[5]); check('L4', 'When everything is stored, the home screen opens within 2 seconds, without a tap', 0 <= shown - ready < 2000, f'{(shown - ready) / 1000:.1f} s after the last file')
    c.close()
    # the connection drops half way and returns
    c = new(); s.asked.clear(); s.sent.clear(); p = visit(c, s.url); p.wait_for_function("window.__log?.at(-1)?.[2]>.45", timeout=60000); s.down = True; c.set_offline(True); t = time.time(); p.wait_for_function(f"document.getElementById('lt').textContent.startsWith('Sem internet')", timeout=12000); gone = time.time() - t; txt = p.evaluate("document.getElementById('lt').innerText+' '+document.getElementById('ls').innerText.replace(/\\n/g,' ')")
    if OUT: p.screenshot(path=f'{OUT}/loading-offline.png')
    check('L5', 'The connection drops half way: within 10 seconds the text says so', gone < 10 and txt == NONET, f'{gone:.1f} s, "{txt}"')
    p.wait_for_timeout(4000); have = set(p.evaluate(STORED)); n0 = len(s.asked); s.down = False; c.set_offline(False); t = time.time(); part = p.evaluate("window.__log.at(-1)[2]"); p.wait_for_function(f"window.__log.at(-1)[2]>{part}", timeout=15000); back = time.time() - t; p.wait_for_function(home_, timeout=120000); again = sorted({x[1] for x in s.asked[n0:]} & have - {'sw.js', 'index.html'})
    check('L6', 'The connection returns: loading goes on within 10 seconds, and no stored file is downloaded again', back < 10 and not again and len(have) > 20, f'{back:.1f} s, {len(have)} files were stored, downloaded again {again}'); c.close()
    # one file fails three times
    c = new(); bad = SUMMER[40]['picture']; s.broken = {bad: 3}; s.asked.clear(); p = visit(c, s.url); p.wait_for_function(home_, timeout=180000); log = p.evaluate('window.__log'); tries = sum(x[1] == bad for x in s.asked)
    check('L7', 'One file fails three times: the game tries again by itself, finishes, and never says Sem internet', tries >= 4 and not any('Sem internet' in x[6] for x in log if x[1]) and all(x[6] == LOADING for x in log if x[1]), f'{tries} tries for {bad}'); c.close()
    # closed half way
    c = new(); s.asked.clear(); p = visit(c, s.url); p.wait_for_function("window.__log?.at(-1)?.[2]>.5", timeout=60000); have = set(p.evaluate(STORED)); p.close(); time.sleep(1.5); n0 = len(s.asked); p = visit(c, s.url, 400); more = p.evaluate("document.getElementById('loading').classList.contains('open')"); p.wait_for_function(home_, timeout=120000); again = [x[1] for x in s.asked[n0:] if x[1].startswith('pictures/')]; twice = sorted({f for f in again if f in have}); log = p.evaluate('window.__log')
    # the page itself shows two pictures from the net while nothing is stored: those are not part of the download
    own = {q['picture'] for q in STOPS[:2]}; check('L8', 'Closed half way and opened again: loading goes on, and no stored file is downloaded again', more and not set(twice) - own and len(have) > 40, f'{len(have)} files were stored, downloaded again {sorted(set(twice) - own)}'); c.close()
    # the phone refuses to store files
    got = []
    for how in ('no offline storage', 'full'):
        c = new(); p = c.new_page(); p.on('pageerror', lambda e: errors.append(str(e)))
        if how == 'full': p.add_init_script(WATCH); cd = c.new_cdp_session(p); cd.send('Storage.overrideQuotaForOrigin', {'origin': s.url.split('/jogo')[0], 'quotaSize': 3000000})
        else: p.add_init_script('delete Navigator.prototype.serviceWorker;delete window.caches'); p.add_init_script(WATCH)
        t = time.time(); p.goto(s.url); p.wait_for_function(home_, timeout=60000); log = p.evaluate('window.__log'); opened = next(x[0] for x in log if not x[1] and x[5]); refused = p.evaluate('window.__full') if how == 'full' else 0
        f = Phone.__new__(Phone); f.p = p; f.c = c; f.cd = c.new_cdp_session(p); p.tap('#play'); p.wait_for_timeout(700); finish_level(f); got.append((how, None if refused is None else round((opened - refused) / 1000, 2), f.cur()['done'])); c.close()
    check('L9', 'The phone refuses to store files: the home screen opens within 2 seconds, and the first level can be finished', all(x[1] is not None and 0 <= x[1] < 2 and x[2] for x in got), got); s.close()
    # an old version whose first download never ended
    tmp = tempfile.mkdtemp(); old_site(tmp + '/a'); s = Site(tmp + '/a'); LAST = 'pictures/viseu.jpg'; s.broken = {LAST: 99}; c = new(); p = visit(c, s.url, 500); p.evaluate("d=>{localStorage.clear();for(const k in d)localStorage.setItem(k,d[k])}", old('three')); p.wait_for_timeout(6000); half = len(p.evaluate(STORED)); p.close(); s.broken = {}; s.path = ROOT; s.slow = .01
    p = visit(c, s.url, 500); seen = p.evaluate("document.getElementById('loading').classList.contains('open')"); p.wait_for_function(home_, timeout=120000); small = p.evaluate("document.querySelector('.season small').textContent")
    check('L10', "Today's version whose first download never ended gets the update: loading screen, then 3 de 120", half > 20 and seen and small == '3 de 120', f'{half} files before, then {small}'); c.close(); s.close(); shutil.rmtree(tmp)

@group('U')
def update(br):
    tmp = tempfile.mkdtemp(); old_site(tmp + '/a'); s = Site(tmp + '/a'); c = br.new_context(viewport={'width': 390, 'height': 797}, has_touch=True); READY = "document.getElementById('ready').textContent!==''"
    p = visit(c, s.url); p.wait_for_function(READY, timeout=60000); p.evaluate("d=>{localStorage.clear();for(const k in d)localStorage.setItem(k,d[k])}", old('DONE')); p.close(); p = visit(c, s.url, 900); before = p.evaluate('typeof SEASONS'); p.close()
    s.path = ROOT; s.asked.clear(); s.slow = .01; same = lambda f: os.path.exists(f'{tmp}/a/{f}') and open(f'{tmp}/a/{f}', 'rb').read() == open(f'{ROOT}/{f}', 'rb').read(); keep = [q['picture'] for q in SUMMER if same(q['picture'])]; redrawn = [q for q in SUMMER if not q.get('replaces') and not same(q['picture'])]
    # half way through the update the connection drops
    p = visit(c, s.url); p.wait_for_function("caches.open('palavras-de-portugal-files').then(c=>c.keys()).then(k=>k.length>200)", timeout=120000); s.down = True; c.set_offline(True); p.wait_for_timeout(1500); works = p.evaluate("typeof SEASONS==='undefined'&&document.getElementById('map').classList.contains('open')"); have = set(p.evaluate(STORED)); p.close(); p = visit(c, s.url, 900); still = p.evaluate("typeof SEASONS==='undefined'&&document.getElementById('tell').textContent"); p.close(); s.down = False; c.set_offline(False); n0 = len(s.asked)
    u4 = lambda: sorted({x[1] for x in s.asked[n0:]} & (have - old_only))
    old_only = {'index.html', 'style.css', 'levels.js', 'meanings.js', 'game.js', 'sw.js', 'map.js', 'manifest.webmanifest'}
    # she opens it again and plays on: when everything is stored, the new version starts by itself
    p = visit(c, s.url, 900); p.evaluate("document.querySelector('#sea').dispatchEvent(new MouseEvent('click',{bubbles:true}))"); mine = p.evaluate("typeof SEASONS==='undefined'"); p.wait_for_function("typeof SEASONS==='object'", timeout=180000, polling=300); p.wait_for_function(home_, timeout=9000); small = p.evaluate("document.querySelector('.season small').textContent")
    check('U1', 'The update arrives while the version from before the seasons is open: when everything is stored, the new version starts by itself, with the progress', before == 'undefined' and mine and small == '109 de 120', f'old game first {mine}, then {small}'); p.close(); time.sleep(1)
    # opened again without news: online and offline
    took = {}
    for how in ('online', 'offline'):
        c.set_offline(how == 'offline'); s.down = how == 'offline'; p = visit(c, s.url); p.wait_for_function(home_, timeout=15000); log = p.evaluate('window.__log'); took[how] = next(x[0] for x in log if not x[1] and x[5]) / 1000, any(x[1] for x in log), {x[6].strip() for x in log if x[1]}, p.evaluate("document.querySelector('.season small').textContent"); p.close()
    c.set_offline(False); s.down = False; check('U2', 'Opened again without a new version: the loading screen, then the home screen within 3 seconds, also without internet', all(a < 3 and b and x == {'A preparar o teu jogo.'} and y == '109 de 120' for a, b, x, y in took.values()), {k: (round(v[0], 1), *v[1:]) for k, v in took.items()})
    got = {x[1] for x in s.asked}; check('U3', f'The update downloads none of the {len(keep)} unchanged summer pictures', not got & set(keep) and len(keep) + len(redrawn) == 109, f'{len(redrawn)} corrected drawings, {len([g for g in got if g.startswith("pictures/")])} pictures downloaded, unchanged ones among them {sorted(got & set(keep))[:3]}')
    check('U4', 'The connection drops half way: the old version still works, and the next opening goes on without repeating a file', works and still == 'Percorreste Portugal inteiro!' and not u4(), f'{len(have)} files stored, "{still}", repeated {u4()[:4]}')
    p = visit(c, s.url); p.wait_for_function(home_, timeout=15000); names = p.evaluate(STORED); size = sum(os.path.getsize(f'{ROOT}/{n}') for n in names); check('U5', 'All files for the phone together are at most 25 MB', size <= 25e6 and len(names) == open(f'{ROOT}/sw.js').read().split('const FILES')[1].split('}')[0].count('": "'), f'{size / 1e6:.1f} MB in {len(names)} files'); c.close(); s.close()
    # the next update: 40 other pictures and a new style, on a phone that has this version
    nx = f'{tmp}/b'; shutil.copytree(ROOT, nx, ignore=shutil.ignore_patterns('.git', 'workshop', '__pycache__')); swap = [q['picture'] for q in AUTUMN[:40]]
    for a, b in zip(swap, swap[1:] + swap[:1]): shutil.copy(f'{ROOT}/{b}', f'{nx}/{a}')
    open(f'{nx}/style.css', 'a').write('\n#app{--next:1}\n'); subprocess.check_output([sys.executable, 'tools/build.py'], cwd=nx); NEXT = "getComputedStyle(document.getElementById('app')).getPropertyValue('--next')==='1'"; NEWS = 'Há novidades no teu jogo! Deixa o jogo aberto só um momento.'
    def ready(q=AUTUMN[30]):      # a phone with this version and a half-done level
        s = Site(ROOT); c = br.new_context(viewport={'width': 390, 'height': 797}, has_touch=True); p = visit(c, s.url); p.wait_for_function(home_, timeout=120000); p.evaluate('''([k,t])=>{const s=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)};for(const i of [0,1])localStorage.setItem(k+'-'+i,JSON.stringify({v:3,n:9,sum:s(t),data:t}))}''', [KEY, json.dumps(AUTUMN_PHONE())]); p.close(); s.asked.clear(); return s, c
    small = "[...document.querySelectorAll('.season small')].slice(0,2).map(e=>e.textContent)"; go_on = lambda p: (p.tap('#play'), p.wait_for_timeout(700), p.evaluate("[document.getElementById('name').textContent,document.querySelectorAll('.labels .word,#labels .word').length]"))[2]
    s, c = ready(); s.path = nx; s.slow = .05; p = visit(c, s.url); p.wait_for_function(NEXT, timeout=60000, polling=200); direct = p.evaluate("document.getElementById('loading').classList.contains('open')"); p.wait_for_function(home_, timeout=9000); sm = p.evaluate(small); on = go_on(p); asked = [x[1] for x in s.asked if x[1].startswith('pictures/')]
    check('U6', 'A phone with this version opens the game and there is a new one: loading screen, then the new version starts without closing the game, and the half-done level is there', sm == ['120 de 120', '30 de 140'] and not direct and on == [AUTUMN[30]['name'], 3] and set(asked) == set(swap), f'{sm}, {on}, {len(set(asked))} pictures downloaded'); p.close(); c.close(); s.close()
    # what the loading screen says and shows meanwhile, and a connection that drops half way
    s, c = ready(); s.path = nx; s.slow = .15; p = visit(c, s.url); p.wait_for_function("window.__log?.some(x=>x[6].startsWith('Há'))&&window.__log.at(-1)[2]>.45", timeout=60000); log = p.evaluate('window.__log')
    if OUT: p.screenshot(path=f'{OUT}/loading-new.png')
    s.down = True; c.set_offline(True); t = time.time(); p.wait_for_function(home_, timeout=20000); gone = time.time() - t; same = not p.evaluate(NEXT); on = go_on(p); have = set(p.evaluate(STORED + '')); texts = [x[6] for x in log if x[1]]; bar = [x[2] for x in log if x[1]]; p.close(); s.down = False; c.set_offline(False); s.slow = 0; n0 = len(s.asked); part = p_n = len({x[1] for x in s.asked if x[1] in swap})
    p = visit(c, s.url); p.wait_for_function(NEXT, timeout=60000, polling=200); p.wait_for_function(home_, timeout=9000); more = {x[1] for x in s.asked[n0:] if x[1] in swap}
    check('U7', 'The connection drops half way: within 12 seconds she can play the version she has, and the next opening finishes the update', gone < 12 and same and on == [AUTUMN[30]['name'], 3] and texts[-1] == NEWS and bar == sorted(bar) and 0 < len(more) < len(swap), f'{gone:.1f} s, {on}, "{texts[-1]}", {len(more)} of {len(swap)} pictures left for the next opening'); p.close(); c.close(); s.close()
    # back after five minutes, in the middle of a level, with a finger on the letters
    s, c = ready(); p = visit(c, s.url); p.wait_for_function(home_, timeout=15000); go_on(p); s.path = nx; hide = "h=>{Object.defineProperty(document,'hidden',{value:h,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"; p.evaluate(hide, True); p.evaluate("()=>{const n=Date.now;Date.now=()=>n()+20000}"); p.evaluate(hide, False); p.wait_for_timeout(2500); short = p.evaluate("document.getElementById('loading').classList.contains('open')") or p.evaluate(NEXT)
    p.evaluate(hide, True); p.evaluate("()=>{const n=Date.now;Date.now=()=>n()+301000}"); p.evaluate(hide, False); p.wait_for_function(NEXT, timeout=60000, polling=200); p.wait_for_function(home_, timeout=9000); on = go_on(p)
    check('U8', 'Back in the game after 20 seconds: nothing happens. Back after 5 minutes: the new version starts, and the half-done level is there', not short and on == [AUTUMN[30]['name'], 3], f'after 20 s {short}, {on}'); c.close(); s.close()
    # the new version is stored but hasn't started yet, and there is no internet: while she plays on, and at the next opening
    WAITS = "navigator.serviceWorker.getRegistration().then(r=>!!r.waiting)"; got = {}
    for how in ('switched off', 'never answers', 'back after a while'):
        s, c = ready(); p = visit(c, s.url); p.wait_for_function(home_, timeout=15000); go_on(p); s.path = nx; p.evaluate("()=>{const n=Date.now;Date.now=()=>n()+61000;dispatchEvent(new Event('online'))}"); stop = time.time() + 60
        while not p.evaluate(WAITS) and time.time() < stop: p.wait_for_timeout(200)
        if how == 'never answers': s.hang = True
        else: c.set_offline(True); s.down = True
        calm = not p.evaluate(NEXT) and not p.evaluate("document.getElementById('loading').classList.contains('open')"); pics = p.evaluate("Promise.all(STOPS.map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(1);i.onerror=()=>r(0);i.src=s.picture}))).then(a=>a.reduce((x,y)=>x+y))"); t = time.time()
        if how == 'back after a while': p.evaluate(hide, True); p.evaluate("()=>{const n=Date.now;Date.now=()=>n()+301000}"); p.evaluate(hide, False)
        else: p.close(); p = visit(c, s.url)
        p.wait_for_function(f"{NEXT}&&{home_}", timeout=20000, polling=50); took = time.time() - t; on = go_on(p); f = Phone.__new__(Phone); f.p = p; f.c = c; f.cd = c.new_cdp_session(p); finish_level(f); got[how] = calm, pics, round(took, 1), on[0], f.cur()['done']; s.hang = False; p.close(); t = time.time(); c.set_offline(True); p = visit(c, s.url); p.wait_for_function(home_, timeout=20000); got[how] += (round(time.time() - t, 1),); c.close(); s.close()
    check('U9', 'The new version is stored, but there is no internet: she plays on undisturbed, and the next opening starts the new version within 5 seconds. A level can be finished', all(a and b == len(STOPS) and x < 5 and d and e < 5 for a, b, x, _, d, e in got.values()), got); shutil.rmtree(tmp)

@group('H')
def home(br):
    f = Phone(br, 390, 797); f.open(wait=600); c = f.cards(); f.shot('home-new')
    check('H1', 'NEW: Começar with Verão, Buçaco. Summer has a covered tile and 0 de 120', button(f) == 'Começar Verão, Buçaco' and c[0] == {'name': 'Verão', 'small': '0 de 120', 'lock': False, 'sign': False, 'img': None} and f.js("!!document.querySelector('.season svg pattern,.season svg rect')"), f'{button(f)}, {c[0]}')
    new7 = [(x['small'], x['lock']) for x in c]; f.p.click('.season:nth-child(3)'); f.wait(450); a = line(f), f.on(); f.p.click('.season:nth-child(4)'); f.wait(450); b = line(f), f.on()
    f.p.click('#play'); hand = False
    for _ in range(12): f.wait(250); hand = hand or f.js("getComputedStyle(document.getElementById('hand')).display!=='none'")
    check('H2', 'NEW taps Começar: Buçaco opens with Desliza o dedo pelas letras and the moving hand', f.on() == 'words' and name(f) == 'Buçaco' and f.msg() == 'Desliza o dedo pelas letras' and hand, f'{name(f)}, "{f.msg()}", hand {hand}')
    f.open(old=old('DONE'), wait=900); c = f.cards(); f.shot('home-done'); check('H3', 'DONE: 109 de 120, the picture of Aldeia da Pena, the button says Verão, Barra', c[0]['small'] == '109 de 120' and c[0]['img'] == at('pena-aldeia')['picture'] and button(f) == 'Continuar Verão, Barra', f'{c[0]}, {button(f)}')
    f.p.click('.season:nth-child(2)'); f.wait(450); check('H6', 'DONE: autumn has a padlock and Depois do verão. A tap says Termina o verão primeiro and opens nothing', c[1]['lock'] is True and c[1]['small'] == 'Depois do verão' and line(f) == 'Termina o verão primeiro' and f.on() == 'home', f'{c[1]}, "{line(f)}"')
    f.p.click('.season:nth-child(4)'); f.wait(450); d = line(f), f.on(), [(x['small'], x['lock']) for x in c]
    f.open(AUTUMN_PHONE()); c2 = f.cards(); f.shot('home-autumn'); check('H4', 'AUTUMN: summer 120 de 120 with the Ecopista do Dão, autumn 30 de 140 with its 30th picture', c2[0]['small'] == '120 de 120' and c2[0]['img'] == at('ecopista')['picture'] and c2[1]['small'] == '30 de 140' and c2[1]['img'] == AUTUMN[29]['picture'], f'{c2[:2]}')
    f.p.click('.season:nth-child(3)'); f.wait(450); e = line(f), f.on(); shut = lambda x: x[2] == x[3] == ('Em breve', True)
    check('H7', 'NEW, DONE and AUTUMN: winter and spring have a padlock and say Em breve, also when tapped', shut(new7) and a == b == e == ('Em breve', 'home') and d[:2] == ('Em breve', 'home') and shut(d[2]) and shut([(x['small'], x['lock']) for x in c2]), f'{a} {b} {d[:2]} {e}')
    f.p.click('.season:nth-child(2)'); f.wait(500); g = f.on(), f.text('#mh'); f.p.click('#back'); f.wait(500); h = f.on(); f.p.click('.season:nth-child(1)'); f.wait(500); i = f.on(), f.text('#mh'); check('H8', 'A tap on an open season opens its map', g == ('map', 'Outono') and h == 'home' and i == ('map', 'Verão'), f'{g}, back {h}, {i}')
    f.p.click('#back'); f.wait(500); f.p.click('#hSound'); f.wait(200); f.js('window.__osc=0'); f.p.click('.season:nth-child(1)'); f.wait(500); f.p.click('#cont') if f.js("getComputedStyle(document.getElementById('cont')).display!=='none'") else f.p.click('#back'); f.wait(500); quiet = f.js('window.__osc'); f.again(); mute = f.js("document.getElementById('app').classList.contains('mute')"), f.st()['sound']; f.p.click('#play'); f.wait(600); f.swipe(answers(AUTUMN[30]['sets'][0])[4]); q2 = f.js('window.__osc')
    f.p.click('#bMap'); f.wait(450); f.p.click('#back'); f.wait(450); f.p.click('#hSound'); f.wait(300); f.p.click('.season:nth-child(1)'); f.wait(500); loud = f.js('window.__osc')
    check('H9', 'The sound button on the home screen silences everything, and the choice is remembered', quiet == 0 and q2 == 0 and mute == (True, False) and loud > 0, f'sounds while silent {quiet} and {q2}, after opening again {mute}, switched on {loud}')
    # every number of finished levels
    bad = []; R = STOPS
    for n in range(len(R) + 1):
        w = world(R[:n], R[min(n, len(R) - 1)]['id']); f.write(w); f.p.reload(); f.wait(90); done = {q['picture'] for q in R[:n]}
        for x in f.cards():
            if x['img'] and x['img'] not in done: bad.append((n, x))
        s = min(n, len(SUMMER)); want = SUMMER[s - 1]['picture'] if s else None
        if f.cards()[0]['img'] != want or f.cards()[0]['small'] != f'{s} de {len(SUMMER)}': bad.append((n, f.cards()[0]))
    check('H5', f'For every number of finished levels from 0 to {len(R)}, no card shows an unfinished picture', not bad, f'{len(R) + 1} states, wrong {bad[:2]}'); f.c.close()

@group('C')
def continuar(br):
    f = Phone(br, 390, 797); q = AUTUMN[0]; base = world(SUMMER, q['id']); seen = []
    snap = lambda: (name(f), f.phase(), f.js("[...document.querySelectorAll('#labels span')].map(e=>e.textContent)") if f.phase() == 'words' else None, sorted(f.cur()['placed']), f.cur()['hints'] if f.phase() == 'words' else None, f.label() if f.phase() == 'words' else None, f.js("[...document.querySelectorAll('.piece')].map(p=>[p.classList.contains('img'),p.classList.contains('placed')])"))
    def again(what): f.wait(900); a = snap(); f.again(); b = button(f); f.p.click('#play'); f.wait(700); z = snap(); seen.append((what, a == z and b.startswith('Continuar'))); return a, z
    f.open(base); f.p.click('#play'); f.wait(500); ws = list(f.words()); f.swipe(ws[0]); again('1 word'); f.p.click('#hint'); again('1 hint')
    for w in ws[1:]: f.swipe(w, 500)
    f.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); f.wait(1500); again('all words'); [f.drag(i) for i in (0, 3, 5)]; again('3 pieces')
    r = SUMMER[0]; w = world(SUMMER, r['id']); w['stops'][r['id']] = whole(r); f.open(w); map_of(f, 1); tap(f, r['district']); f.wait(300); f.p.click(f'[data-i="0"]'); f.wait(500); f.p.click('#again'); f.wait(700); [f.swipe(x) for x in list(f.words())[:2]]; again('replay')
    check('C1', 'Closed and opened after 1 word, 1 hint, all words, 3 pieces and in a replay: Continuar brings back exactly the same', all(x[1] for x in seen) and len(seen) == 5, seen)
    w = AUTUMN_PHONE(); w['stops'][AUTUMN[30]['id']] = rec(False); w['turns'] = 30; f.open(w); b = button(f); f.p.click('#play'); f.wait(500); check('C2', 'AUTUMN with a 31st level that was only opened: the button leads there', b == 'Continuar ' + place(AUTUMN[30]) and name(f) == AUTUMN[30]['name'], b)
    # a half-done replay, then another level is only opened
    w = world(SUMMER[:8], SUMMER[8]['id'], stops={SUMMER[0]['id']: HALFWAY(SUMMER[0], 2, 1, at=5) | {'done': True}}, turns=5); f.open(w); b0 = button(f); map_of(f, 1); x = district(f, SUMMER[8]['district']); f.js("n=>[...document.querySelectorAll('#grid button')].find(b=>b.innerText.includes(n)).click()", SUMMER[8]['name']); f.wait(600); there = name(f); f.p.click('#bMap'); f.wait(450); f.p.click('#back'); f.wait(500); b1 = button(f); f.again(); b2 = button(f); f.p.click('#play'); f.wait(500)
    check('C3', 'A replay of Buçaco is half done, another level is opened without a word: the button leads to Buçaco', there == SUMMER[8]['name'] and b0 == b1 == b2 == 'Continuar Verão, Buçaco' and name(f) == 'Buçaco' and len(f.cur()['found']) == 2, f'{there} opened, then {b2}'); f.c.close()
    # a made-up summer level is replaced after autumn has opened
    f = Phone(br, 390, 797); new = {**SUMMER[20], 'id': 'inventado', 'name': 'Inventado', 'replaces': SUMMER[20]['id']}; S2 = [new if q is SUMMER[20] else q for q in STOPS]; made_up(f, S2)
    f.open(world(SUMMER + AUTUMN[:12])); b = button(f); c = f.cards()[0]; check('C4', "Autumn is open and a summer level is replaced: the button leads to autumn's next level", b == 'Continuar ' + place(AUTUMN[12]) and c['small'] == '119 de 120' and c['sign'], f'{b}, summer {c["small"]}')
    f.open(world(SUMMER + AUTUMN)); b = button(f); check('C5', 'With all 140 autumn levels finished: the button leads to that summer level', b == 'Continuar Verão, Inventado', b)
    w = world(SUMMER + AUTUMN); w['stops']['inventado'] = rec(); w['stops'][SUMMER[3]['id']] = HALFWAY(SUMMER[3], 1, at=3) | {'done': True}; w['stops'][SUMMER[5]['id']] = HALFWAY(SUMMER[5], 1, at=7) | {'done': True}; w['stops'][AUTUMN[2]['id']] = whole(AUTUMN[2], at=20); w['turns'] = 20; f.open(w); b = button(f); check('C6', 'With that level finished too and older replays half done: the button leads to the latest replay', b == 'Continuar ' + place(SUMMER[5]), b); f.c.close()
    f = Phone(br, 390, 797); f.open(world(SUMMER + AUTUMN)); b = button(f); t = f.js("document.documentElement.dataset.season"); g = feathers(f, '#hg'); check('C7', "All levels are finished: no button, and the home screen has autumn's colour and rooster", b is None and f.on() == 'home' and t == 'outono' and g == 6 and f.js("document.getElementById('hg').innerHTML.includes('#8a5a34')"), f'button {b}, colour {t}, {g} feathers')
    map_of(f, 1); tap(f, SUMMER[0]['district']); f.wait(300); f.p.click('[data-i="0"]'); f.wait(500); f.p.click('#again'); f.wait(700); f.swipe(next(f.words())); f.p.click('#bMap'); f.wait(450); f.p.click('#back'); f.wait(500); b = button(f); check('C8', 'From there, a replay with one word found: the button is back', b == 'Continuar Verão, Buçaco', b)
    f.open(AUTUMN_PHONE()); map_of(f, 1); off = f.js("getComputedStyle(document.getElementById('cont')).display"); t = told(f); check('C9', 'AUTUMN opens the summer map: there is no Continuar', off == 'none' and t == 'Percorreste Portugal inteiro!' and not glow(f), f'{off}, "{t}"')
    f.p.click('#back'); f.wait(500); map_of(f, 2); g = glow(f); f.p.click('#cont'); f.wait(600); check('C10', 'AUTUMN opens the autumn map: Continuar leads to the 31st autumn level', f.on() == 'words' and f.st()['cur'] == AUTUMN[30]['id'] and len(f.cur()['found']) == 3 and g == [AUTUMN[30]['district']], f.st()['cur'])
    q = SUMMER[7]; w = AUTUMN_PHONE(); w['stops'][q['id']] = {**last_piece(q), 'done': True}; w['turns'] = 9999; f.open(w); f.p.click('#play'); f.wait(600); n = name(f); f.drag(0); f.p.wait_for_function("document.getElementById('app').dataset.phase==='end'"); f.wait(700); f.p.click('#next'); f.wait(500); on = f.on(), f.text('#mh'), f.js("document.documentElement.dataset.season"); f.wait(1500); quiet = f.on() == 'district'; n6 = f.js("document.querySelectorAll('#grid img').length")
    check('C11', 'AUTUMN replays a summer picture to the end: Continuar leads to the pictures of that district, without a celebration', n == q['name'] and on == ('district', next(d['name'] for d in DISTRICTS if d['id'] == q['district']), 'verao') and quiet and n6 == 6, f'{on}, {n6} pictures')
    w = AUTUMN_PHONE(); w['stops'][q['id']] = HALFWAY(q, 2, 1, at=1000) | {'done': True}; w['turns'] = 1000; f.open(w); map_of(f, 1); d = district(f, q['district']); f.p.click(f'[data-i="{STOPS.index(q)}"]'); f.wait(500); b = f.text('#again'); f.p.click('#again'); f.wait(600); check('C12', 'While a replay is half done, the button under the large picture says Continuar and goes on with it', b == 'Continuar' and name(f) == q['name'] and len(f.cur()['found']) == 2 and any('Continuar' in x['text'] and x['img'] for x in d), b)
    f.again(); t = f.js("document.documentElement.dataset.season"); check('C13', 'Autumn is open and a half-done summer replay was played last: the home screen is yellow, and the rooster wears sunglasses', t == 'verao' and f.js("getComputedStyle(document.getElementById('home')).backgroundColor") == 'rgb(255, 207, 77)' and feathers(f, '#hg') == 5 and f.js("document.getElementById('hg').innerHTML.includes('#bcd8ff')") and button(f) == 'Continuar ' + place(q), f'{t}, {button(f)}'); f.shot('home-replay'); f.c.close()

@group('S')
def opening(br):
    f = Phone(br, 390, 797); left = NEWS[-1]; d = [q for q in SUMMER if q is not left]
    w0 = world(d, left['id'], stops={r['id']: whole(r) for r in d}); f.open(w0); c = f.cards(); check('S1', '10 of the 11 new levels finished: 119 de 120, and autumn is still locked', c[0]['small'] == '119 de 120' and c[1]['lock'] is True and c[1]['small'] == 'Depois do verão', c[:2])
    def to_map(w=None): end_with(f, left, w or w0); f.p.click('#next'); f.wait(4200)
    to_map(); g = glow(f), flag(f), told(f), f.on(), f.js("[...document.querySelectorAll('.land')].map(e=>[...e.classList].pop()).filter(c=>c!=='full').length"); f.shot('map-summer-full'); check('S2', 'The 11th is finished and Continuar tapped: the full summer map, nothing glows, Percorreste Portugal inteiro!', g == ([], None, 'Percorreste Portugal inteiro!', 'map', 0), g)
    def play(): 
        f.p.click('#cont'); on = []
        for _ in range(16): f.wait(150); on.append((f.on(), bool(f.js("document.querySelector('.season:nth-child(2) .lk')")), line(f)))
        return on
    a = play(); w = json.loads(json.dumps(w0)); w['stops'][SUMMER[4]['id']] = HALFWAY(SUMMER[4], 2, 1, at=4) | {'done': True}; s3 = lambda o: o[0][0] == 'home' and o[0][1] and not o[-1][1] and o[-1][2] == 'O outono chegou!'
    b4 = button(f), f.js("document.documentElement.dataset.season"), f.cards()[1]; f.shot('home-opened'); to_map(w); full = glow(f), told(f); b = play(); check('S3', 'Continuar there leads to the home screen, also with a half-done summer replay: the padlock springs open and O outono chegou! appears', s3(a) and s3(b) and full == ([], 'Percorreste Portugal inteiro!'), f'{a[0]} -> {a[-1]}, with a replay {b[-1]}')
    check('S4', "After that, the button leads to autumn's first level, and the home screen has autumn's colour", b4[0] == 'Continuar ' + place(AUTUMN[0]) and b4[1] == 'outono' and b4[2]['small'] == '0 de 140' and b4[2]['img'] is None and button(f) == b4[0], f'{b4[0]}, {b4[1]}')
    def plays(ms=2600):      # how often the padlock springs open while the game is opened
        f.p.reload(); f.wait(120); was = bool(f.js("document.querySelector('.season:nth-child(2) .lk')")); f.wait(ms); return was and line(f) == 'O outono chegou!' and not f.js("document.querySelector('.season:nth-child(2) .lk')")
    x = [plays(), plays()]; check('S5', "Opened twice more: the opening doesn't play again", x == [False, False] and f.cards()[1]['small'] == '0 de 140', x)
    end_with(f, left, w0); one = [plays(), plays(), plays()]; ok1 = f.cards()[1]['small'] == '0 de 140'; to_map(); two = [plays(), plays()]; check('S6', 'Closed on the last picture, or on the full map: autumn is open afterwards, and the opening plays exactly once', one == [True, False, False] and two == [True, False] and ok1 and f.cards()[1]['small'] == '0 de 140', f'{one}, {two}')
    to_map(); f.p.click('#cont'); f.wait(350); mid = bool(f.js("document.querySelector('.season:nth-child(2) .lk')")); z = plays(); check('S7', "Closed during the opening: autumn is open, and the opening doesn't play again", mid and not z and f.cards()[1]['small'] == '0 de 140', f'padlock still there {mid}, plays again {z}'); f.c.close()
    f = Phone(br, 390, 797); ex = {**SUMMER[2], 'id': 'extra-inventado', 'name': 'Extra', 'place': 7, 'extra': True}; made_up(f, SUMMER[:6] + [ex] + SUMMER[6:] + AUTUMN); f.open(world(SUMMER)); c = f.cards(); check('S8', 'A made-up seventh level is added to Aveiro in summer: autumn stays open, summer shows 120 de 121', c[0]['small'] == '120 de 121' and c[0]['sign'] is True and not c[1]['lock'] and button(f) == 'Continuar ' + place(AUTUMN[0]), c[:2]); f.c.close()
    f = Phone(br, 390, 797); end_with(f, AUTUMN[-1], world(SUMMER + AUTUMN[:-1])); f.p.click('#next'); f.wait(4200); t = told(f), glow(f); f.shot('map-autumn-full'); f.p.click('#cont'); f.wait(1500); c = f.cards(); check('S9', 'The last autumn level is finished: Percorreste Portugal inteiro!, and winter stays locked with Em breve', t == ('Percorreste Portugal inteiro!', []) and c[2]['lock'] is True and c[2]['small'] == 'Em breve' and c[1]['small'] == '140 de 140', f'{t}, {c[1:3]}'); f.c.close()

@group('N')
def new_levels(br):
    f = Phone(br, 390, 797); f.open(old=old('DONE'), wait=900); a = line(f); f.again(); b = line(f); check('N1', 'DONE opens the new version: O verão tem 11 imagens novas!, and not the next time', a == 'O verão tem 11 imagens novas!' and not b, f'"{a}", then "{b}"')
    card = f.cards()[0]['sign'], f.cards()[1]['sign']; map_of(f, 1); f.shot('map-signs'); s = signs(f); fl = flag(f); want = sorted('coimbra leiria castelo-branco faro madeira acores vila-real braganca guarda viseu'.split()); check('N2', 'DONE: the sign is on the summer card and on 10 districts, Aveiro has the flag with 5 of 6 dots', card == (True, False) and s == want and fl == ['Aveiro', 5, 6] and visible(f) == 10, f'{len(s)} districts, flag {fl}')
    check('N3', 'DONE: the line under the map says Tens 11 imagens novas para descobrir', told(f) == 'Tens 11 imagens novas para descobrir', told(f))
    g = district(f, 'aveiro'); f.shot('district-barra'); x = g[5]; check('N16', 'DONE opens Aveiro: Praia da Barra is covered, says Continuar and has a small sign', not x['img'] and x['text'].startswith('Continuar') and x['small'] is True and x['go'] and sum(q['img'] for q in g) == 5, x); f.p.click('#back'); f.wait(450)
    g = district(f, 'guarda'); f.shot('district-loriga'); L = [q for q in g if q['sign']]; check('N4', 'DONE opens Guarda: five pictures, and Loriga covered with the sign', sum(q['img'] for q in g) == 5 and len(L) == 1 and L[0]['text'] == 'Loriga' and L[0]['sign'] is True and not L[0]['img'] and not L[0]['small'], g[3])
    f.p.click('[data-go]'); f.wait(700); n = name(f), f.phase(); finish_level(f); f.p.click('#next'); f.wait(600); on = f.on(); f.wait(6600); t = told(f); s = signs(f); f.p.click('#cont'); f.wait(600); nx = name(f); f.again(); c = f.cards()[0]; check('N5', 'DONE plays Loriga first: it opens at once, then 110 de 120, the line says 10, no sign in Guarda', n == ('Loriga', 'words') and c['small'] == '110 de 120' and t == 'Tens 10 imagens novas para descobrir' and 'guarda' not in s and len(s) == 9, f'{n}, {c["small"]}, "{t}", signs {len(s)}')
    check('N6', 'After Loriga, Continuar shows the map first and then leads to Praia da Barra', on == 'map' and nx == 'Barra', f'{on}, then {nx}')
    def with_left(k): o = inside(old('DONE')); o['stops'].update({q['id']: rec() for q in NEWS[:len(NEWS) - k]}); return before2(o)
    f.open(old=with_left(1), wait=800); l = line(f); map_of(f, 1); t = told(f), signs(f); check('N7', 'With one new level left, the line says Tens 1 imagem nova para descobrir', t[0] == 'Tens 1 imagem nova para descobrir' and l == 'O verão tem 1 imagem nova!', f'"{t[0]}", "{l}"')
    f.open(old=with_left(0), wait=3000); c = f.cards()[0]; map_of(f, 1); s = signs(f), visible(f); d = any(q['sign'] for z in DISTRICTS for q in (district(f, z['id']), f.p.click('#back'), f.wait(200))[0]); check('N8', 'With all 11 finished, there is no sign on the card, the map or in a district', not c['sign'] and s == ([], 0) and not d and c['small'] == '120 de 120', f'{c["small"]}, {s}')
    f.open(old=old('ALMOST'), wait=900); l = line(f); c = f.cards()[0]; map_of(f, 1); s = signs(f); g = district(f, 'viseu'); check('N9', 'ALMOST: 109 de 120, 10 new pictures, no sign in Viseu, the Ecopista stays closed', c['small'] == '109 de 120' and l == 'O verão tem 10 imagens novas!' and 'viseu' not in s and len(s) == 9 and not g[5]['go'] and g[5]['text'] == 'Ainda por descobrir', f'{c["small"]}, "{l}", {g[5]}')
    f.open(old=old('HALF'), wait=900); l = line(f); c = f.cards()[0]; b = button(f); check('N10', 'HALF: 56 de 120 and O verão tem 4 imagens novas!', c['small'] == '56 de 120' and l == 'O verão tem 4 imagens novas!', f'{c["small"]}, "{l}"')
    f.p.click('#play'); f.wait(600); p = name(f), len(f.cur()['found']), f.label(); f.p.click('#bMap'); f.wait(450); g = district(f, 'faro'); check('N11', 'HALF: the button leads to Ponta da Piedade with its 2 words and 2 hints, and Faro can be tapped on the map', b == 'Continuar ' + place(at('piedade')) and p == (at('piedade')['name'], 2, ['Dica', '2']) and f.on() == 'district' and f.text('#mh') == 'Faro', f'{b}, {p}')
    a = g; f.p.click('[data-go]'); f.wait(600); p = name(f), len(f.cur()['found']); check('N17', 'HALF opens Faro: Ponta da Piedade opens with its 2 words, and Castelo de Silves is closed', p == (at('piedade')['name'], 2) and not a[1]['go'] and a[1]['text'] == 'Ainda por descobrir' and a[0]['go'] and 'Continuar' in a[0]['text'], f'{p}, second card {a[1]}')
    finish_level(f); f.p.click('#next'); t = []
    for _ in range(26): f.wait(250); t.append(told(f))
    f.p.click('#cont'); f.wait(600); t = list(dict.fromkeys(t)); check('N12', 'HALF finishes Ponta da Piedade: Próxima paragem: Aveiro, and Continuar opens Praia da Barra', t == ['Próxima paragem: Aveiro', 'Tens 4 imagens novas para descobrir'] and name(f) == 'Barra', f'{t}, then {name(f)}')
    f.open(old=old('MIDDLE'), wait=900); l = line(f); c = f.cards()[0]; b = button(f); map_of(f, 1); s = f.e("marks(M).map(i=>STOPS[i].id)"); f.p.click('#back'); f.wait(450); check('N13', 'MIDDLE: 9 de 120 and O verão tem 1 imagem nova!. The puzzle of Queima das Fitas is gone, and Mondego has no sign', c['small'] == '9 de 120' and l == 'O verão tem 1 imagem nova!' and s == ['barra'] and b == 'Continuar Verão, Barra' and not f.js("STOPS.some(q=>q.id==='queima')"), f'{c["small"]}, "{l}", {s}, {b}')
    f.js('localStorage.clear()'); f.open(wait=700); a = line(f), f.cards()[0]['sign']; f.open(old=old('five'), wait=800); b = line(f), f.cards()[0]['sign'], f.cards()[0]['small']; map_of(f, 1); check('N14', 'NEW, and a phone with only the first 5 levels finished: no sign, and no text about new pictures', a == ('', False) and b == ('', False, '5 de 120') and signs(f) == [] and told(f) == 'Estás em Aveiro', f'{a}, {b}, "{told(f)}"')
    six = ['coimbra', 'tomar', 'rio-de-onor', 'remedios', 'arado', 'dao']; better = [q['id'] for q in SUMMER if q['picture'].endswith('.webp') and not q.get('replaces')]; f.open(old=old('DONE'), wait=800); m = f.e("marks(SEASONS[0]).map(i=>STOPS[i].id)"); check('N15', 'The 6 colour corrections and every summer picture corrected after a photo cause no sign and change no count', set(six) <= set(better) and not set(better) & set(m) and f.cards()[0]['small'] == '109 de 120' and all(f.e(f"done(STOPS.findIndex(q=>q.id==='{i}'))") for i in better), f'{len(better)} corrected pictures: {" ".join(better)}'); f.c.close()

@group('O')
def progress(br):
    f = Phone(br, 390, 797); o = inside(old('DONE')); f.open(old=old('DONE'), wait=900); w = f.st(); keep = [q for q in SUMMER if not q.get('replaces')]; same = [q['id'] for q in keep if w['stops'][q['id']]['done'] and w['stops'][q['id']]['found'] == o['stops'][q['id']]['found'] and len(o['stops'][q['id']]['found']) > 5]
    map_of(f, 1); tap(f, 'lisboa'); f.wait(300); f.p.click('#grid button'); f.wait(500); words = f.js("document.querySelectorAll('#bw button').length"); check('O1', f'DONE: all {len(keep)} kept pictures are finished, with the same found words as before', len(same) == len(keep) == 109 and words >= 7, f'{len(same)} of {len(keep)}, a large picture lists {words} words')
    tmp = tempfile.mkdtemp(); old_site(tmp + '/a'); A = json.loads(subprocess.check_output(['node', '-e', "const s=require('fs').readFileSync('levels.js','utf8');console.log(JSON.stringify(new Function(s+';return STOPS')()))"], cwd=tmp + '/a')); shutil.rmtree(tmp); A = {q['id']: q for q in A}
    diff = [(q['id'], k, x) for q in keep for k in (0, 1) for x in ('letters', 'grid', 'words', 'plurals', 'hints') if q['sets'][k].get(x) != A[q['id']]['sets'][k].get(x)]; check('O2', 'The letters, pieces and accepted words of the kept levels are the same as before, in all 218 sets', not diff and 2 * len(keep) == 218, f'{2 * len(keep)} sets, different {diff[:3]}')
    # the tail: letters become feathers
    half = inside(old('HALF')); got = {}
    for n in (0, 1, 3, 8): f.open(old=before2(half, n), wait=500); got[n] = f.cur()['tail'], lamp(f)
    three = []; f.open(old=before2(half, 8), wait=500)
    for _ in range(3): f.again(400); three.append(f.cur()['tail'])
    f.open(old=before2(half, 9), wait=600); f.p.click('#play'); f.wait(1800); came = f.showing(); f.wait(4500); nine = came, f.cur()['tail'], f.cur()['hints']; f.open(old=before2(inside(old('DONE')), 8), wait=600); f.p.click('#play'); f.wait(700); none = name(f), lamp(f), 'tail' in f.st(); check('O3', '0, 1, 3 and 8 letters in the old tail become 0, 0, 1 and 4 feathers of the half-done level, and 9 letters give one hint. With no half-done level the next one starts with a grey tail', none == ('Barra', 0, False) and got == {0: (0, 0), 1: (0, 0), 3: (1, 1), 8: (4, 4)} and nine == (True, 0, half['stops'][half['cur']]['hints'] + 1), f'{got}, 9 letters: show {nine[0]}, tail {nine[1]}, hints {nine[2]}, all finished {none}')
    check('O4', "After three more openings, the feathers haven't changed again", three == [4, 4, 4], three)
    t = inside(old('three')); q = t['cur']; f.open(old=old('three'), wait=500); f.p.click('#play'); f.wait(500); check('O5', 'A level that was only opened in the old version starts with 2 hints', t['stops'][q]['hints'] == 3 and not t['stops'][q]['found'] and f.st()['cur'] == q and f.cur()['hints'] == 2 and f.label() == ['Dica', '2'], f'{q}: {t["stops"][q]["hints"]} before, now {f.label()}')
    f.open(old=before2(half, 8), wait=500); f.js("k=>{const n=i=>JSON.parse(localStorage.getItem(k+'-'+i)).n,i=n(0)>n(1)?0:1;localStorage.setItem(k+'-'+i,localStorage.getItem(k+'-'+i).slice(0,-40))}", KEY); f.again(500); check('O6', 'The newest copy is damaged right after the first save: the game uses the other one, and the feathers are right', f.cur()['tail'] == 4 and lamp(f) == 4 and len(f.cur()['found']) == 2 and f.cards()[0]['small'] == '56 de 120', f'{f.cur()["tail"]} feathers, {f.cards()[0]["small"]}')
    one = {'cur': 1, 'tail': 4, 'sound': False, 'seenW': True, 'seenP': True, 'stops': {'bucaco': rec(hints=3), 'luso': {**rec(False, hints=2), 'found': [[0, 'LIMA']], 'bonus': ['MIA'], 'miss': {}, 'heat': 2}}}
    f.open(old={KEY: json.dumps(one)}, wait=600); a = f.st(); a = a['cur'], a['stops']['luso']['tail'], a['sound'], a['stops']['luso']['found'], a['stops']['bucaco']['done'], button(f); zero = {'set': 0, 'done': False, 'found': [[0, 'OBRA']], 'placed': [], 'bonus': ['BAR'], 'order': [], 'heat': 1, 'hints': 2, 'tail': 6, 'sound': True, 'seenW': True, 'seenP': False}
    f.open(old={'palavras-portugal-2': json.dumps(zero)}, wait=600); b = f.st(); b = b['cur'], b['stops']['bucaco']['tail'], b['stops']['bucaco']['found'], b['stops']['bucaco']['hints']; check('O7', 'The two older formats of saved progress still load', a == ('luso', 2, False, [[0, 'LIMA']], True, 'Continuar Verão, Luso') and b == ('bucaco', 3, [[0, 'OBRA']], 2), f'{a}, {b}')
    o = inside(old('DONE-replay')); f.open(old=old('DONE-replay'), wait=900); b = button(f); m = f.e("marks(SEASONS[0]).map(i=>STOPS[i].id)"); tl = f.js("document.querySelectorAll('#galo .fe').length") and lamp(f); map_of(f, 1); g = district(f, 'guarda'); check('O8', 'A half-done replay of Neve na Serra da Estrela is gone after the update. Loriga has the sign, and its feathers are gone with it', o['cur'] == 'estrela' and len(o['stops']['estrela']['found']) == 3 and b == 'Continuar Verão, Barra' and 'loriga' in m and tl == 0 and o['tail'] > 1 and not f.js("STOPS.some(q=>q.id==='estrela')") and any(x['sign'] and x['text'] == 'Loriga' for x in g), f'{b}, {tl} feathers')
    # backups
    def give(p): f.p.set_input_files('#file', p); f.wait(350); return f.text('#cp')
    file = PHONES + 'DONE-backup.json'; f.open(wait=600); q = give(file); f.p.click('#keep'); f.wait(1200); c = f.cards()[0]; b = button(f); l = line(f); map_of(f, 1); s = signs(f), flag(f); check('O9', "A backup of DONE made with the old version is restored on NEW: asks first, then the same as H3 and N2", q == 'Queres repor esta cópia? O progresso atual é substituído.' and c['small'] == '109 de 120' and c['img'] == at('pena-aldeia')['picture'] and b == 'Continuar Verão, Barra' and len(s[0]) == 10 and s[1] == ['Aveiro', 5, 6] and l == 'O verão tem 11 imagens novas!', f'"{q}", {c["small"]}, {b}, {len(s[0])} signs')
    f.open(AUTUMN_PHONE()); a = f.st(); give(file); f.p.click('#leave'); f.wait(300); same = f.st() == a and f.cards()[1]['small'] == '30 de 140'; give(file); f.p.click('#keep'); f.wait(1200); c = f.cards(); l = line(f); f.again(); check('O10', 'The same backup on AUTUMN: Não changes nothing, Sim, repor gives 109 de 120 with autumn locked', same and c[0]['small'] == '109 de 120' and c[1]['lock'] is True and c[1]['small'] == 'Depois do verão' and l == 'O verão tem 11 imagens novas!' and line(f) == '' and f.cards()[1]['lock'], f'Não: {same}, then {c[0]["small"]}, {c[1]["small"]}')
    f.c.close(); f = Phone(br, 390, 797, accept_downloads=True); f.open(AUTUMN_PHONE()); map_of(f, 2); x = f.js("(r=>[r.x+40,r.y+15])(document.getElementById('mh').getBoundingClientRect())"); opened = lambda: f.js("document.getElementById('copy').classList.contains('open')"); f.p.mouse.move(*x); f.p.mouse.down(); f.wait(1000); f.p.mouse.up(); f.wait(2600); short = opened(); f.p.mouse.down(); f.wait(3200); long = opened(); f.p.mouse.up(); f.shot('copy'); nm = f.text('#mh')
    check('O12', "Holding the name of the season on the map for 3 seconds opens the backup buttons, 1 second doesn't", not short and long and nm == 'Outono' and f.text('#keep') == 'Guardar cópia' and f.text('#load') is not None, f'1 s {short}, 3 s {long}')
    f.js("navigator.canShare=()=>false")
    with f.p.expect_download() as dl: f.p.click('#keep')
    p = f'{tempfile.mkdtemp()}/copia.json'; dl.value.save_as(p); a = f.st(); f.c.close(); f = Phone(br, 390, 797); f.open(wait=500); f.p.set_input_files('#file', p); f.wait(300); f.p.click('#keep'); f.wait(500); lock = f.cards()[1]['lock']; f.wait(2000); l = line(f); c = f.cards(); b = f.st(); f.p.click('#play'); f.wait(600); check('O11', "A backup of AUTUMN is restored on NEW: both seasons, the feathers and the half-done puzzle are back, and the opening doesn't play again", c[0]['small'] == '120 de 120' and c[1]['small'] == '30 de 140' and f.cur()['tail'] == 4 and not lock and l == '' and f.st()['cur'] == AUTUMN[30]['id'] and len(f.cur()['found']) == 3 and lamp(f) == 4, f'{c[0]["small"]}, {c[1]["small"]}, {f.cur()["tail"]} feathers')
    f.again(); a = f.st(); d = tempfile.mkdtemp(); good = open(p, encoding='utf8').read(); bad = {'other.json': '{"game":"x"}', 'cut.json': good[:len(good) // 2], 'changed.json': good.replace('LIMA', 'LIMO') if 'LIMA' in good else good.replace('verao', 'verdo', 1) if 'verao' in good else good.replace('tail', 'tale', 1), 'picture.json': '\x00\x01'}; r = []
    for n, x in bad.items(): open(f'{d}/{n}', 'w', encoding='utf8').write(x); f.p.set_input_files('#file', f'{d}/{n}'); f.wait(300); r.append(f.text('#cp')); f.p.click('#leave'); f.wait(150)
    check('O13', 'A wrong or cut-off file gives the message and changes nothing', set(r) == {'Este ficheiro não é uma cópia deste jogo.'} and f.st() == a, r[0]); f.c.close()

LETTERS_UP = "()=>[...document.querySelectorAll('#labels span')].map(e=>e.textContent.includes('letras')?0:e.textContent.split('\u2009').filter(c=>c!=='_').length)"
@group('D')
def hints(br):
    f = Phone(br, 390, 797); got = []; q0, q1 = SUMMER[0], AUTUMN[0]
    for q, w in ((q0, world([])), (q1, world(SUMMER, q1['id']))):
        f.open(w); f.p.click('#play'); f.wait(500); new = f.cur()['hints'], f.label(); f.put(hints=0); f.p.click('#hint'); f.wait(200); f.p.click('#yes'); f.wait(600); again = f.cur()['hints'], f.label(); w = world((SUMMER if q is q1 else []) + [q], (AUTUMN[1] if q is q1 else SUMMER[1])['id']); f.open(w); map_of(f, 2 if q is q1 else 1); tap(f, q['district']); f.wait(300); f.p.click('#grid button[data-i]'); f.wait(500); f.p.click('#again'); f.wait(600); got.append((new, again, (f.cur()['hints'], f.label())))
    check('D1', 'Every new puzzle, replay and restart begins with 2 hints, in both seasons', all(x == (2, ['Dica', '2']) for g in got for x in g), got)
    # one word of each length, alone: how many hints until 2 letters are hidden
    A8 = AUTUMN[8]; res = {}; steps = {}
    LV = {n: next(((q, k, i) for q in STOPS for k in (0, 1) for i, c in enumerate(pieces(q['sets'][k])) if len(c) == n), None) for n in (4, 5, 6, 7, 8)}
    for n, (q, k, i) in LV.items():
        a = answers(q['sets'][k]); w = world([x for x in STOPS[:STOPS.index(q)]], q['id']); w['stops'][q['id']] = rec(False, set=k, hints=20, found=[[j, plain(x)] for j, x in enumerate(a) if j != i]); f.open(w); f.p.click('#play'); f.wait(500); st = []; before = 0
        while f.label()[0] == 'Dica' and len(st) < 9: f.p.click('#hint'); f.wait(420); z = max(f.js(LETTERS_UP)); st.append(z - before); before = z
        res[n] = len(st), n - before; steps[n] = st
    check('D2', 'Words of 4, 5, 6, 7 and 8 letters take exactly 1, 2, 3, 4 and 5 hints until 2 letters are hidden', {n: r for n, r in res.items()} == {4: (1, 2), 5: (2, 2), 6: (3, 2), 7: (4, 2), 8: (5, 2)} and all(s[0] == 2 and set(s[1:]) <= {1} for s in steps.values()), steps)
    # every set: with plenty of hints, until the button changes
    wrong = []; order = []; count = collections.Counter(); per = collections.defaultdict(set)
    for q in STOPS:
        for k in (0, 1):
            w = world(STOPS[:STOPS.index(q)], q['id'], sound=False); w['stops'][q['id']] = rec(False, set=k, hints=99); f.write(w); f.p.reload(); f.wait(60); f.p.click('#play'); f.wait(60)
            r = f.js("""()=>{const L=%s,b=document.getElementById('hint'),out=[];let a=L();while(!b.classList.contains('none')&&out.length<80){window.__e('quiet=0');b.onclick();const z=L();out.push(z);a=z}
              return {out,hidden:[...document.querySelectorAll('#labels span')].map(e=>e.textContent.split('\u2009').filter(c=>c==='_').length)}}""" % LETTERS_UP)
            n = len(pieces(q['sets'][k])); sizes = tuple(sorted((len(c) for c in pieces(q['sets'][k])), reverse=True)); per[season(q)['id'], sizes].add(len(r['out']))
            if set(r['hidden']) != {2} or len(r['hidden']) != n: wrong.append((q['id'], k, r['hidden']))
            if any(min(x) == 0 and max(x) > 2 for x in r['out']): order.append((q['id'], k))
            count[season(q)['id']] += 1
    ROW = {(6, 5, 5, 4, 4, 4, 4, 4): 12, (7, 5, 4, 4, 4, 4, 4, 4): 12, (7, 5, 5, 5, 5, 5, 4): 15, (8, 6, 5, 5, 5, 4, 4, 4, 4, 4): 19, (8, 6, 5, 5, 5, 5, 5, 5, 5): 22, (8, 6, 6, 6, 5, 5, 5, 4, 4): 22}
    check('D3', 'No word gets a second hint before every missing word has its first', not order and sum(count.values()) == 2 * len(STOPS), f'{sum(count.values())} sets, wrong {order[:3]}')
    check('D4', f'In all {2 * len(STOPS)} sets, hints stop when every missing word has 2 letters hidden: 12, 12, 15, and 19, 22, 22 hints', not wrong and all(v == {ROW.get(k[1])} for k, v in per.items()) and len(per) == 6, f'{ {"-".join(map(str, k[1])): sorted(v) for k, v in per.items()} }, wrong {wrong[:2]}')
    f.open(world(SUMMER, q1['id'])); f.p.click('#play'); f.wait(500); f.put(hints=0, found=[[0, plain(answers(q1['sets'][0])[0])]]); f.put(tail=3); a = f.label(); b = f.st(); f.p.click('#hint'); f.wait(300); asks = f.js("document.getElementById('ask').classList.contains('open')"), f.text('#ask>div'); f.shot('question'); f.p.click('#no'); f.wait(600); same = f.st() == b and f.on() == 'words'; check('D5', 'With no hints left, the button says Recomeçar and asks first. Não changes nothing', a == ['Recomeçar'] and asks[0] and asks[1].startswith('Queres recomeçar com letras novas?') and same, f'{a}, asks {asks[0]}, unchanged {same}')
    pic = f.js("document.getElementById('app').style.getPropertyValue('--pic')"); f.p.click('#hint'); f.wait(300); f.p.click('#yes'); f.wait(700); c = f.cur(); check('D6', '"Sim" keeps the picture, gives the other letters, 2 hints and a grey tail, and clears the found words', c['set'] == 1 and c['hints'] == 2 and not c['found'] and c['tail'] == 0 and lamp(f) == 0 and f.js("document.getElementById('app').style.getPropertyValue('--pic')") == pic and sorted(f.js("[...document.querySelectorAll('.let')].map(e=>e.textContent).join('')")) == sorted(q1['sets'][1]['letters']), f'set {c["set"]}, {c["hints"]} hints, {f.cur()["tail"]} feathers')
    # the rooster brings the button back, if a word can still get a hint
    a = answers(q1['sets'][0]); six = next(i for i, x in enumerate(a) if len(x) == 6); three = next(x for x in q1['sets'][0]['words'].split() if len(x) == 3); base = lambda **k: (lambda w: (w['stops'].__setitem__(q1['id'], rec(False, hints=0, tail=5, **k)), w)[1])(world(SUMMER, q1['id']))
    f.open(base(found=[[j, plain(x)] for j, x in enumerate(a) if j != six])); f.p.click('#play'); f.wait(500); b0 = f.label(); f.swipe(three, 6000); check('D7', 'The button says Recomeçar, a 6-letter word is open, and the rooster gives a hint: Dica with 1', b0 == ['Recomeçar'] and f.label() == ['Dica', '1'], f'{b0} -> {f.label()}')
    four = [i for i, x in enumerate(a) if len(x) == 4][:2]; f.open(base(found=[[j, plain(x)] for j, x in enumerate(a) if j not in four], tips=[[i, a[i], 2] for i in four])); f.p.click('#play'); f.wait(500); b0 = f.label(); f.swipe(three, 0); f.wait(1500); came = f.showing(); f.wait(4500); b1 = f.label(); w = f.st(); w['stops'][q1['id']] = whole(q1); w['cur'] = q1['id']; f.open(w); f.p.click('#play'); f.wait(500); nxt = name(f), f.label()
    check('D8', 'Every missing word has 2 letters hidden and the rooster gives a hint: the show plays, the button stays Recomeçar, the next puzzle starts with 2', b0 == ['Recomeçar'] and came and b1 == ['Recomeçar'] and nxt == (AUTUMN[1]['name'], ['Dica', '2']), f'{b0}, show {came}, {b1}, next {nxt}'); f.c.close()

def toy(letters='ABCDEFGH', z='outono', missing=8):
    """A made-up level where words of every length are bonus words: all pieces but one are filled."""
    base = AUTUMN[0] if z == 'outono' else SUMMER[0]; s = base['sets'][0]; w = 'abc bcd cde def efg fgh abcd bcda cdab abcde bcdea abcdef bcdefa abcdefg bcdefga abcdefgh bcdefgha hgfedcba'.split(); by = {n: [x for x in w if len(x) == n] for n in range(3, 9)}
    return {**base, 'sets': [{'letters': letters, 'grid': s['grid'], 'hints': ' '.join(w), 'words': ' '.join(w)}] * 2}
@group('R')
def rooster(br):
    f = Phone(br, 390, 797); T = toy(); made_up(f, SUMMER + [T] + AUTUMN[1:]); P = pieces(T['sets'][0]); fill = lambda free: [[i, ('ABCDEFGH' * 2)[i % 7:][:len(c)]] for i, c in enumerate(P) if i != free]; words = T['sets'][0]['words'].split()
    # filled pieces need words of the made-up dictionary
    def filled(free): return [[i, plain(next(x for x in words if len(x) == len(c)))] for i, c in enumerate(P) if i != free]
    got = {}; big8 = next(i for i, c in enumerate(P) if len(c) == 8); little = 0
    for n in (3, 4, 5, 6, 7, 8):
        w = world(SUMMER, T['id']); w['stops'][T['id']] = rec(False, found=filled(big8 if n < 8 else little)); f.open(w, 400); f.p.click('#play'); f.wait(450); x = [y for y in words if len(y) == n][-1]; f.swipe(x, 60); m = f.msg(); f.wait(1300); got[n] = lamp(f), f.cur()['tail'], m
    want = {n: (n // 2, n // 2, f'Boa! Mais {n // 2} pena{"s" if n > 3 else ""} para o galo') for n in (3, 4, 5, 6, 7, 8)}; check('R1', 'Bonus words of 3 to 8 letters colour 1, 2, 2, 3, 3 and 4 feathers, and the message names the right number', got == want, got); f.c.close()
    def tails(q, tests):
        f = Phone(br, 390, 797); out = []; Q = toy(z=season(q)['id']); made_up(f, [Q if x is q else x for x in STOPS]); P = pieces(Q['sets'][0]); big = max(range(len(P)), key=lambda i: len(P[i])); ws = Q['sets'][0]['words'].split()
        for t, n in tests: w = world(SUMMER if q is AUTUMN[0] else [], q['id']); w['stops'][q['id']] = rec(False, hints=1, tail=t, found=[[i, plain(next(x for x in ws if len(x) == len(c)))] for i, c in enumerate(P) if i != big]); f.open(w, 400); f.p.click('#play'); f.wait(450); f.swipe([x for x in ws if len(x) == n][-1], 6000); out.append((f.cur()['hints'] - 1, f.cur()['tail'], lamp(f)))
        f.c.close(); return out
    a = tails(SUMMER[0], [(3, 3), (4, 3), (4, 5)]); check('R2', 'Summer, 5 feathers: 3 and a 3-letter word give no hint, 4 and a 3-letter word one hint and an empty tail, 4 and a 5-letter word one hint and 1 spare feather', a == [(0, 4, 4), (1, 0, 0), (1, 1, 1)], a)
    a = tails(AUTUMN[0], [(4, 3), (5, 3), (5, 4)]); check('R3', 'Autumn, 6 feathers: 4 and a 3-letter word give no hint, 5 and a 3-letter word one hint and an empty tail, 5 and a 4-letter word one hint and 1 spare feather', a == [(0, 5, 5), (1, 0, 0), (1, 1, 1)], a)
    # every level has its own feathers and hints
    def go_to(z, press='#cont'): f.p.click('#bMap'); f.wait(450); f.p.click('#back'); f.wait(450); map_of(f, z); f.p.click(press); f.wait(700)
    f = Phone(br, 390, 797); q = SUMMER[0]; T3 = [x for x in q['sets'][0]['words'].split() if len(x) == 3]; w = world(SUMMER, q['id']); w['stops'][q['id']] = HALFWAY(q, 1, 0, at=1, hints=1) | {'done': True}; w['turns'] = 1; f.open(w); f.p.click('#play'); f.wait(500); [f.swipe(x, 1300) for x in T3[:4]]; a = f.cur()['tail'], lamp(f), f.cur()['hints']; go_to(2); b = f.st()['cur'], f.cur()['tail'], lamp(f), feathers(f), f.cur()['hints'], f.label()
    f.swipe(next(x for x in AUTUMN[0]['sets'][0]['words'].split() if len(x) == 3), 40); f.e(f"enter({STOPS.index(AUTUMN[1])})"); seen = 0
    for _ in range(14): f.wait(110); seen = max(seen, lamp(f))
    check('R4', 'After 4 feathers in a summer level, the next level starts with a grey tail and 2 hints. A feather that is still in the air when she leaves does not land there', a == (4, 4, 1) and b == (AUTUMN[0]['id'], 0, 0, 6, 2, ['Dica', '2']) and seen == 0, f'{a} -> {b}, landed {seen}')
    go_to(1); c = f.st()['cur'], f.cur()['tail'], lamp(f), f.cur()['hints'], f.label(), len(f.cur()['bonus']); check('R5', 'Back in the half-done level: its 4 feathers and its 1 hint are still there', c == (q['id'], 4, 4, 1, ['Dica', '1'], 4), c)
    w = world(SUMMER[:1], SUMMER[1]['id']); w['stops'][SUMMER[1]['id']] = rec(False, tail=3, hints=4); f.open(w); f.p.click('#play'); f.wait(500); a = lamp(f), f.cur()['hints']; finish_level(f); f.p.click('#next'); f.wait(700)
    for _ in range(12):
        if f.st()['cur'] == SUMMER[2]['id'] or not f.js("document.getElementById('cont').offsetWidth"): break
        f.p.click('#cont'); f.wait(700)
    b = f.st()['cur'], f.cur()['tail'], lamp(f), f.label(); f.p.click('#bMap'); f.wait(450); tap(f, SUMMER[1]['district']); f.wait(300); f.p.click('[data-i="1"]'); f.wait(500); f.p.click('#again'); f.wait(700); c = f.st()['cur'], f.cur()['tail'], lamp(f), f.label()
    check('R6', 'A level is finished with 3 feathers and 4 hints left: the next level, and the same one played again, start with a grey tail and 2 hints', a == (3, 4) and b == (SUMMER[2]['id'], 0, 0, ['Dica', '2']) and c == (SUMMER[1]['id'], 0, 0, ['Dica', '2']), f'{a}, next {b}, again {c}')
    # the show
    q = AUTUMN[0]; T3 = [x for x in q['sets'][0]['words'].split() if len(x) == 3]
    def ready(**k): w = world(SUMMER, q['id']); w['stops'][q['id']] = rec(False, **{'tail': 5, **k}); f.open(w, 400); f.p.click('#play'); f.wait(500)
    vis = "getComputedStyle(document.getElementById('show')).display"; ready(); f.swipe(T3[0], 0); f.p.wait_for_function(vis + "!=='none'"); t = f.js('performance.now()')
    for i in range(3): f.wait(700); f.shot(f'show-outono-{i + 1}')
    f.p.wait_for_function(vis + "==='none'"); full = (f.js('performance.now()') - t) / 1000; ready(); f.swipe(T3[0], 0); f.p.wait_for_function(vis + "!=='none'"); f.wait(400); f.p.touchscreen.tap(195, 300); f.wait(260); skipped = not f.showing() and f.cur()['hints'] == 3
    ready(); f.swipe(T3[0], 60); f.swipe(answers(q['sets'][0])[0], up=False); f.wait(3000); held = f.showing(); f.T('touchEnd'); f.wait(700); after = f.showing(); check('R7', 'The show takes 2.3 to 3.9 seconds, a tap ends it, and it waits while a finger is on the letters', 2.3 < full < 3.9 and skipped and not held and after, f'{full:.1f} s, ended by a tap {skipped}, during a swipe {held}, after it {after}')
    ready(); f.swipe(T3[0], 0); f.p.wait_for_function(vis + "!=='none'"); f.wait(900); f.again(500); f.p.click('#play'); f.wait(500); check('R8', 'The game is closed in the middle of the show: the hint is there afterwards', f.cur()['hints'] == 3 and f.label() == ['Dica', '3'] and f.cur()['tail'] == 0, f'{f.label()}, tail {f.cur()["tail"]}')
    ends = []
    a = answers(q['sets'][0]); four = [i for i, x in enumerate(a) if len(x) == 4][:1]
    for k in ({}, {'hints': 0, 'found': [[j, plain(x)] for j, x in enumerate(a) if j not in four], 'tips': [[four[0], a[four[0]], 2]]}):
        ready(**k); lab = f.label()[0]; f.js("()=>{window.__fly=[];const g=()=>{const e=[...document.querySelectorAll('#show>div')].find(d=>d.innerHTML.includes('#ffc93c'));if(e){const r=e.getBoundingClientRect();if(+getComputedStyle(e).opacity>.5)window.__fly.push([r.x+r.width/2,r.y+r.height/2])}requestAnimationFrame(g)};g()}"); f.swipe(T3[0], 5200); last = f.js("window.__fly.at(-1)"); r = f.js("(r=>[r.left,r.top,r.right,r.bottom])(document.getElementById('hint').getBoundingClientRect())"); ends.append((lab, last and r[0] - 12 < last[0] < r[2] + 12 and r[1] - 40 < last[1] < r[3] + 20))
    check('R9', 'The golden feather flies to the hint button, also when it says Recomeçar', [e[0] for e in ends] == ['Dica', 'Recomeçar'] and all(e[1] for e in ends), ends)
    # pictures for the look at his clothes
    for z, w in (('verao', world([], SUMMER[0]['id'])), ('outono', world(SUMMER, AUTUMN[0]['id']))):
        w['stops'][w['cur']] = rec(False, tail=4 if z == 'verao' else 5); f.open(w); f.shot(f'galo-{z}-home'); f.p.click('#play'); f.wait(700); f.shot(f'galo-{z}-plate'); t3 = next(x for x in f.set()['words'].split() if len(x) == 3); f.swipe(t3, 0); f.p.wait_for_function(vis + "!=='none'"); f.wait(1500); f.shot(f'galo-{z}-show'); f.wait(2600)
    f.c.close()

@group('B')
def grey(br):
    f = Phone(br, 390, 797); FIL = "()=>[...document.querySelectorAll('.piece.img')].map(p=>[p.classList.contains('placed'),getComputedStyle(p.querySelector('b')).filter])"; out = []; miss = []; times = []; quick = []
    for q in (SUMMER[0], AUTUMN[0]):
        a = answers(q['sets'][0]); w = world(STOPS[:STOPS.index(q)], q['id']); w['stops'][q['id']] = rec(False, found=[[i, plain(x)] for i, x in enumerate(a)], at=5); f.open(w); f.p.click('#play'); f.wait(500); g = lambda: all('grayscale(1)' in x[1] for x in f.js(FIL) if not x[0]) and len(f.js(FIL)) == len(a)
        one = g(); f.shot(f'grey-{season(q)["id"]}'); f.drag(1, up=False); drag = g(); f.T('touchMove', 195, 760); f.T('touchEnd'); f.wait(400); f.again(500); f.p.click('#play'); f.wait(500); out.append((one, drag, g()))
        c = f.cells()[1]; f.drag(1, 140 if min(x for _, x in c) < 3 else -140); f.wait(300); miss.append((f.cur()['placed'] == [], g(), f.js("()=>{const p=document.querySelectorAll('.piece')[1].getBoundingClientRect();return p.top>document.getElementById('board').getBoundingClientRect().bottom}")))
        # how long the colours take, and when the next piece can be picked up
        f.js("()=>{window.__c=[];const p=document.querySelectorAll('.piece')[2];let t=0;const g=()=>{if(p.classList.contains('placed')){t=t||performance.now();const v=[...p.querySelectorAll('b')].map(b=>getComputedStyle(b).filter);window.__c.push([performance.now()-t,v.every(x=>x==='none'||/grayscale\\(0\\)/.test(x)),v.some(x=>x!=='none'&&!/grayscale\\(0\\)/.test(x))])}requestAnimationFrame(g)};g()}"); f.drag(2, up=False); f.T('touchEnd'); f.wait(100)
        i = 3; r = f.js("i=>{const r=[...document.querySelectorAll('.piece')[i].querySelectorAll('u')].map(u=>u.getBoundingClientRect()),m=(f,k)=>Math[f](...r.map(a=>a[k]));return [(m('min','left')+m('max','right'))/2,(m('min','top')+m('max','bottom'))/2]}", i); f.T('touchStart', *r); f.T('touchMove', r[0], r[1] - 60); quick.append(f.js("document.querySelectorAll('.piece')[3].classList.contains('fast')")); f.T('touchMove', 195, 770); f.T('touchEnd'); f.wait(900); c = f.js('window.__c'); times.append(round(next((x[0] for x in c if x[1]), 9999)))
    check('B1', 'In both seasons every waiting piece is grey, also while it is dragged and after opening the game again', all(all(x) for x in out), out)
    check('B2', 'A piece dropped in the wrong place goes back and stays grey', all(all(x) for x in miss), miss); check('B3', 'A piece that clicks in has its full colours after 0.3 to 0.7 seconds', all(300 <= t <= 700 for t in times), f'{times} ms'); check('B4', 'Another piece can be picked up 0.1 seconds after the last one clicked in', all(quick), quick)
    f.open(w); f.p.click('#play'); f.wait(500); hidden = f.js("['','::before','::after'].every(q=>[document.getElementById('board'),...document.querySelectorAll('#board i')].every(e=>getComputedStyle(e,q||null).backgroundImage==='none'))"); f.shot('empty-frame-7'); a = []; c = f.cells()[1]; k = len(f.js("[...document.querySelectorAll('#board i')].map(e=>1)"))
    f.drag(1, up=False); a += f.lit(); f.T('touchMove', 195, 760); f.T('touchEnd'); f.wait(500)
    for _ in range(5): f.drag(1, 140 if min(x for _, x in c) < 3 else -140); a += f.lit()
    check('B6', 'The empty 7 by 7 frame gives nothing away, and nothing lights up after 5 misses', hidden and a == [] and k == 49 and f.cur()['placed'] == [], f'{k} tiles, lit {a}'); f.c.close()

if __name__ == '__main__':
    import collections, runpy
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check-look.py'), encoding='utf8').read())
    except FileNotFoundError: pass
    want = [g for g in GROUPS if not CLI or g in CLI]
    with sync_playwright() as pw:
        for g in want:
            br = pw.chromium.launch(executable_path=shutil.which('google-chrome') or None); t = time.time()
            try: GROUPS[g](br)
            except Exception as e: ok(f'{g}. the group stopped', False, traceback.format_exc()[-700:])
            if errors: ok(f'{g}. no errors in the game', False, str(errors[:3])); errors.clear()
            print(f'      group {g}: {time.time() - t:.0f} s', flush=True); br.close()
    bad = [n for n, g in results if not g]; print(f'\n{len(results) - len(bad)} of {len(results)} passed' + (', failed: ' + ' | '.join(b[:60] for b in bad) if bad else '')); sys.exit(1 if bad else 0)
