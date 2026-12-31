import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike/pdp/tools')
from phone import *
import shutil as sh
NEW={'guarda','braganca','aveiro','madeira','acores','coimbra','castelo-branco','viseu','vila-real','leiria','faro'}
star='<g class="nv" transform="translate({x} {y}) scale({k})"><path d="M0-20L5.900-8.100 19-6.200 9.500 3.100 11.800 16.200 0 10-11.800 16.200-9.500 3.100-19-6.200-5.900-8.100Z" fill="#ffcf4d" stroke="#12357f" stroke-width="6" paint-order="stroke" stroke-linejoin="round"/></g>'
with sync_playwright() as pw:
    b=sh.which('google-chrome') or sh.which('chromium');br=pw.chromium.launch(**({'executable_path':b} if b else {}))
    f=Phone(br,390,797);f.p.goto(URL);f.wait(500)
    OLD=['carnaval','queima','nazare','cerejeiras','sao-vicente','flor','imperios','vindima','caretos','estrela','lazarim']
    ids=[q['id'] for q in STOPS];assert all(o in ids for o in OLD),[o for o in OLD if o not in ids]
    w=f.st();w['stops']={q:{'set':0,'done':True,'found':[],'placed':[],'bonus':[],'order':[],'heat':0,'hints':3,'tips':[]} for q in ids if q not in OLD};w['cur']='carnaval';w['here']='aveiro';f.write(w);f.p.reload();f.wait(900)
    f.js("""()=>{window.__e("openMap()");document.getElementById('mh').textContent='Verão';const b=document.getElementById('back');b.textContent='Início';b.style.display='flex'}""");f.wait(600);f.p.screenshot(path='/tmp/spike/nv-map.png')
    f.js("""()=>{window.__e("openDistrict('aveiro')");document.getElementById('back').textContent='Voltar';const w=document.createTreeWalker(document.getElementById('grid'),4);while(w.nextNode())if(w.currentNode.data==='Mealhada')w.currentNode.data='Barra'}""");f.wait(500);f.p.screenshot(path='/tmp/spike/nv-dist.png');print(errors)
from PIL import Image
a,b=[Image.open(f'/tmp/spike/nv-{n}.png').convert('RGB') for n in('map','dist')]
o=Image.new('RGB',(a.width*2+90,a.height+60),'#e9edf5');o.paste(a,(30,30));o.paste(b,(a.width+60,30));o.save('/tmp/spike/novas.png');o.resize((o.width//2,o.height//2)).save('/tmp/spike/novas-s.png')
