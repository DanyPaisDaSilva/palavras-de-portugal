# from the photo: the baroque garden of the Bishop's Palace seen from the upper terrace; clipped box in blocks round the lobed pond, straight path, white palace with hipped red roof at the left, yellow trees and cedars at the back, the stairs of the kings at the right
skyf('fall',313,330);GR='grass';SK=1
GREEN=.0
HY=212;F=700;H=8.0
def pr(X,Z,h=0):return (450+F*X/Z,HY+F*(H-h)/Z)
def pl(ps,c,e=''):P('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in ps)+'Z',c,e)
# cloudy autumn sky
for x,y,s in((70,40,.8),(250,64,.62),(420,34,.8),(610,70,.7),(790,44,.8)):fc(x,y,s)
for x,y,w in((160,100,190),(360,120,150),(540,20,120),(700,112,170),(860,96,120),(330,84,90)):mist(x,y,w,.42,'#fff')
vee(560,128,.9,7);birds((330,30,1),(352,46,.8))
# beyond the wall: hills, trees, cedars, the town
ridge(206,6,'#8fa9b8',2,to=300);woods(232,46,14,26,14,220,720,cs=('#a58a3a','#8a7a35','#b5762f','#c98f35','#6f7a3a','#94823a'));random.seed(3)
town(lambda x:150,560,900,196,236,20,w0=30,w1=52,h0=26,h1=40);R(610,176,130,42,'#f0d9c4');P('M604 178L618 162H732L746 178Z','#cf5a3a');[win(620+i*20,188,9,16) for i in range(6)];[R(x,150,9,16,'#e8c9b0') for x in(640,700)]
with evergreen():[tree(x,y,w,h,'#234a3c','#33614a') for x,y,w,h in((448,268,46,96),(506,266,40,90),(640,272,44,92),(664,270,40,100),(402,262,24,56),(276,258,26,62),(576,262,26,58))]
[ft(x,y,s,h) for x,y,s,h in((318,276,1,'brown'),(360,282,.62,'gold'),(700,272,.86,'orange'),(560,270,.7,'brown'),(606,276,.6,'lime'))]
# ground of the garden: pale gravel
GP('M0 292H900V900H0Z','#d9c6a8','#cdb691');[E(rnd(0,900),rnd(560,896),rnd(8,18),rnd(2,4),pick(('#c2aa84','#e3d3b8','#b89f7a'))) for _ in range(110)]
# gate pillars at the end of the path
for x,s in((360,.9),(432,1),(468,1),(540,.9)):R(x-6*s,250,12*s,46,'#d6cbb6');R(x-6*s,250,4*s,46,'#b3a791');R(x-9*s,246,18*s,6,'#efe6d4');P(f'M{x-5*s} 246L{x} {216}L{x+5*s} 246Z','#c2b69f');C(x,216,3.4,'#efe6d4')
R(366,276,60,16,'#c9bda6');R(474,276,60,16,'#c9bda6')
# the palace
W='#f6f3ec';BR='#b98f6a'
poly(((-5,186),(256,188),(256,292),(-5,346)),W);poly(((222,188),(256,188),(256,292),(222,299)),'#e3ded3');poly(((-5,142),(34,142),(166,187),(-5,187)),'#c9553a');poly(((26,144),(106,110),(262,190),(166,188)),'#d9653f');poly(((106,110),(262,190),(214,189)),'#b5452f')
[L(f'M{34+i*13:.0f} {145+i*4.3:.0f}L{106+i*.6:.0f} {113+i*.4:.0f}','#a8432f',1.8,'opacity=".6"') for i in range(1,11)];[L(f'M{i*15} 186L{max(0,i*15-26)} 146','#a03c28',1.8,'opacity=".55"') for i in range(1,11)];L('M106 110L166 188','#e8946a',3.4);L('M-5 189H258','#8a3422',4);L('M106 110V54','#5a5a60',2.6);C(106,110,4,'#e8946a')
P('M246 188V170L240 160L247 146L254 160L248 170V188Z','#c9bda6');C(247,144,4,'#efe6d4')
R(-5,294,1,1,W);poly(((-5,206),(52,204),(52,282),(-5,292)),'#d9c3a5')
for x,w in((2,20),(28,20)):P(f'M{x} 286V228A{w/2} {w/2+4} 0 0 1 {x+w} 228V282Z','#7a4a30');P(f'M{x+3} 284V230A{w/2-3} {w/2} 0 0 1 {x+w-3} 230V281Z','#d9713f');R(x+w/2-1,220,2.4,62,'#7a4a30')
L('M-5 262L52 256','#efe6d4',4);L('M86 192V326','#3f6f8f',4);L('M172 190V308','#3f6f8f',3.4)
for i,(x,w) in enumerate(((66,14),(94,14),(122,13),(148,12),(182,11),(204,10),(232,9))):
    y=212+i*.6;hh=44-i*3.4;R(x-3,y-3,w+6,hh+6,BR);R(x,y,w,hh,'#5a4a44');R(x+w/2-1,y,2,hh,'#e3d3b8');R(x,y+hh*.5,w,2,'#e3d3b8');b=290-i*7;R(x-3,b-3,w+6,24-i*1.4,BR);R(x,b,w,18-i*1.4,'#5a4a44')
[ft(x,y,s,h) for x,y,s,h in((222,312,.86,'gold'),(312,306,.72,'gold'),(436-2,300,.01,'gold'),(512+66,304,.76,'gold'),(700,308,.82,'gold'),(396,298,.56,'orange'))]
# stairs of the kings at the right, climbing to the terrace
def king(x,y,s,f=1,c=('#cfc8b8','#a39b8a','#b5ad9c')):
    G(x,y,s,f);R(-13,-30,26,30,'#e0d6c2');R(-13,-30,9,30,'#b3a791');R(-16,-34,32,6,'#f2ead9');P('M-12 -34Q-17 -72 -10 -92H10Q17 -72 12 -34Z',c[0]);P('M-12 -34Q-17 -72 -10 -92H-2V-34Z',c[1]);C(0,-101,9,c[0]);P('M-9 -107L-11 -119L-5 -112L0 -121L5 -112L11 -119L9 -107Z',c[2]);L('M10 -86L21 -68V-108',c[2],4);P('M-7 -97Q0 -84 7 -97Z',c[1]);Z()
poly(((742,322),(900,236),(900,330),(742,334)),'#d9ceb8')
for i in range(9):y=318-i*9.5;a=752+i*15;poly(((a,y),(900,y),(900,y+10),(a-6,y+10)),('#d8c6a5','#c4b08c')[i%2]);R(a,y,900-a,2.6,'#f0e4cb')
L('M738 322L872 236','#c9bda6',11);L('M738 318L872 232','#efe6d4',4);[king(x,y,s) for x,y,s in((752,314,.42),(782,296,.42),(812,277,.42),(842,258,.42),(872,240,.42))];L('M836 340L900 300','#c9bda6',12);L('M836 335L900 295','#efe6d4',4);king(850,334,.56);king(886,312,.56)
with evergreen():
    for x,y,s in((724,330,.62),(690,322,.01)):
        if s>.1:P(f'M{x-3} {y}L{x-2} {y-34}H{x+3}L{x+4} {y}Z','#7a5a40');bush(x,y-48,26,'#3f7a3a','#5f9a45','#8fbb55');[C(x+a,y-48+b,4.6,'#f08a1c') for a,b in((-16,-6),(2,-18),(15,-2),(-6,8),(8,12),(-20,8),(18,-16))]
litter(392,508,530,896,30,1.35);litter(300,600,470,520,22,.75);litter(0,140,850,896,8,1.4);litter(140,900,852,896,26,1.4);litter(180,400,560,620,14,1);litter(500,720,560,620,14,1)
# ---- the parterre ----
TOP=('#8fb84a','#a5c85a','#7aa63f');FR=('#43803a','#386f35','#4f8f40');SD=('#2f6533','#28592f','#397038')
def specks(ps,cs,seed,k=70):
    r=random.Random(seed);a,b,c,d=ps;ar=abs((c[0]-a[0])*(d[1]-b[1])-(d[0]-b[0])*(c[1]-a[1]))/2
    for _ in range(int(min(150,ar/k))):
        u,v=r.uniform(.04,.96),r.uniform(.06,.94);x=(a[0]*(1-u)+b[0]*u)*(1-v)+(d[0]*(1-u)+c[0]*u)*v;y=(a[1]*(1-u)+b[1]*u)*(1-v)+(d[1]*(1-u)+c[1]*u)*v;E(x,y,r.uniform(2.2,4.2),r.uniform(1.6,2.6),r.choice(cs))
items=[]
def box(X0,X1,Z0,Z1,h,leaves=0):
    sd=int(X0*31+Z0*17)&9999
    def dr():
        r=random.Random(sd);t=r.choice(TOP);a,b,c,d=pr(X0,Z0,h),pr(X1,Z0,h),pr(X1,Z1,h),pr(X0,Z1,h);e,f_=pr(X0,Z0),pr(X1,Z0)
        if X0>0:g=pr(X0,Z1);q=(a,d,g,e)
        elif X1<0:g=pr(X1,Z1);q=(b,c,g,f_)
        else:q=None
        pl((pr(X0-.12,Z0-.2),pr(X1+.12,Z0-.2),pr(X1+.12,Z1),pr(X0-.12,Z1)),'#7a6a48','opacity=".28"')
        if q:c_=r.choice(SD);pl(q,c_,f'stroke="{c_}" stroke-width="2" stroke-linejoin="round"');specks(q,('#3f7a3c','#1f4a28','#4f8a42'),sd,80)
        c_=r.choice(FR);q=(a,b,f_,e);pl(q,c_,f'stroke="{c_}" stroke-width="2" stroke-linejoin="round"');specks(q,('#5a9a48','#2f6533','#6fae50'),sd+1,75)
        q=(a,b,c,d);pl(q,t,f'stroke="{t}" stroke-width="3" stroke-linejoin="round"');specks(q,('#c2dc78','#6f9a3a','#b0d068'),sd+2,60)
        for _ in range(leaves):
            u,v=r.uniform(X0+.15,X1-.15),r.uniform(Z0+.15,Z1-.15);x,y=pr(u,v,h);k=F/v/62;A(f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f} {k*.6:.2f}) rotate({r.uniform(0,360):.0f})">');P('M0 -11Q8 -5 7 3Q5 10 0 12Q-5 10 -7 3Q-8 -5 0 -11Z',r.choice(('#e8b23a','#d9822b','#c9553a','#f0c14b')));Z()
    items.append((Z0,abs(X0+X1)/2,dr))
