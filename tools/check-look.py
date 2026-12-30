"""More groups for check-seasons.py: the new levels (T), pictures, facts and texts (X), look and size (V), everything else (E). It is run by check-seasons.py."""
import words as W, importlib.util
from PIL import Image, ImageChops, ImageFilter
import collections
import io
_s = importlib.util.spec_from_file_location('checkpicture', f'{ROOT}/tools/check-picture.py'); PIC = importlib.util.module_from_spec(_s); _s.loader.exec_module(PIC)
LV = json.load(open(f'{ROOT}/content/levels.json', encoding='utf8')); LEVEL = {q['id']: q for q in LV}; ROUTE = {s['id']: s['route'] for s in json.load(open(f'{ROOT}/content/seasons.json', encoding='utf8'))}
OLD_IDS = set(open(f'{ROOT}/content/old-ids.txt', encoding='utf8').read().split()); MINE = NEWS + AUTUMN
PLATE = "()=>[...document.querySelectorAll('.let')].map(l=>[(Math.atan2(parseFloat(l.style.top)-50,parseFloat(l.style.left)-50)+7)%(2*Math.PI),l.textContent]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join('')"
def sizes(s): return dict(collections.Counter(len(c) for c in pieces(s)))
def source():      # word -> where its meaning comes from, as written in content/sources.txt; the forms of verbs have the verb
    return open(f'{ROOT}/content/sources.txt', encoding='utf8').read()

@group('T')
def levels(br):
    J = {d['id']: d['name'] for d in DISTRICTS}; per = [[q['district'] for q in AUTUMN[i:i + 7]] for i in range(0, 140, 7)]
    check('T1', 'Autumn has 140 levels: 20 districts in the order of the document, 7 in each', len(AUTUMN) == 140 and [p[0] for p in per] == ROUTE['outono'] and all(len(set(p)) == 1 for p in per) and [q['place'] for q in AUTUMN] == [1, 2, 3, 4, 5, 6, 7] * 20 and ROUTE['outono'] == 'vila-real braganca guarda viseu coimbra leiria lisboa santarem castelo-branco portalegre evora setubal beja faro madeira acores viana braga porto aveiro'.split(), f'{len(AUTUMN)} levels, {" ".join(p[0] for p in per)}')
    base = lambda q: q['id'].removesuffix('-outono'); places = {q['id'] for q in SUMMER}; back = [q for q in AUTUMN if base(q) in places | OLD_IDS or base(q) == 'trajes']; new = [base(q) for q in AUTUMN if q not in back]      # trajes: the costumes of Viana, in summer the picture of the Agonia pilgrimage
    NEW25 = set('lagar castanhas faias ucanha macas veados alcobaca eletrico assadas dornes golega miscaros castelo-de-vide azeitona evoramonte flamingos porco-preto medronho fanal cagarros desfolhada albergaria caves serralves fonte-fria'.split())
    check('T2', '115 are returning places and 25 are new', len(back) == 115 and set(new) == NEW25 and len(new) == 25, f'{len(back)} return, {len(new)} new: {" ".join(new)}')
    v = LEVEL['vindima-outono']; check('T3', 'The first level is the treading of the grapes, Vindima no Douro is level 5, 6 or 7 of Vila Real, the last level is from the Mealhada area', AUTUMN[0]['id'] == 'lagar-outono' and v['district'] == 'vila-real' and v['place'] in (5, 6, 7) and base(AUTUMN[-1]) in ('bucaco', 'luso', 'leitao', 'fonte-fria'), f'first {AUTUMN[0]["title"]}, Vindima {v["place"]}, last {AUTUMN[-1]["title"]}')
    FEAST = {'verao': {'sao-joao', 'santo-antonio', 'tabuleiros', 'campo-maior', 'sao-mateus'}, 'outono': {'vindima'}, 'inverno': {'carnaval', 'caretos', 'lazarim', 'estrela', 'nazare'}, 'primavera': {'queima', 'flor', 'imperios', 'cerejeiras'}}; every = set().union(*FEAST.values())
    a, s = {base(q) for q in AUTUMN} & every, {q['id'] for q in SUMMER} & every; check('T4', 'Of the 15 festivals and special moments, autumn has only Vindima no Douro, and summer only its own five', len(every) == 15 and a == FEAST['outono'] and s == FEAST['verao'], f'autumn {sorted(a)}, summer {sorted(s)}')
    ids = [q['id'] for q in STOPS]; check('T5', 'Every level has a name for saving that no other level has or ever had', len(set(ids)) == len(ids) == 260 and not set(ids) & OLD_IDS and len(OLD_IDS) == 11, f'{len(set(ids))} different names, {len(OLD_IDS)} old ones never used again')
    odd = []; soft = 0; rows = collections.Counter()
    for q in AUTUMN:
        k, want = W.row_of(season(q), q['place'], ROUTE['outono'].index(q['district']))
        for nr, s in enumerate(q['sets']):
            r = next((i for i, (_, z) in enumerate(W.TABLE['outono']) if z == sizes(s)), None); rows[r] += 1
            if r != k and not (nr and r is not None and r < k): odd.append((q['id'], nr, r, k))
            soft += r != k
    first14 = all(sizes(q['sets'][0]) == W.TABLE['outono'][0][1] == sizes(q['sets'][1]) for q in AUTUMN[:14])
    check('T7', 'Vila Real and Bragança use the first autumn row of the difficulty table, all other levels follow the table', not odd and first14 and all(q['district'] in ('vila-real', 'braganca') for q in AUTUMN[:14]), f'sets per row {dict(sorted(rows.items()))}, {soft} restart sets use an easier row, wrong {odd[:3]}')
    odd = []
    for q in AUTUMN:
        for s in q['sets']:
            c = pieces(s); shape = [tuple(sorted((y - min(b for b, _ in p), x - min(b for _, b in p)) for y, x in p)) for p in c]
            if sum(map(len, c)) != 49 or len({t for p in c for t in p}) != 49 or any(max(max(y, x) for y, x in p) > 2 for p in shape) or len(set(shape)) != len(shape): odd.append((q['id'], s['letters']))
    check('T8', 'In all 280 autumn sets the pieces cover 49 tiles, fit in 3 by 3, and no two have the same shape', not odd, f'280 sets, wrong {odd[:3]}')
    k = collections.Counter(''.join(sorted(s['letters'])) for q in STOPS for s in q['sets']); twice = [x for x, n in k.items() if n > 1]; check('T9', 'No two of the 520 sets have the same letters, in any order', sum(k.values()) == 520 and not twice, f'{len(k)} different sets, twice {twice}')
    f = Phone(br, 390, 797); f.open(); told = []; seen = 0
    for q in STOPS:
        for nr in (0, 1):
            long5 = [w for w in map(plain, q['sets'][nr]['words'].split()) if len(w) > 4]; n = len(q['sets'][nr]['letters'])
            for how, order in (('new', []), ('old save', list(range(n)))):
                w = world(STOPS[:STOPS.index(q)], q['id'], sound=False); w['stops'][q['id']] = rec(False, set=nr, order=order, found=[]); f.write(w); f.p.reload(); f.wait(40); f.js("()=>document.getElementById('play').onclick()"); f.wait(30)
                for z in range(4 if how == 'new' else 1):
                    if z: f.js("()=>{window.__e('quiet=still_=0');document.getElementById('mix').onclick()}")
                    a = f.js(PLATE); seen += 1
                    if sorted(a) != sorted(q['sets'][nr]['letters']) or any(x in y + y for x in long5 for y in (a, a[::-1])): told.append((q['id'], how, a))
    f.c.close(); check('T10', 'In all 520 sets, no word of 5 or more letters can be read around the plate, at the start or after Baralhar', not told, f'{seen} plates read, {len(told)} give a word away {told[:3]}')
    P = {}
    for q in MINE:
        for nr, s in enumerate(q['sets']): P[q['id'], nr] = W.plays(s['letters'], sizes(s), season(q)['feathers']), s['letters']
    low = sorted((p, i, nr, l) for (i, nr), (p, l) in P.items()); check('T11', 'All 302 sets of the 151 new levels pass "Not too hard" with at least 90%', len(P) == 302 and low[0][0] >= .9, 'the ten lowest: ' + ', '.join(f'{i} {l} {p:.2%}' for p, i, _, l in low[:10]))
    few = []; harder = []; rude = []; plural = []
    for q in MINE:
        for s in q['sets']:
            if W.spare(s['letters'], sizes(s)) < 1: few.append(s['letters'])
            for h in s['hints'].split():
                if not W.decent(h): rude.append(h)
                if W.singular(W.plain(h)): plural.append(h)
            word = W.SHOW.get(s['letters'].lower())
            if not word or not W.proper(word): rude.append(s['letters'])
        if P[q['id'], 1][0] < P[q['id'], 0][0] - .01: harder.append(q['id'])
    coarse = [w for q in MINE for s in q['sets'] for w in s['words'].split() if W.coarse(w)]
    check('T12', 'The 151 new levels pass "Enough words", "Fair restart" and "Right words". No plural fills a piece of its own', not (few or harder or rude or plural or coarse), f'too few words {few}, harder restart {harder}, not right {rude[:5]}, plurals {plural[:5]}, vulgar {coarse[:5]}')

