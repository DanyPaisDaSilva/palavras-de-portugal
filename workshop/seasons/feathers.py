import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from mix import M,h
from dicas import A
from multiprocessing import Pool
import statistics as S
def run(a):
    p,z,who=a;P=A[who];k=set(everyday(p));ws=[(q,P[len(q)] if q in k else .08*(1 if len(q)<6 else .5)) for q in accepted(p) if not singular(q)];r=random.Random(p+who);R=[]
    for _ in range(250):
        f=[q for q,c in ws if r.random()<c];r.shuffle(f);need=dict(z);b=fe=0
        for q in f:
            if not any(need.values()):break
            if need.get(len(q),0):need[len(q)]-=1
            else:b+=len(q);fe+=len(q)//2
        R.append((b,fe,sum(need.values()),sum(v*(n-3) for n,v in need.items())))
    return R
lv=json.load(open('content/levels.json'))
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p) in(8,9) and DICT[SHOW[p]][0]>=3.0 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)),p)
    with Pool() as po:
        H=po.map(h,list(pool.values()),8);row=lambda l:'1' if l==1 else '2-4' if l<5 else '5-6'
        J={'Verao':[(plain(l['sets'][0]['letters'].lower()),ROWS[row(l['place'])]) for l in lv][::4]}
        for s,ms in(('Outono',('49 a 9p','49 b 9p')),('Inverno',('49 a 9p','49 c 9p','49 f 8p')),('Primavera',('64 d 11p','64 e 10p','64 f 11p'))):
            J[s]=[]
            for m in ms:
                z=M[m];c=[p for p,k,f in H if len(p)==max(z) and all(k[a]>=b for a,b in z.items() if a<max(z))];J[s]+=[(p,z) for p in random.Random(3).sample(c,min(16,len(c)))]
        for i,(s,j) in enumerate(J.items()):
            for who in A:
                R=[x for q in po.map(run,[(p,z,who) for p,z in j]) for x in q];m=lambda f:round(S.mean(f(x) for x in R),1)
                t=9+2*i;print(s,who,'needed',m(lambda x:x[3]),f'| letters {t}: extra',m(lambda x:x[0]//t),f"{100*sum(3+x[0]//t>=x[3] for x in R)//len(R)}%",*[f"| {F} feathers: extra {m(lambda x:x[1]//F)} {100*sum(3+x[1]//F>=x[3] for x in R)//len(R)}%" for F in(4+i,5+i)],flush=True)
