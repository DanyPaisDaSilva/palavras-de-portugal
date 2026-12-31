import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from feas import C
import statistics as S
def sim(p,z,times=300):
    k=set(everyday(p));ws=[(q,.75 if q in k else .1) for q in accepted(p) if not singular(q)];r=random.Random(p);L=[];M=[]
    for _ in range(times):
        f=[q for q,c in ws if r.random()<c];r.shuffle(f);need=dict(z);b=0
        for q in f:
            if not any(need.values()):break
            if need.get(len(q),0):need[len(q)]-=1
            else:b+=len(q)
        L.append(b);M.append(sum(need.values()))
    return S.mean(L),S.mean(M)
def rep(n,ps,z):
    x=[sim(p,z) for p in ps];print(n,len(ps),'bonus letters per level',round(S.mean(a for a,_ in x),1),'pieces left for hints',round(S.mean(b for _,b in x),2))
lv=[l for l in json.load(open('content/levels.json'))]
for r,pl in(('2-4',(2,3,4)),('5-6',(5,6))):rep('now '+r,[plain(l['sets'][0]['letters'].lower()) for l in lv if l['place'] in pl][:40],ROWS[r])
s8='contador diretora perfeito proteina africano parceiro carencia melhoria carteira radiacao anterior regional agricola namorada comentar retirada'.split()
s9='americano alimentar lideranca argentina decoracao imperador romantica democrata adicionar interacao'.split()
rep('49 8 letters 10p',s8,C['49 E 10 pieces']);rep('64 9 letters 12p',s9,C['64 I 9 letters, 12 pieces'])
rep('49 8 letters 9p','contador diretora proteina parceiro africano anterior certidao parecido namorada retirada gratidao comentar'.split(),C['49 B 9 pieces'])