@group('B5')
def tiles(br):
    bad = {}; frames = {z['id']: z['frame'] for z in SEASONS}
    for q in STOPS:
        x = PIC.check(f'{ROOT}/' + q['picture'], frames[q['season']], [s['grid'] for s in q['sets']], False)
        if x: bad[q['id']] = x
    check('B5', 'All 260 pictures pass the picture check, in black and white and in colour, with both sets of pieces', len(STOPS) == 260 and not bad, f'{len(STOPS) - len(bad)} of {len(STOPS)} pass {dict(list(bad.items())[:3])}')

def entries():      # content/places.txt
    out = {}; now = None
    for l in open(f'{ROOT}/content/places.txt', encoding='utf8'):
        l = l.strip()
        if l.startswith('== '): now = l[3:].split(' | ')[0]; out[now] = {}
        elif now and ': ' in l: k, v = l.split(': ', 1); out[now][k] = v
    return out
TEXTS = ['Depois do verão', 'Em breve', 'Termina o verão primeiro']
@group('X')
def texts(br):
    phone = json.loads('{' + open(f'{ROOT}/sw.js', encoding='utf8').read().split('const FILES = {')[1].split('}')[0] + '}'); old_ = sorted(p for p in phone if re.sub(r'pictures/|\..*', '', p) in OLD_IDS)
    check('X5', 'None of the 11 old summer drawings is among the files for the phone', len(OLD_IDS) == 11 and not old_ and not [p for p in os.listdir(f'{ROOT}/pictures') if p.split('.')[0] in OLD_IDS], f'{len(phone)} files, old ones {old_}')
    own = {q['id']: q['fact'] for q in SUMMER}; key = lambda t: {w for w in re.findall(r'[a-zà-ú0-9]{4,}', t.lower())}; same = [(q['id'], sorted(key(q['fact']) & key(own[b]))) for q in AUTUMN for b in [q['id'].removesuffix('-outono')] if b in own and (q['fact'] == own[b] or len(key(q['fact']) & key(own[b])) > .5 * len(key(q['fact'])))]
    check('X8', 'No autumn fact is the same as the summer fact of that place', not same and len({q['fact'] for q in STOPS}) == 260, f'{len({q["fact"] for q in STOPS})} different facts, alike {same}')
    allw = {w for q in STOPS for s in q['sets'] for w in s['words'].split()}; f = Phone(br, 375, 667).go()
    wide = f.js("""async()=>{await document.fonts.load('600 17px "Baloo 2"');await document.fonts.load('800 20px "Baloo 2"');const m=document.getElementById('msg'),o=[];m.className='mean';for(const [k,v] of Object.entries(MEANINGS)){m.innerHTML='<b></b><span></span>';m.children[0].textContent=k;m.children[1].textContent=v;if(m.scrollWidth>m.clientWidth||m.children[1].getBoundingClientRect().bottom>m.getBoundingClientRect().bottom+1)o.push([k,m.scrollWidth])}return o}"""); f.c.close()
    src = source(); based = {l.split(':')[0] for l in src.splitlines() if l and not l.startswith((' ', '='))}; verbs = {w for w in allw if MEAN.get(w, '').startswith('forma do verbo')}; loose = sorted(allw - based - verbs - set(W.FIXED))
    check('X9', 'Every accepted word of all 520 sets has a meaning that fits on one line at 375 wide, and is based on a dictionary entry or marked as written for the game', allw == set(MEAN) and not wide and not loose, f'{len(allw)} words, {len(based & allw)} listed with their source, {len(verbs)} verb forms, too wide {wide[:5]}, without a source {loose[:5]}')
    # every text of the table "What the game says", at its moment
    hit = {}
    def saw(t, where): hit[t] = hit.get(t) or bool(where and t in where)
    s = Site(ROOT, .02); c = br.new_context(viewport={'width': 390, 'height': 797}, has_touch=True); p = visit(c, s.url, 700); t = p.evaluate("document.getElementById('lt').innerText+' '+document.getElementById('ls').innerText.replace(/\\n/g,' ')"); saw(LOADING, t); s.down = True; c.set_offline(True); p.wait_for_function("document.getElementById('lt').textContent.startsWith('Sem internet')", timeout=12000); t = p.evaluate("document.getElementById('lt').innerText+' '+document.getElementById('ls').innerText.replace(/\\n/g,' ')"); saw(NONET, t); c.close(); s.close()
    f = Phone(br, 390, 797); f.open(); all_ = lambda: f.js('document.body.innerText'); cards = lambda k: f.cards()[k]['small']
    def tapped(k): f.p.click(f'.season:nth-child({k})'); f.wait(500); return f.text('#line_') or ''
    saw('Depois do verão', cards(1)); saw('Em breve', cards(2)); saw('Termina o verão primeiro', tapped(2)); hit['Em breve (tapped)'] = tapped(3) == 'Em breve'; saw('Começar', button(f))
    f.p.click('#play'); f.wait(1800); saw('Desliza o dedo pelas letras', f.msg()); q = SUMMER[0]; ws = list(f.words()); praise = set(); bonus = next(w for w in q['sets'][0]['words'].split() if len(w) == 3 and w not in ws); four = next(w for w in q['sets'][0]['words'].split() if len(w) == 4 and w not in q['sets'][0]['hints'].split()[:0] and w not in ws)
    praise.add(f.swipe(ws[0], 200) or f.msg()); f.wait(1500); hit['meaning after a word'] = f.meaning() == [ws[0], MEAN[ws[0]]]; f.swipe(ws[0], 200); saw('Já encontraste essa', f.msg()); f.swipe(bonus, 250); saw('Boa! Mais 1 pena para o galo', f.msg()); f.wait(900)
    for w in ws[1:-1]: f.swipe(w, 200); praise.add(f.msg()); f.wait(300)
    f.put({'tail': 0}, bonus=[]); f.p.wait_for_timeout(100)
    w6 = next((w for w in q['sets'][0]['words'].split() if len(w) in (4, 5) and plain(w) not in [x[1] for x in f.cur()['found']] and len([1 for z in ws if len(z) == len(w) and plain(z) not in [x[1] for x in f.cur()['found']]]) == 0), None); f.swipe(w6, 250); saw('Boa! Mais 2 penas para o galo', f.msg()); f.wait(900)
    f.put({'tail': 4}, bonus=[]); f.swipe(bonus, 100); f.p.wait_for_function("getComputedStyle(document.getElementById('show')).display!=='none'", timeout=9000); f.wait(1700); show = f.js("document.getElementById('show').innerText.replace(/\\s+/g,' ')"); saw('Có-có-ró-có! Ganhaste uma dica', show); f.wait(4500)
    f.swipe(ws[-1], 100); f.p.wait_for_function("document.getElementById('msg').textContent==='Encontraste todas as palavras!'||document.getElementById('app').dataset.phase==='pic'", timeout=9000); saw('Encontraste todas as palavras!', f.msg()); f.p.wait_for_function("document.querySelectorAll('.piece.img').length===document.querySelectorAll('.piece').length", timeout=16000); f.wait(1500); saw('Arrasta as peças para a imagem', f.msg())
    LINES = re.search(r"\['Boa!'[^\]]*\]", open(f'{ROOT}/game.js', encoding='utf8').read()); hit['Boa! / Muito bem! / Que bonito! / Excelente! / Maravilha!'] = praise <= {'Boa!', 'Muito bem!', 'Que bonito!', 'Excelente!', 'Maravilha!'} and len(praise) > 1 and bool(LINES) and all(x in LINES[0] for x in ('Muito bem!', 'Que bonito!', 'Excelente!', 'Maravilha!'))
    f.open(world([SUMMER[0]], SUMMER[1]['id'])); f.p.click('#play'); f.wait(500); f.put(hints=0); f.p.click('#hint'); f.wait(450); a = f.text('#ask>div'); saw('Queres recomeçar com letras novas? A imagem fica a mesma. As palavras já encontradas desaparecem.', a); saw('Sim, recomeçar', a); saw('Não, continuar', a)
    f.open(world(SUMMER[:3], SUMMER[3]['id'])); map_of(f, 1); saw('Início', f.text('#back')); saw('Estás em Aveiro', told(f)); saw('Significados adaptados do Wikcionário (CC BY-SA)', f.text('#credit')); tap(f, 'porto'); f.wait(200); saw('ainda por descobrir', told(f)); district(f, 'aveiro'); saw('Ainda por descobrir', f.text('#grid'))
    f.open(old=old('DONE'), wait=800); saw('O verão tem 11 imagens novas!', line(f)); map_of(f, 1); saw('Tens 11 imagens novas para descobrir', told(f))
    f.open(world([q for q in SUMMER if q is not NEWS[0]], stops={NEWS[0]['replaces']: rec()})); map_of(f, 1); saw('Tens 1 imagem nova para descobrir', told(f)); f.open(old=old('MIDDLE'), wait=800); saw('O verão tem 1 imagem nova!', line(f))
    for d, t in (('aveiro', 'Completaste o distrito de Aveiro!'), ('madeira', 'Completaste a Madeira!'), ('acores', 'Completaste os Açores!')):
        x = max((q for q in SUMMER if q['district'] == d), key=lambda q: q['place']); i = SUMMER.index(x); end_with(f, x, world(SUMMER[:i], x['id'])); f.p.click('#next'); f.wait(500); saw(t, told(f)); f.wait(4000)
        if d == 'aveiro': saw('Próxima paragem: Coimbra', told(f))
    end_with(f, NEWS[-1], world([q for q in SUMMER if q is not NEWS[-1]], NEWS[-1]['id'])); f.p.click('#next'); f.wait(4200); saw('Percorreste Portugal inteiro!', told(f)); f.p.click('#cont'); f.wait(2600); saw('O outono chegou!', line(f))
    f.js("document.getElementById('copy').classList.add('open')"); a = f.text('#copy'); saw('Guardar cópia', a); saw('Repor cópia', a); f.p.set_input_files('#file', {'name': 'x.json', 'mimeType': 'application/json', 'buffer': b'{"game":"x"}'}); f.wait(400); saw('Este ficheiro não é uma cópia deste jogo.', all_()); f.p.set_input_files('#file', PHONES + 'DONE-backup.json'); f.wait(400); a = all_().replace('\n', ' '); saw('Queres repor esta cópia? O progresso atual é substituído.', a); saw('Sim, repor', a); hit['Não'] = 'Não' in a; f.c.close()
    # a made-up word: no text
    f = Phone(br, 390, 797); f.open(world([SUMMER[0]], SUMMER[1]['id'])); f.p.click('#play'); f.wait(600); L = SUMMER[1]['sets'][0]['letters']; f.swipe(next(x for x in (L[0] + L[2] + L[1] + L[4], L[5] + L[4] + L[3] + L[2]) if x.lower() not in {plain(w).lower() for w in SUMMER[1]['sets'][0]['words'].split()}), 900); hit['no text for a made-up word'] = (f.msg() or '') == ''; f.c.close()
    # winter and spring, with made-up levels
    f = Phone(br, 390, 797); q = lambda z, d, k: {**SUMMER[0], 'id': f'{z}{k}', 'season': z, 'district': d, 'place': k}; few = [q('verao', 'aveiro', 1), q('outono', 'vila-real', 1), q('inverno', 'guarda', 1), q('primavera', 'castelo-branco', 1)]; made_up(f, few)
    st = lambda *d: {'v': 3, 'cur': d[-1] if d else 'verao1', 'tail': 0, 'sound': False, 'seenW': True, 'seenP': True, 'opened': list({'verao1': ['outono'], 'outono1': ['inverno'], 'inverno1': ['primavera']}[x][0] for x in d if x in ('verao1', 'outono1', 'inverno1')), 'seen': [], 'told': [], 'turns': 0, 'stops': {x: rec() for x in d}}
    w = st('verao1'); w['seen'] = ['outono']; f.open(w); saw('Depois do outono', cards(2)); saw('Depois do inverno', cards(3)); saw('Termina o outono primeiro', tapped(3)); saw('Termina o inverno primeiro', tapped(4))
    w = st('verao1', 'outono1'); w['seen'] = ['outono']; f.open(w, wait=2600); saw('O inverno chegou!', line(f)); w = st('verao1', 'outono1', 'inverno1'); w['seen'] = ['outono', 'inverno']; f.open(w, wait=2600); saw('A primavera chegou!', line(f)); f.c.close()
    code = open(f'{ROOT}/game.js', encoding='utf8').read() + open(f'{ROOT}/index.html', encoding='utf8').read() + ' '.join(x['title'] + ' ' + x['fact'] for x in STOPS) + ' '.join(MEAN.values()); formal = re.findall(r'\b([Vv]ocês?|Deslize|Arraste|Quer |Encontrou|Ganhou|Conseguiu)\b', code)
    miss = [k for k, v in hit.items() if not v]; check('X11', 'Every text in the table "What the game says" appears word for word at its moment, also the six for winter and spring. No text says você', not miss and not formal, f'{len(hit)} texts, missing {miss}, formal {formal[:4]}')
    E = entries(); need = ('page', 'details', 'fact', 'winter', 'spring'); lack = [(q['id'], [k for k in need if not E.get(q['id'], {}).get(k)]) for q in MINE if any(not E.get(q['id'], {}).get(k) for k in need)]; thin = [q['id'] for q in MINE if E.get(q['id'], {}).get('details', '').count(';') + E.get(q['id'], {}).get('details', '').count(',') < 1 or 'http' not in E.get(q['id'], {}).get('page', '') or 'http' not in E.get(q['id'], {}).get('fact', '')]
    pics = {p for p in os.listdir(f'{ROOT}/pictures')}; strange = sorted(pics - {q['picture'].split('/')[1] for q in STOPS}); shots = [os.path.join(d, x)[len(ROOT) + 1:] for d, _, fs in os.walk(ROOT) if '.git/' not in d + '/' for x in fs if x.lower().endswith(('.jpg', '.jpeg', '.png', '.webp', '.heic')) and not d.endswith(('pictures', 'icons'))]
    check('X13', 'Each of the 151 new levels has a complete entry in content/places.txt, and no photo is in the repository', not lack and not thin and not strange and not shots and len(E) >= 151, f'{len(E)} entries, incomplete {lack[:3]}, thin {thin[:5]}, pictures without a level {strange[:4]}, other image files {shots}')

