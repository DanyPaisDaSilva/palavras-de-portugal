import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from feas import C
import statistics as S
from multiprocessing import Pool
# chance to see an everyday word falls with its length; rare words 1 in 12
A={'good':{3:.8,4:.8,5:.7,6:.6,7:.5,8:.4,9:.3},'average':{3:.65,4:.65,5:.5,6:.38,7:.28,8:.2,9:.12}}
def run(a):
    p,z,who=a;P=A[who];k=set(everyday(p));ws=[(q,P[len(q)] if q in k else .08*(1 if len(q)<6 else .5)) for q in accepted(p) if not singular(q)];r=random.Random(p+who);R=[]
    for _ in range(250):
        f=[q for q,c in ws if r.random()<c];r.shuffle(f);need=dict(z);b=b3=0
        for q in f:
            if not any(need.values()):break
            if need.get(len(q),0):need[len(q)]-=1
            else:
                b+=len(q)
                if len(q)==3:b3+=3
        miss=sum(need.values());cost=sum(v*(n-3) for n,v in need.items())
        R.append((b,b3,miss,cost))
    return R
lv=json.load(open('content/levels.json'))
ps8=[plain(w) for w in 'contador diretora perfeito proteína africano parceiro carência melhoria carteira radiação anterior regional agrícola namorada comentar retirada'.split()]
ps8b=[plain(w) for w in 'contador diretora proteína parceiro africano anterior certidão parecido namorada retirada gratidão comentar'.split()]
ps9=[plain(w) for w in 'americano alimentar liderança argentina decoração imperador romântica democrata adicionar interação'.split()]
G=[('Verao',[plain(l['sets'][0]['letters'].lower()) for l in lv if l['place']>1][::5],None,9),('Outono',ps8,C['49 E 10 pieces'],11),('Inverno',ps8b,C['49 B 9 pieces'],13),('Primavera',ps9,C['64 I 9 letters, 12 pieces'],15)]
if __name__=='__main__':
  with Pool() as po:
    for i,(n,ps,z,T) in enumerate(G):
      for who in A:
        jobs=[(p,z or ROWS['5-6'],who) for p in ps];R=[x for r in po.map(run,jobs) for x in r]
        m=lambda f:round(S.mean(f(x) for x in R),1)
        print(n,who,'letters',m(lambda x:x[0]),'of 3-letter words',m(lambda x:x[1]),'missing words',m(lambda x:x[2]),'dicas needed',m(lambda x:x[3]),end=' | ')
        for t in (9+2*i,9+4*i,9+6*i,9+9*i):
            print(t,'earned',m(lambda x:x[0]//t),'enough',f"{100*sum(3+x[0]//t>=x[3] for x in R)//len(R)}%",'left',m(lambda x:max(0,3+x[0]//t-x[3])),end=' ; ')
        print()
