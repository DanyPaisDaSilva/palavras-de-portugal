# from the photo: a pile of pastéis de nata on a white lace paper, thin flaky layers and burnt spots; outside a rainy autumn afternoon, on the table coffee, cinnamon and sugar
skyf('rainy',341,10);IN=1;SK=2;GR='table';FALL=False
R(0,0,900,420,'#f3dcb8');[R(x,0,36,420,'#ecd0a4') for x in range(0,900,72)]
# café window with rain, umbrellas and a golden tree
R(196,14,508,330,'#7a4a2c');A('<clipPath id="w"><rect x="212" y="30" width="476" height="298"/></clipPath><g clip-path="url(#w)">');R(212,30,476,298,'#a9c0cc');pc(300,70,.5,'#e6edf0','#b9c6cc');pc(560,60,.6,'#e6edf0','#b9c6cc')
for x,w,h,c in((196,96,190,'#e9a98a'),(290,92,150,'#fff3e0'),(520,86,170,'#a9c4dc'),(604,100,200,'#f3cf7a')):house(x,256,w,h,c,'#c4553a',n=3,rows=3,g='#ffe2a0' if x in(290,604) else '#4a5f78')
R(212,254,476,80,'#8f979c');[R(212+i*37+(j%2)*18,258+j*14,33,11,pick(('#9da5a9','#858d93','#aab0b2')),'rx="3"') for j in range(6) for i in range(-1,14)]
ft(456,282,1.55,'gold');puddle(330,312,40,'#cfe0e8');puddle(600,316,46,'#cfe0e8')
person(292,310,96,'#c9452f','#3a3f4f','#4a3426',SKIN[0],neck='#fff6e2',arms=[(UPR,None),(DN,None)]);umbrella(315,216,.62,'#2f6a8f','#e9f3f5')
person(560,308,92,'#3f7a52','#4a3a30','#8a5a2c',SKIN[1],neck='#e8b23a',arms=[(UP,None),(DNR,None)]);umbrella(538,218,.62,'#d9452f','#ffe2a0');person(606,312,70,'#f4c02a','#2f6a8f','#4a3426',SKIN[0],hat='wool',hatc='#c9452f')
litter(220,680,286,322,16,1.1);r_=random.Random(4);[L(f'M{r_.uniform(214,690):.0f} {r_.uniform(30,300):.0f}l-6 20','#f3fafc',2.2,'opacity=".7"') for _ in range(60)];Z()
[C(x,y,r,'#e9f5f8','opacity=".75"') for x,y,r in((236,120,4),(250,190,5),(470,66,4),(664,150,5),(650,240,4),(420,210,4),(236,270,5))]
R(444,30,12,298,'#7a4a2c');R(212,168,476,9,'#7a4a2c');R(180,336,540,20,'#8d5a36');R(180,352,540,7,'#5f3a22')
# things on the window sill: pumpkin, chestnuts, a plant
pumpkin(246,340,.95);pumpkin(306,340,.62,('#b5452f','#d9622f','#f08a4a'));basket(652,340,.72,'chestnuts')
# left: framed tile picture and hanging lamp, right: shelf with cups and jars
for x in(98,802):L(f'M{x} 0V34','#3a2a22',4);P(f'M{x-46} 84Q{x-42} 38 {x} 34Q{x+42} 38 {x+46} 84Z','#2f6a5a');P(f'M{x-46} 84Q{x-42} 38 {x} 34Q{x-22} 48 {x-22} 84Z','#1f4a40');E(x,84,46,8,'#ffe9a0');C(x,90,11,'#fff6c9');P(f'M{x-46} 90L{x-86} 190H{x+86}L{x+46} 90Z','#fff3c0','opacity=".25"')
azulejo(24,176,148,148,37);R(16,168,164,8,'#8d5a36');R(16,324,164,8,'#8d5a36');R(16,168,8,164,'#8d5a36');R(172,168,8,164,'#8d5a36')
for y in(232,344):R(716,y,176,11,'#8d5a36');R(716,y+10,176,4,'#5f3a22')
def cup(x,y,s,c='#fff',b='#c9452f'):P(f'M{x-15*s} {y-24*s}H{x+15*s}Q{x+14*s} {y-3*s} {x+7*s} {y}H{x-7*s}Q{x-14*s} {y-3*s} {x-15*s} {y-24*s}Z',c);R(x-14.5*s,y-18*s,29*s,4*s,b);L(f'M{x+14*s} {y-19*s}q{10*s} 2 {4*s} {10*s}l{-6*s} {2*s}',c,3.6*s)
[cup(742+i*42,231,1.05,'#fffaf0',c) for i,c in enumerate(('#c9452f','#2f6a8f','#e0a83a','#3f7a52'))]
[(R(x-20,284,40,59,'#e4eff2','rx="7"'),R(x-17,300,34,42,c,'rx="5"'),R(x-20,276,40,11,'#8d5a36','rx="4"')) for x,c in((744,'#7a3f22'),(802,'#fffaf0'),(860,'#b5652f'))];[L(f'M{852+i*8} 338V304','#8a4a22',5) for i in range(3)];[R(rnd(728,756),rnd(304,336),5,4,'#4a2412') for _ in range(18)]
# marble table
i='mb';A(f'<defs>{grad(i,(0,"#5f7f86"),(1,"#2f4f5a"))}</defs>');R(0,392,900,508,f'url(#{i})');R(0,392,900,10,'#8fabaf');[L(f'M{x} {y}q{a} {b} {a*2} {b*.4:.0f}t{a} {b}',c,w,'opacity=".5"') for x,y,a,b,c,w in((20,440,40,20,'#9dbabd',3),(700,430,50,16,'#9dbabd',3),(40,640,30,40,'#8fabaf',2.4),(800,600,24,46,'#9dbabd',3),(560,860,70,-14,'#8fabaf',3),(180,850,60,12,'#9dbabd',2.4))]
# steel tray with the lace paper
E(456,664,372,196,'#000','opacity=".25"');E(450,650,372,192,'#c3ccd0');E(450,646,362,184,'#e6ebec')
N=44
for k in range(N):a=k*2*math.pi/N;C(450+338*math.cos(a),644+166*math.sin(a),23,'#fff')
E(450,644,338,166,'#fff')
for k in range(N):a=k*2*math.pi/N;ca,sa=math.cos(a),math.sin(a);E(450+342*ca,644+168*sa,7,5,'#b9c4c9');a2=a+math.pi/N;E(450+318*math.cos(a2),644+154*math.sin(a2),6,4.4,'#c6d0d4');E(450+298*ca,644+142*sa,8,5,'#b9c4c9');E(450+276*math.cos(a2),644+129*math.sin(a2),4.6,3.4,'#c6d0d4')
FL=('#e9b566','#d9984a','#f3cd8a','#c47f35','#eec078');RB=random.Random(8)
def nata(x,y,s,seed=1):
    """one tart: cup of thin flaky layers, wavy rim, yellow custard with burnt spots"""
    r=random.Random(seed);G(x,y,s);E(4,40,72,20,'#000','opacity=".2"')
    P('M-86 -20Q-88 26 -50 46Q0 60 50 46Q88 26 86 -20Z','#e0a354');P('M-86 -20Q-88 26 -50 46Q-34 52 -20 52Q-58 30 -60 -20Z','#b8742f','opacity=".7"')
    n_=len(o);A(f'<clipPath id="n{n_}"><path d="M-88 -24Q-90 27 -51 47Q0 61 51 47Q90 27 88 -24Z"/></clipPath><g clip-path="url(#n{n_})">')
    for j in range(11):
        yy=-22+j*7.4;w=90-(j/10)**1.7*20;q=9+j*.5;c=FL[r.randrange(5)];L(f'M{-w:.0f} {yy:.0f}Q{-w*.5:.0f} {yy+q*1.9+r.uniform(-3,3):.0f} {r.uniform(-8,8):.0f} {yy+q*1.6+r.uniform(-2,2):.0f}T{w:.0f} {yy+r.uniform(-3,3):.0f}',c,r.uniform(3,5.4))
        L(f'M{-w*r.uniform(.2,.8):.0f} {yy+q*1.5:.0f}q{r.uniform(14,26):.0f} 5 {r.uniform(30,50):.0f} 1','#a5622a',1.8,'opacity=".75"')
    P('M-88 -24Q-90 27 -51 47Q-34 54 -22 54Q-60 30 -62 -20Z','#8d5220','opacity=".28"');Z()
    d='M'
    pts=[(math.cos(k*math.pi/12)*(88+r.uniform(-4,4)),-22+math.sin(k*math.pi/12)*(37+r.uniform(-3,3))) for k in range(24)]
    d=f'M{(pts[-1][0]+pts[0][0])/2:.1f} {(pts[-1][1]+pts[0][1])/2:.1f}'
    for k in range(24):a,b=pts[k],pts[(k+1)%24];d+=f'Q{a[0]:.1f} {a[1]:.1f} {(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f}'
    P(d+'Z','#eebb6a');E(0,-23,80,32,'none','stroke="#c98a3f" stroke-width="2.4"');E(0,-22,75,29,'#a85f22');E(0,-21,71,27,'#f6bd2f');E(4,-18,58,20,'#ffd24f')
    def blot(px,py,w,h,c,e=''):
        m=[(math.cos(u*.7854)*w*r.uniform(.72,1.15),math.sin(u*.7854)*h*r.uniform(.72,1.15)) for u in range(8)];z=f'M{px+(m[-1][0]+m[0][0])/2:.1f} {py+(m[-1][1]+m[0][1])/2:.1f}'
        for u in range(8):s_,t_=m[u],m[(u+1)%8];z+=f'Q{px+s_[0]:.1f} {py+s_[1]:.1f} {px+(s_[0]+t_[0])/2:.1f} {py+(s_[1]+t_[1])/2:.1f}'
        P(z+'Z',c,e)
    a0=r.uniform(0,6.283)
    for k,(da,q,w,h) in enumerate(((0,.74,30,10),(.62,.86,20,7),(-.6,.84,17,6),(2.5,.8,24,8),(3.3,.9,13,5),(1.7,.3,15,6),(4.6,.82,18,6))):
        a=a0+da+r.uniform(-.15,.15);px,py=66*q*math.cos(a),-21+25*q*math.sin(a);blot(px,py,w*1.18,h*1.25,'#c9761f','opacity=".75"');blot(px,py,w,h,'#8a3f14');blot(px+r.uniform(-3,3),py+.5,w*.62,h*.6,'#4a1d0c');L(f'M{px-w*.35:.0f} {py-h*.35:.0f}q{w*.3:.0f} {-h*.3:.0f} {w*.6:.0f} 0','#e0a05a',1.8,'opacity=".6"')
    L('M-44 -30Q-20 -42 10 -41','#fff3b8',4,'opacity=".8"');E(26,-12,11,3,'#fff6cf','opacity=".8"');Z()
