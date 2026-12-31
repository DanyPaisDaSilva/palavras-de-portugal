# from the photo: Alfama from Santa Luzia at a pink autumn evening; dome of the Panteão top left, yellow palace, Santo Estêvão with one bell tower at the right, the Tejo behind; lights go on, chimneys smoke
skyf('falldusk',331,300);GR='floor';SK=2
R(0,0,900,240,'#ff9a8a','opacity=".22"')
for x,y,w,h,c in((300,66,150,14,'#ffd9b0'),(520,96,240,18,'#ffb59a'),(250,128,180,14,'#ff9f8f'),(700,52,150,14,'#ffd9b0'),(780,140,190,16,'#ff8f9a'),(420,170,220,12,'#ffc4a0'),(200,40,120,12,'#ffd0a8')):[R(x-w*k/2+q*22,y+q*h*.75,w*k,h*.8,c,'rx="7" opacity=".75"') for q,k in((0,1),(1,.7),(-1,.55))]
for x,y,s in((250,84,.56),(620,60,.6),(840,96,.5),(470,150,.44)):pc(x,y,s,'#ffe3cf','#f29a9a')
vee(360,24,1.1,9,'#5a3f63');gull(452,52,1.15);birds((676,158,1.8),(726,180,1.6),(694,206,1.3),(330,176,1),c='#5a3f63');gull(560,190,.75,-1);C(760,72,0,'#fff')
# river with the evening light, far shore, ships
i='tj';A(f'<defs>{grad(i,(0,"#f2a9a0"),(.5,"#c98fb0"),(1,"#7f86b8"))}</defs>');R(0,232,900,260,f'url(#{i})');R(300,224,600,11,'#6f74a8');[C(x,232,1.8,'#ffe9a8') for x in range(330,900,23)];ripples(244,372,34,'#ffe0cf',x0=380)
G(520,282,.44);P('M-90 -10H100L84 20H-76Z','#fffaf0');P('M-76 20H84L88 10H-82Z','#e8812b');R(-50,-34,110,24,'#fffaf0');[C(-60+i*16,2,4,'#ffd76a') for i in range(10)];R(0,-62,18,28,'#e8812b');Z();sail(600,322,.34,'#fff0dc','#5a3a3a');sail(452,264,.22,'#fff0dc','#5a3a3a')
LT_='#ffd98a';NG='#4a5078'
def hh(x,y,w,h,wall,roof='#b5402f',n=3,rows=2,lit=.45,side=None,bal=(),dk='#8a2f26',wc='#fffaf0'):
    """house with a tiled hipped roof; x left, y foot; bal: rows with balconies"""
    R(x,y-h,w,h,wall);R(x,y-h,w*.1,h,'#3a2a4a','opacity=".14"');rh=min(w*.24,30);P(f'M{x-5} {y-h+1}L{x+w*.13} {y-h-rh}H{x+w*.87}L{x+w+5} {y-h+1}Z',roof);P(f'M{x-5} {y-h+1}L{x+w*.13} {y-h-rh}H{x+w*.24}L{x+w*.1} {y-h+1}Z',dk);[L(f'M{x+w*k:.0f} {y-h-1}L{x+w*.13+w*.74*k:.0f} {y-h-rh+2}',dk,1.5,'opacity=".6"') for k in(.2,.3,.4,.5,.6,.7,.8,.9)];R(x-6,y-h-1,w+12,4,'#fff1e0')
    sw=w/n;ww=min(15,sw*.46);sh=h/rows
    for j in range(rows):
        for i in range(n):
            a=x+sw*(i+.5)-ww/2;b=y-h+sh*j+sh*.26;v=min(25,sh*.55);R(a-2.5,b-2.5,ww+5,v+5,wc);R(a,b,ww,v,LT_ if random.random()<lit else NG);R(a+ww/2-1,b,2,v,wc);R(a,b+v*.42,ww,1.8,wc)
            if j in bal:R(a-6,b+v-9,ww+12,2,'#2f3138');[R(a-5+q*4,b+v-8,1.4,9,'#2f3138') for q in range(int((ww+12)/4))];R(a-7,b+v+1,ww+14,3,'#d9cfc0')
def chim(x,y,h=20,sm=0,seed=1):
    R(x-6,y-h,12,h,'#f3e3d3');R(x-6,y-h,4,h,'#c9a99a');R(x-8,y-h-3,16,5,'#b5402f')
    if sm:smoke(x,y-h-10,sm,13,.6,'#fff1ea',seed)
