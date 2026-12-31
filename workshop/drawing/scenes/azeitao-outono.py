# from the photos: the small low Azeitao cheese, smooth straw-yellow rind, white gauze band with frayed edge round its side, on dark slate; the round-shouldered bottle of dark amber moscatel with golden stopper (no brand). Autumn: table on the terrace of a winery, vineyard turned gold and red under the Arrabida hills, muscat grapes, vine leaves, thistle flowers (the rennet), sheep
skyf('fall',471,250);GR='table';SK=2;FALL=False
pc(110,54,.7,'#fff8ea','#e6c3a5');pc(660,58,.66,'#fff8ea','#e6c3a5');pc(360,40,.4,'#fff8ea','#e6c3a5');lowsun(486,66,34);birds((236,72,1),(270,92,.8))
P('M0 190Q140 118 330 150T640 132T900 166V300H0Z','#8f9fa5');P('M0 214Q200 160 420 186T900 186V320H0Z','#6f8a62');r=random.Random(3)
for _ in range(150):x=r.uniform(0,900);y=r.uniform(194,226);bush(x,y,r.uniform(6,12),*r.choice((('#4a6a45','#64845a','#8fa86a'),('#5a7348','#768f55','#a5b56a'),('#a5662f','#cf8a3c','#ecb866'),('#3f6048','#567a55','#7f9f62'))))
P('M0 232Q300 214 600 226T900 222V410H0Z','#b59a55')
# windmill on the ridge
P('M296 238L302 176H338L344 238Z','#fffdf6');P('M296 238L302 176H313L309 238Z','#000','opacity=".1"');P('M297 178Q302 150 320 146Q338 150 343 178Z','#8a4a35');R(313,214,14,24,'#2f6a9f');R(315,190,10,11,'#41608a');L('M284 134L356 206M356 134L284 206','#6b4a34',3);[P(d,'#fbf0dc') for d in('M320 170L292 134L280 146Z','M320 170L356 142L344 130Z','M320 170L348 206L360 194Z','M320 170L284 198L296 210Z')];C(320,170,4,'#6b4a34')
with evergreen():[pine(x,y,s) for x,y,s in((268,240,.4),(372,238,.46))]
# white winery house with its tower and yellow stripe, cypresses, smoke
house(620,254,132,52,'#fffdf6','#cf5f3f',n=4,rows=1,band='#e0a83a',door=2);R(752,176,42,78,'#fffdf6');R(752,176,10,78,'#000','opacity=".08"');P('M746 178L773 148L800 178Z','#cf5f3f');P('M746 178L773 148L768 178Z','#000','opacity=".2"');round_arch(764,190,18,26,'#5a4336');R(752,246,42,8,'#e0a83a');smoke(650,206,60,10,.55,'#fff',4);[cyp(x,258,h) for x,h in((606,72),(810,84),(828,64))]
# rows of vines running towards us
for k,(x0,x1) in enumerate(((-60,60),(70,170),(190,270),(300,366),(410,456),(520,546),(626,640),(730,732),(836,826),(950,920))):
    for j in range(13):
        q=j/12;y=262+q**1.5*150;x=x1+(x0-x1)*q**1.3;s=4+q*12
        for _ in range(5):C(x+r.uniform(-1,1)*s*1.5,y-s*1.3+r.uniform(-.8,.8)*s,s*r.uniform(.4,.75),r.choice(('#d9822b','#c9452f','#e8b23a','#b5452f','#c98a1f','#a9b03f')))
        if j%3==1:R(x-1,y-s*1.8,2+q*1.5,s*2,'#6d4c38')
for x,y,s,f in((250,300,.52,1),(292,310,.52,-1),(560,292,.44,1)):sheep(x,y,s,f)
person(142,372,104,'#c9452f','#3f4a5a',hat='straw',neck='#e0a83a',arms=[(HOLD,None),(FW,None)]);basket(196,372,.62,'grapes');person(400,356,92,'#2f6a8f','#4a4038','#b9b4ad',hat='flat',beard='#d8d4cc',arms=[(HOLD,None),(HOLDR,None)]);crate(446,356,.5,'white')
person(690,360,98,'#7a4a8f','#4a4a5a','#8a5a2c',hat='wide',neck='#f3e2c0',arms=[(DN,None),(UPR,None)]) if 0 else person(690,360,98,'#7a4a8f','#4a4a5a','#8a5a2c',hat='wool',hatc='#e0a83a',neck='#f3e2c0',arms=[(DN,None),(FW,None)]);crate(748,360,.56,'white')
# pergola: post and vine with muscat grapes hanging into the picture
R(850,-10,26,430,'#8a6244');R(850,-10,8,430,'#5f4230');L('M900 34Q800 14 720 24T560 6','#6d4c38',10);L('M860 60Q800 70 770 50','#6d4c38',6)
for x,y,s in((590,20,1.6),(640,30,1.9),(700,22,2),(756,40,2.1),(806,24,1.9),(840,70,1.9),(884,44,2.1),(880,110,1.8),(890,170,1.6),(730,70,1.4)):leaf(x,y,s,pick(('#c9452f','#d9822b','#e8b23a','#b5352f','#a9a03a')),None,'maple')
MU=('#a99a35','#cfc04f','#f0e79a')
def gr_(x,y,s,c=MU,n=(5,6,5,4,3,2,1)):
    L(f'M{x} {y-70*s}V{y-92*s}','#6d4c38',4*s)
    for j,m in enumerate(n):
        for i in range(m):a=x+(i-(m-1)/2)*15*s+(j%2)*2*s;b=y-66*s+j*12.5*s;C(a,b,8.8*s,c[0]);C(a+1*s,b-1*s,7.2*s,c[1]);C(a+2.4*s,b-3*s,2.5*s,c[2])