CZ=24.5;PONDS=[(0,CZ,6.9),(-7.4,13.2,3.5),(7.4,13.2,3.5),(-9.6,37,3.8),(9.6,37,3.8)]
def free(X0,X1,Z0,Z1):
    for cx,cz,r in PONDS:
        nx=min(max(cx,X0),X1);nz=min(max(cz,Z0),Z1)
        if math.hypot(nx-cx,nz-cz)<r+.15:return False
    return True
PAT=[[(.15,.15,2.75,2.75,1.35)],[(0,0,3,.55,.7),(0,2.45,3,3,.7),(0,.55,.55,2.45,.7),(2.45,.55,3,2.45,.7),(1,1,2,2,1.4)],[(0,0,3,.95,.85),(0,1.8,3,2.8,1.25)],[(0,0,3,.8,.95),(0,.8,.8,3,.95),(1.5,1.5,3,3,1.35)],[(0,0,1.3,1.3,1.3),(1.7,0,3,1.3,.8),(0,1.7,1.3,3,.8),(1.7,1.7,3,3,1.3)]]
ZS=[8.7,12.4,16.1,19.8,23.5,27.2,30.9,34.8,38.8,43,47.4]
for j,z in enumerate(ZS):
    for i in range(9):
        x=1.15+i*3.65;pt=PAT[(i*2+j*3+(i*j)%2)%5]
        for a,b,c,d,h in pt:
            for sg in(1,-1):
                X0,X1=(x+a,x+c) if sg>0 else (-x-c,-x-a);Z0,Z1=z+b,z+d
                if X0<-16.2 and z>15 or X1<-24:continue
                if X1>17.5 and z>26:continue
                if abs(450+F*min(abs(X0),abs(X1))/Z1*(1 if X0>0 else -1)-450)>520:continue
                if free(X0,X1,Z0,Z1):box(X0,X1,Z0,Z1,h,(5 if z<14 else 3 if z<24 else 1) if (c-a)*(d-b)>1.5 else (1 if z<24 else 0))
