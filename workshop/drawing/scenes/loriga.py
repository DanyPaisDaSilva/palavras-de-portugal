# from the photo: the stepped pools in the river seen from downstream; granite hut with red roof at the left, one huge round boulder in the middle, low curved walls of rounded pale stones, wooded slope at the right, bare rocky mountain behind
start('blue',301,330)
GR='grass';SK=1
sun(560,84,34);pc(392,52,.5);pc(690,44,.46);birds((470,128,1),(500,146,.8))
# bare mountain
GP('M0 300H900V900H0Z','#cfc88c','#93b858')
P('M0 128L46 92L110 78L170 40L236 30L300 62L356 78L420 132L480 168L560 200V470H0Z','#a3a58f');P('M170 40L236 30L300 62L356 78L420 132L480 168L560 200V260Q420 220 330 170T170 40Z','#8d907c')
random.seed(12)
for _ in range(62):
    x=rnd(0,470);y=rnd(100+max(0,x-250)*.42,290);k=rnd(8,20);P(f'M{x:.0f} {y:.0f}l{k:.0f} {-k*.7:.0f}l{k*1.1:.0f} {k*.35:.0f}l{k*.5:.0f} {k*.7:.0f}Z',pick(('#c3c0ae','#b5b3a0','#7d806c')))
[bush(x,y,r,'#5f8a4a','#7ba653','#9cc06a') for x,y,r in((30,190,15),(96,222,18),(180,190,13),(260,214,15),(330,232,17),(140,152,10),(232,128,10),(390,226,14),(60,140,9))]
# wooded slope at the right: rich green crowns, dark pines
for x,y,r,c in((520,250,30,0),(566,214,34,1),(610,180,36,2),(664,150,38,0),(716,120,42,1),(780,92,46,2),(850,66,52,0),(890,120,50,1),(540,296,32,1),(592,268,36,2),(640,232,40,0),(698,204,42,1),(760,176,46,2),(822,150,50,0),(892,196,50,1),(604,318,32,0),(652,296,36,1),(706,276,42,2),(764,250,44,0),(826,226,48,1),(884,268,50,2),(726,334,34,1),(790,316,42,0),(852,316,44,1)):
    bush(x,y,r*1.15,*(('#2a6b39','#3f8a45','#79b752'),('#34793c','#53a04b','#96c95c'),('#225c35','#357a41','#62a54c'))[c])
[bush(x,y,r,'#34793c','#53a04b','#96c95c') for x,y,r in((654,336,16),(690,338,18),(730,336,20),(846,340,22),(890,342,20),(620,334,14))];[tree(x,y,w,h,'#1c4b34','#2c6a47') for x,y,w,h in((806,330,86,210),(676,320,66,150))]
# left slope: dry golden grass in terraces with stone walls, a second hut higher up
P('M0 262Q130 244 250 276Q340 300 420 306V470H0Z','#d9c983');P('M0 262Q130 244 250 276Q340 300 420 306V322Q330 316 240 292Q120 262 0 282Z','#8fae55')
for y0,x1 in((306,230),(334,330)):
    for x in range(-6,x1,17):rock(x,y0+x*.05+rnd(-2,2),rnd(8,11),pick(('#b8b1a3','#a39c8e','#cdc6b8')))
