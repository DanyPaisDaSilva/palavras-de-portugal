# from the photo: round hole with a pale concrete rim in a heap of dark brown earth, steaming; big aluminium pot tied up in a stained cream cloth; round wooden lid with a crossbar, a long hoe lying on it; second heap of earth behind, grey crusted ground. Autumn: before sunrise in November, mist on the lake, cold air full of steam, coats and woollen hats
skyf('falldusk',612,330);GR='none';SK=1;FALL=False
for x,y,s in((110,52,.62),(330,34,.5),(566,72,.56),(770,60,.7)):pc(x,y,s,'#f7dfe4','#c9a0bf')
stars(9,60);birds((440,60,1.2),(470,84,1),(420,92,.9),c='#4a4a78')
# crater rim, the lake in the mist, dark conifers and a few golden trees
P('M0 210V130Q90 92 190 118T380 140Q500 96 620 124T900 92V210Z','#7f7aa8');P('M0 220V168Q120 130 250 160T520 172Q660 140 760 156T900 138V220Z','#565f86')
sea(196,262,'#f3b79a','#8f86a8',9,'#fff0dc');mist(180,202,300,.6,'#fff3ea');mist(640,214,340,.5,'#fff3ea')
r=random.Random(4)
def fir(x,y,h,c='#2f4a48',c2='#3f6058'):
    R(x-h*.02,y-h*.1,h*.04,h*.1,'#4a3a32')
    for i in range(6):w=h*(.2-.027*i);b=y-h*.07-h*.145*i;P(f'M{x-w:.1f} {b:.1f}Q{x-w*.3:.1f} {b-h*.1:.1f} {x} {b-h*.23:.1f}Q{x+w*.3:.1f} {b-h*.1:.1f} {x+w:.1f} {b:.1f}Q{x:.1f} {b+h*.035:.1f} {x-w:.1f} {b:.1f}Z',c);P(f'M{x} {b-h*.23:.1f}Q{x+w*.3:.1f} {b-h*.1:.1f} {x+w:.1f} {b:.1f}Q{x+w*.5:.1f} {b+h*.02:.1f} {x+w*.15:.1f} {b+h*.02:.1f}Z',c2)
for x,h in((-4,170),(40,200),(84,150),(812,150),(852,205),(900,180)):fir(x,268,h)
ft(136,270,.62,'orange');ft(756,268,.6,'gold');ft(182,266,.42,'red')
# grey crusted ground
GP('M0 262Q200 246 450 254T900 250V900H0Z','#b3a89f','#7f7269')
for _ in range(120):
    y=268+620*r.random()**1.2;k=.4+(y-260)/640;x=r.uniform(0,900);E(x,y,r.uniform(14,46)*k,r.uniform(3,8)*k,r.choice(('#c6bcb2','#a0948b','#d6cfc6','#94877d','#b89f8c')),f'opacity="{r.uniform(.4,.8):.2f}"')
def clods(x,y,a,b,n,cs=('#2f2520','#54433a','#66534a','#3a2d27','#76645a')):
    for _ in range(n):t=r.uniform(0,6.283);q=math.sqrt(r.random());u,v=x+a*q*math.cos(t),y+b*q*math.sin(t);k=r.uniform(2.5,6.5);E(u,v,k,k*.72,r.choice(cs))
def heap(x,y,w,h,s=1):
    """heap of dark damp earth; x centre, y foot"""
    E(x+8,y+4,w*.56,h*.2,'#000','opacity=".2"');P(f'M{x-w*.54} {y+4}Q{x-w*.34} {y-h*.34} {x-w*.16} {y-h*.9}Q{x} {y-h*1.12} {x+w*.15} {y-h*.88}Q{x+w*.32} {y-h*.36} {x+w*.54} {y+4}Q{x} {y+h*.22} {x-w*.54} {y+4}Z','#43352e');P(f'M{x-w*.54} {y+4}Q{x-w*.34} {y-h*.34} {x-w*.16} {y-h*.9}Q{x-w*.1} {y-h*1.02} {x} {y-h*1.0}Q{x-w*.12} {y-h*.4} {x-w*.1} {y+h*.13}Q{x-w*.36} {y+h*.1} {x-w*.54} {y+4}Z','#2f2520','opacity=".7"')
    for _ in range(int(w*h/120)):t=r.random();v=y-h*.92*t;u=x+r.uniform(-1,1)*w*(.46*(1-t)**1.15+.1);k=r.uniform(2,5)*s;E(u,v,k,k*.75,r.choice(('#54433a','#66534a','#2f2520','#7a675c','#3a2d27')))
