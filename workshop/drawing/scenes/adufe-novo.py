# the summer picture of the adufeiras, costume and way of holding the drum corrected from the photo (adufe-outono.png): square drum held up at the shoulder with both hands, long skirts with black bands, black embroidered aprons, dark or white headscarves
start('gold',66,480)
GR='floor'
RIB=('#d9362b','#f4b41a','#1b8a4b','#2c7fd0','#fff')
def adufe(x,y,s,r,edge='#d9362b',seed=1):
    """the square drum: pale skin on both sides, a ribbon along one seam and coloured tufts at the four corners"""
    q=random.Random(seed);G(x,y,s,1,r);R(-22,-20,46,46,'#000','rx="3" opacity=".18"');R(-23,-23,46,46,'#b98f55','rx="3"');R(-22,-22,44,44,'#ecd6a4','rx="2.5"');P('M-22 -22H22L-22 22Z','#f7e7c2','opacity=".7"');E(-4,-3,13,10,'#fff6dd','opacity=".6"');L('M-14 18Q4 14 18 -10','#d9bd84',1.4,'opacity=".8"')
    R(-22,-24,44,4.6,edge);[P(f'M{-20+i*7} -24h3.500l3.500 4.600h-3.500Z','#fff') for i in range(6)]
    for a,b in((-23,-23),(23,-23),(23,23),(-23,23)):
        for i in range(5):t=math.atan2(b,a)+(i-2)*.5;L(f'M{a} {b}q{5*math.cos(t):.1f} {5*math.sin(t):.1f} {10*math.cos(t)+q.uniform(-2,2):.1f} {10*math.sin(t)+q.uniform(-2,2):.1f}',RIB[(i+seed)%5],2.7)
        C(a,b,3,RIB[seed%4])
    Z()
def bloom(x,y,r,c,c2='#f4b41a'):[C(x+r*math.cos(a),y+r*math.sin(a),r*.62,c) for a in(0,1.257,2.513,3.77,5.027)];C(x,y,r*.5,c2)
def adufeira(x,y,h,skirt='#c9302f',scarf='#23232b',shawl='#23232b',ac='#e8812b',side=1,skin=None,edge='#d9362b',seed=1,hair='#4a3426',r=38,sing=True,plain=False,drum=True,fl=('#d9362b','#e2618a')):
    """a singer in the costume of Idanha: long pleated skirt with black bands, black embroidered apron, flowered shawl, headscarf"""
    skin=skin or SKIN[0];q=random.Random(seed);G(x,y,h/150);E(0,0,36,7,'#000','opacity=".22"');E(-11,-2,9,4.500,'#1f1a1c');E(12,-2,9,4.500,'#1f1a1c');R(-14,-14,7,11,'#f3eee4');R(8,-14,7,11,'#f3eee4')
    P('M-19 -78L-35 -11Q0 -5 35 -11L19 -78Z',skirt);[L(f'M{a*.55:.0f} -76L{a} -11','#000',1.500,'opacity=".22"') for a in(-29,-21,-13,-5,5,13,21,29)]
    if not plain:[L(d,'#1f1a22',w) for d,w in(('M-33.500 -18Q0 -12 33.500 -18',3.400),('M-31.500 -25Q0 -19 31.500 -25',2.600))]
    P('M-16 -80H16Q25 -52 19 -34Q0 -25 -19 -34Q-25 -52 -16 -80Z',ac);P('M-15 -80H15Q22.500 -52 17 -35.500Q0 -27.500 -17 -35.500Q-22.500 -52 -15 -80Z','#24222c')
    bloom(0,-44,3.400,fl[0]);bloom(-9,-48,2.500,fl[1]);bloom(9,-48,2.500,fl[1]);L('M-13 -42Q0 -34 13 -42M-4 -38l-4 5M4 -38l4 5','#5fae4a',1.700);[C(a,b,1.200,'#f4b41a') for a,b in((-14,-56),(14,-56),(-6,-58),(6,-58),(0,-54))]
    P('M-21 -72Q-25 -112 -12 -121H12Q25 -112 21 -72Z','#f7f3ea');P('M-21 -72Q-25 -112 -12 -121H-5Q-13 -100 -11 -72Z','#000','opacity=".1"')
    for d in(('M-17 -109Q-34 -96 -25 -80','M17 -109Q36 -100 32 -84') if side>0 else('M17 -109Q34 -96 25 -80','M-17 -109Q-36 -100 -32 -84')) if drum else('M-17 -109Q-30 -92 -8 -82','M17 -109Q30 -92 8 -82'):L(d,'#f7f3ea',12);L(d,'#d9d2c4',2,'opacity=".7"')
    P('M-23 -92Q-29 -112 -12 -123H12Q29 -112 23 -92Q12 -84 0 -72Q-12 -84 -23 -92Z',shawl);[(C(a,b,3,q.choice(fl)),C(a+1,b-1,1.200,'#fff0b0'),E(a+4,b+3,2.600,1.500,'#4a9a4b')) for a,b in((-17,-104),(-10,-96),(-3,-86),(17,-104),(10,-96),(4,-90),(-16,-93),(16,-93))];[L(f'M{a} {b}l{-1 if a<0 else 1} 6',ac,1.500) for a,b in((-22,-91),(-17,-87),(-12,-83),(-7,-78),(0,-72),(7,-78),(12,-83),(17,-87),(22,-91))]
    R(-5,-127,10,11,skin);P('M-17 -128Q-21 -157 0 -158Q21 -157 17 -128L21 -104Q12 -114 0 -113Q-12 -114 -21 -104Z',scarf);E(0,-135,11.800,13.600,skin);P('M-12 -139Q-10 -152 0 -152Q10 -152 12 -139Q5 -147 0 -147T-12 -139Z',hair);[C(a,b,1.700,q.choice(fl)) for a,b in((-14,-146),(-17,-132),(14,-146),(17,-132),(-8,-154),(8,-154),(-18,-116),(18,-116))] if scarf not in('#f7f3ea','#fff') else L('M-15 -146Q-19 -126 -17 -112M15 -146Q19 -126 17 -112','#d9d2c4',1.800)
    C(-4.800,-137,1.700,'#2b2320');C(5.200,-137,1.700,'#2b2320');C(-8,-131,2.400,'#e08a70','opacity=".5"');C(8,-131,2.400,'#e08a70','opacity=".5"')
    if sing:E(.5,-128.500,3.300,2.700,'#7a2a24');E(.5,-127.400,2,1.200,'#d9626a')
    else:L('M-4 -130Q1 -126 5 -130','#9c4a3a',1.800)
    if drum:
        cx,cy=side*23,-88;adufe(cx,cy,1,side*r,edge,seed);a=math.radians(side*r);pt=lambda u,v:(cx+u*math.cos(a)-v*math.sin(a),cy+u*math.sin(a)+v*math.cos(a))
        for u,v,t in((-side*22,9,0),(side*8,23,1)):
            hx,hy=pt(u,v);C(hx,hy,5.200,skin);[L(f'M{hx:.1f} {hy:.1f}L{pt(u*(.62 if not t else 1)+d*(t),v*(1 if not t else .72)+d*(1-t))[0]:.1f} {pt(u*(.62 if not t else 1)+d*(t),v*(1 if not t else .72)+d*(1-t))[1]:.1f}',skin,3.200) for d in(-4,0,4)]
    Z()
