# corrected after the photo: the pot is tied up in a cloth, the hole has a pale concrete rim in dark earth, a round wooden lid with a crossbar lies beside it; the man no longer wears the cap of the Ribatejo herdsmen
start('day',133,330)
GR='floor';SK=2
sun(160,100,42);skyfill(0,150,skip=(0,1),seed=8);birds((560,180,1.1),(600,204,.9))
# the lake of Furnas with green hills and the old grey chapel by the water
P('M0 340V200Q120 140 260 200T540 230T760 190T900 230V340Z','#6fa57a');P('M0 350V260Q100 220 230 260T440 310V350Z','#4a8a50');P('M900 350V250Q780 230 680 270T520 330V350Z','#4a8a50');forest(320,40,12,22,('#2f6a3a','#3f8045','#5a9a4b','#4a8f45'),12)
sea(336,470,'#a5dcd0','#5fa5a8',18);duck(620,410,.8);duck(680,430,.8,-1);rowboat(400,420,.5,'#d9362b','#fff');sail(230,424,.6,'#f4b41a');sail(520,410,.5);[L(f'M{x} 452q-4 -40 {a} -70','#5f8a45',4) for x,a in((30,-8),(44,4),(60,12),(480,-8),(496,6))]
BR=('#8a6250','#5f4034','#a87c66')
G(780,352,1.05);R(-96,-76,104,82,BR[0]);R(-96,-76,18,82,BR[1]);bricks(-78,-72,84,74,12,BR[1]);P('M-102 -76Q-92 -100 -44 -102Q4 -100 14 -76Z','#c9d0d2');[L(f'M-44 -102L{a} -77','#9fa9ad',2) for a in(-84,-62,-26,-6)];R(-100,-80,112,7,BR[2])
[(R(x-3,-66,17,54,BR[2]),round_arch(x,-62,11,48,'#41608a')) for x in(-72,-46,-20)];[R(x,-76,5,82,BR[1]) for x in(-55,-29,-3)]
R(10,-150,44,156,BR[0]);R(10,-150,12,156,BR[1]);bricks(22,-90,30,90,8,BR[1]);R(5,-94,54,7,BR[2]);R(5,-154,54,7,BR[2]);round_arch(20,-142,10,40,'#bfe0ee');round_arch(36,-142,10,40,'#bfe0ee');round_arch(19,-44,26,50,'#2b1d18')
[P(f'M{x-5} -152L{x} -182L{x+5} -152Z',BR[2]) for x in(10,54)];P('M16 -154L32 -238L48 -154Z',BR[1]);P('M16 -154L32 -238L30 -154Z',BR[0]);cross(32,-234,.6);Z()
# warm ground, steaming holes
GP('M0 900V470Q200 440 450 456T900 450V900Z','#cbb79a','#8f7a60')
for _ in range(60):x,y=rnd(0,900),rnd(480,890);E(x,y,rnd(8,26),rnd(3,8),pick(['#b5a084','#dccaae','#a08c72']),'opacity=".8"')
def steam(x,y,s,n=3):
    for i in range(n):L(f'M{x+(i-n/2+.5)*22*s} {y}q{-24*s} {-34*s} 0 {-64*s}t0 {-62*s}t{8*s} {-50*s}','#fff',(12-i%2*4)*s,'opacity=".6"')
def hole(x,y,s,st=True):E(x,y,66*s,22*s,'#6b584c');E(x,y-1*s,54*s,17*s,'#d9d2c6');E(x,y-2*s,46*s,13*s,'#3a302a');E(x,y+2*s,40*s,9*s,'#6b5a4c');[C(x+a*s,y+b*s,5*s,'#e8dcc8') for a,b in((-18,0),(4,4),(20,-1))];steam(x,y-4*s,s) if st else None
def mound(x,y,s,t):
    E(x,y+4*s,66*s,18*s,'#000','opacity=".14"');P(f'M{x-62*s} {y+4*s}Q{x-40*s} {y-44*s} {x} {y-48*s}Q{x+40*s} {y-44*s} {x+62*s} {y+4*s}Q{x} {y+22*s} {x-62*s} {y+4*s}Z','#a58d70');P(f'M{x-62*s} {y+4*s}Q{x-40*s} {y-44*s} {x} {y-48*s}Q{x-30*s} {y-20*s} {x-20*s} {y+12*s}Z','#8a7358');R(x-2*s,y-104*s,5*s,60*s,'#7a5a3a');R(x-34*s,y-122*s,68*s,34*s,'#fffaf0','rx="4"');A(f'<text x="{x}" y="{y-98*s}" font-family="Arial" font-weight="700" font-size="{22*s}" fill="#d9362b" text-anchor="middle">{t}</text>')
