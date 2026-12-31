# from the photo: from the air over the ria: wide pale sandbank between turquoise channels, salt marsh at the left, low white town on the far shore, round blue hill behind, small boat with its wake. Autumn: the marsh plants have turned red, flocks passing on migration, flamingos, birdwatchers in coats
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
skyf('mist',1987,170);GR='sea';SK=1;FALL=False
lowsun(168,70,36);pc(330,60,.7,'#fff','#cfd6dc');pc(610,52,.62,'#fff','#cfd6dc');pc(842,74,.6,'#fff','#cfd6dc');vee(520,26,.9,7);vee(730,58,.9,7);starlings(250,110,40,56,20,4)
D=lambda ps:'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in ps)+'Z';F=lambda *ps:[(x*1.5,(y-60)*1.95+130) for x,y in ps]
def sm(ps,c,e=''):
    """soft outline through the points"""
    n=len(ps);m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);s=m(ps[-1],ps[0]);d=f'M{s[0]:.0f} {s[1]:.0f}'
    for i in range(n):a=ps[i];b=m(ps[i],ps[(i+1)%n]);d+=f'Q{a[0]:.0f} {a[1]:.0f} {b[0]:.0f} {b[1]:.0f}'
    P(d+'Z',c,e);return d+'Z'
P(D(F((0,78),(170,74),(270,71),(330,66),(365,62),(400,66),(440,70),(600,74),(600,90),(0,90))),'#7f97b5');P(D(F((0,82),(200,78),(420,76),(600,79),(600,100),(0,100))),'#8f9f86')
R(0,186,900,714,'#2f8fa5');P(D(F((0,86),(600,84),(600,140),(470,130),(300,150),(0,130))),'#a5a068');random.seed(5);woods(190,60,6,13,9,0,900,cs=('#6f8a4a','#7f9550','#a59a4a','#c98a3a','#5f7a45'));woods(214,40,7,14,9,0,900,cs=('#6f8a4a','#8a9550','#b58a3a','#5f7a45'))
# the white town: cubes with roof terraces, a few tiled roofs, the church
def cube(x,y,w,h,c):
    R(x,y-h,w,h,c);R(x,y-h,w*.2,h,'#8a90a5','opacity=".28"');R(x-1,y-h-3,w+2,5,'#fff');n=max(1,int(w//14));[R(x+w*(i+.5)/n-3,y-h+8+j*17,6.5,9,pick(('#41608a','#5a7a9a','#4a5a6a'))) for i in range(n) for j in range(max(1,int((h-6)//17)))]
    if random.random()<.35:R(x+w*.55,y-h-14,w*.3,12,c);R(x+w*.55-1,y-h-16,w*.3+2,4,'#fff')
for y,x0,x1 in((224,330,640),(240,250,700),(256,200,720),(272,300,680)):
    x=x0
    while x<x1:
        w=rnd(24,42);h=rnd(22,36)
        if random.random()<.14:cot(x,y,w,h-6,'#fffdf6','#d9764a')
        else:cube(x,y+rnd(-3,3),w,h,pick(('#fffdf6','#ffffff','#f4efe4','#fbe9d0')))
        x+=w+rnd(0,5)
bell(470,226,.36,'#fffdf6');[palm(x,y,.34) for x,y in((236,262),(716,262),(560,280),(388,282))];R(190,272,560,7,'#cfc3a5');# water: deep blue channel, green shallows
i='rf';A(f'<defs>{grad(i,(0,"#2f86ad"),(.3,"#2fa3a8"),(1,"#4fb5a0"))}</defs>');sm(F((-20,132),(120,128),(260,150),(420,134),(520,124),(620,126),(640,360),(620,520),(-20,520)),f'url(#{i})');P(D(F((-10,136),(120,132),(262,152),(420,136),(520,126),(610,128),(610,520),(-10,520))),f'url(#{i})')
sm(F((300,190),(420,190),(560,200),(620,230),(620,330),(520,350),(440,300),(400,240)),'#5fc4a8','opacity=".75"');sm(F((-20,196),(90,188),(200,186),(160,204),(60,214),(-20,220)),'#2a6f9f','opacity=".6"')
# sandbanks far side
SA='#f0dcb0';SB='#dcc08a';SC_='#fbeecb'
sm(F((-20,136),(60,130),(160,134),(262,146),(330,144),(410,134),(400,142),(300,156),(250,158),(120,146),(0,144)),SB);sm(F((-20,152),(60,156),(150,164),(196,172),(180,182),(90,178),(0,172)),SA);sm(F((300,164),(380,150),(460,144),(620,160),(620,196),(520,190),(420,176),(330,168)),SA);sm(F((420,150),(520,140),(620,146),(620,176),(540,170),(450,162)),'#a5903f')
def marsh(pts,n,seed,cs,r0=4,r1=9,base='#8a7a3f'):
    q=random.Random(seed);k=len(o);A(f'<clipPath id="z{k}"><path d="');d=None;o.pop();i0=len(o);d=sm(pts,base);A(f'<clipPath id="z{k}"><path d="{d}"/></clipPath><g clip-path="url(#z{k})">');xs=[p[0] for p in pts];ys=[p[1] for p in pts]
    for _ in range(n):x,y=q.uniform(min(xs),max(xs)),q.uniform(min(ys),max(ys));E(x,y,q.uniform(r0,r1)*1.5,q.uniform(r0,r1)*.8,q.choice(cs))
    Z()
RE=('#a5403a','#c4553f','#8a3a3a','#b5733f','#7f7a3f','#5f7040')
marsh(F((430,152),(520,143),(620,150),(620,172),(540,166),(460,160)),50,3,RE,3,6);marsh(F((-20,158),(50,160),(110,168),(80,174),(-20,168)),30,4,RE,3,6)
# the great sandbank that winds towards us
sm(F((-20,226),(60,206),(150,190),(250,184),(320,184),(360,196),(400,230),(440,284),(420,296),(400,300),(430,330),(500,380),(470,430),(560,480),(420,560),(-20,560)),SA);sm(F((120,220),(240,196),(320,196),(370,226),(410,280),(300,268),(200,280),(130,320),(150,250)),SC_)
[L('M'+' Q'.join(p)+'',SB,5,'opacity=".7"') for p in(('210 470','330 440 450 470'),('320 520','450 500 560 540'),('250 560','380 530 500 580'),('520 420','600 440 640 480'))]
with evergreen():[tufts(x-16,x+16,y-4,y+6,9,('#7a8a45','#a59a4a','#8f6a3f')) for x,y in((366,376),(410,392),(440,382),(560,460),(300,420))]
marsh(F((-20,250),(60,216),(110,232),(150,290),(150,320),(90,350),(130,400),(60,420),(-20,430)),190,7,RE,6,13);L('M-6 470Q60 500 40 560T150 640Q170 690 90 700T-6 760','#3f9aa5',15);L('M-6 470Q60 500 40 560T150 640Q170 690 90 700T-6 760','#8fd0cc',5)
# boats
def wake(x,y,l):P(f'M{x} {y}Q{x+l*.5} {y+l*.42} {x+l} {y+l*.62}L{x+l*.94} {y+l*.76}Q{x+l*.42} {y+l*.5} {x} {y+4}Z','#fff','opacity=".85"')
wake(670,404,84);G(660,404,.62,-1,14);P('M-60 -18Q0 -6 66 -28L52 8Q0 16 -48 8Z','#fff');P('M-60 -18Q0 -6 66 -28L62 -18Q0 4 -56 -8Z','#d9362b');Z();[bust(x,395,34,c,'#3a4a6a',hat='wool') for x,c in((654,'#e8b23a'),(670,'#2f6a8f'))];
sail(700,344,.42,'#fff6df');sail(836,330,.3,'#f0b45a')
for x,y,w,s in((40,300,70,.55),(180,350,60,.55),(560,340,80,.6),(780,410,80,.7),(630,500,80,.8),(720,560,.01,.8),(840,520,70,.8)):w>1 and crest(x,y,w,s,'#eef9f8','#a5dcd4')
ripples(300,360,14,'#d9f0f2');ripples(400,640,18,'#d9f4ee',x0=640,x1=896);ripples(660,890,16,'#d9f4ee',x0=640,x1=896)
def lowb(x,y,s,c1,c2,f=1):G(x,y,s,f);P('M-96 -18Q0 -4 100 -30L82 10Q0 20 -84 10Z',c1);P('M-96 -18Q0 -4 100 -30L95 -18Q0 8 -90 -7Z',c2);P('M-84 10Q0 20 82 10L86 2Q0 12 -88 3Z','#000','opacity=".2"');Z()
[bust(x,y,70,c,'#3a4a6a',hc,SKIN[k%3],hat=h,neck=n) for k,(x,y,c,hc,h,n) in enumerate(((786,486,'#2f6a8f','#4a3426','wool','#e8b23a'),(826,488,'#c9452f','#b9b4ad','flat',None)))];lowb(806,506,.72,'#1f6fa8','#fff');L('M848 458L868 522','#8d5a36',4.500);ripples(520,530,4,'#e9f8f4',x0=740,x1=880)
# ---- birds
def fla(x,y,s,f=1,down=False,refl=True):
    refl and E(x,y+3,34*s,6*s,'#fff','opacity=".5"');G(x,y,s,f);L('M-6 0V-62M10 0V-34L2 -62','#e2708a',4);P('M-46 -76Q-30 -104 8 -98Q34 -92 28 -74Q10 -54 -18 -60Q-36 -62 -46 -76Z','#fbc4cd');P('M-46 -76Q-24 -92 10 -84Q-6 -66 -26 -66Z','#ef7f94');P('M-46 -76L-58 -68L-36 -66Z','#2b2b33')
    if down:L('M24 -84Q58 -92 54 -48Q52 -20 60 -8','#fbc4cd',9);C(60,-6,8,'#fbc4cd');P('M64 -4Q74 8 60 14Q56 8 58 2Z','#2b2b33')
    else:L('M24 -84Q52 -96 40 -128Q32 -156 52 -160','#fbc4cd',9);C(54,-160,9,'#fbc4cd');P('M60 -164Q80 -160 76 -142Q66 -146 58 -152Z','#f08a9a');P('M72 -152Q78 -150 76 -142L68 -147Z','#2b2b33');C(56,-162,1.8,'#111')
    Z()
def spoon(x,y,s,f=1):
    """spoonbill"""
    G(x,y,s,f);E(0,2,30,5,'#fff','opacity=".4"');L('M-4 0V-40M8 0V-40','#2b2b33',3.6);P('M-40 -52Q-26 -80 10 -74Q30 -68 24 -52Q6 -34 -18 -40Q-34 -42 -40 -52Z','#fff');P('M-40 -52Q-16 -66 8 -56Q-8 -44 -40 -52Z','#dfe4ea');L('M18 -66Q36 -82 30 -100','#fff',9);C(31,-103,8,'#fff');P('M24 -106Q12 -104 12 -94L24 -98Z','#f3dc9a');P('M36 -108L62 -92Q74 -86 70 -78Q60 -76 56 -84L34 -100Z','#2b2b33');C(64,-83,3.4,'#e8b23a');C(33,-105,1.6,'#a51f14');Z()
def wader(x,y,s,f=1):G(x,y,s,f);L('M-3 0V-18M5 0V-18','#4a4038',2.6);P('M-28 -26Q-14 -42 10 -36L18 -26Q6 -14 -12 -16Z','#a58a6a');P('M-20 -22Q-6 -12 10 -18L16 -24Q0 -22 -20 -22Z','#fff');P('M-28 -26Q-10 -36 4 -28Q-8 -22 -28 -26Z','#7a6248');C(18,-37,7.5,'#a58a6a');L('M24 -37Q36 -36 44 -30','#2b2320',2.8);C(20,-39,1.6,'#111');Z()
def flyf(x,y,s,f=1):
    """flamingo in flight"""
    G(x,y,s,f);L('M20 -2Q40 -8 66 -4','#fbc4cd',6);C(68,-4,5.5,'#fbc4cd');P('M72 -8Q82 -4 78 4L70 -1Z','#2b2b33');L('M-26 4L-66 8','#e2708a',3.4);P('M-30 2Q0 -14 26 -4Q10 12 -30 6Z','#fbc4cd');P('M-8 -4Q-22 -30 -8 -56Q8 -30 14 -4Z','#ef7f94');P('M-8 -56Q-22 -44 -20 -28L-12 -32Z','#2b2b33');P('M-4 0Q-14 24 4 40Q14 20 12 0Z','#e8657f');P('M4 40Q-6 34 -9 24L0 24Z','#2b2b33');Z()
for a in((420,330,.01),):0
flyf(80,226,.8);flyf(160,204,.64);flyf(834,226,.8,-1);flyf(436,112,.62);flyf(486,92,.5);flyf(398,84,.46)
for x,y,s,f,d in((640,712,.98,1,True),(724,694,1.02,-1,False),(806,706,1.08,1,False),(676,800,1.2,1,False),(790,812,1.22,-1,True),(860,850,1.3,-1,False)):fla(x,y,s,f,d)
for x,y,s,f in((70,622,.7,1),(118,700,.01,1),(60,740,.01,1)):s>.1 and spoon(x,y,s,f)
[wader(x,y,s,f) for x,y,s,f in((250,560,.8,1),(300,574,.85,1),(346,560,.8,-1),(560,520,.8,1),(604,540,.8,-1),(520,600,.9,1),(470,470,.6,1),(500,482,.6,1),(330,470,.6,-1))]
# ---- near us: sand with shells, red glasswort, birdwatchers with a telescope, clam digger with his bucket
def salic(x,y,s,seed=1):
    q=random.Random(seed)
    for _ in range(int(26*s)):a=q.uniform(-1.2,1.2);h=q.uniform(26,54)*s;c=q.choice(('#a5303a','#c94a3f','#d9703f','#8a2f3f','#7f8a45'));bx=x+q.uniform(-26,26)*s;L(f'M{bx:.0f} {y}q{math.sin(a)*h*.3:.0f} {-h*.6:.0f} {math.sin(a)*h*.7:.0f} {-h:.0f}',c,5*s);L(f'M{bx+math.sin(a)*h*.35:.0f} {y-h*.55:.0f}q{8*s:.0f} {-6*s:.0f} {9*s:.0f} {-18*s:.0f}',c,4*s)
for x,y,s,n in((30,800,1.2,1),(100,820,1,2),(20,890,1.4,3),(560,892,1.1,5),(500,650,.7,6),(620,884,.9,7)):salic(x,y,s,n)
person(196,868,184,'#3f6f5a','#5a4a3a','#4a3426',SKIN[0],hat='wool',hatc='#c9452f',neck='#e8b23a',arms=[('M-18 -108Q-36 -112 -10 -134',None),('M18 -108Q36 -112 12 -134',None)]);G(196,704,.98);R(-15,-9,13,18,'#2b2b33','rx="4"');R(3,-9,13,18,'#2b2b33','rx="4"');R(-4,-5,9,7,'#2b2b33');C(-8.500,7,4.600,'#8fb6d0');C(9.500,7,4.600,'#8fb6d0');Z()
person(290,876,176,'#c9603a','#3f4a6a','#8a5a2c',SKIN[1],hat='wool',hatc='#2f6a8f',neck='#f3e6cd',arms=[(FW,None),(HOLD,None)]);L('M368 760L334 884M368 760L402 884M368 760V880','#4a4038',5);G(366,754,1,1,-10);R(-34,-10,62,20,'#3a4a44','rx="6"');R(26,-13,22,26,'#2b2b33','rx="4"');R(-46,-6,14,12,'#2b2b33','rx="3"');Z()
person(470,880,166,'#2f5f8f','#4a4f3a','#8d8a86',SKIN[1],hat='flat',neck='#c9452f',arms=[(HOLD,None),(FW,None)],beard='#cfcac2');L('M524 756L520 884','#8d5a36',5);L('M506 884h28M508 884v10M516 884v10M524 884v10M532 884v10','#5a5048',4);G(428,888,1);P('M-20 -34H20L15 0H-15Z','#7d8288');P('M-20 -34H-8L-7 0H-15Z','#5d6268');L('M-20 -34Q0 -64 20 -34','#4a4a50',3);[C(-14+i*7,-36-(i%2)*5,6,('#e9dcc0','#c9b48a')[i%2]) for i in range(5)];Z()
[(P(f'M{x-9} {y}Q{x-8} {y-11} {x} {y-12}Q{x+8} {y-11} {x+9} {y}Q{x} {y+5} {x-9} {y}Z',c),L(f'M{x-4} {y}l2 -9M{x+4} {y}l-2 -9','#b99a6a',1.5)) for x,y,c in((130,888,'#fff3dc'),(250,640,'#fff3dc'),(420,660,'#f3d3b8'),(340,690,'#fff3dc'),(590,700,'#f3d3b8'),(236,892,'#f3d3b8'))]
stand(560,700,1.1,-1);gull(40,340,.01);gull(560,264,.01);robin(0,0,.01) if 0 else None
