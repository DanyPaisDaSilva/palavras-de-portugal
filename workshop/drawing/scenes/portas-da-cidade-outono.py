# from the photo: the three arches seen from the front, dark basalt pillars with thin white stripes, white plaster, the big arch with its carved top and crown, the side arches with two horns and a finial; behind them white houses, an orange roof, flags and round trees; the church tower at the right edge. Autumn: a shower, umbrellas, shining wet paving
skyf('rainy',511,560);GR='floor';SK=3;FALL=False
B=('#4b423d','#574c45','#403733','#655950');D='#2f2825';M='#5f534b';H='#85776b';W='#f8f5ee';WS='#dcd8d4'
def gc(x,y,s,a='#f2f4f5',b='#9fb0bd'):pc(x,y,s,a,b)
for x,y,s in((120,54,.95),(330,40,.6),(560,64,.5),(690,52,.92),(250,150,.62),(640,150,.55)):gc(x,y,s)
for x,y,s in((40,150,.5),(470,30,.5)):gc(x,y,s,'#c9d5dd','#8ea2b1')
A('<g transform="translate(0 96) scale(.858)">')
# ---- behind the arches: houses of the town
for x,y,s in((560,290,.5),(800,320,.6),(200,300,.5),(860,390,.4)):gc(x,y,s,'#eef1f2','#a9b8c3')
R(120,350,95,230,'#e9e6df');P('M120 340L215 362V372L120 352Z','#4a4644');[win(x,y,16,34,'#fff','#5a7288') for x in(132,164,194) for y in(384,)]
P('M262 350L276 319H470L484 350Z','#cf6236');[L(f'M{x} 348L{x+6} 321','#a84a28',2.4) for x in range(272,476,13)];R(212,346,272,232,'#f4f3ef');R(212,346,272,11,'#4a4f55');R(212,372,272,5,'#4a4f55');R(212,357,9,220,'#4a4f55');R(430,357,10,220,'#4a4f55')
[ (R(x-4,384,30,50,'#5a5f66'),win(x,388,22,42,'#fff','#7f9bb0')) for x in(256,392)];R(212,500,272,78,'#57504c');[(R(x-3,506,30,72,'#2f2b2a'),R(x,512,24,62,'#8fb2bd'),R(x,512,24,16,'#e9a94a')) for x in(256,300,400,446)]
R(518,312,82,60,'#efeee9');R(518,310,82,5,'#7a756f');P('M484 384L560 336H700V580H484Z','#f1ede4');L('M484 384L560 336H700','#4a4644',5);R(576,350,34,46,'#5a5f66');win(580,354,26,40,'#fff','#8fb9c9')
R(700,372,120,208,'#e6e2d9');P('M700 372H812L826 398V404H700Z','#4a4644');win(764,412,24,40,'#fff','#7f9bb0')
R(452,398,292,7,'#3f4a48');R(452,376,292,4,'#5f8f88');[R(x,378,2.6,22,'#5f8f88') for x in range(454,744,9)];[C(x,389,3.4,'none','stroke="#5f8f88" stroke-width="1.6"') for x in range(463,742,18)]
R(484,498,338,82,'#57504c');[(R(x-3,506,32,74,'#2f2b2a'),R(x,512,26,60,c)) for x,c in((492,'#8fb2bd'),(540,'#c9b48a'),(590,'#8fb2bd'),(700,'#e9a94a'),(740,'#8fb2bd'),(780,'#8fb2bd'))]
L('M457 350V292','#d9d9d9',4);P('M459 318q14 4 14 14t10 14v18q-12 -4 -14 -14t-10 -8Z','#22418f');P('M459 318q8 3 10 8v16l-10 -6Z','#d9442b')
L('M725 374V296','#d9d9d9',4);P('M723 308q-12 8 -20 6v26q10 2 20 -8Z','#f5f3ee');C(715,322,5,'#e8622a')
# the street that climbs at the right, with its lamps and tables
P('M826 430L850 426V512H826Z','#e9e0cf');P('M850 440L900 416V520H850Z','#e6d6b8');P('M846 440L872 420L904 412V420L850 446Z','#b5553a');[win(x,y,9,18,'#fff','#6d7f8f') for x,y in((858,452),(876,446),(858,484),(876,480))]
P('M760 512H900V580H730Z','#cfc7bb');[L(f'M{x0} 514L{x1} 578','#8d8780',2) for x0,x1 in((790,770),(826,826),(860,884))];P('M806 506L832 494L858 506Z','#c9452f');L('M832 506v22','#5a4a40',3);[E(x,530,9,3,'#8d5a36') for x in(812,850)]
# round trees, green with the first yellow
def crown(x,y,r,seed):
    q=random.Random(seed);P(f'M{x-9} 580Q{x-4} 540 {x-8} {y+r*.4}H{x+8}Q{x+5} 540 {x+11} 580Z','#5a463a')
    for i in range(46):a=q.uniform(0,6.283);d=math.sqrt(q.random());C(x+r*.95*d*math.cos(a),y+r*.82*d*math.sin(a),r*.2,q.choice(('#3f6a34','#4a7238','#355c30')))
    for i in range(210):
        a=q.uniform(0,6.283);d=math.sqrt(q.random());u,v=x+r*1.1*d*math.cos(a),y+r*.95*d*math.sin(a);w=q.uniform(5,8);b=q.uniform(-60,60);E(u,v,w,w*.5,q.choice(('#5f8a3f','#7a9a42','#4f7a3a','#94ab4a','#6f9040','#c9b043') if v>y-r*.2 else ('#7a9a42','#94ab4a','#aeb850','#d6b844','#cf9a3a')),f'transform="rotate({b:.0f} {u:.0f} {v:.0f})"')
