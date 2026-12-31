# from the photo: a granite house squeezed between two giant boulders with lichen, curved tiled eave, one small window, door with grey bead curtain, bare vine with its last yellow leaves, green iron street lamp, terracotta pots on the wall, rough steps, cobbles
skyf('fall',318,330);GR='floor';SK=1
GREEN=.0
def crag(d,box,base,cs,n,s0=20,s1=46,ang=-20,j=18,seed=1,crack="#3f3c3e",flat=(.5,.85)):
    """a rock wall: the outline d filled with tilted slabs that catch the light on their upper side"""
    r=random.Random(seed);k=len(o);P(d,base);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');x0,y0,x1,y1=box
    ps=sorted(((r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:
        w=r.uniform(s0,s1);h=w*r.uniform(*flat);c=r.choice(cs);q=[r.uniform(.8,1.2) for _ in range(6)];G(x,y,1,1,(ang(x,y) if callable(ang) else ang)+r.uniform(-j,j))
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}Z',c)
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.2:.0f} {-h*.22:.0f}L{-w*.2:.0f} {-h*.14:.0f}Z','#fff','opacity=".26"')
        P(f'M{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}L{w*.1:.0f} {h*.3:.0f}Z',crack,'opacity=".32"');Z()
    Z()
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
fc(70,44,.7);fc(300,36,.62);fc(560,30,.72);fc(470,110,.5);lowsun(420,60,34);birds((176,96,1),(208,120,.8));mist(60,150,150,.4);mist(250,120,120,.35)
ridge(210,16,'#8fa3b0',3,to=420,x0=0,x1=130)
# house between the boulders: warm granite blocks
R(0,400,900,500,'#7d6a50');R(640,380,140,120,'#4f463a')
rubble(((420,168),(660,122),(660,560),(420,560)),('#c9b08a','#b89c74','#d9c4a0','#a88b66','#c2a680','#cdb797','#b5a084'),5,30,'#7d6a50')
# curved eave with rounded tiles
[(P(f'M{412+i*17} {166-i*3.2-(i*(14-i))*.22:.0f}q8 -15 17 -3l2 14l-18 3Z',('#c9603a','#b5502f','#d9764a')[i%3]),L(f'M{413+i*17} {169-i*3.2-(i*(14-i))*.22:.0f}q8 -12 16 -3','#5a2a1c',3)) for i in range(15)];L('M410 172Q520 128 664 116','#4a2f22',5,'opacity=".55"')
# small window, door with the bead curtain, lintel
R(556,186,58,68,'#7a5a40');R(562,192,46,56,'#c9d9de');R(562,192,46,56,'none','stroke="#5a4030" stroke-width="4"');L('M585 192v56','#5a4030',3);P('M566 196L584 196L566 226Z','#fff','opacity=".6"');R(550,252,70,8,'#d9c4a0')
P('M508 372L604 360L608 548L512 552Z','#d3d0c8');k=len(o);P('M518 382L596 371L599 546L521 549Z','#5f6066');A(f'<clipPath id="bd{k}"><path d="M518 382L596 371L599 546L521 549Z"/></clipPath><g clip-path="url(#bd{k})">');[(L(f'M{520+i*6} 368Q{523+i*6+math.sin(i)*3:.0f} 460 {519+i*6+math.sin(i*1.7)*4:.0f} 552',('#9b9ca3','#b9bac0','#83848c')[i%3],3.4),L(f'M{520+i*6} 368Q{523+i*6+math.sin(i)*3:.0f} 460 {519+i*6+math.sin(i*1.7)*4:.0f} 552','#e3e4e8',1.4,'stroke-dasharray="1.5 7"')) for i in range(14)];Z()
R(500,360,112,4,'#000','opacity="0"');P('M500 360L612 346L612 360L502 374Z','#d9c4a0');P('M500 372L612 358V362L502 376Z','#8a7455')
# the vine: twisted brown stems, yellow and red leaves that are falling
[L(d,'#5f4030',w) for d,w in(('M430 560Q418 480 440 420T424 320Q432 260 412 216',11),('M424 330Q450 300 440 250T470 200',7),('M494 520Q520 440 506 380Q500 320 540 290T536 214',9),('M506 372Q470 330 476 280',6),('M540 288Q580 280 600 268',6),('M440 250Q404 240 398 210',5),('M536 214Q520 190 536 170',5))];[L(d,'#8a634a',2.4) for d in('M430 552Q420 480 442 420T426 320','M496 516Q520 440 508 380Q504 330 540 294')]
random.seed(12);i_=len(o)
for x,y,n,w in((416,214,8,30),(470,204,8,30),(440,262,7,26),(536,186,7,24),(540,290,6,26),(600,272,5,18),(478,290,6,22),(428,340,6,24),(506,396,4,16),(444,424,4,18),(494,470,3,14)):
    for _ in range(n):leaf(x+rnd(-w,w),y+rnd(-w*.7,w*.7),rnd(1,1.7),pick(('#e8b23a','#f0c14b','#d9822b','#c9553a','#b5452f','#c9b04a')),rnd(-60,60),'maple')
KEEP.append((i_,len(o)))
# the two boulders
def boulder(d,box,dark,seed,light='#c9c4b5',spots=170):
    r=random.Random(seed);k=len(o);x0,y0,x1,y1=box;P(d,light);A(f'<clipPath id="bo{k}"><path d="{d}"/></clipPath><g clip-path="url(#bo{k})">');dark()
    for _ in range(spots):x,y=r.uniform(x0,x1),r.uniform(y0,y1);w=r.uniform(6,20);E(x,y,w,w*r.uniform(.35,.6),r.choice(('#dcd8c8','#b5ae9c','#a39c8a','#e6e2d3','#c2b99f','#d3cda8')),f'opacity=".75" transform="rotate({r.uniform(-30,30):.0f} {x:.0f} {y:.0f})"')
    for _ in range(int(spots*1.1)):x,y=r.uniform(x0,x1),r.uniform(y0,y0+(y1-y0)*.75);w=r.uniform(2.5,7);E(x,y,w,w*.55,r.choice(('#5f5a4a','#6f6955','#4f4b40','#7a7358')),'opacity=".8"')
    Z()
def dl():
    P('M-20 440Q120 500 260 470Q360 430 452 470V700H-20Z','#8a7a68');P('M-20 540Q120 590 260 560Q380 520 452 560V700H-20Z','#6b5c4e');P('M300 60Q420 130 440 300T420 600L460 600V60Z','#9a917f','opacity=".7"');P('M-10 300Q60 160 200 100Q140 200 60 330Z','#e6e2d3','opacity=".7"')
boulder('M-10 640V262Q40 196 110 150Q180 96 262 82Q350 72 408 128Q440 170 436 250Q456 330 440 420Q446 520 404 590Q300 640 180 640Q80 650 -10 640Z',(-10,80,450,640),dl,1)
def dr():
    P('M600 380Q700 400 780 380T920 400V560H600Z','#8a7660');P('M620 440Q720 470 800 450T920 470V560H620Z','#6b5a48');P('M700 0Q640 80 628 200T640 420L600 420V0Z','#958c79','opacity=".7"');P('M730 20Q800 0 900 10V60Q800 50 740 110Z','#e6e2d3','opacity=".75"');E(704,196,14,17,'#5f5344');E(816,182,12,8,'#4f463a')
boulder('M910 -10H740Q690 40 664 110Q622 190 624 270Q622 350 650 410Q690 480 770 494Q850 500 910 484Z',(620,0,910,500),dr,2)
with evergreen():
    r_=random.Random(8)
    for x,y,a,b,n in((250,98,46,8,16),(334,104,34,9,12),(150,140,26,16,10),(642,250,8,60,14),(652,350,10,40,10),(428,300,6,50,10),(780,20,60,10,14)):
        for _ in range(n):E(x+r_.uniform(-a,a),y+r_.uniform(-b,b),r_.uniform(5,12),r_.uniform(3,6),r_.choice(('#7f8f45','#95a552','#6b7a3a')),'opacity=".9"')
# a long shoot of the vine over the boulder
L('M418 250Q380 230 344 268T276 300Q262 330 288 356','#5f4030',5);[L(d,'#5f4030',3) for d in('M344 268Q336 296 350 318','M300 290Q316 316 310 340')];random.seed(15);i_=len(o)
for x,y in((400,240),(376,246),(356,266),(334,276),(312,286),(290,292),(272,312),(270,336),(288,356),(344,300),(352,322),(314,318),(310,344),(390,262),(328,258)):leaf(x+rnd(-5,5),y+rnd(-5,5),rnd(1.4,1.9),pick(('#e8b23a','#d9822b','#c9553a','#b5452f','#c9b04a')),rnd(-70,70),'maple')
KEEP.append((i_,len(o)))
# ledge under the right boulder, wall with pots and the terrace
rubble(((650,480),(900,488),(900,600),(650,600)),('#d3c5a8','#bfae8e','#e0d5bd','#a8977a'),6,24,'#7d6a50');rubble(((-10,590),(210,600),(210,770),(-10,760)),('#a89a84','#8f8270','#c2b59c','#7d705f'),7,20,'#4f463a')
GP('M400 560L660 552L900 590V640L700 660H360Z','#d9c9a8','#c2ae88');[E(x,y,a,4,'#a8946f','opacity=".7"') for x,y,a in((470,590,24),(560,600,30),(640,590,22),(760,610,30),(850,626,26),(520,630,28))]
# steps up to the door
for i,(x,y,w,h_) in enumerate(((492,548,130,24),(480,568,146,26))):R(x,y,w,h_,'#b89c74');R(x,y,w,9,'#e6d7b8');[L(f'M{x+w*q:.0f} {y+9}v{h_-9}','#7d6a50',2.4) for q in(.34,.7)]
# front wall at the left with the outcrop of living rock
rubble(((200,690),(370,706),(370,840),(200,826)),('#cdbd9d','#b5a483','#ddd0b5','#9c8b6d'),8,26,'#6b5a42');P('M196 684L380 698L376 718L198 704Z','#e6dabf');crag('M340 700Q420 652 520 660Q560 690 548 770Q540 830 500 850Q400 860 350 840Q330 780 340 700Z',(340,656,556,856),'#b59b76',('#c9b08a','#b5986f','#d9c4a0','#a5855c','#c2a680'),36,40,80,-10,14,9,'#6b5236')
for i,(x,y,w,h_) in enumerate(((520,668,284,46),(536,716,250,50),(552,768,262,56))):
    rubble(((x,y),(x+w,y),(x+w,y+h_),(x,y+h_)),('#c2a680','#b0936b','#d0b894','#a58a64'),20+i,h_,'#6b5236');P(f'M{x-8} {y-4}H{x+w+8}L{x+w+4} {y+13}H{x-4}Z','#ecdfc4');P(f'M{x-4} {y+13}H{x+w+4}V{y+19}H{x-4}Z','#7d6446','opacity=".6"')
rubble(((800,660),(910,664),(910,776),(800,770)),('#b5a483','#9c8b6d','#cdbd9d','#8a7a60'),11,28,'#5f4f3a');P('M794 652H910V672H794Z','#e6dabf')
# cobbles
GP('M-10 760L200 780L380 836L540 846L560 826H820L910 776V910H-10Z','#b5a68a','#a08f70');random.seed(6);y=770;rw=0
while y<905:
    x=-rnd(0,20)-10
    while x<910:
        w=rnd(20,36)*(.6+(y-760)/300)
        if (y>786+max(0,min(56,(x-150)*.24)) and not(530<x+w/2<826 and y<832) or (x>820 and y>782)):P(f'M{x+2:.0f} {y+rnd(1,4):.0f}L{x+w*.8:.0f} {y:.0f}L{x+w-2:.0f} {y+6:.0f}L{x+w*.86:.0f} {y+12+rw*.5:.0f}L{x+w*.2:.0f} {y+13+rw*.5:.0f}Z',pick(('#dccfb4','#c9b997','#e8ddc6','#b9a884','#d3c2a0','#c2b59c')))
        x+=w
    y+=13+rw*.6;rw+=1
# the green street lamp
def lampg(x,y,s):
    G(x,y,s);E(0,6,62,12,'#000','opacity=".2"');P('M-50 8L-44 -18H44L50 8Q0 18 -50 8Z','#cdbd9d');P('M-34 -18L-30 -34H30L34 -18Z','#1b5a48');R(-25,-128,50,94,'#1f6b54');R(-25,-128,16,94,'#154a3b');R(-17,-116,34,66,'none','stroke="#2f8a6c" stroke-width="3"');P('M-32 -128Q-28 -142 -14 -150H14Q28 -142 32 -128Z','#1b5a48');P('M-14 -150Q-24 -168 -10 -186H10Q24 -168 14 -150Z','#2f8a6c');R(-13,-198,26,13,'#1b5a48','rx="4"');R(-7,-520,14,324,'#1f6b54');R(-7,-520,5,324,'#154a3b');[R(-12,q,24,9,'#2f8a6c','rx="4"') for q in(-250,-372,-516)];P('M-10 -524L-16 -540H16L10 -524Z','#1b5a48');P('M-31 -612L-17 -540H17L31 -612Z','#fff3c0');P('M-31 -612L-17 -540H-5L-9 -612Z','#fffbe6');L('M-31 -612L-17 -540H17L31 -612M-10 -612L-6 -540M10 -612L6 -540','#1b5a48',4);P('M-38 -612L-16 -640H16L38 -612Z','#1f6b54');P('M-38 -612L-16 -640H-4L-14 -612Z','#154a3b');R(-7,-652,14,13,'#1b5a48');C(0,-658,7,'#2f8a6c');Z()
with evergreen():lampg(166,806,1.0)
# pots: along the wall, up the steps, on the ledge
def tp(x,y,s,kind,c='#c9633f'):
    P(f'M{x-20*s} {y-34*s}H{x+20*s}L{x+14*s} {y}H{x-14*s}Z',c);P(f'M{x-20*s} {y-34*s}H{x-6*s}L{x-6*s} {y}H{x-14*s}Z','#000','opacity=".18"');R(x-23*s,y-42*s,46*s,10*s,c,'rx="2"');R(x-23*s,y-42*s,46*s,3*s,'#e8956a','rx="1.5"')
    if kind=='bush':bush(x,y-56*s,20*s,'#2e6a45','#4a8a4b','#7dab52')
    elif kind=='mum':bush(x,y-56*s,20*s,'#2e6a45','#4a8a4b','#7dab52');[C(x+rnd(-24,24)*s,y-58*s+rnd(-20,16)*s,5.4*s,pick(('#e8812b','#f0b93f','#d9532f'))) for _ in range(17)]
    elif kind=='pink':bush(x,y-56*s,19*s,'#2e6a45','#4a8a4b','#7dab52');[C(x+rnd(-22,22)*s,y-58*s+rnd(-18,14)*s,5*s,pick(('#b5457a','#d97aa5','#f0c9d9'))) for _ in range(15)]
    elif kind=='dry':[L(f'M{x} {y-40*s}q{a*.4*s:.0f} {-24*s:.0f} {a*s:.0f} {-b*s:.0f}',c_,3*s) for a,b,c_ in((-20,40,'#a5853f'),(-8,54,'#8f9a4a'),(6,50,'#c9a54a'),(20,38,'#8f9a4a'),(0,60,'#a5a55a'))]
with evergreen():
    P('M352 660Q322 560 356 452Q392 560 366 660Z','#5f9a3f');P('M352 660Q322 560 356 452Q352 560 348 660Z','#3f7a35');[L(f'M{x} {y}q4 -8 2 -16','#a5c85a',3) for x,y in((346,640),(360,620),(350,590),(366,580),(354,556),(358,520),(348,620),(368,640),(362,498))]
    [tp(x,y,s,k_) for x,y,s,k_ in((364,690,1.05,'none'),(446,560,.6,'dry'),(476,604,.5,'mum'),(424,624,.72,'pink'),(394,652,.66,'mum'),(462,640,.62,'bush'))]
    [tp(x,y,s,k_) for x,y,s,k_ in((232,694,.92,'mum'),(278,698,1.05,'bush'),(326,706,1.15,'mum'))];pot_=0
    G(406,694,1);P('M-24 0Q-40 -26 -20 -44Q-30 -58 -14 -62H14Q30 -58 20 -44Q40 -26 24 0Z','#d97a4a');P('M-24 0Q-40 -26 -20 -44Q-30 -58 -14 -62H-4Q-14 -30 -8 0Z','#a5502f');[C(a,b,6,'#5a2a1c') for a,b in((-14,-24),(14,-24),(0,-36))];Z()
    [tp(x,y,s,k_) for x,y,s,k_ in((640,592,.62,'pink'),(672,596,.7,'mum'),(708,590,.68,'dry'),(744,594,.8,'bush'),(784,592,.72,'pink'),(822,596,.9,'mum'),(866,656,1.15,'mum'),(626,600,.42,'bush'))]
litter(0,900,800,896,40,1.7);litter(400,900,570,640,16,1.1);litter(540,790,664,674,4,.9);litter(540,780,714,722,4,.9)
# the lady of the house with shawl and broom, visitors with coats, cat, chestnuts and pumpkins
person(566,664,176,'#23232b','#3a3340','#b9b4ad',SKIN[0],skirt=True,long=True,arms=[(HOLD,None),(FW,None)],scarf='#8a2f3a',apron='#6a5a7a',vest='#3a2f3f');G(566,664,176/150);P('M-23 -94Q-28 -114 -12 -121H12Q28 -114 23 -94L0 -74Z','#8a4a35');[L(f'M{a} {b}v6','#d9a35c',1.800) for a,b in((-20,-90),(-13,-85),(-6,-79),(0,-74),(6,-79),(13,-85),(20,-90))];Z();L('M626 552L640 664','#a5703f',5);P('M632 640L648 638L660 676L632 678Z','#d9b45c');L('M636 652l14 -2','#8d6428',2.400)
person(700,768,190,'#d9762f','#2f4a6a','#4a3426',SKIN[1],arms=[(HIP,None),(UPR,None)],hat='wool',hatc='#2f6a8f',neck='#f0d9a0');person(762,824,150,'#2f7a6a','#4a3a55','#8a5a2c',SKIN[0],arms=[(HOLD,None),(HOLDR,None)],hat='wool',hatc='#c9452f',neck='#e8b23a')
person(300,884,206,'#3f5f7a','#3f3a44','#b9b4ad',SKIN[1],arms=[(HOLD,None),(FW,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');basket(414,886,1.15,'chestnuts');cat(620,892,.95,'#e08a3a','#b9682a');pumpkin(516,884,1.1);pumpkin(562,892,.72,('#c98f2f','#e0ad4a','#f0cc7a'));pumpkin(860,884,1.15);robin(100,756,1.2)
blowing(5,470,620,60,118,1)
burr(708,884,1);nut(738,888,1.1,20);nut(680,892,1,-10);pile(60,886,.9)
