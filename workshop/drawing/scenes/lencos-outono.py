# a handkerchief of our own design in the manner of the one in the photo (coordinates of its enlargement, 1460 x 1380), pegged up in a sewing room; rainy autumn window, an embroiderer in her shawl by the lamp
skyf('rainy',644,900);GR='table';SK=5;IN=1;FALL=False
r=random.Random(4)
R(0,0,900,900,'#efd9ae');[R(x,0,26,900,'#e8cf9e') for x in range(0,900,52)];[(C(x+13+26*(j%2),40+j*62,4.500,'#c9803f'),L(f'M{x+13+26*(j%2)} {46+j*62}q-7 6 -3 11M{x+13+26*(j%2)} {46+j*62}q7 6 3 11','#8f9a4a',2.4)) for x in range(0,900,104) for j in range(12)]
# window with yellow trees in the rain
A('<clipPath id="wd"><rect x="694" y="52" width="180" height="270"/></clipPath><g clip-path="url(#wd)">')
R(690,50,190,280,'url(#ks)');R(690,50,190,280,'#9fb9c6','opacity=".6"');fc(740,86,.4);fc(836,112,.36);P('M690 230Q740 196 800 214T880 200V330H690Z','#8a9a6a');P('M690 262Q760 236 880 256V330H690Z','#a5984f');cot(742,266,40,28,'#fffaf0','#d5623f');smoke(774,226,64,12,.7);ft(716,300,1.0,'gold');ft(848,312,1.25,'orange');ft(796,318,.55,'red')
for _ in range(26):x,y=r.uniform(692,880),r.uniform(60,310);L(f'M{x:.0f} {y:.0f}l-4 15','#f2f8fb',2.2,'opacity=".85"')
Z()
P('M684 42H884V332H684ZM698 56V318H870V56Z','#fffaf0','fill-rule="evenodd"');P('M684 42H884V332H684Z','none','stroke="#c9a878" stroke-width="3"');R(779,56,10,264,'#fffaf0');R(698,176,172,9,'#fffaf0');R(672,330,224,14,'#fffaf0');R(672,342,224,5,'#c9a878')
P('M664 30H900V46H664Z','#8d5a36');P('M670 44Q668 150 690 236Q706 130 716 44Z','#c9452f');P('M900 44Q900 150 884 236Q862 130 852 44Z','#c9452f');[L(f'M{a} 46Q{a+b} 140 {c_} 216','#9a2f22',3) for a,b,c_ in((684,-2,690),(700,-4,694),(884,2,882),(866,4,876))]
pumpkin(716,332,.62);[C(x,y,11,'#c9301f') for x,y in((752,320),(772,320),(762,304))];L('M762 294v-7','#5a3d2c',3)
# ---- string and pegs
L('M0 34Q330 50 660 30','#a5703a',5)
A('<g transform="translate(4 40) rotate(-1.2) scale(.446)">')
P('M118 20H1392L1460 1372H20Z','#000','opacity=".16" transform="translate(16 20)"')
RED='#b01a24'
def edge(p0,p1,n):
    for i in range(n+1):t=i/n;C(p0[0]+(p1[0]-p0[0])*t,p0[1]+(p1[1]-p0[1])*t,13,RED)
