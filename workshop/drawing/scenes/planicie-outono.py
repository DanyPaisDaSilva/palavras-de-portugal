# from the photo: very wide rolling fields under a big streaky sky, single round holm and cork oaks with short trunks and long shadows to the left, a dark line of woods on the horizon, bands of colour in front; in autumn the red band is freshly ploughed earth, then pale stubble and the first green; a shepherd with his flock, rain far away and a rainbow
skyf('fall',761,360,extra=(('sk2',(0,'#6f8fb5'),(.5,'#a9c3d6'),(1,'#f3ead2')),));GR='grass';SK=2;FALL=False
R(0,0,900,350,'url(#sk2)');r=random.Random(5)
for _ in range(34):
    y=r.uniform(10,250);x=r.uniform(-120,820);w=r.uniform(120,360);h=r.uniform(6,18);P(f'M{x:.0f} {y:.0f}Q{x+w*.3:.0f} {y-h*1.6:.0f} {x+w:.0f} {y-h*.6:.0f}Q{x+w*.5:.0f} {y+h*.7:.0f} {x:.0f} {y:.0f}Z',r.choice(('#fff','#e6eef4','#8fa9c4','#7d98b8')),f'opacity="{r.uniform(.3,.6):.2f}"')
# rain curtain and rainbow in the west, sun from the right
P('M40 60Q160 20 300 56Q330 84 280 96L250 330H20L60 96Q20 84 40 60Z','#7d93ab','opacity=".35"');[L(f'M{60+i*17} {104+(i%3)*22}l-14 {150+(i%4)*16}','#dbe6ee',1.8,'opacity=".5"') for i in range(14)]
for i,c in enumerate(('#d9553a','#f0983a','#f4d44a','#6fb05a','#4f8fd0','#7a5ab0')):L(f'M{84+i*9} 344Q{100+i*8} {70+i*9} {330} {62+i*9}T{560-i*9} 344',c,8.5,'opacity=".5"')
sun(826,82,38,'#fff6d8','#ffe6a8');pc(560,62,.8,'#fff','#cfd9e4');pc(168,58,.92,'#eef2f6','#a9b9cb');pc(690,168,.7,'#fff','#d5dde6');pc(400,196,.5,'#fff','#d5dde6');vee(470,116,1.35,11);birds((640,250,1.2),(676,274,1),(730,40,1.1));starlings(850,226,40,36,24,6);vee(180,196,.95,7);birds((70,250,1.1),(104,230,.9))
with evergreen():
    # far woods and hills
    P('M0 318Q200 306 420 314T900 300V360H0Z','#6f8794');P('M560 312Q700 290 900 292V350H560Z','#4f6a5c');random.seed(2);[C(rnd(0,900),318+rnd(-5,6),rnd(6,12),pick(('#3f5a48','#4a6650','#34503f'))) for _ in range(120)];[C(rnd(600,900),306+rnd(-8,8),rnd(7,13),pick(('#3f5a48','#4a6650','#34503f'))) for _ in range(46)]
GP('M0 334Q140 318 300 330T620 326T900 322V480H0Z','#c9b75a','#b5a548');P('M640 344Q760 330 900 340V356Q760 348 640 352Z','#b5764a','opacity=".7"')
GP('M0 392Q160 372 320 390Q460 404 560 384Q720 356 900 372V640H0Z','#c2b950','#a5a043');P('M0 420Q150 396 330 420T640 430T900 404V424Q720 440 600 450T300 442T0 446Z','#d6c865','opacity=".6"');P('M60 470Q200 450 330 470T640 480Q520 500 380 492T60 470Z','#b58a4a','opacity=".45"')
r=random.Random(7)
for _ in range(330):x=r.uniform(0,900);y=r.uniform(400,630);L(f'M{x:.0f} {y:.0f}q-1 -5 -4 -8M{x:.0f} {y:.0f}q1 -5 4 -8',r.choice(('#8f9a3a','#dcd07a','#7f9a45','#a58f3f')),1.7)
def shade(x,y,w,h=9):P(f'M{x+8} {y-2}Q{x-w*.4:.0f} {y-h*.6:.0f} {x-w} {y+h*.8:.0f}Q{x-w*.5:.0f} {y+h*1.5:.0f} {x+8} {y+4}Z','#5d6a2c','opacity=".55"')
def ook(x,y,s,warm=0,seed=1,sh=1):
    """holm or cork oak of the photo: broad dark round crown, short forked trunk"""
    if sh:shade(x,y,150*s,12*s)
    kk=len(o);q=random.Random(seed);P(f'M{x-10*s} {y+2}Q{x-4*s} {y-22*s} {x-9*s} {y-38*s}L{x-36*s} {y-66*s}L{x-28*s} {y-72*s}L{x-2*s} {y-48*s}L{x+22*s} {y-74*s}L{x+31*s} {y-68*s}L{x+8*s} {y-36*s}Q{x+4*s} {y-20*s} {x+12*s} {y+2}Z','#4f3a2e');P(f'M{x+2*s} {y-46*s}L{x+8*s} {y-36*s}Q{x+4*s} {y-20*s} {x+12*s} {y+2}H{x+4*s}Z','#7d5a44')
    c=('#2f4a34','#46653f','#7a8f48') if not warm else ('#4a4a2a','#76703a','#c9983f')
    for a,b,k in((-54,-72,24),(-34,-94,30),(0,-106,34),(34,-94,30),(56,-72,24),(-20,-74,26),(22,-72,26)):
        for m in range(5):t=q.uniform(0,6.28);C(x+(a+k*.55*math.cos(t))*s,y+(b+k*.5*math.sin(t))*s,k*.55*s,c[0])
    for a,b,k in((-40,-90,17),(-8,-108,20),(24,-102,20),(46,-84,17),(4,-84,18),(-50,-70,12)):C(x+a*s,y+b*s,k*s,c[1])
    for _ in range(16):t=q.uniform(-1.3,.9);k=q.uniform(.4,1);C(x+(8+52*k*math.cos(t))*s,y+(-90+34*k*math.sin(t))*s,q.uniform(4,8)*s,c[2])
    KEEP.append((kk,len(o)))
