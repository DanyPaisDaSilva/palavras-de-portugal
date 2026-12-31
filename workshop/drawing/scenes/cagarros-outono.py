# from the photo: a warden in olive jacket, grey-green trousers and brown boots throws a cagarro (dark narrow wings, white belly, yellow bill) from a concrete quay with a dark green rail; choppy turquoise sea; across the water the white town with a two-towered church, the stepped glass hotel, dark harbour wall and fort, green hills. Autumn: morning after the rescue of the young birds, coats, scarves, woollen hats, boxes with holes
skyf('fall',941,420);GR='sea';SK=2;FALL=False
r=random.Random(8)
for x,y,s in((96,150,1.0),(270,96,.6),(700,84,1.15),(860,196,.62),(470,52,.5),(330,214,.42),(556,166,.5)):pc(x,y,s,'#fff','#d5dfe8')
DB,MB,LB,WB='#4a423e','#6d625b','#8f8379','#fbfaf6'
def cag(x,y,s,f=1,r_=0):
    """Cory's shearwater in flight: long narrow dark wings, dark grey-brown above, white below, strong yellow bill with a dark tip"""
    G(x,y,s,f,r_)
    P('M14 -6Q34 -52 84 -78Q128 -96 168 -92Q136 -70 104 -44Q70 -12 34 10Z',MB);P('M20 2Q48 -36 92 -60Q124 -76 150 -82Q120 -56 92 -36Q62 -10 34 10Z',WB);L('M14 -6Q34 -52 84 -78Q128 -96 168 -92',DB,6)
    P('M-52 8L-92 -2L-84 10L-94 20L-50 20Z',DB);P('M-62 12Q-34 -20 14 -20Q52 -20 66 -8Q60 16 22 24Q-24 28 -62 12Z',WB);P('M-62 12Q-34 -22 14 -22Q46 -22 62 -14Q30 -8 0 -4Q-34 0 -62 12Z',MB)
    P('M46 -10Q50 -30 70 -31Q88 -30 90 -17Q84 -4 62 -2Q50 0 46 -10Z',LB);P('M58 -5Q74 -2 88 -12Q80 4 62 4Z',WB);P('M86 -24L108 -20Q116 -17 113 -8Q107 -13 88 -12Z','#f0b92e');P('M104 -21L108 -20Q116 -17 113 -8Q109 -12 104 -13Z','#4a3a30');L('M88 -18H104','#c98a1c',1.8);C(76,-21,3,'#1b1513');C(77,-22,1,'#fff')
    P('M8 -10Q-22 -50 -78 -62Q-130 -72 -172 -52Q-132 -44 -100 -26Q-62 -2 -18 12Q4 14 8 -10Z',MB);P('M8 -10Q-22 -50 -78 -62Q-130 -72 -172 -52Q-120 -58 -76 -46Q-34 -32 -8 0Z',DB);[L(d,LB,2.4,'opacity=".8"') for d in('M-120 -44Q-80 -30 -40 -4','M-92 -48Q-56 -34 -22 -4','M-60 -48Q-32 -34 -8 -6')];Z()
def swimc(x,y,s,f=1):
    """cagarro sitting on the water"""
    G(x,y,s,f);E(0,8,46,6,'#dff3f3','opacity=".8"');P('M-44 -6Q-30 -26 4 -24Q30 -22 34 -6Q24 8 -6 8Q-34 8 -44 -6Z',MB);P('M-10 6Q20 2 34 -8Q30 8 -6 8Z',WB);P('M-46 -8Q-26 -20 6 -14Q-10 0 -46 -8Z',DB);P('M20 -14Q18 -36 34 -40Q50 -40 50 -28Q46 -18 36 -12Z',LB);P('M48 -36L64 -33Q69 -30 66 -24L48 -28Z','#f0b92e');P('M61 -34L64 -33Q69 -30 66 -24L61 -26Z','#4a3a30');C(41,-33,2.3,'#1b1513');Z()