FIT_HOME = """q=>{const r=document.querySelector(q),W=innerWidth,H=innerHeight,o=[];if(r.scrollHeight>r.clientHeight+1||r.scrollWidth>r.clientWidth+1)o.push(q+' scrolls '+r.scrollHeight);if(document.documentElement.scrollHeight>H)o.push('page scrolls');const b=[];
  for(const e of r.querySelectorAll('button,h2,p,small,svg.g,#lb')){const s=getComputedStyle(e),c=e.getBoundingClientRect();if(s.visibility==='hidden'||!c.width||!c.height)continue;const n=e.id||e.className?.baseVal||e.className||e.tagName;if(c.left<-1||c.top<-1||c.right>W+1||c.bottom>H+1)o.push(n+' outside');if(e.tagName==='BUTTON'&&(c.width<44||c.height<44))o.push(n+' '+c.width+'x'+c.height);if(e.tagName!=='svg'&&e.scrollWidth>e.clientWidth+1)o.push(n+' text too wide');if(e.tagName==='BUTTON'||e.parentElement===r)b.push([n,c,e])}
  for(let i=0;i<b.length;i++)for(let j=i+1;j<b.length;j++){const[a,p,e]=b[i],[c,q2,g]=b[j];if(e.contains(g)||g.contains(e))continue;const x=Math.min(p.right,q2.right)-Math.max(p.left,q2.left),y=Math.min(p.bottom,q2.bottom)-Math.max(p.top,q2.top);if(x>2&&y>2)o.push(a+','+c+' overlap '+Math.round(x)+'x'+Math.round(y))}return o}"""