def ring(cx,cz,r0,r1,h,gap=1.1,seed=1,gaps=()):
    n=44
    for q in range(n):
        a0,a1=q*6.2832/n,(q+1.06)*6.2832/n;am=(a0+a1)/2;X=cx+r1*math.cos(am);Z_=cz+r1*math.sin(am)
        if cx==0 and abs(X)<gap or any(abs(am-g)<.2 for g in gaps):continue
        def dr(a0=a0,a1=a1,am=am,q=q):
            p=lambda r,a,hh:pr(cx+r*math.cos(a),cz+r*math.sin(a),hh);near=math.sin(am)<0
            c_=FR[q%3]
            for r in((r0,r1) if near else (r1,r0)):pl((p(r,a0,h),p(r,a1,h),p(r,a1,0),p(r,a0,0)),c_)
            t=TOP[q%3];pl((p(r0,a0,h),p(r0,a1,h),p(r1,a1,h),p(r1,a0,h)),t,f'stroke="{t}" stroke-width="1.5"');x,y=p((r0+r1)/2,am,h);E(x,y,3,1.6,'#c2dc78')
        items.append((Z_-(.2 if math.sin(am)<0 else -.3),abs(X),dr))
ring(0,CZ,5.9,6.7,.75);[ring(cx,cz,2.85,3.35,.6,gaps=(1.57,4.71)) for cx,cz,_ in PONDS[1:]]
def disc(cx,cz,r,c,lob=0,n=72):pl([pr(cx+(r+lob*math.cos(8*a))*math.cos(a),cz+(r+lob*math.cos(8*a))*math.sin(a)) for a in[i*6.2832/n for i in range(n)]],c)
def pond(cx,cz,r,big):
    def dr():
        disc(cx,cz,r+1.9 if big else r+.75,'#e0c9b0');disc(cx,cz,r+.32,'#a39781',.42 if big else .16);pl([(x,y-3) for x,y in[pr(cx+(r+.32+(.42 if big else .16)*math.cos(8*a))*math.cos(a),cz+(r+.32+(.42 if big else .16)*math.cos(8*a))*math.sin(a)) for a in[i*6.2832/72 for i in range(72)]]],'#f2ead9')
        disc(cx,cz,r,'#7fb0c0',.42 if big else .16);x,y=pr(cx,cz);k=F/cz
        n=8 if big else 5
        for i in range(n):
            a=i*6.2832/n+.39;px,py=pr(cx+r*.62*math.cos(a),cz+r*.62*math.sin(a));E(px,py+2,k*.42,k*.17,'#6f8f8f');E(px,py-2,k*.42,k*.17,'#f2ead9');E(px,py-3,k*.3,k*.11,('#c9452f','#e8b23a')[i%2])
        ripples(y-k*.35,y+k*.5,6 if big else 4,'#e8f6fa',x0=x-k*r*.8,x1=x+k*r*.8);E(x,y,k*.55,k*.2,'#f2ead9');E(x,y-2,k*.4,k*.13,'#a9d5e2');hh=k*(2 if big else 1.5)
        [L(f'M{x:.0f} {y-3:.0f}Q{x+a*.5*k:.0f} {y-hh*1.25:.0f} {x+a*k:.0f} {y-2:.0f}','#fff',3.2 if big else 2.6,'opacity=".9"') for a in(-1,-.55,.55,1)];L(f'M{x:.0f} {y-3:.0f}V{y-hh:.0f}','#fff',3.4);C(x,y-hh,3.6,'#fff')
    items.append((cz+r*.2,abs(cx)+.1,dr))
