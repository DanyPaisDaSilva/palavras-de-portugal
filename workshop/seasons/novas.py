import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike/pdp/tools')
from phone import *
import shutil as sh
NEW={'guarda','braganca','aveiro','madeira','acores','coimbra','castelo-branco','viseu','vila-real','leiria','faro'}
star='<g class="nv" transform="translate({x} {y}) scale({k})"><path d="M0-20L5.900-8.100 19-6.200 9.500 3.100 11.800 16.200 0 10-11.800 16.200-9.500 3.100-19-6.200-5.900-8.100Z" fill="#ffcf4d" stroke="#12357f" stroke-width="6" paint-order="stroke" stroke-linejoin="round"/></g>'
with sync_playwright() as pw:
    b=sh.which('google-chrome') or sh.which('chromium');br=pw.chromium.launch(**({'executable_path':b} if b else {}))
    f=Phone(br,390,797);f.p.goto(URL);f.wait(500)
    w=f.st();w['stops']={q['id']:{'set':0,'done':True,'found':[],'placed':[],'bonus':[],'order':[],'heat':0,'hints':3,'tips':[]} for q in STOPS};f.write(w);f.p.reload();f.wait(900)
    f.js("""([N,star])=>{window.__e("openMap()");const D=window.__e("MAP").districts,pt=document.getElementById('pt');for(const k of N){const d=D[k];pt.insertAdjacentHTML('beforeend',star.replace('{x}',d.x).replace('{y}',d.y-({'castelo-branco':62,'vila-real':62}[k]||44)).replace('{k}',1.25))}
      document.getElementById('tell').textContent='Tens 11 imagens novas para descobrir';document.getElementById('mh').textContent='Verão';const b=document.getElementById('back');b.textContent='Início';b.style.display='flex'}""",[sorted(NEW),star]);f.wait(500)
    f.p.screenshot(path='/tmp/spike/nv-map.png')
    f.js("""star=>{window.__e("openDistrict('guarda')");document.getElementById('back').textContent='Voltar';const c=document.querySelectorAll('#grid .card')[3];c.innerHTML='<span>'+window.__e('BLANK')+'<em>Nova</em></span>Loriga';c.style.position='relative';
      c.insertAdjacentHTML('beforeend','<svg viewBox="-24 -24 48 48" style="position:absolute;right:-8px;top:-10px;width:46px;height:46px;overflow:visible">'+star.replace('{x}',0).replace('{y}',0).replace('{k}',1)+'</svg>');const e=c.querySelector('em');e.style.cssText='position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-style:normal;background:#d0342c;color:#fff;border-radius:22px;padding:6px 20px;font-weight:800;font-size:22px'}""",star);f.wait(500)
    f.p.screenshot(path='/tmp/spike/nv-dist.png');print(errors)
from PIL import Image
a,b=[Image.open(f'/tmp/spike/nv-{n}.png').convert('RGB') for n in('map','dist')]
o=Image.new('RGB',(a.width*2+90,a.height+60),'#e9edf5');o.paste(a,(30,30));o.paste(b,(a.width+60,30));o.save('/tmp/spike/novas.png');o.resize((o.width//2,o.height//2)).save('/tmp/spike/novas-s.png')