SCREENS = ((375, 667), (390, 844), (393, 852), (430, 932))
FULL8 = lambda: AUTUMN[14 + 3]      # a level with 10 pieces or the longest words comes from here
def ten(): return next(q for q in AUTUMN[14:] if len(pieces(q['sets'][0])) == 10)      # with finished districts before it
def nine(): return max((q for q in AUTUMN if len(pieces(q['sets'][0])) == 9), key=lambda q: sum(len(h) for h in answers(q['sets'][0])))
def tour(f, mode='outono'):
    """Every screen of the game, one after the other: name, and the measurement that fits it."""
    A = mode == 'outono'; q = ten() if A else SUMMER[8]; L = AUTUMN if A else SUMMER; i = L.index(q); base_ = world((SUMMER if A else []) + L[:i], q['id'], stops={x['id']: whole(x) for x in L[:i]}); a = answers(q['sets'][0])
    f.open(base_); yield 'home', '#home'
    map_of(f, 2 if A else 1); yield 'map', FIT; d = L[0]['district']; district(f, d); yield 'district', FIT; f.p.click('#grid button[data-i]'); f.wait(500); yield 'large', None
    f.open(base_); f.p.click('#play'); f.wait(900); yield 'words', FIT
    w = json.loads(json.dumps(base_)); w['stops'][q['id']] = rec(False, found=[[j, plain(x)] for j, x in enumerate(a[:-2])], hints=3, tips=[[len(a) - 1, a[-1], len(a[-1]) - 2]], bonus=['X']); f.open(w); f.p.click('#play'); f.wait(900); yield 'words-half', FIT
    f.js("document.querySelector('#labels .word').click()"); f.wait(400); yield 'meaning', FIT
    f.put(hints=0); f.wait(500); f.p.click('#hint'); f.wait(500); yield 'question', FIT; f.p.click('#no'); f.wait(500)
    w['stops'][q['id']] = rec(False, found=[[j, plain(x)] for j, x in enumerate(a)], placed=[0, 2, 3]); f.open(w); f.p.click('#play'); f.wait(1200); yield 'picture', FIT
    f.open(w := {**w, 'stops': {**w['stops'], q['id']: last_piece(q)}}); f.p.click('#play'); f.wait(800); f.drag(0); f.p.wait_for_function("document.getElementById('app').dataset.phase==='end'", timeout=6000); f.wait(1100); yield 'arrival', FIT
    if A:
        q = nine(); f.open(world(SUMMER + AUTUMN[:AUTUMN.index(q)], q['id'])); f.p.click('#play'); f.wait(900); yield 'words-9', FIT
