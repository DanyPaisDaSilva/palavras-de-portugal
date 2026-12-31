# from the photos: stripped cork oak seen from below at the left (smooth red-brown trunk, sharp edge where the thick rough cork begins, crooked branches), behind it round oaks far apart on red earth, each on a green circle; black pigs eat the fallen acorns
skyf('fall',681,440);GR='grass';SK=2;FALL=False
def cirrus(x,y,w,n,seed):
    r=random.Random(seed)
    for i in range(n):a=x+r.uniform(-w*.3,w*.3);b=y+i*7-n*3.5;l=w*r.uniform(.5,1);P(f'M{a-l/2:.0f} {b+l*.1:.0f}Q{a:.0f} {b-r.uniform(4,16):.0f} {a+l/2:.0f} {b-l*.13:.0f}Q{a+l*.1:.0f} {b+4:.0f} {a-l/2:.0f} {b+l*.1:.0f}Z','#fff',f'opacity="{r.uniform(.55,.9):.2f}"')
cirrus(640,232,380,9,3);cirrus(820,170,240,6,5);cirrus(500,310,300,6,7);cirrus(800,318,260,5,9);cirrus(120,310,240,6,11)
vee(712,236,1.35,11,'#3a4a5e',-1);birds((560,270,1.1),(590,292,.9));birds((840,262,1.2),(866,286,1))
# far line of trees, white farmhouse with a blue band, stacks of cork
DG=('#2f4a2c','#3f5d38','#527243','#6f8a4e')
P('M0 392Q300 372 560 384T900 378V460H0Z','#6f7f4a');woods(396,130,10,22,10,0,900,DG)
GP('M0 412Q200 402 460 410T900 402V700H0Z','#d98450','#b9562c')
def otr(x,y,s,seed,strip=False):
    r=random.Random(seed);E(x+4*s,y+2*s,92*s,17*s,'#8f9a45');E(x+10*s,y+3*s,66*s,10*s,'#5f6a2f','opacity=".6"');c='#a5482c' if strip else '#6a5648'
    P(f'M{x-11*s} {y}Q{x-5*s} {y-26*s} {x-10*s} {y-44*s}L{x-46*s} {y-74*s}L{x-38*s} {y-82*s}L{x-2*s} {y-56*s}L{x+34*s} {y-84*s}L{x+42*s} {y-76*s}L{x+10*s} {y-42*s}Q{x+6*s} {y-24*s} {x+13*s} {y}Z','#6a5648')
    if strip:P(f'M{x-11*s} {y}Q{x-5*s} {y-26*s} {x-10*s} {y-44*s}H{x+10*s}Q{x+6*s} {y-24*s} {x+13*s} {y}Z',c);P(f'M{x-11*s} {y}Q{x-5*s} {y-26*s} {x-10*s} {y-44*s}H{x-3*s}Q{x+1*s} {y-24*s} {x-2*s} {y}Z','#7a3020')
    for q,n,k,dy in((DG[0],30,22,0),(DG[1],28,20,-6),(DG[2],20,16,-13),(DG[3],11,10,-20)):
        for _ in range(n):a=r.uniform(0,6.28);d=math.sqrt(r.random());u=88*s*d*math.cos(a);v=46*s*d*math.sin(a);v=min(v,20*s+r.uniform(0,10)*s);C(x+u+(6*s if dy else 0),y-108*s+v+dy*s,k*s*r.uniform(.7,1.1),q)
