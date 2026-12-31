# from the photo: the big cabbage tureen from the front, drawn in its own proportions: overlapping leaves with a thick white rib, crinkled glossy green, wavy rim, leaf lid; behind it a woman painting a piece by hand, the park of Caldas in autumn through the window
skyf('fall',481,10);GR='table';SK=4;IN=1;FALL=False
G1,G2,G3,G4='#1f5a37','#2f7a48','#5f9f68','#a9cf9a';WV='#f6f7ea'
R(0,0,900,900,'#ecdcbc');[R(x,0,2,480,'#d9c59c') for x in range(30,900,60)];R(0,0,900,16,'#8a5a36');R(0,16,900,5,'#5f3a22')
# window: lake, boats and golden trees of the park
R(392,40,476,350,'#7a4f30');R(402,50,456,330,'#5f3a22');k=len(o);A('<clipPath id="wn"><rect x="410" y="58" width="440" height="314"/></clipPath><g clip-path="url(#wn)">');GP('M410 58H850V260H410Z','#7fb4d8','#ffe9c4');lowsun(690,102,22);fc(500,96,.5);fc(790,86,.44);birds((590,90,.9),(620,108,.7))
woods(212,60,15,28,20,400,860);[ft(x,y,s,h) for x,y,s,h in((440,256,1.15,'orange'),(536,250,.95,'gold'),(604,248,.72,'red'),(800,254,1.2,'gold'),(726,250,.8,'orange'))]
with evergreen():cyp(666,250,84);cyp(486,250,70)
GP('M410 246Q600 236 850 248V380H410Z','#b9a752','#8f8a45');GP('M410 290Q520 258 650 262T850 280V346Q700 372 560 352T410 340Z','#a9cbd6','#5f9aae');ripples(280,340,9,'#e8f5f8',x0=430,x1=840)
[C(x,y,3.4,pick(LEAF)) for x,y in[(rnd(420,840),rnd(290,345)) for _ in range(20)]];rowboat(560,318,.5,'#c9301f');[bust(x,310,40,c,'#3a3f4a','#4a3426',SKIN[i],hat='wool',neck=True) for i,(x,c) in enumerate(((548,'#2f6a8f'),(572,'#e0a83a')))];rowboat(560,318,.5,'#c9301f');swan(730,316,.6,-1);duck(662,330,.6);litter(410,850,350,372,18,.8);blowing(6,430,830,130,240,.6)
Z();R(626,50,10,330,'#7a4f30');R(402,206,456,9,'#7a4f30');R(378,380,504,18,'#9a6a42');R(378,380,504,5,'#c4915a')
# checked curtains
def curt(x0,x1,f):
    P(f'M{x0} 26H{x1}Q{x1-f*6} 150 {x1-f*34} 250Q{x1-f*16} 330 {x1-f*30} 384H{x0}Z','#fff6e4');[L(f'M{x0+f*q} 28Q{x0+f*(q-2)} 200 {x0+f*q*.72:.0f} 382','#d9762f',3,'opacity=".6"') for q in(10,26,42,58)];[L(f'M{x0} {y}h{f*(66-abs(y-190)*.05):.0f}','#c9452f',3,'opacity=".45"') for y in range(48,380,26)];L(f'M{x1-f*30} 250H{x0}','#c9452f',8)