GRAB = """()=>{const P=s=>{const v=(s.match(/[\\d.]+/g)||[0,0,0,0]).map(Number);return [v[0],v[1],v[2],v.length>3?v[3]:1]},out=[];
  for(const e of document.querySelectorAll('body *')){if(e.closest('script,style'))continue;const svg=e.closest('svg');if(svg&&e.tagName!=='text')continue;const ts=[...e.childNodes].filter(c=>c.nodeType===3&&c.textContent.trim());if(!ts.length)continue;const s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none')continue;let op=1;for(let q=e;q;q=q.parentElement)op*=+getComputedStyle(q).opacity;if(op<.05)continue;
   const top=[...document.querySelectorAll('#loading.open,.ask.open,#map.open,#home.open')].sort((a,b)=>(+getComputedStyle(b).zIndex||0)-(+getComputedStyle(a).zIndex||0))[0];if(top&&!top.contains(e))continue;
   const g=document.createRange();g.selectNodeContents(ts[0]);for(const r of g.getClientRects()){if(r.width<4||r.x<0||r.y<0||r.right>innerWidth||r.bottom>innerHeight)continue;const c=P(svg?s.fill:s.color);out.push([e.id||e.className?.baseVal||e.className||e.tagName,ts[0].textContent.trim().slice(0,22),[r.x,r.y,r.width,r.height],c.slice(0,3),c[3]*op])}}return out}"""
