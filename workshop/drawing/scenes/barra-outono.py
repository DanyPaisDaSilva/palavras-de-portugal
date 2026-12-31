# from the photo: the sandy boardwalk between short posts with rope leads to the lighthouse (right of centre) and the low houses; empty beach left, strip of sea and breakwater on the horizon; heavy autumn sky
skyf('rainy',1894,320);GR='floor';SK=2;GREEN=.0
S0,X0,Y0=1.3,530,226
def cl(x,y,s,a='#f4f1ea',b='#8d9db0'):pc(x,y,s,a,b)
cl(120,60,1.05);cl(330,104,.8,'#e3e4e4','#8192a6');cl(700,64,1.1);cl(836,150,.7,'#e3e4e4','#8192a6');cl(640,176,.62);cl(60,176,.7,'#e3e4e4','#8192a6');cl(250,214,.6)
mistband(292,34,.5,'#fff0cc')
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
# ---- sea with autumn waves, the breakwater, spray
GP('M0 300H520V470H0Z','#6f9aa8','#3f7f93');R(0,300,420,4,'#e6eef0')
P('M150 306Q190 292 230 294L420 300V318H150Z','#4f5a5a');[rock(x,320,rnd(9,15),pick(('#5d6466','#737a7a','#4a5052'))) for x in range(150,420,15)]
L('M150 296V272','#f7f3ea',7);L('M150 290V283','#c8443a',7);C(150,268,4.500,'#c8443a')
def surf(y,x0,x1,h,seed):
    r=random.Random(seed);d=f'M{x0} {y}';x=x0
    while x<x1:w=r.uniform(26,46);d+=f'q{w*.5:.0f} {-h*r.uniform(.8,1.3):.0f} {w:.0f} 0';x+=w
    P(d+f'V{y+h*.7:.0f}H{x0}Z','#fff');P(f'M{x0} {y+h*.5:.0f}H{x:.0f}V{y+h*1.1:.0f}H{x0}Z','#cfe4e8')
surf(334,-10,190,11,1);surf(362,-10,330,14,2);surf(396,-10,280,16,3)
for x,y,n in((196,300,16),(300,304,12),(110,350,9)):
    r=random.Random(x);[C(x+r.uniform(-24,24)*(.4+t/n),y-t*3.4,r.uniform(4,9)*(1.1-t/n*.6),pick(('#fff','#f3f8fa','#dfeaf0'))) for t in range(n) for _ in range(2)]
[L(f'M{x} {y}q12 -7 24 0t24 0','#e6f3f6',3,'opacity=".8"') for x,y in((40,322),(100,378),(210,348),(30,412))]
# fishing boat coming home
G(56,322,.62);P('M-60 -20Q0 -10 66 -34L50 6Q0 14 -48 6Z','#c8443a');P('M-60 -20Q0 -10 66 -34L62 -26Q0 -2 -56 -12Z','#fffaf0');R(-24,-52,38,34,'#fffaf0');R(-28,-56,46,6,'#2f6a8f');R(-18,-46,11,11,'#41608a');R(0,-46,11,11,'#41608a');L('M20 -24V-84L-24 -56','#5a4a40',3);Z()
# ---- sand
GP('M0 424Q160 404 300 392Q420 352 560 336H900V900H0Z','#efe2c4','#d9c49a');P('M0 424Q160 404 300 392Q420 352 560 336L600 342Q440 370 316 404Q160 424 0 440Z','#b9a67e');P('M0 420Q160 400 300 388Q400 356 520 340L526 345Q420 366 310 396Q160 412 0 428Z','#fffdf6')
# ---- lighthouse and the houses, in the coordinates of the photo
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
with evergreen():
    P('M770 470Q830 458 900 462H1250V488H770Z','#a3a067')