def stork(x,y,s,f=1):
    G(x,y,s,f);L('M-30 8L-66 16','#d9442b',3.6);P('M-34 2Q-10 -10 22 -4L30 4Q6 16 -34 8Z','#fff');P('M-6 0Q-20 -30 -62 -44Q-44 -14 -18 6Z','#1f1f26');P('M-6 0Q-16 -22 -40 -32Q-30 -10 -14 4Z','#fff');P('M4 0Q14 -36 58 -52Q42 -18 18 4Z','#1f1f26');P('M4 0Q12 -26 36 -38Q28 -12 14 3Z','#fff');L('M22 0L48 -2','#fff',8);C(50,-3,6,'#fff');P('M54 -6L82 -2L54 0Z','#d9442b');C(51,-4,1.5,'#111');Z()

sun(700,120,46,'#fff8d8','#ffe9a0');pc(150,90,.8,'#fff5e6','#f7cfa8');pc(430,70,.6,'#fff5e6','#f7cfa8');pc(280,190,.5,'#fff5e6','#f7cfa8');pc(840,220,.5,'#fff5e6','#f7cfa8');birds((520,170,1.4),(560,196,1.2),(60,200,1.5),(110,236,1.3),(40,250,1.2));pc(556,66,.56,'#fff5e6','#f7cfa8');pc(690,262,.5,'#fff5e6','#f7cfa8');pc(80,290,.42,'#fff5e6','#f7cfa8');pc(850,90,.5,'#fff5e6','#f7cfa8');pc(520,250,.36,'#fff5e6','#f7cfa8');birds((620,200,1.2));stork(808,216,.95)
ridge(400,24,'#b5a58c',3);ridge(430,14,'#a9b56a',5);[oak(x,468,rnd(.4,.6)) for x in(30,120,820,880)]
XG=('#cfc0a2','#a5957a','#e2d6bc')
def gh(x,y,w,h,roof='#c9603a'):
    R(x,y-h,w,h,XG[0]);R(x,y-h,w*.12,h,XG[1]);bricks(x+w*.12,y-h,w*.88,h,int(w*h/500),XG[1],.6);P(f'M{x-8} {y-h+2}L{x+w*.5} {y-h-w*.26}L{x+w+8} {y-h+2}Z',roof);P(f'M{x-8} {y-h+2}L{x+w*.5} {y-h-w*.26}L{x+w*.38} {y-h+2}Z','#000','opacity=".2"');R(x+w*.14,y-h*.6,w*.2,h*.6,'#7a3b2c');win(x+w*.55,y-h*.76,w*.18,h*.28,'#fff6e2');pot(x+w*.64,y-h*.4,.5)
