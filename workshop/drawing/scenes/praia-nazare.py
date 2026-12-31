# from the photos: rows of striped pointed cloth tents seen from the promenade, the sea, the Sítio cliff at the right with white houses and the lift; painted boats with turned-up bows resting on blocks
start('blue',451,240,[('sn',(0,'#f3d9b0'),(1,'#e8c08a')),('se',(0,'#2f8fb8'),(.6,'#3fb0bf'),(1,'#7fd3cf'))])
GR='none';SK=1
sun(120,84,40);pc(330,60,.8);pc(520,112,.5);gull(250,150,1.05);gull(440,40,.9,-1);birds((600,60,1.1),(640,84,.9),(200,40,1))
R(0,196,900,120,'url(#se)');ripples(204,290,26,'#dff5f5',x1=640)
for x,y,s,c in((70,232,.24,'#fff'),(196,226,.2,'#f4b41a'),(420,230,.22,'#fff')):sail(x,y,s,c)
rowboat(320,262,.42,'#d9362b')
# ---- Sítio: tall ochre cliff, white houses on top, chapel, lift track
RK=('#c98a55','#9a5f38','#e8b680','#b5744a','#d99e68')
def crag(d,box,cs,seed,dens=420):
    q=random.Random(seed);P(d,cs[0]);k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">');x0,y0,x1,y1=box
    for _ in range(int((x1-x0)*(y1-y0)/dens)):x,y=q.uniform(x0,x1),q.uniform(y0,y1);w=q.uniform(14,34);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.6:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.2:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.4,.75):.2f}"')
    Z()
crag('M536 214L548 200L566 202L574 214Z',(536,198,576,216),RK,2,60);L('M530 215q12 5 24 0t24 0','#fff',3)
D='M592 214L598 176L626 160L660 150L690 132L716 120L752 104L900 84V330H760L700 262L650 226Z';crag(D,(590,84,900,330),RK,3,330)
P('M752 104L900 84V260Q850 190 800 160Q770 140 752 104Z','#8fa055');P('M752 104L900 84V120Q820 112 752 104Z','#a9b968');[bush(x,y,r,'#4f7a3f','#6f9a4f','#9abf6a') for x,y,r in((800,140,9),(836,168,11),(870,150,9),(884,206,12),(852,206,8),(820,130,7))]
R(604,162,26,14,'#d9c9a8');R(612,150,10,14,'#d9362b');P('M610 150h14l-7 -9Z','#d9362b')
random.seed(6);x=664
while x<888:w=rnd(17,27);yy=150-(x-664)*.30 if x<760 else 108-(x-760)*.16;h=rnd(16,25);R(x,yy-h+10,w,h,'#fffaf0');R(x,yy-h+10,w*.22,h,'#d5dbe6');P(f'M{x-2:.0f} {yy-h+10:.0f}L{x+w/2:.0f} {yy-h+3:.0f}L{x+w+2:.0f} {yy-h+10:.0f}Z','#d5623f');[R(x+w*q,yy-h+15,3.6,5,'#41608a') for q in(.34,.66)];x+=w+rnd(-1,2)
L('M812 88L886 268','#efe4cf',13);L('M812 88L886 268','#a5967c',3);[L(f'M{812+74*t-5:.0f} {88+180*t:.0f}h10','#8a7a62',2) for t in[i/14 for i in range(15)]];G(842,162,.62,1,0);R(-13,-15,26,24,'#f4b41a','rx="3"');R(-13,-15,26,7,'#d9362b','rx="3"');[R(a,-6,7,8,'#2f4a5e') for a in(-10,3)];Z()
# lower town at the foot of the cliff
random.seed(8);town(lambda x:236+max(0,(790-x)*.25),770,900,276,300,22,wall=['#fffaf0','#fff','#fbf0dc'],w0=26,w1=38,h0=24,h1=32)
# surf and sand
P('M0 292Q160 282 320 292T660 286L720 300H900V330H0Z','#bfe8e6');L('M0 296Q160 286 320 296T660 290L740 304','#fff',7);R(0,304,900,596,'url(#sn)');GP('M0 306Q180 296 340 306T680 300L780 318H900V900H0Z','#f5dfb8','#e6bd84')
for _ in range(150):y=rnd(330,890);k=(y-300)/600;x=rnd(0,900);L(f'M{x:.0f} {y:.0f}q{10+20*k:.0f} {-2-5*k:.0f} {20+40*k:.0f} 0',pick(('#d9ae74','#fbeacb')),1.4+2*k,'opacity=".6"')
# bathers and coloured umbrellas near the water
def para(x,y,s,c,c2='#fff'):G(x,y,s);E(6,0,34,6,'#000','opacity=".14"');L('M0 0L-6 -70','#8d5a36',4);P('M-52 -62Q-40 -104 -8 -108Q30 -106 42 -70Q-4 -84 -52 -62Z',c);P('M-24 -71Q-20 -100 -8 -108Q8 -100 14 -75Q-6 -80 -24 -71Z',c2);Z()
for i,(x,y) in enumerate(((20,342),(58,336),(96,344),(134,336),(170,344),(38,356),(116,356),(330,334),(560,332),(610,340),(700,346),(748,340))):para(x,y,.36,('#e2618a','#2c7fd0','#f4b41a','#1b8a4b','#d9362b','#8a5ad0')[i%6])
for i,(x,y,c) in enumerate(((210,338,'#d9362b'),(236,336,'#2c7fd0'),(300,336,'#f4b41a'),(372,336,'#1b8a4b'),(520,336,'#e2618a'),(650,340,'#2c7fd0'))):person(x,y,34,c,('#f3e6cd','#2c5f9a')[i%2],pick(('#4a3426','#8a5a2c')),SKIN[i%3])
# ---- the tents. x left, y foot, s size: pointed roof, striped side curtains, awning
def tent(x,y,w,h,c='#f6f5ef',st='#59708a',sh=True,back='#cfd6dc'):
    if sh:P(f'M{x} {y}h{w}l{w*.35} {w*.10}h{-w}Z','#000','opacity=".12"')
    R(x,y-h,w,h,c);n=max(5,int(w/6.500));[R(x+w*(i+.25)/n,y-h,w/n*.42,h,st,'opacity=".8"') for i in range(n)]
    P(f'M{x+w*.44} {y}V{y-h*.82}Q{x+w*.5} {y-h*.9} {x+w*.56} {y-h*.82}V{y}Z','#4a5a6e','opacity=".0"')
    P(f'M{x-w*.10} {y-h+3}Q{x+w*.34} {y-h*1.14} {x+w*.5} {y-h*1.62}Q{x+w*.66} {y-h*1.14} {x+w*1.10} {y-h+3}Z',c);P(f'M{x-w*.10} {y-h+3}Q{x+w*.34} {y-h*1.14} {x+w*.5} {y-h*1.62}L{x+w*.42} {y-h+3}Z','#5a6a86','opacity=".22"')
    [L(f'M{x+w*.5} {y-h*1.6}Q{x+w*(.5+a*.35)} {y-h*1.16} {x+w*(.5+a)} {y-h+2}',st,max(.8,w*.013),'opacity=".55"') for a in(-.4,-.2,0,.2,.4)]
    L(f'M{x-w*.1} {y-h+3}q{w*.1} {w*.07} {w*.2} 0t{w*.2} 0t{w*.2} 0t{w*.2} 0t{w*.2} 0t{w*.2} 0',c,max(1.5,w*.05))
