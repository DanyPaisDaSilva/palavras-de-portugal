# from the photo: forecourt of the castle, dark wall at the left, wall with three merlons and the round gate, square red sandstone tower at the right with patches of lighter stone, bronze D. Sancho I with his long sword. Autumn: low light, blown leaves, puddle, jackets, chestnut cart
RK=('#c99a68','#8f6440','#e8c594','#b07f50','#d9ae7c')
def crag(pts,cs=RK,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',e=''):
    """cliff of broken stone; bed: number of layers"""
    q=random.Random(seed);d='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);xs=[p[0] for p in pts];ys=[p[1] for p in pts];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def foam(x,y,w,s=1,seed=1):
    q=random.Random(seed)
    for i in range(int(w/(9*s))):t=i/(w/(9*s));C(x+w*t,y+q.uniform(-4,5)*s+math.sin(t*3.14)*6*s,q.uniform(5,10)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
skyf('fall',1189,790);GR='floor';SK=1
S=lambda *ps:[((x-42)*1.515,y*1.5+50) for x,y in ps]
fc(300,60,.62);fc(452,150,.5);fc(858,46,.01) if 0 else None;vee(392,40,1.05,9);birds((250,140,1.1),(330,128,1),(300,176,.9));blowing(4,240,520,150,220,1.2)
def ston(pts,cs,mortar,row=15,seed=1,w0=16,w1=40,rag=2.5):
    """wall of red sandstone: rows of uneven blocks inside the outline"""
    q=random.Random(seed);d='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';xs=[p[0] for p in pts];ys=[p[1] for p in pts];k=len(o);A(f'<clipPath id="w{k}"><path d="{d}"/></clipPath><g clip-path="url(#w{k})">');P(d,mortar);y=min(ys)
    while y<max(ys):
        h=row*q.uniform(.75,1.25);x=min(xs)-q.uniform(0,30)
        while x<max(xs):
            w=q.uniform(w0,w1);c=cs(x+w/2,y+h/2,q) if callable(cs) else q.choice(cs);j=lambda:q.uniform(-rag,rag)*.5
            P(f'M{x+1+j():.1f} {y+1+j():.1f}L{x+w-1.6+j():.1f} {y+1+j():.1f}L{x+w-1.6+j():.1f} {y+h-1.6+j():.1f}L{x+1+j():.1f} {y+h-1.6+j():.1f}Z',c);x+=w
        y+=h
    Z()
R(0,690,900,210,'#dcc094')
RED=('#a8432a','#b9502f','#96381f','#c4603a','#8a3420');WARM_=('#c97f45','#d99a5a','#b9683a','#c9753f','#e0ad6d');DARK=('#5e2418','#6d2c1c','#4f1e15','#7a3422','#64281a')
# wall in the middle, warm stones above, redder below and at the right
def mid(x,y,q):
    t=(y-240)/460;return q.choice(WARM_) if q.random()>.25+.55*t+(.3 if x>470 else 0) else q.choice(RED)
for x0,x1 in((168,228),(250,304),(329,380)):ston(S((x0,124),(x1,124),(x1,156),(x0,156)),mid,'#6d3420',13,int(x0));poly(S((x0,121),(x1,121),(x1,127),(x0,127)),'#e6b27c')
ston(S((140,150),(382,150),(382,436),(140,436)),mid,'#6d3420',14,5);poly(S((168,149),(382,149),(382,153),(168,153)),'#e6b27c','opacity=".7"')
[poly(S((x-3,136 if x in(195,281,355) else 158),(x+3,136 if x in(195,281,355) else 158),(x+3,150 if x in(195,281,355) else 174),(x-3,150 if x in(195,281,355) else 174)),'#3f86bd') for x in(195,237,281,316,355)]
# gate: ring of wedge stones, dark passage, iron lattice, light behind
cx,cy=S((281,388))[0]
for i in range(15):
    a0=math.pi+math.pi*i/15;a1=math.pi+math.pi*(i+1)/15-.02;P('M'+'L'.join(f'{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}' for r,a in((52,a0),(52,a1),(76,a1),(76,a0)))+'Z',('#b9502f','#d0774a','#a8432a','#c4603a')[i%4])
for s in(-1,1):[R(cx+(s*64)-12,cy+i*24,24,22,('#b9502f','#a8432a','#c4603a')[i%3]) for i in range(3)]
P(f'M{cx-52} 704V{cy}A52 52 0 0 1 {cx+52} {cy}V704Z','#3a1c14');P(f'M{cx-34} 700V{cy+4}A34 34 0 0 1 {cx+38} {cy+4}V700Z','#f0c98f');P(f'M{cx-34} 700V{cy+60}H{cx+38}V700Z','#d9a868');k=len(o);A(f'<clipPath id="g{k}"><path d="M{cx-34} 690V{cy+4}A34 34 0 0 1 {cx+38} {cy+4}V690Z"/></clipPath><g clip-path="url(#g{k})">');[L(f'M{cx-60+i*12} {cy-40}l70 120M{cx+70-i*12} {cy-40}l-70 120','#4a2a20',2.4) for i in range(11)];R(cx-3,cy-40,5,140,'#3a1c14');Z()
# left: near wall in the shade, second wall behind it
ston(S((106,84),(152,90),(174,122),(160,240),(150,436),(100,440)),('#8a3a25','#7a3020','#9a4a2e','#6d2a1c'),'#4a1c12',15,8);poly(S((140,68),(152,72),(156,96),(140,92)),'#7a3020');poly(S((156,100),(166,104),(172,126),(156,122)),'#9a4a2e')
poly(S((152,320),(168,320),(168,336),(182,336),(182,320),(198,320),(198,344),(216,344),(216,330),(236,330),(236,436),(146,436)),'#4a1c14','opacity=".42"')
ston([(0,0),(178,0),(166,190),(120,560),(100,742),(0,762)],DARK,'#34130d',19,11,26,58);ston([(0,628),(116,622),(100,742),(0,762)],('#7a3422','#64281a','#8a3f2a'),'#34130d',24,12,40,70);P('M178 0L166 190L120 560L112 640L100 742L107 741L125 560L171 190L183 0Z','#a5502f')
# creeper turned red on the dark wall
[leaf(rnd(-4,92)+y*.02,y+rnd(-14,14),rnd(1.1,1.8),pick(('#d9402a','#e0702f','#f0a23a','#c92f24')),rnd(-60,60),'maple') for y in range(250,470,11) for _ in range(2)];L('M20 480Q40 420 24 360T60 262','#5a2a1c',4)
G(158,430,1);R(0,-4,16,5,'#d9dfe2');C(16,-2,6,'#eef2f4');Z()
# the big tower
def tow(x,y,q):
    u=(x-507)/((588+(630-588)*(y-68)/670-42)*1.515-507);v=(y-68)/670
    inner=.2<u<.8 and .16<v<.9 or (.24<u<.7 and v>.84)
    return q.choice(('#c9854f','#d9a873','#e6c59a','#b9683f','#d09560','#a8502f')) if inner and q.random()<.8 else q.choice(RED)
ston(S((377,40),(590,38),(630,458),(377,460)),tow,'#6a2a1a',16,21,18,44)
for x0,x1 in((377,413),(433,469),(490,527),(549,589)):ston(S((x0,14),(x1,13),(x1+1,44),(x0,44)),RED,'#6a2a1a',14,int(x0));poly(S((x0-1,11),(x1+1,10),(x1+1,16),(x0-1,17)),'#d9835a')
poly(S((377,14),(392,14),(396,460),(377,460)),'#3a120c','opacity=".32"');[poly(S((x-3,52),(x+3,52),(x+3,68),(x-3,68)),'#2f6fa5') for x in(421,482,541)];[C(*S((x,y))[0],3.4,'#8a4a2e') for x,y in((452,182),(470,184),(488,182),(506,184),(524,186))]
[poly(S((x,y),(x+w,y-3),(x+w+4,y+h),(x+6,y+h+4)),'#f0d9b8','opacity=".55"') for x,y,w,h in((440,176,62,14),(500,170,44,20),(470,206,54,12),(436,110,40,12),(520,250,30,16))]
# visitor waving between the merlons, Portuguese flag
bust(691,108,72,'#2c6fd0','#3a4a6a','#4a3426',SKIN[1],hat='cap',arms=[(UPR,None),(DN,None)]);ston(S((468,41),(491,41),(491,56),(468,56)),RED,'#6a2a1a',14,77);R(777,2,4,74,'#d9d3c6');P('M781 4q14 -7 26 0t28 0v34q-13 6 -26 0t-28 0Z','#d9362b');P('M781 4q8 -4 12 -3v35q-6 -1 -12 2Z','#1b8a4b');C(794,20,6,'#f4b41a')
with evergreen():[bush(x,y,r,'#2f5f38','#417a45','#6a9f55') for x,y,r in((900,586,22),(896,626,24),(902,668,26),(894,710,24))]
# forecourt
GP('M0 762L100 740L150 700H500L572 742L900 738V900H0Z','#e8d0a8','#c9a878')
q=random.Random(4)
for j,y in enumerate(range(712,900,15)):
    k=(y-690)/200;x=-20+j%2*14
    while x<900:
        w=(20+26*k)*q.uniform(.8,1.2)
        if not(y<742 and (x<150 or x>540)):R(x,y,w-3,12+3*k,q.choice(('#dcc094','#d0b083','#e6cda2','#c4a274','#d9bb8c')),'rx="4"')
        x+=w
P('M0 762L100 740L150 700H240L330 742L210 800L0 850Z','#5a2a1c','opacity=".28"');P('M640 768L560 900H470L590 762Z','#5a2a1c','opacity=".14"')
person(cx+6,700,66,'#2f6a8f','#3a3f4a','#4a3426',SKIN[0],hat='wool');person(cx-60,722,84,'#e0a83a','#4a5a7a','#8a5a2c',SKIN[0],neck='#c9452f',f=-1)
# ---- D. Sancho I in bronze
BZ=('#55584a','#3b3d33','#7f8468','#6a6f59','#9aa07f')
G(688,768,1.62);E(0,2,50,8,'#000','opacity=".28"');P('M-36 0L-32 -9H34L38 0Z','#8a7f70');R(-32,-11,66,4,'#b0a590')
P('M-20 -12Q-21 -34 -17 -52H-3Q-2 -30 -5 -12Z',BZ[0]);P('M4 -12Q6 -34 6 -52H20Q22 -30 20 -12Z',BZ[0]);P('M-20 -12Q-21 -34 -17 -52H-12Q-14 -30 -13 -12Z',BZ[1]);P('M-24 -9Q-22 -17 -5 -14V-9Z',BZ[1]);P('M4 -9V-14Q22 -17 27 -9Z',BZ[1])
P('M-22 -118Q-30 -84 -25 -42Q0 -34 25 -42Q30 -84 23 -118Q10 -128 0 -128T-22 -118Z',BZ[0]);P('M-22 -118Q-30 -84 -25 -42L-13 -39Q-18 -84 -12 -122Z',BZ[1]);P('M8 -126Q16 -90 12 -40L25 -42Q30 -84 23 -118Z',BZ[3]);[L(f'M{a} -80Q{a*1.1} -58 {a*1.2} -42',BZ[1],1.8) for a in(-8,-1,6,14)];[L(f'M{-14+i*6} {-116+j*7}q3 3 6 0',BZ[4],1.1,'opacity=".8"') for i in range(5) for j in range(5)]
R(-25,-84,51,6,BZ[1],'rx="2"');R(-4,-86,9,10,BZ[2]);P('M-3 -78L-6 -52H1L4 -78Z',BZ[3])
L('M-21 -114Q-36 -98 -32 -78',BZ[0],12);L('M-23 -112Q-35 -97 -33 -82',BZ[2],3.4);L('M22 -114Q36 -98 32 -78',BZ[3],12);C(-31,-74,6.5,BZ[2]);C(31,-74,6.5,BZ[2])
P('M20 -76Q36 -80 42 -72Q44 -40 32 -24Q20 -38 20 -76Z',BZ[1]);P('M24 -72Q34 -75 38 -69Q39 -44 32 -31Q24 -44 24 -72Z',BZ[3]);L('M31 -70V-36M25 -58H38',BZ[4],2)
L('M-31 -74L16 -4','#aeb39a',4.6);L('M-31 -74L16 -4','#6f745c',1.4);L('M-39 -66L-24 -77',BZ[4],4);C(-35,-81,3.4,BZ[4])
R(-6,-134,13,12,BZ[1]);C(0,-140,12,BZ[2]);P('M-12 -142Q-13 -124 0 -120Q13 -124 12 -142Q7 -130 0 -131T-12 -142Z',BZ[1]);P('M-13 -138Q-18 -126 -13 -122L-10 -140ZM13 -138Q18 -126 13 -122L10 -140Z',BZ[1]);C(-4,-141,1.5,'#2b2c24');C(5,-141,1.5,'#2b2c24');L('M-3 -134Q1 -132 5 -134','#2b2c24',1.3);P('M-13 -146V-156L-8 -151L-4 -158L0 -152L4 -158L8 -151L13 -156V-146Q0 -150 -13 -146Z',BZ[4]);Z()
# puddle and people in jackets
puddle(414,800,74,'#a9cfe2');P('M372 798h26v-8h9v8h18l-6 6h-40Z','#a8432a','opacity=".5"');litter(110,890,720,892,48,1.7);blowing(3,470,560,600,690,1.2)
person(560,876,176,'#c9452f','#3f4a6a','#4a3426',SKIN[0],neck='#f0b92e',hat='wool',hatc='#2f5f7a',arms=[(UPR,None),(HIP,None)]);person(480,884,168,'#5f7a52','#4a3a30','#8a5a2c',SKIN[1],neck='#d9762f',hat='flat',arms=[('M-18 -110Q-40 -112 -15 -128',None),('M18 -110Q40 -112 15 -128',None)]);R(464,728,33,18,'#2b2b33','rx="4"');R(470,723,10,7,'#2b2b33','rx="2"');C(481,737,6.5,'#7fa3bd');C(481,737,3,'#2b2b33')
person(842,884,166,'#8a4a8f','#3a4a6a','#b9b4ad',SKIN[0],neck='#e8b23a',arms=[(HOLD,None),(UPR,None)],bun=True);G(838,778,1);P('M-10 0L10 -3L1 26Z','#f3e6cd');nut(-4,-3,.62);nut(5,-5,.62,20);Z()
# chestnut seller with a small smoking cart
smoke(150,712,150,22,.5,'#fff',3);person(66,872,170,'#4f6f8a','#3a3f4a','#8d8a86',SKIN[1],hat='flat',neck='#c9452f',arms=[(FW,None),(HIP,None)],beard='#cfcac2')
G(176,884,1);R(-56,-74,112,46,'#b5452f','rx="5"');R(-56,-74,112,10,'#f0c14b');C(-34,-14,17,'#3a3a40');C(-34,-14,6,'#c9ced2');C(36,-14,17,'#3a3a40');C(36,-14,6,'#c9ced2');L('M56 -62h20','#6b4a34',6);P('M-34 -74L-38 -100H22L18 -74Z','#7d8288');E(-8,-100,30,8,'#3a3f46');Z();[nut(148+i*10,782-(i%2)*4,.72,i*30) for i in range(5)]
R(216,-14+0,.01,.01,'#fff');[(P(f'M{x-9} {y}L{x+11} {y-3}L{x+1} {y+26}Z','#f3e6cd'),nut(x-3,y-2,.6),nut(x+5,y-4,.6,20)) for x,y in((206,784),(226,788))]
pigeon(312,872,1.15);pigeon(352,880,1.1,-1,'#e8ecf0');pigeon(388,866,.95);cat(716,892,.95,'#e08a3a','#b9682a',-1);pile(300,762,.01) if 0 else None