def farb(x,y,s,f=1,r_=0):G(x,y,s,f,r_);P('M-64 -8Q-30 -26 0 -4Q26 -34 66 -30Q36 -16 12 6Q-4 14 -20 6Q-34 -6 -64 -8Z',DB);E(2,3,17,5,WB);P('M16 0L28 1L17 5Z','#f0b92e');Z()
# ---- the far shore
P('M0 306Q120 262 260 280T520 300Q640 296 760 318Q840 330 900 326V372H0Z','#8fb59f');P('M0 330Q90 296 210 304T430 322Q560 322 700 340L900 346V376H0Z','#6fa05f');P('M650 372L664 334Q720 326 800 338Q860 350 900 352V380H650Z','#a58a78');[L(f'M{x} {340+ (x-660)*.05:.0f}l{r.uniform(-4,6):.0f} 24','#8a6f5f',2.4,'opacity=".7"') for x in range(670,896,13)]
[E(r.uniform(0,640),r.uniform(312,336),r.uniform(7,14),r.uniform(4,7),c) for c in('#4f8a4a','#5f9a50','#86b060','#4a7f48')*9]
town(lambda x:0,90,600,342,372,13,wall=['#fff','#fdf8ee','#f6ead6'],roof='#cf6a48',w0=18,w1=28,h0=13,h1=20)
# church with two towers at the left, white with blue
G(40,376,.72);R(-46,-62,92,62,'#fdfdfb');P('M-46 -62Q-30 -66 -22 -82Q0 -100 22 -82Q30 -66 46 -62Z','#fdfdfb');L('M-46 -62Q-30 -66 -22 -82Q0 -100 22 -82Q30 -66 46 -62','#8fb0dd',4);[(R(x-15,-104,30,104,'#fdfdfb'),R(x-15,-104,5,104,'#8fb0dd'),R(x+10,-104,5,104,'#8fb0dd'),round_arch(x-6,-96,12,24,'#5a7aa8'),P(f'M{x-16} -104Q{x-16} -122 {x} -126Q{x+16} -122 {x+16} -104Z','#eef3fb'),L(f'M{x} -126v-9','#5a7aa8',2.4)) for x in(-54,54)];R(-46,-34,92,4,'#8fb0dd');round_arch(-9,-28,18,28,'#5a4a50');[win(x,-54,11,16,'#8fb0dd','#5a7288') for x in(-34,-6,22)];Z()
# stepped glass hotel, harbour wall, fort
for i in range(6):R(420+i*5-i*1.5,338+i*6.2,86+i*1.500,6.4,'#c9dbe3');[R(424+i*4+j*8.6,339+i*6.2,6,4.4,'#6f97ac') for j in range(9)]
P('M0 372H640V384H0Z','#6f665f');[E(x,379+r.uniform(-3,3),7,4,r.choice(('#5a524c','#857b72','#4a433e'))) for x in range(4,640,9)]
P('M586 380L590 344L612 340L640 338L700 340L724 350L728 382Z','#4a4642');P('M586 380L590 344L612 340L610 380Z','#36322f');[L(f'M{x} {y}h{q}','#6b645c',2) for x,y,q in((620,350,16),(654,356,20),(690,362,18),(630,368,22),(676,372,16),(612,360,12))]
# ---- turquoise sea with short steep waves
i='se';A(f'<defs>{grad(i,(0,"#4fb0b0"),(.35,"#2a9396"),(1,"#17697a"))}</defs>');R(0,384,900,520,f'url(#{i})');L('M0 385H730M740 384H900','#e8f7f4',3,'stroke-dasharray="18 9 30 6"')
for y in(404,424,450,480,516,556,602,652,706):
    k=.35+(y-400)/300;x=-r.uniform(0,60)
    while x<900:
        w=r.uniform(46,96)*k;L(f'M{x:.0f} {y+r.uniform(-4,4)*k:.0f}q{w*.3:.0f} {-13*k:.0f} {w*.55:.0f} {-3*k:.0f}t{w*.45:.0f} 0',r.choice(('#7fd0c8','#5fbdb8','#c9efe8')),3*k+.8,'opacity=".8"')
        if r.random()<.3:P(f'M{x:.0f} {y-8*k:.0f}q{12*k:.0f} {-10*k:.0f} {26*k:.0f} {-3*k:.0f}q{14*k:.0f} {-6*k:.0f} {22*k:.0f} {5*k:.0f}q{-22*k:.0f} {7*k:.0f} {-48*k:.0f} {-2*k:.0f}Z','#fff','opacity=".92"')
        x+=w*r.uniform(1.05,1.5)
