# from the photo: the pool of Pego seen from the wooden deck, looking up the gorge of the Ponsul; dark crag and pale smooth slab at the left, green trees in the gap, folded grey rock wall with steps at the right, two giant trilobites floating
start('blue',311,330)
GR='lake';SK=1
sun(520,58,30);pc(664,48,.5);pc(842,40,.42);birds((600,118,1),(628,132,.8))
def crag(d,box,base,cs,n,s0=20,s1=46,ang=-20,j=18,seed=1,crack='#3f3c3e'):
    """a rock wall: the outline d filled with tilted slabs that catch the light on their upper side"""
    r=random.Random(seed);k=len(o);P(d,base);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');x0,y0,x1,y1=box
    ps=sorted(((r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:
        w=r.uniform(s0,s1);h=w*r.uniform(.5,.85);c=r.choice(cs);q=[r.uniform(.8,1.2) for _ in range(6)];G(x,y,1,1,(ang(x,y) if callable(ang) else ang)+r.uniform(-j,j))
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}Z',c)
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.2:.0f} {-h*.22:.0f}L{-w*.2:.0f} {-h*.14:.0f}Z','#fff','opacity=".26"')
        P(f'M{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}L{w*.1:.0f} {h*.3:.0f}Z',crack,'opacity=".32"');Z()
    Z()
SW=['#e2418a','#f4b41a','#2c7fd0','#d9362b','#7a4fc0','#1b9a8a']
def bather(x,y,h,suit='#e2418a',hair='#4a3426',skin=None,girl=True,arms=None,hat=None,f=1,bun=False,shirt=None,water=None):
    """a person in a swimsuit; water = share of the body hidden under the water, y is then the water line"""
    skin=skin or SKIN[0];k=len(o)
    if water:E(x,y+1,h*.27,h*.05,'#3f5a2f','opacity=".4"');A(f'<clipPath id="w{k}"><rect x="{x-h}" y="{y-2*h}" width="{2*h}" height="{2*h}"/></clipPath><g clip-path="url(#w{k})">')
    G(x,y+(water or 0)*h,h/150,f)
    if not water:E(0,0,30,7,'#000','opacity=".18"')
    P('M-17 -74L-14 -3H-4L0 -52L4 -3H14L18 -74Z',skin);P('M-17 -74L-14 -3H-10L-8 -74Z','#000','opacity=".12"');E(-10,-2,9,4,skin);E(11,-2,9,4,skin)
    P('M-20 -64Q-24 -112 -12 -120H12Q24 -112 20 -64Z',shirt or skin);P('M-20 -64Q-24 -112 -12 -120H-4Q-12 -100 -11 -64Z','#000','opacity=".12"')
    if girl:P('M-13 -118L-9 -119L-7 -106H7L9 -119L13 -118Q17 -90 20 -60L9 -50H-9L-20 -60Q-17 -90 -13 -118Z',suit);P('M-13 -118L-9 -119L-7 -106L-8 -50H-9L-20 -60Q-17 -90 -13 -118Z','#000','opacity=".14"')
    else:P('M-20 -76H20L19 -42H3L0 -54L-3 -42H-19Z',suit);R(-20,-76,40,5,'#fff','opacity=".7"')
    if arms:
        for d in arms:L(d,shirt or skin,9);t=d.replace('Q',' ').replace('M',' ').split();C(float(t[-2]),float(t[-1]),6,skin)
    R(-5,-126,10,10,skin);C(0,-136,14,skin);C(-5,-137,1.7,'#2b2320');C(6,-137,1.7,'#2b2320');L('M-4 -130Q1 -125 6 -130','#9c4a3a',1.9);P('M-15 -134Q-17 -154 0 -154Q17 -154 15 -134Q8 -146 0 -145T-15 -134Z',hair)
    if bun:C(0,-155,7,hair)
    if girl and not bun and not hat:P('M-15 -138Q-20 -116 -13 -110L-10 -134ZM15 -138Q20 -116 13 -110L10 -134Z',hair)
    if hat=='straw':E(0,-146,27,6,'#e8c667');P('M-14 -147Q-13 -164 0 -164Q13 -164 14 -147Z','#f0d584');R(-14,-151,28,4,'#c0392b')
    if hat=='cap':P('M-16 -143Q-16 -158 0 -158Q16 -158 16 -143Z','#d9362b');R(4,-146,20,4.5,'#b5281f','rx="2"')
    if hat=='swim':P('M-15 -138Q-17 -154 0 -155Q17 -154 15 -138Q0 -146 -15 -138Z','#2c7fd0')
    Z()
    if water:Z();E(x,y+1,h*.25,h*.042,'none','stroke="#f3fbe6" stroke-width="2.4"');E(x,y+3,h*.36,h*.07,'none','stroke="#f3fbe6" stroke-width="1.6" opacity=".6"')
def swims(x,y,s,c,hair,skin,f=1):G(x,y,s,f);E(0,4,62,11,'#3f5a2f','opacity=".35"');P('M-60 2Q-20 -12 20 -8L18 6Q-20 10 -60 2Z',skin);P('M-44 0Q-22 -10 -8 -10L-10 6Q-28 8 -44 0Z',c);L('M18 -4Q40 -30 62 -4',skin,9);C(30,-16,14,skin);P('M16 -14Q14 -32 32 -31Q46 -28 44 -16Q32 -24 16 -14Z',hair);C(36,-16,1.8,'#2b2320');L('M34 -9q5 3 8 -1','#9c4a3a',1.8);L('M-72 6q14 -8 28 0t28 0t28 0t28 0','#f3fbe6',3.4);Z()
random.seed(5)
# the mountain behind with yellow grass between the crags
MG=('#8b8886','#a19d97','#74716f','#b3afa6','#94908a')
crag('M0 0H372L388 44L426 96L462 74L486 84L512 62L540 96L584 112L610 92L640 98L668 70L700 82L728 104L764 76L796 84L826 62L852 82L900 56V520H0Z',(0,20,900,500),'#8f8b84',MG,330,24,52,-38,20,2)
def dry(x,y,w,seed):
    r=random.Random(seed)
    for _ in range(int(w*.5)):a=x+r.uniform(-w,w);b=y+r.uniform(-w*.32,w*.32)+(a-x)*-.3;c=r.choice(('#d9b45c','#e6c878','#c49a48'));L(f'M{a:.0f} {b:.0f}q-2 -7 -6 -11M{a:.0f} {b:.0f}v-13M{a:.0f} {b:.0f}q2 -7 6 -11',c,2.6)
for i,(x,y,w) in enumerate(((330,52,34),(440,150,42),(520,196,46),(590,150,40),(690,130,40),(610,240,36),(780,130,44),(866,120,34),(490,280,40),(740,170,30),(560,320,30),(420,240,26))):dry(x,y,w,i)
TG=(('#4f7d3f','#77a552','#a8cc72'),('#3f6d38','#5f9145','#8fbb5c'),('#5f8a4f','#8bb068','#b9d58a'))
[bush(x,y,r,*TG[i%3]) for i,(x,y,r) in enumerate(((246,36,22),(292,30,26),(338,44,22),(604,96,18),(640,104,22),(786,92,14),(560,270,20),(474,214,16),(872,146,15),(720,214,14),(536,118,12)))]
[bush(x,y,r,'#33593a','#467348','#6a9a5a') for x,y,r in((186,58,18),(660,96,16),(700,104,14))]
# trees in the gap where the stream comes down
for x,y,s,c in((470,446,1.1,2),(420,452,1.35,0),(240,430,2.2,1),(330,440,2.5,0),(280,380,2.1,2),(386,452,1.5,1)):rt(x,y,s,TG[c],'#6a5140')
random.seed(6)
for _ in range(90):x,y=rnd(216,440),rnd(190,400);E(x,y,6,3.6,pick(('#b9d58a','#8fbb5c','#5f9145')),f'transform="rotate({rnd(0,180):.0f} {x:.0f} {y:.0f})"')
# dark crag at the left
crag('M0 34L34 22L74 40L128 58L176 86L204 118L214 170L206 230L202 300L196 380L150 400H0Z',(0,40,214,400),'#5b595c',('#6b696b','#5a585b','#7d7a78','#4a494d','#8d8983','#66605a'),110,30,62,-62,16,3,'#25242a')
L('M204 118L214 170L206 230L202 300L196 380','#2f2e34',5,'opacity=".6"');[bush(x,y,r,*TG[1]) for x,y,r in((20,30,16),(150,76,12),(24,176,13))];dry(70,46,24,30)
# folded rock wall at the right, warm grey, with boulders on top
crag('M506 520L520 470L566 424L600 372L616 300L640 262L690 220L744 206L800 214L852 184L900 178V590H506Z',(500,180,900,600),'#aaa59c',('#c3beb4','#b2ada3','#d5d0c5','#9a958d','#c9b797','#a8a29b'),250,28,64,lambda x,y:-52+(x-600)*.1,9,4,'#4a464a')
[L(d,'#6d6966',4,'opacity=".55"') for d in('M612 330Q700 300 760 240','M600 390Q720 360 800 260','M640 430Q760 400 860 290','M700 470Q800 440 900 340','M560 450Q600 420 640 400')]
[(rock(x,y,r,c),L(f'M{x-r*.6:.0f} {y-r*.1:.0f}q{r*.5:.0f} {-r*.3:.0f} {r:.0f} {-r*.1:.0f}','#3f3c40',2.4,'opacity=".5"')) for x,y,r,c in((622,246,40,'#7c7978'),(676,206,40,'#6d6a6b'),(730,196,30,'#8b8884'),(800,196,24,'#9b9791'))];[rock(x,y,r,c) for x,y,r,c in((598,254,16,'#a19d97'),(640,256,20,'#b3afa6'),(668,248,16,'#94908a'),(700,212,18,'#c3beb4'),(736,204,16,'#a19d97'),(782,204,16,'#b2ada3'),(816,206,15,'#c3beb4'))];dry(612,262,26,45);dry(690,220,26,46);dry(770,206,26,47);dry(560,416,20,42);dry(866,200,24,43)
P('M836 236L886 196L900 206V240L862 262Z','#b5714f');P('M836 236L886 196L892 200L850 244Z','#d08f68')
# footbridge, waterfall of the stream and the stone stairs
GP('M392 470H512V520H392Z','#7f9a5f','#6a8a4f');crag('M392 462L430 446L512 452V478L392 486Z',(390,440,515,490),'#8f8a80',MG,16,16,28,0,16,7)
GP('M446 470q10 14 4 40h22q4 -24 -2 -40Z','#f3fbf4','#cfe6d4');[L(d,'#fff',3) for d in('M452 474q8 14 4 32','M462 474q6 14 3 32')]
R(398,440,120,8,'#5a4334');R(398,418,120,4,'#5a4334');[R(x,418,4,26,'#5a4334') for x in range(398,520,14)];bather(430,438,54,'#2c7fd0','#4a3426',SKIN[1],False,[HIP]);bather(476,438,52,'#d9362b','#c98a4a',SKIN[0],True,[UP])
[(R(536-i*5,506-i*11,52-i*3,11,('#d8c6a2','#c9b48c')[i%2]),R(536-i*5,506-i*11,52-i*3,3.4,'#efe2c4')) for i in range(8)]
# quay round the pool
P('M492 510L560 512L752 548L748 566L556 530L492 526Z','#7d7a70');P('M492 504L560 506L756 542L752 552L558 516L492 512Z','#d3cdbf')
R(626,500,74,7,'#6b4a34');R(626,486,74,6,'#7d5840');[R(x,492,6,34,'#5a3d2c') for x in(632,688)];pot(724,532,.62,('#d9362b','#ff8a7a'),'#8d5a36');bush(644,478,26,*TG[0])
# pale smooth slab at the left
crag('M0 360Q90 352 170 372Q250 392 318 428Q380 462 408 508Q412 540 370 556Q300 580 292 608L0 664Z',(0,360,410,660),'#b9b5ad',('#cbc7be','#bdb9b0','#d9d5cb','#aaa69e','#c4c0b6'),120,44,92,14,8,8,'#5d5a5c')
[L(d,'#75726f',3.4,'opacity=".6"') for d in('M0 420Q120 410 240 450T392 520','M0 480Q120 470 220 505T350 552','M0 540Q110 530 190 560T290 596','M30 380Q140 384 210 410')];[E(x,y,a,b,'#e2dcb0','opacity=".75"') for x,y,a,b in((70,446,15,6),(196,480,17,6),(300,500,13,5),(120,520,16,6),(250,566,14,5),(40,580,15,6))];tufts(150,360,566,590,8,('#6fa03f','#a5b84a'))
# the water, green and still
i='pw';A(f'<defs>{grad(i,(0,"#8fa871"),(.35,"#6d8f4f"),(1,"#4a6b38"))}</defs>');k_=len(o);PW='M392 502L494 502L494 524L556 528L748 564L540 900H0V700L300 636L292 606Q300 580 370 556Q408 542 402 512Z';P(PW,f'url(#{i})')
A(f'<clipPath id="pq"><path d="{PW}"/></clipPath><g clip-path="url(#pq)">');[E(x,y,w,6,c,'opacity=".42"') for x,y,w,c in((330,610,60,'#d9d5cb'),(410,572,40,'#d9d5cb'),(470,590,54,'#c3dba0'),(540,566,60,'#d5d0c5'),(640,580,50,'#d5d0c5'),(600,604,56,'#c3beb4'),(420,632,60,'#c3dba0'),(160,696,90,'#d9d5cb'),(60,730,70,'#cbc7be'),(240,672,60,'#cbc7be'))]
[E(x,y,a,a*.4,c,'opacity=".5"') for x,y,a,c in((60,850,26,'#a5783a'),(140,876,30,'#b98a48'),(240,860,22,'#a5783a'),(40,790,18,'#b98a48'),(400,880,26,'#a5783a'),(480,850,20,'#b98a48'),(120,800,16,'#c49a58'))];ripples(560,880,34,'#dfeec6',x0=0,x1=700);Z()
# trilobites: the animals of the fossils, big enough to climb on
def trilo(x,y,s,r=-8):
    E(x+4*s,y+34*s,120*s,20*s,'#2f4a28','opacity=".4"');G(x,y,s,1,r)
    P('M-122 6Q-126 -34 -70 -42Q20 -56 96 -30Q128 -14 122 8Q110 34 40 40Q-40 48 -92 36Q-120 26 -122 6Z','#a8662c');P('M-122 0Q-126 -38 -70 -46Q20 -60 96 -34Q128 -18 122 2Q110 26 40 32Q-40 40 -92 28Q-120 18 -122 0Z','#e8a856')
    P('M-122 0Q-126 -38 -70 -46Q-46 -50 -30 -51Q-50 -10 -38 35Q-70 34 -92 28Q-120 18 -122 0Z','#f2bd72');L('M-30 -51Q-50 -10 -38 35','#b5722f',5)
    A(f'<clipPath id="tb{len(o)}"><path d="M-122 0Q-126 -38 -70 -46Q20 -60 96 -34Q128 -18 122 2Q110 26 40 32Q-40 40 -92 28Q-120 18 -122 0Z"/></clipPath><g clip-path="url(#tb{len(o)})">')
    [L(f'M{-14+i*17} {-56+abs(i-2)*1.6+i*.9:.0f}Q{-28+i*17} {-8} {-20+i*17+i*.6:.0f} {35-i*2.4:.0f}','#c4803a',4.6) for i in range(8)];Z();L('M-34 -24Q40 -34 112 -18M-38 12Q40 14 112 4','#c4803a',3.6);P('M-34 -24Q40 -34 112 -18L112 4Q40 14 -38 12Q-42 -8 -34 -24Z','#ffe0a6','opacity=".45"')
    [(E(a,b+3,15,11,'#8f4a1f'),E(a,b,15,11,'#c9662b'),E(a-3,b-4,6,3.6,'#f0a868')) for a,b in((-84,-36),(-76,14))];P('M-116 -14Q-108 -36 -72 -40Q-100 -28 -106 -6Z','#fff','opacity=".45"');Z()
    L(f'M{x-150*s:.0f} {y+30*s:.0f}q{14*s:.0f} {-8*s:.0f} {28*s:.0f} 0M{x+118*s:.0f} {y+20*s:.0f}q{14*s:.0f} {-8*s:.0f} {28*s:.0f} 0','#eaf6d6',3)
trilo(262,744,1.1);trilo(604,576,.42,10)
bather(276,706,120,SW[3],'#4a3426',SKIN[1],False,[UP,UPR],water=.42) if 0 else None
# bathers in the water
bather(432,592,104,'#e2418a','#6b3a22',SKIN[0],True,[HOLD,DNR],water=.5,bun=True);bather(524,640,112,'#2c7fd0','#2b2320',SKIN[2],False,[UPR,HIP],water=.5);bather(66,776,120,'#f4b41a','#a5622a',SKIN[0],True,[UP,UPR],water=.5);G(500,712,1);E(0,20,26,6,'#2f4a28','opacity=".35"');C(0,0,22,'#fff');P('M-22 -6Q0 10 22 -6L23 5Q0 22 -23 5Z','#d9362b');C(0,0,22,'none','stroke="#c9d6d9" stroke-width="2"');Z()
swims(440,800,1.15,'#7a4fc0','#4a3426',SKIN[1]);G(140,862,1);E(0,6,54,14,'#2f4a28','opacity=".35"');E(0,-1,52,18,'#ff8a3a');E(0,-5,28,9,'#567a40');[P(f'M{a} -18l12 -1l2 11l-13 1Z','#fff') for a in(-42,-6,28)];Z();bather(140,858,88,'#1b9a8a','#c98a4a',SKIN[0],False,[HIP,HIPR],water=.5,hat='swim');[bather(330,856,96,'#d9362b','#2b2320',SKIN[2],True,[UP],water=.52)]
# stone platform at the left with wooden benches
P('M0 660L290 606L304 624L0 700Z','#d3cdbf');P('M0 700L304 624V638L0 722Z','#8d887c');[L(d,'#a39e92',2.4) for d in('M70 648l8 36','M150 632l10 32','M226 618l12 28')]
def bench(x,y,s):G(x,y,s);E(0,2,48,6,'#000','opacity=".2"');R(-46,-38,92,9,'#8d4a2f');R(-46,-31,92,4,'#5f2f1e');[R(a,-28,9,28,'#6b3826') for a in(-34,25)];R(-28,-16,56,5,'#5f2f1e');Z()
bench(210,634,1.05);G(56,660,1);P('M-30 -8H44L36 10H-38Z','#2c7fd0');[P(f'M{a} -8h9l-8 18h-9Z','#fff') for a in(-14,8,30)];Z();bather(40,664,112,'#7a4fc0','#8a5a2c',SKIN[0],True,[HOLD,HOLDR],hat='straw')
# wooden deck with its dark railing
P('M536 900L742 552H900V900Z','#8a4f38');k=len(o);A(f'<clipPath id="dk{k}"><path d="M536 900L742 552H900V900Z"/></clipPath><g clip-path="url(#dk{k})">');y=552;d=9;i_=0
while y<900:R(500,y,400,d-1.8,('#c08a6a','#b57c5c','#ca9878','#ad7556')[i_%4]);[L(f'M{a:.0f} {y+d*.5:.1f}h{rnd(20,60):.0f}','#8a5238',1.6,'opacity=".4"') for a in(rnd(560,680),rnd(700,860))];y+=d;d*=1.105;i_+=1
Z();L('M536 900L742 552','#6b3826',7)
crag('M762 552L790 510L840 500L900 470V552Z',(760,480,900,552),'#aaa59c',('#c3beb4','#b2ada3','#d5d0c5','#9a958d'),14,24,44,-30,10,11);bush(884,420,54,*TG[0]);bush(868,486,34,*TG[2])
[(R(x,y-h,w,h,'#3f2f2a'),R(x,y-h,w*.35,h,'#6b5148')) for x,y,h,w in((806,566,42,5),(826,590,54,6),(850,622,70,8),(880,664,90,10))];L('M806 526L826 538L850 554L900 590','#3f2f2a',8);L('M806 546L826 564L850 586L900 634','#3f2f2a',5)
# people on the quay and on the deck
bather(668,540,92,'#8a5a2c','#4a3426',SKIN[1],True,[HIP,DNR]);bather(770,574,104,'#2b2b33','#c98a4a',SKIN[0],True,[HOLD,UPR],hat='straw')
G(724,846,1);P('M-64 -22H64L50 30H-86Z','#f4b41a');[P(f'M{a} -22h15l-12 52h-17Z','#d9362b') for a in(-44,-10,24)];Z();person(700,866,176,'#fff','#2c7fd0','#8a5a2c',SKIN[0],skirt=True,arms=[(UP,None),(HOLDR,None)],hat='straw');bather(778,858,128,'#d9362b','#4a3426',SKIN[1],False,[UPR,HIP],hat='cap')
G(846,884,1);E(0,2,44,7,'#000','opacity=".2"');L('M-26 -30Q0 -82 26 -30','#8d5a30',5);C(-14,-34,11,'#d9362b');C(6,-38,12,'#5fae4a');C(20,-32,9,'#f4b41a');P('M-36 -30H36L28 0H-28Z','#c08a4a');[L(f'M{-34+q*2.2} {-22+q*7}H{34-q*2.2}','#8d5a30',2.2) for q in range(4)];R(-38,-33,76,6,'#a5703a','rx="3"');Z()

