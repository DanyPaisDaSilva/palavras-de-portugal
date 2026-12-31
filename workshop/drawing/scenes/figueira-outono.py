# from the photo: Torre do Relogio seen from the cobbled promenade: rounded shaft of pinkish stone, higher flat slab behind it with one white clock and dark green hands,
# column of small stone blocks, green glass door, flag on a thin mast; very wide sand, sea at the left, town and dark hill at the right. Low autumn sun over the sea.
skyf('fallgold',302,330);GR='none';SK=2;GREEN=.3
lowsun(196,196,44)
def cl(x,y,s,c='#fff4e2',d='#e9b99a'):pc(x,y,s,c,d)
cl(92,66,.7);cl(330,84,.62);cl(690,58,.86);cl(842,132,.6);cl(724,186,.5,'#ffe9cf','#e3a98c');cl(50,196,.4,'#ffe9cf','#e3a98c')
vee(330,196,1.15,9);birds((800,190,1.3),(846,206,1),(240,40,1.2),(196,64,1))
cl(584,240,.4,'#ffe9cf','#e3a98c');gull(592,166,1.05);birds((556,214,1.2),(618,212,1));gull(388,40,.0001)
# hill of Buarcos with the town at its foot
with evergreen():
    P('M470 330Q520 292 580 290Q660 270 720 242Q800 214 900 206V360H470Z','#3f6650');r=random.Random(4)
    for _ in range(150):
        x=r.uniform(500,905);y0=296-(x-520)*.24;y=r.uniform(y0+4,330);C(x,y,r.uniform(9,17),r.choice(('#3a6049','#477158','#527d5d','#33563f','#5f8a5f')))
    P('M410 318Q470 300 540 316V332H410Z','#6d8f8a')
# sea with the first big rollers of autumn
i='se';A(f'<defs>{grad(i,(0,"#8fb9c0"),(.4,"#4f93a8"),(1,"#5fa9b4"))}</defs>');P('M0 312H560V400Q420 420 300 440T0 500Z',f'url(#{i})')
P('M130 312H262L300 440Q240 448 160 462Z','#ffe3ad','opacity=".45"');[L(f'M{196-w} {y}h{2*w}','#fff3cf',3.4,'opacity=".9"') for w,y in((30,320),(44,332),(26,344),(52,358),(36,376),(56,394))]
ripples(320,400,18,'#d5edf0',x1=520)
def wave(y,x1,k,amp=0):
    d=f'M-20 {y}';n=int((x1+20)/(44*k))
    for j in range(n):d+=f'q{11*k} {-15*k} {22*k} -2t{22*k} 2'
    L(d,'#3d8096',6*k,f'transform="translate(0 {7*k})" opacity=".6"');L(d,'#fff',7*k)