curt(384,456,1);curt(876,806,-1);R(370,22,520,9,'#8d5a36','rx="4"')
# shelf at the left: white pieces waiting for colour, painted ones beside them
A('<g transform="translate(0 16)">');R(20,96,330,13,'#9a6a42');R(20,109,330,5,'#5f3a22')
def leafplate(x,y,r,k=1,c=(G1,G2,G3),n=9,rib=WV):
    """dish in the shape of a cabbage leaf"""
    G(x,y,r/60);E(4,7,62,60*k+3,'#000','opacity=".18"');pts=[(60*(1+.07*(-1)**i)*math.cos(i*math.pi/n),60*k*(1+.07*(-1)**i)*math.sin(i*math.pi/n)) for i in range(2*n)];d='M'+' '.join(('Q' if i%2 else '')+f'{a:.1f} {b:.1f}' for i,(a,b) in enumerate(pts+[pts[0]]))+'Z'
    d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'+''.join(f'Q{pts[i][0]*1.1:.1f} {pts[i][1]*1.1:.1f} {pts[(i+1)%(2*n)][0]:.1f} {pts[(i+1)%(2*n)][1]:.1f}' for i in range(1,2*n,2))+'Z';P(d,c[2]);E(0,0,53,53*k,c[1]);kk=len(o);A(f'<clipPath id="lp{kk}"><ellipse cx="0" cy="0" rx="53" ry="{53*k}"/></clipPath><g clip-path="url(#lp{kk})">')
    for _ in range(90):a=rnd(0,6.28);q=53*math.sqrt(random.random());E(q*math.cos(a),q*k*math.sin(a),rnd(2,4.500),rnd(1.500,3.2)*max(.5,k),pick((c[0],c[2],c[0])),'opacity=".75"')
    Z();L(f'M0 {54*k}Q3 0 0 {-50*k}',rib,4.6);[L(f'M{0} {b*k}Q{s_*18} {(b-8)*k} {s_*w} {(b-20)*k}',rib,2.6) for b,w in((36,34),(18,42),(0,42),(-18,36),(-32,24)) for s_ in(-1,1)];Z()
