# from the photos: sand strip on the right with red lifeguard shelter, big lifebuoy on a pole, wooden pergola and ramp into the clear water, village of red roofs on the low hill, golden fields and vine rows, comb-shaped pontoon
start('blue',301,320)
GR='lake';SK=2
sun(98,84,40);pc(330,76,.72,'#fff','#cfe6f2');pc(676,58,.6,'#fff','#cfe6f2');pc(836,66,.52,'#fff','#cfe6f2');pc(520,150,.42,'#fff','#cfe6f2');pc(846,160,.4,'#fff','#cfe6f2');pc(232,186,.4,'#fff','#cfe6f2');birds((200,60,1),(236,92,1.2),(500,60,1.3),(556,86,1),(640,140,1.1),(790,120,1),(60,200,1.1),(110,222,.9),(420,180,1),(720,176,1.2),(764,152,.9))
# far hills: dark pine woods at the right, village of red roofs on the low hill
ridge(262,10,'#8fb4a4',4);P('M520 330Q600 246 700 232T900 240V400H520Z','#4f8a5a');forest(262,60,8,16,('#2f6b45','#3b7d4c','#4a8f55','#356f4a'),16,600,900)
P('M0 400V292Q120 262 260 258Q420 252 560 286Q640 300 700 320V400Z','#8fb35c')
G(0,0,.62);random.seed(4);town(lambda x:404+abs(x-440)*.07,130,900,436,476,20,wall=['#fffdf6','#fbf0da','#fff','#f3dcc0'],roof='#d0502f',w0=34,w1=50,h0=28,h1=40);Z()
forest(302,34,6,12,('#3f7f43','#579a4b','#6fae52'),9,20,640);cyp(150,296,36);cyp(160,298,28);cyp(282,282,40)
# golden fields, vine rows, dark hedges down to the water
P('M0 402V318Q180 304 340 322T700 330L900 330V402Z','#e6c266');P('M0 340Q160 320 330 346Q240 366 0 366Z','#f6e2ae');P('M250 322Q420 312 620 336L560 366Q400 352 250 322Z','#d29a45')
[[C(x,330+j*8+(x-250)*.03,3.1,pick(('#3f8a3f','#59a349'))) for x in range(290-j*4,560-j*10,9)] for j in range(4)]
P('M0 402V376Q160 366 380 380V402Z','#8fbf52');[C(rnd(0,300),rnd(372,382),rnd(5,9),pick(('#3f7f43','#4f9147'))) for _ in range(26)];[C(x,348+(x-20)*.02,rnd(4,7),'#4f8a45') for x in range(20,230,13)];P('M380 402V372Q450 360 560 372L700 380V402Z','#f0b83a')
forest(388,30,7,13,('#3f7f43','#5a9a4b','#74b052'),6,560,900);[bush(x,398,9,'#3f7f43','#5a9a4b','#86c052') for x in(40,140,236,330,410,476)]
# the lake: deep blue far away, clear and light near the sand
A('<defs>'+grad('lk',(0,'#1d6fb8'),(.3,'#2388c8'),(.62,'#4fb4dc'),(.86,'#a5dfe6'),(1,'#e3e6bf'))+'</defs>');R(0,400,900,400,'url(#lk)');L('M0 428H330M60 446H250','#dff3fb',4,'opacity=".7"')
# sand strip with bank of grass
P('M196 462Q330 436 470 432T900 420V704Q820 690 740 646Q640 590 560 552Q420 486 196 462Z','#9fe0e2','opacity=".7"')
GP('M226 460Q340 438 470 434T900 424V680Q822 664 744 622Q650 572 566 530Q440 474 226 460Z','#f7e3ac','#ecc77e');P('M560 436Q720 420 900 410V500Q820 470 700 462T560 436Z','#a9c95a')
ripples(414,462,14,'#dff3fb',x1=300);ripples(480,740,40,'#e9fafb',x0=0,x1=560)
# trees: round bush trees at the water, big green trees at the right edge
for x,y,s,cs in((292,452,.7,('#3f6f3a','#5b8f43','#86b050')),(336,450,.86,('#4a7a3a','#6a9a45','#97bd58')),(560,444,.66,('#4a7a3a','#6a9a45','#97bd58'))):rt(x,y,s,cs);[L(f'M{x} {y}L{x+a*s} {y-50*s}','#6b5140',3.4*s) for a in(-26,-12,14,28)]
rt(792,446,1.15);rt(874,456,1.5,('#4f9a35','#79bb45','#b5dc62'))
# red lifeguard shelter with its curved roof, ramp and white ring
G(424,476,1.05);P('M-48 -4H52V-24H-48Z','#c7402c');R(-48,-26,100,6,'#e8583a');P('M-86 0L-48 -22V-14L-70 0Z','#d9482f');[L(f'M{x} -24V-72','#c7402c',5) for x in(-44,44)];P('M-58 -78Q-10 -112 40 -92Q62 -78 58 -34L44 -40Q44 -66 30 -72Q-10 -84 -52 -66Z','#ee6237');P('M-58 -78Q-10 -112 40 -92Q62 -78 58 -34L52 -36Q54 -74 36 -84Q-8 -100 -54 -72Z','#ff8a5a');C(-62,-46,9,'none','stroke="#fff" stroke-width="5"');R(-20,-20,40,12,'#fff','rx="2"');Z()
bust(412,451,58,'#f4b41a',hair='#5a3a24',skin=SKIN[1],hat='cap');bust(444,451,56,'#f4b41a',hair='#c98a4a',skin=SKIN[0],arms=[(UPR,None)]);R(377,448,100,20,'#c7402c');R(377,448,100,6,'#e8583a');R(402,455,42,9,'#fff','rx="2"')
# small hut with brown roof
[L(f'M{x} 470V424','#7a5236',4.5) for x in(500,540)];P('M484 428L520 400L556 428Z','#8a5a38');P('M484 428L520 400L512 428Z','#6b4327');R(500,452,40,5,'#a5733f')
# the big lifebuoy on its pole
L('M596 492V262','#8d979f',6);C(596,270,4,'#d9362b');C(596,318,36,'none','stroke="#d9362b" stroke-width="19"');[P(f'M{596+26.500*math.cos(a-.24):.1f} {318+26.500*math.sin(a-.24):.1f}L{596+45.500*math.cos(a-.2):.1f} {318+45.500*math.sin(a-.2):.1f}A45.500 45.500 0 0 1 {596+45.500*math.cos(a+.2):.1f} {318+45.500*math.sin(a+.2):.1f}L{596+26.500*math.cos(a+.24):.1f} {318+26.500*math.sin(a+.24):.1f}Z','#fff') for a in(.785,2.356,3.927,5.498)];C(596,318,46,'none','stroke="#a82a20" stroke-width="2"')
# wooden pergola and the ramp into the water
P('M560 520L640 486H742L716 512Q640 520 590 552L540 536Z','#a5673a');[L(f'M{566+i*22} {524-i*6}l{26+i*2} 16','#7a4526',2.4) for i in range(7)];L('M552 508L640 474','#8a5230',5);[L(f'M{556+i*28} {506-i*10}v20','#8a5230',4) for i in range(4)]
for x,y in((646,486),(684,478),(722,474),(760,470),(660,506),(704,500),(752,494)):R(x-4,y-104,8,104,'#7a4a2c');R(x-4,y-104,3,104,'#5a3420')
P('M628 390L770 368V379L628 402Z','#8d5a36');P('M642 408L774 388V399L642 420Z','#a5673a');[L(f'M{640+i*21} {388-i*3.200:.0f}L{654+i*20} {414-i*3:.0f}','#6b3f26',5) for i in range(7)];L('M660 470L704 464L752 460','#8a5230',5)
# parasols on the grass and sand
def parasol(x,y,s,a,b,r=0):
    G(x,y,s,1,r);L('M0 0V-104','#e9e2d2',5);P('M-62 -78Q-50 -128 0 -132Q50 -128 62 -78Q46 -88 31 -78Q15 -88 0 -78Q-15 -88 -31 -78Q-46 -88 -62 -78Z',a);P('M-31 -78Q-26 -124 0 -132Q-60 -124 -62 -78Q-46 -88 -31 -78Z',b);P('M0 -78Q2 -118 0 -132Q26 -124 31 -78Q15 -88 0 -78Z',b);C(0,-134,4,'#e9e2d2');Z()
