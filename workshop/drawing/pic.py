"""python3 pic.py id id ...     draws scenes/<id>.py, checks every tile as the game does, fills plain or repeated ones, writes pictures/<id>.webp
   autumn pictures (…-outono) use autumn.py and 7 x 7 tiles, new summer pictures only kit.py and 6 x 6.
   Sheet of everything drawn: /tmp/pics/sheet-<first id>.png; one picture large: /tmp/pics/<id>.png.   --fresh: start again without fillers   --raw: no fillers at all"""
import sys,subprocess,os,json,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
D='/home/claude/drawing/scenes/';G='/home/claude/palavras-de-portugal/pictures/';T='/tmp/pics/';os.makedirs(T,exist_ok=True)
ids=[a for a in sys.argv[1:] if a[0]!='-'];ok=[]
SETS=json.load(open('/home/claude/work/seasons/sets-new.json'))
def tiles(im,N,grids=()):
    z=60;im=im.convert('RGB').resize((N*z,N*z),Image.LANCZOS);t={(y,x):im.crop((x*z,y*z,x*z+z,y*z+z)) for y in range(N) for x in range(N)};s={k:v.resize((12,12),Image.BOX) for k,v in t.items()};bad={};ks=list(s)
    grey={k:ImageStat.Stat(v.convert('L')).stddev[0] for k,v in t.items()}
    for k,v in t.items():
        if max(ImageStat.Stat(v).stddev)<13 or grey[k]<9:bad[k]='plain'
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            d=sum(ImageStat.Stat(ImageChops.difference(s[a],s[b])).mean)/3
            if d<11.5 and a not in bad and b not in bad:bad[b]=f'like r{a[0]+1}c{a[1]+1} ({d:.0f})'
    for g in grids:
        by={}
        for y,r in enumerate(g.split()):
            for x,k in enumerate(r):by.setdefault(k,[]).append((y,x))
        for k,c in by.items():
            if max(grey[q] for q in c)<13:bad[c[0]]='piece too grey'
    return bad
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':900,'height':900})
    for i in ids:
        fall=i.endswith('-outono');N=7 if fall else 6;X=f'{D}{i}.extra.json';ex=json.load(open(X)) if os.path.exists(X) and '--fresh' not in sys.argv else [];err=None;grids=[s['grid'] for s in SETS[i]] if i in SETS else []
        for turn in range(11):
            pre="exec(open('/home/claude/drawing/kit.py').read())\n"+("exec(open('/home/claude/drawing/autumn.py').read())\n" if fall else '')
            r=subprocess.run([sys.executable,'-c',f"{pre}exec(compile(open('{D}{i}.py').read(),'{i}.py','exec'))\n"+(f"finish_autumn('{i}')" if fall else f"save('{i}')")],capture_output=True,text=True,env={**os.environ,'EXTRA':json.dumps(ex)})
            if r.returncode:err='\n'.join(r.stderr.strip().splitlines()[-6:]);break
            g.set_content('<body style="margin:0">'+open(D+i+'.svg').read());im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');bad=tiles(im,N,grids)
            if not bad or '--raw' in sys.argv:break
            d={(a,b):k for a,b,k in ex}
            for t in bad:d[t]=d[t]+1 if t in d else 0
            ex=[[*t,k] for t,k in d.items()]
        if err:print(i,'ERROR',err);continue
        im.save(T+i+'.png');im.save(G+i+'.webp',quality=82,method=6);json.dump(ex,open(X,'w'));ok.append(i)
        print(i,'STILL '+str({f'r{k[0]+1}c{k[1]+1}':v for k,v in bad.items()}) if bad else 'fine',f'{os.path.getsize(G+i+".webp")//1024} KB','fillers',[f'r{a[0]+1}c{a[1]+1}' for a in ex])
    b.close()
if ok:
    n=len(ok);c=min(3,n);s=600 if n>1 else 900;im=Image.new('RGB',(c*s,-(-n//c)*s),'white')
    for k,i in enumerate(ok):im.paste(Image.open(T+i+'.png').resize((s,s),Image.LANCZOS),(k%c*s,k//c*s))
    im.save(f'/tmp/pics/sheet-{ok[0]}.png')
