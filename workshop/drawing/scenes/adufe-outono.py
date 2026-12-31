# from the photo: the Adufeiras singing in the hall with the rough granite wall, big square drums held up at the shoulder, red and yellow skirts with black bands, black aprons, flowered shawls; the microphone for the recording
skyf('falldusk',314,100);GR='floor';IN=1;SK=2;FALL=False
def rubble(ps,cs,seed=1,row=11,mortar='#5f4a35',sk=0):
    """rubble wall of small rounded stones inside the outline ps; sk leans the rows"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,mortar);A(f'<clipPath id="u{k}"><path d="{d}"/></clipPath><g clip-path="url(#u{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];b=min(ys)-abs(sk)*(max(xs)-min(xs))-6
    while b<max(ys)+abs(sk)*(max(xs)-min(xs))+6:
        h=row*r.uniform(.8,1.25);a=min(xs)-r.uniform(0,14)
        while a<max(xs):w=row*r.uniform(1.1,2.5);R(a,b+(a-xs[0])*sk,w-1.8,h-1.8,r.choice(cs),f'rx="{row*.32:.1f}"');a+=w
        b+=h
    Z()
def lerp(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def troof(a,b,c,d,n=12,m=5,cs=('#cf5f3a','#d9703f','#c2502f','#e08a58'),ln='#8f3a22',seed=1):
    """tiled roof: ridge a-b, eaves d-c"""
    r=random.Random(seed);poly((a,b,c,d),cs[0])
    for i in range(n):
        for j in range(m):
            p=lerp(lerp(a,b,i/n),lerp(d,c,i/n),j/m);q=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),j/m);s=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),(j+1)/m);t=lerp(lerp(a,b,i/n),lerp(d,c,i/n),(j+1)/m)
            P(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{s[0]:.1f} {s[1]:.1f}L{t[0]:.1f} {t[1]:.1f}Z',r.choice(cs));L(f'M{t[0]:.1f} {t[1]:.1f}L{s[0]:.1f} {s[1]:.1f}',ln,1.6,'opacity=".55"')
    for i in range(n+1):p=lerp(a,b,i/n);q=lerp(d,c,i/n);L(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}',ln,2.2,'opacity=".7"')
    L(f'M{a[0]} {a[1]}L{b[0]} {b[1]}','#e8a37a',5);L(f'M{d[0]} {d[1]}L{c[0]} {c[1]}','#7a2f1c',3)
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
GRN=('#d9b878','#c9a463','#e6cb92','#b8934f','#cfae72','#a98548','#dcc08a','#c29a5a')
rubble(((0,0),(900,0),(900,640),(0,640)),GRN,8,40,'#8f7040');random.seed(3)
for _ in range(240):x,y=rnd(0,900),rnd(0,620);E(x,y,rnd(2,8),rnd(1.5,3.5),pick(('#8f7040','#f2dfb2','#a5814a')),'opacity=".55"')
for x in(300,640):[C(x,40,r,'#fff0b0',f'opacity="{a}"') for r,a in((210,.12),(140,.16),(80,.2))]
# ceiling beams, lamps
R(0,0,900,18,'#5a3823');R(0,16,900,5,'#3f2617');[R(x,0,24,40,'#6b4329') for x in(20,210,430,650,850)];[R(x,0,8,40,'#4a2d1b') for x in(20,210,430,650,850)]
for x in(300,640):L(f'M{x} 20V44','#2b2b33',3);P(f'M{x-24} 66Q{x-20} 44 {x} 42Q{x+20} 44 {x+24} 66Z','#2f3a44');E(x,67,20,7,'#fff6cf')
# window with the golden trees of November outside
R(66,64,150,168,'#a98548');R(74,72,134,152,'#6b4329');k=len(o);A(f'<clipPath id="wn{k}"><rect x="82" y="80" width="118" height="136"/></clipPath><g clip-path="url(#wn{k})">');R(82,80,118,136,'#f5b07a');R(82,80,118,44,'#c98fb0');C(168,120,16,'#fff0c0');P('M82 190Q120 160 200 184V220H82Z','#8a8a45');ft(112,204,.82,'orange');ft(160,206,.66,'gold');ft(192,208,.6,'red');[leaf(x,y,.7) for x,y in((132,110),(150,140),(186,150),(98,132))];Z();R(138,80,6,136,'#6b4329');R(82,140,118,6,'#6b4329');R(56,224,170,12,'#d9b684');pumpkin(100,226,.62);pumpkin(180,226,.5,('#a9b03f','#c9c95f','#e0dc8a'))
# straw collar, corn and peppers on the wall, shelf with jugs
E(420,120,36,46,'#c99a4a');E(420,122,19,28,'#a98548');[L(f'M{420+34*math.cos(a):.0f} {120+44*math.sin(a):.0f}L{420+19*math.cos(a+.3):.0f} {122+28*math.sin(a+.3):.0f}','#8d6428',3.4) for a in[i*.42 for i in range(15)]];L('M420 74V54','#5a3a2a',4)
L('M516 52V66','#5a3a2a',4);[corncob(516+a,140+b,1.15,r_) for a,b,r_ in((-20,-22,14),(20,-22,-14),(0,-14,0),(-12,14,8),(13,14,-8))]
L('M566 56V72','#5a3a2a',3);[P(f'M{566+a-6} {74+b}Q{566+a-10} {104+b} {566+a} {130+b}Q{566+a+10} {104+b} {566+a+6} {74+b}Z',c) for a,b,c in((-12,10,'#b5302a'),(10,6,'#c9452f'),(0,34,'#8f2a24'),(14,44,'#d9553a'))]
R(706,150,176,11,'#6b4329');R(706,161,176,4,'#3f2617');[P(f'M{x} 161l8 22h6l-4 -22Z','#4a2d1b') for x in(722,850)]
def jug(x,y,s,c='#c9693f'):G(x,y,s);P('M-13 0Q-28 -26 -10 -46V-60H10V-46Q28 -26 13 0Z',c);P('M-13 0Q-28 -26 -10 -46V-60H-3V-46Q-16 -26 -5 0Z','#000','opacity=".18"');R(-13,-64,26,6,c);L('M12 -54Q32 -48 18 -28',c,5);L('M-18 -26Q0 -20 18 -26','#f0d2ae',2.6);Z()
jug(736,150,1.05);jug(790,150,.8,'#8f4a2c');jug(842,150,1.1,'#d98a55')
# iron candle stand at the left, as in the hall
L('M40 640V250','#3a2a24',9);L('M40 420Q4 400 10 360M40 420Q78 400 72 352M40 340Q14 324 18 292M40 250V236','#3a2a24',6)
for x,y in((10,352),(72,344),(18,286),(40,234)):R(x-10,y,20,5,'#3a2a24');R(x-7,y-24,14,24,'#fff0cf');P(f'M{x} {y-46}Q{x+8} {y-32} {x} {y-26}Q{x-8} {y-32} {x} {y-46}Z','#f7a93a');C(x,y-32,16,'#ffe08a','opacity=".35"')
# wooden stage, stone floor
ground(596,'#b5814f','#8a5a36',690);[L(f'M0 {y}H900','#6b4329',2.4,'opacity=".7"') for y in(612,630,652,676)];R(0,688,900,18,'#6b4329');R(0,688,900,4,'#d9a36b')
ground(706,'#cdb288','#a98a5e');q=706;d=30
while q<900:
    x=-rnd(0,60);R(0,q,900,3,'#8f7349')
    while x<900:w=rnd(80,150)*(q/800);R(x,q,3,d,'#8f7349');E(x+w*.5,q+d*.5,w*.28,d*.2,pick(('#dcc59c','#b99a6b')),'opacity=".7"');x+=w
    q+=d;d*=1.35
# second row on the stage: a man in the black hat with flowers, singers
def cantor(x,y,h):
    person(x,y,h,'#f7f3ea','#4a3226','#5a4a40',SKIN[1],arms=[('M-17 -109Q-34 -96 -25 -80',None),('M17 -109Q36 -100 32 -84',None)],hat='wide',vest='#7a2f35',beard=None,neck='#c9302f');G(x,y,h/150);[C(a,-154+b,3.4,c) for a,b,c in((10,0,'#d9362b'),(16,-3,'#fff'),(13,-7,'#f4b41a'))];adufe(25,-86,1,38,'#c9302f',3);[C(a,b,5.2,SKIN[1]) for a,b in((2,-92),(16,-62))];Z()
cantor(96,680,372)
adufeira(264,676,356,'#4a3a6a','#f7f3ea','#2f3a55','#8fb6ef',1,SKIN[0],'#2c7fd0',2,'#b9b4ad',plain=True,fl=('#8fb6ef','#fff'))
adufeira(430,680,368,'#c9302f','#23232b','#6a1f2f','#f4b41a',1,SKIN[1],'#d9362b',4)
adufeira(594,676,352,'#e0a83a','#5a2f2a','#23232b','#1b8a4b',1,SKIN[2],'#1b8a4b',5,fl=('#f4b41a','#e2618a'))
adufeira(752,680,366,'#8a2f5a','#23232b','#4a2a3a','#e2618a',1,SKIN[0],'#d9362b',6,'#b9b4ad')
# first row
adufeira(196,846,404,'#c9302f','#23232b','#23232b','#e8812b',1,SKIN[0],'#d9362b',7,fl=('#e2618a','#d9362b'))
adufeira(376,856,410,'#d9553f','#8f2f28','#23232b','#f4b41a',1,SKIN[1],'#2c7fd0',8,'#8a5a2c',fl=('#f4b41a','#fff'))
adufeira(556,856,408,'#e8b23a','#3a5a3f','#23232b','#d9362b',1,SKIN[0],'#d9362b',9,fl=('#e8812b','#e2618a'))
adufeira(736,846,404,'#b5281f','#4a3a2a','#1f3a34','#e8812b',1,SKIN[1],'#1b8a4b',10,'#b9b4ad',fl=('#d9362b','#f58ab0'))
# microphone for the record, basket of chestnuts, brazier with the cat, small singer
def mic(x,y,h):E(x,y,26,6,'#2b2b33');L(f'M{x} {y}V{y-h}L{x+16} {y-h-20}','#3a3a44',5);G(x+20,y-h-28,1,1,40);R(-6,-4,12,30,'#2b2b33','rx="5"');E(0,-10,11,13,'#9aa0a6');[L(f'M-9 {-14+i*4}H9','#5d6268',1.6) for i in range(3)];Z()
mic(464,884,170)
adufeira(60,890,250,'#e8b23a','#c9302f','#23232b','#1b8a4b',1,SKIN[0],'#2c7fd0',12,'#6b3a22',sing=False)
basket(300,896,1.15,'chestnuts');G(676,892,1);P('M-44 -26H44L30 0H-30Z','#4a4a50');R(-48,-32,96,9,'#6a6a72','rx="4"');[C(-32+i*9,-34-(i%2)*5,7,('#e8622a','#f7a93a','#5f2f1a')[i%3]) for i in range(8)];Z();smoke(676,850,70,16,.4);cat(858,892,1.02);burr(364,888,.9);nut(388,894,1,20);nut(560,894,1,-20);burr(586,888,.8)
