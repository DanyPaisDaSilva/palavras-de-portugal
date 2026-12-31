import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from feas import C
from multiprocessing import Pool
def one(p):
    ev=everyday(p);h=collections.Counter(len(q) for q in ev);o={}
    for n,z in C.items():
        if len(p)!=max(z):continue
        sp=min(h[a]/k for a,k in z.items() if a<max(z))
        if sp>=1.25 and trial(p,z,200)[1]<=.05:o[n]=sp
    return SHOW[p],o,DICT[SHOW[p]][0]
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p) in(7,8,9) and DICT[SHOW[p]][0]>=2.8 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)),p)
    with Pool() as po:R=po.map(one,list(pool.values()),8)
    print(collections.Counter(len(w) for w,_,_ in R))
    for n in C:
        print(n,{(f,s):sum(1 for w,o,z in R if n in o and o[n]>=s and z>=f) for f in(3.3,3.0,2.8) for s in(1.5,1.25)})