house(4,452,116,36,'#fffdf6','#d0613c',n=4,rows=1,band='#2f6fb5',door=2);R(88,384,14,26,'#fffdf6');R(85,381,20,5,'#2f6fb5');smoke(95,376,70,18,.6)
for x,y,s,k,st in((470,440,.5,1,0),(720,438,.52,2,1),(838,446,.6,3,0),(350,448,.5,8,1)):otr(x,y,s,k,st)
# furrows and the first green blades in the red earth
for y in range(440,700,17):L(f'M0 {y+6}Q300 {y-6} 560 {y}T900 {y-4}',pick(('#a54a26','#e09a62','#c4622f')),1.6+(y-430)*.01,'opacity=".55"')
for x,y,s,k,st in((610,512,.82,4,1),(816,540,.95,5,0),(430,530,.78,6,0)):otr(x,y,s,k,st)
def corkstack(x,y,n,m,s):
    for j in range(m):
        for i in range(n-j):a=x+(i*46+j*23)*s;b=y-j*17*s;P(f'M{a:.1f} {b:.1f}q{22*s:.1f} {-14*s:.1f} {46*s:.1f} 0v{-12*s:.1f}q{-24*s:.1f} {-14*s:.1f} {-46*s:.1f} 0Z','#b5703f');P(f'M{a:.1f} {b-12*s:.1f}q{22*s:.1f} {-14*s:.1f} {46*s:.1f} 0l{-4*s:.1f} {-4*s:.1f}q{-20*s:.1f} {-11*s:.1f} {-38*s:.1f} 0Z','#e0a56c');P(f'M{a:.1f} {b:.1f}v{-12*s:.1f}l{4*s:.1f} {-4*s:.1f}v{12*s:.1f}Z','#7a4022')
E(722,604,92,14,'#8f9a45');corkstack(650,604,6,5,.72)
otr(322,596,.62,12)
def tractor(x,y,s,c='#2f7a4a',cd='#1f5a35'):
    G(x,y,s);P('M-120 -6L-96 -30L-60 -34L-60 -26L-90 -22L-104 0Z','#5a5d63');[P(f'M{a} -4q10 -4 12 -18l-6 -2q-2 12 -12 16Z','#8d9299') for a in(-112,-98,-84)];E(-20,2,70,7,'#7a3418','opacity=".5"');R(-58,-62,60,30,c);R(-4,-58,58,26,c);R(-4,-58,58,8,cd);P('M-52 -62L-46 -108H-6L0 -62Z','#bfe0ec');L('M-52 -62L-46 -108H-6L0 -62M-28 -108V-62',cd,5);R(-54,-114,56,8,cd,'rx="3"');L('M34 -58V-84','#3a3a40',5);C(-34,-24,26,'#2b2b30');C(-34,-24,12,'#f0b93a');C(40,-15,16,'#2b2b30');C(40,-15,7,'#f0b93a');bust(-28,-64,46,'#c9452f','#2d3340','#4a3426',SKIN[1],hat='straw');Z()
P('M330 622Q440 606 512 612L514 622Q440 618 340 636Z','#8f3f1e','opacity=".7"');tractor(584,614,.78)
def egret(x,y,s,f=1):G(x,y,s,f);L('M-2 -18V0M5 -18V0','#4a4038',2.2);P('M-24 -22Q-12 -40 10 -36L16 -26Q4 -14 -12 -16Z','#fff');P('M-28 -20Q-12 -34 6 -28Q-6 -18 -28 -20Z','#dfe3e8');L('M12 -32Q24 -40 17 -52','#fff',5.5);C(18,-55,5,'#fff');P('M22 -57L35 -53L22 -52Z','#f0b02a');C(19,-56,1.1,'#111');Z()
egret(828,612,1.1);egret(872,596,1,-1);egret(858,634,1.05);egret(470,604,.7);egret(438,618,.8,-1)
# front: green strip after the first rain
GP('M0 700Q240 640 470 660T900 632V900H0Z','#a5a24a','#7f7f38');P('M0 700Q240 640 470 660T900 632V646Q700 652 470 676T0 720Z','#c9b45a')
tufts(180,900,680,890,60,('#8f9a3f','#c4b255','#6f8a3a'))
def acorn(x,y,s=1,r=0):G(x,y,s,1,r);E(0,2,6,9.5,'#a5702f');E(-2,0,1.8,5,'#dba55f');P('M0 10l2 4h-4Z','#6b4420');P('M-7.500 -3Q-7 -11 0 -11Q7 -11 7.500 -3Q0 0 -7.500 -3Z','#6f5433');L('M0 -11v-5','#6f5433',2);L('M-5 -5h10M-3.500 -8h7','#9a7a4c',1.2);Z()
for _ in range(46):acorn(rnd(210,890),rnd(700,888),rnd(.8,1.15),rnd(-90,90))
def pig(x,y,s,f=1,eat=True):
    K,K2,K3='#3a3135','#272024','#5d5157';G(x,y,s,f);E(0,0,58,7,'#000','opacity=".22"')
    for a,c in((-36,K2),(-20,K),(14,K2),(30,K)):P(f'M{a} -26H{a+12}L{a+9} -5H{a+2}Z',c);R(a+1.5,-6,8,6,'#1a1518')
    P('M-48 -34Q-54 -62 -20 -66Q14 -70 36 -58Q48 -46 40 -28Q20 -18 -8 -18Q-44 -18 -48 -34Z',K);P('M-48 -34Q-44 -18 -8 -18Q20 -18 40 -28Q14 -26 -8 -27T-48 -34Z',K2);P('M-38 -54Q-10 -68 24 -58Q-6 -58 -38 -54Z',K3)
    if eat:P('M26 -60Q50 -62 58 -40L70 -14Q70 -5 62 -4L54 -6Q40 -16 28 -26Z',K);E(64,-6,7,4.5,'#8a6f72');C(62,-5,1.2,K2);C(66,-5,1.2,K2);P('M40 -58Q58 -56 58 -36Q48 -40 36 -48Z',K2);C(53,-28,2,'#fff');C(53.5,-28,1.2,'#111')
    else:P('M26 -62Q50 -68 62 -48L76 -40Q80 -32 73 -28Q56 -24 40 -26Z',K);E(76,-34,4.5,6.500,'#8a6f72');P('M40 -62Q56 -68 62 -50Q50 -46 38 -52Z',K2);C(60,-44,2,'#fff');C(60.5,-44,1.2,'#111')
    L('M-48 -46Q-62 -50 -58 -60T-48 -58',K,3.6);Z()