lum = lambda c: sum(k * ((x / 255) / 12.92 if x / 255 <= .03928 else ((x / 255 + .055) / 1.055) ** 2.4) for k, x in zip((.2126, .7152, .0722), c))
def contrast(f, where):
    """Every text against the pixels that are really behind and right around its letters, on a picture of the screen without the text."""
    HIDE = "()=>{const s=document.createElement('style');s.id='__h';s.textContent='*{transition:none!important;animation:none!important}%s';document.head.append(s)}"; GONE = '*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}svg text{fill:transparent!important;stroke:transparent!important}'
    shot = lambda: Image.open(io.BytesIO(f.p.screenshot())).convert('RGB'); T = f.js(GRAB); f.js(HIDE % ''); f.wait(80); with_ = shot(); f.js("document.getElementById('__h').remove()"); f.js(HIDE % GONE); f.wait(80); im = shot(); f.js("document.getElementById('__h').remove()"); out = []; k2 = im.width / f.js('innerWidth')
    for n, t, (x, y, w, h), c, a in T:
        box = (int(x * k2), int(y * k2), int((x + w) * k2), int((y + h) * k2)); z = im.crop(box); ink = ImageChops.difference(with_.crop(box), z).convert('L').point(lambda v: 255 if v > 24 else 0).filter(ImageFilter.MaxFilter(5)); worst = 99
        cs = collections.Counter(p for p, m in zip(z.quantize(24).convert('RGB').get_flattened_data(), ink.get_flattened_data()) if m); tot = sum(cs.values())
        if not tot: out.append((where, n, t, 'cannot be seen')); continue
        for b, k in cs.items():
            if k / tot < .04: continue
            fg = [a * p + (1 - a) * q for p, q in zip(c, b)]; hi, lo = sorted((lum(fg), lum(b)), reverse=True); worst = min(worst, (hi + .05) / (lo + .05))
        if worst < 4.5: out.append((where, n, t, round(worst, 1)))
    return len(T), out

