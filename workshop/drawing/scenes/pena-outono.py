# from the photo: the whole palace on its wooded height seen from below; red clock tower at the left, golden domes, slim tower and big round tower with the grey dome, small turret and wing at the right, grey rocks, mist in the forest
skyf('fall',306,560);GR='grass';SK=2
fc(208,62,.62);fc(52,66,.5);fc(330,172,.56);fc(612,50,.5);blowing(5,398,500,24,120,1.5);fc(820,86,.62);fc(716,196,.5);birds((200,150,1.4),(236,176,1.1),(180,190,1));vee(752,30,1.15,9);birds((690,130,1.4),(726,150,1.1));blowing(6,790,884,150,240,1.5)
ridge(420,16,'#a9bcc0',2);ridge(462,18,'#93aaa8',5)
Y=('#f2bb2a','#d2971a','#ffd659');RD=('#cf4a3e','#a5352c','#e67566');GY=('#a3adba','#7d8896','#c6ced6');WH='#fdf6e6';DK='#5a4a3a';RK=('#b5b0a8','#8d877e','#d9d5cd')
def cyl(x0,x1,y0,y1,c):
    w=x1-x0;R(x0,y0,w,y1-y0,c[0]);R(x0,y0,w*.24,y1-y0,c[1],'opacity=".75"');R(x0+w*.24,y0,w*.12,y1-y0,c[1],'opacity=".3"');R(x0+w*.76,y0,w*.16,y1-y0,c[2],'opacity=".6"')
def mer(x0,x1,y,n,h,c=WH,cd='#d9cfba',base=8):
    s=(x1-x0)/(2*n-1);R(x0,y,x1-x0,base,c);R(x0,y+base,x1-x0,4,cd);[(R(x0+2*i*s,y-h,s,h+1,c),R(x0+2*i*s,y-h,s*.3,h+1,cd)) for i in range(n)]