pond(0,CZ,3.7,True);[pond(cx,cz,2.0,False) for cx,cz,_ in PONDS[1:]]
def stat(X,D,kind=0,f=1,hm=2.5):
    def dr():
        x,y=pr(X,D);s=F/D*hm/132;G(x,y,s,f);E(4,1,24,6,'#000','opacity=".2"');R(-17,-36,34,36,'#e8dfcd');R(-17,-36,11,36,'#bfb39d');R(-21,-42,42,8,'#f7f1e4');R(-21,-5,42,6,'#f7f1e4');P('M-13 -42Q-20 -74 -11 -104Q0 -112 11 -104Q19 -76 14 -42Z','#f1ece1');P('M-13 -42Q-20 -74 -11 -104H-3Q-10 -74 -4 -42Z','#c6bfb0');L('M4 -98Q12 -74 6 -44M-2 -80Q4 -64 0 -44','#c6bfb0',2.4);C(0,-116,9.5,'#f1ece1');P('M-10 -114Q-12 -130 0 -129Q12 -130 10 -114Q4 -122 -10 -114Z','#d3cbbb')
        [lambda:(L('M11 -98Q26 -92 20 -74','#f1ece1',7),C(20,-72,8,'#d3cbbb')),lambda:(L('M11 -98Q26 -110 22 -130','#f1ece1',7),C(22,-134,6,'#d3cbbb')),lambda:(L('M-11 -98Q-24 -84 -8 -76M11 -98Q24 -84 8 -76','#f1ece1',7),E(0,-76,12,7,'#d3cbbb'))][kind%3]();Z()
    items.append((D,abs(X),dr))