gh(180,500,150,120);gh(560,500,150,130,'#d5723f');W=('#a89074','#7d684e','#c9b394')
P('M306 500V318L440 262L574 318V500Z','#fffaf0');P('M296 322L440 258L584 322L578 334L440 274L302 334Z',W[0]);P('M296 318L440 254L584 318L580 324L440 262L300 324Z','#c9603a')
for x in(306,386,480,560):R(x-2,326 if x in(306,560) else 296,20,176,W[0]);R(x-2,326 if x in(306,560) else 296,6,176,W[1]);R(x-6,488,28,12,W[2]);R(x-5,324 if x in(306,560) else 294,26,7,W[2])
[(R(x-4,y-4,30,32,W[0]),R(x,y,22,24,'#3a3a44'),L(f'M{x+7} {y}v24M{x+15} {y}v24M{x} {y+8}h22M{x} {y+16}h22','#a89a8a',1.6)) for x in(340,518) for y in(346,430)]
R(412,398,58,102,W[0]);P('M420 500V430A21 21 0 0 1 462 430V500Z','#5a2430');R(440,412,2,88,'#3a141c');R(404,390,74,9,W[2]);P('M404 390Q414 372 430 372M478 390Q468 372 452 372',W[2]);L('M406 388Q412 372 428 370M476 388Q470 372 454 370',W[0],6);R(426,340,30,48,W[0]);R(432,346,18,36,'#3a4a6a');P('M422 342L441 326L460 342Z',W[2]);cross(440,262,1.1,'#7d684e');[pin(x,322,26,8) for x in(306,574)];gh(40,520,130,100,'#d5723f');gh(730,520,150,110)
ground(500,'#dcc79c','#b59a68');[E(rnd(0,900),rnd(516,890),rnd(16,34),rnd(5,10),pick(['#cbb484','#e6d4ac','#bda373'])) for _ in range(90)]
bunting(-10,330,910,330,40,26)
def adu(x,y,s,r,c,d=0):
    G(x,y,s,1,r);R(-34,-34,68,68,'#e8c58a','rx="4"');R(-34,-34,68,68,'none','stroke="#a5703f" stroke-width="7" rx="4"');[C(a,b,7,c) for a,b in((-36,-36),(36,-36),(-36,36),(36,36))]
    [L(f'M{a} {b}q{a*.3} 14 {a*.1} 26',c,4) for a,b in((-38,36),(38,36))]
    if d==0:P('M0 -14l5 9l10 1l-7 7l2 10l-10 -5l-10 5l2 -10l-7 -7l10 -1Z',c)
    else:[C(12*math.cos(a),12*math.sin(a),6,c) for a in(0,1.26,2.5,3.77,5)];C(0,0,5,'#f4b41a')
    Z()
adufeira(146,800,226,'#c9302f','#23232b','#23232b','#e8812b',1,SKIN[0],'#d9362b',7,fl=('#e2618a','#d9362b'))
adufeira(312,840,236,'#e8b23a','#f7f3ea','#23232b','#1b8a4b',1,SKIN[1],'#2c7fd0',2,'#8a5a2c',fl=('#e8812b','#fff'))
adufeira(484,850,242,'#c9302f','#8f2f28','#23232b','#f4b41a',1,SKIN[0],'#1b8a4b',4,fl=('#f4b41a','#e2618a'))
adufeira(654,836,234,'#8a2f5a','#23232b','#23232b','#e2618a',1,SKIN[2],'#d9362b',5,fl=('#e2618a','#f58ab0'))
adufeira(800,800,222,'#d9553f','#3a5a3f','#23232b','#e8812b',1,SKIN[1],'#2c7fd0',6,'#b9b4ad',fl=('#d9362b','#f4b41a'))
for x,y in((230,600),(420,590),(600,600),(760,580)):L(f'M{x} {y}v-28l18 -6v28','#8a2f5a',4);E(x-5,y,8,5.500,'#8a2f5a');E(x+13,y-6,8,5.500,'#8a2f5a')
person(60,650,100,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[0],arms=[(HOLD,None),(HOLDR,None)],hat='cap');person(880,650,100,'#e2618a','#fff','#6b3f22',SKIN[1],skirt=True,arms=[(HOLD,None),(HOLDR,None)]);cat(410,890,.9)
