# from the photo: the island at the right, seen from the river bank, mirrored in the still river; morning mist over the dark trees at the left. Castle in the coordinates of an enlarged piece of the photo
skyf('fall',611,520);GR='lake';SK=2;GREEN=.0
fc(100,60,.8);fc(312,54,.62);fc(424,140,.62);fc(716,62,.8);fc(836,96,.6);vee(240,176,1.35,9);birds((470,36,1),(502,54,.8),(770,150,1),(800,172,.8));fc(80,196,.62);fc(330,214,.5)
# far bank: wooded hills that disappear in the mist
ridge(300,20,'#9db4c0',4);ridge(344,16,'#7f9a9c',9)
with evergreen():
    [C(x,y,r,pick(('#5f7d74','#6d8a7c','#54736c'))) for x,y,r in((rnd(-10,330),rnd(372,436),rnd(16,30)) for _ in range(90))];[tree(x,y,34,h,'#456a5e','#567d6c') for x,y,h in((22,372,84),(60,366,70),(104,378,92),(150,372,74),(198,384,84),(236,392,66))]
woods(436,30,11,20,10,0,330,cs=('#b98a3f','#c9a04a','#a5683f','#7f8a4a','#8f7a3f'));woods(420,14,12,20,14,60,250,cs=('#c98a2f','#d9a53f','#b5653a'))
mistband(396,46,.7);mist(110,362,210,.72);mist(240,388,240,.7);mist(40,392,170,.66);mist(200,322,180,.5);mist(60,338,120,.45)
R(0,448,900,60,'#7f8f5a')
Y0=496;S0=.53;X0=236
group('ilha')
with evergreen():ridge(392,12,'#8fa39a',12,step=70,x0=560,x1=900,to=496);[C(x,y,r,pick(('#6d8577','#7d9484','#5f7a6c'))) for x,y,r in((rnd(690,920),rnd(396,440),rnd(18,30)) for _ in range(40))]
A(f'<g transform="translate({X0} {Y0-915*S0:.1f}) scale({S0})">')
C1=('#d9a873','#a8714c','#f2cf9a');C2=('#b98058','#8a5a42','#d9a873');BK=('#b57d55','#8f5c42','#f3d6a6','#c99566')
def stone(x,y,w,h,n):
    for _ in range(n):R(rnd(x,x+w-16),rnd(y+4,y+h-10),rnd(9,17),rnd(5,8),pick(BK),'opacity=".55" rx="2"')
def teeth(x,y,w,n,c,k=17):
    s=w/(2*n-1)
    for i in range(n):R(x+2*i*s,y-k,s,k+2,c[0]);R(x+2*i*s,y-k,s*.32,k+2,c[1],'opacity=".7"');R(x+2*i*s-1,y-k-2,s+2,5,'#7a4f3c')
def rt_(x0,x1,y,yb,n,c=C1,fl=0):
    """round turret: lit in the middle, dark edges"""
    w=x1-x0;P(f'M{x0} {y}H{x1}L{x1+fl} {yb}H{x0-fl}Z',c[0]);P(f'M{x0} {y}H{x0+w*.2}L{x0+w*.2} {yb}H{x0-fl}Z',c[1],'opacity=".55"');P(f'M{x1-w*.24} {y}H{x1}L{x1+fl} {yb}H{x1-w*.24}Z',c[1],'opacity=".85"');R(x0+w*.32,y,w*.26,yb-y,c[2],'opacity=".5"');stone(x0+3,y,w-6,yb-y,int(w*(yb-y)/420));teeth(x0-2,y,w+4,n,c);R(x0-2,y-2,w+4,4,c[1],'opacity=".6"')