for x,y,r,s in((210,452,74,1),(412,446,70,2),(545,452,74,3),(735,442,72,4),(804,470,44,5)):crown(x,y,r,s)
[pot(x,580,.5,('#d9762f','#e8b23a')) for x in(846,)];R(378,454,5,124,'#8d9298');R(374,444,13,14,'#dfe6e8','rx="3"');L('M784 580V476M796 580V470','#8d9298',3.4);C(784,474,5,'#fff');C(796,468,5,'#fff')
# red and blue letter boxes, a car
R(160,540,15,38,'#2f7fc4','rx="4"');R(176,540,15,38,'#d9362b','rx="4"');L('M145 580V524','#8d9298',3);C(145,519,7,'#d9362b');R(140,517,10,4,'#fff')
G(248,580,1);P('M-52 -4V-18Q-46 -26 -30 -28L-14 -40H24L42 -26Q52 -22 52 -8V-4Z','#3f5a78');P('M-24 -28L-10 -37H4V-27ZM8 -37H22L34 -27H8Z','#bcd3de');[(C(x,-5,9,'#23262b'),C(x,-5,4,'#b9bfc5')) for x in(-32,32)];Z()
# ---- paving: dark cobbles, then long pale stripes, wet and shining
i='pv';A(f'<defs>{grad(i,(0,"#8b9097"),(.4,"#6d7178"),(1,"#595c64"))}</defs>');R(-4,578,1060,370,f'url(#{i})')
P('M0 588H1049V596H0Z','#a7adb4')
y=606;k=1
while y<940:R(-4,y,1060,5.5*k,'#e3e0d8');y+=15*k;k*=1.115
for a,b,c in((436,604,470),(586,602,606)):P(f'M{a} {b+14}L{a+18} {b}H{a+36}L{a+20} {b+14}Z','#e3e0d8')
[E(x,y,w,w*.1,'#fff','opacity=".28"') for x,y,w in((220,650,60),(500,640,90),(790,650,70),(120,730,80),(560,800,120),(900,760,90),(300,880,120),(760,900,120))]
# mirror of the arches in the wet stones
[P(f'M{a} 640H{b}L{b+8} 760Q{(a+b)/2} 772 {a-8} 760Z','#2f2825','opacity=".3"') for a,b in((8,138),(288,384),(630,714),(904,985))];[R(a,646,b-a,90,'#fff','opacity=".22" rx="8"') for a,b in((170,280),(410,600),(740,880))]
# ---- the church tower at the right
R(984,-120,76,720,W);R(984,-120,22,720,WS);R(975,-120,11,190,B[1]);C(1038,-12,26,D);C(1038,-12,21,'#f6f1e4');L('M1038 -12V-27M1038 -12L1049 -6','#2f2825',3.6);[C(1038+16*math.cos(a*1.047),-12+16*math.sin(a*1.047),1.6,D) for a in range(6)];E(995,-8,7,18,D);E(995,-8,4.6,14,'#f6f1e4');schist(1006,-120,8,176,B,16,'#75685d',31);R(970,-74,90,12,B[0]);R(970,-62,90,5,M);R(970,-76,90,3,H)
R(972,72,90,64,B[0]);schist(980,78,80,58,B,15,'#75685d',8);R(966,62,94,12,B[0]);R(966,60,94,4,H);R(972,40,90,6,M);[R(x,45,6,18,M) for x in range(976,1056,12)];R(966,134,94,12,B[2]);R(966,132,94,4,H);round_arch(1024,86,26,48,'#3f6f5a');schist(1004,146,24,460,B,20,'#75685d',9)
# ---- the gate itself
def ring(x0,x1,sy,top,i0,i1,itop,n=17,soff=0):
    """dark arch: outer half ellipse x0..x1 with its top at top, opening i0..i1 with its top at itop"""
    cx=(x0+x1)/2;rx=(x1-x0)/2;ry=sy-top;c2=(i0+i1)/2;r2=(i1-i0)/2;q2=sy-itop
    P(f'M{x0} {sy}A{rx} {ry} 0 0 1 {x1} {sy}H{i1}A{r2} {q2} 0 0 0 {i0} {sy}Z',B[2])
    m=.45;a0,a1=x0+(i0-x0)*m,x1+(i1-x1)*m;t2=top+(itop-top)*m;c3=(a0+a1)/2;r3=(a1-a0)/2;q3=sy-t2;P(f'M{x0} {sy}A{rx} {ry} 0 0 1 {x1} {sy}H{a1}A{r3} {q3} 0 0 0 {a0} {sy}Z',M)
    for j in range(1,n):t=math.pi*j/n;L(f'M{cx-rx*math.cos(t):.1f} {sy-ry*math.sin(t):.1f}L{c3-r3*math.cos(t):.1f} {sy-q3*math.sin(t):.1f}',H,1.8);L(f'M{c3-r3*math.cos(t):.1f} {sy-q3*math.sin(t):.1f}L{c2-r2*math.cos(t):.1f} {sy-q2*math.sin(t):.1f}',D,1.8)
