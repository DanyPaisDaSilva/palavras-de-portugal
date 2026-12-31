# from the photo: raised point at the north end of the beach, the lighthouse at the left with its low white buildings, the beach curving to the right round the calm water, the long breakwater on the horizon
start('blue',1893,540)
_t=open('/home/claude/drawing/autumn.py').read();exec(_t[_t.index('def back('):_t.index('def schist(')])   # a person seen from behind
S0,X0,Y0=1.32,6,-14
pc(400,92,.72);pc(804,70,.66);pc(604,196,.52);pc(366,384,.6);birds((330,176,1.2),(380,152,1),(690,120,1.1),(866,180,1))
def lh(x,y,s,rd='#c8443a',rd2='#a03128',wh='#f7f3ea',wh2='#cfc9bd',lit=False):
    """Farol da Barra as in the photos: x centre, y foot; 345 high at s=1"""
    G(x,y,s);hw=lambda v:33.5+v*9.5/265;v=[0,-20,-43,-67,-92,-115,-141,-163,-188,-211,-239,-263,-278]
    for i in range(12):
        a,b=v[i],v[i+1];d=f'M{-hw(b):.1f} {b}Q0 {b-5} {hw(b):.1f} {b}L{hw(a):.1f} {a+.6}Q0 {a-4.4} {-hw(a):.1f} {a+.6}Z';P(d,wh if i%2 else rd)
        P(f'M{-hw(b):.1f} {b}Q{-hw(b)*.6:.1f} {b-3.4} {-hw(b)*.34:.1f} {b-4.4}L{-hw(a)*.34:.1f} {a-3.8}Q{-hw(a)*.6:.1f} {a-2.8} {-hw(a):.1f} {a+.6}Z',wh2 if i%2 else rd2);P(f'M{hw(b)*.72:.1f} {b-2}L{hw(b):.1f} {b}L{hw(a):.1f} {a+.6}L{hw(a)*.72:.1f} {a-1.4}Z','#fff','opacity=".22"')
    for a,b in((14,-252),(22,-226),(8,-176),(25,-150),(10,-104),(26,-80),(12,-32)):R(a-2,b,4,9,'#4a4a52');R(a-3,b-1.5,6,1.8,'#fff')
    P('M-24 -276L-29 -290V-300H29V-290L24 -276Q0 -281 -24 -276Z','#cbb48a');P('M-24 -276L-29 -290V-300H-10V-279Q-18 -278 -24 -276Z','#a08a62');[P(f'M{-23+i*7.7} -277V-285Q{-20+i*7.7} -291 {-17+i*7.7} -285V-278Z','#6d5c42') for i in range(7)];R(-30.5,-300,61,4,'#e6d5ae');R(-29,-306,58,1.6,rd2);[R(-29+i*6.3,-306,1.4,7,rd2) for i in range(10)]
    R(-15,-311,30,11,rd);R(-15,-311,9,11,rd2);R(-13,-329,26,19,'#ffeaa0' if lit else '#dff0f5');P('M-13 -329H-3L-9 -310H-13Z','#fff','opacity=".6"');[R(-13+i*6.2,-329,1.4,19,'#fff') for i in range(5)];R(-13,-320,26,1.4,'#fff');C(0,-319,4.5,'#ffd55a')
    P('M-16.500 -328Q-13 -341 0 -344Q13 -341 16.500 -328Z',rd);P('M-16.500 -328Q-13 -341 0 -344Q-6 -338 -6 -328Z',rd2);C(0,-346,3,rd);L('M0 -348V-358',rd2,1.8);Z()
