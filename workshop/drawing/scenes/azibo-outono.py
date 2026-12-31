# from the photos: the lake seen from the rocks above in the evening light, round wooded island in autumn colours, comb-shaped pontoon, flat islets with bushes, low hills; dark evergreen and thin bare tree at the right edge; herons and waders that stop here on migration
skyf('fallgold',344,330);GR='lake';SK=2
GREEN=.0
lowsun(250,150,46)
for x,y,s in((72,58,.6),(444,66,.56),(706,72,.66),(64,196,.44),(356,212,.46),(590,196,.54),(826,150,.44)):pc(x,y,s,'#fffaf0','#e39d74')
P('M560 14L900 96V103L560 17Z','#fff6e6','opacity=".8"')
vee(340,60,1.2,9,'#3a3f5e');vee(500,190,1.05,9,'#3a3f5e');starlings(574,72,44,46,40,5);birds((176,40,1.2),(212,66,1),(690,164,1.8),(736,204,1.6),(684,234,1.4),(836,40,1.1),(866,196,1),(160,238,1),(410,24,1.3),(478,112,1.4),(500,32,1.1),(536,146,1.4),(628,146,1.5),(560,242,1.5),(624,234,1.2),c='#4a4a66')
# low hills with dark pines, brown oaks and yellow fields
ridge(280,12,'#9a8fa8',3);ridge(300,10,'#a5896a',9);P('M0 346V310Q90 286 200 302T420 318V346Z','#b08a4a');P('M480 346V320Q640 296 760 300T900 306V346Z','#c09a52')
[L(f'M{520+i*34} {322-i*1.5:.0f}L{500+i*36} 340','#a57a3a',3) for i in range(9)];woods(326,60,7,14,9,0,330,('#b5653a','#c98a2f','#8f5a3a','#a5552f','#6f7a45'));woods(330,56,7,14,8,590,900,('#c98a2f','#b5653a','#d9a53f','#8f5a3a'))
with evergreen():[pine(x,y,.34) for x,y in((62,316),(92,312),(716,312),(748,314))];[cyp(x,320,h,'#2f5a45','#3f7352') for x,h in((420,34),(434,42))]
cot(470,330,26,24,'#fffdf6','#cf5a3a');cot(500,332,30,26,'#fbf0da','#cf5a3a');cot(142,328,26,24,'#fffdf6','#cf5a3a')
# water full of evening light
i='lk';A(f'<defs>{grad(i,(0,"#f7cf9a"),(.12,"#d9b7a0"),(.34,"#7a9ab5"),(.7,"#3f73a0"),(1,"#2a5580"))}</defs>');R(0,342,900,558,f'url(#{i})')
E(250,356,96,7,'#fff6d5','opacity=".9"');[E(250+rnd(-12,12),368+k*15,86-k*6,3.600,'#fff1c8',f'opacity="{.85-k*.09:.2f}"') for k in range(8)]
# far flat islets
def islet(x,y,w,n,cs):
    A('<g opacity=".4">');[C(x+rnd(-w*.8,w*.8),y+rnd(6,15),rnd(8,14),'#5a4a4a') for _ in range(n)];Z();E(x,y+2,w,6,'#c9a872');[C(x+rnd(-w*.82,w*.82),y-rnd(4,14),rnd(7,13),pick(cs)) for _ in range(n)]
