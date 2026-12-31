import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from mix import M,h
from multiprocessing import Pool
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p) in(8,9) and DICT[SHOW[p]][0]>=3.0 and proper(SHOW[p]) and not singular(p): pool.setdefault(''.join(sorted(p)),p)
    with Pool() as po:H=po.map(h,list(pool.values()),8)
    f=lambda z,n:{p for p,k,_ in H if len(p)==n and all(k[a]>=b for a,b in z.items() if a<n)}
    e=set().union(*(f(M[m],8) for m in('49 a 9p','49 b 9p','49 c 9p','49 f 8p','49 e 8p')));n=set().union(*(f(M[m],9) for m in('64 b 11p','64 c 11p','64 d 11p','64 e 10p','64 f 11p')))
    print('8 letters, any harder mix',len(e),'9 letters, any mix',len(n))