W='#f1ede4'
R(1040,414,72,50,W);R(1040,410,72,6,'#d9d3c6');[(R(x,421,13,10,'#5d6f86'),R(x,438,13,10,'#5d6f86'),R(x-1,431,15,2,'#c9c2b4')) for x in(1046,1064,1082,1097)];R(1050,402,22,9,'#e3d6b8');R(1088,404,12,7,W)
R(884,424,34,42,'#e9dfc4');lh(900,432,.545,lit=True)
R(782,444,92,24,'#a8584a');R(778,440,98,5,'#d9d3c6');R(808,434,40,7,'#8d8478');[R(x,450,9,10,'#3f4a5a') for x in range(788,868,13)];R(782,462,92,6,W)
R(868,440,54,28,'#efe3bd');R(866,436,58,5,'#fff');[R(x,446,8,11,'#5d8a8f') for x in(873,885,897,909)]
R(920,436,36,32,'#d6dde0');[R(x,440,8,24,'#7fa0ab') for x in(923,934,945)];R(918,432,40,5,W)
R(954,426,90,42,'#8a7468');P('M948 426H1046L1040 418H956Z','#c9603f');[L(f'M{956+i*8} 419l-2 7','#9a4028',1.200) for i in range(11)];R(996,430,34,30,'#f7f3ea');[R(x,434,8,20,'#8fa9b8') for x in(1000,1010,1020)];[R(x,432,9,26,'#4a5566') for x in(960,973)];R(954,458,90,5,W)
P('M1106 424L1140 414L1170 424V468H1106Z',W);P('M1102 426L1140 412L1174 426L1170 418L1140 406L1106 418Z','#c9603f');[R(x,436,12,12,'#5d6f86') for x in(1114,1134,1152)]
R(1168,398,40,64,'#e6e3dc');P('M1164 400L1186 380L1230 384V402H1208V398Z','#d5623f');R(1206,400,40,62,'#d9a07a');[(R(1204,y,44,4,'#fff'),R(1209,y-14,14,14,'#4a5566')) for y in(420,440,460)];R(1176,410,10,13,'#8fa0b0')
with evergreen():
    [bush(x,y,r_,'#4f6a3a','#6f8a4a','#93a85c') for x,y,r_ in((1128,472,8),(1150,474,10),(1172,474,12),(1196,476,13),(1220,478,14),(790,472,6),(826,474,6),(944,472,6))]
Z()
# ---- the boardwalk: planks half under the sand, posts and rope on both sides
P('M690 338H716L900 640V900H180Z','#d2b98a');P('M690 338H716L900 640V700Q720 470 690 338Z','#c2a878','opacity=".6"')
random.seed(11)
for t in range(24):
    u=(t/23)**1.7;y=352+u*540;xl=686-u*486;xr=min(900,722+u*330);L(f'M{xl+rnd(10,60)*u:.0f} {y:.0f}L{xr-rnd(6,90)*u:.0f} {y-2:.0f}','#a5865a',1.2+3.4*u,'opacity=".55"')
for x,y,a,b in((470,560,70,9),(620,690,110,13),(420,800,120,14),(700,520,40,6),(610,440,36,5),(760,820,90,12)):E(x,y,a,b,'#efe0ba')
[L(f'M{x} {y}q14 -6 28 0t28 0','#c9b284',2.800,'opacity=".9"') for x,y in((40,480),(150,520),(60,560),(230,470),(30,640),(130,700),(300,520),(380,440),(60,790),(250,620),(180,600),(330,450))]
def post(x,y,h,w):R(x-w/2,y-h,w,h,'#8a7358');R(x-w/2,y-h,w*.34,h,'#65523e');R(x-w/2,y-h,w,h*.07,'#b59a78');E(x+w*.6,y,w*1.1,w*.24,'#000','opacity=".14"');R(x-w*.56,y-h*.8,w*1.120,h*.05,'#efe3c4')
LP=[(664,366,20,5),(646,384,25,6),(622,406,32,7),(590,436,42,9),(546,478,55,12),(484,540,74,16),(396,628,100,21),(262,762,138,29)]
RP=[(724,364,20,5),(740,384,25,6),(760,410,34,7),(788,446,46,10),(824,494,62,13),(876,566,86,18)]
def ropes(ps):
    for (a,b,h,w),(c,d,h2,w2) in zip(ps,ps[1:]):L(f'M{a} {b-h*.78:.0f}Q{(a+c)/2:.0f} {(b-h*.78+d-h2*.78)/2+h2*.3:.0f} {c} {d-h2*.78:.0f}','#6d5a44',max(1.6,w2*.22))
ropes(LP);ropes(RP);L('M262 654Q150 760 -10 840','#6d5a44',6);L('M876 499Q890 530 910 540','#6d5a44',4)
[post(*p) for p in LP+RP]
# dune grass
def dune(x,y,s,n=11):
    with evergreen():[L(f'M{x+rnd(-14,14)*s:.0f} {y}q{rnd(-8,8)*s:.0f} {-26*s:.0f} {rnd(8,34)*s:.0f} {-rnd(38,58)*s:.0f}',pick(('#7f8f4a','#a5a55c','#c9b86a','#5f7a42')),2.600*s+.6) for _ in range(n)]
