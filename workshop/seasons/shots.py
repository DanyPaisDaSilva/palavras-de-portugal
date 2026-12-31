import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/spike/pdp/tools')
from phone import *
import base64
Phone.g=lambda s,e,a=None:s.p.evaluate('([e,a])=>{const v=window.__e(e,a);return v&&v.then?null:v===undefined?null:v}',[e,a])
with sync_playwright() as pw:
    import shutil as sh
    br=pw.chromium.launch(executable_path=sh.which('google-chrome') or sh.which('chromium')) if (sh.which('google-chrome') or sh.which('chromium')) else pw.chromium.launch()
    c=br.new_context(viewport={'width':900,'height':900});p=c.new_page();p.set_content('<body style="margin:0">'+open('/tmp/spike/lousa-outono.svg').read());p.wait_for_timeout(400);p.screenshot(path=ROOT+'/pictures/lousa-outono.jpg',type='jpeg',quality=88)
    for w,h in((390,797),(375,647)):
        for n in(6,7,8):
            f=Phone(br,w,h);f.p.goto(URL+f'?n={n}' if n>6 else URL);f.wait(700);f.off()
            f.g("stopDemo();W.seenW=W.seenP=true;idle=Date.now()+1e7;say('','',0)")
            S=f.set() if n==6 else json.load(open('/tmp/spike/sets.json'))[f's{n}']
            need=[len(x) for x in f.g("pcs.map(p=>p.cells)")];hs=[x for x in S['hints'].split()];use=[]
            for z in need:
                q=next(x for x in hs if len(x)==z and x not in use);use.append(q)
            f.g("""([ws,k])=>{pcs.forEach((p,i)=>{if(i<k){const w=plain(ws[i]);p.word=w;S.found.push([p.i,w]);p.u.forEach((u,j)=>{u.classList.add('got');u.firstChild.textContent=w[j]})}});
              const L=pcs.at(-1);S.tips.push([L.i,ws.at(-1),2]);pcs.forEach(label);help();save()}""",[use,len(need)-3]);f.wait(300)
            f.g("stopDemo()");m=f.g("({t:G.t,b:G.b,z:G.z,lab:Math.max(...pcs.map(p=>{const r=document.createRange();r.selectNodeContents(p.l);return r.getBoundingClientRect().width})),cw:pcs[0].l.offsetWidth,let:parseFloat(getComputedStyle(lets[0]).fontSize),d:lets[0].offsetWidth})");print(w,h,n,len(need),m)
            f.p.screenshot(path=f'/tmp/spike/{w}-{n}-words.png')
            f.g("""ws=>{pcs.forEach((p,i)=>{p.word=plain(ws[i]);if(!S.found.some(q=>q[0]===p.i))S.found.push([p.i,p.word])});phase='pic';app.dataset.phase='pic';layout();pcs.forEach(p=>p.e.classList.add('img'));W.seenP=true}""",use);f.wait(700)
            f.g("[pcs.length-1,pcs.length-3,1].forEach(i=>place(pcs[i]))");f.wait(1800);f.g("say('','',0)");f.wait(200)
            print('  tray',f.g("G.t"),'board tile',f.g("G.b"));f.p.screenshot(path=f'/tmp/spike/{w}-{n}-pic.png');f.c.close()
    print(errors)