hole(130,530,1);hole(300,500,.7);mound(480,540,.8,'Ana');mound(660,520,.7,'Rui');hole(820,540,.9);mound(70,680,1,'João')
# men lifting the pot out of the ground with hooks
P('M286 744Q300 700 366 694Q430 684 500 694Q566 704 576 746Q560 784 430 788Q300 784 286 744Z','#54433a')
for _ in range(90):a=rnd(0,6.283);q=math.sqrt(random.random());E(430+136*q*math.cos(a),740+42*q*math.sin(a),rnd(2.5,6),rnd(2,4),pick(['#3a2d27','#6b584c','#7d695b','#45372f']))
E(430,738,98,29,'#d9d2c6');E(430,738,86,23,'#8f8a84');E(430,741,80,19,'#2b231e');steam(430,700,1.3,4)
person(300,790,230,'#1b6a45','#3a3a44','#4a3426',SKIN[1],arms=[('M18 -110Q44 -96 62 -84',None),('M-18 -110Q20 -90 58 -76',None)],hat='straw');person(560,790,230,'#2c5fb8','#3a3a44','#b9b4ad',SKIN[1],arms=[('M18 -110Q44 -96 62 -84',None),('M-18 -110Q20 -90 58 -76',None)],hat='cap',f=-1)
L('M382 676L410 640M478 676L450 640','#8d939b',6);L('M360 668H500','#8d5a36',9)
G(430,730,1);P('M-52 -84H52V-10Q48 8 0 8Q-48 8 -52 -10Z','#b9c4cc');P('M-52 -84H-28V6Q-50 2 -52 -10Z','#8d9aa3');P('M-64 -78Q-70 -92 -56 -96Q-44 -114 -14 -116Q22 -120 48 -104Q70 -96 66 -78Q58 -66 48 -72Q36 -58 20 -68Q4 -56 -12 -68Q-28 -58 -40 -70Q-56 -64 -64 -78Z','#f3e6c4');P('M-64 -78Q-56 -64 -40 -70Q-28 -58 -12 -68Q4 -56 20 -68Q36 -58 48 -72Q58 -66 66 -78Q40 -82 20 -78Q0 -84 -20 -78Q-44 -84 -64 -78Z','#d9c79c')
[L(d,'#cdb988',2.6) for d in('M0 -100Q-24 -98 -48 -84','M0 -100Q-20 -88 -26 -74','M0 -100Q2 -86 6 -72','M0 -100Q20 -92 34 -76','M0 -100Q28 -100 54 -86')];P('M0 -100Q-22 -122 -14 -128Q-2 -122 2 -106Q8 -126 20 -122Q24 -112 0 -100Z','#fff6df');C(1,-101,5.5,'#d9c594');E(30,-92,7,4,'#b5946a','opacity=".6"');E(-34,-94,6,3.500,'#a8a8ac','opacity=".7"');Z()
# the round wooden lid with its crossbar
E(684,668,76,31,'#000','opacity=".2"');E(680,660,74,30,'#7a5638');E(680,655,74,30,'#c49a6c');[L(f'M{680+a} {655-30*math.sqrt(1-(a/74)**2):.0f}V{655+30*math.sqrt(1-(a/74)**2):.0f}','#94693f',2.6) for a in(-54,-32,-10,12,34,56)];P('M622 646L628 638L738 664L732 673Z','#8d5f3a');P('M622 646L628 638L738 664L736 667Z','#b5804f')
# the table with the stew: meats, cabbage, carrots, sweet potato, corn
P('M560 900L590 800H880L900 830V900Z','#fff');[L(f'M{600+i*34} 800L{574+i*40} 900','#d9362b',4,'opacity=".55"') for i in range(9)];[L(f'M{584-(y-810)*.25:.0f} {y}H900','#d9362b',4,'opacity=".55"') for y in(826,860)]
E(740,846,122,34,'#2c5fb8');E(740,842,114,30,'#fff');[C(x,y,r,c) for x,y,r,c in((680,836,20,'#8fc95a'),(700,822,16,'#b5dc7a'),(664,846,13,'#5a9a3a'))];P('M716 838q4 -30 44 -26q24 6 14 30q-30 14 -58 -4Z','#a5482c');P('M722 834q8 -18 34 -16','none','stroke="#e8a58a" stroke-width="5"');[G(x,y,1,1,r) or (P('M-6 -16H6L0 20Z','#f08a24'),Z()) for x,y,r in((786,826,70),(800,842,80))];E(824,838,18,11,'#e8a04a');E(810,854,18,11,'#d98a3a');[E(x,856,12,8,'#7a2a1c') for x in(716,742,768)];R(690,848,26,12,'#fff3cf');steam(740,814,.8,3)
cat(160,860,1.1,'#e08a3a','#b9682a');person(80,884,150,'#e2618a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(UP,None),(HIP,None)],hat='straw');dog(230,884,.01);bread(470,880,1)