# hill with the Panteão
P('M0 250Q90 222 180 232T330 262Q420 300 520 340V560H0Z','#8a6a5a');S=('#f0d3c4','#cfa398','#ffeadd')
R(18,226,118,40,S[0]);R(18,226,30,40,S[1]);R(14,222,126,6,S[2]);[pin(x,223,14,5) for x in range(20,140,17)]
R(42,146,74,78,S[0]);R(42,146,22,78,S[1]);R(38,142,82,7,S[2]);R(38,216,82,7,S[2]);[round_arch(x,160,17,44,'#7a5a68') for x in(48,71,94)]
P('M42 143Q38 88 79 80Q120 88 116 143Z','#e9b5a8');P('M42 143Q38 88 79 80Q56 98 58 143Z','#c98a88');[L(f'M{79+k*37} 143Q{79+k*37} 94 79 80','#b57f80',2) for k in(-.6,-.2,.2,.6)];R(68,52,22,30,S[0]);R(68,52,8,30,S[1]);[R(x,56,4,20,'#7a5a68') for x in(74,82)];R(64,50,30,5,S[2]);P('M68 50Q70 36 79 32Q88 36 90 50Z','#d98f88');cross(79,34,.62,'#6d4a52')
hh(-14,300,50,46,'#e9d9c4',n=2);hh(6,276,40,34,'#d9c4a0',n=2,rows=1)
# yellow palace beside it
hh(144,286,46,58,'#e0a52a',n=2,rows=2);hh(186,284,96,66,'#f0b22e','#7a2a30',n=5,rows=2,dk='#5a1f28');hh(278,284,44,60,'#e8ab2a','#7a2a30',n=2,rows=2,dk='#5a1f28');chim(200,206,14,60,3);R(322,232,38,48,'#c9907a');bricks(322,232,38,48,8,'#a5705f')
# houses tumbling down
WA=['#fff3e6','#f7e3c4','#ffd9b8','#fbe9dc','#f3d0b0','#e9dcd6','#ffe9d0']
random.seed(12)
def rows_(y0,y1,dy,x0,x1f,w0,w1):
    y=y0
    while y<=y1:
        x=x0-rnd(0,26)
        while x<x1f(y):w=rnd(w0,w1);hh(x,y+rnd(-5,5),w,rnd(34,48),pick(WA),pick(('#b5402f','#c24d36','#a5382f')),n=max(2,int(w/22)),rows=2,lit=.42);x+=w+rnd(-2,5)
        y+=dy