# hill behind the castle
P('M60 760Q40 620 120 520Q240 430 420 380H820Q980 400 1120 470Q1300 540 1420 640Q1560 640 1640 660V915H60Z','#5f6f45')
# keep behind everything
R(563,100,134,170,C1[0]);R(563,100,20,170,C1[1],'opacity=".45"');R(678,100,19,170,C1[1],'opacity=".8"');stone(570,104,118,140,44);teeth(562,100,136,6,C1);R(587,182,15,36,'#5a3a2e');R(583,178,23,5,C1[2]);L('M683 84V22','#f3efe6',5);P('M683 24q16 -8 30 0t30 0v24q-15 8 -30 0t-30 0Z','#fffaf0');L('M711 25v22M701 35h20','#c9301f',5);P('M698 22q8 0 15 2v26q-8 -2 -15 -2Z','#1b8a4b') if 0 else None
# far right wall in the shade
R(784,286,76,190,C2[0]);stone(790,290,64,160,26);R(806,268,54,206,C2[0]);R(842,268,18,206,C2[1],'opacity=".8"');stone(808,274,46,170,18);teeth(805,268,56,3,C2);P('M784 286L806 300V286Z',C2[1])
# wall between the turrets
R(545,250,148,160,C2[0]);R(598,250,94,160,C1[0]);R(598,250,94,160,C1[1],'opacity=".25"');stone(604,254,84,130,30);stone(550,254,44,130,12);teeth(548,250,144,7,C2)
R(368,234,112,190,C1[0]);R(368,234,20,190,C1[1],'opacity=".85"');stone(388,240,76,160,34);teeth(372,234,96,5,C1)
# low wall stepping down to the left
P('M175 420H240V392H306V470L176 510Z',C1[0]);P('M175 420H190V500L176 510Z',C1[1],'opacity=".6"');stone(180,424,120,60,24);teeth(174,420,64,4,C1);teeth(246,392,56,4,C1)
rt_(310,370,226,452,4);rt_(462,545,186,410,6,fl=-6);R(490,226,13,30,'#5a3a2e');rt_(692,782,200,470,6,fl=9);L('M336 208V160','#f3efe6',4)
R(726,268,9,30,'#5a3a2e')
# dark green shrubs and holm oaks under the walls
random.seed(77)
def sh(x,y,r,t=0):bush(x,y,r,*(('#36503a','#4d6b45','#6f8a55'),('#40583a','#5d7848','#86985c'),('#4c5f3f','#6d7f4c','#a0a565'))[t])
for x,y,r in((120,560,52),(180,520,44),(100,620,50),(250,500,46),(330,470,40),(1040,470,64),(960,470,52),(1130,510,56),(1210,540,52),(1290,580,50),(1370,620,48)):sh(x,y,r,0)
for x,y,r in((400,452,48),(470,430,44),(540,430,40),(620,420,54),(690,440,50),(760,480,46),(840,500,52),(910,510,50),(200,590,48),(290,560,50),(380,540,52),(470,520,52),(560,510,52),(650,520,54),(740,560,50)):sh(x,y,r,pick((0,1)))
for x,y,r in((160,660,42),(250,640,44),(340,630,46),(430,620,48),(520,610,46),(610,610,48),(700,630,48),(790,610,48),(880,600,50),(970,580,52),(1060,570,50)):sh(x,y,r,pick((1,1,2)))
with evergreen():
    for x,y in((330,600),(420,585),(860,585),(900,620),(560,640),(500,655)):      # prickly pears, as on the island
        [E(x+a,y+b,13,18,c,f'transform="rotate({q} {x+a} {y+b})"') for a,b,q,c in((0,0,0,'#7f9a55'),(-17,-20,-30,'#8fac60'),(16,-22,28,'#9ab86a'),(0,-34,0,'#8fac60'),(-28,-42,-20,'#a5bf72'))];[C(x+a,y+b,5,'#c9452f') for a,b in((-34,-60),(4,-52),(24,-40))]
# rocky slope: tawny earth, grey boulders
P('M-6 915Q0 840 60 760Q110 690 200 668L520 660L900 650L1100 700L1200 915Z','#a8824f');[E(x,y,rnd(30,70),rnd(10,18),pick(('#b98f55','#8f7a44','#c9a062'))) for x,y in((rnd(80,1000),rnd(700,890)) for _ in range(34))]
RK=('#a59a8c','#bdb1a0','#8f8478','#cfc3b0','#b5a48c')
for x,y,r in((90,730,44),(170,700,46),(320,660,28),(640,700,30),(790,720,36),(840,712,30),(130,800,56),(60,830,50),(230,770,58),(330,740,44),(420,720,36),(520,740,40),(600,760,46),(700,760,40),(500,840,54),(400,830,46),(820,820,48),(930,740,40),(300,850,48),(200,860,44),(640,850,40),(740,840,44)):rock(x,y,r,pick(RK))
[sh(x,y,r,q) for x,y,r,q in((230,700,40,2),(400,704,46,1),(520,690,40,2),(600,712,44,0),(720,690,42,1),(840,700,46,2),(930,690,48,0))];rock(470,716,30,RK[1]);rock(660,730,32,RK[3]);rock(310,724,30,RK[0])
for x,y,r in((30,915,36),(80,912,44),(130,915,46),(180,918,26),(270,916,22),(390,900,44),(450,915,30),(560,918,34),(610,916,48),(720,910,34),(765,914,42),(820,916,32),(880,914,40),(660,912,26)):rock(x,y,r,pick(RK))
for x,y,r,c in((260,880,34,0),(330,896,30,1),(480,900,24,0),(620,800,40,1),(560,900,26,0),(390,750,26,1),(700,900,22,0)):
    bush(x,y,r,*(('#a5622a','#cf8a35','#efbe5a'),('#7a4a2c','#a5693a','#c98f55'))[c]) if c or x<300 else sh(x,y,r,1)
