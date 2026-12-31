import random,sys
N=6
def grow(free,start,k):
    s=[start]
    while len(s)<k:
        fr=[(r+a,c+b) for r,c in s for a,b in((1,0),(-1,0),(0,1),(0,-1)) if (r+a,c+b) in free and (r+a,c+b) not in s]
        if not fr:return None
        s.append(random.choice(fr))
    return s
def go(sizes,seed,need):
    random.seed(seed)
    while 1:
        free={(r,c) for r in range(N) for c in range(N)};ps=[];sz=sizes[:];random.shuffle(sz)
        for k in sz:
            st=min(free,key=lambda x:(sum((x[0]+a,x[1]+b) in free for a,b in((1,0),(-1,0),(0,1),(0,-1))),random.random()))
            s=grow(free,st,k)
            if not s:break
            a=min(r for r,c in s);b=min(c for r,c in s)
            if max(r for r,c in s)-a>2 or max(c for r,c in s)-b>2:break
            free-=set(s);ps.append(((a,b),tuple(sorted((r-a,c-b) for r,c in s))))
        else:
            if len({p[1] for p in ps})>=need:return ps
for nm,sz,sd,need in(('A 6 5 5 4x5',[6,5,5,4,4,4,4,4],21,8),('B 7 5 4x6',[7,5]+[4]*6,22,8),('C 7 5x5 4',[7]+[5]*5+[4],23,7),('D 6 5 5 4x5',[6,5,5,4,4,4,4,4],31,8)):
    ps=go(sz,sd,need);g=[['']*N for _ in range(N)]
    for i,(o,c) in enumerate(sorted(ps,key=lambda p:-len(p[1]))):
        for r,q in c:g[o[0]+r][o[1]+q]='ABCDEFGH'[i]
    print(nm);print('\n'.join(' '.join(r) for r in g))
