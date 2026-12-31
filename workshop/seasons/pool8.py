import sys,pickle;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
from words import *
from multiprocessing import Pool
F={'outono':6,'inverno':7}
def cand(z,low):
    return [(s,k) for s in F for k,(_,r) in enumerate(TABLE[s])]
def one(p):
    ev=collections.Counter(len(q) for q in everyday(p));out={}
    for s in F:
        for k,(_,r) in enumerate(TABLE[s]):
            if min(ev[n]/c for n,c in r.items() if n<max(r))<1: continue
            q=plays(p,r,F[s],300)
            if q<PASS[s]-.03: continue
            out[s,k]=plays(p,r,F[s],2000)
    return p,out
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p)==8 and DICT[SHOW[p]][0]>=2.6 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)),p)
    print(len(pool),'candidates',flush=True)
    with Pool(2) as po: R=po.map(one,list(pool.values()),16)
    pickle.dump(R,open('/home/claude/work/seasons/pool8.pkl','wb'))
    for s in F:
        for k in range(3): x=[p for p,o in R if o.get((s,k),0)>=PASS[s]];print(s,k,len(x),'no s',sum('s' not in p for p in x))
