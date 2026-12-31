import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike/pdp/tools')
from phone import *
import shutil as sh,re
src=open('/home/claude/palavras-de-portugal/game.js').read()
G=['#d9362b','#f4b41a','#1f5fc4','#1f9a55','#f07a1f']
fl=lambda x,y,c,k=1:f'<g transform="translate({x} {y}) scale({k})"><g fill="{c}" stroke="#12357f" stroke-width="1">'+''.join(f'<circle cx="{a}" cy="{b}" r="6"/>' for a,b in((0,-7),(6.7,-2),(4,6),(-4,6),(-6.7,-2)))+'</g><circle r="4.200" fill="#f4b41a"/></g>'
A={'verao':'<path d="M136 70L163 64" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M99 64h12v14q-10 2-12-8z" fill="#1f5fc4" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="M111 60h30q2 24-13 25q-15 0-17-25z" fill="#1f5fc4" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><path d="M119 67l8 0" stroke="#bcd8ff" stroke-width="4" stroke-linecap="round"/>',
'outono':'<path d="M110 102Q136 118 166 104L170 122Q138 138 114 121Z" fill="#f07a1f"/><path d="M120 122L112 164L134 168L138 126Z" fill="#f07a1f"/><path d="M118 134l19 3M115 148l20 3" stroke="#fff3cf" stroke-width="5"/><path d="M128 111l-2 14M148 112l2 14" stroke="#fff3cf" stroke-width="5"/><path d="M100 60Q88 40 112 30Q140 14 160 26Q176 36 168 62Q134 48 100 60Z" fill="#8a5a34"/><path d="M112 30Q136 34 168 62M132 22Q152 30 168 50" stroke="#6b4224" stroke-width="3" fill="none"/><path d="M98 52Q80 56 76 68Q98 72 128 60Q112 50 98 52Z" fill="#6b4224"/><circle cx="142" cy="21" r="5" fill="#6b4224"/>',
'inverno':'<path d="M104 52Q108 2 150-6Q186-8 192 32Q176 14 166 22Q164 36 162 52Z" fill="#d9362b"/><path d="M150-6Q164 6 166 22" stroke="#a82219" stroke-width="3" fill="none"/><rect x="97" y="42" width="72" height="18" rx="9" fill="#fff" stroke="#c9d6ea" stroke-width="2"/><circle cx="192" cy="36" r="12" fill="#fff" stroke="#c9d6ea" stroke-width="2"/>',
'primavera':'<path d="M100 58Q130 38 162 54" stroke="#1f9a55" stroke-width="7" fill="none" stroke-linecap="round"/>'+fl(104,57,'#fff')+fl(120,49,'#f59ac0',1.1)+fl(138,46,'#fff',1.1)+fl(155,51,'#c79af0')}
def galo(s,n,full):
    g=re.search(r"const galo=\(\)=>`(.*?)`;",src,re.S).group(1)
    hs=lambda x,y,k,c:f'<path transform="translate({x} {y}) scale({k})" d="M0 8C-14-3-9-13-3-11Q0-10 0-6Q0-10 3-11C9-13 14-3 0 8z" fill="{c}"/>'
    g=g.replace("${[140,164,188,212,236].map(x=>`<circle cx=\"${x}\" cy=\"246\" r=\"3.500\" fill=\"#fff\"/>`).join('')}",''.join(f'<circle cx="{x}" cy="246" r="3.5" fill="#fff"/>' for x in(140,164,188,212,236)))
    a=g.index('${Array.from');b=g.index('<g class="bd">')
    fe=''.join(f'<g transform="translate(214 160) rotate({-14+124*i/(n-1):.1f}) scale({min(1.5,(9/n)**.75):.2f} 1.02)"><path d="M-6 0Q-19-70-4-112Q4-122 12-110Q21-70 6 0Z" fill="{G[i%5] if i<full else "#e4dcc6"}" stroke="#8d7f5e" stroke-width="2"/><ellipse cx="4" cy="-95" rx="{6/min(1.5,(9/n)**.75):.2f}" ry="6" fill="#fff"/></g>' for i in range(n))
    g=g[:a]+fe+g[b:]
    g=re.sub(r"\$\{heart\(([\d.]+),([\d.]+),([\d.]+),'(#\w+)'\)\}",lambda m:hs(*m.groups()),g)
    a=g.index('${[[134,104]');g=g[:a]+''.join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{["#fff","#f4b41a","#1f9a55"][i%3]}"/>' for i,(x,y) in enumerate([[134,104],[142,118],[134,130],[146,96],[132,178],[150,188],[172,194],[196,194]]))+A.get(s,'')+'</g></g></svg>'
    return g
P={'verao':('Verão','#ffcf4d','#fbc53a',5),'outono':('Outono','#f5a662','#ef9a52',6),'inverno':('Inverno','#a9cff0','#9bc5ea',7),'primavera':('Primavera','#bfe39a','#b2da89',8)}
bg=lambda c,p:f'background:radial-gradient(circle at 0 0,{p} 30%,#0000 31%) 0 0/64px 64px,radial-gradient(circle at 100% 100%,{p} 30%,#0000 31%) 0 0/64px 64px,{c}'
rows=''.join(f'<div class="r" style="{bg(c,p)}"><div class="b">{galo(s,n,n)}</div><div class="t">{t}<div class="s">{galo(s,n,n//2)}</div></div></div>' for s,(t,c,p,n) in P.items())
H=f'''<link rel=stylesheet href="{{U}}style.css"><style>html,body{{overflow:visible!important;position:static!important;height:auto!important;background:#e9edf5!important}}
#w{{display:flex;gap:24px;padding:24px;width:878px;color:#12357f}}.r svg,.L svg{{overflow:visible;width:100%;height:100%;display:block}}
.r{{height:187px;width:416px;border-radius:24px;display:flex;align-items:center;gap:26px;padding:26px 0 0 28px}}.b{{width:164px;height:146px}}.t{{font-size:28px;font-weight:800;text-align:center;width:150px}}.s{{width:98px;height:88px;margin:14px auto 0}}
.L{{width:390px;height:820px;border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;{bg('#ffcf4d','#fbc53a')}}}
.L .g0{{width:230px;height:205px}}.L h1{{font-size:44px;line-height:1;margin:14px 0 26px}}.bar{{width:300px;height:26px;border-radius:13px;background:#fff7dd;box-shadow:0 0 0 4px #12357f;overflow:hidden}}.bar i{{display:block;width:62%;height:100%;background:#1f9a55}}.L p{{margin:0;font-size:22px;font-weight:700;line-height:1.25}}.L small{{font-size:18px;font-weight:600}}</style>
<div id="w"><div class="L"><div class="g0">{galo('',5,3)}</div><h1 style="position:static">Palavras<br>de Portugal</h1><div class="bar"><i></i></div><p>A preparar o teu jogo</p><small>Só demora da primeira vez.<br>Deixa o jogo aberto.</small></div><div style="display:flex;flex-direction:column;gap:24px">{rows}</div></div>'''
with sync_playwright() as pw:
    b=sh.which('google-chrome') or sh.which('chromium');br=pw.chromium.launch(**({'executable_path':b} if b else {}))
    c=br.new_context(viewport={'width':878,'height':868},device_scale_factor=2);p=c.new_page();open(ROOT+'/galos.html','w').write('<!DOCTYPE html><meta charset=utf-8>'+H.replace('{U}',''));p.goto(URL+'galos.html');p.wait_for_timeout(800);p.screenshot(path='/tmp/spike/galos.png')