G(30,268,1);poly(((0,0),(0,-28),(46,-22),(46,2)),'#b3aa9c');poly(((46,2),(46,-22),(62,-26),(62,-2)),'#8a8174');poly(((-5,-27),(14,-40),(66,-31),(48,-19)),'#cf5a3a');R(18,-14,9,14,'#4a3a30');Z()
[rt(x,y,s) for x,y,s in((286,330,.62),(330,336,.7),(232,316,.52))];bush(130,300,15,'#4f8a45','#6fa94e','#9cc95f');bush(400,336,24,'#3f7f42','#5da04b','#8fc45a')
# upper pool behind its pale weir
GP('M190 372Q300 352 440 366V412H176Z','#9fd9dc','#4fa3a8');ripples(374,402,7,'#e9fbf8',x0=200,x1=400)
SW=['#e2418a','#f4b41a','#2c7fd0','#d9362b','#7a4fc0','#1b9a8a']
def bather(x,y,h,suit='#e2418a',hair='#4a3426',skin=None,girl=True,arms=None,hat=None,f=1,bun=False,shirt=None,water=None):
    """a person in a swimsuit; water = share of the body hidden under the water, y is then the water line"""
    skin=skin or SKIN[0];k=len(o)
    if water:E(x,y+1,h*.27,h*.05,'#2f7f86','opacity=".35"');A(f'<clipPath id="w{k}"><rect x="{x-h}" y="{y-2*h}" width="{2*h}" height="{2*h}"/></clipPath><g clip-path="url(#w{k})">')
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
    if water:Z();E(x,y+1,h*.25,h*.042,'none','stroke="#eafbf6" stroke-width="2.4"');E(x,y+3,h*.36,h*.07,'none','stroke="#eafbf6" stroke-width="1.6" opacity=".6"')
[bather(x,y,h,SW[i],girl=g,water=.45,arms=a,skin=SKIN[i%3],hair=hr) for x,y,h,i,g,a,hr in((262,394,62,0,True,[HIP],'#4a3426'),(300,398,60,2,False,[HIPR],'#2b2320'),(352,392,64,3,True,[UP],'#a5622a'))]
R(170,404,268,26,'#e6e1d4');[R(170+i*13.4,404,2,26,'#c2bba9') for i in range(21)];R(166,400,276,7,'#f3efe4');R(170,430,268,16,'#7d7768');[P(f'M{x} 407q3 12 0 24h9q3 -12 0 -24Z','#eafbf6','opacity=".85"') for x in(212,300,384)]
# granite hut with a sloping red roof
def gr(ps,n,c=('#b5ada0','#968e80','#cbc4b7'),seed=1):
    poly(ps,c[0]);r=random.Random(seed);k=len(o);A(f'<clipPath id="g{k}"><path d="M{"L".join(f"{a} {b}" for a,b in ps)}Z"/></clipPath><g clip-path="url(#g{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps]
    for _ in range(n):x,y=r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys));w=r.uniform(12,24);R(x-w/2,y-5,w,r.uniform(7,11),r.choice(c[1:]),'rx="3"')
    Z()