def aw(x,y,w,h,g='#4a6a8f'):round_arch(x-w/2,y,w,h,g)
def sq(x,y,w,h):R(x-w/2-4,y-4,w+8,h+8,WH);R(x-w/2,y,w,h,'#4a6a8f');R(x-1.5,y,3,h,WH);R(x-w/2,y+h*.4,w,3,WH)
A('<g transform="translate(-14 66) scale(.505)">')
# pale walls behind the bastion
poly([(48,700),(52,560),(118,540),(118,700)],'#c9c0ac');poly([(48,700),(52,560),(72,554),(72,700)],'#a89d86')
# red wing at the back, white battlements, white spire
R(332,478,150,96,RD[0]);mer(332,482,470,9,11);[aw(x,486,22,28) for x in(362,414,456)];[aw(x,538,22,26) for x in(362,412)];[pin(x,574,60,12) for x in(388,440)]
# red clock tower
R(116,390,40,200,RD[1]);R(140,318,120,190,RD[0]);R(140,318,34,190,RD[1]);R(148,206,98,112,RD[0]);R(148,206,28,112,RD[1])
[R(x,206,9,104,WH) for x in(148,237)];[R(x,322,11,100,WH) for x in(140,249)];mer(126,266,304,8,11);R(176,226,54,54,WH);C(203,253,23,'#fff');C(203,253,23,'none','stroke="#8a7a66" stroke-width="3"');L('M203 253V236M203 253L215 259','#2b2b33',4);aw(203,346,26,46)
mer(168,238,200,5,14);L('M228 196V66','#6b5a4a',4)
for x in(153,245):R(x-16,164,32,78,RD[0]);R(x-16,164,11,78,RD[1]);P(f'M{x-16} 242h32l-10 16h-12Z',RD[1]);R(x-18,160,36,8,WH);P(f'M{x-13} 160L{x} 132L{x+13} 160Z',WH);P(f'M{x-13} 160L{x} 132L{x-3} 160Z','#d9cfba')
P('M298 574V524H340V574Z','#d9d2c2');P('M300 526L318 384L338 526Z',WH);P('M300 526L318 384L314 526Z','#c9c0ac');aw(318,540,24,36,DK)
P('M154 660V486L226 408L298 486V660Z',RD[0]);P('M154 660V486L180 458V660Z',RD[1])
for i in range(6):t=i/5;[R(a-5,b-12,11,17,WH) for a,b in((156+t*66,482-t*72),(296-t*66,482-t*72))]
L('M154 488L226 410L298 488',WH,6);aw(226,494,32,52)
cyl(102,196,556,660,RD);mer(98,200,556,8,11);cyl(78,216,664,880,GY);mer(72,222,656,10,14,GY[2],GY[1],10);[P(f'M{80+i*15} 676h9l-4 16Z',GY[1]) for i in range(10)];[aw(x,y,17,24,'#3f3a3f') for x,y in((108,744),(156,712),(158,776),(108,810))]
# yellow terrace with arcades, chimneys, small block
R(478,452,26,60,Y[0]);R(478,452,8,60,Y[1]);R(504,424,22,86,Y[0]);R(504,424,7,86,Y[1]);[R(x,y,w,7,Y[2]) for x,y,w in((474,448,34),(500,420,30))]
R(470,494,124,90,Y[0]);R(470,494,30,90,Y[1]);mer(468,596,494,9,11,'#e3e0dc','#a9a49c');sq(526,532,18,30)
P('M328 574H560V840H360L328 730Z',Y[0]);P('M328 574H352V800L328 730Z',Y[1]);mer(392,548,580,11,8);[aw(x,602,20,40,'#b98a5a') for x in(404,434,464,494,524)];R(384,650,176,9,Y[2]);R(396,662,146,64,GY[0]);R(396,662,40,64,GY[1],'opacity=".5"')
# grey wing with the tiled front, golden domes over it
R(584,436,22,50,Y[0]);R(584,436,8,50,Y[1]);R(580,434,30,7,Y[2]);R(590,440,164,120,'#a79fae');[C(600+i*13,462+j*13,3.4,'#e8e2ea') for i in range(12) for j in range(7)];R(582,430,180,14,WH);R(582,444,180,4,'#b9b0a2');aw(616,502,24,46);aw(724,484,26,46);P('M648 560V470Q674 440 700 470V560Z',WH);aw(674,482,28,50)
def gd(x,y,w,h):P(f'M{x-w/2} {y}Q{x-w*.54} {y-h} {x} {y-h}Q{x+w*.54} {y-h} {x+w/2} {y}Z','#f7cf4a');P(f'M{x-w/2} {y}Q{x-w*.54} {y-h} {x} {y-h}Q{x-w*.26} {y-h*.8} {x-w*.22} {y}Z',Y[1]);[L(f'M{x+k*w} {y}Q{x+k*w} {y-h*.8} {x} {y-h}','#c98a14',2.4) for k in(-.12,.12,.32)];L(f'M{x} {y-h}v-14','#c98a14',4)
R(684,414,104,22,WH);gd(735,418,120,66);R(700,356,70,14,Y[1]);gd(735,360,76,44)
R(784,372,112,46,'#8f8a92');mer(784,896,368,9,9,'#d9d4d6','#8f8a92');[P(f'M{788+i*13} 400h7v12h-7Z',WH) for i in range(8)];gd(840,364,78,52)
# the big yellow walls below
P('M540 860V620Q600 560 700 560L752 552V440L792 410H920V860Z',Y[0]);P('M752 552V440L792 410H812V560Z',Y[1],'opacity=".55"');P('M540 860V620Q570 590 590 580V860Z',Y[1],'opacity=".55"');P('M828 860V470L836 456H920V860Z',Y[2],'opacity=".5"');R(826,452,98,8,Y[1]);[aw(x,y,20,40) for x,y in((779,482),(810,472),(844,486))];[aw(x,y,13,30,DK) for x,y in((668,596),(842,580))];[R(724+i*13,622,7,9,'#a5701a') for i in range(9)];[aw(x,y,15,18,DK) for x,y in((694,664),(726,668),(566,606))]
# lower terrace in front of the big tower
R(968,620,310,150,Y[0]);R(968,620,310,9,Y[2]);[sq(x,642,18,16) for x in(1000,1080,1164)];[R(1088+i*13,666,7,9,'#a5701a') for i in range(8)];aw(1134,684,36,50);[aw(x,650,16,24,DK) for x in(1240,1266)]
# the big round tower with its dome
P('M998 246Q992 108 1118 104Q1244 108 1240 246Z','#7f8d99');P('M998 246Q992 108 1118 104Q1040 130 1040 246Z','#5f6d7a');P('M1190 246Q1190 150 1118 104Q1244 108 1240 246Z','#96a3ae');[L(f'M{1118+k*122} 246Q{1118+k*122} 150 1118 104','#55626e',3.4) for k in(-.72,-.36,0,.36,.72)];[(C(x,226,14,WH),C(x,226,8,'#4a5560')) for x in(1062,1132,1214)]
R(1100,72,27,36,WH);R(1100,72,9,36,'#c9c0ac');P('M1096 74L1113 48L1131 74Z','#7f8d99');L('M1113 50V6','#6b5a4a',4);C(1113,28,5,Y[0])
cyl(1002,1256,262,640,Y);mer(996,1262,254,15,15,Y[2],Y[1],20);[R(1002+i*17,286,9,9,DK) for i in range(15)];[L(f'M1002 {y}Q1128 {y+12} 1256 {y}','#8a6a1a',5) for y in(368,484,548)]
[sq(x,y,w,h) for y,h in((300,40),(420,42),(498,26)) for x,w in((1020,15),(1134,24),(1234,14))];[aw(x,572,w,42) for x,w in((1016,22),(1134,38),(1238,20))]
# the slim tower beside it
cyl(894,1004,206,830,Y);mer(888,1010,196,9,14,Y[2],Y[1],14);[(C(940,y,11,WH),C(940,y,6.5,'#4a5560')) for y in(236,300,362,432,488,542,596,650,704)]
# right wing: white battlements, small turret with a finial, last round tower
P('M1262 604L1356 590V760H1262Z',Y[0]);mer(1266,1358,588,6,14);R(1474,592,190,170,Y[0]);mer(1474,1660,592,11,13);[(R(x,y,w,80,Y[0]),R(x,y,w*.35,80,Y[1]),R(x-3,y-5,w+6,8,Y[2])) for x,y,w in((1480,530,20),(1504,514,36),(1544,530,28),(1678,530,24))];sq(1634,630,20,40)
P('M1398 530L1404 462H1434L1440 530Z',Y[0]);P('M1398 530L1404 462H1414L1412 530Z',Y[1]);mer(1390,1446,450,5,9);P('M1404 442L1412 410H1424L1432 442Z',GY[0]);E(1418,408,17,7,GY[2]);P('M1410 404L1418 372L1426 404Z',GY[1]);C(1418,372,5,Y[0])
cyl(1356,1476,540,770,Y);mer(1350,1482,532,10,14);[R(1400+i*36,592,9,11,DK) for i in range(2)];[R(1364+i*14,556,7,9,'#a5701a') for i in range(8)];cyl(1652,1798,576,780,Y);mer(1646,1804,568,11,14);[R(1660+i*14,592,7,9,'#a5701a') for i in range(10)];sq(1772,636,28,44);R(1756,628,34,7,DK)
# grey rocks under the walls
for x,y,r in((634,780,66),(700,830,74),(590,850,70),(936,790,80),(1020,740,62),(980,850,76),(1346,790,58),(300,800,50),(420,770,44),(760,860,60),(1240,820,44)):
    rock(x-r*.35,y+r*.9,r*.95,RK[1]);rock(x+r*.45,y+r*.9,r*.85,RK[0]);rock(x+r*.05,y+r*.35,r*.95,RK[0]);rock(x-r*.15,y-r*.25,r*.62,RK[2])