rowboat(770,452,.7,'#2c6fb8','#fff',1,True);sail(850,424,.34,'#fff','#c9301f');rowboat(120,470,.52,'#c9301f','#f4b41a',1,True)
swimc(590,496,.62);swimc(640,446,.5,-1);swimc(548,600,.62,-1);swimc(462,664,.86);swimc(806,590,.7,-1)
G(476,560,.9);E(0,2,26,6,'#dff3f3','opacity=".7"');P('M-15 0L-9 -34H9L15 0Z','#e8622a');R(-3,-52,6,20,'#4a4a50');C(0,-55,6,'#f4d13a');R(-13,-16,26,6,'#fff');Z()
for x,y,s,f,a in((210,60,.62,1,-8),(420,150,.52,-1,6),(560,96,.6,1,-14),(820,130,.5,-1,0),(60,250,.46,1,-6),(752,262,.44,1,4),(846,44,.72,1,-10),(462,214,.62,1,4),(590,224,.8,-1,-8),(900,300,.0001,1,0)):farb(x,y,s,f,a)
# ---- the quay
P('M0 770L300 748L560 760L610 792L900 806V900H0Z','#b9b0a4');P('M300 748L560 760L610 792L596 806L540 778L300 764Z','#6b625b');P('M0 770L300 748V764L0 788Z','#d6cec2')
for _ in range(80):x,y=r.uniform(0,900),r.uniform(796,898);E(x,y,r.uniform(5,22),r.uniform(1.6,4.4),r.choice(('#a1978b','#cfc6b9','#8f857a')),'opacity=".75"')
[P(d,c) for d,c in(('M60 812l40 -6l22 9l-34 8Z','#8f857a'),('M640 840l46 -5l16 9l-40 6Z','#8f857a'),('M330 780l60 -5l24 10l-50 7Z','#8a7a4a'),('M420 776l46 1l20 12l-52 -2Z','#c98f3a'))];[L(d,'#8f857a',2.6) for d in('M0 846L240 830L300 900','M560 900L620 850L900 866')]
GR_,GD='#3f6f68','#274a46'
def rail(pts,tp,lw=8):
    """posts (x, foot y, height); two bars between them"""
    for h in(1,.46):L('M'+'L'.join(f'{x} {y-q*h:.0f}' for x,y,q in pts),GD,lw+1);L('M'+'L'.join(f'{x} {y-q*h-1.5:.0f}' for x,y,q in pts),GR_,lw*.5)
    for x,y,q in pts:R(x-5,y-q,10,q,GD);R(x-5,y-q,4,q,GR_);C(x,y-q,9,GD);C(x-1,y-q-2,4,'#6fa59a');C(x,y-q*.46,8,GD);E(x,y,13,4,GD)
