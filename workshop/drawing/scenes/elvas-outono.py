# from photo 2: the corner of the Amoreira aqueduct where the road goes through, in twice the coordinates of the photo; three storeys of arches, tile panel with the arms of Elvas, round banded buttress, wall with tall stepped buttresses at the right
skyf('fall',641,620);GR='grass';SK=1;FALL=False
S0,X0,Y0=.6,54,-60
pc(70,66,.6);pc(300,56,.86);pc(420,150,.42);pc(76,250,.5);birds((160,150,1.3),(196,176,1.1),(130,190,1));vee(498,60,1.2,9);blowing(4,20,110,120,200,1.5);pc(560,210,.44);birds((536,120,1.1),(566,146,.9));leaf(420,104,1.6,'#e0a83a',30,'maple')
lowsun(596,64,34);ridge(566,10,'#a9b4a0',3,x1=520);P('M0 590Q200 570 540 596V720H0Z','#99a04a');woods(596,30,9,18,8,0,420)
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
ST1=('#d2a678','#a97f58','#edcba0');SHD=('#a5815f','#74584a','#c49d76')
# what is seen through the arches: green hill with the far end of the aqueduct, golden poplars, a white house, cypresses
P('M300 1010V950Q380 912 520 930L520 1080H300Z','#8fa045');P('M330 948L500 966V990H330Z','#8fa045');P('M345 922Q420 940 500 936V966Q420 962 345 950Z','#cba57c');[P(f'M{x} {y+16}V{y+6}A8 8 0 0 1 {x+16} {y+6}V{y+16}Z','#a9cfe4') for x,y in((362,934),(388,940),(414,944),(440,944),(466,943))];L('M345 922Q420 940 500 936','#8a6a4c',4)
P('M735 1080V1000Q790 970 850 985V1080Z','#8fa045');R(800,968,38,30,'#fffaf0');P('M796 970L819 952L842 970Z','#cf5a3a');cyp(772,1010,120);cyp(826,1000,86);ft(750,1030,.62,'gold');ft(806,1030,.5,'orange')
[ft(x,y,s,h) for x,y,s,h in((380,1000,.7,'gold'),(462,1010,.62,'orange'))]
def ar(x0,x1,yt,s0,s1,b0,b1):
    xm=(x0+x1)/2;w=x1-x0;return f'M{x0} {b0}L{x0} {s0}C{x0} {s0-(s0-yt)*.58:.1f} {xm-w*.29:.1f} {yt} {xm} {yt}C{xm+w*.29:.1f} {yt} {x1} {s1-(s1-yt)*.58:.1f} {x1} {s1}L{x1} {b1}Z'
def hw(outer,holes,c,n,sk=.5,big=1):
    """wall with real holes; courses of small stones"""
    d=outer+''.join(holes);k=len(o);P(d,c[0],'fill-rule="evenodd"');A(f'<clipPath id="hw{k}"><path d="{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#hw{k})">');return k
def spk(x0,y0,x1,y1,n,cs,w=(9,22),h=5,op=.5,sl=0):
    for _ in range(n):x,y=rnd(x0,x1),rnd(y0,y1);q=rnd(*w);P(f'M{x:.0f} {y:.0f}l{q:.0f} {q*sl:.1f}v{h}l{-q:.0f} {-q*sl:.1f}Z',pick(cs),f'opacity="{op}"')