# sea and breakwater at the horizon
R(300,500,600,30,'#2f7fb0');R(560,498,340,3,'#cfeaf4');P('M640 512L664 502H900V518H650Z','#4a4f55');[rock(x,518,rnd(7,12),pick(('#5d636a','#737a80','#494f56'))) for x in range(650,905,13)];R(876,476,8,28,'#f7f3ea');R(876,482,8,6,'#c8443a');R(876,494,8,6,'#c8443a');P('M874 476h12l-6 -8Z','#c8443a')
# dunes and far houses
P('M290 512Q420 486 520 496T640 512V560H290Z','#d9c790');[tufts(330,560,500,512,20,('#6f8f4a','#93ad5c'))]
random.seed(3)
for x,w,h in((436,40,26),(480,34,20),(518,30,24),(552,26,16)):cot(x,506,w,h,'#fff')
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
W,WS_='#fbf8f0','#c9ccd0'
# white houses behind
R(214,352,116,30,W);R(214,352,14,30,WS_);[R(x,360,7,9,'#5d6f86') for x in range(232,326,12)];R(232,344,40,10,W);R(290,346,30,8,W);R(236,334,5,12,'#8d949c')
lh(144,368,1.02)
# keeper's buildings round the foot of the tower
R(46,364,84,72,'#dfe0de');R(130,364,36,60,W);R(44,360,124,6,'#fff');R(44,366,124,2.500,'#b9b4a8');[R(x-1,379,8,17,'#cfc9bd') for x in(138,151)];[R(x,380,6,14,'#5d6f86') for x in(139,152)];[R(x,382,9,14,'#5d6f86') for x in(62,84,106)]
R(98,346,15,20,W);R(98,346,5,20,WS_);R(96,343,19,4,'#fff');R(139,348,14,18,W);R(137,345,18,4,'#fff');R(139,348,5,18,WS_)
R(160,370,60,34,'#f3e6a8');R(194,370,26,34,W);R(158,366,64,5,'#fff');R(186,350,12,18,W);R(200,354,8,14,W);[R(x,378,6,12,'#5d6f86') for x in(172,200,210)];R(172,404,38,18,'#cfc9bd')
# long low house with the tiled roof
R(206,388,120,38,W);R(206,388,120,8,'#c9c2b4');P('M204 390L214 374H318L330 392H204Z','#b5583f');[L(f'M{214+i*8} 375l{-2+i*.9:.1f} 15','#8f3f2a',1.300,'opacity=".6"') for i in range(14)];P('M318 374L334 392V424H314V388Z',W);[R(x,400,9,14,'#5d4a44') for x in(248,270,294)];P('M334 384L352 396H330Z','#b5583f');R(332,396,40,18,W)
# flats at the left edge
R(-4,328,50,112,'#f3e4dc');P('M-6 344L16 326L36 344Z','#c9b0a4');P('M-6 344L16 326L36 344H30L16 332L0 344Z','#e8d5ca');R(30,336,18,104,W);[R(0,y,29,18,'#7d6a70') for y in(346,378)];[R(-4,y,36,6,'#fff') for y in(364,396)];[R(34,y,9,12,'#5d6f86') for y in(354,386)];R(-4,412,52,6,'#fff');[R(x,418,14,22,'#3f5f7a') for x in(0,18,34)]
for x,y,s in((62,438,.34),(108,436,.4),(188,429,.3),(226,427,.38),(284,425,.34)):rt(x,y,s)
Z()
# ---- the beach
P('M0 592Q150 580 300 562Q420 548 520 512L640 518H900V900H0Z','#f3e0b0');P('M0 592Q150 580 300 562Q420 548 520 512L640 518L560 546Q420 580 280 592Q140 604 0 620Z','#fbeecb')
P('M0 760Q300 700 520 760T900 860V900H0Z','#e9cf94','opacity=".6"');[L(f'M{x} {y}q14 -6 28 0t28 0','#d9bd82',2.600,'opacity=".8"') for x,y in((40,650),(330,610),(420,640),(60,880),(340,872),(470,840),(210,720),(560,880))]
# water curving round the sand
k=len(o);A(f'<defs>{grad("cv",(0,"#4aa6cc"),(1,"#1f6f9f"))}</defs>');P('M900 520H700Q560 534 566 584Q590 680 900 762Z','#fffdf4');P('M900 524H704Q576 540 584 586Q610 668 900 744Z','#bfe6ee');P('M900 528H712Q598 546 606 588Q634 654 900 722Z','url(#cv)')
random.seed(6);[L(f'M{x:.0f} {y:.0f}q9 -5 18 0t18 0','#d9f1f7',2.600,'opacity=".85"') for x,y in[(rnd(640+abs(y-590)*.9,860),y) for y in range(548,690,9)]]
sail(700,592,.46,'#fff','#c8443a');sail(812,570,.36,'#f4b41a','#2c5fb8');rowboat(850,682,.5,'#1b8a4b');E(752,650,34,6,'#fffaf0');E(752,650,34,3,'#f08a24');back(752,650,56,'#1f3f6f','#1f3f6f',shorts=False,arms=[('M18 -110Q30 -122 34 -140',None),('M-18 -110Q0 -130 26 -142',None)]);R(762,594,16,3,'#3a3f4a');L('M734 656q14 8 34 2','#fff',4)
# striped beach tents and parasols
def tent(x,y,s,c,c2='#fffaf0'):
    G(x,y,s);E(0,0,44,7,'#000','opacity=".16"');P('M-34 0V-62L0 -92L34 -62V0Z',c2);[P(f'M{-34+i*17} 0V{(-62-15*i) if i<=2 else 0}l8.500 -7.500V0Z',c) for i in(0,1)];[P(f'M{34-i*17} 0V{-62-15*i}l-8.500 -7.500V0Z',c) for i in(0,1)];P('M-12 0L0 -70L12 0Z','#5a4a50');P('M-12 0L0 -70L-20 -40L-22 0ZM12 0L0 -70L20 -40L22 0Z',c2);P('M-40 -58L0 -96L40 -58L34 -54L0 -86L-34 -54Z',c);L('M0 -92V-106','#8a6a4a',3);P('M0 -106h16l-5 5 5 5h-16Z',c);Z()