leafplate(74,54,38);G(178,96,1);P('M-26 0Q-38 -34 -20 -58L-26 -72H26L20 -58Q38 -34 26 0Z','#fbf8f0');P('M-26 0Q-38 -34 -20 -58L-26 -72H-12Q-22 -34 -12 0Z','#d5cfc0');L('M27 -54Q52 -52 42 -30T24 -14','#fbf8f0',6);Z()
leafplate(276,54,36,1,('#b5652f','#d9893a','#f0b45a'))
# small mugs and a string of leaves under the shelf
for x,c,d in((60,'#c9452f','#8f2a20'),(118,G2,G1),(330,'#e0a83a','#a5751f')):L(f'M{x} 114v8a6 6 0 1 0 7 5','#8a929a',3.4);R(x-17,132,34,33,c,'rx="6"');R(x-17,132,10,33,d,'rx="5"');E(x,133,16,4,'#fff6df');L(f'M{x+14} 139q14 2 10 12t-11 7',d,4.4)
Z()
# ---- the woman who paints by hand
R(0,470,900,20,'#7a4f30','opacity="0"')
G(182,600,2.75)
P('M-22 -30Q-28 -112 -12 -120H12Q28 -112 22 -30Z','#8a3f4f');P('M-22 -30Q-28 -112 -12 -120H-4Q-13 -96 -12 -30Z','#000','opacity=".16"');P('M-13 -112L-15 -30H16L13 -112L8 -98H-8Z','#f6eedc');L('M-13 -112L-9 -120M13 -112L9 -120','#f6eedc',3);[C(x,y,1.500,c) for x,y,c in((-6,-76,G2),(4,-82,'#d9762f'),(9,-70,'#c9452f'),(-9,-66,'#e0a83a'),(1,-68,G2))]
R(-5,-126,10,10,SKIN[0]);C(0,-137,14,SKIN[0]);C(-6,-135,1.7,'#2b2320');C(4,-135,1.7,'#2b2320');L('M-7 -128Q-2 -125 3 -128','#9c4a3a',1.7);C(-9,-131,2.4,'#e8947a','opacity=".6"');C(8,-131,2.4,'#e8947a','opacity=".6"');P('M-15 -134Q-17 -155 0 -155Q17 -155 15 -134Q8 -147 0 -146T-15 -134Z','#8a8378');C(0,-157,7.500,'#8a8378');L('M-6 -159q6 -5 12 0','#b9b4ad',1.500);[C(x,-136,4.4,'none','stroke="#5a4636" stroke-width="1.1"') for x in(-6,4)];L('M-1.500 -136h1','#5a4636',1.1)
P('M-14 -124Q0 -114 14 -124L15 -115Q0 -104 -15 -115Z','#e0a83a');[L(f'M{x} -118l1 6','#fff',1.4,'opacity=".6"') for x in(-9,-3,3,9)]
Z()
# the piece in her hands: a small leaf dish, half green, half still white; brush with green colour
leafplate(156,404,58,1,('#cfd5c4','#eef0e4','#fffdf6'),9,G2);k=len(o);A('<clipPath id="hp"><path d="M90 330H156V480H90Z"/></clipPath><g clip-path="url(#hp)">');leafplate(156,404,58);Z();L('M156 452Q159 404 156 354',WV,4.4)
G(182,600,2.75);L('M-20 -108Q-44 -94 -30 -72','#8a3f4f',11);C(-29,-70,6,SKIN[0]);L('M20 -108Q42 -84 22 -78','#8a3f4f',11);C(18,-78,6,SKIN[0]);L('M34 -96L-2 -66','#c98a4a',2.4);L('M1 -68L-5 -63','#2b2b33',3.4);L('M-4 -64L-8 -60.500',G2,3.4);Z()
# ---- table
wood(486,'#c08850','#8a5a34','#6f4526');R(0,478,900,12,'#dba56c')
GP('M330 486H900V900H230Z','#fbf4e4','#ead9b8');[L(f'M{330+(900-330)*q:.0f} 486L{230+(900-230)*q:.0f} 900','#d98a4a',7,'opacity=".5"') for q in(.06,.22,.38,.54,.70,.86)];[L(f'M{330-(y-486)*.2416:.0f} {y}H900','#c9553a',6,'opacity=".42"') for y in(506,548,602,668,748,842)];L('M330 486L230 900','#c9553a',5)
# colours and brushes
for x,y,c in((44,560,G2),(108,548,'#d9762f'),(206,540,'#c9301f'),(262,556,'#e8b23a')):E(x+3,y+3,27,8,'#000','opacity=".2"');R(x-24,y-34,48,34,'#f4efe4','rx="6"');R(x-24,y-34,14,34,'#cfc6b4','rx="5"');E(x,y-34,24,7,'#e6dfcf');E(x,y-33,19,5,c);P(f'M{x+4} {y-32}q4 14 -1 22q-6 -8 -4 -22Z',c)
G(60,690,1);E(4,2,34,8,'#000','opacity=".2"');P('M-28 -62H28L24 0H-24Z','#5f8fa8');P('M-28 -62H-12L-12 0H-24Z','#41697f');[L(d,c,5) for d,c in(('M-12 -60L-26 -120','#c98a4a'),('M0 -60L2 -132','#a5622a'),('M12 -60L30 -116','#c98a4a'))];[P(d,c) for d,c in(('M-31 -120L-20 -122L-28 -142Z','#4a3a30'),('M-4 -130H8L2 -154Z','#5a4636'),('M25 -116L36 -112L38 -136Z','#4a3a30'))];E(0,-62,28,7,'#7fa9bd');Z()
# ---- the tureen. photo coordinates, 763 wide, enlarged .80
TX,TY_,TS=548,826,.80
E(TX+6,TY_+2,196,20,'#000','opacity=".22"');E(TX+20,TY_+10,270,18,'#000','opacity=".10"');A(f'<g transform="translate({TX} {TY_}) scale({TS}) translate(-380 -742)">')
def crinkle(d,box,n,seed,cd=(G1,'#26683f','#184a2c'),base='#4f9159',net='#8fbf86'):
    """savoy cabbage skin under a gloss: dark cells between light veins"""
    q=random.Random(seed);k=len(o);P(d,base);A(f'<clipPath id="cr{k}"><path d="{d}"/></clipPath><g clip-path="url(#cr{k})">');x0,y0,x1,y1=box;s=math.sqrt((x1-x0)*(y1-y0)/n);y=y0
    while y<y1:
        x=x0+q.uniform(-s,0)
        while x<x1:w=s*q.uniform(.6,1.25);h=s*q.uniform(.42,.66);A(f'<ellipse cx="{x+w/2:.0f}" cy="{y+q.uniform(-5,5):.0f}" rx="{w*.5:.1f}" ry="{h*.62:.1f}" fill="{q.choice(cd)}" opacity="{q.uniform(.6,.95):.2f}" transform="rotate({q.uniform(-38,38):.0f} {x+w/2:.0f} {y:.0f})"/>');x+=w*1.16
        y+=s*.72
    for _ in range(int(n*.10)):x,y=q.uniform(x0,x1),q.uniform(y0,y1);L(f'M{x:.0f} {y:.0f}q{q.uniform(6,12):.0f} -5 {q.uniform(14,24):.0f} {q.uniform(-3,3):.0f}',net,3,'opacity=".9"')
    return k