# far left wall
hw('M0 716L142 664V900H0Z',[],ST1,0);spk(0,680,140,890,60,(ST1[1],ST1[2]),sl=-.3);Z();L('M0 712L142 660','#74584a',7);[P(f'M{x} {y+12:.0f}v-6a5 5 0 0 1 10 0v6Z','#7a5c48') for x,y in((q,716-q*.366) for q in range(8,136,17))];poly([(20,900),(44,766),(100,762),(100,900)],SHD[0]);poly([(20,900),(44,766),(62,765),(44,900)],ST1[0])
# ---- front wall with the three storeys and the row of tiny arches on top
A1=ar(364,530,498,574,580,612,632);A2=ar(350,514,656,718,726,762,776);A3=ar(346,498,816,892,898,1010,1010);B1_=ar(727,848,543,612,618,652,663);B2_=ar(727,846,692,748,754,783,794);B3_=ar(745,838,840,900,908,1090,1090)
tiny=[ar(x,x+25,344+(x-333)*.163+1,354+(x-333)*.163,356+(x-333)*.163,358+(x-333)*.163,361+(x-333)*.163) for x in(322+q*39.4 for q in range(15))]
k=hw('M296 350Q298 330 320 326L916 424L964 1096L740 1080L516 1000L290 990Z',[A1,A2,A3,B1_,B2_,B3_]+tiny,('#c79c72','#8a6a52','#e2bd92'),0)
spk(290,330,960,1080,620,('#a5805c','#b58d66','#dcb58a','#8f6f55'),sl=.12)
for x,y,w,h,c in((560,390,90,60,'#e6dccb'),(640,400,60,46,'#e6dccb'),(330,400,40,200,'#7a5c4a'),(850,440,60,640,'#7a5c4a'),(880,640,80,440,'#6a5046'),(420,390,40,60,'#d98a55'),(470,400,30,70,'#d98a55'),(520,900,220,120,'#4f3d38'),(760,430,60,70,'#8a6a52')):P(f'M{x} {y}h{w}l{-w*.12:.0f} {h*.7:.0f}l{-w*.3:.0f} {h*.3:.0f}l{-w*.3:.0f} {-h*.2:.0f}Z',c,'opacity=".38"')
# reveals of the arches
[P(d,'#6d5244') for d in()];Z()
L('M296 350Q298 330 320 326L916 424','#5f4a40',9);L('M322 366L916 446','#7a5c48',4)
for d in(A1,A2,B1_,B2_):L(d[:-1].split('L',1)[0].replace('M','M')+'L'+d[:-1].split('L',1)[1],'#dca877',9);L(d[:-1],'#7f5f49',2.4)
P(ar(312,498,804,886,898,1000,1010)+A3,'#5a443c','fill-rule="evenodd"');P(ar(745,870,830,900,914,1092,1096)+B3_,'#e2b27e','fill-rule="evenodd"');L(ar(312,498,804,886,898,1000,1010)[:-1],'#dca877',6);L(ar(745,870,830,900,914,1092,1096)[:-1],'#8a6549',3)
# ledges below the arches with a little grass
[L(f'M{a} {b}L{c} {d}','#6b5044',7) for a,b,c,d in((352,618,534,637),(340,768,518,781),(722,658,860,668),(722,788,858,799))];[tufts(x,x+40,y,y+3,3,('#7a8a45','#a5953f')) for x,y in((470,630),(400,770),(770,658),(790,790))]
# middle pier with the tile panel and the dark plastered block
P('M560 462L722 480L728 780L530 772Z','#8f6f58');spk(545,640,722,770,60,('#5f4a42','#a5866a','#4f3d38'),sl=.1);P('M545 632L722 640V778L530 772Z','#54413b','opacity=".55"');P('M530 772L742 786L744 1000L514 990Z','#5d4740');spk(520,785,738,990,120,('#7a6052','#463632','#8a6d5a','#6b5247'),sl=.06);L('M530 773L742 787','#c98a5a',6)
P('M614 732L657 734V776L614 772Z','#a59a8c');[L(d,'#6d6258',2) for d in('M614 746L657 748','M614 760L657 762','M636 733V774')]
L('M560 462L590 466L722 484','#d9824a',9)
P('M568 474L716 488L718 634L566 624Z','#57606a')
for f in(-1,1):
    G(641,555,1,f);P('M10 -62Q40 -52 70 -58Q60 -30 62 0Q74 20 60 34Q66 58 44 66Q50 40 46 10Q48 -30 10 -50Z','#e6e0cc');P('M20 -54Q44 -46 66 -52Q56 -30 58 -8Q44 -30 20 -44Z','#3d7a74');L('M62 0Q76 18 60 30Q50 24 58 14M58 36Q66 56 46 62Q40 52 50 48','#e8a832',6);L('M46 -40Q56 -10 50 20','#e8a832',4);Z()