islet(812,384,82,24,('#a5552f','#c98a2f','#8f4a34','#d9a53f'));islet(82,392,60,16,('#8f4a34','#b5653a','#c98a2f'))
# the round wooded island with its reflection
random.seed(3);TR=('#c9642f','#d98a35','#e8b23a','#a5452f','#b5782f','#f0c14b','#8f5a30');EG=('#4a6a3f','#5f7f45','#3f5a3a')
def island():
    P('M250 474Q330 456 440 452T690 470Q720 480 690 488Q560 502 420 498T250 474Z','#d9bd86')
    r=random.Random(9);pts=[]
    for _ in range(190):
        t=r.random();x=268+t*420;top=66*math.sin(math.pi*min(1,t*1.02))**.7;pts.append((x,470-r.random()*top-6+14*math.sin(math.pi*t),r.uniform(13,23)))
    for x,y,q in sorted(pts,key=lambda p:p[1]):
        c=r.choice(TR if r.random()<.76 else EG);C(x,y+3,q,'#5a3a2a','opacity=".35"');C(x,y,q,c);C(x-q*.2,y-q*.3,q*.5,'#fff','opacity=".14"')
k0=len(o);group('isl');island();Z();KEEP.append((k0,len(o)))
A('<clipPath id="wi"><rect x="0" y="484" width="900" height="130"/></clipPath><g clip-path="url(#wi)" opacity=".38"><use href="#isl" transform="translate(0 972) scale(1 -1)"/></g>');k0=len(o);island();KEEP.append((k0,len(o)))
ripples(376,440,18,'#fbe6c8',x0=360,x1=890);ripples(500,820,54,'#cfe0ea',x0=60,x1=860)
# comb-shaped pontoon with rowing boats tied up for the season
for a,b,w in((60,628,96),(112,602,96),(162,577,96),(232,672,104),(284,644,104),(334,617,104)):P(f'M{a} {b}l{w} {-w*.05:.0f}l9 11l{-w} {w*.05:.0f}Z','#d9c8b0');P(f'M{a+9} {b+11}l{w} {-w*.05:.0f}v6l{-w} {w*.05:.0f}Z','#6b6a72')
P('M108 716L324 560H350L142 720Z','#ead9c0');P('M142 720L350 560V567L144 730Z','#6b6a72');[C(x,y,4,'#5a5a62') for x,y in((150,690),(204,652),(258,612),(310,574))]
rowboat(110,616,.44,'#c9452f');rowboat(392,646,.5,'#2f6a8f','#f4d03a');rowboat(216,560,.38,'#3f7a52')
# herons and storks in the shallows, waders, ducks and geese on the water
def heron(x,y,s,f=1,egret=False):
    b,w,n=('#fff','#e3ebef','#fff') if egret else('#a9b8c4','#7a8d9c','#eef2f4')
    G(x,y,s,f);L('M-4 2V-54M9 0V-52','#2b2b33' if egret else '#c9a24a',3.600);P('M-42 -58Q-20 -90 16 -78Q30 -66 12 -50Q-14 -44 -42 -58Z',b);P('M-48 -52Q-20 -82 6 -68Q-14 -46 -48 -52Z',w);L('M12 -74Q36 -90 20 -110T28 -138',n,8.500);C(30,-141,8.500,n);P('M36 -145L72 -138L36 -136Z','#e8a23a');egret or P('M32 -148Q14 -154 2 -143Q18 -146 28 -142Z','#26354a');C(32,-143,1.700,'#111');Z();E(x,y+2*s,26*s,4*s,'#e8f1f5','opacity=".7"')
