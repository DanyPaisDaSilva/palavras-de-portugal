# from the photo: the headland with the lighthouse seen along the cliff path; sea with big autumn waves at the left, pale stacks, tan cliffs, rust-red plants, wooden fence
skyf('fall',321,460);GR='sea';SK=3
R(0,0,900,440,'#2f74bd','opacity=".30"')
for k,(r,c) in enumerate(((236,'#e2574a'),(224,'#f0933a'),(212,'#f4cf4a'),(200,'#5fb060'),(188,'#4fa3e0'),(176,'#8a6ad0'))):L(f'M{196-r} 432A{r} {r*1.04:.0f} 0 0 1 {196+r} 432',c,12.6,'opacity=".62"')
for x,y,s in((92,64,.8),(296,52,.62),(470,100,.62),(824,84,.62),(676,52,.5),(196,300,.6)):fc(x,y,s)
for x,y,w in((20,150,120),(380,176,90),(700,130,90),(120,128,70)):[R(x+i*14,y+i*9,w-i*26,6,'#fff','rx="3" opacity=".7"') for i in range(3)]
gull(210,206,1.05);gull(70,300,.85,-1);gull(330,250,.8,-1);birds((420,250,1),(452,270,.8),(330,130,1.1))
sea(424,900,'#4f9cc4','#154f78',14,'#e4f7fb');R(0,420,430,6,'#8aa6bd','opacity=".9"');R(300,412,140,12,'#8fa6b4','rx="5"')
for y,k in((446,.5),(470,.65),(500,.85),(540,1.05),(590,1.3),(650,1.6),(720,1.9),(800,2.2),(872,2.5)):L(f'M{-(y*7)%43-40} {y}'+''.join(f'q{12*k:.0f} {-14*k:.0f} {24*k:.0f} 0t{24*k:.0f} 0' for _ in range(int(9/k)+3)),'#eef8fb',3.3*k**.7,'opacity=".8"')
G(92,430,.5);P('M-70 -18H80L64 8H-58Z','#a5382f');R(-56,-46,24,28,'#fff');[R(-26+i*17,-34,15,16,c) for i,c in enumerate(('#d9822b','#3f6f8f','#c9b04a','#3f7a52','#8a4a8f'))];Z()
def cl(d,x0,x1,y0,y1,n,ck,seed=1):
    P(d,ck[0]);k=len(o);r=random.Random(seed);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(n):x,y=r.uniform(x0,x1),r.uniform(y0,y1);w=r.uniform(20,56);P(f'M{x:.0f} {y:.0f}l{w*.3:.0f} {-w*.8:.0f}l{w*.35:.0f} {w*.3:.0f}l{w*.05:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.4:.0f}Z',r.choice(ck[1:]),'opacity=".85"')
    Z()