P('M620 -0','none');E(641,560,48,58,'#dd7a2e');E(641,560,48,58,'none','stroke="#f5c25a" stroke-width="5"');E(641,560,36,46,'#f3f0e4')
P('M606 504Q624 484 641 482Q658 484 676 508Q658 500 641 500T606 504Z','#e8a832');C(641,482,8,'#3d7a74')
# the knight with his banner
G(642,562,1);P('M-24 20Q-26 4 -10 2L10 2Q14 -8 20 -10L30 -2L26 4L18 4Q22 14 18 20L16 36H11L10 22L-12 22L-16 36H-21Z','#7a8794');P('M-26 18V4H-6L14 6V20Z','#e8a832','opacity=".9"');R(-6,-16,11,20,'#4a6a8a');C(0,-22,6,'#c9d2d8');P('M-7 -24Q0 -36 7 -24Z','#5d6b78');L('M9 -4V-38','#8a5a32',2.5);P('M9 -38L30 -34L26 -28L30 -20L9 -22Z','#c9452f');L('M-24 38H26','#6a8a4a',5);Z()
[C(x,y,4,'#f5c25a') for x,y in((598,560),(684,560),(612,602),(670,602))]
# ---- the round buttress in rings that get wider towards the foot
poly([(238,432),(206,436),(188,520),(150,660),(128,740),(300,740),(300,420)],'#7f6150')
RG=((244,322,406,462),(228,326,462,536),(210,326,536,572),(192,324,572,632),(172,322,632,702),(142,318,702,804),(112,312,804,840),(88,304,840,960))
for i,(a,b,y0,y1) in enumerate(RG):
    j=(a+b)/2;a1=a-(RG[i+1][0]-a)*-.5 if i<7 else a-10;c=('#b5835c','#c48d62','#a87a58','#b07f5a','#a5765a','#c98f5d','#8f6a50','#d08a4f')[i];k=len(o);d=f'M{a} {y0}Q{j} {y0+20} {b} {y0}L{b+1} {y1}Q{j} {y1+22} {(RG[i+1][0] if i<7 else 78)+5} {y1}Z';P(d,c);A(f'<clipPath id="rg{k}"><path d="{d}"/></clipPath><g clip-path="url(#rg{k})">');spk(a-20,y0,b,y1+18,int((y1-y0)*(b-a)/420),('#8a6450','#dba878','#74564a'),(8,18),4.5,.5);P(f'M{j+30} {y0}H{b+4}V{y1+24}H{j+44}Z','#4f3a34','opacity=".32"');P(f'M{a-30} {y0}H{a+(b-a)*.2:.0f}V{y1+24}H{a-30}Z','#ffe3b5','opacity=".28"');Z()
    L(f'M{a-3} {y0}Q{j} {y0+21} {b+3} {y0}','#5a443c',7,'opacity=".85"');L(f'M{a-3} {y0+7}Q{j} {y0+28} {b+3} {y0+7}','#e2b78a',2.6,'opacity=".7"')
E(283,404,39,11,'#8f6f58');E(212,748,20,10,'none','stroke="#e8c9a0" stroke-width="3"');tufts(256,310,400,406,5,('#7a8a45','#a5953f'))
# ---- the tall wall at the right
def sh(x0,x1,yt,s0,s1,b0,b1,xh,dy,bh):return ar(xh,x1,yt+dy,s0+dy*.2,s1,bh,bh-(bh-b1)*.2)
RA=[(943,981,428,466,458,566,556,966,14,520),(1063,1102,290,318,308,368,356,1200,0,0),(1058,1121,370,426,410,548,528,1100,24,462),(1070,1110,555,598,588,712,700,1200,0,0),(1080,1142,724,790,776,1100,1100,1200,0,0),(1240,1310,75,124,108,204,172,1287,30,158),(1240,1363,162,250,226,398,348,1292,26,362),(1270,1391,386,470,440,604,560,1338,42,576),(1295,1452,608,716,680,1122,1124,1384,32,850)]
holes=[sh(*a) for a in RA if a[7]<a[1]]
tn=[]
for i in range(17):
    t=i/16;t=t**1.18;x=929+t*352;y=428-t*408;w=9+t*13;h=13+t*18;tn.append(ar(x,x+w,y-h*.3,y,y-w*.75,y+h*.55,y+h*.55-w*1.0))
