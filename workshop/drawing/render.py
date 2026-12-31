"""python3 render.py id id ...   runs scenes/<id>.py, makes the jpg in the game, checks the tiles and fills plain or repeated ones;
contact sheet: /tmp/sheet.jpg. What was added is kept in extra.json; --fresh starts again without it"""
import sys,subprocess,os,json,io
sys.path.insert(0,'/home/claude/drawing')
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
D='/home/claude/drawing/scenes/';G='/home/claude/palavras-de-portugal/pictures/';ids=[a for a in sys.argv[1:] if a[0]!='-'];ok=[]
X='/home/claude/drawing/extra.json';E=json.load(open(X)) if os.path.exists(X) else {}
def tiles(im):
    im=im.convert('RGB').resize((360,360),Image.LANCZOS);t={(y,x):im.crop((x*60,y*60,x*60+60,y*60+60)) for y in range(6) for x in range(6)};s={k:v.resize((12,12),Image.BOX) for k,v in t.items()};bad={};ks=list(s)
    for k,v in t.items():
        q=max(ImageStat.Stat(v).stddev)
        if q<13:bad[k]='plain'
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            d=sum(ImageStat.Stat(ImageChops.difference(s[a],s[b])).mean)/3
            if d<11 and a not in bad and b not in bad:bad[b]=f'like r{a[0]+1}c{a[1]+1} ({d:.0f})'
    return bad
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':900,'height':900})
    for i in ids:
        ex=[] if '--fresh' in sys.argv or i not in E else E[i];err=None
        for turn in range(9):
            r=subprocess.run([sys.executable,'-c',f"exec(open('/home/claude/drawing/kit.py').read())\nexec(open('{D}{i}.py').read())\nsave('{i}')"],capture_output=True,text=True,env={**os.environ,'EXTRA':json.dumps(ex)})
            if r.returncode: err=r.stderr.strip().splitlines()[-4:];break
            g.set_content('<body style="margin:0">'+open(D+i+'.svg').read());j=g.screenshot(type='jpeg',quality=86);bad=tiles(Image.open(io.BytesIO(j)))
            if not bad or '--raw' in sys.argv:break
            d={(a,b):k for a,b,k in ex}
            for t in bad:d[t]=d[t]+1 if t in d else 0
            ex=[[*t,k] for t,k in d.items()]
        if err: print(i,'ERROR',err);continue
        open(G+i+'.jpg','wb').write(j);ok.append(i);E[i]=ex
        print(i,'still',{f'r{k[0]+1}c{k[1]+1}':v for k,v in bad.items()} if bad else 'fine','added',[f'r{a[0]+1}c{a[1]+1}' for a in ex])
    b.close()
json.dump(E,open(X,'w'))
if ok:
    n=len(ok);c=min(3,n);s=600 if n>1 else 900;im=Image.new('RGB',(c*s,-(-n//c)*s))
    for k,i in enumerate(ok):im.paste(Image.open(G+i+'.jpg').resize((s,s),Image.LANCZOS),(k%c*s,k//c*s))
    im.save('/tmp/sheet.jpg',quality=88)
