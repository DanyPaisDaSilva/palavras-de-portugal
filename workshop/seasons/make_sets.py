"""Letters, pieces and hints for all 151 new levels in one run. Writes sets-new.json: id -> two sets."""
import sys,pickle;sys.path.insert(0,'/home/claude/work/seasons');sys.path.insert(0,'/home/claude/palavras-de-portugal/tools')
from words import *
from plan_places import *;from themes import *
key=lambda w:''.join(sorted(plain(w).lower()))
R8={p:o for p,o in pickle.load(open('/home/claude/work/seasons/pool8.pkl','rb'))};R7={p:o for p,o in pickle.load(open('/home/claude/work/seasons/pool7.pkl','rb'))}
K8={key(p):p for p in R8};K7={key(p):p for p in R7}
OLDL=json.load(open('/home/claude/online/palavras-de-portugal/content/levels.json'));gone={x[3] for x in SUMMER_NEW}
used={key(s['letters']) for l in OLDL for s in l['sets']}      # also the letters of the levels that leave: they stay unused
WINTER_KEEP=set()
def names(p): return False
AVOID=set('mortalha vomitar metralha tragédia violenta covardia cobardia falência medíocre corrupta torácica arterial alérgica alérgico mendigar inflação hipoteca catering molecada clonagem peculato carolina lunático luterana implorar contrata genocida golpista bastardo opressão massacre ebulição placenta contusão gastrite latência gástrico próstata parental pecadora pecador erupção derrota racista maconha cancelar negativo hebraico islâmico androide problema disfarce mortal imoral'.split())
def clean(p):      # the word itself is fine as the letters of a level
    w=SHOW[p];return proper(w) and not singular(p) and w not in AVOID
rnd=random.Random(20261230)
def pieces(z,name,N):
    r=random.Random(name);want=[n for n,k in z.items() for _ in range(k)];tries=0
    while True:
        tries+=1;free={(y,x) for y in range(N) for x in range(N)};out=[];r.shuffle(want);want.sort(key=lambda n:-n if r.random()<.75 else r.random())
        for n in want:
            near=lambda c:[q for q in((c[0]+1,c[1]),(c[0]-1,c[1]),(c[0],c[1]+1),(c[0],c[1]-1)) if q in free]
            s=[min(sorted(free),key=lambda c:(len(near(c)),r.random()))]
            while len(s)<n:
                ys,xs=[c[0] for c in s],[c[1] for c in s]
                f=[q for c in s for q in near(c) if q not in s and max(ys+[q[0]])-min(ys+[q[0]])<3 and max(xs+[q[1]])-min(xs+[q[1]])<3]
                if not f:break
                s.append(min(f,key=lambda q:(len([w for w in near(q) if w not in s]),r.random())) if r.random()<.45 else r.choice(f))
            if len(s)<n:break
            free-=set(s);out.append(s)
        else:
            shape=lambda s:tuple(sorted((y-min(c[0] for c in s),x-min(c[1] for c in s)) for y,x in s))
            if len({shape(s) for s in out})==len(out):
                g={c:'ABCDEFGHIJKL'[i] for i,s in enumerate(sorted(out,key=lambda s:-len(s))) for c in s};return ' '.join(''.join(g[y,x] for x in range(N)) for y in range(N)),tries
def hints(p,z):      # the most common words, some more than there are pieces
    ps=sorted((q for q in everyday(p) if decent(SHOW[q])),key=lambda q:-DICT[SHOW[q]][0]);out=[SHOW[p]]
    good=lambda q:not(set(DICT[SHOW[q]][1]) and SHOW[q] not in MEAN and SHOW[q] not in DICT[SHOW[q]][1])
    for n,k in z.items():
        if n==max(z):continue
        a=[SHOW[q] for q in ps if len(q)==n and good(q)][:k+3];a+=[SHOW[q] for q in ps if len(q)==n and SHOW[q] not in a][:max(0,k-len(a))]
        if len(a)<k:return None
        out+=a
    return ' '.join(sorted(out,key=len))