wave(372,470,1);wave(410,390,1.25);wave(452,260,1.5)
P('M0 498Q140 470 300 440T560 396L560 404Q420 430 310 452T0 516Z','#fff')
G(420,352,.5);P('M-86 -20Q0 -4 92 -34L74 14Q0 26 -66 14Z','#2c6f9e');P('M-86 -20Q0 -4 92 -34L88 -24Q0 6 -80 -8Z','#fff');R(-40,-66,52,48,'#fff');R(-46,-72,64,8,'#d9362b');R(-32,-56,16,18,'#41608a');R(-10,-56,16,18,'#41608a');L('M30 -20V-116M30 -110L84 -34','#5a4636',4);P('M30 -112l24 6l-24 8Z','#1b8a4b');Z()
G(66,356,.34);P('M-86 -20Q0 -4 92 -34L74 14Q0 26 -66 14Z','#c9452f');P('M-86 -20Q0 -4 92 -34L88 -24Q0 6 -80 -8Z','#fff');R(-40,-66,52,48,'#fff');R(-46,-72,64,8,'#2f5f7a');L('M30 -20V-116','#5a4636',5);Z()
# the very wide sand: wet edge, dry sand, tracks, dune grass and a wooden walk
GP('M0 512Q140 486 310 450T560 402L900 352V800H0Z','#e3c08a','#cfa269');P('M0 512Q140 486 310 450T560 402L560 416Q420 446 310 470T0 540Z','#b98f62','opacity=".7"');P('M0 516Q140 490 300 460L300 466Q140 500 0 528Z','#ffe9c0','opacity=".6"')
r=random.Random(8);[E(r.uniform(0,900),r.uniform(470,690),r.uniform(4,11),2.4,r.choice(('#b98d58','#f2d6a2','#a97c4b','#f7e3b8'))) for _ in range(150)]
for d in('M0 600Q260 560 480 520T900 420','M0 612Q260 572 480 531T900 429'):L(d,'#b48854',4,'opacity=".75"')
# town along the beach
random.seed(12);[cot(x,352-rnd(0,8)-(x-560)*.03,rnd(24,36),rnd(20,34)) for x in range(556,900,27)];[cot(x,368-(x-560)*.02,rnd(26,40),rnd(20,32)) for x in range(580,900,34)]
for x,w,h in((664,34,78),(706,26,60),(852,30,54)):R(x,356-h,w,h,'#f6efe2');R(x,356-h,w*.25,h,'#b9a58f');[R(x+9+j*8,356-h+8+k*13,5,7,'#6b88a0') for j in range(int((w-9)/8)) for k in range(int(h/13)-1)]
P('M556 366Q700 352 900 350V372Q720 372 556 388Z','#d9b57e');[bush(x,370-(x-560)*.02,rnd(6,9),'#6f7a3a','#8f9a4a','#b9b45a') for x in range(560,900,22)]
R(560,382,340,5,'#8d6a48','transform="rotate(-3 560 382)"')
def grass(x,y,s):[L(f'M{x} {y}q{d*.3*s:.0f} {-h*.7*s:.0f} {d*s:.0f} {-h*s:.0f}',c,3*s) for d,h,c in((-20,30,'#a98f45'),(-10,42,'#c9ad5a'),(2,48,'#8f8a3f'),(12,40,'#d6bf6a'),(22,28,'#a98f45'))]
P('M640 470Q700 430 780 440T900 412V520Q760 540 640 500Z','#c79a60');P('M640 470Q700 430 780 440T900 412V424Q790 458 720 450T640 480Z','#f0d5a0');[grass(x,y,s) for x,y,s in((652,470,.8),(690,458,.9),(728,452,.9),(660,500,.7))]
# a painted fishing boat pulled up on the sand, nets and baskets
G(790,506,.92);E(0,4,96,10,'#8d6438','opacity=".5"');P('M-92 -46Q-60 -6 -44 0H52Q80 -20 104 -70Q60 -34 6 -32T-92 -46Z','#2c7fa8');P('M-92 -46Q-60 -18 6 -32T104 -70L98 -56Q54 -20 4 -18T-82 -34Z','#f4c23b');P('M-92 -46Q-46 -36 6 -34T104 -70Q56 -48 6 -44T-92 -46Z','#7a4a2c');P('M-68 -18Q0 -4 78 -30L72 -22Q0 6 -58 -9Z','#d9362b');C(76,-46,6,'#fff');C(76,-46,3,'#1b2b3a');L('M-40 -42L30 -74','#a5703a',5);Z()
person(724,606,92,'#6a4a7a','#3f4a5a','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='flat',neck='#e8b23a');P('M690 598Q700 566 726 574Q760 570 772 604Q730 616 690 598Z','#3f7f8a');[L(d,'#a9d5d8',1.6) for d in('M696 594L744 576M704 602L760 584M724 606L768 594M706 576L736 608M724 574L756 606M742 574L768 602',)];C(700,600,5,'#e8812b');C(772,602,5,'#e8812b');G(812,612,.72);P('M-34 -24H34L26 4H-26Z','#c08a4a');[fish(a,b,.42,r=q) for a,b,q in((-14,-28,-12),(10,-32,8),(18,-26,-6))];R(-36,-27,72,6,'#a5703a','rx="3"');Z()
# people far out on the empty sand: surf fisherman, dog, kite
person(120,566,84,'#e0a83a','#3f4a5a','#4a3426',SKIN[1],arms=[(FWL,None),(HOLD,None)],hat='wool',hatc='#c9452f');L('M92 514Q60 440 20 404','#3a2f2a',3.2);L('M20 404L-4 470','#fff',1.3,'opacity=".7"');G(158,566,.5);P('M-20 0L-24 -36H24L20 0Z','#2c7fd0');L('M-22 -36Q0 -64 22 -36','#1f5a9c',4);Z()
person(300,566,76,'#2f6a8f','#3a3340','#8a5a2c',SKIN[0],arms=[(UPR,None),(HIP,None)],neck='#e8b23a',hat='wool',hatc='#3f7a52');L('M318 492Q340 380 306 286','#fff6e0',1.8);kite(300,250,.72,'#c9452f','#f4c23b')
dog(232,584,.5,'#fff','#8a5a36');G(356,600,1);[(E(a,b,9,5,'#efe6d8'),L(f'M{a} {b+4}v6','#2b2b33',1.6),C(a+8,b-5,4,'#efe6d8'),L(f'M{a+11} {b-5}h7','#2b2b33',1.8),P(f'M{a-10} {b}q8 -8 14 -3q-6 5 -14 3Z','#9a8a78')) for a,b in((0,0),(26,8),(-24,12))];Z()
person(610,470,56,'#8a4a8f','#2d3340','#b9b4ad',SKIN[0],neck='#fff',arms=[(DN,None),(DNR,None)]);person(590,472,60,'#5a6a4a','#3a3340','#4a3426',SKIN[1],arms=[(DN,None),(DNR,None)],hat='flat')
# lamp posts
def post(x,y,h):R(x-2.5,y-h,5,h,'#8a8f94');R(x-14,y-h-4,28,6,'#6d7378','rx="3"')
post(224,690,330) if 0 else None;post(626,684,300)
# ----- promenade: light cobbles, low balustrade at the left, wall at the right
GP('M0 760L414 682H900V900H0Z','#eadccb','#cdb8a4');r=random.Random(5);k=len(o);A(f'<clipPath id="p{k}"><path d="M0 764L414 686L900 690V900H0Z"/></clipPath><g clip-path="url(#p{k})">')
y=690;h=7
while y<905:
    x=-20-r.uniform(0,20)
    while x<910:w=h*r.uniform(1.5,2.2);R(x,y,w-2,h-1.6,r.choice(('#dccab8','#e6d7c6','#d1bca8','#efe3d5','#c9b29c')),'rx="2"');x+=w
    y+=h;h*=1.075
Z()
P('M560 700L900 640V668L560 722Z','#b9a48f');P('M560 690L900 630V642L560 702Z','#efe2d2');[R(588+i*44,690-i*7.8,14,18,'#9a8571','opacity=".5"') for i in range(7)]
P('M-10 744L414 664V676L-10 758Z','#f4e8da');P('M-10 758L414 676V682L-10 768Z','#b49d88')
for i in range(17):t=i/17;x=6+400*t;y=757-78*t;q=1-.42*t;P(f'M{x} {y}h{15*q}v{44*q}h{-15*q}Z','#dfcdba');P(f'M{x+10*q} {y}h{5*q}v{44*q}h{-5*q}Z','#a89078')
P('M-10 802L414 700V710L-10 820Z','#efe2d2');P('M-10 820L414 710V716L-10 830Z','#a89078')
# ----- the tower. T: photo coordinates to the picture
tw=len(o);A('<g transform="translate(112 -150)">');PK=('#dfb79f','#a87860','#f2d6c0','#c99a80')
P('M420 856L570 880L520 900L300 880Z','#000','opacity=".14"')
P('M337 250L398 233V310H337Z',PK[0]);P('M398 233L406 241L420 850L409 856L398 300Z','#8d5f4a');P('M378 300L398 296L409 856H378Z',PK[1])
L('M339 252V164','#8a9298',3.6);G(0,17);P('M340 150q16 -8 28 0t26 -2v24q-14 6 -26 0t-28 2Z','#1b8a4b');P('M352 147q8 -1 16 3t26 -2v24q-14 6 -26 0q-8 -3 -16 -2Z','#d9362b');C(353,160,5.5,'#f4c23b');Z()
P('M305 322Q320 304 378 297V857H283Z',PK[0]);P('M305 322Q312 312 326 307L318 857H283Z',PK[2],'opacity=".75"');P('M364 299L378 297V857H362Z',PK[3]);P('M305 322Q320 304 378 297L378 303Q322 310 304 330Z','#fbe6d4')
r=random.Random(3)
for j in range(30):
    y=334+j*18;x0=305-(y-322)*.0415;L(f'M{x0:.0f} {y}Q330 {y-5} 376 {y-6}','#b98a70',1.4,'opacity=".55"')
    for q in range(3):x=r.uniform(x0+8,362);R(x,y-14,r.uniform(12,24),9,r.choice(('#c99a80','#efd0ba','#d3a68c')),'opacity=".5" rx="1.5"')
    L(f'M380 {y-4}L{408+(y-300)*.004:.0f} {y-2}','#7f5440',1.2,'opacity=".5"')
C(368,270,29,'#fbf7ee')
for a in range(12):t=a*.5236;L(f'M{368+21*math.cos(t):.1f} {270+21*math.sin(t):.1f}L{368+28*math.cos(t):.1f} {270+28*math.sin(t):.1f}','#235a4c',4)
L('M362 265L384 270M364 262L388 280','#235a4c',4.4);C(366,267,3.6,'#235a4c')
for y in(365,427,490,558,638,718):R(346,y-6,15,12,PK[2]);R(346,y+2,15,4,PK[1]);P(f'M352 {y+6}L361 {y+4}L373 {y+22}L366 {y+24}Z','#8d5f4a','opacity=".7"')
[L(f'M{304-i*3.1:.0f} {340+i*92}l-8 -3','#8d5f4a',3) for i in range(6)]
R(337,792,24,66,PK[3]);R(340,796,18,61,'#2f6f6a');P('M340 796h18l-18 34Z','#8fd0c8','opacity=".5"');L('M349 796v61','#1d4a48',2)
[P(f'M{x} {y}q{w*.5} -5 {w} 0l-3 {h}q-{w*.3} 9 -{w*.6} -3Z','#c97b45','opacity=".55"') for x,y,w,h in((330,634,16,40),(318,740,20,46),(350,752,10,30),(312,566,18,30))]
A(f'<defs>{grad("tg",(0,"#ffe9b8"),(.45,"#ffd9a0"),(1,"#a8604a"))}</defs>');P('M305 322Q320 304 378 297L409 297V857H283Z','url(#tg)','opacity=".22"')
Z();KEEP.append((tw,len(o)))
# a bicycle leaning at the tower, as the motorbikes in the photo
G(596,704,.8);[(C(x,-22,21,'none','stroke="#2b2b33" stroke-width="4"'),C(x,-22,4,'#2b2b33'),[L(f'M{x} -22l{19*math.cos(a):.0f} {19*math.sin(a):.0f}','#8a8f94',1.2) for a in(0,1.05,2.1,3.14,4.2,5.24)]) for x in(-32,34)];L('M-32 -22L-12 -56H22L2 -22ZM-12 -56L2 -22M34 -22L20 -64','#c9452f',4.6);L('M12 -66q8 -6 16 0','#2b2b33',4);L('M-20 -60h16','#2b2b33',6);R(24,-62,24,16,'#c08a4a','rx="3"');Z()
# walkers in autumn clothes. co(): a coat over the person
def co(x,y,h,c,f=1,b=True):
    G(x,y,h/150,f);P('M-22 -76L-28 -34Q0 -26 28 -34L22 -76Z',c);P('M-22 -76L-28 -34L-16 -31L-11 -76Z','#000','opacity=".16"');L('M0 -112V-31','#000',1.8,'opacity=".25"');b and [C(5,-100+i*16,2.4,'#fff3d8') for i in range(4)];Z()
litter(20,880,800,896,30,1.7)
person(96,884,176,'#b5452f','#3a3340','#b9b4ad',SKIN[0],arms=[(DN,None),(HOLDR,None)],neck='#f0d9a5',bun=True);co(96,884,176,'#b5452f')
person(190,890,186,'#4f5f4a','#3a3a44','#d8d4cc',SKIN[1],arms=[(HOLD,None),(DNR,None)],hat='flat',neck='#c9822f',beard='#d8d4cc');co(190,890,186,'#4f5f4a')
person(320,884,118,'#f0b429','#2f6a8f','#6b3f22',SKIN[0],arms=[(UP,None),(DNR,None)],hat='wool',hatc='#8a4a8f',neck='#3f7a52');L('M290 770Q286 660 300 560','#fff',.01)
G(284,768,1);L('M0 0V-74','#a5703a',3);[P(f'M0 -74L{a} {b}L{c} {d}Z',q) for a,b,c,d,q in((0,-104,16,-90,'#d9362b'),(30,-74,16,-58,'#f4b41a'),(0,-44,-16,-58,'#2c7fd0'),(-30,-74,-16,-90,'#1b8a4b'))];C(0,-74,4,'#fff');Z()
person(690,880,172,'#2f6a8f','#4a3a30','#8a5a2c',SKIN[0],arms=[(HOLD,None),(DNR,None)],neck='#e8b23a',hat='wool',hatc='#c9452f');co(690,880,172,'#2f6a8f');dog(604,886,.92,'#c98a4a','#7a4a2c',-1) if 0 else None
G(780,884,1.05);E(0,0,46,7,'#000','opacity=".18"');[R(a,-34,8,34,'#c98a4a') for a in(-32,-22,16,26)];P('M-40 -34Q-44 -62 -20 -62H22Q40 -60 38 -34Q20 -24 -4 -28Q-30 -24 -40 -34Z','#d99a55');P('M-40 -34Q-44 -62 -20 -62H-8Q-26 -46 -20 -28Q-34 -26 -40 -34Z','#a5703a');L('M-38 -54Q-58 -62 -54 -82','#a5703a',7);C(40,-68,17,'#d99a55');E(54,-62,11,8,'#f0d5b0');C(63,-65,4,'#1b1513');P('M30 -82Q18 -76 24 -54Q36 -58 38 -72Z','#8a5a36');C(43,-73,2.4,'#1b1513');R(20,-60,18,6,'#2f6a8f','rx="3" transform="rotate(50 28 -56)"');Z();L('M724 798Q740 800 806 820','#8a2f2f',3)
# a cyclist's bench with a warm lunch, gulls, leaves blown from the avenue
G(478,880,1);[R(a,-40,8,40,'#5a4a40') for a in(-54,46)];R(-64,-48,128,9,'#a5673a');R(-64,-37,128,5,'#7a4a2c');R(-58,-84,116,10,'#b9784a');R(-58,-70,116,10,'#b9784a');[R(a,-84,6,40,'#5a4a40') for a in(-50,44)];Z()
G(440,832,.85);P('M-16 0V-44H16V0Z','#2f6a8f');R(-16,-50,32,9,'#c9d2d8','rx="3"');R(-16,-30,32,6,'#f4c23b');Z();G(500,832,1);P('M-16 -38H16L4 0H-4Z','#f7eedd');[nut(a,b,.8,c) for a,b,c in((-7,-40,0),(6,-42,20),(0,-48,-10))];Z();smoke(500,776,56,10,.35)
stand(384,840,1);stand(850,760,1.05,-1);pigeon(566,842,1);pigeon(566+46,860,1,-1,'#e8ecf0');blowing(3,850,890,560,680,1.3)
