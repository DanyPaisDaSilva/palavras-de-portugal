# from the photos: the five-sided tower from below (photo 2, in its own coordinates), the white church beside it, the village, the jetty and the winding green water of the aerial photo behind
skyf('mist',623,420);GR='grass';SK=2;GREEN=.0
lowsun(300,92,40);pc(470,70,.62,'#fff','#d5dde0');pc(824,66,.78,'#fff','#d5dde0');pc(860,196,.56,'#fff','#d5dde0');vee(330,196,1.15,9);birds((640,46,1),(672,70,.8),(850,130,1));pc(690,104,.4,'#fff','#d5dde0')
# hills with pines, bare earth along the shore, still green water
ridge(258,22,'#a9bcc0',4);ridge(290,18,'#8aa39c',8)
group('hills')
def pines(f,n,x0,x1,seed,cs=('#2f5f48','#3f7556','#4f8562','#365a42')):
    r=random.Random(seed)
    with evergreen():
        for _ in range(n):x=r.uniform(x0,x1);y=f(x)+r.uniform(0,1)**.8*46;s=r.uniform(12,20);P(f'M{x-s*.42:.0f} {y+s*.9:.0f}Q{x-s*.5:.0f} {y-s*.2:.0f} {x:.0f} {y-s:.0f}Q{x+s*.5:.0f} {y-s*.2:.0f} {x+s*.42:.0f} {y+s*.9:.0f}Z',r.choice(cs))
P('M0 366V300Q90 262 180 290Q260 312 330 350L360 366Z','#5f7a4f');pines(lambda x:300-30*math.sin(x/110),150,0,300,1);[C(x,y,r,c) for x,y,r,c in((60,318,13,'#d9a53f'),(92,328,11,'#c9753a'),(170,324,13,'#e0b84a'),(214,330,11,'#b5653a'),(20,334,12,'#c98a2f'),(262,342,10,'#d9a53f'))];P('M0 352Q180 346 372 364L352 372H0Z','#d9ae78')
P('M900 372V288Q820 276 770 310Q720 340 690 372Z','#5f7a4f');pines(lambda x:326-(x-700)*.2,110,720,900,2);[C(x,y,r,c) for x,y,r,c in((800,340,12,'#d9a53f'),(866,330,13,'#c9753a'),(836,350,11,'#e0b84a'))];P('M676 374Q800 352 900 358V376H676Z','#d9ae78')
Z()
KEEP.append((0,len(o)))
i='rv';A(f'<defs>{grad(i,(0,"#b9d0c4"),(.4,"#5fa58f"),(1,"#2f7d6a"))}</defs>');R(0,370,900,330,f'url(#{i})');mirror('hills',371,.42,(0,371,900,90))
mist(90,300,220,.55);mist(250,336,200,.6);mist(820,306,170,.55);mistband(368,26,.6);mist(130,404,230,.45);mist(320,418,160,.4);ripples(396,560,26,'#dff0e6',0,420);ripples(396,640,8,'#dff0e6',830,900)
# headland with a sandy point at the left, jetty with little boats
P('M0 470V424Q60 414 112 436Q150 452 176 466Q120 476 0 480Z','#d9ae78');P('M0 462V424Q50 418 96 436Q120 446 134 456Q80 464 0 468Z','#7a8a4f');
with evergreen():[tree(x,y,26,h,'#2f5f48','#3f7556') for x,y,h in((14,446,58),(44,446,66),(76,450,54))]
ft(104,456,.34,'gold');ft(30,458,.36,'orange')
P('M196 500L300 440L308 446L206 508Z','#c9a274');[L(f'M{204+i*16} {502-i*9.4:.0f}l8 6','#8d6a48',2) for i in range(7)]
for x,y,s,c,f in((222,470,.36,'#d9362b',1),(262,452,.34,'#fff',1),(286,484,.4,'#2c7fd0',-1),(330,462,.36,'#f4b41a',-1)):rowboat(x,y,s,c,'#fff',f)
person(286,466,30,'#c9452f','#3a3f4a',hat='cap');G(372,520,.5);P('M-70 -22Q0 -8 74 -34L58 4Q0 16 -54 6Z','#1b8a4b');Z()
# slope with the village: white houses, red roofs, smoke
GP('M0 900V520Q90 490 190 520Q300 548 420 560V900Z','#93924c','#7a7038');random.seed(31)
for y,x0,x1 in((540,-6,150),(572,-14,120),(608,-10,96)):
    x=x0
    while x<x1:w=rnd(40,58);cot(x,y+rnd(-4,4),w,rnd(34,44),pick(('#fffdf6','#fff','#f8f0e0')),pick(('#c9603f','#b5492f','#d6733f')));x+=w+rnd(-2,6)