pig(560,712,.8);pig(690,700,.74,-1);pig(812,716,.8,-1,False);pig(420,748,1);pig(850,806,1.15,-1);pig(640,790,1.12);pig(330,846,1.25,-1,False)
# keeper in the short Alentejo coat with the fur collar, girl gathering acorns
person(516,880,190,'#6f5138','#4a4238','#b9b4ad',SKIN[1],neck='#b5702f',hat='wide',arms=[(HOLD,None),(FW,None)]);G(516,880,190/150);P('M-24 -66Q-27 -110 -12 -119L-3 -84L-5 -64ZM24 -66Q27 -110 12 -119L3 -84L5 -64Z','#7f5f42');P('M-15 -122Q0 -112 15 -122L18 -110Q0 -98 -18 -110Z','#b5702f');L('M-12 -112l4 6M-3 -108l2 7M7 -109l1 7','#8a4f1f',2);L('M49 -104L40 -6','#8d5a36',4.6);C(48,-100,6,SKIN[1]);Z()
dog(738,888,.95,'#d9b98a','#a5794a',-1);person(826,892,128,'#c9452f','#2f5f8a','#6d3f22',SKIN[0],neck='#e8b23a',hat='wool',hatc='#2f6a8f',arms=[(UP,None),(HOLDR,None)]);basket(622,892,.95,'olives');[acorn(622+a,860-b,.9,q) for a,b,q in((-20,2,20),(-8,6,-30),(5,7,10),(18,3,40),(-2,0,70))]
# ---- the big cork oak
TR='M-40 910Q20 760 60 640Q100 520 150 440L176 396L306 402Q318 440 300 480Q250 600 226 720Q206 820 214 910Z'
P(TR,'#a5523a');k=len(o);A(f'<clipPath id="tk{k}"><path d="{TR}"/></clipPath><g clip-path="url(#tk{k})">')
P('M-40 910Q20 760 60 640Q100 520 150 440L176 396L226 400Q232 440 206 500Q150 620 124 740Q106 830 110 910Z','#6a3a30');P('M-40 910Q20 760 60 640Q100 520 150 440L176 396L190 398Q190 440 160 500Q90 640 60 760Q36 840 34 910Z','#4a2a26')
random.seed(31)
for _ in range(170):
    x=rnd(-20,310);y=rnd(410,900);t=(900-y)/500;X=x*.55+t*150;L(f'M{X:.0f} {y:.0f}l{rnd(6,16):.0f} {-rnd(20,46):.0f}',pick(('#7f3f2e','#c4705a','#8f4632','#d98a70') if x>150 else ('#3a201e','#7a463a','#5a302a')),rnd(1.4,3),'opacity=".6"')