gr_(660,122,.9);gr_(800,152,1.0)
# ---- table
wood(404,'#a8703f','#7a482c','#5a3420')
# linen runner
P('M-10 520L910 470V900H-10Z','#f3ead6');[L(f'M-10 {y}L910 {y-50}','#c9452f',w,'opacity=".75"') for y,w in((536,7),(550,3))];r=random.Random(9)
for i in range(16):L(f'M{i*64-20} {526-i*3.5:.0f}L{i*74-120} 900','#dccfb4',2.4,'opacity=".8"')
for i in range(8):L(f'M-10 {590+i*42}L910 {540+i*44}','#dccfb4',2.4,'opacity=".8"')
def cheese(x,y,s,seed=1,cut=False):
    """the cheese of the photo; x,y: middle of the foot"""
    q=random.Random(seed);G(x,y,s);E(6,2,132,30,'#000','opacity=".3"')
    P('M-126 -70Q-136 -20 -116 2Q-60 40 6 40Q80 38 118 0Q136 -24 124 -72Z','#f6f1e6');P('M-126 -70Q-136 -20 -116 2Q-90 20 -66 28Q-94 -10 -92 -50Z','#cfc6b8')
    k=len(o);A(f'<clipPath id="ch{k}"><path d="M-126 -70Q-136 -20 -116 2Q-60 40 6 40Q80 38 118 0Q136 -24 124 -72Z"/></clipPath><g clip-path="url(#ch{k})">')
    P('M-60 -20Q0 6 110 -14L118 6Q40 34 -40 24Z','#f3d9a0','opacity=".55"')
    for j in range(11):L(f'M-130 {-66+j*11}Q0 {-22+j*11} 130 {-68+j*11}','#d8cfbe',1.5,'opacity=".9"')
    for i in range(27):a=-124+i*9.6;L(f'M{a:.0f} -70Q{a*.97:.0f} -20 {a*.88:.0f} 44','#d8cfbe',1.5,'opacity=".9"')
    [L(d,'#b8ad9c',3.4) for d in('M-108 -40Q-40 -6 40 30','M-100 -30Q-60 0 -10 34','M60 -20Q90 -26 122 -40')];[L(d,'#fff',4) for d in('M-104 -44Q-36 -10 46 26','M10 -14Q70 -14 120 -44')];Z()
    E(0,-74,124,42,'#fffdf7')
    for a in range(46):t=a*.1366;x0,y0=122*math.cos(t),-74+41*math.sin(t);L(f'M{x0:.0f} {y0:.0f}l{q.uniform(-5,5):.0f} {q.uniform(-7,5):.0f}','#fff',2)
    E(0,-74,112,35,'#d9a548');E(0,-77,111,34,'#f2cd74');E(-8,-82,94,24,'#f8dc90')
    if cut:
        P('M-86 -80Q-80 -104 0 -107Q84 -104 90 -78Q80 -52 0 -48Q-78 -52 -86 -80Z','#fdeec0');P('M-66 -78Q-40 -96 6 -94Q56 -96 70 -76Q44 -60 2 -62Q-46 -58 -66 -78Z','#fff8de');P('M-50 -76Q-10 -88 30 -80Q50 -76 58 -70Q20 -62 -10 -66Q-38 -66 -50 -76Z','#f3dc9a');[L(d,'#fff',4,'opacity=".9"') for d in('M-60 -88Q-30 -98 6 -98','M20 -58Q50 -62 66 -70')]
    else:
        [L(f'M{a} {b}q{c} -4 {2*c} 0','#e2b45a',2.6) for a,b,c in((-70,-84,10),(-20,-98,12),(40,-90,10),(-40,-64,12),(30,-62,13),(74,-74,7),(-88,-70,6))];P('M-70 -92Q-30 -108 20 -106Q-20 -96 -50 -84Z','#fdf0bd','opacity=".8"')
    Z()
