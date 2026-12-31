# from the photos: a woman of Nazaré between the tilted net frames on which split fish dry in the sun; empty beach, painted boats on blocks, Sítio and the lift, white houses at the right; grey autumn sky
skyf('rainy',461,300);GR='none';SK=2;FALL=False
lowsun(470,84,38);[P(f'M{470+a} 110L{470+a*3.4-26} 330H{470+a*3.4+30}Z','#fff3cf','opacity=".20"') for a in(-80,-36,10,56)]
for x,y,s,a,b in((110,64,1.05,'#f2f4f5','#8fa0ae'),(300,40,.8,'#dfe5e9','#8fa0ae'),(250,140,1.0,'#fff','#a9b8c4'),(680,60,1.05,'#e6ebee','#8fa0ae'),(840,150,.7,'#fff','#a9b8c4'),(60,190,.8,'#fff','#a9b8c4'),(610,170,.75,'#fff','#b5c2cc')):pc(x,y,s,a,b)
# sea with big waves
i='sw';A(f'<defs>{grad(i,(0,"#4f7f95"),(1,"#5fa5a5"))}</defs>');R(0,252,420,110,f'url(#{i})')
for x,y,w,s in((0,276,120,.8),(120,286,130,.9),(20,306,150,1.2),(190,312,120,1.2),(0,334,200,1.5)):L(f'M{x} {y}q{w*.12} {-14*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0','#f2fafa',6*s);L(f'M{x+8} {y+8*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0','#a9d5d3',3.500*s)
RK=('#b98a5c','#8a5f3f','#d9ab78','#a5744a','#c99a68')
q=random.Random(3);D='M176 270L182 246L206 236L250 230L300 214L356 204L420 196L500 188L640 184L760 196V336H420L330 300L250 282Z';P(D,RK[0]);k=len(o);A(f'<clipPath id="k{k}"><path d="{D}"/></clipPath><g clip-path="url(#k{k})">')
for _ in range(170):x,y=q.uniform(170,480),q.uniform(186,320);w=q.uniform(12,28);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.6:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.2:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(RK[1:]),f'opacity="{q.uniform(.4,.75):.2f}"')
P('M356 204L420 196L500 188L640 184L760 196V336H470Q440 250 356 204Z','#8a8a4f');[bush(x,y,r,'#6a6f3a','#8a8a45','#a9a05a') for x,y,r in((470,220,10),(500,250,12),(540,214,9),(600,250,12),(620,214,10),(560,280,11))];Z()
P('M150 270l10 -11l12 3l6 9Z',RK[1]);L('M142 271q8 5 16 0t22 0','#fff',3);R(190,236,20,12,'#d9c9a8');R(196,226,8,12,'#c9301f');P('M194 226h12l-6 -8Z','#c9301f')
random.seed(6);x=262
while x<640:w=rnd(17,26);yy=222-(x-262)*.16 if x<440 else 194-(x-440)*.05;h=rnd(14,22);R(x,yy-h+6,w,h,'#f7f3ec');R(x,yy-h+6,w*.22,h,'#ccd2dc');P(f'M{x-2:.0f} {yy-h+6:.0f}L{x+w/2:.0f} {yy-h-1:.0f}L{x+w+2:.0f} {yy-h+6:.0f}Z','#c9583a');[R(x+w*z,yy-h+10,3.4,5,'#41608a') for z in(.34,.66)];x+=w+rnd(-1,3)
L('M520 192L580 330','#e3d6bd',11);L('M520 192L580 330','#8f8068',2.6);G(546,252,.52);R(-13,-15,26,24,'#f4b41a','rx="3"');R(-13,-15,26,7,'#d9362b','rx="3"');[R(a,-6,7,8,'#2f4a5e') for a in(-10,3)];Z()
# town houses at the right: white blocks of flats with an orange roof, lamp posts
for x,y,w,h,rf in((604,344,92,96,0),(690,344,80,122,1),(764,344,86,88,0),(842,344,70,112,1)):
    R(x,y-h,w,h,'#f6f2ea');R(x,y-h,w*.14,h,'#cfd4dc');(P(f'M{x-5} {y-h}L{x+12} {y-h-20}H{x+w-12}L{x+w+5} {y-h}Z','#d5623f'),[L(f'M{x+12+i*9} {y-h-18}l-4 16','#a8432f',1.6) for i in range(int((w-20)/9))]) if rf else R(x-3,y-h-5,w+6,6,'#d9d2c4')
    for j in range(int(h//30)):
        for i in range(int(w//24)):a=x+12+i*24;b=y-h+9+j*30;R(a,b,11,15,'#4f6a86');R(a,b+7,11,1.4,'#fff');R(a-3,b+15,17,3,('#d9ccb4','#c9583a','#8fa9bf')[(i+j)%3])
R(600,338,300,8,'#b9ab92');lamp(668,346,.62,'#5a646c');lamp(866,346,.62,'#5a646c')
# empty beach
P('M0 352Q140 338 300 350L460 330L600 344H900V420H0Z','#bfdcda');L('M0 352Q140 338 300 350L440 334','#fff',7);GP('M0 360Q140 346 300 358L470 334L600 344H900V900H0Z','#ecd7b2','#d3ab74')
for _ in range(170):y=rnd(372,892);k=(y-340)/560;x=rnd(0,900);L(f'M{x:.0f} {y:.0f}q{10+20*k:.0f} {-2-5*k:.0f} {20+40*k:.0f} 0',pick(('#c49a64','#f3e2c0')),1.4+2*k,'opacity=".6"')
def nboat(x,y,s,c,band='#fff',rim='#d9362b',low='#8a3f2a',f=1):
    G(x,y,s,f);P('M-150 6H180L240 22H-120Z','#000','opacity=".14"')
    for a in(-96,30):R(a,-14,54,20,'#6f6a66');R(a-10,-22,76,10,'#8a4a2f')
    P('M-168 -96Q-20 -74 176 -152L166 -120Q140 -50 92 -22Q-40 -10 -132 -26Q-160 -50 -168 -96Z',c);P('M-145 -44Q-10 -28 122 -48Q108 -30 92 -22Q-40 -10 -132 -26Q-140 -34 -145 -44Z',low);P('M-168 -96Q-20 -74 176 -152L170 -128Q-10 -46 -163 -72Z',band);L('M-168 -96Q-20 -74 176 -152',rim,7);L('M-163 -72Q-10 -46 170 -128',rim,4)
    P('M-150 -92Q-20 -76 120 -124Q-10 -104 -150 -92Z','#2c5f8f');P('M176 -152L186 -162L180 -134L166 -120Z',rim);G(104,-88,1);R(-3,-11,6,22,'#c9301f');R(-11,-3,22,6,'#c9301f');Z();C(142,-122,7,'#fff');C(142,-122,3.4,'#1f3a6a');Z()
nboat(330,398,.40,'#2c6fc0','#fff','#d9362b','#1f3f6a');nboat(110,424,.62,'#c9301f','#fff','#1f3a6a','#2b2b33');nboat(676,402,.44,'#f4f1e8','#d9362b','#2c6fc0','#8a3f2a',-1)
# a few walkers in coats, a child with a kite
person(476,424,84,'#2f5f7a','#3a3f4a','#4a3426',SKIN[1],neck='#c9452f',hat='flat');person(516,428,78,'#8a4a8f','#4a3a50','#8a5a2c',SKIN[0],neck='#f0c14b',hat='wool',skirt=True);dog(560,432,.42);person(418,420,62,'#f0b92e','#3a4a6a','#4a3426',SKIN[0],hat='wool',hatc='#c9301f',arms=[(HOLD,None),(UPR,None)])
L('M433 362Q400 240 392 176','#5a5048',2);kite(388,122,1.05,'#d9362b','#f4b41a')
gull(170,66,1.05);gull(570,96,1,-1);gull(66,150,.95);gull(744,120,.95);gull(850,56,1.05,-1);birds((210,210,1),(660,40,1.1),(290,96,1),c='#4a5560')
# ---- post and beam as in the photo
def post(x,y0,y1,w):R(x,y0,w,y1-y0,'#8a5a38');R(x,y0,w*.32,y1-y0,'#5f3a22');[L(f'M{x+w*.6} {y}v{rnd(20,46):.0f}','#6f4529',2) for y in range(int(y0)+20,int(y1)-30,70)]
E(862,880,60,9,'#000','opacity=".16"');post(846,180,884,34);P('M770 206L900 150V188L776 238Z','#8a5a38');P('M770 206L900 150V160L771 215Z','#b07a4c');C(862,196,4,'#3a2a20')
# ---- the net frames
def split(x,y,s,r=0,c=0):
    """a fish cut open: silver head above, pink flesh, tail below"""
    G(x,y,s,1,r);a,b,d=(('#d9a094','#b56f66','#efc9bd'),('#cf8f86','#a5605a','#e6b9ad'),('#e0b0a0','#bd7d70','#f5d9cd'))[c];P('M0 -10Q17 -8 16 14Q13 36 4 50L9 64L0 58L-9 64L-4 50Q-13 36 -16 14Q-17 -8 0 -10Z',a);P('M0 -10Q17 -8 16 14Q13 36 4 50H0Z',b,'opacity=".45"');L('M0 -6V50',d,2.6);[L(f'M0 {4+i*9}l{-10+i*1.5} -5M0 {4+i*9}l{10-i*1.5} -5',d,1.4) for i in range(5)]
    P('M-8 -8Q-11 -24 0 -31Q11 -24 8 -8Q0 -3 -8 -8Z','#aebfcc');P('M0 -31Q11 -24 8 -8Q0 -3 0 -8Z','#6f8494');C(-3,-19,3,'#fff');C(-3,-19,1.6,'#1b1f26');Z()
def octo(x,y,s):
    G(x,y,s);[L(f'M{a*.3} 6Q{a*1.1} 30 {a} {b}q{(-6 if a<0 else 6)} 12 {(-14 if a<0 else 14)} 4','#b56a5a',8) for a,b in((-40,44),(-26,66),(-9,76),(9,76),(26,66),(40,44))];[C(a*.8,b-14,2.2,'#f3d0c2') for a,b in((-38,44),(-24,62),(-8,70),(9,70),(26,62),(40,44))];E(0,-14,20,26,'#c97f6c');E(-5,-20,8,13,'#e0a493');L('M-12 4Q0 12 12 4','#9a5446',3);Z()
def frame(tl,tr,br,bl,cols,rows,s,seed,slat=('#c4853f','#e0a55c','#8f5a28'),special=None):
    q=random.Random(seed);f=lambda u,v:((1-v)*((1-u)*tl[0]+u*tr[0])+v*((1-u)*bl[0]+u*br[0]),(1-v)*((1-u)*tl[1]+u*tr[1])+v*((1-u)*bl[1]+u*br[1]))
    P(f'M{bl[0]} {bl[1]}L{br[0]} {br[1]}L{br[0]+30} {br[1]+16}H{bl[0]+20}Z','#000','opacity=".16"')
    for i in range(1,26):a,b=f(i/26,0),f(i/26,1);L(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}','#6d6a62',1,'opacity=".55"')
    for i in range(1,32):a,b=f(0,i/32),f(1,i/32);L(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}','#6d6a62',1,'opacity=".55"')
    def bar(a,b,w):L(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}',slat[2],w+4,);L(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}',slat[0],w);L(f'M{a[0]:.0f} {a[1]-w*.28:.0f}L{b[0]:.0f} {b[1]-w*.28:.0f}',slat[1],w*.28)
    for v in(.30,.64):bar(f(0,v),f(1,v),11)
    for j in range(rows):
        for i in range(cols):
            u=(i+.5+(.18 if j%2 else -.18))/cols;v=(j+.42)/rows
            if special and special(u,v):continue
            x,y=f(u,v);split(x,y,s*(.92+.16*v),q.uniform(-9,9),q.randrange(3))
    for a,b in((tl,tr),(bl,br),(tl,bl),(tr,br)):bar(a,b,15)
    for a in(tl,tr):L(f'M{a[0]} {a[1]-9}V{a[1]+12}','#2f7fc0',19)
frame((36,474),(318,462),(382,846),(4,858),7,5,1.0,1)
f2=lambda u,v:(.0 if 0 else (u>.52 and .36<v<.64))
frame((584,470),(806,456),(884,850),(616,858),6,6,.80,2,('#a5673a','#c98a55','#6f3f22'),f2);octo(778,628,.86)
# ---- the woman: flowered dark blouse, tied headscarves, plaid skirt, shawl
WX,WY,WH=486,880,372
def cloth_():pass
person(WX,WY,WH,'#23242e','#6b4a5a','#3a2a22',SKIN[1],skirt=True,arms=[('M-19 -110Q-36 -96 -28 -76',None),('M19 -110Q44 -106 56 -118',None)])
G(WX,WY,WH/150);k=len(o);A(f'<clipPath id="sk{k}"><path d="M-20 -72L-29 -28H29L20 -72Z"/></clipPath><g clip-path="url(#sk{k})">');R(-30,-74,60,48,'#7a5a3f');[R(-30,y,60,2.6,c) for y,c in((-70,'#c9a24a'),(-62,'#3f5a4a'),(-54,'#c9a24a'),(-46,'#3f5a4a'),(-38,'#c9a24a'),(-32,'#3f5a4a'))];[L(f'M{x*.72} -72L{x} -28',c,2.2,'opacity=".85"') for x,c in((-25,'#3f5a4a'),(-17,'#d9b45a'),(-9,'#3f5a4a'),(0,'#d9b45a'),(9,'#3f5a4a'),(17,'#d9b45a'),(25,'#3f5a4a'))];P('M-20 -72L-29 -28H-12L-6 -72Z','#000','opacity=".18"');Z()
R(-21,-75,42,5,'#f3ead6')
for x,y,c in((-15,-84,'#d9362b'),(-7,-94,'#f4b41a'),(-16,-102,'#f58ac2'),(3,-84,'#fff'),(12,-94,'#d9362b'),(4,-104,'#f4b41a'),(15,-81,'#f4b41a'),(-4,-80,'#7fb4e0'),(-12,-93,'#fff'),(14,-104,'#f58ac2')):[C(x+2.2*math.cos(a),y+2.2*math.sin(a),1.6,c) for a in(0,1.257,2.513,3.77,5.027)];C(x,y,1.2,'#7a3f1a' if c!='#fff' else '#f4b41a')
P('M-10 -120L0 -102L10 -120','none','stroke="#f3ead6" stroke-width="2.4" stroke-dasharray="2.4 1.6"')
# shawl on her shoulders
P('M-12 -121Q-30 -118 -29 -92L-17 -100L-9 -114ZM12 -121Q30 -118 29 -96L18 -102L9 -114Z','#8f3f4a');[L(d,'#c97a80',1.300) for d in('M-26 -96L-13 -117','M-22 -98L-11 -115','M25 -99L13 -117','M21 -101L11 -115')];[L(f'M{x} {y}v5','#8f3f4a',1.500) for x,y in((-28,-92),(-25,-94),(-22,-97),(-19,-99),(28,-96),(25,-98),(21,-101))]
# black kerchief with the golden patterned one tied on top
P('M-15 -138Q-19 -114 -13 -108L-9 -120L-12 -136ZM15 -138Q19 -114 13 -108L9 -120L12 -136Z','#1f1f28');P('M-16 -136Q-19 -158 0 -159Q19 -158 16 -136Q10 -146 0 -146T-16 -136Z','#1f1f28');P('M-14 -141Q-15 -157 0 -157Q15 -157 14 -141Q7 -148 0 -148T-14 -141Z','#d9a53a');[C(x,y,1.500,c) for x,y,c in((-9,-148,'#3f7a52'),(-3,-152,'#c9301f'),(4,-151,'#3f7a52'),(10,-147,'#c9301f'),(0,-155,'#fff6df'))];P('M-4 -156Q-12 -166 -15 -158Q-10 -153 -2 -155ZM4 -156Q12 -166 15 -158Q10 -153 2 -155Z','#d9a53a');C(0,-156,2.4,'#b5852a');Z()
split(626,574,1.0,8,2)
# ---- things on the sand in front
def fbox(x,y,s,cs):
    G(x,y,s);E(4,2,76,9,'#000','opacity=".18"');P('M-70 -40H70L62 0H-62Z','#5f3a22');Z();[fish(x+rnd(-34,34)*s,y-(38+j*6)*s,.62*s,pick(cs),'#5d7f98',1 if j%2 else -1,rnd(-10,10)) for j in range(5)];G(x,y,s);P('M-74 -30H74L64 0H-64Z','#c4915a');[L(f'M-72 {b}H72','#8d5a30',2.4) for b in(-20,-10)];R(-76,-34,152,6,'#e0b47a','rx="2"');Z()
fbox(84,890,1.0,('#a9bfce','#8fb0c4','#c4d3dd'));cat(214,890,.95,'#8d8a90','#6a6870');stand(330,884,1.35,-1);G(588,888,1);E(3,2,40,7,'#000','opacity=".2"');P('M-34 -44H34L26 0H-26Z','#3f7fae');P('M-34 -44H-18L-14 0H-26Z','#2f6088');E(0,-44,34,8,'#f6f8fa');[C(rnd(-20,20),-46+rnd(-3,3),2.4,'#dfe6ea') for _ in range(9)];L('M-33 -44Q0 -84 33 -44','#2b3a48',3);Z();pigeon(700,884,.0001);stand(770,890,1.5,1);[P(f'M{x} {y}q8 -12 18 0q-8 6 -18 0Z',c) for x,y,c in((660,880,'#f3e0d0'),(690,890,'#e0b8a0'),(420,892,'#f3e0d0'),(260,880,'#e0b8a0'))]
