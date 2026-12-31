import pickle,sys
sys.setrecursionlimit(10000)
R=pickle.load(open('/tmp/spike/spec.pkl','rb'));K=lambda p:''.join(sorted(p))
def S(n,t):return {K(p) for p,m,o in R if m==n and o>=t}
def match(slots):   # slots: (name,count,set). one letter set per slot, none twice
    G=[(n,sorted(s)) for n,c,s in slots for _ in range(c)];own={}
    def go(i,seen):
        for k in G[i][1]:
            if k in seen:continue
            seen.add(k)
            if k not in own or go(own[k],seen):own[k]=i;return True
        return False
    miss={}
    for i,(n,_) in enumerate(G):
        if not go(i,set()):miss[n]=miss.get(n,0)+1
    return len(G),miss
o1,o2,o3=S('O1',.9),S('O2',.9),S('O3',.9);i1,i2,i3=S('I1',.85),S('I2',.85),S('I3',.85);p1,p2,p3=S('P1',.8),S('P2',.8),S('P3',.8)
print('8-letter sets',len(o1|o2|o3|i1|i2|i3),'9-letter',len(p1|p2|p3))
A=[('autumn 1',14+18,o1),('autumn 2-4',54,o2),('autumn 5-7',54,o3)]
Ar=[('autumn restart 1',32,o1),('autumn restart 2-4',54,o1|o2),('autumn restart 5-7',54,o1|o2|o3)]
W=[('winter 1',16+18,i1),('winter 2-5',72,i2),('winter 6-8',54,i3)]
P=[('spring 1-2',18+36,p1),('spring 3-6',72,p2),('spring 7-9',54,p3)]
Pr=[('spring restart 1-2',54,p1),('spring restart 3-6',72,p1|p2),('spring restart 7-9',54,p1|p2|p3)]
print('autumn first+restart, winter first:',match(W+A+Ar));print('spring first+restart:',match(P+Pr));print('spring first only',match(P))