hw('M915 424L1330 -72H1600V1200H962Z',holes,('#d8ac7e','#a97f58','#f0d0a6'),0);spk(920,-60,1600,1190,900,('#c0946a','#e8c096','#ad835e','#efcfa6','#b98a60'),(8,20),4.5,.55,sl=-.35)
P('M915 424L960 1096L1010 1096L950 420Z','#7a5c4a','opacity=".45"')
for x,y,w,h in((1000,430,40,90),(1120,200,60,120),(1180,330,50,70),(1380,40,60,110),(1300,20,50,40)):P(f'M{x} {y}h{w}l{-w*.2:.0f} {h}l{-w*.5:.0f} {-h*.3:.0f}Z','#8a6549','opacity=".22"')
Z()
L('M915 424L1330 -72','#6b5044',10);[P(d,'#7a5743') for d in tn];L('M926 446L1290 26','#a07753',3.4)
[L(d,'#8a6549',5,'opacity=".75"') for d in('M984 552L1056 470L1238 298','M1122 372L1238 268','M1364 178L1470 62L1600 -56','M1030 574L1066 548','M1364 372L1420 316','M1222 520L1268 470')]
for a in RA:
    d=ar(*a[:7]);h=sh(*a) if a[7]<a[1] else '';P(d+h,'#94694b','fill-rule="evenodd"');x0,x1,yt,s0,s1,b0,b1=a[:7];w=x1-x0
    k=len(o);A(f'<clipPath id="rv{k}"><path d="{d+h}" clip-rule="evenodd"/></clipPath><g clip-path="url(#rv{k})">');P(f'M{x0} {s0}L{x0+w*.34:.0f} {s0-6}V{b0+10}H{x0}Z','#d29a68','opacity=".85"');spk(x0,yt,x1,b0,int(w*(b0-yt)/420)+4,('#7a5743','#b98459','#dca877'),(7,15),4,.6);Z()
    L(d[:-1],'#7a5743',3);L(d[:-1].split('L',2)[0]+'L'+d[:-1].split('L',2)[1],'#f3d3a8',5,'opacity=".9"')