rail([(-30,812,190),(100,796,176)],0,7)
# ---- the warden throwing the bird, seen from behind and the side as in the photo
G(-54,300,1.37);E(196,414,66,9,'#000','opacity=".22"')
J,JD,JL,T,TD='#6b5d3a','#4a3f27','#86764d','#5f6f63','#465349'
P('M186 246L176 306L150 392L172 402L202 330L208 300Z',TD);P('M186 262Q206 300 200 340L206 394L230 390L224 318Q230 280 218 250Z',T);P('M168 246Q160 290 164 316L144 396L168 404L196 326L218 250Z',T);P('M168 246Q160 290 164 316L144 396L152 399L178 320L184 250Z',TD,'opacity=".6"');R(166,294,22,24,TD,'rx="4" opacity=".55"');L('M200 330Q208 340 222 336M160 338Q172 346 184 342',TD,2)
P('M136 414Q138 398 146 392L170 400Q176 408 172 420L140 422Q134 420 136 414Z','#7a4f2f');P('M204 396L228 388Q246 398 250 408Q250 416 240 417L208 416Q200 406 204 396Z','#8a5a36');R(136,417,38,5,'#3a2a20','rx="2"');R(206,413,44,5,'#3a2a20','rx="2"');[L(d,'#d9b27a',1.6) for d in('M150 400l10 4M147 406l11 4','M222 394l8 6M228 392l9 6')]
P('M238 156Q262 164 284 166L298 158L304 166L288 180Q260 184 240 180Z',JD);C(304,160,7,SKIN[1]);L('M305 158l9 -6M307 161l10 -3M306 164l9 1',SKIN[1],3.6)
P('M206 142Q224 130 244 140Q252 160 246 190Q242 230 230 256Q196 258 166 248Q170 200 186 168Q194 148 206 142Z',J);P('M206 142Q194 148 186 168Q170 200 166 248L184 252Q188 200 214 160Z',JD,'opacity=".7"');L('M240 190Q236 226 226 252M168 238Q200 250 230 246',JD,2.4)
P('M226 140Q242 136 256 146Q280 144 306 128L314 138Q290 162 256 170Q236 172 224 160Z',JL);L('M256 146Q266 154 262 166',JD,2);C(318,128,8,SKIN[1]);L('M322 124l10 -4M324 128l11 0M322 132l9 4',SKIN[1],4)
P('M208 140Q222 130 240 136L238 146Q222 144 210 150Z','#c9452f');P('M212 146Q200 168 206 186L216 186Q214 168 224 150Z','#c9452f');L('M206 180h9','#fff',2)
P('M216 126L238 126L238 140Q226 144 217 138Z',SKIN[1]);P('M212 118Q210 104 226 102Q244 102 246 118Q248 134 236 138Q216 140 212 118Z',SKIN[1]);P('M209 122Q206 100 224 97Q242 95 246 110Q236 112 232 118Q230 128 222 134Q212 134 209 122Z','#2f2622');E(230,122,3.4,5,SKIN[0]);L('M242 130q3 0 4 -2','#9c4a3a',1.8);C(242,119,1.6,'#2b2320');P('M246 118l5 6l-5 2Z',SKIN[1]);Z()
cag(590,360,1.12,1,-10)
# ---- the others by the rail: a volunteer with the box, two children
rail([(560,784,170),(724,806,196),(888,834,226)],0,8)
def box(x,y,s,open_=True):
    G(x,y,s);E(2,1,48,7,'#000','opacity=".2"');P('M-44 -52H44V0H-44Z','#c99a5f');P('M-44 -52H-20V0H-44Z','#a87c46');P('M-44 -52L-34 -66H54L44 -52Z','#7a5a36');P('M44 -52L54 -66V-12L44 0Z','#8f6a3f');[C(a,b,4,'#4a3624') for a,b in((-4,-34),(12,-34),(28,-34),(4,-20),(20,-20))]
    if open_:P('M-44 -52L-62 -40L-54 -60L-34 -66Z','#dbb07a');P('M-44 -52H44L36 -38H-38Z','#dbb07a')
    Z()
person(664,892,318,'#e07a2f','#3f4a5a','#6b4a34',SKIN[0],neck='#2f6a8f',hat='wool',hatc='#fff6e2',arms=[(HOLD,None),(HOLDR,None)])
G(684,700,1.0);P('M14 -50Q8 -88 30 -92Q52 -92 52 -76Q48 -60 46 -30H12Z',LB);P('M50 -86L70 -82Q76 -78 72 -70L50 -75Z','#f0b92e');P('M66 -83L70 -82Q76 -78 72 -70L66 -73Z','#4a3a30');C(41,-82,2.8,'#1b1513');C(41.8,-83,.9,'#fff');Z();box(664,744,1.5);[C(a,714,13,SKIN[0]) for a in(598,730)]
person(794,890,226,'#c9452f','#3f4f7a','#8a5a2c',SKIN[0],skirt=True,neck='#f3e2c0',hat='wool',hatc='#2f7a5a',arms=[(UP,None),(DNR,None)]);person(866,894,186,'#2f7a8f','#4a3a30','#4a3426',SKIN[1],neck='#e8b23a',hat='wool',hatc='#c9452f',arms=[(UP,None),(DNR,None)])
box(404,890,1.1,False);box(502,894,1.0);box(404,832,.86,False)
[(E(58,868-i*7,46-i*3,14-i,'#a87c46'),E(58,865-i*7,46-i*3,14-i,'#d9b27a')) for i in range(4)];E(58,842,20,6,'#8f6a3f');L('M98 868Q130 880 150 896','#d9b27a',7)
litter(296,340,860,896,3,1.3)