def stone(x,y,w,h,row=22,seed=1):schist(x,y,w,h,B,row,'#75685d',seed)
# white faces
P('M98 352V285L178 198Q180 214 196 212Q208 208 214 190H226Q230 208 242 210Q250 208 252 192L322 278V352H312A107 112 0 0 0 98 352Z',W)
P('M345 345V190H640V345H636A144 145 0 0 0 348 345Z',W);P('M664 326V262L737 157Q741 178 756 178Q768 172 772 158H784Q790 176 804 178Q818 176 822 154L908 246V326H920A124 121 0 0 0 672 326Z',W)
R(38,300,46,292,W);R(938,248,50,352,W)
ring(98,315,352,240,142,304,272);ring(348,636,345,200,378,622,236,21);ring(672,920,328,205,690,884,240,19)
# slanted edges with their horns
for d in('M94 292L178 200','M320 280L252 193','M660 268L738 158','M912 246L821 153'):L(d,D,11);L(d,M,6)
for d in('M178 200Q180 217 196 214Q210 208 216 190M252 193Q250 214 240 212Q228 206 226 190','M738 158Q742 181 757 181Q771 174 774 156M821 153Q818 180 803 181Q788 175 784 156'):L(d,D,7);L(d,M,3)
def fin(x,y,s=1):
    """stepped stone finial; x centre, y foot"""
    G(x,y,s);R(-17,-10,34,10,B[1]);R(-13,-18,26,8,M);R(-10,-25,20,7,B[1]);R(-13,-29,26,5,H);P('M-6 -29Q-14 -40 -5 -47L-4 -54Q0 -62 4 -54L5 -47Q14 -40 6 -29Z',M);P('M-6 -29Q-14 -40 -5 -47L-4 -54Q-2 -58 0 -58Q-6 -44 -1 -29Z',D,'opacity=".5"');Z()