def puff(x,y,h,w,op=.34,seed=1,c='#fff'):
    q=random.Random(seed)
    for i in range(int(h//13)):t=i*13/h;C(x+math.sin(i*.55+seed)*w*(.25+t*.5)+q.uniform(-6,6),y-i*13,w*(.26+.5*t)+q.uniform(0,6),c,f'opacity="{op*(1-t*.8):.2f}"')
# pots still under the earth: heaps with a coloured stick each, steaming in the cold
for x,y,w,h,c in((330,300,96,38,'#d9362b'),(470,290,84,32,'#2c7fd0'),(600,296,92,36,'#e8b23a'),(720,306,90,34,'#3f8a52')):heap(x,y,w,h,.6);L(f'M{x+22} {y-h*.6}v-34','#8d6a48',3.4);P(f'M{x+22} {y-h*.6-34}h24l-6 8l6 8h-24Z',c);puff(x-6,y-h,90,22,.3,x)
heap(196,404,300,126);puff(230,300,120,34,.2,3)
# warm rocks with yellow sulphur, and ferns
E(852,392,60,8,'#000','opacity=".18"');[(rock(x,y,q,c),E(x-q*.1,y-q*.86,q*.42,q*.16,'#e8cf4a')) for x,y,q,c in((838,376,34,'#8b7f78'),(880,384,30,'#a3978e'),(812,388,20,'#9a8d85'))]
for x,y,h in((872,344,44),(846,392,30)):
    for a in(-62,-34,-8,20,48):
        G(x,y,h/44,1,a);L('M0 0Q3 -22 0 -46','#4f7a3f',2.4);[P(f'M0 {-8-i*7}Q{f*9} {-14-i*7} {f*(13-i*2)} {-8-i*7}Q{f*6} {-6-i*7} 0 {-5-i*7}Z','#6f9a4a' if a>0 else '#5a8a45') for i in range(5) for f in(-1,1)];Z()
puff(826,356,90,22,.3,13)
# two men bring the next pot on a pole
def tiedpot(x,y,s,w=1):
    """big aluminium pot, its lid and top tied up in a stained cream cloth; x centre, y foot"""
    G(x,y,s);E(6,2,112,20,'#000','opacity=".25"');P('M-100 -104H100L92 -16Q88 14 0 16Q-88 14 -92 -16Z','#a9b9c5');P('M-100 -104H-58L-54 10Q-88 4 -92 -16Z','#7f919f');P('M52 -104H78L72 6Q62 10 48 12Z','#d5e0e7');P('M-93 -26Q0 6 93 -26L92 -16Q88 14 0 16Q-88 14 -92 -16Z','#7f919f','opacity=".55"');L('M-98 -58Q0 -34 98 -58','#8b9ca9',3)
    L('M-101 -96Q-128 -92 -122 -66Q-116 -52 -98 -58M101 -96Q128 -92 122 -66Q116 -52 98 -58','#8d9ba6',9);L('M-101 -96Q-128 -92 -122 -66M101 -96Q128 -92 122 -66','#d5e0e7',3)
    P('M-128 -104Q-140 -122 -120 -130Q-110 -168 -62 -178Q-30 -204 6 -194Q36 -206 70 -184Q112 -172 122 -136Q144 -120 130 -98Q124 -84 104 -88Q92 -62 66 -74Q46 -50 16 -70Q-8 -50 -34 -72Q-62 -56 -78 -80Q-104 -70 -108 -90Q-126 -88 -128 -104Z','#f0e2bd')
    P('M-128 -104Q-126 -88 -108 -90Q-104 -70 -78 -80Q-62 -56 -34 -72Q-8 -50 16 -70Q46 -50 66 -74Q92 -62 104 -88Q124 -84 130 -98Q96 -100 70 -92Q40 -82 14 -90Q-20 -80 -50 -92Q-90 -92 -128 -104Z','#d3bf92')
    [L(f'M4 -140Q{a*.5+8} {b-26 if b<-120 else b-18} {a} {b}',c_,w_) for a,b,c_,w_ in((-112,-116,'#c9b27f',4),(-84,-156,'#cdb788',3.6),(-40,-182,'#d3bf92',3.4),(20,-188,'#cdb788',3.4),(74,-172,'#d3bf92',3.6),(116,-126,'#c9b27f',4),(-70,-88,'#c0a874',4),(-20,-80,'#c9b27f',4),(38,-82,'#c0a874',4),(88,-94,'#c9b27f',4))]
    P('M-14 -140Q-34 -166 -16 -172Q0 -164 4 -146Q14 -170 32 -164Q40 -150 16 -136Q38 -128 32 -114Q14 -112 6 -132Q-8 -112 -26 -120Q-32 -134 -14 -140Z','#fbf0d3');C(4,-140,10,'#d9c594');L('M-10 -160Q-2 -152 2 -144M26 -156L10 -142','#c9b27f',3)
    [E(a,b,c_,d,e,'opacity=".55"') for a,b,c_,d,e in((60,-128,16,9,'#8a94a0'),(-58,-134,14,7,'#b58f5a'),(-70,-112,9,5,'#8a6a45'),(92,-112,10,6,'#a5804f'),(24,-100,11,5,'#8a6a45'))];[C(q.uniform(-100,100),q.uniform(-170,-84),q.uniform(1.4,3),'#5a463a') for q in [random.Random(9)] for _ in range(34)];Z()
person(452,416,150,'#2f5f7a','#3a3a44','#4a3426',SKIN[1],neck='#e0a83a',hat='wool',hatc='#c9452f',arms=[(DN,None),('M18 -108Q30 -98 34 -110',None)]);person(640,420,150,'#a5452f','#4a4038','#b9b4ad',SKIN[0],neck='#fff6e2',hat='flat',beard='#d8d4cc',f=-1,arms=[(DN,None),('M18 -108Q30 -98 34 -110',None)])
L('M430 306L662 310','#8d5a36',8);L('M510 312L546 350L582 312','#e6d3a5',4);tiedpot(546,412,.36);puff(546,330,70,24,.3,8)
# the open hole in its heap of earth
P('M-10 520Q30 474 110 452Q170 420 262 424Q370 420 420 462Q500 486 560 520Q600 560 540 600Q470 652 380 664Q240 700 120 676Q40 676 -10 650Z','#3d302a');P('M-10 600Q120 640 300 634Q470 620 560 540Q590 566 540 600Q470 652 380 664Q240 700 120 676Q40 676 -10 650Z','#2b211c');clods(270,560,290,112,330)
E(262,512,148,70,'#4a3b33');E(262,508,134,62,'#c9c2b8');E(262,511,124,56,'#8f8b86');P('M140 520A124 56 0 0 1 384 520Q366 566 262 568Q160 566 140 520Z','#5d5a5c');E(262,536,96,30,'#22222b');[L(f'M{x} {y}q{a} 14 {b} 30','#a5a09a',2.6) for x,y,a,b in((170,486,2,8),(206,470,-2,4),(250,462,3,0),(300,464,-3,-2),(344,478,2,-8))];P('M128 508A134 62 0 0 1 396 508A134 56 0 0 0 128 508Z','#e6e0d6')
clods(262,584,180,20,60);puff(262,530,300,76,.36,2)
# the round wooden lid with its crossbar, and the long hoe
E(700,540,144,72,'#2b211c','opacity=".55"');k=len(o);E(692,528,136,68,'#6b4a34');E(692,520,136,68,'#b58a5f');A(f'<clipPath id="lid"><ellipse cx="692" cy="520" rx="136" ry="68"/></clipPath><g clip-path="url(#lid)">')
[(P(f'M{x} 440L{x+38} 600H{x+76}L{x+38} 440Z',c),L(f'M{x} 440L{x+38} 600','#7a5638',3)) for x,c in zip(range(500,860,38),('#c49a6c','#b08355','#cda679','#b98f62')*3)];[L(f'M{x} {y}q14 6 34 40','#8d6644',1.8,'opacity=".6"') for x,y in((580,500),(640,470),(730,490),(790,480),(700,540),(620,540))];P('M700 440Q820 450 840 540Q800 500 760 494Q720 470 700 440Z','#43352e','opacity=".8"');Z()
clods(762,482,62,20,60);P('M600 472L622 460L800 556L778 572Z','#8d5f3a');P('M600 472L622 460L800 556L796 562L612 472Z','#c08f5f');C(610,466,4,'#5a3d2c')
P('M676 532L704 520L712 548Q690 562 672 552Z','#9aa6ae');P('M676 532L704 520L706 530L680 542Z','#d5dde2');L('M688 526L716 492','#7f8b94',12);L('M712 496L858 300','#a87a4c',12);L('M709 494L854 299','#d3a874',4)
# the pot that has just come up
clods(470,770,250,60,60);tiedpot(470,790,1.12);puff(470,590,150,50,.24,5)
# the cook with the pot hook, a man with a lantern
person(112,884,226,'#4a5a72','#3a3a44','#4a3426',SKIN[1],neck='#c9452f',hat='wool',hatc='#e0a83a',beard='#6b4a34',arms=[(DN,None),(UPR,None)])
G(166,664,1.25);L('M0 0V14','#3a3a40',3);C(0,40,40,'#ffe08a','opacity=".28"');R(-15,14,30,6,'#3a3a40','rx="3"');R(-12,20,24,34,'#fff0b0');P('M-5 50Q-8 38 0 28Q8 38 5 50Z','#f08a24');R(-16,54,32,8,'#3a3a40','rx="3"');[R(a,20,2.4,34,'#3a3a40') for a in(-13,11)];Z()
person(786,892,216,'#8a4a6f','#4a4a6a','#8a5a2c',SKIN[0],skirt=True,apron='#f3ead6',neck='#2f7a8f',hat='wool',hatc='#fff6e2',arms=[(FWL,None),(DNR,None)]);L('M722 868L694 640Q690 618 672 624Q662 630 668 642','#59626a',7);C(717,748,9,SKIN[0])
# what goes into the pot
E(400,888,170,16,'#000','opacity=".2"');P('M250 892Q256 842 300 838H520Q556 842 560 892Z','#d9c9a5') if 0 else None
G(300,872,1.1);[C(a,b,c_,d) for a,b,c_,d in((0,-20,30,'#5f8a3f'),(-12,-26,20,'#7aa552'),(12,-24,20,'#8fb862'),(0,-30,14,'#b5d085'))];[L(d,'#dcebc0',2.6) for d in('M0 -4V-40','M0 -14L-20 -30','M0 -14L20 -28')];Z()
[(G(360+i*17,880-i%2*8,1.15,1,64+i*7),P('M-7 -20H7L0 26Z','#e8812b'),P('M-6 -20Q-14 -34 -8 -40Q0 -34 0 -22Q4 -38 10 -38Q12 -28 6 -20Z','#5f8a3f'),Z()) for i in range(4)]
[E(x,y,22,13,c,f'transform="rotate({a} {x} {y})"') for x,y,c,a in((470,880,'#b5563f',-14),(504,872,'#c9694a',10),(536,884,'#a84a38',-6))]
L('M574 874Q592 844 622 862Q646 880 622 890Q600 892 604 874','#7a2a22',15);L('M578 868Q594 848 620 864','#a5463a',4);G(668,886,1);[C(a,b,11,c) for a,b,c in((-14,-8,'#d9b27a'),(8,-10,'#e3c38f'),(-2,-22,'#cfa569'))];Z()
cat(44,560,.01);dog(860,640,.01)
G(842,650,1.05,-1);E(0,0,40,7,'#000','opacity=".18"');P('M-36 0Q-44 -34 -8 -38Q34 -38 36 -4L34 0Z','#e08a3a');P('M-36 0Q-44 -34 -8 -38Q-24 -20 -14 0Z','#b9682a');C(26,-20,16,'#e08a3a');P('M14 -30L15 -46L25 -36ZM29 -36L39 -44L39 -28Z','#e08a3a');L('M20 -20q4 4 7 0M31 -20q4 4 7 0','#2b2320',2);P('M27 -15h6l-3 4Z','#d9627a');L('M-34 -4Q-20 10 14 -2','#b9682a',9);L('M-14 -36l4 12M0 -38l2 12','#b9682a',4);Z()
[tufts(x0,x1,y0,y1,n,('#6f7f3a','#a59a4a')) for x0,x1,y0,y1,n in((0,60,700,740,6),(840,896,740,760,4),(560,640,470,480,0))];litter(20,880,280,320,8,1.2);litter(560,660,640,680,3,1.4);litter(880,900,720,860,2,1.4)
