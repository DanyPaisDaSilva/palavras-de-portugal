import sys;sys.path.insert(0,'/tmp/spike/pdp/tools')
from words import *
def pieces(z,name,N):
    r=random.Random(name);want=[n for n,k in z.items() for _ in range(k)]
    for t in range(3000000):
        free={(y,x) for y in range(N) for x in range(N)};out=[];r.shuffle(want)
        for n in want:
            near=lambda c:[q for q in((c[0]+1,c[1]),(c[0]-1,c[1]),(c[0],c[1]+1),(c[0],c[1]-1)) if q in free]
            s=[min(sorted(free),key=lambda c:(len(near(c)),r.random()))]
            while len(s)<n:
                f=[q for c in s for q in near(c) if q not in s]
                if not f:break
                q=r.choice(f);ys=[c[0] for c in s]+[q[0]];xs=[c[1] for c in s]+[q[1]]
                if max(ys)-min(ys)>2 or max(xs)-min(xs)>2:
                    f=[q for q in f if max([c[0] for c in s]+[q[0]])-min([c[0] for c in s]+[q[0]])<=2 and max([c[1] for c in s]+[q[1]])-min([c[1] for c in s]+[q[1]])<=2]
                    if not f:break
                    q=r.choice(f)
                s.append(q)
            if len(s)<n:break
            free-=set(s);out.append(s)
        else:
            if len({tuple(sorted((y-min(c[0] for c in s),x-min(c[1] for c in s)) for y,x in s)) for s in out})==len(out):
                g={c:'ABCDEFGHIJKLMNOP'[i] for i,s in enumerate(sorted(out,key=lambda s:-len(s))) for c in s};print(name,'tries',t);return' '.join(''.join(g[y,x] for x in range(N)) for y in range(N))
out={}
for n,p,z,N in(('s7','namorada',{8:1,6:1,5:3,4:5},7),('s8','decoracao',{9:1,7:1,6:2,5:4,4:4},8)):
    acc=accepted(p);ev=sorted((q for q in everyday(p) if len(q)>3),key=lambda q:-DICT[SHOW[q]][0])
    out[n]={'letters':p.upper(),'grid':pieces(z,p,N),'hints':' '.join(SHOW[q] for q in ev),'words':' '.join(SHOW[q] for q in acc if not singular(q)),'plurals':''}
    print(n,len(acc),len(ev),{a:[SHOW[q] for q in ev if len(q)==a][:8] for a in z})
json.dump(out,open('/tmp/spike/sets.json','w'),ensure_ascii=False)
