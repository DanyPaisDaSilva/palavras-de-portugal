start('blue',91,470)
GR='grass';SK=2
sun(120,96,40);skyfill(0,150,skip=(0,),seed=3);birds((210,190,1.2),(248,214,1));pc(800,190,.55)
# the plain, the red roofs of the town and the river Sado far away
ridge(330,8,'#a9c4c9',3);R(0,338,900,16,'#8fcbe0');R(0,352,900,20,'#d9cfa0');ridge(368,8,'#a5ba78',5);R(0,376,900,140,'#94b060')
town(lambda x:404+26*math.sin(x/90),610,930,420,520,20,wall=['#fffdf6','#f7ead0','#fff'],roof='#d9683c',w0=30,w1=46,h0=26,h1=38);[rt(x,430,rnd(.35,.5)) for x in range(10,150,26)]
GP('M0 520Q200 440 420 430T760 500L900 560V900H0Z','#86ad4c','#5c8c38')
W=('#cdb083','#a0835a','#e6cda2')
# inner castle: gate walls, thick round corner, and the tall keep with its little turret (from photos)
poly([(110,470),(110,352),(300,330),(300,470)],W[0]);pbricks([(110,470),(110,352),(300,330),(300,470)],W,40);smerl(110,352,300,330,W,8,11)
R(130,270,170,76,'#f0c088');P('M122 272L146 240H290L308 272Z','#c9603a');[win(148+i*38,288,16,24) for i in range(4)];R(236,222,16,26,'#f0c088')
poly([(296,460),(296,318),(560,318),(560,470)],W[0]);pbricks([(296,460),(296,318),(560,318),(560,470)],W,60);smerl(296,318,560,318,W,11,11)
round_arch(440,400,40,64,'#4a3a30');poly([(424,470),(424,392),(438,380),(438,470)],W[2])
mas(420,330,112,170,W,.34,46);R(414,160,124,8,W[2]);smerl(414,164,538,164,W,7,13);mas(424,162,40,46,W,.34,8);smerl(420,120,468,120,W,3,11);round_arch(486,200,16,32,'#4a3a30');round_arch(486,262,16,32,'#4a3a30');L('M444 116V60','#4c3a30',3.4);P('M446 60q14 -7 26 1t26 0v26q-14 6 -26 0t-26 -1Z','#1b8a4b');P('M462 57q6 2 10 4t26 0v26q-14 6 -26 0l-10 -4Z','#d9362b')
# the old convent of Santiago, now a pousada: long white building with a dark red roof
R(560,350,230,106,'#fffdf6');P('M548 354L580 312H776L804 354Z','#b5523a');[L(f'M{560+i*20} 352L{588+i*16} 314','#8f3a28',2) for i in range(12)];[win(578+i*38,368,14,20) for i in range(6)];[win(578+i*38,408,14,20) for i in range(6)];R(560,446,230,10,'#d9cfba');mas(556,462,18,60,W,.3)
# the lower wall with pointed corners like a star, green in between
P('M20 560L240 492L330 546L560 500L700 556L880 520V610L700 664L560 604L330 656L240 596L20 660Z',W[0]);P('M240 492L330 546V656L240 596Z',W[1]);P('M560 500L700 556V664L560 604Z',W[1]);pbricks([(20,560),(240,492),(240,596),(20,660)],W,26);pbricks([(330,546),(560,500),(560,604),(330,656)],W,30);pbricks([(700,556),(880,520),(880,610),(700,664)],W,22)
P('M20 560L240 492L330 546L560 500L700 556L880 520V530L700 568L560 512L330 558L240 504L20 572Z',W[2])
rtower(240,506,26,40,W,3);rtower(560,514,26,40,W,3)
[bush(x,y,r,'#3a6f3c','#56914a','#8bb552') for x,y,r in((60,520,24),(150,494,22),(400,508,22),(640,520,20),(820,506,24))]
# below: path, vineyard and people (it is wine country), a medieval knight for the children
GP('M0 900V690Q240 640 450 690T900 650V900Z','#9cc25a','#6a9c3e');P('M390 900Q420 780 520 700L560 690Q500 780 560 900Z','#e6d2a0')
vines(10,330,770,54,5);vines(0,360,870,66,5);vines(620,890,760,50,4)
person(470,850,170,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='cap');person(400,860,112,'#d9362b','#5a4a40','#c98a4a',SKIN[0],arms=[(UP,None)]);
horse(700,870,1.35,'#8a5a36','#3a2418',-1,lambda:(P('M-15 -92Q-20 -132 0 -138Q20 -132 15 -92Z','#c9d2d8'),P('M-10 -132H12L10 -96H-8Z','#d9362b'),P('M-12 -94H14L12 -52Q14 -44 10 -20H-2Q-6 -50 -4 -62Z','#aab6be'),C(1,-152,14,'#c9d2d8'),R(-2,-156,16,5,'#2b2b33'),P('M0 -166Q-12 -190 -26 -178Q-14 -174 -8 -162Z','#d9362b'),L('M10 -124L34 -112','#aab6be',9),L('M34 -40V-210','#7a4a2c',5),P('M34 -210L70 -198L34 -184Z','#d9362b')))
person(840,860,150,'#e2618a','#8a5ad0','#4a3426',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');dog(580,884,.8);daisies(560,680,870,894,10);daisies(20,340,884,898,14)