fin(220,192,.74);fin(778,160,.72);fin(95,288,.7);fin(917,244,.76)
for x,y in((209,228),(783,193)):P(f'M{x-14} {y}H{x+14}L{x+10} {y+9}L{x+6} {y+22}H{x-6}L{x-10} {y+9}Z',B[0]);R(x-14,y,28,4,H)
# pilasters between the arches, their little bands
stone(82,296,18,58,18,2);stone(322,196,22,150,20,3);stone(638,180,27,150,20,4);stone(908,250,32,70,18,5);R(318,277,30,7,D);R(634,256,36,8,D);R(318,277,30,3,H);R(634,256,36,3,H)
# the four pillars, with thin white stripes, caps and plinths
for x,w,y,py,s,st in((76,66,360,592,6,(86,)),(296,84,358,592,7,(309,337)),(622,68,348,586,8,(640,667)),(884,78,338,572,9,(926,))):
    stone(x,y,w,py-y,21,s);R(x,y,w*.14,py-y,'#000','opacity=".18"');R(x+w*.86,y,w*.14,py-y,'#fff','opacity=".08"');[R(a,y+22,8.5,py-y-22,W) for a in st];stone(x-8,py,w+16,48,24,s+9);R(x-8,py,w+16,5,H);R(x-4,y-1,w+8,17,B[0]);R(x-10,y-14,w+20,9,M);R(x-10,y-15,w+20,3,H);R(x-13,y-6,w+26,8,B[2])
