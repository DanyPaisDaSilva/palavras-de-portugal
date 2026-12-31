import sys;sys.path.insert(0,'/tmp/spike/pdp/tools');sys.path.insert(0,'/tmp/spike')
from words import *
from dicas import A
from multiprocessing import Pool
P=A['average'];OLD='carnaval queima nazare cerejeiras sao-vicente flor imperios vindima caretos estrela lazarim'.split()
ROW={1:[6,5,5,4,4,4,4,4],2:[7,5,4,4,4,4,4,4],3:[7,5,4,4,4,4,4,4],4:[7,5,4,4,4,4,4,4],5:[7,5,5,5,5,5,4],6:[7,5,5,5,5,5,4]}
def one(a):
    p,l=a;z=collections.Counter(l);k=set(everyday(p));ws=[(q,P[len(q)] if q in k else .08*(1 if len(q)<6 else .5)) for q in accepted(p) if not singular(q)];r=random.Random(p);ok=0
    for _ in range(1500):
        f=[q for q,c in ws if r.random()<c];r.shuffle(f);need=dict(z);fe=0
        for q in f:
            if not any(need.values()):break
            if need.get(len(q),0):need[len(q)]-=1
            else:fe+=len(q)//2
        ok+=2+fe//5>=sum(v*(n-3) for n,v in need.items())
    return p,ok/1500
if __name__=='__main__':
    L=json.load(open('content/levels.json'));J=[(plain(s['letters'].lower()),ROW[l['place']],i) for l in L if l['id'] not in OLD for i,s in enumerate(l['sets'])]
    with Pool() as po:R=po.map(one,[(p,l) for p,l,_ in J],4)
    low=[(o,p,i) for (p,o),(_,_,i) in zip(R,J) if o<.9];print(len(J),'sets,',len(low),'below 90%, first tries',sum(i==0 for *_,i in low),'worst first',min(x for x in low if x[2]==0))
    ids=[l['id'] for l in L];print('level of ponta da piedade',ids.index('piedade')+1,'replaced in first 60',[i for i in ids[:60] if i in OLD],'first 10',[i for i in ids[:10] if i in OLD],'queima is level',ids.index('queima')+1)
for r in([6,5,5,4,4,4,4,4],[7,5,4,4,4,4,4,4],[7,5,5,5,5,5,4],[8,6,5,5,5,4,4,4,4,4],[8,6]+[5]*7,[8,6,6,6,5,5,5,4,4]):
    if __name__=='__main__':print(r,'dicas to the end',sum(n-3 for n in r))