GYR=('#b9b6b0','#918e8a','#d6d3cc','#a5a29c');TAN=('#c99b72','#a5714d','#e6c8a2','#b5835c','#d9b088')
# pale stacks in the water, then the tan cliff under the headland
cl('M128 560L150 480L176 446L204 462L222 520L244 566Z',120,250,440,570,16,GYR,2);cl('M214 556L236 494L286 462L350 440L420 430V570Z',210,420,440,570,26,GYR,3)
KEEP.append((0,len(o)));kk=len(o)
cl('M168 716L196 664L214 676L236 610L262 566L300 520L330 470L420 440L900 420V760H400L300 742L232 726Z',160,900,430,760,190,TAN,4)
# surf at the foot
for x,y,n in((132,566,12),(214,572,12),(172,722,16),(236,742,16),(300,752,12),(120,716,6)):[C(x+rnd(-40,40),y+rnd(-9,12),rnd(5,14),pick(('#fff','#e6f3f6','#d5ecef'))) for _ in range(n)]
# headland: olive and rust-red plants, a thin winding path
i='hd';A(f'<defs>{grad(i,(0,"#8f9a45"),(.5,"#9a7f3a"),(1,"#a85a34"))}</defs>');HD='M318 478Q318 400 346 352Q362 324 400 318H900V560Q760 540 640 566Q540 590 470 560Q426 546 392 552Q356 548 350 522Q320 506 318 478Z';P(HD,f'url(#{i})')
k=len(o);A(f'<clipPath id="hc"><path d="{HD}"/></clipPath><g clip-path="url(#hc)">')
RU=('#b5502f','#c9703a','#8f8f3c','#a5a04a','#8a3f2a','#d99a4a','#7f8a3f')
for _ in range(210):x,y=rnd(310,900),rnd(352,580);E(x,y,rnd(8,24),rnd(3,7),pick(RU),'opacity=".8"')
L('M470 388Q500 430 560 440T640 500T700 560','#e3c79a',7);L('M900 470Q800 466 740 500T640 500','#e3c79a',8);Z()
person(812,478,62,'#2f6a8f','#3a3f4f','#4a3426',SKIN[1],neck='#e8b23a',arms=[(UPR,None),(DN,None)]);person(850,478,60,'#c9452f','#4a3a30','#8a5a2c',neck='#fff6e2',hat='wool')
[(R(x,428,5,26,'#8f5f35'),) for x in range(772,900,26)];L('M772 434H900M772 444H900','#b07a45',3.4)
# ---- lighthouse and houses in the measures of the photo
CR=('#f3e3b4','#d3bd88','#fdf4d6');TN=('#c2ae8c','#97835f','#dccaa8');BR='#b5512f';RED=('#d8392f','#a5241f','#f0685a');WH='#fffdf6';WS='#d9dde0'
A('<g transform="translate(346 48) scale(.36)">')
P('M50 770L60 720L200 660V770Z',CR[1]);P('M60 716L190 664H210V690L70 740Z',CR[0]);R(150,632,34,60,WH)
P('M312 588L392 532L492 588Z',TN[0]);P('M312 588L392 532L380 588Z',TN[1]);P('M792 590L888 534L1022 590Z',TN[0]);P('M792 590L888 534L870 590Z',TN[1])
R(192,592,836,110,BR);[R(192,y,836,3,'#8f3a22','opacity=".5"') for y in(640,656,672)];R(186,582,374,44,CR[0]);R(186,582,374,8,TN[2]);R(186,620,374,6,CR[1]);R(800,588,226,40,CR[0]);R(800,622,226,6,CR[1])
[R(x,624,w,70,TN[2]) for x,w in((192,18),(232,24),(334,36),(536,22),(880,16),(1006,20))]
R(556,588,246,110,TN[0]);R(550,582,258,16,TN[2]);R(550,598,258,6,TN[1]);bricks(560,610,236,80,18,TN[1],.5)
def wi(x,y,w,h,arch_=0):
    if arch_:P(f'M{x-w/2-9} {y+h}V{y+w*.35}Q{x} {y-w*.42} {x+w/2+9} {y+w*.35}V{y+h}Z',WH);P(f'M{x-w/2} {y+h}V{y+w*.4}Q{x} {y-w*.22} {x+w/2} {y+w*.4}V{y+h}Z','#4a2f28')
    else:R(x-w/2-7,y-7,w+14,h+14,WH);R(x-w/2,y,w,h,'#4a6a8f');R(x-2,y,4,h,WH)