BEFORE=json.load(open('/home/claude/work/seasons/sets-new.json'));out={};low=[]
firsts=[]      # (id, season, row, key, share)
for d,pl,i,r,n,t in SUMMER_NEW: k,_=row_of({'id':'verao'},pl,0);firsts.append((i,'verao',k,key(S[i]),R7[K7[key(S[i])]][k]))
for q in autumn():
    b=q['base'] or q['id'][:-7]; b='trajes' if q['id'].startswith('trajes') else b;k,_=row_of({'id':'outono'},q['place'],list(A).index(q['district']));firsts.append((q['id'],'outono',k,key(T[b]),R8[K8[key(T[b])]]['outono',k]))
taken=used|{f[3] for f in firsts};assert len({f[3] for f in firsts})==len(firsts)==151 and not used&{f[3] for f in firsts}
# winter needs 34, 72 and 54 first sets of its own: keep the ones that only winter's hard rows can use for later
hard={kk for kk,p in K8.items() if R8[p].get(('inverno',2),0)>=.85};mid={kk for kk,p in K8.items() if R8[p].get(('inverno',1),0)>=.85}
def restart(i,s,k,kk,share):
    pool=[];q=key(BEFORE[i][1]['letters']) if i in BEFORE else None;K,R=(K7,R7) if s=='verao' else (K8,R8)
    if q in K and q not in taken and clean(K[q]):      # the letters from the last run stay, when they still pass
        p=K[q]
        for j in range(k,-1,-1):
            if s=='verao' and max(TABLE[s][j][1])!=len(p):continue
            v=R[p].get(j if s=='verao' else (s,j),0);n=sorted(len(w) for w in BEFORE[i][1]['hints'].split())
            z=collections.Counter(BEFORE[i][1]['grid'].replace(' ',''));
            if sorted(z.values())!=sorted(x for x,c in TABLE[s][j][1].items() for _ in range(c)):continue
            if v>=max(.90,share-.01) and hints(p,TABLE[s][j][1]):return None,q,p,j,v
    for j in range(k,-1,-1):
        for q,p in (K7 if s=='verao' else K8).items():
            if q in taken or not clean(p):continue
            v=(R7[p].get(j,0) if s=='verao' else R8[p].get((s,j),0))
            if s=='verao' and max(TABLE[s][j][1])!=len(p):continue
            if v<max(.90,share-.01):continue
            if hints(p,TABLE[s][j][1]) is None:continue
            pool.append(((('s' in p),s!='verao' and (q in hard or q in mid),len(set(q)&set(kk))>5,-j,-DICT[SHOW[p]][0]),q,p,j,v))
        if len(pool)>12 and not all(x[1] in mid or x[1] in hard for x in sorted(pool)[:12]):break
    pool.sort();c=pool[:14];assert c,i;return rnd.choice(c)
for i,s,k,kk,share in firsts:
    p=(K7 if s=='verao' else K8)[kk];w=T.get(i[:-7]) or S.get(i);
    _,q,p2,j,v=restart(i,s,k,kk,share);taken.add(q);N=6 if s=='verao' else 7;two=[]
    for a,jj in((p,k),(p2,j)):
        z=TABLE[s][jj][1];h=hints(a,z);assert h,(i,a);g,tr=pieces(z,a+i,N);two.append({'letters':plain(a).upper(),'grid':g,'hints':h})
    out[i]=two;low.append((share,i,SHOW[p]));low.append((v,i,SHOW[p2]))
json.dump(out,open('/home/claude/work/seasons/sets-new.json','w'),ensure_ascii=False,indent=1)
low.sort();print(len(out),'levels; lowest:',low[:10]);left=[q for q in K8 if q not in taken];print('union',len([q for q in hard|mid if q not in taken]));print('left for winter: hard',len([q for q in hard if q not in taken]),'mid',len([q for q in mid if q not in taken]),'all',len(left))
print('with s, restart',sum('S' in v[1]['letters'] for v in out.values()),'first',sum('S' in v[0]['letters'] for v in out.values()))
