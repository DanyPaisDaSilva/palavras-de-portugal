# from the photo: the glassworker turns the glowing ball on the wet black block, the iron in the other hand, square furnace mouth glowing at the right with a second rod in it, a second worker behind; outside the pinewood in October
skyf('fall',471,10);GR='table';SK=5;IN=1;FALL=False
A('<defs><radialGradient id="glow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".95"/><stop offset=".45" stop-color="#ff9a3a" stop-opacity=".45"/><stop offset="1" stop-color="#ff7a1c" stop-opacity="0"/></radialGradient><radialGradient id="ball" cx=".5" cy=".55"><stop offset="0" stop-color="#fffdf0"/><stop offset=".55" stop-color="#ffe9a0"/><stop offset=".85" stop-color="#ffb84a"/><stop offset="1" stop-color="#f58a2a"/></radialGradient><linearGradient id="fire" x2="0" y2="1"><stop offset="0" stop-color="#ffd04a"/><stop offset=".35" stop-color="#fff6cf"/><stop offset=".75" stop-color="#ffd76a"/><stop offset="1" stop-color="#f5862a"/></linearGradient></defs>')
# wall of big grey-blue tiles
R(0,0,900,900,'#5f7079');r=random.Random(2)
for j in range(9):
    for i in range(8):R(i*84-6,j*78-10,80,74,r.choice(('#74868f','#6b7d87','#7d909a','#687a84','#80929a')),'rx="2"');P(f'M{i*84-6} {j*78-10}h40l-40 36Z','#fff','opacity=".07"')
R(56,0,9,640,'#a9b5bb');R(56,0,3,640,'#e1e8ea')
# window on the pinewood of Leiria: pines stay green, bushes turn, a little rain
R(84,30,254,214,'#5a3d2c');k=len(o);A('<clipPath id="wi"><rect x="96" y="42" width="230" height="190"/></clipPath><g clip-path="url(#wi)">');R(96,42,230,190,'#b9d2dc');R(96,120,230,70,'#e8e2cf');fc(150,74,.4);fc(280,92,.36);ridge(170,8,'#8fa99a',3,60,240,90,330)
P('M90 190Q200 176 330 188V240H90Z','#a8904a');[pine(x,y,s_) for x,y,s_ in((120,206,.72),(160,196,.6),(196,204,.76),(292,206,.8),(250,196,.62))];[bush(x,y,r_,*c) for x,y,r_,c in((140,216,13,('#b5552f','#dd7f35','#f5a955')),(228,214,14,('#c98a1f','#e8b23a','#f7d66a')),(312,220,12,('#8f2f28','#c4452f','#e8764a')))];[shroom(x,230,.45) for x in(180,266)]
for _ in range(26):x,y=rnd(96,330),rnd(44,190);L(f'M{x:.0f} {y:.0f}l-3 11','#f2f8fa',1.6,'opacity=".8"')
Z();R(207,42,8,190,'#5a3d2c');R(96,132,230,7,'#5a3d2c');R(76,240,270,14,'#7a5238');nut(120,238,1.2);nut(142,238,1,14);leaf(176,232,1.1,'#d9822b',70,'maple');pumpkin(300,241,.62)
# coats, scarf and umbrella hung up by the window: outside it is cool
R(14,268,172,12,'#7a5238');[C(x,280,4,'#c9b89a') for x in(40,96,152)]
P('M18 292Q40 276 62 292L74 420H6Z','#8a3a2f');P('M18 292Q40 276 40 284V420H6Z','#000','opacity=".16"');L('M40 292V418','#5a2018',2);[C(45,y,2.6,'#e8c35a') for y in(320,350,380)];P('M28 286h24l6 92h-14l-6 -74l-6 60h-14Z','#e8b23a');[L(f'M{26+i} {330+i*14}h12','#c9861f',2.4) for i in range(3)]
P('M76 296Q96 280 116 296L126 414H66Z','#2f5f7a');P('M76 296Q96 280 96 288V414H66Z','#000','opacity=".16"');L('M96 296V412','#1f4256',2);P('M84 284Q96 270 108 284L104 300H88Z','#c9452f');C(96,274,5,'#fff6e2')
L('M152 284V300','#3a2a20',3);P('M140 304Q152 296 164 304L156 420H148Z','#3f7a52');P('M152 299L164 304L156 420H152Z','#2f5f3f');L('M152 420v12','#3a2a20',3);L('M152 304q-12 -14 0 -20','#6b4a34',4)
# furnace at the right: pale bricks above, iron frame, metal door, square mouth
R(560,0,340,640,'#8f7f6d');A('<clipPath id="bk"><rect x="560" y="0" width="340" height="640"/></clipPath><g clip-path="url(#bk)">')
for j in range(26):
    for i in range(-1,8):R(560+i*52+(j%2)*26,j*26,49,23,r.choice(('#b5a48a','#c2b196','#a8967c','#bca98c','#9f8c74')),'rx="2"')