# far side of the table: bottle, glasses, thistles in a jug, whole cheeses, quinces
def mosc(x,y,s):
    """broad moscatel bottle with golden stopper"""
    G(x,y,s);E(6,2,84,14,'#000','opacity=".28"');P('M-44 0Q-78 -18 -84 -70Q-88 -124 -30 -146Q-20 -150 -20 -160V-196H20V-160Q20 -150 30 -146Q88 -124 84 -70Q78 -18 44 0Z','#e6edec');P('M-46 -16Q-74 -32 -78 -72Q-80 -118 -28 -138H28Q80 -118 78 -72Q74 -32 46 -16Z','#5f1f16');P('M-46 -16Q-74 -32 -78 -72Q-80 -118 -40 -133Q-62 -96 -56 -60Q-50 -30 -30 -16Z','#d9822b');P('M46 -16Q74 -32 78 -72Q80 -118 40 -133Q64 -96 58 -60Q52 -30 34 -16Z','#a5451f');P('M-30 -136Q-52 -118 -56 -84','none','stroke="#fff" stroke-width="5" opacity=".55" stroke-linecap="round"')
    P('M-40 -94H40V-46Q0 -34 -40 -46Z','#fbf3df');P('M-40 -94H40V-86H-40Z','#c9a24a');P('M-4 -52Q-22 -56 -20 -72Q-6 -78 0 -62Q6 -78 20 -72Q22 -56 4 -52Z','#a9a03a');[C(a,b,3.4,'#cfa93a') for a,b in((-8,-66),(0,-66),(8,-66),(-4,-60),(4,-60),(0,-54))]
    R(-20,-194,40,34,'#6b4a34');R(-20,-190,40,3,'#e8c667');R(-20,-167,40,3,'#e8c667');E(0,-200,30,8,'#cfd8d8');P('M-31 -210Q-36 -234 0 -238Q36 -234 31 -210Q0 -200 -31 -210Z','#d9a93f');P('M-31 -210Q-36 -234 0 -238Q-20 -226 -16 -207Z','#a57a24');P('M8 -234Q24 -230 26 -216L14 -213Q16 -226 8 -234Z','#fbe7a5');Z()
G(66,470,.92);P('M-40 0Q-56 -44 -28 -80H28Q56 -44 40 0Z','#3f6f9f');P('M-40 0Q-56 -44 -28 -80H-10Q-32 -44 -20 0Z','#2c5480');R(-31,-88,62,12,'#5a8abc','rx="5"');P('M-34 -44Q0 -30 36 -44L38 -34Q0 -20 -36 -34Z','#fff6df')
for x,h,a in((-14,86,-22),(2,118,-2),(18,90,20),(8,60,34)):
    G(x*.5,-84,1,1,a);L(f'M0 0V{-h+20}','#7d8a55',5);P(f'M0 {-h*.45:.0f}Q-22 {-h*.5:.0f} -28 {-h*.74:.0f}Q-8 {-h*.68:.0f} 0 {-h*.55:.0f}Z','#a5b088');C(0,-h+8,15,'#7f8f55');[L(f'M{-12+i*6} {-h+4+(i%2)*5}l0 -7','#4f6035',2.6) for i in range(5)];[L(f'M0 {-h}L{-20+i*5} {-h-24+abs(i-4)*2.4:.0f}','#8a5ad0' if i%2 else '#b08ae6',4) for i in range(9)];Z()
Z()
mosc(566,574,1.32)
def sg(x,y,s):
    """small moscatel glass with amber wine"""
    G(x,y,s);E(3,0,19,5,'#000','opacity=".22"');E(0,-2,18,5,'#dbe9ec');R(-2,-40,4,38,'#dbe9ec');P('M-20 -104Q-30 -56 0 -38Q30 -56 20 -104Z','#eef6f7','opacity=".8"');P('M-23.500 -76Q-24 -50 0 -40Q24 -50 23.500 -76Z','#c9641f');E(0,-76,23.500,5,'#e8923a');L('M-14 -96Q-19 -72 -12 -56','#fff',3,'opacity=".8"');Z()