# far trees along the first swell, then the big single ones at their places
for x,y,s,w,d in((22,352,.2,0,1),(60,350,.24,0,2),(96,356,.22,0,3),(130,362,.26,0,4),(176,366,.4,0,5),(210,366,.3,0,6),(236,360,.42,1,7),(270,366,.34,0,8),(420,346,.16,0,9),(450,348,.18,0,10),(512,346,.16,0,11),(690,352,.3,0,12),(724,358,.26,0,13),(760,362,.22,0,14),(880,354,.36,0,15),(640,362,.36,0,16)):ook(x,y,s,w,d)
ook(312,378,.72,1,20);ook(584,386,.95,1,21);ook(420,478,1.36,0,22);ook(846,462,1.12,0,24);ook(44,436,.86,0,25);ook(738,594,1.12,0,26);ook(852,618,.6,0,27);kk=len(o);P('M846 619Q849 606 847 596H857Q855 606 859 619Z','#b5552f');KEEP.append((kk,len(o)))
shade(388,560,120,9);G(388,562,.86);P('M-7 0Q-2 -20 -8 -38L-26 -58L-20 -64L-2 -44L14 -66L21 -60L6 -34Q4 -16 9 0Z','#5a4334');[bush(a,b,k,'#6b6a35','#96913f','#c9b85a') for a,b,k in((-26,-68,17),(18,-72,19),(-4,-86,18))];Z()
# bales left from the summer? no: grazing cows far on the slope, little pond with sky in it
[cow(x,y,s,c,f) for x,y,s,c,f in((150,520,.34,'#8a4a2a',1),(212,536,.36,'#8a4a2a',-1),(262,512,.3,'#6b3a22',1),(62,602,.62,'#7a3f22',1),(312,600,.58,'#8a4a2a',-1),(556,520,.34,'#8a4a2a',1))];E(600,546,60,9,'#7f8a4a');E(600,545,54,7,'#bcd8e6');E(586,543,20,2.4,'#fff','opacity=".7"')
# the band of first green, the line of reeds, stubble, then the ploughed red earth
GP('M0 620Q220 596 460 610T900 604V700H0Z','#8fae4a','#7f9a3f');[L(f'M{x:.0f} {y:.0f}v-9',c,2.2) for x,y,c in((r.uniform(0,900),r.uniform(618,652),r.choice(('#a9c45a','#6f8f3a','#c2d070'))) for _ in range(240))]
GP('M0 650Q240 632 480 644T900 636V760H0Z','#e6cc80','#c9a552')
for _ in range(420):x=r.uniform(0,900);y=r.uniform(656,750);k=(y-620)/130;L(f'M{x:.0f} {y:.0f}l{r.uniform(-2,3):.0f} {-11*k-3:.0f}',r.choice(('#f4e2a5','#b58f42','#dcbc62','#a5803a')),1.3+k)
[bush(x,651+4*math.sin(x*.02),r.uniform(5,10),'#5a6f34','#7f8f42','#a9aa50') for x in range(4,900,17)]
GP('M0 742Q250 722 520 738T900 728V900H0Z','#a5563a','#7a3a26')
for i in range(9):
    y=752+i*i*1.7+i*5;w=5+i*1.7;L(f'M0 {y+6:.0f}Q250 {y-14:.0f} 520 {y+2:.0f}T900 {y-8:.0f}',('#7f3f28','#6b3220')[i%2],w);L(f'M0 {y+6-w*.7:.0f}Q250 {y-14-w*.7:.0f} 520 {y+2-w*.7:.0f}T900 {y-8-w*.7:.0f}','#c9775a',w*.45,'stroke-dasharray="26 14 9 11"')