for x,y,s,c in((60,664,.62,'#2c7fd0'),(116,656,.62,'#d9362b'),(172,650,.62,'#1b8a4b'),(228,642,.62,'#f0a01c')):tent(x,y,s,c)
def para(x,y,s,c,c2='#fff',r=8):
    E(x+20*s,y,50*s,7*s,'#000','opacity=".14"');G(x,y,s,1,r);L('M0 0V-104','#8a6a4a',4);P('M-60 -88Q-52 -134 0 -140Q52 -134 60 -88Q45 -98 30 -88Q15 -98 0 -88Q-15 -98 -30 -88Q-45 -98 -60 -88Z',c);P('M-30 -88Q-26 -128 0 -140Q26 -128 30 -88Q15 -98 0 -88Q-15 -98 -30 -88Z',c2);C(0,-142,4,c);Z()
def towel(x,y,w,c,c2='#fff'):P(f'M{x} {y}h{w}l{-w*.16:.0f} {w*.3:.0f}h{-w}Z',c);[P(f'M{x+w*q:.0f} {y}h{w*.12:.0f}l{-w*.16:.0f} {w*.3:.0f}h{-w*.12:.0f}Z',c2) for q in(.18,.5,.8)]
para(360,664,.62,'#e2618a');towel(376,664,54,'#2c7fd0');para(470,632,.5,'#1b8a4b');towel(484,632,44,'#f4b41a')
person(300,668,80,'#f4b41a','#2c7fd0',skirt=True,hat='straw');back(420,612,54,'#d9362b','#2c5fb8',shorts=True);back(536,664,70,'#1b8a4b','#f4b41a',shorts=True,arms=[(UPR,None)]);person(500,676,60,'#e2618a','#fff',skirt=True,arms=[(UP,None),(DNR,None)])
# lady with straw hat and ice cream, boy with the kite, sandcastle, dog
towel(20,800,150,'#d9362b');para(66,812,1.300,'#2c7fd0','#fffaf0',-6);R(112,806,52,34,'#f0a01c','rx="5"');L('M122 808Q138 784 154 808','#c97a10',5);bottle(186,836,.8)
person(250,868,178,'#1b8a8f','#fffaf0','#b9b4ac',skirt=True,hat='straw',arms=[(DN,None),('M18 -110Q34 -100 34 -118',None)]);G(290,730,1);P('M-7 0L0 22L7 0Z','#d9954a');C(0,-4,9,'#f58ac2');C(-3,-13,7,'#fff6df');Z()
person(400,822,116,'#d9362b','#2c5fb8','#6a4a2a',arms=[(UP,None),(UPR,None)]);kite(560,330,1.150,'#d9362b','#f4b41a');L('M374 712Q440 560 556 392','#6a7a8a',1.800);[P(f'M{a-9} {b-5}L{a} {b}L{a-9} {b+5}ZM{a+9} {b-5}L{a} {b}L{a+9} {b+5}Z',c) for a,b,c in((558,402,'#2c7fd0'),(548,424,'#1b8a4b'),(540,446,'#d9362b'))]
kite(704,290,.85,'#2c7fd0','#fff');L('M702 334Q640 500 554 597','#6a7a8a',1.600);kite(828,328,.95,'#1b8a4b','#f4b41a');L('M828 376Q800 500 771 594','#6a7a8a',1.400);gull(404,318,1.150);gull(640,430,.8,-1);gull(470,250,.7,-1);gull(782,420,.75)
def castle(x,y,s):
    G(x,y,s);E(0,0,76,10,'#000','opacity=".14"');c,cd='#e0b86a','#c39748'
    for a,w,h in((-46,34,46),(46,34,46),(0,42,74)):R(a-w/2,-h,w,h,c);R(a-w/2,-h,w*.3,h,cd);[R(a-w/2+i*w/2.5,-h-8,w/5,9,c) for i in range(3)]
    R(-46,-30,92,30,c);round_arch(-9,-26,18,26,'#8a6430');L('M0 -80V-108','#8a6a4a',3);P('M0 -108L22 -100L0 -92Z','#d9362b');C(-50,-20,5,'#fff');C(30,-14,5,'#f58ac2');Z()
castle(600,834,1.050);P('M668 852l6 -30h26l6 30Z','#d9362b');L('M674 822Q687 800 700 822','#a8281f',3);L('M718 850L742 796','#8a6a4a',5);P('M734 800l8 -26 14 6 -4 26Z','#2c7fd0')
person(782,846,104,'#f4b41a','#2c7fd0','#5a3a24',skirt=True,arms=[(HOLD,None),(UPR,None)]);dog(478,874,.8);stand(860,800,1.100,-1);stand(816,880,1.150)
for x,y,c in((330,884,'#f7d9c4'),(40,884,'#fff'),(720,884,'#f0b89a')):P(f'M{x-13} {y}Q{x-14} {y-20} {x} {y-22}Q{x+14} {y-20} {x+13} {y}Q{x} {y+7} {x-13} {y}Z',c);L(f'M{x} {y}V{y-19}M{x} {y}L{x-8} {y-16}M{x} {y}L{x+8} {y-16}','#c98f6b',1.600)
P('M654 868l5 -11 5 11 12 1 -9 8 3 11 -11 -6 -11 6 3 -11 -9 -8Z','#e8862b')