parasol(806,520,.62,'#d9362b','#f4b41a',-6);parasol(866,526,.66,'#8a3fb0','#fff',7);parasol(838,574,.7,'#1b8a6b','#8fd64a',-4)
def bather(x,y,h,suit,skin=None,hair='#4a3426',kind='f',arms=None,f=1,hat=None,shadow=True):
    skin=skin or SKIN[0];G(x,y,h/150,f)
    if shadow:E(0,0,30,6,'#000','opacity=".18"')
    P('M-17 -52L-15 -2H-4L-1 -42L4 -2H15L17 -52Z',skin);E(-9,-2,10,4.500,skin);E(12,-2,10,4.500,skin);P('M-19 -60Q-23 -112 -12 -120H12Q23 -112 19 -60Z',skin)
    if kind=='f':P('M-19 -58Q-21 -94 -14 -106L-10 -106Q0 -92 10 -106L14 -106Q21 -94 19 -58L16 -44H4L0 -50L-4 -44H-16Z',suit);L('M-12 -105L-9 -119M12 -105L9 -119',suit,4);P('M-19 -58Q-21 -94 -14 -106L-10 -106L-9 -46L-16 -44Z','#000','opacity=".12"')
    else:P('M-20 -76L-20 -38H-3L0 -52L3 -38H20L20 -76Z',suit);R(-20,-76,40,5,'#fff','opacity=".7"')
    R(-5,-126,10,10,skin);C(0,-136,14,skin);C(-5,-137,1.7,'#2b2320');C(6,-137,1.7,'#2b2320');L('M-4 -130Q1 -125 6 -130','#9c4a3a',1.8);P('M-15 -134Q-17 -154 0 -154Q17 -154 15 -134Q8 -146 0 -145T-15 -134Z',hair)
    if kind=='f':P('M-15 -138Q-20 -118 -13 -112L-11 -134ZM15 -138Q20 -118 13 -112L11 -134Z',hair)
    if hat=='straw':E(0,-146,27,6,'#e8c667');P('M-14 -147Q-13 -164 0 -164Q13 -164 14 -147Z','#f0d584');R(-14,-151,28,4,'#c0392b')
    if hat=='cap':P('M-16 -143Q-16 -158 0 -158Q16 -158 16 -143Z','#2c7fd0');R(4,-146,20,4.500,'#1f5fa0','rx="2"')
    for d in arms or():
        L(d,skin,9);t=d.replace('Q',' ').replace('M',' ').split();C(float(t[-2]),float(t[-1]),5.500,skin)
    Z()