Z();R(548,0,16,640,'#4f463e');P('M560 0H586V640H560Z','#000','opacity=".18"')
R(596,196,304,452,'#3f3a38');R(612,212,300,420,'#8b9094');R(612,212,300,26,'#a5abae');P('M612 212H760L612 420Z','#fff','opacity=".12"');[C(x,y,5,'#2f2b2a') for x,y in((626,226),(626,420),(626,618),(880,226))]
R(640,300,190,222,'#6a4a38');R(652,312,166,200,'#4a2e22');R(664,324,142,176,'url(#fire)');P('M664 324h26l-10 176h-16ZM806 324h-20l8 176h12Z','#f58a2a','opacity=".55"');R(676,346,118,5,'#ffb23a','opacity=".7"');P('M676 500q8 -40 24 -24q8 -40 26 -10q16 -34 28 6q18 -24 30 28Z','#fffbe6');C(735,412,190,'url(#glow)')
R(634,520,204,16,'#5a4a42');L('M742 470L884 566','#ffb84a',9);L('M800 510L900 577','#4a4f55',10);C(742,470,17,'url(#ball)')
R(846,250,40,64,'#5a6066','rx="4"');C(866,274,14,'#f3ead8');L('M866 274l7 -8','#c9301f',3);R(854,294,24,8,'#c9301f')
# shelf over the furnace with autumn colours in glass
R(588,150,312,14,'#6b4630');R(588,164,312,5,'#3f281c');[P(f'M{x} 169h10l-10 16Z','#3f281c') for x in(604,740,872)]
def gl(x,y,s,c,cd,kind):
    """blown glass, see-through, with rim, shade and shine"""
    G(x,y,s);E(5,1,26,5,'#000','opacity=".22"');b={'jug':'M-14 0Q-34 -22 -24 -50Q-14 -66 -12 -84L-18 -94H16L12 -84Q14 -66 24 -50Q34 -22 14 0Z','vase':'M-13 0Q-30 -30 -9 -60Q-4 -74 -16 -96H16Q4 -74 9 -60Q30 -30 13 0Z','dem':'M-22 0Q-40 -10 -36 -40Q-30 -66 -8 -72V-92H8V-72Q30 -66 36 -40Q40 -10 22 0Z','bowl':'M-12 0L-16 -6Q-46 -18 -44 -46H44Q46 -18 16 -6L12 0Z','gob':'M-16 0Q0 -6 16 0L4 -8V-34Q24 -42 20 -76H-20Q-24 -42 -4 -34V-8Z','bot':'M-14 0V-46Q-14 -58 -6 -66V-92H6V-66Q14 -58 14 -46V0Z'}[kind];P(b,c,'opacity=".88"');k=len(o);A(f'<clipPath id="g{k}"><path d="{b}"/></clipPath><g clip-path="url(#g{k})">');P('M-50 0V-100H-12Q-20 -50 -8 0Z',cd,'opacity=".55"');P('M14 0Q26 -40 12 -100H40V0Z','#fff','opacity=".18"');L('M-6 -10Q-16 -34 -6 -60','#fff',4,'opacity=".6"');C(8,-22,3,'#fff','opacity=".7"');C(2,-36,2,'#fff','opacity=".6"');Z()
    t={'jug':(0,-94,17),'vase':(0,-96,16),'dem':(0,-92,8),'bowl':(0,-46,44),'gob':(0,-76,20),'bot':(0,-92,6)}[kind];E(t[0],t[1],t[2],max(2,t[2]*.16),cd);E(t[0],t[1],t[2]*.84,max(1.2,t[2]*.10),'#fff','opacity=".5"');kind=='jug' and L('M16 -86Q44 -84 34 -54Q30 -42 22 -40',c,6);Z()
