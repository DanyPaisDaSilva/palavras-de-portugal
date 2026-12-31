import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike/pdp/tools')
from phone import *
import shutil as sh
from PIL import Image,ImageDraw,ImageFont
OLD=['carnaval','queima','nazare','cerejeiras','sao-vicente','flor','imperios','vindima','caretos','estrela','lazarim']
D=['coimbra','leiria','castelo-branco','faro','madeira','acores','vila-real','braganca','guarda','viseu']
badge='<circle r="17" fill="#d0342c" stroke="#fff" stroke-width="4"/><text y="8.500" text-anchor="middle" style="font:800 25px \'Baloo 2\';fill:#fff;stroke:none">1</text>'
gift='<g stroke="#12357f" stroke-width="3.500" stroke-linejoin="round"><rect x="-17" y="-6" width="34" height="24" rx="3" fill="#d0342c"/><rect x="-21" y="-14" width="42" height="12" rx="3" fill="#e8574d"/><rect x="-5" y="-14" width="10" height="32" fill="#ffcf4d"/><path d="M0-14C-6-30-22-28-17-18Q-13-13 0-14C6-30 22-28 17-18Q13-13 0-14Z" fill="#ffcf4d"/></g>'
tile='<g stroke-linejoin="round"><rect x="-19" y="-19" width="38" height="38" rx="6" fill="#fff" stroke="#12357f" stroke-width="4"/><path d="M-17-17h9a9 9 0 0 1-9 9zM17-17v9a9 9 0 0 1-9-9zM17 17h-9a9 9 0 0 1 9-9zM-17 17v-9a9 9 0 0 1 9 9z" fill="#9dbdf2"/><text y="10" text-anchor="middle" style="font:800 29px \'Baloo 2\';fill:#d0342c;stroke:none">!</text></g>'
MK=tile
with sync_playwright() as pw:
    b=sh.which('google-chrome') or sh.which('chromium');br=pw.chromium.launch(**({'executable_path':b} if b else {}))
    f=Phone(br,390,797);f.p.goto(URL);f.wait(500);ids=[q['id'] for q in STOPS]
    w=f.st();w['stops']={q:{'set':0,'done':True,'found':[],'placed':[],'bonus':[],'order':[],'heat':0,'hints':3,'tips':[]} for q in ids if q not in OLD};w['cur']='carnaval';w['here']='aveiro';f.write(w);f.p.reload();f.wait(900)
    f.js("""([D,m,k])=>{window.__e("openMap()");document.getElementById('mh').textContent='Verão';const b=document.getElementById('back');b.textContent='Início';b.style.display='flex';document.getElementById('tell').textContent='Tens 11 imagens novas para descobrir';
      const A=window.__e("MAP").districts,pt=document.getElementById('pt'),fl=pt.querySelector('.flag'),at={'coimbra':[-60,-4],'leiria':[-52,-4],'castelo-branco':[0,-60],'faro':[0,-42],'madeira':[0,-44],'acores':[0,-46],'vila-real':[0,-62],'braganca':[0,-44],'guarda':[0,-42],'viseu':[0,-42]};
      for(const d of D){const g=document.createElementNS('http://www.w3.org/2000/svg','g');g.setAttribute('transform',`translate(${A[d].x+at[d][0]} ${A[d].y+at[d][1]}) scale(${k})`);g.innerHTML=m;pt.insertBefore(g,fl)}}""",[D,MK,1.2]);f.wait(500);f.p.screenshot(path='/tmp/spike/ch-map.png')
    f.js("""m=>{window.__e("openDistrict('guarda')");document.getElementById('back').textContent='Voltar';const c=document.querySelectorAll('#grid .card')[3];c.className='card';c.innerHTML='<span>'+window.__e('BLANK')+'<svg viewBox="-24 -24 48 48" style="position:absolute;left:28%;top:28%;width:44%;height:44%;overflow:visible">'+m+'</svg></span>Loriga';c.querySelector('span').style.position='relative'}""",MK);f.wait(500);f.p.screenshot(path='/tmp/spike/ch-dist.png')