P('M1384 1124V706Q1398 716 1418 712L1440 860L1478 1124Z','#8f6448');spk(1388,730,1440,1110,46,('#6d4c3a','#b98459'),(8,16),5,.6)
P('M1536 -70H1600V340L1556 160Z','#a87450');P('M1500 -70H1540L1558 160L1530 140Z','#ebc493');spk(1540,-60,1600,300,16,('#8a5a3e','#c98f62'))
# stepped buttresses: lit side at the left, brown side at the right
def bt(le,ri,lev,n):
    """le, ri: points of the left edge and of the right edge from the top; mid: the corner; lev: heights of the ledges"""
    L_,M_,R_=le;poly(L_+M_[::-1],'#ebc493');poly(M_+R_[::-1],'#a87450');xs=[p[0] for p in M_+R_];k=len(o);A(f'<clipPath id="bt{k}"><path d="M'+'L'.join(f'{a} {b}' for a,b in M_+R_[::-1])+'Z"/></clipPath><g clip-path="url(#bt'+f'{k})">');spk(min(xs),M_[0][1],max(xs),M_[-1][1],n,('#8a5a3e','#c98f62','#7a4f3a','#d9a472'),(9,20),6,.6,sl=.04);Z()
    xs=[p[0] for p in L_+M_];k=len(o);A(f'<clipPath id="bt{k}"><path d="M'+'L'.join(f'{a} {b}' for a,b in L_+M_[::-1])+'Z"/></clipPath><g clip-path="url(#bt'+f'{k})">');spk(min(xs),M_[0][1],max(xs),M_[-1][1],n//2,('#d3a676','#f7dcb5','#c0946a'),(8,18),5,.6,sl=-.3);Z()
    for i in lev:(a,b),(c,d),(e,f)=L_[i],M_[i],R_[i];L(f'M{a-3} {b}L{c} {d}L{e+3} {f}','#5f463a',6);L(f'M{a-3} {b-6}L{c} {d-6}L{e+3} {f-6}','#f3d9b5',4)
bt(([(957,572),(952,672),(950,752),(958,975),(964,1092)],[(985,548),(986,656),(988,738),(994,956),(1002,1102)],[(1028,551),(1040,656),(1046,740),(1064,962),(1078,1100)]),None,(1,2,3),90)
P('M957 572L985 548L1028 551L1000 574Z','#7a5c4a')
bt(([(1106,456),(1112,548),(1116,664),(1130,928),(1146,1112)],[(1140,414),(1148,534),(1158,630),(1190,912),(1224,1130)],[(1200,418),(1226,540),(1240,634),(1292,914),(1346,1124)]),None,(1,2,3),150);P('M1106 456L1140 414L1200 418L1168 452Z','#7a5c4a')
bt(([(1396,200),(1392,350),(1388,506),(1452,862),(1500,1172)],[(1422,168),(1452,318),(1482,458),(1562,836),(1600,1190)],[(1494,186),(1552,340),(1600,480),(1700,850),(1720,1190)]),None,(1,2,3),170)
P('M1396 200L1422 168L1494 186L1470 210Z','#7a5c4a')
[R(x,y,rnd(10,17),9,'#efe6d8','opacity=".75"') for x,y in((1186,880),(1180,850),(1196,960),(1200,1000),(1208,1060),(1150,770),(1530,640),(1520,600),(1540,700),(990,900),(992,870),(996,1000),(1300,960),(1310,1010))]
Z()
KEEP.append((0,0));leaf(812,56,2.1,'#c9452f',40,'maple');leaf(858,96,1.8,'#e8a832',120,'oval');leaf(868,30,1.6,'#8f4a26',200,'oak');leaf(790,18,1.3,'#e8a832',300,'oval')
# ---- ground: wet grass, sandy edge and the road that goes through the arch
GP('M0 652Q160 640 300 632L420 640L560 690L900 744V900H0Z','#a5a84a','#7a8038');P('M420 646Q470 650 520 664Q560 690 540 720Q500 700 440 700Z','#d3a872')
GP('M426 678L470 676Q600 688 900 752V900H470Q560 800 500 730Q460 700 426 690Z','#a39d98','#85807f');P('M522 686L640 690L900 744V772Q700 716 522 696Z','#d9d3c8');P('M426 690Q460 700 500 730Q560 800 470 900H446Q520 810 480 742Q450 706 420 694Z','#d3a872')
for x,y,h in((413,676,44),(498,662,38)):R(x-5,y-h,10,h,'#2b2b33');[P(f'M{x-5} {y-h+q*12+9}L{x+5} {y-h+q*12+2}v6L{x-5} {y-h+q*12+15}Z','#f4b41a') for q in range(3)]
# olive trees with dark olives
def ol(x,y,s):
    olive(x,y,s)
    with evergreen():
        for _ in range(int(26*s)):a=rnd(0,6.28);q=math.sqrt(random.random())*44*s;u,v=x+q*math.cos(a),y-84*s+q*.8*math.sin(a);L(f'M{u:.0f} {v:.0f}l{rnd(-8,8):.0f} {rnd(-7,3):.0f}','#c9d9b5',2.4)
        for _ in range(int(13*s)):a=rnd(0,6.28);q=math.sqrt(random.random())*42*s;E(x+q*math.cos(a),y-82*s+q*.8*math.sin(a),2.6*s,3.5*s,pick(('#2f2538','#4a3550','#5a6a35')))
ol(110,664,1.05);ol(200,676,.98);ol(20,690,1.45);ol(370,694,1.22);ol(300,662,.7)
litter(0,420,700,890,40,1.6);litter(520,900,760,890,16,1.5);tufts(0,430,690,800,22,('#6f8a3a','#b5a552'))
# people of an autumn day: grandmother with an umbrella after the rain, a child in boots at the puddle, a man with a basket of olives
puddle(648,832,86);L('M612 836q12 -6 24 0t24 0','#eaf4f8',3)
person(112,876,164,'#8a3f5a','#4a3a4a','#b9b4ad',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(HOLD,None),(UPR,None)]);umbrella(151,716,1.1,'#d9362b','#f4b41a')
person(228,882,172,'#3f6a4a','#4a3a30','#8d8a86',SKIN[1],neck='#c9452f',hat='flat',beard='#d8d4cc',arms=[(DN,None),(HOLDR,None)]);basket(300,888,1,'olives')
person(560,868,116,'#f4b41a','#2f5f8a','#4a3426',SKIN[1],neck='#c9452f',hat='wool',hatc='#c9452f',arms=[(UP,None),(FW,None)]);R(547,848,11,18,'#c9452f','rx="4"');R(562,848,11,18,'#c9452f','rx="4"')
dog(424,884,.85,'#4a3f3a','#2b2320');person(790,872,150,'#2f6a8f','#5a3f5a','#7a3f22',SKIN[0],neck='#f0ead8',skirt=True,arms=[(HIP,None),(UPR,None)]);pigeon(690,884,1);pigeon(728,874,.9,-1,'#e8ecf0');robin(860,890,1.1,-1)