AM=('#e8952a','#a5581a');RB=('#c9342f','#7f1a22');OL=('#8f9f3a','#55632a');SM=('#a58fb5','#5f4a75');GN=('#2f9a6a','#1a5f42');BL=('#4fa3cf','#22638f');YE=('#f0c343','#b5851f')
for x,c,kd,s_ in((618,AM,'jug',1.05),(672,RB,'vase',1.08),(728,GN,'dem',1.0),(786,YE,'bot',1.2),(828,SM,'vase',.98),(876,AM,'gob',1.1)):gl(x,150,s_,*c,kd)
# tongs, shears and a glove hanging on the furnace door
R(842,520,52,8,'#3f3a38');[C(x,528,3,'#d9d2c4') for x in(852,868,884)];L('M852 530V566L846 612M852 566L858 612','#e1e6e8',5);C(852,566,4.5,'#4f565c');P('M870 532h18v30l6 -8q6 4 0 14l-6 12v22h-18Z','#e8b86a');P('M870 532h7v70h-7Z','#b5803a');R(870,532,18,8,'#c9452f')
# lamp over the bench
L('M470 0V52','#2b2622',4);C(470,92,70,'#ffe9a0','opacity=".16"');P('M428 92Q432 54 470 50Q508 54 512 92Z','#a5382a');P('M428 92Q432 54 470 50Q446 62 444 92Z','#000','opacity=".2"');E(470,92,42,8,'#ffedb0');C(470,98,11,'#fffbe0')
# second worker behind, blowing a small amber bubble
person(262,690,390,'#8a946a','#2c4a8f','#6b4a2c',SKIN[0],arms=[('M-18 -108Q-34 -96 -20 -92',SKIN[0]),('M18 -108Q34 -116 24 -126',SKIN[0])],hat='flat') if 0 else None
G(228,690,390/150);P('M-19 -74L-17 -4H18L20 -74Z','#2c4a8f');P('M-22 -66Q-26 -112 -12 -120H12Q26 -112 22 -66Z','#8a946a');P('M-22 -66Q-26 -112 -12 -120H-3Q-12 -100 -11 -66Z','#000','opacity=".15"');R(-5,-126,10,10,SKIN[0]);C(0,-137,14,SKIN[0]);C(-6,-138,1.7,'#2b2320');C(4,-138,1.7,'#2b2320');C(-12,-131,3.4,'#e8a080');P('M-15 -136Q-17 -155 0 -155Q17 -155 15 -136Q8 -147 0 -146T-15 -136Z','#7a5230');L('M-10 -130L-50 -97','#3a3f46',3);L('M-18 -110Q-32 -98 -34 -108','#8a946a',10);L('M18 -110Q24 -90 0 -98Q-12 -104 -20 -118','#8a946a',9);C(-34,-110,5.500,SKIN[0]);C(-21,-120,5.5,SKIN[0]);C(-57,-90,12,'#f0a03a','opacity=".92"');C(-57,-90,12,'none','stroke="#ffd98a" stroke-width="2"');C(-60,-94,3.4,'#fff','opacity=".8"');Z()
# the glassworker: pale T-shirt, light trousers, bare arms
MX,MY,Q=440,800,4.42
G(MX,MY,Q);SKN='#c98a63'
P('M-19 -74L-17 -4H18L20 -74Z','#8f8672');L('M0 -50V-4','#6d6554',1.4);P('M-19 -74L-17 -4H-9L-7 -74Z','#000','opacity=".16"');R(-20,-74,40,4.5,'#4a3a2c');R(-3,-74.500,6,5.500,'#c9b27a')
P('M-21 -68Q-25 -112 -11 -120H11Q25 -112 21 -68Q0 -64 -21 -68Z','#efe6dc');P('M-21 -68Q-25 -112 -11 -120H-4Q-13 -100 -11 -66Z','#b5a8a4','opacity=".6"');P('M21 -68Q25 -112 11 -120H7Q15 -100 13 -67Z','#ffb870','opacity=".55"');[L(d,'#c4b5aa',1) for d in('M-8 -80Q0 -76 8 -82','M-6 -73Q2 -70 10 -74','M-14 -98Q-8 -94 -6 -88')]
R(-5,-126,10,9,SKN);P('M-7 -120Q0 -112 7 -120Z',SKN);C(0,-137,14,SKN);C(-14,-136,3,SKN);C(14,-136,3,SKN);C(-5,-137,1.7,'#2b2320');C(6,-137,1.7,'#2b2320');L('M-8 -141.500q3 -2 6 0M3 -141.500q3 -2 6 0','#5a3d2c',1.300);L('M1 -135q3 3 0 4','#a56a48',1.1);L('M-4 -129Q1 -125.500 6 -129','#9c4a3a',1.7);P('M-15 -137Q-17 -156 0 -156Q17 -156 15 -137Q9 -147 1 -146T-15 -137Z','#3a2a20');C(9,-131,3,'#ff9a5a','opacity=".35"');P('M-9 -124.500Q0 -118.500 9 -124.500L7 -121H-7Z','#8a5a3c','opacity=".0"')
Z()
C(462,472,170,'url(#glow)')
G(MX,MY,Q)
# iron from the ball up to the right hand; block with its handle in the left hand
L('M12 -78L62 -113','#3a3f46',2.6);L('M54 -107.500L64 -114.500','#1f2226',4);L('M12 -78L24 -86','#ff9a3a',2.8)
C(6,-76,15.500,'url(#ball)');E(0,-83,5,3,'#fff','opacity=".85"')
L('M-54 -66L-12 -58','#1b1c20',4);P('M-13 -73Q-8 -68 -2 -72Q4 -66 11 -70Q17 -66 22 -71L20 -44Q4 -40 -12 -46Z','#17181c');P('M-13 -73Q-8 -68 -2 -72L-3 -44L-12 -46Z','#34373d');[L(f'M{-10+i*5.5} {-66+i%3}l{-.5} 17','#4f545c',.8,'opacity=".8"') for i in range(6)];[C(a,b,1,'#aebcc4','opacity=".8"') for a,b in((-7,-60),(3,-54),(14,-58),(9,-48))];L('M-12 -72Q-6 -67 -1 -71Q5 -65 11 -69Q17 -65 21 -70','#ffb84a',1.3)
L('M-18 -109Q-36 -98 -40 -84','#efe6dc',12);L('M-37 -90Q-42 -78 -39 -66',SKN,8);C(-39,-65,5.500,SKN);[L(f'M{-43+i*3} -67.500l1 6','#a56a48',1.1) for i in range(4)]
L('M18 -109Q34 -106 40 -98','#efe6dc',12);L('M38 -100Q47 -92 47 -100',SKN,8);C(47,-102.500,5.500,SKN);[L(f'M{43+i*2.8} -105l1.500 5','#a56a48',1.1) for i in range(3)]
Z()
# workbench with finished pieces, tools, an autumn vase, chestnuts for the break
wood(660,'#a86f42','#6f4327','#54301b');R(0,652,900,12,'#c48a58')
R(20,676,0,0,'#000')
G(86,800,1.35);gl(0,0,1,*GN,'dem');Z();[L(d,'#6d4c38',4) for d in('M86 690Q80 620 50 570','M86 690Q92 620 118 560','M86 700Q88 630 84 548','M66 622Q40 606 26 612','M108 604Q132 596 150 604')]
for x,y,c,a in((50,568,'#c9452f',-30),(30,610,'#e8b23a',-70),(60,600,'#d9822b',-20),(84,546,'#b5452f',0),(118,558,'#e0a83a',24),(148,602,'#c9553a',70),(104,592,'#d9622f',30),(76,580,'#f0c14b',-8),(128,628,'#d9822b',50),(44,640,'#b5452f',-50)):leaf(x,y,1.75,c,a,'maple')
gl(206,790,1.25,*AM,'jug');gl(282,842,1.15,*RB,'gob');gl(338,862,1.15,*YE,'gob')
def gpump(x,y,s,c,cd):
    G(x,y,s);E(4,1,44,7,'#000','opacity=".25"');[E(a,-24,b,25,c,f'opacity="{q_}"') for a,b,q_ in((-24,18,.85),(24,18,.85),(-12,17,.8),(12,17,.8),(0,14,.8))];[L(f'M{a} -46Q{a*1.5} -24 {a} -2',cd,2.4,'opacity=".7"') for a in(-18,-7,7,18)];L('M-28 -36Q-34 -24 -28 -12','#fff',4,'opacity=".7"');P('M-4 -46Q-6 -58 4 -64Q12 -62 8 -56Q4 -54 5 -46Z','#3f8a5a');Z()