wi(297,648,22,38);wi(427,640,48,50,1);wi(510,648,24,38);wi(604,648,18,36);wi(680,642,48,50,1);wi(754,648,18,36);wi(838,646,24,40);wi(930,640,40,50,1);wi(972,648,16,38)
# tower with corner stones, cornice, red lantern
R(512,360,46,226,CR[1]);R(556,360,178,226,CR[0]);R(716,360,18,226,CR[2]);[(R(546,366+i*14.6,(32,20)[i%2],13,TN[0]),R(734-(30,18)[i%2],366+i*14.6,(30,18)[i%2],13,TN[0])) for i in range(15)]
R(624,390,32,54,TN[2]);R(630,396,20,42,'#3f4a55');R(626,548,30,38,'#8f2f22');R(622,542,38,7,TN[2]);R(526,404,14,34,'#6d5f48')
P('M496 344H744L732 368H508Z',TN[0]);R(492,330,256,18,TN[2]);R(492,346,256,5,TN[1]);R(510,292,220,40,TN[0]);R(510,292,46,40,TN[1]);R(506,288,228,10,TN[2])
R(558,206,116,86,RED[0]);R(558,206,30,86,RED[1]);R(650,206,16,86,RED[2]);R(602,262,18,30,RED[1]);R(546,232,140,7,'#2f3338');[R(546+j*13.4,208,4,30,'#2f3338') for j in range(11)];R(544,206,144,5,'#2f3338')
R(560,164,110,44,'#e9f3f5');[L(f'M{560+j*22} 206L{582+j*22} 166M{582+j*22} 206L{560+j*22} 166','#a9bcc4',3) for j in range(5)];C(615,186,15,'#ffe28a');C(615,186,26,'#ffe28a','opacity=".35"');R(550,154,128,12,RED[1])
P('M550 156Q556 112 604 100V84H622V100Q672 112 678 156Z',RED[0]);P('M550 156Q556 112 604 100Q582 124 580 156Z',RED[1]);C(613,80,12,RED[0]);L('M613 70V38M600 46H626','#4a5058',5)
# white houses at the right with two chimneys
P('M1028 588L1146 548V700H1028Z',WS);P('M1040 578L1180 516H1560L1600 594H1146V550Z',TN[0]);P('M1040 578L1180 516L1146 594Z',TN[1]);R(1146,590,540,120,WH);[wi(x,628,28,46) for x in(1230,1430,1520)];[(R(x,632,12,46,'#8f3a22')) for x in(1062,1088,1112)]
for x in(1323,1592):P(f'M{x-18} 588V486Q{x} 458 {x+18} 486V588Z',WH);P(f'M{x-18} 588V486Q{x} 458 {x-6} 476V588Z',WS)
P('M232 694H1150V812L540 830L500 742L160 746Z',WH);R(232,690,918,9,'#e6e2d6');[R(rnd(540,1130),rnd(712,790),rnd(10,20),4,WS) for _ in range(26)]
P('M160 746L298 738V866L236 868L166 792Z',WS);R(296,746,208,120,WH);R(280,732,222,16,TN[0]);R(280,744,222,5,TN[1]);R(368,790,28,70,'#8f4a2a');R(396,790,22,70,'#5f7a6a');R(440,786,38,26,TN[1])
P('M1150 836V716L1290 652L1380 640L1540 664L1606 700V836Z',WH);P('M1150 716L1290 652V664L1158 728Z',TN[0]);P('M1150 836V730L1236 700V836Z',WS);[R(x,732,34,14,'#7a3a28') for x in(1286,1342,1470,1524)];[R(x,742,9,18,'#7a3a28') for x in(1164,1184,1204)]

Z()
# our side of the inlet: rust-red cover, sandy path with the wooden fence
GP('M196 900Q230 820 320 780Q420 736 520 716Q640 690 700 640Q780 596 900 590V900Z','#b0602f','#8f5a34')
k=len(o);A('<clipPath id="fg"><path d="M196 900Q230 820 320 780Q420 736 520 716Q640 690 700 640Q780 596 900 590V900Z"/></clipPath><g clip-path="url(#fg)">')
for _ in range(330):
    y=rnd(600,900);x=rnd(196,900);s=.5+(y-600)/300;E(x,y,rnd(8,17)*s,rnd(3,6)*s,pick(RU),'opacity=".9"')
Z()
GP('M330 900Q420 800 560 756Q680 716 730 660Q770 622 900 612V636Q800 646 770 690Q760 740 660 800Q600 840 590 900Z','#efd4a4','#d3a972')
[L(f'M{x:.0f} {y:.0f}q{w*.5:.0f} -3 {w:.0f} 0','#b98f5c',2.4,'opacity=".7"') for x,y,w in((480,850,30),(560,790,26),(620,770,24),(700,720,20),(760,670,16),(430,880,34),(540,880,30))]
def chorao(x,y,s):
    """the thick pointed leaves of the cliff plant, red in autumn"""
    for dx,dy in((-22,0),(20,2),(-4,-7),(-36,6),(36,7),(4,8)):
        c=pick((('#a5382f','#d0604a'),('#8f3a2a','#c9553a'),('#7f8a3a','#b5b04f'),('#a5452f','#e08a5a')))
        for a in(-165,-15,-140,-40,-115,-65,-90):
            r_=math.radians(a+rnd(-7,7));l=rnd(15,20)*s;ex,ey=x+dx*s+l*math.cos(r_),y+dy*s+l*math.sin(r_)*.9;nx,ny=-math.sin(r_)*3.6*s,math.cos(r_)*3.6*s
            P(f'M{x+dx*s-nx*.6:.1f} {y+dy*s-ny*.6:.1f}Q{(x+dx*s+ex)/2-nx:.1f} {(y+dy*s+ey)/2-ny:.1f} {ex:.1f} {ey:.1f}Q{(x+dx*s+ex)/2+nx:.1f} {(y+dy*s+ey)/2+ny:.1f} {x+dx*s+nx*.6:.1f} {y+dy*s+ny*.6:.1f}Z',c[0]);L(f'M{x+dx*s:.1f} {y+dy*s:.1f}L{ex:.1f} {ey:.1f}',c[1],1.8*s)