for i,(X,D) in enumerate(((-1.75,17.4),(1.75,17.4),(-1.75,31.6),(1.75,31.6),(-7.4,24.2),(7.4,24.2),(-12.2,23),(12.6,23),(-5.2,44),(5.2,44),(-15,30),(-11.6,31),(12,31),(-13,18.3),(13.2,18.3),(-3.6,38),(3.8,38))):stat(X,D,i,1 if X<0 else -1)
def fpot(X,D,cs,s=1):
    def dr():x,y=pr(X,D);k=F/D/58*s;R(x-19*k,y-34*k,38*k,34*k,'#e8dfcd');R(x-19*k,y-34*k,13*k,34*k,'#bfb39d');R(x-23*k,y-40*k,46*k,8*k,'#f7f1e4');pot(x,y-38*k,.78*k,cs,'#c9603a')
    items.append((D,abs(X),dr))
for X,D,c in((-4.55,8.62,('#d9446a','#f58ab0')),(4.55,8.62,('#d9446a','#f58ab0')),(-4.6,16.2,('#e8b23a','#c9452f')),(4.6,16.2,('#8a4a9a','#c08ad0')),(-9.6,18.6,('#d9446a','#f58ab0')),(9.6,18.6,('#e8b23a','#c9452f'))):fpot(X,D,c)
def who(X,D,fn,*a,**k):items.append((D,abs(X),lambda:fn(*pr(X,D),F/D*1.72*(k.pop('q',1)),*a,**k)))
who(-.42,10.3,person,'#c9452f','#3f3a44','#8a5a2c',SKIN[0],skirt=True,arms=[(HOLD,None),(HIPR,None)],neck='#e8b23a',hat='wool',hatc='#2f6a8f');who(.42,10.3,person,'#2f5f7a','#4a3a30','#b9b4ad',SKIN[1],arms=[(HIP,None),(HOLDR,None)],neck='#c9452f',hat='flat',beard='#d8d4cc')
who(-.1,15.2,person,'#e0a83a','#2f5f7a','#4a3426',SKIN[1],arms=[(UP,None),(DNR,None)],hat='wool',hatc='#c9452f',q=.72);who(-3.6,20.4,person,'#6f7f3a','#4a3a30','#4a3426',SKIN[1],arms=[(FWL,None),(HIPR,None)],hat='flat',neck='#e0a83a');who(3.3,20.2,person,'#8a4a8f','#3a3340','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],bun=True,neck='#e8b23a')
who(.2,33,person,'#c9452f','#3f3a44','#4a3426',SKIN[0]);who(-.3,40,person,'#2f6a8f','#3f3a44','#4a3426',SKIN[1])
with evergreen():
    for z_,x_,dr in sorted(items,key=lambda t:(-t[0],-t[1])):dr()
# leaves on the path, a robin and a blackbird on the box, a cat under way
x,y=pr(-2.6,9.6,1.35);robin(x,y,1.35);x,y=pr(3.2,9.9,1.35);squirrel(x,y,1.15,-1);blowing(4,540,680,120,190,.8);pile(700,888,.95);person(596,892,132,'#6f7f3a','#4a3a30','#b9b4ad',SKIN[1],arms=[(FW,None),(HOLD,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');rake(640,888,112,8);pigeon(300,884,1);pigeon(344,872,.9,-1,'#e8ecf0');cat(214,892,.62,'#4a4a55','#2f2f38')