@group('V')
def look(br):
    shots = f'{OUT}/' if OUT else None
    # V3, with the pictures for V1 and V2
    n = 0; faint = []
    for z in ('verao', 'outono'):
        for mode in ('light', 'dark'):
            f = Phone(br, 390, 844); f.p.emulate_media(color_scheme=mode); keep = {}
            for name_, m in tour(f, z):
                f.shot(f'V-{z}-{mode}-{name_}'); k, low = contrast(f, f'{z} {mode} {name_}'); n += k; faint += low; f.wait(700)
            f.js("document.getElementById('copy').classList.add('open')"); f.wait(300); k, low = contrast(f, f'{z} {mode} copy'); n += k; faint += low; f.c.close()
    s = Site(ROOT, .05)
    for mode in ('light', 'dark'):
        c = br.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, device_scale_factor=2, color_scheme=mode); p = visit(c, s.url, 900); f = Phone.__new__(Phone); f.p = p; f.c = c; f.shot(f'V-loading-{mode}'); k, low = contrast(f, f'loading {mode}'); n += k; faint += low; c.close()
    check('V3', 'Every text on every screen has a contrast of at least 4.5 to 1, in both seasons and both modes, also on the darker shapes of the background', n > 400 and not faint, f'{n} texts measured, too faint {faint[:14]}')
    bad = []; small = []; words18 = []; plates = []; count = 0
    for w, h in SCREENS:
        s_ = s; c = br.new_context(viewport={'width': w, 'height': h}, has_touch=True, device_scale_factor=2); p = visit(c, s.url, 700); f = Phone.__new__(Phone); f.p = p; f.c = c; bad += [(w, h, 'loading', x) for x in f.js(FIT_HOME, '#loading')]; f.shot(f'V-fit-{w}-loading'); c.close(); count += 1
        f = Phone(br, w, h)
        for z in ('verao', 'outono'):
            for name_, m in tour(f, z):
                count += 1; got = f.js(FIT_HOME, '#home') if m == '#home' else f.js(FIT) if m else [x for x in f.js(FIT) if 'album scrolls' not in x and ' outside' not in x]; bad += [(w, h, z, name_, x) for x in got]; f.shot(f'V-fit-{w}-{z}-{name_}')
                small += [(w, h, z, name_, *x) for x in f.js("()=>{const top=[...document.querySelectorAll('.ask.open,#map.open,#home.open')].sort((a,b)=>(+getComputedStyle(b).zIndex||0)-(+getComputedStyle(a).zIndex||0))[0]||document.getElementById('app');return [...top.querySelectorAll('button')].filter(e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return s.visibility!=='hidden'&&r.width&&(top.id!=='app'||!e.closest('#map,#home,.ask,#loading'))&&+getComputedStyle(e).opacity>.05}).map(e=>{const r=e.getBoundingClientRect();return [e.id||e.className||e.textContent.slice(0,12),+r.width.toFixed(1),+r.height.toFixed(1)]}).filter(x=>x[1]<44||x[2]<44)}")]
                if name_.startswith('words'):
                    L = f.js("[...document.querySelectorAll('#labels span')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect(),b=e.getBoundingClientRect();return [e.textContent,getComputedStyle(e).fontSize,r.width<=b.width+1&&r.left>=-1&&r.right<=innerWidth+1]})"); words18 += [(w, z, *x) for x in L if x[1] != '18px' or not x[2]]
                    if z == 'outono': plates.append((w, min(x for x in f.js("[...document.querySelectorAll('.let')].map(e=>{const r=e.getBoundingClientRect();return Math.min(r.width,r.height)})"))))
        f.c.close()
    s.close(); check('V4', 'On all four screens nothing scrolls, overlaps or is cut off, on every screen of the game', count > 80 and not bad, f'{count} screens, {len(bad)} problems {bad[:8]}')
    check('V5', 'Every button is at least 44 by 44, and every letter on the 8-letter plate is at least 44 wide', not small and min(x for _, x in plates) >= 44, f'smallest letter {sorted(set((w, round(x, 1)) for w, x in plates))}, too small {small[:6]}')
    check('V6', 'The words under the pieces are 18 pixels high on every screen, and none is cut off', not words18, f'wrong {words18[:6]}')
    # reduced motion
    R = {'reduced_motion': 'reduce'}; got = {}; s = Site(ROOT, .004); c = br.new_context(viewport={'width': 390, 'height': 797}, has_touch=True, **R); p = visit(c, s.url, 300); a = p.evaluate("document.getElementById('loading').classList.contains('open')"); p.wait_for_function(home_, timeout=120000); got['loading'] = a; c.close(); s.close()
    f = Phone(br, 390, 797, **R); left = NEWS[-1]; end_with(f, left, world([q for q in SUMMER if q is not left], left['id'])); f.p.click('#next'); f.wait(4200); f.p.click('#cont'); f.wait(2500); got['season opens'] = line(f) == 'O outono chegou!' and not f.cards()[1]['lock']; f.p.click('#play'); f.wait(700); q = AUTUMN[0]
    three = next(x for x in q['sets'][0]['words'].split() if len(x) == 3); f.put({'tail': 5}); f.swipe(three, 0); came = False
    for _ in range(40): f.wait(100); came = came or f.showing()
    f.wait(3000); got['show'] = came and not f.showing() and f.cur()['hints'] == 3; finish_level(f); got['puzzle'] = f.cur()['done'] and f.phase() == 'end'; f.c.close(); check('V8', "With reduced motion, the loading screen, the opening of a season, the rooster's show and a full puzzle still work", all(got.values()), got)
    f = Phone(br, 390, 797); two = lambda q: f.js("q=>{const e=document.querySelector(q);e.click();e.click()}", q); got = {}
    f.open(world(SUMMER + AUTUMN[:6], AUTUMN[6]['id'])); two('#play'); f.wait(900); got['Continuar'] = f.on() == 'words' and f.st()['cur'] == AUTUMN[6]['id']; two('#hint'); f.wait(700); got['Dica'] = f.cur()['hints'] == 1 and sum(c != '_' for x in f.js("[...document.querySelectorAll('#labels span')].map(e=>e.textContent)") if '\u2009' in x for c in x.split('\u2009')) == 2
    f.put(hints=0); f.wait(500); f.p.click('#hint'); f.wait(600); two('#yes'); f.wait(900); got['Sim'] = f.cur()['set'] == 1 and f.cur()['hints'] == 2 and f.on() == 'words'; f.open(world(SUMMER + AUTUMN[:6], AUTUMN[6]['id'])); two('.season:nth-child(1)'); f.wait(900); got['season card'] = f.on() == 'map' and f.text('#mh') == 'Verão'
    f.open(world(SUMMER + AUTUMN[:6], AUTUMN[6]['id'])); map_of(f, 2); f.wait(500); two('#cont'); f.wait(900); got['Continuar on the map'] = f.on() == 'words' and f.st()['cur'] == AUTUMN[6]['id']; f.c.close(); check('V9', 'A quick double tap on Continuar, Dica, Sim or a season card does its thing once', all(got.values()), got)

