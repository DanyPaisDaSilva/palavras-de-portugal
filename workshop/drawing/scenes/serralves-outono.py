# from the first photo: the pink Casa de Serralves with its rounded bay, seen from the air above the garden: stairs, hedges, terrace with the three openings, turquoise basins down the middle axis; trees now gold and red, people at the autumn festival. In the coordinates of the photo (enlarged)
skyf('fall',415,130);GR='none';SK=1;GREEN=.0
fc(150,40,.6);fc(560,34,.66);fc(800,52,.5);fc(330,62,.34);vee(420,30,.9,9);birds((250,30,1),(690,28,1),(28,40,1),(668,56,.8))
S_=.64
A(f'<g transform="translate({-39*S_:.1f} {130*S_:.1f}) scale({S_})">')
PK=('#eda394','#d9857a','#f7bcae','#c06f68');SD=('#dc9a78','#c98464','#ecb594');HG=('#3f6638','#2f4f2d','#5a8347');ST0=('#b9aa9a','#8f8073','#d6cabb');TQ=('#34b3ae','#6fd6cf','#1f8d8f')
P('M0 -4H1500V500H0Z','#8f8a45')
# town at the horizon
for x,y,w,h,c in((60,28,70,34,'#efe6d8'),(190,24,60,30,'#e0d6c8'),(300,30,90,28,'#efe6d8'),(520,18,44,26,'#d9cdbd'),(826,-52,26,60,'#e9dccb'),(860,-46,26,56,'#dccfbf'),(892,-50,24,58,'#e9dccb'),(1010,-36,30,46,'#e0d6c8'),(1044,-30,26,42,'#efe6d8'),(640,26,80,30,'#efe6d8'),(1130,26,70,26,'#dccfbf')):
    R(x,y,w,h,c);R(x,y,w*.2,h,'#8a7a70','opacity=".3"');[R(x+w*.28+i*9,y+6+j*10,4,5,'#7a8794') for i in range(int(w*.66/9)) for j in range(int((h-6)/10))]
