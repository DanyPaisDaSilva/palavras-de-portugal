import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from dicas import run
from multiprocessing import Pool
import statistics as S
M={'49 now-ish 10p':{8:1,6:1,5:3,4:5},'49 a 9p':{8:1,6:3,5:3,4:2},'49 b 9p':{8:1,7:1,6:1,5:4,4:2},'49 c 9p':{8:1,7:1,6:2,5:2,4:3},'49 d 9p':{8:1,6:1,5:7},'49 e 8p':{8:1,7:3,5:4},'49 f 8p':{8:1,7:2,6:2,5:3},
'64 I 12p':{9:1,7:1,6:2,5:4,4:4},'64 b 11p':{9:1,7:1,6:4,5:4,4:1},'64 c 11p':{9:1,6:5,5:5},'64 d 11p':{9:1,7:3,6:2,5:2,4:3},'64 e 10p':{9:1,8:1,7:2,6:3,5:3},'64 f 11p':{9:1,8:1,7:1,6:3,5:2,4:3}}
def h(p):return p,collections.Counter(len(q) for q in everyday(p)),DICT[SHOW[p]][0]
if __name__=='__main__':
    for n,z in M.items(): assert sum(a*b for a,b in z.items())==int(n[:2]),n
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p) in(8,9) and DICT[SHOW[p]][0]>=3.0 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)),p)
    with Pool() as po:
        H=po.map(h,list(pool.values()),8)
        for n,z in M.items():
            c={s:[p for p,k,f in H if len(p)==max(z) and all(k[a]>=s*b for a,b in z.items() if a<max(z))] for s in(1.5,1.0)}
            r=random.Random(1);ps=r.sample(c[1.0],min(24,len(c[1.0])))
            if not ps: print(n,'none');continue
            R=[x for q in po.map(run,[(p,z,'average') for p in ps]) for x in q];m=lambda f:round(S.mean(f(x) for x in R),1);T=(11,13,15,18,22,27)
            print(n,'sets',{k:len(v) for k,v in c.items()},'letters',m(lambda x:x[0]),'missing',m(lambda x:x[2]),'dicas needed',m(lambda x:x[3]),{t:(m(lambda x:3+x[0]//t),f"{100*sum(3+x[0]//t>=x[3] for x in R)//len(R)}%") for t in T},flush=True)
