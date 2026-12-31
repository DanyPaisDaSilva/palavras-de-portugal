# from the photo: the Portas de Rodao from the water, pale quartzite cliffs on both sides of the gap, the left one a rounded dome with the railway tunnel at its foot, the right one long and flat above dark woods; reeds, small white house, still river; the little tower of King Wamba up on the left; griffons
skyf('fall',316,470);GR='lake';SK=2
GREEN=.0
def crag(d,box,base,cs,n,s0=20,s1=46,ang=-20,j=18,seed=1,crack="#3f3c3e",flat=(.5,.85)):
    """a rock wall: the outline d filled with tilted slabs that catch the light on their upper side"""
    r=random.Random(seed);k=len(o);P(d,base);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');x0,y0,x1,y1=box
    ps=sorted(((r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:
        w=r.uniform(s0,s1);h=w*r.uniform(*flat);c=r.choice(cs);q=[r.uniform(.8,1.2) for _ in range(6)];G(x,y,1,1,(ang(x,y) if callable(ang) else ang)+r.uniform(-j,j))
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}Z',c)
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.2:.0f} {-h*.22:.0f}L{-w*.2:.0f} {-h*.14:.0f}Z','#fff','opacity=".26"')
        P(f'M{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}L{w*.1:.0f} {h*.3:.0f}Z',crack,'opacity=".32"');Z()
    Z()
def heron(x,y,s,f=1):
    G(x,y,s,f);L('M-6 -44V0M8 -44V0','#8a7a4a',3.4);L('M-6 0l9 0M8 0l9 0','#8a7a4a',3);P('M-44 -44Q-20 -80 14 -74L24 -58Q8 -38 -18 -42Z','#c3ccd3');P('M-50 -40Q-18 -78 6 -66Q-6 -46 -50 -40Z','#7f8f9e');P('M-50 -40Q-34 -56 -20 -58Q-26 -44 -50 -40Z','#3f4a57');L('M17 -68Q6 -88 20 -96T24 -116','#d5dce1',9);L('M20 -68Q12 -86 22 -94','#6a7886',1.8,'stroke-dasharray="4 4"');E(27,-118,10,7.5,'#eef1f3');P('M32 -123L68 -116L33 -113Z','#e0a02f');P('M20 -122Q28 -129 34 -122Q14 -122 2 -112Q8 -122 20 -122Z','#2b3340');C(30,-119,1.9,'#111');Z()
lowsun(470,96,34);fc(120,50,.72);fc(330,44,.5);fc(690,56,.8);fc(850,130,.42);fc(560,150,.4)
group('serra')
ridge(388,8,'#9fb6c2',2,to=470)
# far cliffs in the gap
crag('M400 460L420 392L452 376L500 352L524 340L560 352V460Z',(400,340,560,460),'#a9a59c',('#b9b5ab','#9f9b93','#c9c4b6'),36,16,30,-60,12,3)
# left: slope with a rocky head, saddle, then the dome
P('M0 196L22 188L60 214L100 236L170 250L250 262L330 420L420 470H0Z','#8f8f4a');woods(300,60,9,20,46,60,250,cs=('#a5762f','#8a7a35','#b5653a','#c99a3f','#6f7f3f'));woods(262,18,7,13,10,96,240,cs=('#7f8f45','#a59a45','#8a7a35'))
crag('M-4 196L22 186L48 204L70 222L84 262L60 300L20 330L-4 340Z',(0,190,84,330),'#a39c90',('#b8b2a6','#958e84','#c9c3b5','#a8937a'),44,18,34,-64,14,4)
crag('M168 300L166 276L186 256L214 246L252 242L286 252L318 276L352 302L384 330L404 362L416 402L424 446L360 440L300 412L250 366L206 330Z',(165,240,425,446),'#b5b0a4',('#cfcabd','#bfb9ac','#ddd8ca','#a8a298','#d3b999','#c9a88a'),220,18,40,-76,14,5,'#55504c')
with evergreen():[bush(x,y,r,'#3f5f3a','#567a45','#7a9a55') for x,y,r in((188,252,8),(204,247,12),(246,243,8),(258,244,12),(286,254,7),(338,290,10),(372,322,7),(236,290,7),(306,306,10),(390,370,10),(352,352,6),(270,346,9),(406,404,7),(330,380,7))]
P('M206 334L250 370L300 414L330 432L240 440L180 360Z','#a5a04a');woods(404,34,8,15,16,170,300,cs=('#8a8f3f','#a5a045','#c99a3f','#b5653a'))
# railway with its wall, the tunnel and a small train coming out
P('M196 436H366V448H196Z','#c9a58a');L('M196 434H372','#6b5a4a',3.4);P('M360 440V424a8 9 0 0 1 16 0V440Z','#2b2624');L('M359 440V424a9 10 0 0 1 18 0V440','#ddd8ca',2.6);[(R(300+i*30,418,27,14,('#e8b23a','#f3efe4')[i%2],'rx="3"'),R(303+i*30,421,21,5,'#41608a')) for i in range(2)]
# castle of Wamba: one small square tower and a bit of wall
G(128,240,1);P('M-34 0V-10L-20 -13L-14 0Z','#8f7f68');P('M14 0V-12L30 -9L36 0Z','#8f7f68');R(-15,-56,30,56,'#c2ad8a');R(-15,-56,10,56,'#9a8566');bricks(-5,-54,20,52,12,'#8f7a5c',.8);[R(-15+i*9,-61,6,7,'#c2ad8a') for i in range(4)];round_arch(2,-22,9,22,'#4a3a34');R(3,-44,6,10,'#4a3a34');Z()
# right: long flat-topped cliff
crag('M478 462L486 418L506 380L524 340L548 312L574 288L606 270L650 256L700 250L760 250L820 256L904 270V360L820 366L752 372L700 400L640 420L600 448L570 466Z',(478,248,904,466),'#aca79c',('#c6c1b4','#b5b0a4','#d6d1c3','#9e988e','#cdb090','#a5a096'),330,20,46,-70,14,6,'#4f4b48')
P('M524 340L506 380L486 418L478 462L500 464L520 420L534 372Z','#3f434c','opacity=".55"')
with evergreen():[bush(x,y,r,'#3f5f3a','#567a45','#7a9a55') for x,y,r in((560,302,7),(604,270,12),(622,264,8),(690,250,9),(706,248,13),(724,249,8),(790,252,8),(846,258,12),(862,262,8),(590,334,9),(646,312,6),(556,404,10),(704,304,9),(764,290,7),(538,442,8),(628,380,7),(842,310,10),(674,350,7),(580,372,6))]
P('M590 452Q640 424 690 402Q740 366 820 356L904 350V470H590Z','#7f8a45');k=len(o)
with evergreen():woods(436,60,9,17,26,620,820,cs=('#3f6a45','#4f7a4a','#355a3d','#5f8a50'))
woods(412,40,9,17,30,770,900,cs=('#a5762f','#c98a3a','#8a7a35','#b5553a','#6f7f3f'))
# banks: reeds, white house, golden poplars, willows
P('M0 440Q120 430 230 446H560V470H0Z','#b5a55a');P('M480 456H900V472H480Z','#a5a84a')
house(34,436,62,24,'#fffdf6','#d0553a',n=3,rows=1);house(108,440,30,18,'#fbf3e2','#d0553a',n=1,rows=1)
for x,y,s,h in((116,452,.95,'gold'),(150,452,1.15,'orange'),(188,454,1.05,'gold'),(222,456,.8,'red'),(262,458,.62,'gold'),(420,460,.5,'gold'),(452,462,.62,'orange'),(496,462,.5,'gold'),(596,464,.5,'red'),(640,464,.62,'gold'),(700,464,.5,'orange'),(748,464,.6,'gold'),(820,464,.66,'red'),(870,464,.74,'gold')):ft(x,y,s,h)
[bush(x,460,r,'#8a7a55','#a89a70','#c9bb8f') for x,r in((330,18),(362,14),(392,17),(540,20),(568,14))]
random.seed(8)
for _ in range(150):x=rnd(-6,214);y=rnd(456,476);h_=rnd(20,34);L(f'M{x:.0f} {y:.0f}q{rnd(-3,3):.0f} {-h_*.6:.0f} {rnd(-5,7):.0f} {-h_:.0f}',pick(('#d9b878','#e8cf9a','#c9a05f','#f0ddb0')),3)
Z()
# the river as a mirror
i='rr';A(f'<defs>{grad(i,(0,"#a9c9d6"),(.3,"#5f9cc4"),(1,"#1f4f86"))}</defs>');R(0,474,900,426,f'url(#{i})');mirror('serra',474,.62);R(0,470,900,5,'#6f6a3a','opacity=".7"')
mistband(476,20,.55);mist(250,494,220,.45);mist(700,500,240,.4);[L(f'M{x:.0f} {y:.0f}h{w:.0f}','#dceaf2',2.4,'opacity=".6"') for x,y,w in((60,560,70),(200,600,90),(420,540,60),(520,596,80),(640,560,90),(760,620,80),(330,650,70),(560,680,90),(120,660,60),(700,700,70),(420,740,80),(820,560,50),(250,720,60))]
# griffon vultures over the gap
def grif(x,y,s,f=1,r=0):
    G(x,y,s,f,r);P('M0 -4Q-30 -30 -78 -24L-112 -10L-92 -9L-108 2L-88 0L-100 12L-80 7L-84 18Q-46 8 -12 14Z','#8a6540');P('M0 -4Q30 -30 78 -24L112 -10L92 -9L108 2L88 0L100 12L80 7L84 18Q46 8 12 14Z','#9a7550');P('M-78 -24L-112 -10L-92 -9L-108 2L-88 0L-100 12L-80 7L-84 18Q-62 12 -52 10Q-62 -6 -78 -24ZM78 -24L112 -10L92 -9L108 2L88 0L100 12L80 7L84 18Q62 12 52 10Q62 -6 78 -24Z','#3a2a20')
    E(0,6,13,23,'#7a5638');P('M-10 24L-6 40L0 36L6 40L10 24Z','#3a2a20');E(0,-13,11,6,'#f3ead8');C(0,-21,6.500,'#f0e2cc');P('M-3 -25L0 -34L3 -25Z','#6a6a70');[C(a,-22,1.200,'#1b1513') for a in(-3,3)];Z()
grif(470,214,.86,1,-6);grif(250,140,.6,1,10);grif(620,196,.5,1,-14);grif(800,186,.66,1,8);grif(60,120,.5,1,-8);grif(392,300,.32,1,6)
# a fisherman's boat with two people
E(470,640,120,12,'#1f3f5f','opacity=".35"');bust(430,612,120,'#c9452f','#2d3340','#4a3426',SKIN[1],arms=[(FWL,None),(HOLD,None)],hat='flat',neck='#e8b23a');bust(510,610,112,'#2f6a8f','#2d3340','#b9b4ad',SKIN[0],arms=[(HOLD,None),(FW,None)],hat='wool',hatc='#e0a83a',neck='#c9452f');rowboat(468,634,1.75,'#3f7a52','#f3e6c4');L('M544 574L618 516L622 600','#5a4a3a',2.4);C(622,602,4,'#d9362b')
duck(180,640,.95);duck(232,660,.95,-1);duck(140,676,.8);[L(f'M{x} {y}q12 -6 24 0t24 0','#e8f4fa',3,'opacity=".8"') for x,y in((150,690),(560,650),(690,660),(380,690),(300,620))]
litter(260,880,700,780,14,1.6);heron(728,790,1.25,-1)
# our bank: bird watchers with telescope and binoculars, thermos and basket
GP('M0 900V790Q120 756 300 780T600 820T900 760V900Z','#a5974a','#75703a');litter(0,900,806,896,46,1.8);[L(f'M{x} {800+abs(x-840)*.1:.0f}q{q} -40 {q*2} -{h_}','#d9b878',4) for x,q,h_ in((790,-4,86),(806,2,104),(822,-2,92),(838,4,110),(856,-3,96),(872,3,112),(888,-2,90))];[R(x,y,8,30,'#7a4a2c','rx="4"') for x,y in((802,684),(842,680),(874,678))]
person(96,890,176,'#6f7f3a','#4a3a30','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-34 -122 -11 -136',None),('M18 -110Q34 -122 11 -136',None)],hat='flat',neck='#c9452f');G(96,890,176/150);R(-14,-143,12,11,'#2b2b33','rx="3"');R(2,-143,12,11,'#2b2b33','rx="3"');Z()
person(196,894,168,'#c9452f','#2f5f7a','#8a5a2c',SKIN[0],arms=[(HIP,None),(UPR,None)],hat='wool',hatc='#2f6a8f',neck='#e8b23a')
G(330,892,1);[L(d,'#4a3a30',6) for d in('M0 -96L-30 0','M0 -96L30 0','M0 -96L4 2')];G(0,-104,1,1,-24);R(-46,-9,84,18,'#3f4a55','rx="4"');R(30,-13,18,26,'#2b2b33','rx="3"');R(-58,-6,14,12,'#2b2b33','rx="2"');Z();Z();person(256,896,150,'#e0a83a','#3f3a44','#4a3426',SKIN[1],arms=[(HOLD,None),('M18 -108Q34 -104 34 -112',None)],hat='wool',hatc='#3f7a52',neck='#2f6a8f')
basket(440,894,1.05,'chestnuts');dog(560,890,.95);robin(650,868,1.2,-1);shroom(746,884,1.25);shroom(780,892,.95,'#c9452f',True);hedgehog(858,888,1.15,-1)