P('M118 14H1382L1446 1366H28Z',RED);edge((118,14),(1382,14),58);edge((28,1366),(1446,1366),64);edge((118,14),(28,1366),62);edge((1382,14),(1446,1366),62)
P('M138 34H1362L1424 1346H52Z','#fbf3df');P('M700 34H740L760 1346H716Z','#e9dcc0','opacity=".6"');P('M100 636H1392L1393 656H98Z','#e9dcc0','opacity=".6"')
def zz(p0,p1,n,a=9):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1];l=math.hypot(dx,dy);nx,ny=-dy/l,dx/l;L('M'+'L'.join(f'{p0[0]+dx*i/n+nx*a*(1 if i%2 else -1):.1f} {p0[1]+dy*i/n+ny*a*(1 if i%2 else -1):.1f}' for i in range(n+1)),RED,6.5)
zz((168,62),(1334,62),92);zz((86,1306),(1390,1306),100);zz((168,62),(86,1306),98);zz((1334,62),(1390,1306),98)
[L(d,RED,5,'stroke-dasharray="12 9"') for d in('M150 44H1350','M68 1330H1408','M150 44L68 1330','M1350 44L1408 1330')]
G1,G2='#2f6a42','#3f8a4a'
def fl5(x,y,s,c,c2,a0=-1.57):
    for i in range(5):a=a0+i*1.257;G(x+s*.62*math.cos(a),y+s*.62*math.sin(a),s/60,1,math.degrees(a));P('M-24 0Q0 -17 26 0Q0 17 -24 0Z',c);L('M-14 -3H14M-10 4H12','#fff',2,'opacity=".35"');Z()
    C(x,y,s*.19,c2)
def lv(x,y,l,a,c):G(x,y,l/60,1,a);P('M-30 0Q0 -20 30 0Q0 20 -30 0Z',c);L('M-20 0H20','#fff',2.4,'opacity=".35"');Z()
ring=lambda cx,cy,rx,ry,a0,a1,n,c,l:[lv(cx+rx*math.cos(q),cy+ry*math.sin(q),l,math.degrees(q)+90+22,c) for q in[a0+(a1-a0)*i/(n-1) for i in range(n)]]
def bird_(x,y,s,rot,f,c,w):
    G(x,y,s,f,rot);P('M-70 -8L-128 -44L-108 -14L-146 -12L-112 6L-136 26L-70 14Z','#fff',f'stroke="{c}" stroke-width="7"');[L(d,w,5) for d in('M-120 -36L-84 -6','M-136 -10L-90 4')]
    P('M-10 -20Q-30 -80 -4 -98Q10 -70 24 -30Z',w);P('M-46 -18Q-76 -66 -56 -90Q-30 -70 -4 -26Z',w);[L(d,'#4a1420' if c!='#1b62b5' else c,5,'stroke-dasharray="9 6"') for d in('M-22 -40Q-26 -70 -10 -84','M-46 -40Q-56 -62 -52 -76')]
    P('M-74 -8Q-40 -30 20 -26Q34 -44 58 -36Q74 -28 72 -12L96 -2L70 4Q56 30 10 34Q-40 34 -74 14Z','#fff',f'stroke="{c}" stroke-width="7"');C(54,-16,6,c);[L(f'M{a} -2q10 10 24 4',w,5) for a in(-24,-6)];Z()
# our own pattern, the same on both sides as on most of these handkerchiefs: a vase, a heart, two birds facing each other, stems that curl and end in flowers
def half():
    for d,c in(('M724 1060Q700 900 560 872Q400 850 372 960Q372 1050 460 1040Q512 1016 486 968Q460 950 440 976',G1),('M560 872Q500 800 420 800Q330 806 300 740',G1),
     ('M726 900Q716 740 590 716Q430 700 330 610Q270 520 330 470Q392 450 396 510Q388 552 350 540',G1),('M590 716Q560 660 590 620Q636 596 650 640Q646 674 616 664',G2),
     ('M728 690Q712 600 620 560',G1),('M720 380Q690 300 590 290Q470 290 440 220',G1),('M590 290Q540 340 560 388Q604 420 632 380Q634 346 600 350',G2),('M560 1060Q600 1130 700 1120',G1),('M560 1060Q500 1110 420 1120Q340 1122 300 1180',G1),('M420 1120Q400 1080 350 1090',G2)):L(d,c,8.5)
    for a in((318,716,80,'#1b62b5','#f0c04a',.2),(440,206,74,'#c91f2f','#f0c04a',.4),(292,1196,76,'#f0bd3f','#1f6a4a',-1.4),(620,556,.1,'#fff','#fff',0),(590,1046,70,'#e0582a','#f0c04a',.5),(330,372,56,'#4a1420','#f0c04a',.9)):a[2]>1 and fl5(*a)
    ring(430,972,86,92,1.2,4.5,11,'#c91f2f',30);ring(352,520,74,78,-2.6,.6,9,'#1b62b5',28)
    for a in((520,846,60,24,'#2f9fb5'),(470,690,60,24,'#e8622a'),(410,772,52,-20,'#c91f2f'),(650,744,56,30,'#1b62b5'),(660,1080,56,-24,'#c91f2f'),(500,1130,56,-10,'#1b62b5'),(520,270,56,10,'#e8622a'),(664,312,50,34,'#2f9fb5'),(250,462,46,70,'#e8622a'),(640,850,52,40,'#4a1420')):lv(*a)
    for x,y,c in((640,470,'#c91f2f'),(624,496,'#c91f2f'),(608,470,'#c91f2f'),(250,890,'#f0bd3f'),(272,914,'#f0bd3f'),(248,936,'#f0bd3f'),(560,960,'#c91f2f'),(584,948,'#c91f2f'),(606,934,'#c91f2f'),(400,350,'#1b62b5'),(424,362,'#1b62b5'),(448,350,'#1b62b5')):C(x,y,7,c)
    bird_(500,520,.98,-6,1,'#1b62b5','#d9362b')