Z()
# forest covering the hill: evergreen, with gold and red crowns between; mist drifting through
EG=('#2f5a42','#3a6a48','#27503c','#487a4f','#33603f')
with evergreen():P('M0 486Q60 500 130 504Q250 484 420 504Q500 490 540 456Q740 448 900 436V760H0Z','#2b4f3a')
def crowns(y,n,r0,r1,j,x0=0,x1=900,lt='#5f8f58'):
    with evergreen():
        for _ in range(n):x,b,r=rnd(x0,x1),y+rnd(-j,j),rnd(r0,r1);C(x,b,r,pick(EG));C(x+r*.25,b-r*.3,r*.55,pick(EG[1:4]));C(x+r*.35,b-r*.45,r*.24,lt)
crowns(466,36,12,20,7,540,900);crowns(500,12,14,22,8,0,50);crowns(520,50,14,24,14,130,900)
def fir(x,y,h,c=('#27503c','#3a6a48')):
    with evergreen():tree(x,y,h*.42,h,*c)
[fir(x,y,h) for x,y,h in((70,566,84),(116,570,70),(706,510,70),(740,520,92),(876,510,104),(560,560,66))]
[ft(x,y,s,h) for x,y,s,h in((190,560,.62,'gold'),(330,566,.6,'orange'),(470,566,.55,'gold'),(640,556,.62,'red'),(820,540,.66,'gold'))]
crowns(574,44,16,28,16);mist(210,556,330,.5);mist(640,570,380,.45)
[ft(x,y,s,h) for x,y,s,h in((40,640,.95,'orange'),(270,648,.85,'red'),(420,640,.8,'gold'),(560,652,.9,'orange'),(700,640,.85,'gold'),(860,640,.9,'red'))];[fir(x,y,h) for x,y,h in((150,664,150),(346,664,130),(626,668,140),(776,664,160))]
crowns(668,34,18,30,14);mist(160,642,260,.5);mist(520,660,420,.42)
# the park in front: path, tree ferns, giant sequoia and cedar branches
GP('M0 700Q200 664 460 690T900 676V900H0Z','#7f8f4a','#5a6f38');GP('M330 900Q360 810 470 770T560 694Q580 690 600 694Q640 740 590 790T600 900Z','#e6d3a8','#cdb482')
def tfern(x,y,s):
    """giant tree fern: dark shaggy trunk and a crown of long fronds"""
    with evergreen():
        G(x,y,s);P('M-9 0Q-6 -50 -8 -96H8Q7 -50 11 0Z','#5a4032');[L(f'M-8 {-8-i*11}l16 -4','#3f2c22',3) for i in range(8)]
        for a,k in((-176,1.02),(-4,1.02),(-160,1.12),(-20,1.12),(-142,1.1),(-38,1.1),(-122,.98),(-58,.98),(-100,.86),(-80,.86),(166,.86),(14,.86)):
            c=pick(('#4f8f45','#3f7a3c','#5f9f4a'));r=math.radians(a);l=104*k;ex,ey=l*math.cos(r),-98+l*math.sin(r)*.5+44*abs(math.cos(r));mx,my=l*.62*math.cos(r),-98+l*.7*math.sin(r)-22;top=[];bot=[]
            for q in range(13):
                u=q/12;px=2*u*(1-u)*mx+u*u*ex;py=(1-u)**2*-98+2*u*(1-u)*my+u*u*ey;dx=2*(1-2*u)*mx+2*u*ex;dy=-2*(1-u)*-98+2*(1-2*u)*my+2*u*ey;m=math.hypot(dx,dy) or 1;w=15*math.sin(math.pi*min(1,.12+u*.88))**.7
                for v,sg in((top,1),(bot,-1)):v.append((px-sg*dy/m*w*.35,py+sg*dx/m*w*.35));v.append((px+dx/m*4-sg*dy/m*w,py+dy/m*4+sg*dx/m*w))
            P('M'+'L'.join(f'{x_:.1f} {y_:.1f}' for x_,y_ in top)+'L'+'L'.join(f'{x_:.1f} {y_:.1f}' for x_,y_ in reversed(bot))+'Z',c);L(f'M0 -98Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}','#a5cf72',1.8)
        L('M-3 -100q-8 -14 2 -18q8 2 4 8','#8fbf62',4);Z()
