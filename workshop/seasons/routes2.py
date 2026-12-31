import json,subprocess,re
M=json.loads(subprocess.check_output(['node','-e',"const s=require('fs').readFileSync('/home/claude/palavras-de-portugal/map.js','utf8');console.log(JSON.stringify(new Function(s+';return MAP')()))"]))
D=M['districts'];V={}
for k,v in D.items():V[k]={tuple(map(float,m)) for m in re.findall(r'(-?\d+\.?\d*) (-?\d+\.?\d*)',re.sub(r'([A-Za-z])',r' \1 ',v['d']))}
near=lambda a,b:any(abs(x-u)+abs(y-w)<=3 for x,y in V[a] for u,w in V[b])
sea={'faro-madeira','madeira-acores','acores-viana','acores-lisboa'}
R={'autumn':'vila-real braganca guarda viseu coimbra leiria lisboa santarem castelo-branco portalegre evora setubal beja faro madeira acores viana braga porto aveiro',
'winter':'guarda castelo-branco portalegre evora beja faro madeira acores lisboa setubal santarem leiria coimbra viseu braganca vila-real braga viana porto aveiro',
'spring':'castelo-branco portalegre santarem leiria lisboa setubal evora beja faro madeira acores viana braga porto vila-real braganca guarda viseu coimbra aveiro'}
for n,r in R.items():
    r=r.split();assert sorted(r)==sorted(D),set(D)^set(r)
    print(n,'not neighbours:',[f'{a}-{b}' for a,b in zip(r,r[1:]) if not near(a,b)])