P('M214 910Q206 820 226 720Q250 600 300 480Q312 450 308 420L322 440Q312 500 282 580Q240 700 236 910Z','#dfa088','opacity=".55"');Z()
BK=('#8a7560','#6a5748','#a8937a','#b89f80','#5a483c')
def bark(d,x0,y0,x1,y1,n,ang,seed):
    r=random.Random(seed);k=len(o);P(d,'#7d6956');A(f'<clipPath id="bk{k}"><path d="{d}"/></clipPath><g clip-path="url(#bk{k})">')
    for _ in range(n):x,y=r.uniform(x0,x1),r.uniform(y0,y1);w=r.uniform(12,30);h=r.uniform(8,16);A(f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang+r.uniform(-14,14):.0f})">');P(f'M{-w:.0f} 0L{-w*.6:.0f} {-h:.0f}L{w*.3:.0f} {-h*.8:.0f}L{w:.0f} {-h*.1:.0f}L{w*.5:.0f} {h*.8:.0f}L{-w*.5:.0f} {h*.7:.0f}Z',r.choice(BK));L(f'M{-w:.0f} 1L{-w*.5:.0f} {h*.7:.0f}L{w*.5:.0f} {h*.8:.0f}','#43352c',2.2,'opacity=".7"');Z()
    Z()
LB='M150 452Q160 380 196 320Q240 250 320 190Q400 130 430 -10H560Q556 90 500 170Q440 250 400 300Q372 340 356 392Q452 326 560 322Q680 314 786 256L792 262Q690 350 560 372Q450 392 370 470Q344 492 322 470Q300 440 262 436Q200 430 150 452Z'
L2='M196 330Q150 280 116 210Q96 160 40 120L30 60Q100 100 150 160Q190 220 246 262Z'
bark(L2,20,50,250,340,80,40,2);bark(LB,140,-20,800,490,440,-48,3)
L('M150 454Q200 430 262 438Q300 442 322 472','#2f2320',8);L('M154 446Q204 422 264 429Q304 434 326 462','#c4a886',4)
# crooked twigs and the crown: small grey-green leaves with sky between them, acorns
with evergreen():
    [L(d,'#6a5748',w) for d,w in(('M110 200Q60 210 10 190',12),('M70 130Q110 90 120 20',11),('M320 200Q300 120 250 60T230 -10',14),('M480 190Q560 170 620 110T700 40',15),('M560 324Q620 280 640 220T720 160',9),('M620 110Q640 60 620 0',9),('M786 260Q820 246 880 216',7),('M250 60Q200 40 170 0',8),('M500 60Q560 40 600 -10',10))]
    random.seed(41);LG=('#4f6a42','#62804f','#7d9863','#a3b786','#8fa674')
    CL=[(20,30,70),(110,34,60),(180,70,54),(40,190,46),(250,30,64),(330,60,56),(610,30,70),(700,40,66),(790,24,64),(880,40,58),(700,130,50),(560,96,44),(820,110,46),(890,130,40),(760,190,34),(660,212,34),(440,30,30),(120,120,40),(6,110,50),(860,214,30),(270,120,34),(10,250,34)]
    for x,y,q in CL:
        for _ in range(int(q*.42)):a=rnd(0,6.28);d=math.sqrt(random.random())*q;C(x+d*math.cos(a),y+d*.72*math.sin(a),rnd(9,17),pick(LG[:3]))
    for x,y,q in CL:
        for _ in range(int(q*.95)):a=rnd(0,6.28);d=math.sqrt(random.random())*q*1.18;G(x+d*math.cos(a),y+d*.76*math.sin(a),rnd(.7,1.1),1,rnd(0,360));P('M0 -11Q8 -4 6 4Q4 10 0 12Q-4 10 -6 4Q-8 -4 0 -11Z',pick(LG));L('M0 -8V13','#4f5f3a',1.1);Z()
    for x,y in((60,72),(196,110),(286,80),(610,84),(700,96),(786,74),(872,96),(660,236),(766,214),(26,226),(346,96),(566,128)):acorn(x,y,1.5,rnd(-14,14));acorn(x+15,y+5,1.3,rnd(-20,10))
[tufts(x,x+30,896,900,4,('#8f9a3f','#c4b255')) for x in(0,60,130,190)];shroom(262,892,1.2);shroom(292,896,.85,'#c98f4a')