def sequoia(x,y,h):
    with evergreen():
        P(f'M{x-h*.055} {y}Q{x-h*.03} {y-h*.2} {x-h*.02} {y-h*.5}H{x+h*.02}Q{x+h*.03} {y-h*.2} {x+h*.06} {y}Z','#b05a3a');[L(f'M{x+k*h*.03} {y-3}Q{x+k*h*.02} {y-h*.1} {x+k*h*.015} {y-h*.3}','#7a3a28',3) for k in(-1,0,1)]
        for i in range(8):
            u=i/7;w=h*(.23-.19*u);yy=y-h*(.22+.68*u);P(f'M{x-w} {yy+6}Q{x-w*.5} {yy-h*.07} {x} {yy-h*.16}Q{x+w*.5} {yy-h*.07} {x+w} {yy+6}Q{x+w*.7} {yy+14} {x+w*.5} {yy+4}Q{x+w*.2} {yy+18} {x} {yy+6}Q{x-w*.2} {yy+18} {x-w*.5} {yy+4}Q{x-w*.7} {yy+14} {x-w} {yy+6}Z',('#2f5f4a','#3a7055')[i%2]);L(f'M{x+w*.15:.0f} {yy-4}q{w*.3:.0f} -8 {w*.5:.0f} 2','#6fae7a',3)
sequoia(836,872,330)
tfern(110,868,1.45);tfern(250,812,1.0)
stones(0,300,872,896,8,10,18,('#a8a298','#8d877c','#beb8ac'))
# visitors in raincoats, a gardener with a wheelbarrow, a squirrel
for x,y,w in((470,838,50),(560,872,60)):puddle(x,y,w,'#cfdde0')
litter(0,900,700,892,76,1.5)
person(606,776,96,'#2f6a8f','#3f3a44','#4a3426',SKIN[1],neck='#e8b23a',arms=[(DN,None),(UPR,None)]);umbrella(629,683,.62,'#2f7a7a','#d9efe9',8);person(562,780,92,'#c9452f','#4a3a30','#c98a4a',SKIN[0],skirt=True,neck='#fff6e2',arms=[(HOLD,None),(DNR,None)])
person(420,880,168,'#e8b23a','#3f5f8f','#8a5a2c',SKIN[0],hat='wool',hatc='#c9452f',neck='#2f6a8f',arms=[(UP,None),(DNR,None)]);person(492,888,118,'#c9452f','#2f4a6a','#4a3426',SKIN[1],hat='wool',hatc='#3f7a52',arms=[(DN,None),(UPR,None)])
person(690,872,166,'#5a7a4a','#4a4038','#b9b4ad',SKIN[1],hat='flat',beard='#d8d4cc',arms=[(FWL,None),(HIPR,None)]);barrow(620,884,.9,-1,'leaves')
squirrel(772,888,1.1,-1);shroom(352,884,1.15,'#c9452f',True);shroom(326,892,.8);robin(204,880,1.15)
