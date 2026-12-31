import sys;sys.path.insert(0,'/tmp/spike/pdp/tools')
from words import *
from multiprocessing import Pool
C={'49 A 8 pieces':{8:1,7:2,6:2,5:3},'49 B 9 pieces':{8:1,6:3,5:3,4:2},'49 E 10 pieces':{8:1,6:1,5:3,4:5},'49 F 7 letters, 9 pieces':{7:1,6:3,5:4,4:1},'49 G 7 letters, 10 pieces':{7:1,6:2,5:2,4:5},
'36 H 8 letters, 7 pieces':{8:1,6:1,5:2,4:3},
'64 I 9 letters, 12 pieces':{9:1,7:1,6:2,5:4,4:4},'64 J 9 letters, 13 pieces':{9:1,6:2,5:3,4:7},'64 K 8 letters, 13':{8:1,6:3,5:2,4:7},'64 L 9 letters, 11':{9:1,7:2,6:2,5:5,4:1}}
def full(z):return sum(n*k for n,k in z.items())
for n,z in C.items(): assert full(z)==int(n[:2]),(n,full(z))
def one(p):
    h=collections.Counter(len(q) for q in everyday(p));o=[]
    for n,z in C.items():
        if len(p)!=max(z): continue
        sp=min(h[a]/k for a,k in z.items() if a<max(z))
        if sp<1.5: continue
        o.append((n,)+trial(p,z,400))
    return p,o
if __name__=='__main__':
    pool={}
    for p in sorted(SHOW,key=lambda p:-DICT[SHOW[p]][0]):
        if len(p) in(7,8,9) and DICT[SHOW[p]][0]>=3.3 and proper(SHOW[p]) and 's' not in p: pool.setdefault(''.join(sorted(p)),p)
    ps=list(pool.values());print(collections.Counter(map(len,ps)))
    with Pool() as po: R=po.map(one,ps,8)
    for n in C:
        x=[(e,s,p) for p,o in R for a,e,s in o if a==n]; g=sorted(q for q in x if q[1]<=.05)
        print(n,'enough words',len(x),'not stuck',len(g),[SHOW[q[2]] for q in g[:14]])