def pole(x,y,h,c):L(f'M{x} {y}V{y-h}',c,max(1.6,h*.045))
PC=('#f4b41a','#1f7a5a','#2c7fd0','#d9362b')
RF=('#f6f5ef','#f6f5ef','#bfe5cf','#f6f5ef','#f6c9d0','#f6f5ef','#d5e4f2')
def row(x0,y0,s0,x1,y1,s1,n,cseed,side):
    """tents one behind the other from far (0) to near (1); side: where the open side with its awning looks"""
    q=random.Random(cseed)
    for i in range(n):
        t=(i/(n-1));t=t**1.55;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;s=s0+(s1-s0)*t;c=q.choice(RF) if i<n-1 else '#f6f5ef';w=62*s;h=60*s
        # awning on poles at the open side
        a=x+(w if side>0 else 0);b=a+side*w*.62;P(f'M{a} {y-h+2}L{b} {y-h*.80}L{b} {y-h*.80+5*s}L{a} {y-h+12*s}Z',c);P(f'M{a} {y-h*.97}L{b} {y-h*.78}V{y-2}H{a}Z','#5a4a40','opacity=".20"');pole(b,y,h*.80,PC[i%4])
        tent(x,y,w,h,c,sh=False)
for (x0,y0,s0,x1,y1,s1,n,sd,side) in((262,366,.34,-22,560,1.45,9,1,1),(300,366,.34,96,560,1.45,9,2,1)):row(x0,y0,s0,x1,y1,s1,n,sd,side)
for (x0,y0,s0,x1,y1,s1,n,sd,side) in((604,366,.34,724,560,1.45,9,3,-1),(640,366,.34,836,560,1.45,9,4,-1)):row(x0,y0,s0,x1,y1,s1,n,sd,side)
for (x0,y0,s0,x1,y1,s1,n,sd,side) in((440,368,.36,352,584,1.6,9,5,-1),(464,368,.36,452,584,1.6,9,6,1)):row(x0,y0,s0,x1,y1,s1,n,sd,side)
L('M452 584V452','#f4b41a',7)
# holidaymakers in the aisles
person(286,560,96,'#fffaf0','#2c7fd0','#8a5a2c',SKIN[0],skirt=True,hat='straw',arms=[(HOLD,None),(UPR,None)]);person(584,436,52,'#d9362b','#f3e6cd','#4a3426',SKIN[1],hat='straw');person(606,440,50,'#f4b41a','#2c5f9a','#8a5a2c',SKIN[0]);person(626,560,100,'#1b8a4b','#d9c08a','#4a3426',SKIN[2],arms=[(UP,None),(HIPR,None)],hat='cap')
# ---- painted boats on their wooden blocks
def nboat(x,y,s,c,band='#fff',rim='#d9362b',low='#8a3f2a',f=1,eye=True):
    """fishing boat of Nazaré, bow at the right, turned up high"""
    G(x,y,s,f);P('M-150 6H180L240 22H-120Z','#000','opacity=".14"')
    for a in(-96,30):R(a,-14,54,20,'#6f6a66');R(a-10,-22,76,10,'#8a4a2f')
    P('M-168 -96Q-20 -74 176 -152L166 -120Q140 -50 92 -22Q-40 -10 -132 -26Q-160 -50 -168 -96Z',c);P('M-145 -44Q-10 -28 122 -48Q108 -30 92 -22Q-40 -10 -132 -26Q-140 -34 -145 -44Z',low);P('M-168 -96Q-20 -74 176 -152L170 -128Q-10 -46 -163 -72Z',band);L('M-168 -96Q-20 -74 176 -152',rim,7);L('M-163 -72Q-10 -46 170 -128',rim,4)
    P('M-150 -92Q-20 -76 120 -124Q-10 -104 -150 -92Z','#2c5f8f');P('M176 -152L186 -162L180 -134L166 -120Z',rim)
    if eye:G(104,-88,1);[R(-3,-11,6,22,'#c9301f'),R(-11,-3,22,6,'#c9301f')];C(0,0,3,'#fff');Z();C(142,-122,7,'#fff');C(142,-122,3.4,'#1f3a6a')
    Z()