half();A('<g transform="translate(1460 0) scale(-1 1)">');half();Z()
L('M730 1060V560','#2f6a42',9);L('M730 380V300','#2f6a42',9);fl5(730,262,80,'#f0bd3f','#c91f2f',-1.57)
P('M730 566Q604 476 620 410Q640 352 696 368Q722 378 730 404Q738 378 764 368Q820 352 840 410Q856 476 730 566Z','#d9402f');L('M730 540Q636 470 646 416Q660 380 696 392Q718 402 730 432Q742 402 764 392Q800 380 814 416Q824 470 730 540Z','#fff',5,'stroke-dasharray="11 8"');fl5(730,452,40,'#f7e3b0','#1b62b5')
fl5(730,700,74,'#1b62b5','#f0c04a');fl5(730,880,70,'#c91f2f','#f0c04a',.6)
P('M650 1040H810Q826 1110 780 1150Q770 1168 790 1186H670Q690 1168 680 1150Q634 1110 650 1040Z','#1b62b5');R(640,1026,180,22,'#143f7a','rx="8"');P('M730 1138Q690 1108 698 1086Q712 1070 730 1090Q748 1070 762 1086Q770 1108 730 1138Z','#fff');L('M676 1062H784','#fff',5,'stroke-dasharray="9 7"')
def tx(x,y,t,sz,c,rot=0):A(f'<text transform="translate({x} {y}) rotate({rot})" font-family="TeX Gyre Chorus,cursive" font-size="{sz}" fill="{c}" stroke="{c}" stroke-width="2.4" text-anchor="middle" word-spacing="14" letter-spacing="2">{t}</text>')
# an old rhyme from these handkerchiefs, nobody knows who made it up
tx(740,136,'Vai carta feliz voando',78,'#d9402f');tx(1284,690,'nas asas de um passarinho',72,'#1b62b5',-93+180);tx(735,1268,'quando vires o meu amor',78,'#7a1f2c');tx(222,690,'dá-lhe um abraço e um beijinho',64,'#d99a1f',-87)
Z()
for x,y in((70,34),(330,40),(596,34)):R(x-7,y-16,14,44,'#d9a866','rx="3"');R(x-7,y-16,5,44,'#a5703a','rx="2"');R(x-9,y+2,18,4,'#7d848a')
# lamp behind her
L('M866 700V470','#8d5a36',8);P('M826 476L842 398H890L906 476Z','#f7c95a');P('M826 476L842 398H856L848 476Z','#fff','opacity=".4"');L('M826 476H906','#c9803f',5);C(866,470,92,'#ffe9a8','opacity=".28"')
# the embroiderer in a flowered shawl, sitting at the table
X,YB,H_=768,770,390
bust(442,768,206,'#e0a83a','#3a3f4a','#6b3f22',SKIN[0],neck='#c9452f',arms=[('M-20 -104Q-44 -80 -26 -60',None),('M20 -104Q42 -80 22 -60',None)])
[P(f'M{442+a} 650q{b} 16 {b*.7:.0f} 40',  'none','stroke="#6b3f22" stroke-width="9" stroke-linecap="round"') for a,b in((-19,-9),(19,9))];[C(442+a,692,4.500,'#1b62b5') for a in(-26,26)]
bust(X,YB,H_,'#7a2f3f','#3a3f4a','#6b4a30',SKIN[1],bun=True,arms=[('M-20 -104Q-46 -80 -30 -58',None),('M20 -104Q44 -80 14 -62',None)])
G(X,YB+H_*.42,H_/150);P('M-25 -72Q-31 -112 -13 -123Q0 -112 13 -123Q31 -112 25 -72L10 -84L0 -98L-10 -84Z','#2f4a7a');P('M-13 -123Q0 -112 13 -123L10 -116Q0 -106 -10 -116Z','#4a6aa5');[(C(a,b,3,'#e0584a'),C(a,b,1.2,'#f7c95a'),L(f'M{a-5} {b+3}q2 2 3 -1M{a+5} {b+3}q-2 2 -3 -1','#7fb56a',1.3)) for a,b in((-17,-108),(17,-108),(-21,-92),(21,-92),(-13,-94),(13,-94),(-20,-79),(20,-79))];[C(a,-126,1.7,'#e8b21f') for a in(-13,13)];Z()
# table
wood(760,'#b97a48','#8a5230')
# small handkerchief in the hoop she is working on
def hp(x,y,r_):
    C(x+4,y+6,r_+6,'#000','opacity=".16"');C(x,y,r_,'#fbf3df');k=r_/70;L(f'M{x} {y+44*k}V{y-10*k}M{x} {y+20*k}Q{x-34*k} {y+14*k} {x-38*k} {y-14*k}M{x} {y+20*k}Q{x+34*k} {y+14*k} {x+38*k} {y-14*k}','#3f8a4a',4);fl5(x,y-24*k,26*k,'#c91f2f','#f0c04a');fl5(x-38*k,y-22*k,17*k,'#1b62b5','#f0c04a');fl5(x+38*k,y-22*k,17*k,'#f0bd3f','#1f6a4a');P(f'M{x} {y+62*k}l{-13*k} {-14*k}q0 {-11*k} {13*k} {-5*k}q{13*k} {-6*k} {13*k} {5*k}Z','#c91f2f');C(x,y,r_,'none',f'stroke="#c98a4a" stroke-width="9"');C(x,y,r_-5,'none','stroke="#e8b87a" stroke-width="2.4"');R(x-8,y-r_-12,16,14,'#d9a43a','rx="3"')