for x,y,s in((872,440,.7),(846,404,.5),(896,470,.9),(806,372,.45),(890,700,1.300),(866,640,1),(40,470,.7),(96,884,1.200)):dune(x,y,s)
# wooden sand fence at the right
[ (R(x,352+i*3.4,4.6,20+i*2.2,'#9a8468'),R(x,352+i*3.4,1.6,20+i*2.2,'#6d5a44')) for i,x in enumerate(range(790,905,9))]
# ---- people in the wind
person(700,392,36,'#c9452f','#3a3f4a',neck='#f0c14b');person(678,404,38,'#2f6a8f','#3a3f4a',hat='wool')
back(610,470,58,'#8a4a8f','#3a3f4a',arms=[(DN,None),(DNR,None)],bun=True)
person(566,846,208,'#2f6a8f','#4a4038','#c9c4bc',neck='#c9452f',hat='flat',beard='#e0dcd2',arms=[(DN,None),(HOLDR,None)])
person(684,862,196,'#b5452f','#4a3f5a','#d6d2ca',neck='#f0c14b',skirt=True,hat='wool',hatc='#2f7f8a',arms=[(DN,None),(DNR,None)])
person(788,806,132,'#f0b429','#2c5fb8','#6a4a2a',neck='#3f7a52',hat='wool',hatc='#c9452f',arms=[(DN,None),(UPR,None)]);kite(668,222,.95,'#d9362b','#f4b41a');L('M672 270Q790 420 819 678','#5a5a60',1.600)
dog(470,868,.98)
# fisherman with his long rod at the water, walker with a dog, girl with shells
G(196,470,.001);Z();back(228,476,86,'#3f7a52','#4a4a44',arms=[('M-18 -110Q-34 -110 -40 -118',None),('M18 -110Q-10 -96 -36 -108',None)],hat='cap');L('M214 424L96 300','#5a3f2a',3);L('M96 300Q60 340 40 384','#8d949c',1.200);P('M250 478h24l-3 -20h-18Z','#2f6a8f');L('M250 458q12 -18 24 0','#1f4a66',2.4)
person(124,640,120,'#e0963a','#6a4a6a','#8a5a34',neck='#2f7f8a',skirt=True,hat='wool',hatc='#8a4a8f',arms=[(DN,None),(HOLDR,None)]);basket(176,646,.6,'bread')
person(354,520,72,'#4a5a7a','#3a3f4a',neck='#e0a83a',arms=[(DN,None),(FW,None)]);dog(402,524,.4);L('M378 474L396 498','#5a4a40',1.800)
# gulls, shells, driftwood
stand(66,756,1.300);stand(330,692,1.050,-1);stand(262,632,.8);gull(420,250,.9);gull(250,120,1.200,-1);gull(760,232,.85,-1);gull(100,238,.8)
L('M18 806Q50 792 104 810M66 798L82 780','#8a7358',9);L('M18 803Q50 789 104 807','#b59a78',3)
# orange net floats with their rope, gulls by a pool, two walkers under an umbrella
L('M150 868Q190 896 236 862Q250 840 214 830','#e6d9b0',5);[(E(x+3,y+17,20,5,'#000','opacity=".16"'),C(x,y,19,'#e8702a'),P(f'M{x-19} {y}A19 19 0 0 0 {x+19} {y}Q{x} {y+8} {x-19} {y}Z','#b54a1c'),C(x-6,y-7,5,'#fff','opacity=".5"'),R(x-4,y-25,8,7,'#8f3f1c','rx="2"')) for x,y in((164,846),(206,858),(186,812))]
E(446,736,54,11,'#8d8a78');E(446,735,50,9,'#bcd8e6');stand(424,734,1.500);stand(476,712,1.150,-1)
umbrella(706,548,.78,'#2f7f8a','#f3e6cd',4);back(690,612,104,'#d9762f','#3f4a5f',arms=[(DN,None),(UPR,None)],bun=True);back(738,614,108,'#4f5a4a','#3a3630',arms=[(DN,None),(DNR,None)],hat='flat')
for x,y,c in((210,712,'#f7d9c4'),(36,860,'#fff'),(300,846,'#fff'),(340,592,'#f7d9c4'),(90,590,'#fff')):P(f'M{x-13} {y}Q{x-14} {y-20} {x} {y-22}Q{x+14} {y-20} {x+13} {y}Q{x} {y+7} {x-13} {y}Z',c);L(f'M{x} {y}V{y-19}M{x} {y}L{x-8} {y-16}M{x} {y}L{x+8} {y-16}','#c98f6b',1.600)
puddle(330,880,44);birds((510,60,1.2),(560,40,1),(400,40,1.1))
