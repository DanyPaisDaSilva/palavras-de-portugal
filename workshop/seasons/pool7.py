import sys,pickle;sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
from words import *
from multiprocessing import Pool
used={''.join(sorted(plain(s['letters'].lower()))) for l in json.load(open('/home/claude/online/palavras-de-portugal/content/levels.json')) for s in l['sets']}
def one(p):
    ev=collections.Counter(len(q) for q in everyday(p));o={}
    for k,(_,r) in enumerate(TABLE['verao']):
        if max(r)!=len(p) or min(ev[n]/c for n,c in r.items() if n<max(r))<1.5: continue
        if plays(p,r,5,300)<.87: continue
        o[k]=plays(p,r,5,2000)
    return p,o
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        k=''.join(sorted(p))
        if len(p) in(6,7) and DICT[SHOW[p]][0]>=2.8 and proper(SHOW[p]) and not singular(p) and k not in used: pool.setdefault(k,p)
    with Pool(2) as po: R=po.map(one,list(pool.values()),16)
    pickle.dump(R,open('/home/claude/work/seasons/pool7.pkl','wb'))
    for k in range(3): x=sorted([p for p,o in R if o.get(k,0)>=.9],key=lambda p:-DICT[SHOW[p]][0]);print(k,len(x),'no s',sum('s' not in p for p in x),' '.join(SHOW[p] for p in x[:260]))