stone(0,302,38,292,22,21);stone(0,592,72,48,24,22);R(0,292,84,10,B[2]);R(0,290,84,4,H);stone(986,248,42,346,22,25);R(932,240,102,10,B[2]);R(932,238,102,4,H);stone(962,592,72,46,24,26)
# the great cornice, scrolls, carved coat of arms and the crown
R(330,184,320,10,B[2]);poly([(313,180),(664,166),(664,180),(654,190),(324,196)],B[0]);poly([(313,176),(664,162),(664,169),(313,184)],H);P('M476 190H500L496 210H480Z',B[1])
fin(347,176,.86);fin(637,160,.96)
P('M396 168V148Q402 142 412 140L432 122Q428 106 446 106Q444 90 458 84L470 74H506L518 84Q530 92 528 108Q548 104 550 122L570 134L580 138V166Z',B[0]);P('M396 148Q414 142 432 122L436 128Q420 146 396 156ZM580 138Q562 134 548 118L546 126Q560 142 580 147Z',H)
def scroll(x,y,r,f):C(x,y,r,B[0]);L(f'M{x-f*r*.9} {y+r*.5}A{r*.92} {r*.92} 0 1 {1 if f>0 else 0} {x+f*r*.7} {y+r*.55}Q{x+f*r*.1} {y+r*.8} {x-f*r*.25} {y+r*.1}Q{x-f*r*.1} {y-r*.35} {x+f*r*.25} {y-r*.1}',H,3)
scroll(376,156,18,1);scroll(597,147,17,-1);P('M388 160Q400 170 412 158V172H388ZM584 152Q572 162 566 150V168H584Z',B[1])
[L(d,H,3) for d in('M448 104q-10 -14 2 -18t8 12','M526 102q12 -12 2 -20t-10 10','M420 160q0 -22 18 -20t4 16','M552 156q0 -22 -18 -20t-4 16')];[P(f'M{x} {y}q{f*16} -16 {f*30} -4q{f*-8} 16 {f*-30} 4Z',M) for x,y,f in((420,160,1),(556,152,-1),(438,132,1),(540,126,-1))]
R(459,84,58,80,M);R(464,88,48,72,B[2]);P('M470 94H506V128Q502 148 488 154Q474 148 470 128Z','#94867a');P('M476 100H500V126Q498 140 488 145Q478 140 476 126Z',B[1]);[R(484+a,106+b,8,9,'#cdbfb0') for a,b in((0,0),(-9,11),(9,11),(0,11),(0,22))]
P('M464 74L460 52Q466 42 476 46Q484 38 493 45Q504 40 509 50L505 74Z',B[2]);[C(x,y,5.4,M) for x,y in((464,50),(476,44),(494,43),(507,48))];R(463,66,43,9,M);C(485,38,5,M);[C(x,61,3,H) for x in(471,480,490,499)]
Z()
# ---- autumn in the square
rain(70,640,8)
for x,y,w in((250,800,60),(560,716,44),(690,872,64),(90,706,40),(452,890,50)):puddle(x,y,w,'#b9ccd8')
[litter(x0,x1,y0,y1,n,1.35,('#c9a83a','#d98f35','#8f9a45','#b5653a')) for x0,x1,y0,y1,n in((240,470,690,745,6),(20,80,700,880,5),(240,320,800,890,4),(590,630,680,880,5),(425,470,800,870,3),(660,880,695,720,3))]
# people passing under the arches
person(196,646,72,'#c9452f','#2d3340',neck='#fff6e2');umbrella(210,602,.5,'#2f6a8f','#f3e2c0');person(436,650,76,'#3f7a52','#4a4038',hat='wool');person(470,652,72,'#8a4a8f','#2d3340',skirt=True,neck='#e8b23a');umbrella(454,606,.56,'#d9362b','#fff')
person(700,650,70,'#e0a83a','#3f4a5a',neck='#c9452f',hat='flat');person(738,654,52,'#2f7a8f','#2d3340',hat='wool',hatc='#c9452f')
# the family in front
person(110,880,176,'#7a3f4f','#3a3f4f','#b9b4ad',SKIN[1],neck='#e8b23a',hat='flat',beard='#d8d4cc',arms=[(UPR,None),(DN,None)]);umbrella(150,716,1.06,'#2f5f8f','#e9eef2',4);person(194,884,162,'#c98a3a','#5a3f5a','#b9b4ad',SKIN[0],skirt=True,neck='#2f6a8f',bun=True,arms=[(DN,None),(HOLDR,None)])
person(352,870,112,'#f0c02f','#3f6a9a','#4a3426',SKIN[0],arms=[(UP,None),(UPR,None)]);P('M333 784Q331 751 352 750Q373 751 371 784Q368 792 360 791Q366 780 363 769Q352 760 341 769Q338 780 344 791Q336 792 333 784Z','#f7d04a');[L(f'M{x} {y}q{a} -16 {a*1.6} -5','#dcecf4',4) for x,y,a in((326,868,-12),(378,868,12),(320,874,-15),(384,874,15))]
back(512,890,170,'#46606a','#3a3a44','#6b4a34',arms=[(DN,None),(UPR,None)]);umbrella(553,725,1.08,'#e0a83a','#c9452f',-3);L('M494 772L540 836','#6b3a28',5);P('M524 830H562V864H528Z','#8a4f35');P('M524 830H562V842H525Z','#a5653f')
# fruit of the island: pineapples and chestnuts at a stall
def pine_a(x,y,s):
    G(x,y,s);E(0,-17,13,17,'#e0962b');[L(f'M{-11+i*6} -30L{-3+i*6} -4M{11-i*6} -30L{3-i*6} -4','#a5622a',1.8) for i in range(3)];[P(f'M-4 -32Q{a} -46 {a*1.7} {b}Q{a*.6} -40 4 -32Z','#4f8a45' if i%2 else '#6fa552') for i,(a,b) in enumerate(((-9,-52),(9,-52),(-4,-60),(4,-60),(0,-64)))];Z()
umbrella(790,818,1.55,'#b5452f','#f3e2c0');R(700,816,180,12,'#a5703a');R(706,828,168,52,'#8a5a36');[R(706+i*42,828,3,52,'#6b4028') for i in range(1,4)];R(712,880,9,14,'#6b4028');R(858,880,9,14,'#6b4028');[pine_a(x,818,1) for x in(722,750,778)];crate(842,818,.62,'chestnuts',('#c08a4a','#8d5a30','#d9a866'));person(806,812,120,'#3f6f5a','#4a3a30','#4a3426',SKIN[1],neck='#c9452f',hat='wool',hatc='#e0a83a') if 0 else None
person(660,892,150,'#2f6f73','#4a3a4a','#6b4a34',SKIN[1],skirt=True,neck='#e8812b',hat='wool',hatc='#f3e2c0',arms=[(DN,None),(FW,None)])
pigeon(300,846,.95);pigeon(420,880,.85,-1,'#e8ecf0')