@group('E')
def rest(br):
    # E2: offline. A small website that is switched off after everything is stored
    s = Site(ROOT); c = br.new_context(viewport={'width': 390, 'height': 797}, has_touch=True, device_scale_factor=2); p = visit(c, s.url, 300, WATCH + ";window.__osc=0;const f_=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){window.__osc++;return f_.call(this)}"); p.wait_for_function(home_, timeout=120000); p.wait_for_function("document.getElementById('ready').textContent!==''", timeout=60000); s.down = True; c.set_offline(True); done = {}
    for z, q0 in (('verao', SUMMER[0]), ('outono', AUTUMN[0])):
        L = [q for q in STOPS if q['season'] == z and q['district'] == q0['district']]; f = Phone.__new__(Phone); f.p = p; f.c = c; f.cd = c.new_cdp_session(p); f.write(world([] if z == 'verao' else SUMMER, q0['id'])); p.reload(); f.wait(900); f.p.click('#play'); f.wait(700); n = 0
        for q in L:
            if f.st()['cur'] != q['id']: break
            finish_level(f); n += f.cur()['done']; f.p.click('#next'); f.wait(700)
        done[z] = (n, len(L), f.on())
    pics = f.js("Promise.all(STOPS.map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth);i.onerror=()=>r(0);i.src=s.picture})))"); fonts = f.js("document.fonts.ready.then(()=>[...document.fonts].filter(x=>x.status==='loaded').length)"); osc = f.js('window.__osc'); check('E2', 'With the internet off, the game opens, one district of each season can be finished, and all 260 pictures, the fonts and the sounds are there', all(a == b for a, b, _ in done.values()) and pics == [900] * 260 and fonts >= 2 and osc > 50, f'{done}, {pics.count(900)} pictures, {fonts} fonts, {osc} tones'); c.close(); s.close()
    # E3: the large picture is opened from the home screen, with another level open
    f = Phone(br, 390, 797); odd = []
    for z in SEASONS[:2]:
        L = [q for q in STOPS if q['season'] == z['id']]; f.open(world(SUMMER if z['id'] == 'verao' else SUMMER + AUTUMN, stops={q['id']: whole(q) for q in L})); map_of(f, 1 if z['id'] == 'verao' else 2)
        for d in z['route']:
            f.js("d=>window.__e(`openDistrict('${d}')`)", d); f.wait(30)
            for q in [q for q in L if q['district'] == d]:
                f.js("i=>{window.__e('quiet=0');document.querySelector(`#grid [data-i='${i}']`).click()}", STOPS.index(q)); need = answers(q['sets'][0]); r = f.js("()=>{const b=[...document.querySelectorAll('#bw button')],o=[];for(const x of b){x.click();o.push(document.getElementById('bf').innerText.split('\\n'));x.click()}return [b.map(x=>x.textContent),o,document.getElementById('bf').textContent]}")
                if r[0] != need or r[1] != [[w, MEAN[w]] for w in need] or r[2] != q['fact']: odd.append((q['id'], r[0], need))
                f.js("()=>{window.__e('quiet=0');document.getElementById('back').click()}")
    f.c.close(); check('E3', 'Every finished picture of both seasons lists its words, and a tap on one shows its meaning', not odd, f'{len(STOPS) - len(odd)} of {len(STOPS)} pictures {odd[:2]}')
    # E4: the content script stops
    tmp = tempfile.mkdtemp(); T = f'{tmp}/jogo'; shutil.copytree(ROOT, T, ignore=shutil.ignore_patterns('.git', '__pycache__', 'phones')); run = lambda: subprocess.run([sys.executable, 'tools/build.py'], cwd=T, capture_output=True, text=True); fine = run(); msgs = {}
    def broken(name_, path, change):
        b = open(f'{T}/{path}', 'rb').read(); before_ = open(f'{T}/levels.js').read(); change(); r = run(); same = open(f'{T}/levels.js').read() == before_; msgs[name_] = (r.returncode, same, [l for l in r.stdout.splitlines() if l.startswith('PROBLEM')][:1]); open(f'{T}/{path}', 'wb').write(b)
    M = f'{T}/content/meanings.tsv'; w0 = next(w for w in SUMMER[0]['sets'][0]['hints'].split() if any(l.startswith(w + '|') or l.split('|')[0].strip() == w for l in open(M, encoding='utf8')) and MEAN[w] and w in W.DICT and not W.DICT[w][1])
    broken('a missing meaning', 'content/meanings.tsv', lambda: (lambda t: open(M, 'w', encoding='utf8').write(''.join(l for l in t if l.split('|')[0].strip() != w0)))(open(M, encoding='utf8').readlines()))
    P0 = AUTUMN[3]['picture']; broken('a missing picture', P0, lambda: os.remove(f'{T}/{P0}'))
    def hard(): L = json.load(open(f'{T}/content/levels.json', encoding='utf8')); q = next(x for x in L if x['id'] == AUTUMN[20]['id']); q['sets'][0]['letters'] = 'XADREZES'; json.dump(L, open(f'{T}/content/levels.json', 'w', encoding='utf8'), ensure_ascii=False)
    broken('a level that is too hard', 'content/levels.json', hard); again = run(); hard_ = subprocess.run([sys.executable, 'tools/build.py'], cwd=T, capture_output=True, text=True)
    ok4 = fine.returncode == 0 and again.returncode == 0 and all(v[0] == 1 and v[1] and v[2] for v in msgs.values()) and w0 in msgs['a missing meaning'][2][0] and P0 in msgs['a missing picture'][2][0]
    r = subprocess.run([sys.executable, '-c', "import sys;sys.path.insert(0,'tools');import words as W;s='" + AUTUMN[20]['sets'][0]['letters'] + "';print(W.PASS['outono'])"], cwd=T, capture_output=True, text=True); full = subprocess.run([sys.executable, '-c', 'import re,sys;t=open("tools/words.py").read();open("tools/words.py","w").write(t.replace("\'outono\': .90, \'inverno\'","\'outono\': .9999, \'inverno\'"))'], cwd=T); r = run(); strict = [l for l in r.stdout.splitlines() if 'too hard' in l]
    check('E4', 'One command prepares all content. It stops with a clear message for a missing meaning, a missing picture and a level that is too hard', ok4 and r.returncode == 1 and bool(strict), f'{msgs}, with a stricter limit: "{strict[0][:150] if strict else ""}"'); shutil.rmtree(tmp)