sg(716,574,1.25);sg(790,556,1.2)
cheese(236,506,.62,4);cheese(376,500,.62,5)
def quince(x,y,s):G(x,y,s);E(2,1,26,6,'#000','opacity=".2"');P('M-26 -22Q-28 -46 -8 -48Q0 -54 8 -48Q30 -46 27 -20Q20 2 0 1Q-20 2 -26 -22Z','#e8bf3a');P('M-26 -22Q-28 -46 -8 -48Q-18 -30 -10 0Q-22 -2 -26 -22Z','#c9942a');L('M0 -49l3 -9','#6b4a34',4);P('M3 -54q12 -10 20 0q-10 8 -20 0Z','#8f9a45');Z()
quince(864,520,1.05);quince(836,548,1)
# ---- the big cheese on dark slate in front, opened, with the spoon that lifts the soft inside
P('M20 700L70 604L470 590L520 690L486 842L52 858Z','#000','opacity=".2" transform="translate(8 12)"');P('M20 700L70 604L470 590L520 690L486 842L52 858Z','#3f434b');P('M20 700L70 604L470 590L520 690L516 702L464 606L78 620L26 712Z','#5f646e');[L(d,'#565b66',2.4) for d in('M80 640l60 -4','M400 620l56 0','M70 820l80 -2','M420 818l50 -4','M44 740l24 -8','M480 720l20 10')]
cheese(268,772,1.5,2,True)
G(402,640,1.5,1,-32);R(16,-6,120,11,'#d9dfe4','rx="5"');R(16,1,120,4,'#9fabb8','rx="2"');E(0,0,24,15,'#c9d2da');E(-2,-4,20,11,'#fdeec0');P('M-20 -6Q-6 -18 12 -8Q4 0 -8 0Z','#fff8de');P('M-14 6Q-12 28 -20 40Q-28 28 -22 4Z','#fdeec0');Z()
# bread with cheese, muscat grapes, walnuts, figs, leaves
def slice_(x,y,a,s=1.1):
    G(x,y,s,1,a);P('M-58 6Q-66 -24 -40 -38Q-20 -46 0 -38Q22 -46 42 -36Q66 -22 56 8Q44 34 0 34Q-46 34 -58 6Z','#000','opacity=".2" transform="translate(4 8)"');P('M-58 4Q-66 -26 -40 -38Q-20 -46 0 -38Q22 -46 42 -36Q66 -22 56 8Q44 32 0 32Q-46 32 -58 4Z','#a5662f');P('M-48 0Q-54 -22 -34 -30Q-18 -36 0 -30Q18 -36 35 -28Q54 -18 46 2Q36 22 0 22Q-38 22 -48 0Z','#f0d6a5');P('M-36 -4Q-34 -24 -8 -22Q12 -30 30 -18Q42 -4 22 6Q4 4 -6 12Q-32 14 -36 -4Z','#fdeec0');P('M-24 -8Q-12 -18 4 -14Q20 -20 24 -12Q8 -6 -6 -2Z','#fff');Z()
slice_(604,664,-8);slice_(724,650,10)
gr_(812,826,1.28,MU,(5,6,6,5,4,3,2));leaf(792,720,2.6,'#d9822b',-30,'maple');leaf(854,742,2.3,'#c9452f',24,'maple')
def walnut(x,y,s,a=0):G(x,y,s,1,a);E(2,14,20,5,'#000','opacity=".2"');E(0,0,20,17,'#c99a5f');E(-6,-5,9,6,'#e3bd86');L('M0 -17Q6 0 0 17','#8a5f33',3);[L(d,'#a5743f',2) for d in('M-14 -4Q-8 2 -12 10','M8 -10Q14 -2 10 8')];Z()
def fig(x,y,s,op=False):
    G(x,y,s);E(2,2,24,6,'#000','opacity=".2"')
    if op:C(0,-20,23,'#5a3a5f');C(0,-20,19,'#f3e6c8');C(0,-20,14,'#c9455a');[C(9*math.cos(i*.8),-20+9*math.sin(i*.8),1.8,'#f7e0a5') for i in range(8)]
    else:P('M-24 -18Q-22 -40 -4 -50L-3 -60H3L4 -50Q24 -40 24 -18Q18 2 0 1Q-18 2 -24 -18Z','#5a3a5f');P('M-24 -18Q-22 -40 -4 -50Q-14 -26 -10 -1Q-20 -4 -24 -18Z','#3f2745');L('M8 -42Q16 -28 13 -10','#8a6a92',2.6)
    Z()
fig(576,772,1.15);fig(632,790,1.1);fig(690,766,1.05,True);walnut(556,840,1.15,-10);walnut(612,862,1,24);walnut(668,846,1.1,5);walnut(722,868,.95,-14)
R(690,738,0,0,'#000')
leaf(40,560,2.1,'#c9452f',-20,'maple');leaf(520,884,2.1,'#e8b23a',40,'maple');leaf(866,872,2.3,'#d9822b',-50,'oak');leaf(28,884,2.2,'#d9822b',20,'maple');leaf(140,566,1.7,'#e0a83a',60,'oval');leaf(864,610,2,'#b5352f',30,'maple');leaf(450,566,1.7,'#c9452f',10,'oval')