for _ in range(110):x=r.uniform(0,900);y=r.uniform(752,896);k=(y-700)/150;E(x,y,7*k,4*k,r.choice(('#c47a5a','#8f4a32','#b5654a','#5f2c1c')))
# flock and shepherd on the stubble, dog
SHP=((40,690,.74,1),(96,706,.8,1),(66,732,.84,1),(150,690,.76,1),(150,736,.86,1),(204,712,.82,1),(232,738,.86,1),(262,692,.76,1),(300,718,.82,1),(322,744,.86,-1),(352,694,.74,1));[E(x-24*s,y+2,46*s,5,'#8a6a35','opacity=".45"') for x,y,s,f in SHP]
for i,(x,y,s,f) in enumerate(sorted(SHP,key=lambda q:q[1])):sheep(x,y,s,f,('#f6f0e2','#efe4cc','#fffaf0')[i%3],('#4a3f3a','#6b5444')[i%2])
G(470,790,1.36);E(-26,2,52,7,'#4a2418','opacity=".45"');E(-9,-3,11,5,'#3a2a20');E(12,-3,11,5,'#3a2a20');P('M-15 -20H-3L-2 -4H-16ZM5 -20H17L18 -4H6Z','#4a4a50');P('M-15 -118Q-36 -70 -34 -14Q0 -4 36 -14Q36 -70 15 -118Z','#7a5236');P('M-15 -118Q-36 -70 -34 -14Q-22 -10 -14 -9Q-16 -70 -4 -116Z','#5a3a26');L('M2 -104V-10','#4a2f20',2.4);[C(5.5,b,1.8,'#d9b25a') for b in(-88,-72,-56)];P('M-26 -102Q-20 -124 0 -118Q20 -124 26 -102Q14 -88 0 -94Q-14 -88 -26 -102Z','#b5652f');[L(f'M{a} -108l{a*.12:.1f} 12','#8a4520',2.4) for a in(-19,-12,-5,5,12,19)];R(-5,-124,10,8,SKIN[1]);C(0,-134,14,SKIN[1]);C(-5,-135,1.7,'#2b2320');C(6,-135,1.7,'#2b2320');P('M-13 -132Q-12 -118 0 -116Q12 -118 13 -132Q6 -124 0 -125T-13 -132Z','#d8d4cc');L('M-4 -123Q1 -120 6 -123','#9c4a3a',1.8);E(0,-145,27,6,'#2b2b33');P('M-14 -146Q-13 -163 0 -163Q13 -163 14 -146Z','#2b2b33');R(-14,-150,28,4,'#8a2f2f');L('M44 -150V-2M44 -150q0 -12 -12 -11','#8d5a30',5);L('M22 -96Q38 -92 44 -84','#7a5236',12);C(44,-84,6.2,SKIN[1]);Z()
dog(392,800,.86,'#4a3a34','#2b2320')
# lapwings on the furrows, grandmother and child with mushrooms on the grassy edge
def abibe(x,y,s,f=1):G(x,y,s,f);L('M-3 -10V0M5 -10V0','#a5452f',2.4);P('M-32 -16Q-10 -34 14 -28Q22 -18 6 -9Q-14 -6 -32 -16Z','#2f5a4a');P('M-6 -9Q14 -8 18 -22Q8 -14 -14 -10Z','#fff');P('M8 -26Q12 -38 22 -38Q30 -36 28 -28Q24 -20 14 -20Z','#1f2b2b');E(20,-30,5,4,'#fff');L('M16 -38Q8 -50 0 -50','#1f2b2b',2.6);P('M28 -33L38 -31L28 -29Z','#1f1f22');C(22,-33,1.5,'#111');Z()
[abibe(x,y,s,f) for x,y,s,f in((92,808,1.15,1),(190,796,1,-1),(262,836,1.2,1),(560,770,.95,-1),(596,806,1.05,1),(40,864,1.25,1))]
GP('M640 900Q660 822 760 800T900 776V900Z','#a5b04a','#7f8f3a');[tufts(x,x+60,y,y+20,5,('#c2cf62','#6f8f3a')) for x,y in((660,866),(740,820),(820,800),(846,850),(700,884))]
person(742,878,168,'#8a3f5a','#3f3a44','#d8d4cc',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(HOLD,None),(FW,None)]);person(830,884,122,'#2f6a8f','#5a4a40','#6b3f22',SKIN[0],neck='#c9452f',hat='wool',hatc='#e0a83a',arms=[(UP,None),(HOLDR,None)]);basket(786,892,.72,'mushrooms');shroom(684,892,1.2);shroom(660,896,.8,'#c98f4a');shroom(884,892,1.05,'#a5622a');shroom(876,820,.75,'#c98f4a')
def acorn(x,y,s=1,r=0):G(x,y,s,1,r);P('M-7 -3Q-8 12 0 17Q8 12 7 -3Z','#b5803f');P('M-9 -2Q-9 -11 0 -11Q9 -11 9 -2Q0 2 -9 -2Z','#6b4a30');L('M0 -11v-6','#6b4a30',2.4);L('M-3 3v6','#e6c08a',2);Z()
[rock(x,y,q,'#a89f90') for x,y,q in((160,886,17),(184,892,12))];robin(168,868,.75);[acorn(x,y,1.1,a) for x,y,a in((706,892,40),(862,864,-30))]