rows_(318,376,29,0,lambda y:330+(y-318)*3.2,42,62)
hh(318,322,70,52,'#f3ddba',n=3);hh(88,318,44,64,'#fffaf2',n=2,rows=2)
rows_(404,470,33,0,lambda y:610,48,72)
R(0,470,900,290,'#8f5f58');rows_(506,610,34,0,lambda y:190,50,74)
# pink house, blue house, the big grey-green one with its balconies
hh(258,404,88,74,'#f08f96',n=4,rows=2,bal=(1,));P('M258 330V404H244V338Z','#c96a74')
hh(196,548,104,150,'#8fb8ea',n=3,rows=4,bal=(0,1,2,3),lit=.4);P('M196 398V548H168V420L182 392Z','#5f86c4')
hh(322,560,258,156,'#c9cdb4',n=8,rows=4,bal=(1,2),lit=.4);[P(f'M{x} {y}q{w*.4} -8 {w} 2t-6 22t{-w*.8} 4Z','#c98f6a','opacity=".5"') for x,y,w in((330,520,46),(450,532,60),(536,470,36))];chim(410,378,22,70,5)
# Santo Estêvão: white front with stone pillars, round window in the gable, red roof behind, one bell tower at the right
ST_=('#d9c0b0','#b5958a','#f3e2d6');WH='#fff6ee'
G(-80,-30,.52)
R(1356,690,520,284,WH);P('M1452 694L1602 552L1770 676V694Z','#c0392b');P('M1452 694L1602 552L1560 640L1500 694Z','#8f2a24');R(1356,634,110,60,ST_[0]);R(1350,628,122,10,ST_[2])
P('M1472 694L1620 600L1780 694Z',WH);L('M1466 692L1620 600L1786 692',ST_[0],11);C(1620,652,20,ST_[0]);C(1620,652,14,'#5a4a5a');L('M1606 652h28M1620 638v28',ST_[2],3);R(1608,566,26,40,ST_[0]);cross(1621,568,1.3,'#6d4a52')
R(1352,688,520,16,ST_[2]);R(1352,704,520,6,ST_[1]);[(R(x,708,w,266,ST_[0]),R(x,708,w*.3,266,ST_[1],'opacity=".7"')) for x,w in((1356,16),(1466,30),(1562,28),(1652,28),(1746,30),(1850,22))]
def wn(x,y,w,h,lit=0):R(x-w/2-7,y-7,w+14,h+14,ST_[2]);R(x-w/2,y,w,h,LT_ if lit else NG);R(x-2,y,4,h,'#fff');[R(x-w/2,y+h*k,w,3,'#fff') for k in(.33,.66)]
wn(1527,756,26,48);wn(1714,756,26,48);wn(1527,828,26,30,1);wn(1714,828,26,30,1);wn(1814,768,24,38);wn(1814,848,24,38,1);wn(1416,776,24,40,1);round_arch(1604,740,34,62,LT_);L('M1621 742v58M1606 770h30','#fff',3);wn(1621,828,28,30)
[(P(f'M{x-w/2-10} 974V{906}Q{x} {880-w*.2} {x+w/2+10} 906V974Z',ST_[2]),R(x-w/2,912,w,62,'#4a2a2a')) for x,w in((1527,34),(1621,44),(1714,34))]
R(1746,536,112,156,ST_[0]);R(1746,536,34,156,ST_[1]);R(1738,528,128,12,ST_[2]);R(1738,640,128,10,ST_[2]);R(1776,556,56,84,ST_[2]);round_arch(1788,564,32,66,'#4a3a4a');C(1804,604,9,'#e5a823')
P('M1750 530Q1754 508 1772 500Q1768 452 1802 446Q1836 452 1832 500Q1850 508 1854 530Z',WH);P('M1750 530Q1754 508 1772 500Q1768 452 1802 446Q1784 466 1786 530Z','#d9bfb5');C(1804,490,11,ST_[0]);C(1804,490,7,'#5a4a5a');P('M1792 448L1802 412L1812 448Z',ST_[2]);cross(1802,416,1.1,'#6d4a52')
Z()
# houses below the church, a dark tree in gold, yellow and pink houses at the right
hh(572,548,70,54,'#fff3e6',n=2,rows=1);hh(640,560,66,66,'#f7c98a',n=3,rows=2);hh(704,556,60,70,'#fffaf2',n=2,rows=2);hh(762,566,66,92,'#f4bf3a',n=2,rows=3,bal=(1,));hh(826,570,66,100,'#f3a0a0',n=2,rows=3,bal=(0,2));chim(690,470,18,64,8)
random.seed(31);[hh(x,y,w,h,c,n=n,rows=2,lit=.5) for x,y,w,h,c,n in((690,622,74,50,'#fff3e6',3),(760,628,66,48,'#ffd9b8',3),(822,624,90,50,'#fbe9dc',4),(676,664,60,46,'#f7e3c4',2),(732,672,70,48,'#fffaf2',3),(800,676,58,46,'#f3d0b0',2),(852,672,70,48,'#fff3e6',3),(690,716,80,50,'#ffe9d0',3),(764,722,70,52,'#e9dcd6',3),(832,720,80,50,'#f7c98a',3))]
# nearer roofs: tiles row by row
def tiles(d,x0,x1,y0,y1,c=('#c4553a','#a5402c','#dd7a55'),h=15,sl=0,seed=1):
    r=random.Random(seed);k=len(o);P(d,c[1]);A(f'<clipPath id="t{k}"><path d="{d}"/></clipPath><g clip-path="url(#t{k})">');y=y0
    while y<y1:
        x=x0-(h*.6 if int((y-y0)/h)%2 else 0)
        while x<x1:yy=y+(x-x0)*sl;R(x,yy,h*1.05,h*1.5,r.choice((c[0],c[0],c[0],c[2],'#b54a34')),f'rx="{h*.45:.1f}"');x+=h*1.2
        y+=h
    Z();KEEP.append((k,len(o)))
hh(150,690,150,120,'#fff6ea',n=3,rows=2,lit=.6);hh(300,676,120,104,'#ffd9b8',n=3,rows=2,lit=.5);hh(560,690,130,110,'#f7e3c4',n=3,rows=2,lit=.5,bal=(0,));hh(420,694,140,112,'#e9dcd6',n=3,rows=2,lit=.6,bal=(1,))
random.seed(5);[hh(x,776,w,60,c,n=n,rows=2,lit=.6) for x,w,c,n in((222,84,'#ffe9d0',3),(306,78,'#f3a98f',3),(384,90,'#fffaf2',3))]
tiles('M-10 560L150 640L236 742L-10 742Z',-10,250,560,760,h=17);L('M-10 560L150 640L236 742','#f3d9c4',9);R(-10,740,250,14,'#fff1e0');R(-10,752,236,150,'#f0c05a')
chim(70,604,44,150,2);cat(150,660,.72,'#4a4a55','#2f2f38')
# yellow house under that roof: a grandmother at the window with a shawl, plants, chestnuts drying
def bigwin(x,y,w,h,who):
    R(x-9,y-9,w+18,h+18,'#fff6ea');R(x,y,w,h,'#ffe2a0');who();R(x-9,y+h,w+18,10,'#e9d3bb');P(f'M{x-9} {y-9}h-26v{h+18}h26Z','#2f6a5a');P(f'M{x+w+9} {y-9}h26v{h+18}h-26Z','#2f6a5a');[L(f'M{a} {y+j*9}h18','#1f4a40',2.4) for j in range(int(h/9)) for a in(x-31,x+w+13)]
