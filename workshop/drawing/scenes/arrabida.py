start('blue',92,420)
GR='sea';SK=2
sun(760,96,42);skyfill(0,150,skip=(5,),seed=8);birds((620,190,1.2),(660,214,1),(420,120,1))
R(0,390,900,80,'#8fd3e6')
# the green mountain falling into the sea, with grey limestone cliffs (from photos of Portinho)
ridge(330,10,'#9cc0c4',5,x0=560);R(560,340,340,60,'#9cc0c4')
P('M0 470V160Q80 130 170 160T330 210Q420 230 500 290T690 390Q800 420 900 430V470H0Z','#5f8f4a');P('M0 470V240Q90 220 180 260T360 320Q450 340 560 400L640 470Z','#4c7f42')
for x0,y0,n in((60,190,5),(220,230,5),(380,280,4)):
    for i in range(n):x=x0+i*26;y=y0+rnd(-10,14);P(f'M{x} {y}l10 -20l14 4l8 30l-10 22l-18 2Z',pick(['#cfc8ba','#b8b0a2','#ded8cc']));P(f'M{x} {y}l10 -20l2 38l-8 16Z','#8f8779','opacity=".6"')
random.seed(5)
for _ in range(120):
    x=rnd(0,620);y0=190+x*.33;y=rnd(y0+40,min(460,y0+240));bush(x,y,rnd(9,16),*pick([('#2f6a3a','#4a8a45','#7dad52'),('#3f7a3c','#5f9a48','#94bb5a'),('#5a7a35','#7f9f45','#b5c85a')]))
# turquoise water, bright near the sand
sea(452,900,'#5fd0d0','#1f86b0',44,'#e8fbfb');P('M0 560Q200 520 420 500T820 470V452H0Z','#aeeee0');P('M0 520Q220 486 440 476T840 456L700 440H0Z','#f7e8c0');P('M0 526Q220 492 440 482T840 460L836 456Q600 470 440 476T0 518Z','#fff')
# white houses with red roofs at the foot, wooden pier, stilts restaurant
for x,y,w,h in((-10,470,60,44),(56,476,50,40),(112,462,56,46),(30,440,50,36),(96,430,46,34),(172,474,46,34)):house(x,y,w,h,'#fffdf6','#d5623f',n=2,rows=1)
R(150,560,250,12,'#a5703f');R(150,570,250,5,'#7a4a2c');[R(162+i*40,574,8,40-i*2,'#7a4a2c') for i in range(6)];[R(150+i*28,540,4,22,'#8d5a36') for i in range(9)];L('M150 542H390','#8d5a36',4);[person(x,560,54,c,'#5a4a40') for x,c in((210,'#d9362b'),(250,'#2c7fd0'),(330,'#f4b41a'))]
# beach umbrellas and people
for i,(x,c) in enumerate(((300,'#d9362b'),(350,'#2c7fd0'),(420,'#f4b41a'),(480,'#e2618a'),(560,'#1b8a4b'),(640,'#d9362b'))):y=486-i*4;L(f'M{x} {y}v-26','#fff',3);P(f'M{x-18} {y-22}Q{x} {y-44} {x+18} {y-22}Z',c);P(f'M{x-6} {y-22}Q{x} {y-44} {x+6} {y-22}Z','#fff')
# the little rock island and boats
G(700,600,1);P('M-90 6Q-70 -34 -40 -30Q-20 -66 14 -54Q40 -58 54 -26Q80 -20 92 6Z','#a89c8b');P('M-90 6Q-70 -34 -40 -30Q-20 -66 14 -54Q-10 -30 -20 6Z','#8a7f70');[bush(a,b,10,'#4c7f42','#6f9a48','#a5bb5a') for a,b in((-10,-44),(20,-42),(40,-22),(-40,-20))];E(0,8,100,8,'#e8fbfb');Z();gull(700,520,.9);stand(716,548,.6)
sail(470,640,.95,'#fff','#2c5fb8');rowboat(200,690,1,'#d9362b','#fff');rowboat(840,690,.95,'#f4b41a','#2c7fd0',-1);sail(850,520,.5,'#f4b41a');rowboat(560,560,.5,'#fff','#2c7fd0')
# underwater in front: fish, sea horse, diver with snorkel (letters say MARINHO)
P('M0 760Q150 740 300 760T600 756T900 760V900H0Z','#1a7aa5','opacity=".55"')
for x,y,s,c,d,f in((140,810,1.1,'#f4b41a','#d98a1c',1),(240,860,.9,'#e8662c','#b5441a',-1),(420,800,1,'#8fd0e8','#5f9fc0',1),(700,860,1,'#e2618a','#b53a66',-1),(820,800,1.05,'#f4b41a','#d98a1c',-1)):fish(x,y,s,c,d,f)
G(560,830,1.25);L('M0 -46Q18 -44 16 -24Q14 -6 2 6Q-10 22 6 32Q18 34 14 24','#f08a24',12);C(-2,-46,12,'#f08a24');L('M-8 -46L-26 -40','#f08a24',8);C(-4,-50,2.4,'#111');[L(f'M{14-i} {-30+i*10}l10 {-2+i}','#c9621a',4) for i in range(4)];Z()
G(345,760,1.25);C(0,-14,17,SKIN[0]);P('M-18 -16Q-18 -36 0 -36Q18 -36 18 -16Q0 -26 -18 -16Z','#4a3426');R(-14,-20,28,12,'#2b2b33','rx="5"');R(-11,-17,22,7,'#8fd3e6','rx="3"');L('M16 -10Q28 -10 26 -46','#f4b41a',5);E(0,6,30,7,'#e8fbfb');Z()
[L(f'M{x} 900q-10 -20 0 -36t0 -34','#2f8f5a',7) for x in(40,64,480,506,640,770,880)];[C(x,y,r,'#dff6fb','opacity=".7"') for x,y,r in((300,820,5),(310,800,4),(620,790,5),(632,772,4),(90,770,4))]