KEEP.append((0,len(o)))
Z()
# golden ash trees on the right of the island
ft(738,494,1.35,'gold');ft(806,500,1.55,'orange');ft(868,498,1.2,'gold');ft(690,496,.75,'red');[bush(x,488,r,*c) for x,r,c in((704,16,('#a5622a','#cf8a35','#efbe5a')),(770,18,('#7a4a2c','#a5693a','#c98f55')),(840,18,('#8f7f35','#b5a045','#d9c862')),(890,20,('#a5622a','#cf8a35','#efbe5a')))]
Z()
KEEP.append((0,len(o)))
# river: mirror of the island, mist, warm light
i='rv';A(f'<defs>{grad(i,(0,"#c9d6d8"),(.25,"#8fb5c6"),(1,"#2f6690"))}</defs>');R(0,Y0,900,900-Y0,f'url(#{i})')
mirror('ilha',Y0,.62);R(0,Y0,900,900-Y0,'#2f6690','opacity=".12"')
L(f'M210 {Y0+1}H900','#e8efe9',3,'opacity=".7"');ripples(Y0+18,880,40,'#e8f2f4');mist(150,512,260,.6);mist(90,540,200,.42);mist(420,520,180,.3);R(0,484,236,14,'#6f7a4f')
woods(480,18,8,13,5,0,230,cs=('#b98a3f','#c9a04a','#8a6a3a','#7f8a4a','#a5683f'))
# the little boat that takes the visitors over
E(214,668,150,13,'#1f4a6a','opacity=".45"')
def boat(x,y,s):
    G(x,y,s);P('M-96 -30Q0 -10 104 -46Q98 -14 78 6Q0 20 -74 8Q-92 -8 -96 -30Z','#2f6f9f');P('M-96 -30Q0 -10 104 -46L102 -34Q0 2 -93 -18Z','#fff');P('M-74 8Q0 20 78 6L84 -2Q0 11 -80 0Z','#1b4668');Z()
for x,h,c,hr,n_,ht in((130,104,'#c9452f','#8a5a2c','#f3e6cd','wool'),(176,108,'#e0a83a','#b9b4ad','#2f6a8f',None),(222,104,'#6a5a9a','#4a3426','#e8b23a','wool'),(266,96,'#3f7a52','#c98a4a','#c9452f','wool')):bust(x,632,h,c,'#3a3f4a',hr,SKIN[int(x)%3],neck=n_,hat=ht)
person(318,640,112,'#2f3f5f','#3a3f4a','#b9b4ad',SKIN[1],arms=[(HOLD,None),(FW,None)],hat='flat',neck='#d9d2c2');boat(214,652,1.22);L('M356 566L386 690','#8d5a36',6);P('M380 680l14 -4l10 30l-14 6Z','#b97a48')
ripples(676,700,6,'#fff',60,380)
# our bank: golden rushes, people waiting for the boat, heron, bare twigs in the water
litter(380,890,640,810,14,2)
def rush(x,y,h,n,sp=30):
    for _ in range(n):a=rnd(-sp,sp);q=rnd(.6,1)*h;L(f'M{x+a*.5:.0f} {y}Q{x+a*.7:.0f} {y-q*.6:.0f} {x+a*1.3:.0f} {y-q:.0f}',pick(('#c9a04a','#a5803a','#e0bf62','#8f8a3f')),3.6)
    [(L(f'M{x+a} {y}L{x+a*1.2} {y-h*.98}','#8f7a3f',3.4),R(x+a*1.2-4.5,y-h*1.1,9,30,'#6b4328','rx="4.5"')) for a in(-sp*.6,sp*.1,sp*.7)]
for x,y,s in((420,800,1),(500,846,1.15),(610,868,.9)):
    G(x,y,s);L('M0 6Q4 -30 -10 -62M0 -20Q14 -34 22 -58M-5 -40Q-20 -50 -26 -66M16 -44L30 -50','#7a4a35',3.4);Z();[leaf(x+a*s,y+b*s,.75*s,c,q,'oval') for a,b,c,q in((-10,-66,'#d9822b',20),(24,-60,'#c9553a',40),(-28,-68,'#e0a83a',-30),(32,-50,'#b5452f',70))];L(f'M{x-18*s} {y+6}h{36*s}','#e8f2f4',3)
GP('M0 900V776Q120 760 236 806Q330 846 400 900Z','#a59a4f','#6f6334');GP('M620 900Q700 846 790 838T900 812V900Z','#a59a4f','#6f6334')
litter(0,330,812,892,34,1.7);litter(690,890,850,892,18,1.6)
R(196,828,150,12,'#8d5a36');[R(x,834,10,44,'#6b3f26') for x in(210,268,326)];L('M196 828H346','#c98f5a',4)
person(64,884,172,'#8a3f5f','#3f3a44','#b9b4ad',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(UPR,None),(HIP,None)]);person(146,890,178,'#3f6f8f','#4a3f38','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',arms=[(HOLDR,None),(DN,None)]);basket(262,880,.9,'mushrooms');robin(312,820,1,1)
rush(16,870,130,10,16);rush(876,880,140,16,26);rush(706,890,84,9,18)
stand(790,874,1.35,-1,'#cfd8de','#7f90a0',long=True);shroom(664,892,1,'#b5652f');shroom(838,888,1.1,'#c98f4a');duck(486,716,1.2);duck(566,744,1.05,-1);duck(430,690,.85)