hp(716,792,72);[C(a,b,15,SKIN[1]) for a,b in((652,752),(790,768))];[L(d,SKIN[1],9) for d in('M654 748q18 4 24 14','M788 764q-16 0 -22 8')];L('M766 772L740 742','#c9d2d8',4);L('M766 772Q830 800 812 846Q800 872 838 884','#c91f2f',2.6)
# threads, scissors, pin cushion, chestnuts and a steaming cup, leaves from the garden
def nov(x,y,c,c2,s=1):G(x,y,s);E(3,8,20,5,'#000','opacity=".2"');R(-14,-46,28,50,c,'rx="4"');[L(f'M-14 {-40+i*8}l28 5',c2,2.4) for i in range(6)];R(-19,-54,38,10,'#d9a866','rx="2"');R(-19,0,38,10,'#a5703a','rx="2"');Z()
for x,y,c,c2 in((36,800,'#c91f2f','#8f1420'),(82,816,'#1b62b5','#124585'),(128,800,'#3f8a4a','#2a6336'),(172,820,'#f0bd3f','#c98a14')):nov(x,y,c,c2)
G(262,846,1.1,1,58);C(-15,34,14,'none','stroke="#c9301f" stroke-width="8"');C(17,34,14,'none','stroke="#c9301f" stroke-width="8"');P('M-10 20L12 -56L4 4L14 22Z','#d5dde2');P('M12 20L-10 -56L-2 4L-12 22Z','#aab8c2');C(1,4,4,'#5a6a74');Z()
P('M388 776L498 770L510 812L380 818Z','#000','opacity=".16"');P('M386 770L496 766L508 806L376 812Z','#fbf3df');P('M386 770L496 766L508 806L376 812Z','none','stroke="#1b62b5" stroke-width="4" stroke-dasharray="7 4"');P('M442 802l-15 -12q0 -10 15 -5q15 -6 15 5Z','#c91f2f');fl5(410,792,9,'#1b62b5','#f0c04a');fl5(476,790,9,'#f0bd3f','#1f6a4a');cat(592,786,1.12,'#8d8a90','#6a6870')
G(352,800,.95);E(3,6,44,12,'#000','opacity=".2"');P('M-40 0Q-44 -32 0 -34Q44 -32 40 0Q0 16 -40 0Z','#8a3f6f');[(L(f'M{a} -24l{b} -24','#c9d2d8',2.6),C(a+b,-49,5.500,c)) for a,b,c in((-24,-8,'#f0bd3f'),(-8,-2,'#1b62b5'),(10,4,'#fff'),(26,10,'#3f8a4a'))];Z()
G(536,850,1.15);E(6,2,44,9,'#000','opacity=".2"');E(0,0,42,9,'#fffaf0');E(0,-1,32,6,'#e2d6c0');P('M-27 -40H27Q25 -6 12 -3H-12Q-25 -6 -27 -40Z','#fffaf0');P('M-27 -40H-15Q-14 -10 -6 -3H-12Q-25 -6 -27 -40Z','#000','opacity=".08"');L('M26 -34Q46 -34 40 -18Q36 -10 22 -12','#fffaf0',6);E(0,-40,27,6,'#e8dcc4');E(0,-40,22,4.4,'#a5622a');[fl5(a,-22,8,'#1b62b5','#f0c04a') for a in(-10,10)];Z();smoke(536,790,74,14,.75)
bw=(118,884);E(bw[0]+4,bw[1],64,9,'#000','opacity=".2"');[nut(bw[0]+a,bw[1]-b,1.15,c) for a,b,c in((-34,40,10),(-12,46,-14),(12,44,20),(34,40,-8),(0,56,4),(-22,54,30),(22,55,-20))];P(f'M{bw[0]-58} {bw[1]-38}H{bw[0]+58}Q{bw[0]+50} {bw[1]} {bw[0]+22} {bw[1]}H{bw[0]-22}Q{bw[0]-50} {bw[1]} {bw[0]-58} {bw[1]-38}Z','#b5622f');P(f'M{bw[0]-58} {bw[1]-38}H{bw[0]-34}Q{bw[0]-30} {bw[1]} {bw[0]-12} {bw[1]}H{bw[0]-22}Q{bw[0]-50} {bw[1]} {bw[0]-58} {bw[1]-38}Z','#000','opacity=".16"');[C(bw[0]-44+i*12.6,bw[1]-26,3.6,'#f7dca4') for i in range(8)]
for x,y,k,c,a,kd in((330,872,1.6,'#d9822b',20,'maple'),(420,866,1.8,'#c9452f',140,'maple'),(232,792,1.3,'#e0a83a',70,'oak'),(620,874,1.6,'#e0a83a',200,'maple'),(30,868,1.5,'#b5452f',40,'oval'),(700,888,1.2,'#d9822b',300,'oak')):leaf(x,y,k,c,a,kd)
cat(866,898,.0001) if 0 else None;burr(850,860,1.35);nut(886,882,1.35,-20);nut(806,888,1.2,24) 