bigwin(74,776,84,84,lambda:bust(116,860,104,'#6a4a7a','#2d3340','#d0ccc6',SKIN[0],neck='#c9452f',bun=True,arms=[('M-18 -108Q-34 -100 -30 -66',None),('M18 -108Q34 -100 30 -66',None)]))
[(P(f'M{x-11} 846h22l-4 18h-14Z','#c5684a'),bush(x,838,13,'#8f3a2a','#c9553a','#e88a5a')) for x in(66,166)]
# lane with steps, neighbours chatting, lamp lit
GP('M226 900V772H470V900Z','#c9a99a','#a5857a');[(R(226,798+j*22,260,5,'#e9d3c4'),R(226,803+j*22,260,4,'#8f6f68')) for j in range(5)]
# persimmon tree: no leaves left, full of orange fruit
bare(330,896,1.35,'#5a4438',16);KEEP.append((len(o)-1,len(o)))
for x,y in((284,756),(302,730),(322,768),(340,718),(362,744),(384,728),(312,700),(352,778),(376,760),(296,786)):C(x,y,10,'#e8622a');C(x-3,y-3,3,'#ffb07a');P(f'M{x-6} {y-8}l6 -3l6 3l-6 3Z','#6b5a2a')
person(262,892,112,'#3f5a4a','#4a3a30','#b9b4ad',SKIN[1],hat='flat',neck='#c9452f',arms=[(HOLD,None),(DNR,None)]);basket(300,896,.72,'apples')
# corner of the viewpoint at the right: parapet, tile panel of the Terreiro do Paço, lady and gentleman in coats looking out
R(470,712,430,188,'#fff1e4');R(470,712,430,60,'#ffd9c4','opacity=".5"');R(462,700,438,16,'#e9d0be');R(462,714,438,5,'#c9a598')
def paco():
    B,B2,B3='#1f4fbf','#5d8fe0','#a9c6f2';R(500,768,250,104,'#eef4ff');[pc(x,y,.24,'#c9dcf7','#a9c6f2') for x,y in((560,784),(680,780))]
    R(520,806,34,34,B2);P('M516 808L537 786L558 808Z',B);R(529,776,16,12,B2);P('M527 778L537 766L547 778Z',B);[R(x,814,7,10,'#fff') for x in(525,542)];R(554,814,172,26,B3);R(550,810,180,5,B);[round_arch(558+i*13,822,8,18,B) for i in range(13)];R(716,800,22,40,B2);P('M712 802L727 784L742 802Z',B)
    R(500,840,250,9,'#c9dcf7');[C(x,842,2.4,B) for x in(570,590,622,650,690)];[L(f'M500 {852+j*7}'+'q8 -5 16 0t16 0'*8,B2,2) for j in range(3)];P('M590 862h46l-8 9h-30Z',B);P('M612 860v-22l16 18Z',B2)
panel(500,768,250,104,paco)
railing(470,900,702,48,'#2f3a44')
back(800,716,128,'#7a3f4f','#2d3340','#d0ccc6',arms=[(HIP,None),(DNR,None)],bun=True);back(850,716,136,'#3f4f6a','#2d3340','#3a2a22',arms=[(DN,None),(DNR,None)],hat='flat')
R(770,700,130,16,'#e9d0be');R(770,714,130,5,'#c9a598');R(770,718,130,182,'#fff1e4')
R(470,882,430,18,'#cdb5a5');[R(474+i*31,884+(i%2)*7,26,5,'#e6d3c4','rx="2"') for i in range(14)];R(470,880,430,4,'#a5857a');lamp(778,896,1.0);bush(846,852,30,'#a5382f','#c9553a','#e8885a');P('M822 858h48l-7 38h-34Z','#c5684a');R(818,852,56,10,'#d9805f','rx="3"');cat(700,702,.62);pigeon(620,694,.95);pigeon(660,692,.85,-1,'#e8ecf0')
litter(350,470,846,894,8,1.4);litter(500,740,886,896,4,1.2)