# at the back of the table: a galão in a tall glass, a second bica, a jug with autumn twigs
G(196,498,1.05);E(2,0,34,9,'#000','opacity=".25"');E(0,-2,36,9,'#fffaf0');E(0,-3,24,5.5,'#e0d8ca');P('M-21 -76H21L15 -4H-15Z','#e9f3f5','opacity=".9"');P('M-20 -62H20L15 -6H-15Z','#c58a55');P('M-20 -70H20L19 -56H-19Z','#fff3e0');L('M-13 -70L-9 -10','#fff',4,'opacity=".6"');L('M8 -60L26 -104','#c3ccd0',4);Z()
G(706,498,1.0);E(3,2,48,12,'#000','opacity=".25"');E(0,-2,48,12,'#fffaf0');E(0,-2,40,9,'none','stroke="#2f6a8f" stroke-width="3"');P('M-27 -44H27Q26 -8 13 -3H-13Q-26 -8 -27 -44Z','#fffaf0');R(-26,-34,52,6,'#2f6a8f');E(0,-44,27,7,'#fff');E(0,-44,22,5,'#3f1f10');L('M26 -36q16 0 10 14t-16 8','#fffaf0',6);Z()
G(842,512,1);E(2,2,34,8,'#000','opacity=".25"');L('M-4 -50Q-20 -90 -34 -112M0 -50Q4 -100 -4 -128M4 -50Q22 -84 34 -108','#6b4a34',4);P('M-22 -56H22Q34 -26 20 0H-20Q-34 -26 -22 -56Z','#c9452f');P('M-22 -56H-8Q-20 -26 -8 0H-20Q-34 -26 -22 -56Z','#8f2f22');R(-25,-62,50,9,'#e06a4a','rx="4"');Z();[leaf(842+a,512+b,s,c,q,'oval') for a,b,s,c,q in((-36,-112,1.5,'#d9822b',-40),(-22,-92,1.3,'#e0a83a',30),(-2,-130,1.6,'#c9452f',0),(8,-102,1.3,'#e0a83a',50),(34,-110,1.5,'#d9822b',40),(20,-84,1.2,'#c9452f',-30),(-12,-112,1.2,'#d9822b',-60))]
# two layers, as in the photo
for k,(x,y,s) in enumerate(((300,560,.98),(456,540,.98),(612,560,.98),(196,640,1.06),(700,642,1.06),(330,664,1.1),(566,664,1.1))):nata(x,y,s,k+3)
for k,(x,y,s) in enumerate(((388,498,1.02),(540,500,1.02),(270,588,1.1),(626,590,1.1),(446,596,1.18))):nata(x,y,s,k+21)
nata(300,752,1.16,41);nata(560,756,1.18,57)
# bica with steam, on a saucer; cinnamon sticks, sugar and cinnamon shakers
plate(108,812,100,'#fffaf0','#c9452f');P('M54 740H160Q160 806 132 818H82Q54 806 54 740Z','#fffaf0');P('M54 740H76Q78 800 94 818H82Q54 806 54 740Z','#dcd6cc');L('M158 754Q188 752 182 778T146 796','#fffaf0',9);E(107,740,53,14,'#fff');E(107,741,45,10.5,'#3f1f10');E(100,739,30,6,'#a5652f');L('M58 770H156','#c9452f',5);[L(f'M{x} 716q-13 -18 0 -36t0 -36','#fff',6,'opacity=".55"') for x in(90,122)];G(176,834,1,1,-16);R(-34,-3,62,6,'#c3ccd0','rx="3"');E(34,0,13,7,'#c3ccd0');Z()
def shaker(x,y,s,c,lab):
    G(x,y,s);E(2,2,34,7,'#000','opacity=".25"');P('M-28 0L-23 -74H23L28 0Q0 9 -28 0Z','#e4eff2');P(f'M-26 -3L-22 -52Q0 -58 22 -52L26 -3Q0 6 -26 -3Z',c);P('M-25 -74Q-22 -104 0 -106Q22 -104 25 -74Z','#aeb9be');P('M-25 -74Q-22 -104 0 -106Q-10 -96 -11 -74Z','#8a969c');[C(a,b,2.6,'#4a5560') for a,b in((-10,-90),(0,-97),(10,-90),(0,-86))];R(-27,-78,54,7,'#8a969c','rx="3"');P('M-18 -64L-15 -10','#fff');L('M-15 -66L-19 -10','#fff',4,'opacity=".55"');Z()
shaker(796,866,1.2,'#9a5226',0);shaker(862,838,1.05,'#fffdf6',0)
for x,y,a in((672,862,-12),(690,880,6),(664,884,-4)):G(x,y,1,1,a);R(-46,-7,92,14,'#a5622a','rx="6"');L('M-42 -1H42','#7a4018',3);C(46,0,7,'#c9854a');C(46,0,3.4,'#5f3216');Z()
for _ in range(70):x,y=rnd(230,620),rnd(836,892);C(x,y,rnd(1.4,2.6),pick(('#e8b45a','#c98a3f','#a5622a','#f3cd8a')))
# a plate with one tart that somebody has bitten, a paper napkin, two leaves carried in on a coat
plate(420,866,0.1,'#fff','#fff') if 0 else None;leaf(56,884,1.7,'#d9822b',70,'maple');leaf(246,880,1.4,'#c9452f',-40,'oak');nut(222,868,1.3,14)
KEEP.append((0,len(o)))