def swim(x,y,h,suit,skin,hair,kind='f',arms=None,hat=None):
    n=len(o);A(f'<clipPath id="b{n}"><rect x="{x-h}" y="{y-h*2}" width="{h*2}" height="{h*2}"/></clipPath><g clip-path="url(#b{n})">');bather(x,y+h*.48,h,suit,skin,hair,kind,arms,1,hat,False);Z();E(x,y,h*.3,h*.035,'#eafafb');L(f'M{x-h*.42} {y+h*.05}q{h*.1} {-h*.05} {h*.2} 0t{h*.2} 0t{h*.2} 0t{h*.2} 0','#eafafb',3)
# bathers on the sand
P('M762 604L772 588H838L830 604Z','#2c7fd0');P('M784 604L794 588H804L795 604ZM810 604L819 588H829L821 604Z','#fff');bather(620,540,64,'#e2418a',SKIN[1],'#2b2b33','f',[UP,HIPR]);bather(790,588,78,'#d9362b',SKIN[0],'#8a5a2c','m',[HIP,UPR],hat='cap');bather(874,634,92,'#1b8a6b',SKIN[1],'#4a3426','f',[UP,HIPR],hat='straw');bather(716,574,62,'#f4b41a',SKIN[2],'#2b2320','m',[UP,UPR])
C(752,560,11,'#fff');P('M741 560Q752 552 763 560Q752 568 741 560Z','#d9362b')
E(820,744,54,10,'#c9d28a','opacity=".8"');[C(820+rnd(-46,46),742+rnd(-6,6),2.600,'#fff') for _ in range(16)]
E(300,574,44,8,'#c9d28a','opacity=".7"');[C(300+rnd(-38,38),573+rnd(-5,5),2.400,'#fff') for _ in range(12)]
E(40,640,40,8,'#c9d28a','opacity=".7"');[C(40+rnd(-34,34),639+rnd(-5,5),2.400,'#fff') for _ in range(12)]
E(540,704,46,8,'#c9d28a','opacity=".7"');[C(540+rnd(-40,40),703+rnd(-5,5),2.400,'#fff') for _ in range(12)]
# in the water: swimmers, ring, canoe, pontoon with rowing boats
swim(520,566,74,'#2c7fd0',SKIN[0],'#c98a4a','f',[UP,UPR]);swim(610,630,80,'#8a3fb0',SKIN[1],'#4a3426','f',[UP,HIPR]);swim(706,690,88,'#d9362b',SKIN[2],'#2b2320','m',[UP,UPR])
G(0,0);[P(f'M{a} {b}l{w} {-w*.05:.0f}l8 9l{-w} {w*.05:.0f}Z','#b9c2c6') or P(f'M{a+8} {b+9}l{w} {-w*.05:.0f}v5l{-w} {w*.05:.0f}Z','#7f8b92') for a,b,w in((14,520,74),(56,500,78),(98,481,78),(146,560,82),(188,538,82),(226,517,82))];P('M58 590L222 470H244L88 592Z','#d9dfe2');P('M88 592L244 470V476L90 600Z','#8d979f');Z()
rowboat(80,494,.36,'#d9362b');rowboat(262,560,.42,'#1b8a4b','#f4d03a')
def kay(x,y,s,c,t,h=None):P(f'M{x-96*s} {y-6}Q{x} {y+24*s} {x+96*s} {y-6}Q{x} {y-16*s} {x-96*s} {y-6}Z',c);bust(x-30*s,y-2*s,104*s,t,skin=SKIN[1],hat=h);P(f'M{x-84*s} {y-2*s}Q{x} {y+22*s} {x+84*s} {y-2*s}Q{x} {y+8*s} {x-84*s} {y-2*s}Z',c);L(f'M{x-92*s} {y-44*s}L{x+30*s} {y-10*s}','#6b4a34',4.500*s);E(x-94*s,y-45*s,13*s,6.500*s,'#f4d03a');bust(x+36*s,y-2*s,96*s,'#f4b41a',skin=SKIN[0],hair='#8a5a2c',arms=[(UPR,None),(HOLD,None)]);P(f'M{x-84*s} {y-2*s}Q{x} {y+22*s} {x+84*s} {y-2*s}Q{x} {y+8*s} {x-84*s} {y-2*s}Z',c)
kay(424,664,1.05,'#e8622a','#2c7fd0','cap')
# pedal boat
G(44,-22);G(168,690,1.1);P('M-74 -10H74L62 14H-64Z','#fff');P('M-70 0H70L64 12H-64Z','#2c7fd0');R(-20,-30,70,22,'#f4b41a','rx="6"');Z();bust(158,664,104,'#d9362b',skin=SKIN[1],hat='straw',arms=[(HOLD,None),(UPR,None)]);bust(206,664,98,'#fff',skin=SKIN[0],hair='#c98a4a',arms=[(HOLD,None),(HOLDR,None)]);P('M94 660H250L238 706H98Z','#fff');P('M94 682H244L236 706H98Z','#2c7fd0');P('M94 660H250L248 668H94Z','#d5e3ea');E(168,708,92,6,'#eafafb');Z()
# near shore: shallow water, reeds, family with picnic and sand castle
GP('M0 900V800Q150 764 330 786T640 800Q800 806 900 770V900Z','#f7e3ac','#e5bd72');L('M0 798Q150 762 330 784T640 798Q800 804 900 768','#fdfdf3',6,'opacity=".85"')
for x,y in((24,790),(44,784),(62,792),(560,790),(580,796),(884,772),(866,778)):[L(f'M{x} {y}q{a} -26 {a*2.200} {-46+abs(a)*2}',pick(('#5a9a3f','#7fb84a','#8fbf52')),3) for a in(-6,-2,3,7)]
R(196,846,150,34,'#d9362b','rx="4"');[R(196+i*30,846,15,34,'#fff') for i in range(5)];parasol(108,886,1.36,'#2c7fd0','#fff',-5)
person(178,884,148,'#8a5ad0','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw',bun=False)
G(276,860,1);P('M-34 0Q0 -44 34 0Z','#d9362b');P('M-40 2Q0 14 40 2L34 -2H-34Z','#2f8f45');[E(a,b,2,3.200,'#2b2320') for a,b in((-14,-8),(0,-14),(14,-8),(4,-4))];Z();G(56,884,1);R(-34,-34,68,34,'#2c7fd0','rx="5"');R(-38,-46,76,14,'#fff','rx="5"');L('M-22 -46Q0 -70 22 -46','#d5dde2',5);Z()
bather(420,888,112,'#f4b41a',SKIN[1],'#5a3a24','m',[FW,HIP]);G(520,884,1.05);P('M-56 0L-46 -40H46L56 0Z','#e8c27a');P('M-56 0L-46 -40H-36L-42 0Z','#cda25a');[R(x-9,-74,18,38,'#f0d08c') or R(x-9,-74,6,38,'#cda25a') or [R(x-10+j*8,-81,5,9,'#f0d08c') for j in range(3)] for x in(-34,34)];R(-14,-62,28,26,'#f0d08c');P('M-16 -60L0 -88L16 -60Z','#e0b56a');L('M0 -88v-22','#6b4a34',3);P('M0 -110l24 8l-24 8Z','#d9362b');P('M-9 0V-14Q0 -26 9 -14V0Z','#8a6234');Z();bather(616,890,104,'#e2418a',SKIN[0],'#c98a4a','f',[FWL,HIPR])
G(682,888,1);P('M-20 -30H20L14 0H-14Z','#2c7fd0');R(-22,-34,44,7,'#fff','rx="3"');L('M-20 -32Q0 -62 20 -32','#fff',3.500);L('M30 -2L44 -40','#d9362b',6);P('M38 -40L52 -36L50 -56L40 -58Z','#d9362b');Z()
# ice cream seller's cool cart? no: ball, crab-free lake, dog and duck family
C(760,868,24,'#fff');[P(f'M760 868L{760+24*math.cos(a):.1f} {868+24*math.sin(a):.1f}A24 24 0 0 1 {760+24*math.cos(a+1.047):.1f} {868+24*math.sin(a+1.047):.1f}Z',c) for a,c in((0,'#d9362b'),(2.094,'#f4b41a'),(4.188,'#1b8a6b'))];dog(842,890,.95);duck(322,754,.95);duck(452,744,.7,-1);duck(494,752,.7,-1);[(E(x,y,6,14,'#d9362b'),L(f'M{x-5} {y-2}L{x} {y-9}L{x+5} {y-2}','#fff',2.400)) for x,y in((362,872),(378,868))]