nboat(224,704,.86,'#f2a51c');nboat(700,690,.72,'#1f9a72','#fff','#d9362b','#2b2b33',-1)
# towels, ball, castle, a lady selling, families in light clothes
def towel(x,y,w,c,c2):P(f'M{x} {y}h{w}l{w*.22} {w*.34}h{-w}Z',c);[P(f'M{x+w*(.1+i*.24)} {y}h{w*.1}l{w*.22} {w*.34}h{-w*.1}Z',c2) for i in range(4)]
towel(24,744,104,'#e2618a','#fff');towel(470,752,96,'#2c7fd0','#f4b41a');para(60,742,1.0,'#d9362b','#f4b41a')
person(384,846,186,'#fffaf0','#fffaf0','#4a3426',SKIN[2],hat='straw',arms=[(HOLD,None),(UPR,None)]);G(330,772,1);R(-34,-24,68,34,'#fff','rx="4"');R(-34,-24,68,8,'#2c7fd0','rx="3"');[(C(a,-28,10,'#e0a24a'),R(a-8,-30,16,4,'#ffe9a8')) for a in(-22,0,22)];L('M-30 -22Q10 -74 40 -56','#8d5a36',4);Z()
person(170,874,164,'#2b2b33','#5a7f5a','#b9b4ad',SKIN[1],skirt=True,scarf='#f0b429',apron='#c9452f',arms=[(HOLD,None),(FW,None)]);[C(170+rnd(-20,20),874-rnd(84,122),2.8,pick(('#f58ac2','#f4b41a','#fff'))) for _ in range(16)];[L(f'M{170-24-i*1.500:.0f} {874-60+i*10}h{48+i*3}',c,3) for i,c in enumerate(('#f3e6cd','#d9362b','#f4b41a'))]
G(262,846,1);R(-46,-22,92,7,'#a5703a');[R(a,-15,6,22,'#7a4a2c') for a in(-38,32)];[(E(a,-27,13,5,'#c9a06a'),[C(a+b,-30,3.6,c) for b in(-6,0,6)]) for a,c in((-28,'#8a5230'),(0,'#f0b429'),(28,'#b5652f'))];Z()
person(566,870,110,'#f4b41a','#d9362b','#4a3426',SKIN[0],hat='straw',arms=[(FWL,None),(FW,None)]);person(650,876,96,'#2c7fd0','#fff','#8a5a2c',SKIN[1],skirt=True,arms=[(FWL,None),(UPR,None)])
G(608,884,1);P('M-34 0V-24H-26V-32H-18V-24H-8V-42H8V-24H18V-32H26V-24H34V0Z','#d9a35a');P('M-34 0V-24H-26V0Z','#b57f3a');R(-6,-12,12,12,'#8a5a2c');L('M0 -42v-16','#7a4a2c',2.4);P('M0 -58l14 5l-14 5Z','#d9362b');Z()
para(806,836,1.25,'#1b8a4b','#fff');towel(740,838,110,'#f4b41a','#d9362b');person(830,884,150,'#e2618a','#fffaf0','#b9b4ad',SKIN[0],skirt=True,hat='straw',arms=[(HOLD,None),(HOLDR,None)]);C(706,866,20,'#fff');P('M687 860Q706 876 725 860L726 869Q706 886 686 869Z','#d9362b')
gull(836,346,.8,-1);stand(478,872,1.35);stand(62,884,1.2);starf=lambda x,y,s,c:P('M'+'L'.join(f'{x+s*(1 if i%2==0 else .42)*math.sin(i*.6283):.1f} {y-s*(1 if i%2==0 else .42)*math.cos(i*.6283):.1f}' for i in range(10))+'Z',c);starf(292,884,13,'#e8623a');starf(530,844,11,'#e8a23c')