gr(((40,446),(40,352),(136,360),(136,452)),60);gr(((136,452),(136,360),(188,346),(188,436)),24,('#968e80','#7d7567','#aaa294'),2);P('M26 354L70 322L202 332L190 350L138 366Z','#cf5236');P('M138 366L202 332L190 350Z','#a83c26');[L(f'M{34+i*15:.0f} {354+i*1.6:.0f}L{77+i*16:.0f} {323+i*1.2:.0f}','#a83c26',2.6,'opacity=".7"') for i in range(8)];R(64,392,28,56,'#5a4334');R(64,392,28,5,'#cbc4b7');R(108,392,18,18,'#3f3a38');bush(18,446,24,'#2f7a3f','#4c9c45','#86c052')
# beach at the right with grass, hut, tent and parasols
P('M560 330H900V440H560Z','#8fb552');GP('M560 398Q700 372 900 380V900H700Q640 640 560 520Z','#e0cf92','#cdb878');P('M560 380Q700 356 900 366V408Q760 396 640 424Q600 440 560 430Z','#a5c25c')
[bush(x,y,r,*c) for x,y,r,c in((584,336,17,('#2a6b39','#3f8a45','#79b752')),(622,340,14,('#34793c','#53a04b','#96c95c')),(660,338,17,('#2a6b39','#3f8a45','#79b752')),(704,336,15,('#34793c','#53a04b','#96c95c')),(742,336,16,('#2a6b39','#3f8a45','#79b752')),(850,342,18,('#34793c','#53a04b','#96c95c')),(890,346,20,('#2a6b39','#3f8a45','#79b752')))];G(790,404,.95);R(-34,-54,68,54,'#5a4334');[L(f'M{-34+i*11} -54V0','#46332a',2) for i in range(1,6)];P('M-44 -52L-30 -76H30L44 -52Z','#4a4a50');R(-20,-40,40,22,'#f3dfb0');R(-24,-18,48,6,'#8d5a36');C(-8,-26,5,'#f08a1c');C(6,-26,5,'#d9362b');Z()
def parasol(x,y,s,c,c2='#fff',r=-8):G(x,y,s,1,r);R(-2,-96,4,96,'#f3efe4');P('M-54 -74Q-46 -114 0 -118Q46 -114 54 -74Q0 -86 -54 -74Z',c);P('M-20 -80Q-18 -110 0 -118Q18 -110 20 -80Q0 -84 -20 -80Z',c2);C(0,-120,4,c);Z()
def towel(x,y,w,c,c2,r=0):G(x,y,1,1,r);P(f'M{-w/2} -8H{w/2+8}L{w/2} 10H{-w/2-8}Z',c);[P(f'M{-w/2+i*w/4} -8h{w/9:.0f}l-8 18h{-w/9:.0f}Z',c2) for i in range(1,4)];Z()
parasol(700,452,.86,'#d9362b',r=-4);parasol(862,470,.72,'#2c7fd0','#f4b41a',4);towel(700,464,66,'#2c7fd0','#fff',-3);bather(752,482,96,'#1b9a8a','#2b2320',SKIN[2],False,[UPR,HIP]);bather(796,488,72,'#e2418a','#a5622a',SKIN[0],True,[UP]);towel(856,494,66,'#f4b41a','#d9362b',2)
# the huge boulder
P('M356 520Q344 470 366 430Q372 330 432 306Q520 284 590 306Q646 330 648 400Q650 458 616 498L596 520Z','#6f6d6b');P('M356 520Q344 470 366 430Q372 330 432 306Q520 284 590 306Q646 330 648 400Q560 350 470 372Q410 392 404 460L420 520Z','#a6a39e');P('M394 352Q440 300 520 298Q590 300 622 344Q560 316 492 326Q430 336 394 352Z','#c9c6c0')
[L(d,'#57555a',7,'opacity=".55"') for d in('M470 382Q462 440 474 500','M520 372Q516 440 530 506','M566 372Q572 430 564 500','M608 384Q616 440 600 490')];[E(x,y,a,b,'#d6d3bb','opacity=".7"') for x,y,a,b in((420,392,12,8),(394,452,9,14),(462,340,15,6),(552,322,18,6),(500,452,10,14),(588,440,9,12),(438,484,12,8))];[E(x,y,a,b,'#8fa552') for x,y,a,b in((548,304,26,6),(604,334,12,6))]
bush(684,520,26,'#2f7a3f','#4c9c45','#86c052');bush(338,506,20,'#3a8a3f','#5dad48','#9ccf5a')
# big stones at the foot, then the middle pool
GP('M196 446H236Q230 474 250 492T262 536H214Q220 508 202 490T196 446Z','#dff5f2','#a9dfd0');[L(d,'#fff',4) for d in('M206 452Q206 476 222 492T232 530','M224 452Q222 476 238 494T250 528')];G(0,0);[rock(x,y,r,c) for x,y,r,c in((60,520,58,'#b3aea4'),(150,524,38,'#cfc9bd'),(178,498,26,'#bdb7ab'),(300,520,40,'#d6d0c4'),(12,560,40,'#9f998d'),(108,556,28,'#c5bfb3'))];Z();bush(268,476,15,'#3a8a3f','#5dad48','#9ccf5a');bush(104,470,15,'#2f7a3f','#4c9c45','#86c052')
GP('M176 560Q240 520 380 520Q560 512 676 528Q720 560 690 604H200Z','#a9dfd0','#4fa894');ripples(532,590,12,'#edfdf6',x0=220,x1=650)
bather(306,566,92,'#d9362b','#4a3426',SKIN[1],False,[UP,UPR],water=.5);bather(420,560,96,'#7a4fc0','#c98a4a',SKIN[0],True,[HOLD,HIPR],water=.42,bun=True);bather(478,570,74,'#f4b41a','#4a3426',SKIN[0],False,[HIP],water=.38,hat='swim')
G(588,566,1);E(0,2,40,12,'#2f7f86','opacity=".3"');E(0,-3,38,13,'#ff8a3a');E(0,-6,20,6,'#4fa894');[P(f'M{a} -15l9 -1l2 9l-10 1Z','#fff') for a in(-30,-4,20)];Z()
random.seed(31)
def cob(x,y,r,c):
    q=rnd(-14,14);t=f'transform="rotate({q:.0f} {x:.0f} {y:.0f})"';E(x,y,r*1.12,r*.86,'#6f6a5e',t);E(x,y-1.5,r*1.04,r*.76,c,t);E(x-r*.25,y-r*.34,r*.5,r*.22,'#fff','opacity=".5" '+t)
