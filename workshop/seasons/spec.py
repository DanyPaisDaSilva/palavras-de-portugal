import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from mix import h
from dicas import A
from multiprocessing import Pool
import pickle
L={'O1':([8,6,5,5,5,4,4,4,4,4],6),'O2':([8,6]+[5]*7,6),'O3':([8,6,6,6,5,5,5,4,4],6),
'I1':([8,6]+[5]*7,7),'I2':([8,6,6,6,5,5,5,4,4],7),'I3':([8,7,6,6,5,5,4,4,4],7),'I4':([8,7,7,6,6,5,5,5],7),
'P1':([9,7,6,6,5,5,5,5,4,4,4,4],8),'P2':([9]+[6]*5+[5]*5,8),'P3':([9,7,7,7,6,6,5,5,4,4,4],8),'P4':([9,8,7,7,6,6,6,5,5,5],8)}
P=A['average']
def one(a):
    p,n=a;l,F=L[n];z=collections.Counter(l);k=set(everyday(p));ws=[(q,P[len(q)] if q in k else .08*(1 if len(q)<6 else .5)) for q in accepted(p) if not singular(q)];r=random.Random(p);ok=0
    for _ in range(300):
        f=[q for q,c in ws if r.random()<c];r.shuffle(f);need=dict(z);fe=0
        for q in f:
            if not any(need.values()):break
            if need.get(len(q),0):need[len(q)]-=1
            else:fe+=len(q)//2
        ok+=2+fe//F>=sum(v*(n_-3) for n_,v in need.items())
    return p,n,ok/300
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p) in(8,9) and DICT[SHOW[p]][0]>=3.0 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)),p)
    with Pool() as po:
        H=po.map(h,list(pool.values()),8);J=[]
        for n,(l,F) in L.items():
            z=collections.Counter(l);assert sum(l)in(49,64)
            J+=[(p,n) for p,k,f in H if len(p)==l[0] and all(k[a]>=b for a,b in z.items() if a<l[0])]
        R=po.map(one,J,8)
    pickle.dump(R,open('/tmp/spike/spec.pkl','wb'))
    for n in L:
        x=[o for _,m,o in R if m==n];print(n,L[n][0],len(x),'sets; solvable without starting again in >=',{t:sum(o>=t/100 for o in x) for t in(95,90,85,80,75,70)},flush=True)
