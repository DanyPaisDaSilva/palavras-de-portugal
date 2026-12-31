import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike/pdp/tools')
from phone import *
import shutil as sh
import re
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

ROOST=galo('verao',5,5)
tile='<g stroke-linejoin="round"><rect x="-19" y="-19" width="38" height="38" rx="6" fill="#fff" stroke="#12357f" stroke-width="4"/><path d="M-17-17h9a9 9 0 0 1-9 9zM17-17v9a9 9 0 0 1-9-9zM17 17h-9a9 9 0 0 1 9-9zM-17 17v-9a9 9 0 0 1 9 9z" fill="#9dbdf2"/><text y="10" text-anchor="middle" style="font:800 29px \'Baloo 2\';fill:#d0342c;stroke:none">!</text></g>'
H='''<style>
#hs{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding:20px 16px 22px;gap:12px;z-index:50}
#hs{background:radial-gradient(circle at 0 0,var(--pat) 30%,#0000 31%) 0 0/64px 64px,radial-gradient(circle at 100% 100%,var(--pat) 30%,#0000 31%) 0 0/64px 64px,var(--bg)}#hs .off{display:none}
#hs h1{position:static;font-size:42px;line-height:.98;text-align:center}
#hs .g0{width:150px;height:134px;margin-top:6px}#hs .g0 svg{width:100%;height:100%;overflow:visible}
#hs .go{width:100%;max-width:340px;margin:0;min-height:76px;font-size:27px;line-height:1.05;border-radius:38px}#hs .go small{display:block;font-size:18px;font-weight:600}
#hs .cs{display:grid;grid-template-columns:1fr 1fr;gap:14px;width:100%;flex:1;margin-top:6px}
#hs .c{border-radius:22px;background:#fff;color:#12357f;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 5px 0 #0000002b;font-weight:800;font-size:24px;line-height:1.1;text-align:center}
#hs .c>div{flex:1;background-size:cover;background-position:center;display:flex;align-items:center;justify-content:center}
#hs .c p{margin:0;padding:8px 4px 9px}#hs .c small{display:block;font-size:17px;font-weight:600}
#hs .c.now{box-shadow:0 0 0 5px #d0342c,0 8px 0 4px #0000002b}#hs .c.shut{background:#fff7dd}#hs .c.shut p{opacity:.85}
#hs .c svg{width:78px;height:78px}
#hs .c.shut>div{position:relative}#hs .c.shut>div>svg{opacity:.28;width:110px;height:110px}#hs .cs{grid-auto-rows:1fr}#hs .lk{z-index:1;position:absolute;inset:0;display:flex;align-items:center;justify-content:center}#hs .lk svg{width:66px;height:72px}
</style><button class="top" style="position:absolute;top:8px;right:8px;width:48px;padding:0;z-index:60">SOUND</button>
<div class="g0">GALO</div><h1>Palavras<br>de Portugal</h1>
<button class="go">Continuar<small>Verão, Barra</small></button>
<div class="cs">
<div class="c now" style="overflow:visible;position:relative"><svg viewBox="-24 -24 48 48" style="position:absolute;right:-12px;top:-14px;width:50px;height:50px;z-index:5">MARK</svg><div style="border-radius:22px 22px 0 0;background-image:url(pictures/figueira.jpg)"></div><p>Verão<small>109 de 120</small></p></div>
<div class="c shut"><div style="background:#f5c08e"><i class="lk"><svg viewBox="0 0 60 66"><path d="M16 30V20a14 14 0 0 1 28 0v10" fill="none" stroke="#12357f" stroke-width="7" stroke-linecap="round"/><rect x="7" y="29" width="46" height="34" rx="9" fill="#f4b41a" stroke="#12357f" stroke-width="4"/><circle cx="30" cy="43" r="5" fill="#12357f"/><path d="M30 45v9" stroke="#12357f" stroke-width="5" stroke-linecap="round"/></svg></i><svg viewBox="0 0 80 80" fill="#fff" stroke="#12357f" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><path d="M40 72V40M40 60C16 60 12 38 16 16C38 18 46 34 40 60ZM40 52C58 54 68 42 68 26C50 26 40 36 40 52Z"/></svg></div><p>Outono<small>Depois do verão</small></p></div>
<div class="c shut"><div style="background:#bcd3ea"><i class="lk"><svg viewBox="0 0 60 66"><path d="M16 30V20a14 14 0 0 1 28 0v10" fill="none" stroke="#12357f" stroke-width="7" stroke-linecap="round"/><rect x="7" y="29" width="46" height="34" rx="9" fill="#f4b41a" stroke="#12357f" stroke-width="4"/><circle cx="30" cy="43" r="5" fill="#12357f"/><path d="M30 45v9" stroke="#12357f" stroke-width="5" stroke-linecap="round"/></svg></i><svg viewBox="0 0 80 80" fill="none" stroke="#12357f" stroke-width="5" stroke-linecap="round"><path d="M12 44a28 28 0 0 1 56 0z" fill="#fff"/><path d="M40 16v-6M40 44v20a7 7 0 0 1-14 0"/></svg></div><p>Inverno<small>Em breve</small></p></div>
<div class="c shut"><div style="background:#cfe6b8"><i class="lk"><svg viewBox="0 0 60 66"><path d="M16 30V20a14 14 0 0 1 28 0v10" fill="none" stroke="#12357f" stroke-width="7" stroke-linecap="round"/><rect x="7" y="29" width="46" height="34" rx="9" fill="#f4b41a" stroke="#12357f" stroke-width="4"/><circle cx="30" cy="43" r="5" fill="#12357f"/><path d="M30 45v9" stroke="#12357f" stroke-width="5" stroke-linecap="round"/></svg></i><svg viewBox="0 0 80 80" stroke="#12357f" stroke-width="4"><g fill="#fff"><circle cx="40" cy="22" r="13"/><circle cx="57" cy="35" r="13"/><circle cx="51" cy="55" r="13"/><circle cx="29" cy="55" r="13"/><circle cx="23" cy="35" r="13"/></g><circle cx="40" cy="41" r="10" fill="#f4b41a"/></svg></div><p>Primavera<small>Em breve</small></p></div>
</div><p style="margin:0;font-size:20px;font-weight:700">O verão tem 11 imagens novas!</p>'''
with sync_playwright() as pw:
    b=sh.which('google-chrome') or sh.which('chromium');br=pw.chromium.launch(**({'executable_path':b} if b else {}))
    f=Phone(br,390,797);f.p.goto(URL);f.wait(700);f.off()
    f.js("""h=>{const s=document.getElementById('bSound').innerHTML,d=document.createElement('div');d.id='hs';const F=['#d9362b','#f4b41a','#1f5fc4','#1f9a55','#f07a1f'];d.innerHTML=h.replace('SOUND',s);[...document.getElementById('app').children].forEach(c=>c.style.display='none');document.getElementById('app').append(d);0}""",H.replace("GALO",ROOST).replace("MARK",tile))
    f.wait(900);f.p.screenshot(path='/tmp/spike/ch-home.png')
from PIL import Image
ims=[Image.open(f'/tmp/spike/ch-{n}.png').convert('RGB') for n in('home','map','dist')];W,Hh=ims[0].size
o=Image.new('RGB',(W*3+120,Hh+60),'#e9edf5')
for i,m in enumerate(ims):o.paste(m,(30+i*(W+30),30))
o.save('/tmp/spike/changed.png');o.resize((o.width//2,o.height//2)).save('/tmp/spike/changed-s.png')