def cobbles(pts,r0,r1,n,rows=2):
    """low wall of rounded pale stones along a line"""
    seg=[math.hypot(c-a,d-b) for (a,b),(c,d) in zip(pts,pts[1:])];tot=sum(seg)
    for j in range(rows):
        for i in range(n):
            q=(i+.5*(j%2))/n*tot;k=0
            while k<len(seg)-1 and q>seg[k]:q-=seg[k];k+=1
            t=q/seg[k];x=pts[k][0]+(pts[k+1][0]-pts[k][0])*t;y=pts[k][1]+(pts[k+1][1]-pts[k][1])*t+j*r1*.9;cob(x,y,rnd(r0,r1)*.8,pick(('#e6e0d3','#d3ccbe','#c0b9ab','#efeae0','#b0a99c','#d9cdb8')))
P('M196 584Q300 640 480 612T704 588V640H220Z','#8d8678');cobbles([(186,590),(260,606),(360,612),(480,604),(600,592),(704,588)],13,18,25,2)
# lower pool, the big one
P('M170 640Q200 612 340 636T700 610Q752 660 834 716Q850 770 742 808Q600 862 430 838Q250 790 170 640Z','#8d8678');GP('M192 648Q220 628 346 648T690 624Q740 676 812 722Q824 762 730 792Q596 844 440 820Q268 776 192 648Z','#9fdccb','#2f8f8f')
[E(x,y,a,a*.4,c,'opacity=".45"') for x,y,a,c in((300,690,14,'#d6cfb0'),(360,740,18,'#c2bb9c'),(520,790,20,'#d6cfb0'),(640,770,16,'#c2bb9c'),(700,700,15,'#d6cfb0'),(450,680,12,'#d6cfb0'),(580,700,13,'#c2bb9c'),(420,790,14,'#e6e0c4'))];ripples(660,800,20,'#e4fbf4',x0=280,x1=740)
bather(330,706,120,'#2c7fd0','#4a3426',SKIN[2],False,[UPR,HIP],water=.5);bather(420,744,92,'#e2418a','#c98a4a',SKIN[0],True,[UP,UPR],water=.5,bun=True);C(484,704,21,'#fff');P('M464 698Q484 712 504 698L505 708Q484 724 463 708Z','#d9362b');C(484,704,21,'none','stroke="#c9d6d9" stroke-width="2"');bather(560,716,112,'#f4b41a','#b9b4ad',SKIN[1],True,[HOLD,HOLDR],water=.42,hat='straw')
def swims(x,y,s,c,hair,skin,f=1):G(x,y,s,f);E(0,4,62,11,'#1f6f74','opacity=".3"');P('M-60 2Q-20 -12 20 -8L18 6Q-20 10 -60 2Z',skin);P('M-44 0Q-22 -10 -8 -10L-10 6Q-28 8 -44 0Z',c);L('M18 -4Q40 -30 62 -4',skin,9);C(30,-16,14,skin);P('M16 -14Q14 -32 32 -31Q46 -28 44 -16Q32 -24 16 -14Z',hair);C(36,-16,1.8,'#2b2320');L('M34 -9q5 3 8 -1','#9c4a3a',1.8);L('M-72 6q14 -8 28 0t28 0t28 0t28 0','#f0fffa',3.4);Z()
swims(612,784,1.05,'#1b9a8a','#4a3426',SKIN[0])
G(706,742,1);E(0,4,50,12,'#1f6f74','opacity=".3"');E(0,-6,52,13,'#f4b41a');E(-10,-9,34,7,'#ffd75a');Z();G(700,738,.62);P('M-50 -6Q-20 -20 30 -14L28 0Q-20 4 -50 -6Z',SKIN[0]);P('M-34 -10Q-16 -18 0 -17L-2 0Q-20 0 -34 -10Z','#d9362b');C(42,-20,14,SKIN[0]);P('M28 -18Q26 -36 44 -35Q58 -32 56 -20Q44 -28 28 -18Z','#8a5a2c');C(48,-20,1.8,'#2b2320');Z()
# right bank: the sign post with two arrows, wooden railing, people drying
G(852,650,1);R(-4,-130,8,130,'#8d5a36');P('M-46 -128H20L32 -117L20 -106H-46Z','#fff');P('M-46 -128H20L32 -117L20 -106H-46Z','none','stroke="#2c7fd0" stroke-width="4"');P('M46 -100H-14L-26 -89L-14 -78H46Z','#2c7fd0');E(0,1,16,5,'#000','opacity=".2"');Z()
person(768,634,136,'#f4b41a','#5f8fc0','#4a3426',SKIN[1],arms=[(HOLD,None),(DNR,None)],hat='cap');bush(708,556,14,'#2f7a3f','#4c9c45','#86c052')
cobbles([(712,620),(764,668),(836,712),(846,764),(748,800)],12,16,20,1)
P('M900 690Q860 760 760 820Q690 860 640 900H900Z','#a5c25c');tufts(760,890,800,890,20);[(R(x,y-52,10,56,'#8d5a36'),R(x,y-52,4,56,'#6b4028')) for x,y in((884,770),(818,822),(744,868))];L('M900 712L822 778L744 830L690 862','#a5703f',9);L('M900 742L822 806L744 856','#a5703f',7)
person(858,884,120,'#fff','#2c7fd0','#8a5a2c',SKIN[0],skirt=True,arms=[(HOLD,None),(UP,None)],hat='straw')
# outer wall and the bank with the big green bush, basket, towel and a dragonfly
cobbles([(176,664),(236,752),(320,808),(436,846),(580,858),(700,826)],14,20,34,2)
P('M0 610Q90 580 160 640Q220 760 330 830Q480 880 660 880V900H0Z','#93b858');[rock(x,y,r,c) for x,y,r,c in((30,626,34,'#c9c3b7'),(262,846,30,'#d6d0c4'),(330,874,26,'#bdb7ab'),(206,884,30,'#c9c3b7'),(404,888,22,'#d6d0c4'),(150,650,24,'#d6d0c4'))]
bush(92,732,84,'#2a6b39','#3f8a45','#79b752');random.seed(8);[E(92+80*q*math.cos(a),716+80*q*math.sin(a),7,4,pick(('#a5d868','#5fae4a','#8fcf5a')),f'transform="rotate({rnd(0,180):.0f} {92+80*q*math.cos(a):.0f} {716+80*q*math.sin(a):.0f})"') for a,q in[(rnd(0,6.28),math.sqrt(random.random())) for _ in range(60)]]
tufts(10,300,850,896,26);daisies(20,180,850,892,12,('#fff','#ffd23f'),6);towel(486,884,110,'#e2418a','#ffd23f',-4)
G(586,888,1);E(0,2,40,7,'#000','opacity=".2"');L('M-26 -30Q0 -82 26 -30','#8d5a30',5);C(-14,-34,11,'#d9362b');C(6,-38,12,'#f4b41a');C(20,-32,9,'#5fae4a');P('M-36 -30H36L28 0H-28Z','#c08a4a');[L(f'M{-34+i*2.2} {-22+i*7}H{34-i*2.2}','#8d5a30',2.2) for i in range(4)];R(-38,-33,76,6,'#a5703a','rx="3"');Z()
G(196,828,1.25,1,-30);L('M-30 0H20','#1b6fa8',4);[E(a,b,16,4.5,'#d5f0f7',f'stroke="#8fc7d9" stroke-width="1" transform="rotate({r} {a} {b})"') for a,b,r in((-2,-14,70),(12,-14,110),(-2,14,-70),(12,14,-110))];C(24,0,5,'#0f4f7a');Z()