smoke(36,496,110,18,.6,'#fff',3);smoke(112,486,90,14,.55,'#fff',5);ft(154,560,.62,'gold');cyp(8,640,96)
with evergreen():bush(176,548,20,'#36503a','#4d6b45','#6f8a55')
# the white church beside the tower: long nave, gabled front, lower side aisle at the right
def rf(ps,c=('#c9603f','#8f3f28','#e08a5f'),n=20,sl=0):
    k=len(o);poly(ps,c[0]);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">')
    for i in range(n+8):x=min(xs)-30+(max(xs)-min(xs)+60)*i/(n+8);L(f'M{x:.0f} {min(ys)}l{sl} {max(ys)-min(ys)}',c[1],2,'opacity=".55"');L(f'M{x+4:.0f} {min(ys)}l{sl} {max(ys)-min(ys)}',c[2],1.4,'opacity=".7"')
    Z()
W='#fdfaf2'
A('<g transform="translate(-30.300 103) scale(.86)">')
poly([(86,560),(262,556),(262,728),(86,712)],'#ece6e0');rf([(108,486),(330,470),(268,562),(74,566)],n=24,sl=-36);[win(x,y,17,30,'#d9c9a8') for x,y in((112,604),(160,606),(208,608))];poly([(204,664),(230,664),(230,726),(204,724)],'#7a4a32')
poly([(392,520),(470,556),(470,734),(392,734)],'#f1ece4');rf([(372,496),(480,548),(480,562),(380,522)],n=10,sl=14)
poly([(262,560),(330,472),(398,560),(398,736),(262,736)],W);L('M254 566L330 468L406 566','#d9c09a',8);L('M254 562L330 464L406 562','#c9603f',4);[R(x,566,10,170,'#d9c09a') for x in(262,388)];cross(330,464,1.1,'#6d6257')
P('M300 736V664Q300 640 330 640Q360 640 360 664V736Z','#d9c09a');P('M308 736V668Q308 650 330 650Q352 650 352 668V736Z','#6b3f28');L('M330 651V736','#4a2a1a',2);[C(x,696,2,'#e5a823') for x in(325,335)];R(294,632,72,8,'#cdb084');R(311,578,38,44,'#d9c09a');win(316,583,28,34,'#fff');C(330,528,15,'#d9c09a');C(330,528,10,'#41608a');L('M320 528h20M330 518v20','#fff',2);Z()
ft(30,744,1.05,'orange');ft(122,752,.5,'gold')
KEEP.append((0,len(o)))
# trees at the foot, right of the tower
ft(874,640,1.05,'gold');cyp(848,650,190);cyp(893,690,150)
# ground in front: worn paving, grass and leaves
GP('M0 900V738Q200 716 460 730T900 700V900Z','#c4ae86','#a08a60');P('M0 900V812Q180 790 330 830T700 842T900 800V900Z','#8f8a45')
# ---- the tower, in the coordinates of photo 2
S0=.765
A(f'<g transform="translate(318 {742-925*S0:.1f}) scale({S0})">')
ST3=('#8f6a45','#b5854f','#c9995f','#7a6250','#a5774a','#8d8378','#d9b27a','#6d5a4c','#b56f42')
def rubble(ps,base,n0,seed,cs,dark=0):
    """rough stones of many colours in pale mortar"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,base);A(f'<clipPath id="t{k}"><path d="{d}"/></clipPath><g clip-path="url(#t{k})">');ys=[p[1] for p in ps];xs=[p[0] for p in ps];y=min(ys)
    while y<max(ys):
        x=min(xs)-r.uniform(0,20)
        while x<max(xs):
            w=r.uniform(13,30);h=r.uniform(9,16)
            if r.random()<n0:P(f'M{x+r.uniform(0,4):.0f} {y+r.uniform(-2,3):.0f}L{x+w-r.uniform(3,7):.0f} {y+r.uniform(-3,3):.0f}L{x+w-r.uniform(2,4):.0f} {y+h-r.uniform(2,5):.0f}L{x+r.uniform(0,5):.0f} {y+h-r.uniform(1,4):.0f}Z',r.choice(cs))
            x+=w
        y+=14.5
    Z()
LF=[(193,300),(357,186),(352,925),(70,925)];RF=[(357,186),(588,206),(764,925),(352,925)]
rubble(LF,'#b0916a',.86,4,('#6d5038','#8a6744','#7a6250','#9c7548','#5f5148','#a88458','#7d7468'))
rubble(RF,'#dcc296',.8,5,ST3)
# dressed corner stones
def quoins(x0,y0,x1,y1,w,cs,n=22,side=1):
    for i in range(n):
        t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;h=(y1-y0)/n;q=w*(1.25 if i%2 else .8);dx=(x1-x0)/n;P(f'M{x:.0f} {y:.0f}h{side*q:.0f}l{dx:.0f} {h-1.6:.0f}h{-side*q:.0f}Z',cs[i%len(cs)])
quoins(355,190,352,925,30,('#e6cfa2','#d9bd8a','#ecd9b2'));quoins(356,190,352,925,13,('#b89a70','#a88a62'),22,-1);quoins(588,206,764,925,26,('#d9bd8a','#cdae7c','#e6cfa2'),22,-1);quoins(193,300,70,925,20,('#a88a62','#967a55'),20)
# cornice and the low tile roof
P('M185 300L356 178V194L193 312Z','#c4a97c');P('M356 178L592 196V210L356 194Z','#e6d2aa');P('M178 296L190 280L364 152L478 142L604 188L598 200L358 176L190 306Z','#b5603c');[L(f'M{190+i*11.4:.0f} {300-i*8.6:.0f}l{8+i*.5:.0f} -17','#84402a',2.6) for i in range(15)];[L(f'M{368+i*13.4:.0f} {174+i*1.4:.0f}l{4-i*.6:.0f} {-22-min(i,8)*1.1+max(0,i-8)*2.6:.0f}','#84402a',2.6) for i in range(17)];[C(189+i*11.4,301-i*8.4,5,'#d98a5f') for i in range(15)];[C(364+i*13.6,177+i*1.4,5,'#d98a5f') for i in range(18)]
R(356,150,14,13,'#cfc0a0','rx="3"');R(572,170,13,12,'#cfc0a0','rx="3"');R(180,292,12,12,'#cfc0a0','rx="3"')
# openings with the bells
P('M428 310V240Q430 206 464 206Q498 208 503 244V313Z','#ecd9b2');P('M436 306V244Q438 214 464 214Q492 216 496 248V308Z','#33292a');R(436,240,60,30,'#a5452f');[L(f'M{x} 240v30','#7a2f22',3) for x in(450,466,482)];P('M446 300Q448 272 464 270Q482 272 485 301Z','#8f9a8a');P('M446 300Q448 272 464 270Q456 280 456 300Z','#5f6d62');E(465.5,300,21,4.6,'#6d7a6c');C(466,306,4,'#3f4a42')
P('M281 340V264Q292 236 316 238Q334 242 337 262V326Z','#c4a97c');P('M288 334V266Q296 244 315 245Q329 248 331 264V322Z','#33292a');P('M288 286L331 268V288L288 306Z','#8f3a28');P('M300 322Q300 298 312 294Q322 296 324 314Z','#6d7a6c')
P('M229 368V306Q238 282 257 284Q273 286 276 302V354Z','#c4a97c');P('M236 362V308Q242 290 256 291Q268 293 270 306V348Z','#33292a');P('M236 322L270 306V320L236 336Z','#8f3a28');P('M244 354Q244 334 254 331Q262 333 264 346Z','#6d7a6c')
R(368,798,30,22,'#f7f3ea','rx="2"');C(383,807,4,'#c98a3a')
# outside stairs at the foot
P('M84 700L118 694L300 925H10V700Z','#a88f6a');[(P(f'M{96+i*17} {700+i*20}h{34}l13 20h-34Z',('#dcc79c','#cbb487')[i%2]),L(f'M{96+i*17} {701+i*20}h34','#8a7350',2.4)) for i in range(11)]
rubble([(4,704),(58,700),(84,716),(262,925),(4,925)],'#a58a62',.88,8,('#6d5038','#8a6744','#7a6250','#9c7548','#8d8378','#b08a5a'));L('M6 702L58 698L84 714L270 922','#d9c49a',10)
Z()
KEEP.append((0,len(o)))
# branch of the big tree at the upper left, leaves turning
with evergreen():
    L('M-10 60Q50 80 88 140T150 238M40 96Q90 90 140 110M70 118Q50 180 60 250','#6a5040',8)
    r=random.Random(5)
    for x,y in((10,40),(56,64),(16,110),(100,96),(140,120),(60,150),(110,170),(20,190),(150,196),(70,220),(130,248),(24,256)):
        for _ in range(12):a=r.uniform(0,6.28);q=math.sqrt(r.random())*34;leaf(x+q*math.cos(a),y+q*.85*math.sin(a),r.uniform(1,1.6),r.choice(('#e8b23a','#d9a02f','#a9b03f','#7f9a3f','#f2cf5f','#c98a1f')),r.uniform(0,360),'maple')
# people of the village, chestnuts, leaves
litter(0,900,752,892,70,1.8);blowing(4,180,330,240,440,1.1);blowing(3,840,890,250,560,1)
R(56,840,176,12,'#8d5a36','rx="3"');[R(x,850,10,40,'#6b3f26') for x in(72,206)]
person(180,880,166,'#4a5a7a','#3a3430','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',beard='#d8d4cc',arms=[(HOLD,None),(HOLDR,None)]);person(96,886,158,'#2b2b33','#2b2b33','#b9b4ad',SKIN[0],skirt=True,long=True,scarf='#8a3f5f',arms=[(HOLD,None),(DNR,None)],apron='#5a6a8a')
basket(280,888,1.05,'chestnuts');burr(326,884,.8);nut(350,890,1,20);dog(420,884,.92,'#8a5a36','#5f3d26',1)
back(560,886,160,'#c9452f','#2d3f5f','#8a5a2c',arms=[('M18 -108Q40 -124 40 -150',None),(DN,None)],hat='flat');person(646,884,152,'#3f7a52','#6a4a7a','#4a3426',SKIN[0],skirt=True,neck='#e8b23a',hat='wool',hatc='#d9762f',arms=[(HOLD,None),(UPR,None)]);person(724,888,112,'#e0a83a','#2f5f8f','#4a3426',SKIN[1],neck='#2f6a8f',hat='wool',hatc='#c9452f',arms=[(DN,None),(HOLDR,None)])
pile(828,886,1.05);robin(806,826,1.1,-1);shroom(494,890,1,'#b5652f');shroom(470,894,.7,'#c98f4a')