def wader(x,y,s,f=1):G(x,y,s,f);L('M-2 0V-16M5 0V-16','#d9702b',2.200);P('M-24 -20Q-10 -36 12 -30Q20 -22 8 -16Q-10 -12 -24 -20Z','#8a6a4a');P('M-10 -15Q6 -12 14 -24Q2 -20 -10 -15Z','#fff6e6');C(15,-33,7,'#8a6a4a');L('M20 -33L42 -28','#3a2f2a',2.600);C(17,-35,1.500,'#111');Z()
# our bank: dry grass, sand, rocks with lichen, the dark evergreen and the bare tree
GP('M0 900V772Q130 742 260 772T500 820Q640 846 760 800T900 748V900Z','#c9a862','#8a6a3a');P('M0 772Q130 742 260 772T500 820Q640 846 760 800T900 748','none','stroke="#f0d9a5" stroke-width="7"')
heron(446,792,1.15);heron(566,812,.95,-1,True);heron(640,700,.8,1,True);[wader(x,y,s,f) for x,y,s,f in((318,738,1.05,-1),(392,806,1,-1),(256,752,.95,1),(706,808,1.1,-1))];duck(516,600,.95);duck(588,622,.95,-1);duck(96,468,.95);duck(168,484,.9,-1);duck(56,530,.85)
with evergreen():
    P('M786 760Q800 600 806 470L826 470Q826 620 842 760Z','#4a382e')
    r=random.Random(6)
    for x,y,q in((846,250,52),(880,320,70),(800,330,56),(840,400,74),(780,450,54),(896,460,70),(836,520,70),(772,560,44),(890,580,62),(830,620,50)):bush(x,y,q,'#23402f','#335a3c','#4f7a48')
    [L(f'M{r.uniform(770,890):.0f} {r.uniform(230,630):.0f}q8 -8 18 -4','#7fa562',3) for _ in range(46)]
k0=len(o);L('M742 846Q748 780 744 700T752 560','#d9c4ae',8);[L(d,'#d9c4ae',w) for d,w in(('M746 740Q716 700 690 670',5),('M745 700Q776 660 794 612',5),('M747 650Q720 610 712 560',4.500),('M750 610Q770 580 774 530',4),('M716 704L700 656',3),('M724 624L694 596',3),('M768 672L800 652',3),('M752 566L744 520M752 566L764 516',3))];[leaf(x,y,.9,pick(('#e8b23a','#d9822b','#c9553a'))) for x,y in((690,668),(700,654),(712,560),(694,596),(774,530),(744,520),(764,516),(792,612),(728,612),(760,590),(738,540))];KEEP.append((k0,len(o)))
def lrock(x,y,r):
    rock(x,y,r,'#8f8a86');[E(x+rnd(-.5,.5)*r,y-rnd(.2,.8)*r,rnd(4,9),rnd(3,5),pick(('#d9d4c4','#c9b86a','#6d6a6a'))) for _ in range(6)]
[lrock(x,y,r) for x,y,r in((856,866,64),(800,884,40),(890,810,40),(704,892,30))]
# people in warm clothes watching the birds, telescope on its legs, thermos and basket
litter(20,680,842,896,40,1.600);person(80,884,176,'#c9452f','#3a3f4a','#4a3426',SKIN[1],arms=[('M-18 -110Q-34 -128 -12 -137',None),('M18 -110Q34 -128 14 -137',None)],hat='wool',hatc='#e0a83a',neck='#e8f0f2');R(66,716,30,15,'#26262c','rx="5"');C(73,724,5,'#5f7f95');C(89,724,5,'#5f7f95')
person(160,890,164,'#2f6a5a','#5a4a40','#b9b4ad',SKIN[0],arms=[(HOLD,None),(UPR,None)],hat='wide',neck='#e0a83a')
[L(d,'#4a3a30',4.500) for d in('M262 808L236 892','M262 808L288 892','M262 808L264 896')];G(262,802,1,1,-16);R(-30,-9,62,17,'#3a4a5a','rx="5"');R(28,-12,14,23,'#26323e','rx="3"');R(-40,-6,12,11,'#26323e','rx="2"');Z()
person(334,892,118,'#e0a83a','#3f5a8a','#8a5a2c',SKIN[1],f=-1,arms=[(FW,None),(HIP,None)],hat='wool',hatc='#c9452f',neck='#3f7a52')
R(408,868,28,24,'#c9452f','rx="3"');R(412,846,20,24,'#d9dfe2','rx="4"');R(414,838,16,10,'#c9452f','rx="3"');basket(486,890,1.05,'apples');bread(560,888,.62);robin(632,872,1.150,-1)
shroom(388,890,.9);shroom(372,894,.65)