[chorao(x,y,s) for x,y,s in((250,880,1.1),(310,842,.9),(400,800,.8),(480,770,.7),(660,880,1.1),(720,830,1),(800,760,.85),(860,700,.75),(850,880,1.15),(780,888,1),(250,846,.7))]
[rock(x,y,r,c) for x,y,r,c in((690,770,20,'#d9b088'),(716,778,13,'#c99b72'),(610,890,18,'#d9b088'),(372,840,14,'#c99b72'),(840,820,22,'#d9b088'))]
# fence of round posts along the edge, as in the photo
PS=((292,900,112),(372,838,92),(452,794,76),(530,762,62),(602,734,50),(664,698,41),(712,660,34),(760,630,28),(822,616,25),(884,610,23))
for q in(.86,.48):
    for (x0,y0,h0),(x1,y1,h1) in zip(PS,PS[1:]):L(f'M{x0} {y0-h0*q:.0f}L{x1} {y1-h1*q:.0f}','#8f5f35',h0*.1);L(f'M{x0} {y0-h0*q-h0*.02:.0f}L{x1} {y1-h1*q-h1*.02:.0f}','#c9935a',h0*.05)
for x,y,h in PS:R(x-h*.08,y-h,h*.16,h,'#b07a45');R(x-h*.08,y-h,h*.055,h,'#7d5230');E(x,y-h,h*.08,h*.03,'#e0b57c')
# walkers with coats, hats and scarves flying in the wind
def fly(x,y,s,c,f=1):G(x,y,s,f);P('M0 0Q16 -14 32 -6T66 -12L68 2Q50 8 34 6T2 12Z',c);L('M54 -10l2 14M60 -11l2 13','#fff',2,'opacity=".6"');Z()
person(462,884,166,'#2f6a8f','#4a4038','#3a2a20',SKIN[1],neck='#e8b23a',beard='#3a2a20',arms=[(DN,None),(UPR,None)]);fly(474,752,.95,'#e8b23a')
person(546,888,156,'#c9452f','#3f4a6a','#8a5a2c',SKIN[0],neck='#fff6e2',hat='wool',hatc='#3f7a52',arms=[(HOLD,None),(DNR,None)]);fly(558,764,.9,'#fff6e2')
person(706,762,92,'#e0a83a','#3f5f8f','#c98a4a',SKIN[0],neck='#c9452f',arms=[(DN,None),(UPR,None)]);person(746,752,72,'#8a4a8f','#2d3340','#4a3426',SKIN[1],hat='wool',hatc='#e8b23a',arms=[(UP,None),(DNR,None)])
person(858,664,50,'#3f7a52','#4a3a30',neck='#e8b23a');person(836,666,50,'#a5452f','#2d3340')
stand(372,746,.9,-1);dog(800,880,.95)
# spray on the rocks below and gulls over the waves
for x,y,n,j in((60,760,16,40),(110,850,14,46)):rock(x,y+16,30,'#6d6a68');rock(x+30,y+20,20,'#8a8682');[C(x+rnd(-j,j),y+rnd(-26,20),rnd(5,13),pick(('#fff','#e6f3f6','#d5ecef'))) for _ in range(n)]
gull(96,650,1.15);gull(60,540,.8,-1)
KEEP.append((kk,len(o)))