gl(414,776,1.0,*BL,'bot');gl(504,768,1.05,*RB,'jug');gpump(456,808,1.12,'#f0862a','#b5501a');G(566,770,1);E(3,2,24,5,'#000','opacity=".22"');P('M-20 -44H20V-4Q20 0 14 0H-14Q-20 0 -20 -4Z','#f4efe4');P('M-20 -44H-10V0H-14Q-20 0 -20 -4Z','#cfc6b4');L('M20 -36Q36 -34 32 -20T20 -10','#f4efe4',6);E(0,-44,20,5,'#5f3a22');R(-20,-26,40,5,'#c9452f');L('M-6 -54q-6 -9 0 -17t0 -16M8 -54q6 -9 0 -17t0 -16','#fff',3,'opacity=".75"');Z();gpump(548,846,.92,'#e8b83a','#a57a1c')
G(420,884,1);E(4,3,74,8,'#000','opacity=".22"');L('M-70 -2L64 -16M-70 -14L64 -12','#565d65',7);L('M-70 -2Q-88 -8 -70 -14','#565d65',7);Z()
gl(646,812,1.35,*BL,'bowl');[C(x,y,13,c) for x,y,c in((620,748,'#c9301f'),(648,742,'#e8b23a'),(674,748,'#c9301f'))];[C(x-4,y-4,3.4,'#fff','opacity=".6"') for x,y in((620,748),(648,742),(674,748))]
gl(748,786,1.15,*OL,'vase');gl(812,802,1.2,*SM,'dem');basket(700,892,.98,'chestnuts',False);nut(626,884,1.4,10);nut(604,872,1.1,-18)
def cone(x,y,s):
    G(x,y,s);E(2,1,18,4,'#000','opacity=".2"')
    for j in range(6):w=16-abs(j-1.500)*3.2;[P(f'M{a-6} {-4-j*7}Q{a} {-13-j*7} {a+6} {-4-j*7}Q{a} {-1-j*7} {a-6} {-4-j*7}Z',('#c08048','#e0ae74')[(j+i)%2]) for i,a in enumerate((-w*.7,0,w*.7))]
    Z()
cone(820,888,1.25);cone(868,880,1.1);leaf(774,872,1.8,'#d9822b',60,'maple');leaf(184,872,1.8,'#c9452f',-50,'maple');leaf(238,884,1.5,'#e8b23a',30,'oak');gl(870,800,1.0,*AM,'bot');bread(110,884,.95) if 0 else woodpile(70,896,.92,3)