def rim_(pts,w,c='#7fa871',c2='#b5d3a0'):
    d=f'M{pts[0][0]} {pts[0][1]}'
    for i in range(1,len(pts)-1):mx,my=(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2;d+=f'Q{pts[i][0]} {pts[i][1]} {mx} {my}'
    d+=f'L{pts[-1][0]} {pts[-1][1]}';L(d,'#3f7a48',w+7);L(d,c,w);L(d,c2,w*.35)
def rib(d,w):L(d,'#cfe0bd',w+5);L(d,WV,w)
# lid: flat shoulder, then the leaf that is its handle
D='M118 382Q150 344 230 334Q380 306 530 336Q610 346 646 384Z';crinkle(D,(110,310,650,390),210,2);Z();L('M150 356Q250 326 380 328Q520 326 612 356','#a9cf9a',3,'opacity=".7"')
D='M204 372Q214 296 262 246Q300 214 380 214Q462 214 502 250Q548 292 562 372Z';crinkle(D,(200,205,566,380),230,3);rib('M368 386Q376 320 372 284Q368 256 360 232',15);[rib(d,5.500) for d in('M370 352Q310 352 244 340','M374 324Q316 318 262 292','M374 352Q440 350 520 336','M376 318Q440 312 508 288','M372 282Q336 266 306 262','M374 282Q412 262 452 262')];Z();rim_([(204,372),(216,300),(262,248),(300,228),(340,232),(384,218),(430,230),(474,232),(508,254),(546,300),(562,372)],13)
[P(d,'#fff','opacity=".62"') for d in('M236 300q14 -18 34 -22q-10 14 -30 32Z','M470 268q24 6 34 24q-18 -6 -36 -18Z','M300 250q20 -10 40 -8q-14 10 -36 14Z')]
# bowl: outer leaves left and right first, the big middle leaf over them
D='M34 372Q60 470 92 560Q130 660 240 738Q300 748 330 742L300 400Q150 372 34 372Z';crinkle(D,(30,365,330,745),330,4);P('M92 560Q130 660 240 738L276 742Q170 660 124 560Q96 480 58 392Z',WV);rib('M58 396Q96 490 122 560Q160 640 236 716',8);[rib(d,6) for d in('M122 556Q170 520 214 470','M146 612Q196 588 240 552','M176 656Q214 636 250 618','M92 480Q130 450 164 410')];Z()
D='M726 372Q700 470 668 560Q630 660 520 738Q460 748 430 742L470 400Q610 372 726 372Z';crinkle(D,(430,365,730,745),330,5);P('M668 560Q630 660 520 738L488 742Q590 660 636 560Q664 480 702 392Z',WV);rib('M702 396Q664 490 638 560Q600 640 524 716',8);[rib(d,6) for d in('M638 556Q590 520 556 460','M614 612Q566 588 530 560','M584 656Q548 636 520 622','M668 480Q634 450 606 412')];Z()
D='M150 392Q196 500 226 600Q250 690 262 740Q380 752 500 740Q560 650 574 560Q580 470 560 390Q360 366 150 392Z';L(D,'#184a2c',7);crinkle(D,(150,372,584,752),470,6);P('M330 744Q352 640 346 560Q344 470 342 392H354Q356 470 364 560Q374 640 398 744Z','#cfe0bd');P('M336 744Q354 640 348 560Q346 470 344 392H352Q354 470 361 560Q368 640 390 744Z',WV)
[rib(d,w) for d,w in(('M352 606Q306 584 254 562',8),('M356 650Q306 622 256 602',9),('M358 688Q316 664 262 640',8),('M362 592Q400 566 432 528',7),('M366 640Q430 616 506 612',8),('M372 684Q430 668 476 658',7),('M348 520Q300 490 240 480',5),('M354 510Q410 470 470 460',5),('M348 450Q300 426 230 424',4),('M352 446Q420 420 500 420',4))]
Z();rim_([(34,372),(52,372),(84,388),(130,378),(176,392),(228,384),(280,392),(330,372),(376,382),(420,392),(470,374),(520,382),(560,392),(610,380),(660,388),(700,368),(726,376)],15)
[P(d,'#fff',f'opacity="{op_}"') for d,op_ in(('M196 470q30 -30 64 -34q-20 26 -54 48Z',.5),('M520 452q18 -6 26 4q-6 30 -16 44q-14 -20 -10 -48Z',.55),('M112 452q12 -10 22 -8q0 26 -8 40Z',.5),('M640 430q18 -10 30 -8q-8 24 -26 36Z',.5),('M430 480q30 -12 56 -6q-26 14 -52 18Z',.32))]
E(380,741,136,7,'#e6ead6');Z()
# ---- autumn table: soup, chestnuts in a leaf dish, persimmons, leaves
def soup(x,y,r):
    E(x+6,y+8,r*1.05,r*.34,'#000','opacity=".2"');P(f'M{x-r} {y-r*.52}Q{x-r*.86} {y} {x-r*.4} {y+r*.16}H{x+r*.4}Q{x+r*.86} {y} {x+r} {y-r*.52}Z',G2);k=len(o)
    for a in(-.72,-.36,0,.36,.72):L(f'M{x+a*r*.5:.0f} {y+r*.12:.0f}Q{x+a*r*.9:.0f} {y-r*.16:.0f} {x+a*r*1.12:.0f} {y-r*.42:.0f}',WV,4.4)
    [E(x+q_*r,y-r*w_,r*.07,r*.05,G1) for q_,w_ in((-.7,.2),(-.52,.02),(-.2,.2),(.18,.05),(.5,.22),(.62,.02),(-.05,-.04),(.32,.3),(-.36,.32))];E(x,y-r*.52,r,r*.27,G3);E(x,y-r*.51,r*.9,r*.22,G1);E(x,y-r*.49,r*.86,r*.19,'#e8872f');E(x-r*.2,y-r*.52,r*.4,r*.07,'#f5ad5a');[P(f'M{x+a} {y-r*.5+b}q6 -5 12 0q-6 5 -12 0Z','#5a9a4b') for a,b in((-24,4),(6,8),(20,-5),(-4,-6))]
    [L(f'M{x+a} {y-r*.9}q-14 -22 0 -40t0 -40','#fff',6,'opacity=".6"') for a in(-26,4,34)]
soup(128,824,92);G(236,842,1,1,24);L('M0 0L-6 -92','#c9ced2',8);E(2,14,14,20,'#dfe4e7');E(0,12,9,14,'#b9c0c6');Z()
bread(66,880,.9);leafplate(792,852,92,.40);[nut(x,y,1.25,a) for x,y,a in((760,846,10),(786,836,-16),(814,846,20),(772,864,0),(800,866,-10),(830,860,14),(790,850,4))];burr(872,890,1.15);burr(700,884,1.0);nut(664,888,1.2,12)
def dio(x,y,r):E(x+4,y+r*.92,r*.95,r*.26,'#000','opacity=".18"');C(x,y,r,'#e8701f');E(x,y+r*.1,r*1.06,r*.88,'#e8701f');C(x-r*.36,y-r*.2,r*.26,'#ffb06a');[P(f'M{x} {y-r*.66:.0f}q{a} {-b} {2*a} {c}q{-a} {b+2} {-2*a} {-c}Z','#6f7a3a') for a,b,c in((-9,7,2),(9,7,2),(-5,-5,9),(5,-5,9))];R(x-2,y-r*1.02,4,8,'#5a4636')
dio(866,556,28);dio(850,628,23)
pumpkin(300,756,1.45);pumpkin(268,642,.9,('#b5752f','#d99a3f','#f0bf5f'))
for x,y,s_,c,a,k_ in((420,882,2.0,'#c9452f',-60,'maple'),(500,874,1.8,'#e0a83a',40,'maple'),(580,886,1.7,'#d9762f',80,'oak'),(330,866,1.7,'#e8b23a',20,'maple'),(866,712,1.8,'#c9452f',-30,'maple'),(210,600,1.5,'#d9822b',60,'oak'),(166,640,1.6,'#c9452f',-20,'maple'),(364,836,1.3,'#b5452f',100,'oval')):leaf(x,y,s_,c,a,k_)