P('M0 24Q300 8 600 18T1100 14T1500 20V70H0Z','#8f8a45');woods(30,60,14,24,8,0,1500)
for x,y,w,h in((70,92,64,30),(180,96,100,34),(360,104,130,30),(620,86,120,24),(920,78,166,40),(380,140,90,24),(1250,86,80,30),(1010,132,70,26)):R(x,y-h,w,h,'#f6eee0');R(x,y-h,w*.14,h,'#cbbdb0');P(f'M{x-6} {y-h+2}L{x+14} {y-h-16}H{x+w-14}L{x+w+6} {y-h+2}Z',pick(('#c9603a','#b5512f')));[R(x+14+i*20,y-h+9,9,10,'#6d7a88') for i in range(int((w-14)/20))]
random.seed(14)
def crown(x,y,r,k,n=34):
    """a big tree seen from above: many round tufts, light at the upper left"""
    c={'gold':('#a8701c','#d99a2b','#f2c14a','#fbdc7a'),'orange':('#963f22','#cc6128','#ee8b3a','#f9b565'),'red':('#7a241f','#ad3527','#d65a3a','#ee8a62'),'green':('#2f4f33','#466f40','#6b9450','#93b567'),'brown':('#6d4427','#96602f','#c08a48','#ddb06a')}[k];i=len(o);C(x+r*.08,y+r*.1,r*.98,c[0])
    for j in range(n):a=rnd(0,6.283);q=r*math.sqrt(random.random())*.86;C(x+q*math.cos(a),y+q*math.sin(a)*.94,r*rnd(.17,.27),c[1])
    for j in range(n):a=rnd(0,6.283);q=r*math.sqrt(random.random())*.72;C(x-r*.12+q*math.cos(a),y-r*.16+q*math.sin(a)*.9,r*rnd(.1,.17),c[2])
    for j in range(n//2):a=rnd(0,6.283);q=r*math.sqrt(random.random())*.56;C(x-r*.22+q*math.cos(a),y-r*.3+q*math.sin(a)*.8,r*rnd(.05,.09),c[3])
    KEEP.append((i,len(o)))
for a in((560,96,44,'orange'),(650,112,38,'green'),(720,116,36,'gold'),(826,100,54,'gold'),(940,140,36,'red'),(1090,130,40,'brown'),(470,120,34,'red')):crown(*a)
for a in((36,140,86,'orange'),(140,150,70,'gold'),(340,110,36,'green'),(250,160,80,'red'),(60,250,66,'gold'),(170,270,60,'green'),(260,270,58,'gold')):crown(*a)
# sand paths and lawns of the upper garden
P('M0 330L150 330L330 392H1240L1500 392V1290H0Z',SD[0]);P('M0 440L150 330H300L170 440L90 540H0Z',SD[2]);P('M75 548L190 430L318 395H1200L1330 440L1440 560H75Z','#8f9a3f');P('M150 506L296 400H1200L1344 506Z','#ecdcc4');P('M150 506L296 400L330 400L196 506Z','#d6c4aa')
# ---- the pink house
P('M313 184L327 180V390L313 384Z',PK[3])
P('M1100 200H1252V406H1100Z',PK[1]);P('M1148 132H1206V202H1148Z',PK[0]);P('M1148 132H1164V202H1148Z',PK[1]);R(1176,168,11,24,'#4a5568');E(1192,86,48,12,PK[1]);E(1192,80,48,12,PK[2]);R(1178,84,26,48,PK[0]);R(1178,84,8,48,PK[1])
for d in('M376 182L420 166H570L588 184Z','M694 206L758 164L800 170L812 200Z','M806 186L850 158L896 186Z','M905 190L940 170H1140L1160 192Z'):P(d,'#c9583a')
[L(f'M{x} {168}L{x-6} 183','#8f3a26',2,'opacity=".6"') for x in list(range(420,580,14))+list(range(944,1140,14))];L('M758 164L752 206M850 158V186','#e88a62',2.500)
R(325,180,166,210,PK[0]);R(490,186,118,206,PK[1]);R(490,186,30,206,PK[3],'opacity=".55"');R(896,192,206,220,PK[0]);R(1100,200,16,206,PK[3],'opacity=".5"');[R(x,y,w,7,PK[2]) for x,y,w in((322,176,172),(488,182,122),(894,188,210),(1098,196,156))]
def gl(x,y,w,h,n=2,m=1,sh=False,g='#4a5a6a',lit=None):
    R(x-3,y-3,w+6,h+6,PK[3]);R(x,y,w,h,g);R(x,y+h*.0,w,h*.42,'#a5564f') if sh else None;P(f'M{x} {y+h}L{x+w*.5} {y}H{x+w*.8}L{x+w*.3} {y+h}Z','#fff','opacity=".16"')
    if lit:R(x,y+h*.45,w,h*.55,lit)
    [R(x+w*i/n-1.500,y,3,h,'#f3ece2') for i in range(1,n)];[R(x,y+h*j/m-1.500,w,3,'#f3ece2') for j in range(1,m)];R(x-4,y+h+2,w+8,5,PK[2])
gl(377,228,75,35,3,2,True);gl(398,310,54,48,3,2,True);gl(528,222,36,34,2,2);R(524,304,44,62,PK[3]);R(528,306,36,58,'#4a5a6a');R(528,306,36,18,'#a5564f');[R(x,322,2.600,42,'#f3ece2') for x in(533,545,557)];P('M508 392L524 366H568L582 392Z',ST0[2]);L('M512 384H578M518 375H573',ST0[1],2)
for x in(950,993,1036):gl(x,235,31,37,1,2)
for x in(948,1036):gl(x,322,33,68,2,3,False,'#4a5a6a')
gl(1140,240,40,34,2,2);gl(1140,322,34,60,2,3)
# strips of windows between thin pink fins, both sides of the bay
R(605,170,78,218,PK[1]);R(812,180,84,234,PK[1])
for i in range(3):
    x=612+i*23;R(x,182,17,196,'#efe6cc');R(x,290,17,88,'#4a4a50');[R(x,y,17,2.500,'#c9b99a') for y in range(200,290,18)];[R(x,y,17,2.500,'#e9b48a') for y in range(306,378,18)]
    x=818+i*26;R(x,192,19,214,'#8fb3b3');R(x,192,19,24,'#4a5a66');R(x,266,19,76,'#4a5a66');[R(x,y,19,2.500,'#dfeceb') for y in range(216,406,18)]
[R(x,166,6,222,PK[2]) for x in(606,629,652,675)];[R(x,176,7,238,PK[2]) for x in(811,838,864,889)]
# rounded bay with the balcony and the glass door
P('M680 208Q684 192 746 192Q808 192 812 208V424Q806 440 746 440Q686 440 680 424Z',PK[0]);P('M680 208Q684 194 708 193V438Q686 436 680 424Z',PK[1]);P('M724 192H766V440H724Z',PK[2],'opacity=".55"');P('M790 194Q810 198 812 208V424Q808 434 790 438Z',PK[1],'opacity=".7"');P('M678 208Q682 188 746 188Q810 188 814 208V216Q808 200 746 200Q684 200 678 216Z',PK[2])
gl(722,252,46,58,2,2,False,'#cfd9d4');P('M706 306Q744 298 782 306V322Q744 332 706 322Z',PK[2]);L('M707 298Q744 290 781 298','#4a3a3a',2.400);[L(f'M{x} {294+abs(x-744)*.1:.0f}V308','#4a3a3a',1.600) for x in range(710,782,8)]
R(716,344,56,78,PK[3]);R(720,348,48,72,'#ffd98a');[R(720+i*16-1.500,348,3,72,'#fff') for i in(1,2)];R(720,372,48,3,'#fff');P('M690 442L702 420H788L800 442Z',ST0[2]);L('M694 435H796M698 428H792',ST0[1],2.400)
# clipped box parterres with small trees, round bush
with evergreen():
    for x0,x1,x2,x3 in((296,548,505,230),(942,1180,1232,988)):
        P(f'M{x0} 410H{x1}L{x2} 478H{x3}Z',HG[2]);P(f'M{x3} 478H{x2}V494H{x3}Z',HG[1]);P(f'M{x0+30} 422H{x1-30}L{x2-34} 466H{x3+40}Z','#c98a6a');P(f'M{x0+60} 430H{x1-66}L{x2-76} 456H{x3+84}Z',HG[0]);P(f'M{x0+90} 436H{x1-98}L{x2-112} 449H{x3+118}Z','#c98a6a')
    bush(222,404,48,*HG[:2],HG[2]) if 0 else crown(216,392,50,'green',26)
def tw(x,y,s,k):L(f'M{x} {y}V{y-70*s}M{x} {y-34*s}L{x-26*s} {y-74*s}M{x} {y-40*s}L{x+26*s} {y-80*s}','#6d4c38',7*s);[crown(x+a*s,y-b*s,r*s,k,14) for a,b,r in((-26,88,28),(26,92,30),(0,120,34))]
tw(352,452,1,'orange');tw(1066,456,1.18,'gold')
# the cedar at the right, blue-green in every season; golden and red trees round it
crown(1420,200,96,'gold',50);crown(1470,330,90,'orange',46);crown(1300,150,46,'red')
with evergreen():
    P('M1296 474L1304 130H1318L1330 474Z','#6b4f3f')
    for i,(y,w) in enumerate(((112,46),(150,74),(192,104),(238,124),(286,134),(336,128),(384,104))):
        for f,c in((-1,'#3f6657'),(1,'#4f7a66')):P(f'M1312 {y-14}Q{1312+f*w*.6:.0f} {y-20} {1312+f*w} {y+10}Q{1312+f*w*.7:.0f} {y+26} {1312+f*w*.4:.0f} {y+18}Q{1312+f*w*.2:.0f} {y+28} 1312 {y+16}Z',c)
        P(f'M{1312-w*.8:.0f} {y+2}Q1312 {y-26} {1312+w*.8:.0f} {y+2}Q1312 {y-8} {1312-w*.8:.0f} {y+2}Z','#7da38c')
# hedge along the terrace, wide steps with curved cheeks, lawn strips with clipped balls
def ball(x,y,r):
    with evergreen():E(x+2,y+r*.5,r*1.1,r*.4,'#000','opacity=".2"');C(x,y-r*.3,r,HG[0]);C(x-r*.25,y-r*.6,r*.6,HG[2])
P('M75 548H480V574H60Z','#a3a446');P('M1010 548H1440L1456 574H1016Z','#a3a446')
with evergreen():
    for a,b in((130,552),(934,1372)):R(a,508,b-a,16,HG[2]);R(a,522,b-a,28,HG[1]);[C(rnd(a+8,b-8),rnd(526,546),4,HG[0]) for _ in range(26)]
P('M636 470H850L938 548H548Z',ST0[0]);[(L(f'M{636-88*t:.0f} {470+78*t:.0f}H{850+88*t:.0f}',ST0[1],3.500),L(f'M{636-88*t:.0f} {474+78*t:.0f}H{850+88*t:.0f}',ST0[2],3)) for t in[i/8 for i in range(1,8)]];L('M636 470Q566 476 546 550M850 470Q920 476 940 550',ST0[2],11);L('M636 474Q570 480 550 552M850 474Q916 480 936 552',ST0[1],3)
[ball(x,y,r) for x,y,r in((248,556,18),(434,558,15),(1058,558,14),(1244,558,14),(1386,556,16))]
# second path, second stairs, terrace, stepped side stairs
P('M70 646H434L420 684H60Z','#a3a446');P('M1058 646H1420L1440 684H1072Z','#a3a446');[ball(x,y,r) for x,y,r in((158,660,16),(386,660,15),(1106,658,19),(1326,656,18))]
with evergreen():R(60,686,436,40,HG[1]);R(60,684,436,10,HG[2]);R(986,686,454,40,HG[1]);R(986,684,454,10,HG[2])
P('M517 676H966L980 718H502Z',ST0[0]);[(L(f'M{517-15*t:.0f} {676+42*t:.0f}H{966+14*t:.0f}',ST0[1],3.500),L(f'M{517-15*t:.0f} {680+42*t:.0f}H{966+14*t:.0f}',ST0[2],3)) for t in(.05,.28,.51,.74)];[(R(x,664,26,58,ST0[0]),R(x,664,26,8,ST0[2])) for x in(492,964)]
P('M494 718H994L1008 778H478Z','#c9b2a3');P('M494 718H994L998 732H490Z','#b59c8e');P('M478 770H1008V780H478Z',ST0[2])
for f in(1,-1):
    mx=lambda x:x if f>0 else 1486-x
    for a,b,y in((490,380,724),(385,262,738),(268,142,752),(150,24,766),(120,0,820),(106,0,860),(84,0,900)):P(f'M{mx(a)} {y}H{mx(b)}L{mx(b-14)} {y+42}H{mx(a-10)}Z','#cdb3a4' if y<800 else '#c2a698');L(f'M{mx(a)} {y+1}H{mx(b)}',ST0[2],4);L(f'M{mx(a-6)} {y+40}H{mx(b-10)}',ST0[1],3)
    with evergreen():P(f'M{mx(106)} 796H{mx(222)}V778H{mx(346)}V764H{mx(476)}V852H{mx(400)}V838H{mx(106)}Z',HG[1]);P(f'M{mx(100)} 790H{mx(222)}V772H{mx(346)}V758H{mx(476)}V768H{mx(350)}V782H{mx(226)}V800H{mx(100)}Z',HG[2])
    R(min(mx(414),mx(448)),794,34,58,'#3a2b26');C(mx(306),812,12,'#cdb3a4');C(mx(306),812,7,HG[1]);C(mx(306),812,3,'#cdb3a4')
with evergreen():R(470,776,542,80,HG[1]);R(470,776,542,8,HG[2]);[C(rnd(476,1006),rnd(788,848),4,HG[0]) for _ in range(44)]
for x in(556,693,829):R(x,796,96,58,'#4a2f28');P(f'M{x} 796H{x+96}V806H{x}Z','#2f1d1a');[(R(x+a,796,12,58,'#fbf4ea'),R(x+a,796,4,58,'#cfc0b4')) for a in(8,76)];R(x+30,816,36,30,'#7a4a3a')
[(R(x,804,14,14,'#cdb3a4'),R(x+4,808,6,6,HG[1])) for x in(530,665,800,934)]
# lawns and the great turquoise basin
P('M104 838H398L356 968H56Z','#9aa043');P('M1086 838H1382L1430 968H1124Z','#9aa043');P('M452 856H1032L1060 968H412Z','#9aa043')
P('M398 852H452L412 968H356Z',SD[2]);P('M1032 852H1086L1124 968H1060Z',SD[2]);P('M56 962H356V972H52Z','#7d7a30');P('M1124 962H1430V972H1124Z','#7d7a30');P('M412 962H1060V972H412Z','#7d7a30')
P('M496 856H986L1000 934H832L824 944H660L652 934H480Z',ST0[2]);P('M506 858H974L988 926H826L818 936H664L656 926H492Z',TQ[0]);P('M506 858H974L976 868H504Z',TQ[2]);[L(f'M{x} {y}h{w}',TQ[1],3.500) for x,y,w in((540,886,50),(620,906,70),(760,884,56),(860,908,70),(700,922,50),(920,890,36),(520,912,40))]
P('M692 938H782L772 966H704Z',ST0[2]);P('M700 942H774L766 960H710Z',TQ[0])
# lower garden: sand, paved middle with the thin water channel, square basin, long side basins
P('M546 970H930L958 1290H512Z','#d99372');L('M546 970L512 1290M930 970L958 1290',ST0[2],8);L('M738 966V1084',TQ[0],8);L('M733 966V1084M743 966V1084',ST0[2],3)
for x0,x1 in((60,516),(956,1440)):R(x0,1092,x1-x0,44,'#a3a446');R(x0,1132,x1-x0,34,'#b5a090');R(x0,1132,x1-x0,6,ST0[2]);R(x0,1166,x1-x0,72,ST0[2]);R(x0+8,1174,x1-x0-20,54,TQ[0]);R(x0+8,1174,x1-x0-20,8,TQ[2]);[L(f'M{x0+30+i*96} {1196+(i%2)*14}h54',TQ[1],3.500) for i in range(4)];R(x0,1238,x1-x0,50,'#9aa043')
for i in range(5):
    y=1150+i*24
    for a,b in((520-i*3,628),(846,958+i*3)):R(a,y,b-a,24,ST0[0]);R(a,y,b-a,9,ST0[2]);R(a,y+20,b-a,4,ST0[1])
P('M632 1078H844L858 1250H616Z',ST0[2]);P('M616 1240H858V1290H616Z',ST0[1]);P('M646 1090H830L842 1230H632Z',TQ[0]);P('M646 1090H830L831 1102H645Z',TQ[2]);[L(f'M{x} {y}h{w}',TQ[1],4) for x,y,w in((670,1128,60),(750,1150,56),(690,1180,70),(660,1208,50),(770,1206,46))];P('M690 1250H784V1290H690Z',TQ[0]);[L(f'M{x} 1250V1290',TQ[1],4) for x in(708,730,752,770)]
# leaves everywhere, floating on the basins too
litter(80,1420,556,668,60,1.5);litter(110,390,846,950,34,2);litter(1100,1410,846,950,34,2);litter(60,1440,978,1082,70,2);litter(510,970,866,920,10,1.700);litter(650,826,1112,1220,9,2);litter(70,500,1184,1222,6,2);litter(980,1420,1184,1222,6,2);litter(440,650,942,962,8,1.600);litter(840,1040,942,962,8,1.600);litter(60,1440,1100,1128,30,1.900);litter(180,1320,414,500,24,1.200)
# big trees at the edges
for a in((14,384,74,'red'),(24,620,86,'gold'),(8,740,66,'orange'),(1480,600,96,'red'),(1476,740,74,'gold'),(1486,470,50,'green')):crown(*a)
crown(56,1190,96,'orange',50);crown(150,1262,60,'gold',34);crown(1460,1170,110,'gold',56);crown(1376,1262,62,'red',34)
Z()
# ---- the autumn festival: walkers, gardener with leaves, sack race, music, a stall with apples and pumpkins
sx=lambda x:(x-39)*S_;sy=lambda y:(y+130)*S_
for x,y,h,t,l,f,hh in((620,454,30,'#2f6a8f','#2d3340',1,None),(880,456,30,'#e0a83a','#3a3f4a',-1,'wool'),(700,640,44,'#3f7a52','#3a3f4a',1,'wool'),(736,640,46,'#f3e6cd','#4a3a30',-1,None),(1000,620,42,'#6a4a7a','#2d3340',-1,'flat'),(840,752,50,'#c9452f','#3a4a6a',-1,'wool'),(600,754,50,'#2f5f7a','#4a3a30',1,None)):person(sx(x),sy(y),h,t,l,pick(('#4a3426','#8a5a2c')),pick(SKIN),neck=pick(WARM),hat=hh,f=f)
person(sx(330),sy(632),46,'#4f7a52','#3a4a5a','#b9b4ad',SKIN[1],hat='flat',arms=[(FWL,None),(FW,None)]);rake(sx(362),sy(632),48,16);pile(sx(420),sy(634),.52);barrow(sx(240),sy(634),.5,1,'leaves')
person(sx(1230),sy(630),34,'#e0a83a','#2f5f8a','#4a3426',SKIN[0],hat='wool',arms=[(UP,None),(UPR,None)]);person(sx(1172),sy(634),36,'#c9452f','#4a3a30','#8a5a2c',SKIN[0],arms=[(UP,None),(UPR,None)]);pile(sx(1202),sy(642),.4);[leaf(sx(x),sy(y),.7) for x,y in((1166,560),(1190,548),(1214,556),(1236,566),(1200,570))]
def sack(x,y,h,c,hr,sk,hat=None,hc=None):
    E(x,y+5,h*.24,4.5,'#000','opacity=".22"');person(x,y-8,h,c,'#8a6a45',hr,sk,arms=[('M-18 -108Q-30 -92 -20 -76',None),('M18 -108Q30 -92 20 -76',None)],neck=pick(WARM),hat=hat,hatc=hc);G(x,y-4,h/150);P('M-28 -76Q0 -68 28 -76L31 -6Q16 4 0 0Q-16 4 -31 -6Z','#c9a56a');P('M-28 -76Q0 -68 28 -76L27 -66Q0 -58 -27 -66Z','#e3c48c');L('M-14 -56Q-10 -30 -16 -8M10 -56Q14 -30 8 -8','#a5824a',3);Z()
sack(150,768,88,'#c9452f','#4a3426',SKIN[0],'wool','#2f6a8f');sack(218,756,84,'#2f7a7a','#8a5a2c',SKIN[1]);sack(284,772,90,'#8a4a8f','#2b2320',SKIN[0],'wool','#e0a83a')
person(96,770,100,'#3a5a7a','#3a3f4a','#d8d4cc',SKIN[1],hat='flat',neck='#e0a83a',arms=[(UPR,None),(HIP,None)]);P('M119 672l24 -6v16l-24 5Z','#fff6e2');L('M119 670V694','#5a3a2a',2.600)
# musicians: accordion, bass drum, tambourine
person(630,768,102,'#8a3f2f','#33383f','#4a3426',SKIN[0],hat='flat',neck='#e0a83a',arms=[(DN,None),(DNR,None)]);G(630,768,.68);P('M-34 -100L-12 -96V-62L-34 -58Z','#a51f2c');P('M34 -100L12 -96V-62L34 -58Z','#a51f2c');[P(f'M{-12+i*6} -97h3l1 36h-5Z','#f3e6cd' if i%2 else '#33383f') for i in range(4)];[R(27,-96+i*6,5,4,'#fff') for i in range(6)];[C(-28,-92+i*7,1.700,'#fff') for i in range(5)];C(-37,-80,6,SKIN[0]);C(37,-80,6,SKIN[0]);Z()
person(706,774,104,'#2f6a8f','#3a3034','#2b2320',SKIN[1],hat='wool',hatc='#c9452f',arms=[(HIP,None),(UPR,None)]);C(706,728,25,'#7a2a28');C(706,728,21,'#f7ecd8');C(706,728,21,'none','stroke="#e0a83a" stroke-width="2.600"');L('M689 716L723 740','#c9452f',2) if 0 else None;L('M731 673L716 700','#8d5a36',3.400);C(715,703,5,'#f3e6cd')
person(774,766,98,'#e0a83a','#6a3a5a','#8a5a2c',SKIN[0],skirt=True,long=True,neck='#3f7a52',arms=[(UP,None),(UPR,None)]);C(800,664,11,'#f7ecd8');C(800,664,11,'none','stroke="#b5542a" stroke-width="3.600"')
duck(682,852,.86);duck(738,858,.8,-1);stand(816,832,.0001) if 0 else None
# stall
G(378,776,1);R(-46,-40,92,40,'#a5703f');R(-46,-40,92,8,'#c9955a');[L(f'M{x} -32V0','#7a4f28',2) for x in(-24,0,24)];R(-44,-98,4,60,'#7a4f28');R(40,-98,4,60,'#7a4f28');[P(f'M{-54+i*18} -96L{-48+i*16} -116H{-32+i*16}L{-36+i*18} -96Q{-45+i*18} -88 {-54+i*18} -96Z',('#c9452f','#fff3dc')[i%2]) for i in range(6)];Z()
pumpkin(350,738,.56);pumpkin(384,738,.48);[C(x,y,4.600,c) for x,y,c in((402,733,'#c9301f'),(411,733,'#d9452b'),(406,726,'#e8b23a'),(415,726,'#c9301f'))]
