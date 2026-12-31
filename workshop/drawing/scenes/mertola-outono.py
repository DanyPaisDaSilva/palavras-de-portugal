# from the photo: the white town on its hill seen from across the Guadiana: brown castle on the left top with the square keep and a small ruined tower, white church with bell gable at the right below it, red-orange roofs stepping down, white building with tall arches and thin clock tower on the old walls, river in front with bushes on its banks
skyf('fallgold',412,420);GR='lake';SK=2;FALL=False
r=random.Random(12);X=lambda x:x*1.515-179;Y=lambda y:y*1.515-165
lowsun(742,92,44);fc(90,70,.72);fc(470,66,.7);fc(610,176,.4);starlings(320,62,44,52,34,4);birds((540,140,1.1),(576,158,.9),(60,170,1.2),(100,190,1))
for x,y,w in((700,196,190),(150,150,150),(420,140,110)):[P(f'M{x-w*.5+i*14:.0f} {y+i*7}q{w*.3:.0f} -7 {w*.7:.0f} -2q-{w*.3:.0f} 6 -{w*.7:.0f} 2Z','#fff','opacity=".6"') for i in range(3)]
group('tw')
ridge(268,8,'#a5a08a',3,120);ridge(286,7,'#8f8c5a',5,100);[C(x,282+r.uniform(-5,5),r.uniform(5,9),r.choice(('#5f7a45','#6f8a4a','#8a8a45','#4f6a40'))) for x in range(0,900,13)]
# right hand hill with a few white houses and the road
GP('M560 330Q640 276 740 272Q830 268 900 278V640H540Z','#c9a45a','#a88a48');P('M700 300Q800 290 900 306V330Q800 312 700 322Z','#8f9a4a','opacity=".7"')
for x,y,w,h in((676,284,58,18),(740,282,40,16),(846,290,34,15),(884,292,34,15)):cot(x,y,w,h,'#fffdf6',pick(ROOFS))
with evergreen():[olive(x,y,s) for x,y,s in((650,322,.34),(800,300,.3),(826,330,.36),(778,338,.34),(870,336,.4))];cyp(728,290,40);cyp(836,296,38)
# castle hill, ochre after the summer, first green after the rain
GP('M0 420Q60 340 100 300L148 262L170 214H300L420 246Q470 280 540 300L900 372V640H0Z','#d3aa5c','#a88545')
P('M0 420Q60 340 100 300L148 262L160 236Q150 300 110 360Q60 420 0 470Z','#b88f48');P('M60 380Q110 340 150 290L176 320Q120 380 90 440Z','#a5a04a','opacity=".6"')
[L(f'M{x:.0f} {y:.0f}q{r.uniform(6,14):.0f} {-r.uniform(2,7):.0f} {r.uniform(18,34):.0f} {r.uniform(2,9):.0f}',c,2.4,'opacity=".6"') for x,y,c in[(r.uniform(20,320),r.uniform(300,560),r.choice(('#8f6a34','#e8c884','#7f8a3c'))) for _ in range(60)]]
# castle: broken wall down the slope, small tower, long curtain wall, square keep
CA=('#a57f4e','#7f5f38','#c9a36c');CB=('#b58d58','#86643c','#d6b27c')
poly([(150,300),(152,206),(172,198),(186,214),(188,264),(178,300)],CA[0]);pbricks([(150,300),(152,206),(172,198),(186,214),(188,264),(178,300)],CA[1],40);mas(172,276,32,102,CB,.3);P('M156 176V172L163 170L166 174L176 171L190 173L204 171V178H156Z',CB[0]);R(170,176,36,4,CB[2])
poly([(200,196),(300,196),(302,250),(200,262)],CA[0]);pbricks([(200,196),(300,196),(302,250),(200,262)],CA[1],60,.5);P('M200 200V190H212V196H226V188H240V196H256V190H268V197H284V189H296V200Z',CA[0])
poly([(282,198),(420,206),(422,250),(282,256)],CB[0]);pbricks([(282,198),(420,206),(422,250),(282,256)],CB[1],90,.5);L('M284 198L420 206','#d6b27c',4);mas(402,252,22,50,CA,.4);P('M402 206V198h6v5h6v-5h8v8Z',CA[0])
keepx=242;mas(214,212,58,66,CB,.34);R(211,146,64,6,CB[2]);R(211,152,64,3,CB[1]);[R(211+i*10.9,138,6.6,9,CB[0 if i%2 else 2]) for i in range(6)];round_arch(247,168,10,18,'#4a3a2a');R(230,176,4,12,'#4a3a2a')
[bush(x,y,q,'#4f6a40','#6f8a4a','#94a55a') for x,y,q in((300,262,11),(330,264,12),(362,262,10),(436,258,12),(184,284,12),(210,288,10))]
# the town: white houses, rows stepping down
top=lambda x:268+abs(x-250)*.02 if x<330 else 268+(x-330)*.17 if x<700 else 331+(x-700)*.06
def bot(x):
    P_=((90,440),(180,462),(300,470),(420,466),(520,470),(600,440),(660,440),(760,432),(900,420))
    for (a,b),(c,d) in zip(P_,P_[1:]):
        if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
    return 440
lft=lambda y:170-(y-280)*.52
yy=300;row=0
while yy<476:
    x=lft(yy)+r.uniform(-6,8)
    while x<900:
        w=r.uniform(32,52);h=r.uniform(26,36);b=yy+r.uniform(-4,4)
        if b-h-w*.2>top(x+w/2) and b<bot(x+w/2)+6 and x+w<910:
            cot(x,b,w,h,r.choice(('#fffdf6','#fffdf6','#fff','#fff6e4','#f3ead6')),r.choice(('#d5623f','#c9553a','#e07a4c','#b95a3c','#cf7a50')));x+=w+r.uniform(-4,3)
            if r.random()<.1:bush(x+7,b-9,11,*r.choice((('#4f6a40','#6f8a4a','#94a55a'),('#b5752a','#d9a03a','#f0c95a'),('#a5452f','#c9653a','#e8904a'))));x+=13
        else:x+=14
    yy+=23
cot(338,470,60,44,'#e8b23a','#d5623f');cot(404,480,70,34,'#fffdf6','#e06a3a');cot(214,470,64,40,'#e6d3a8','#c9553a')
smoke(300,372,80,16,.55);smoke(640,360,70,16,.55,seed=3)
# church under the castle: long white nave with side chapels, bell gable at its right end
R(478,272,72,38,'#fffdf6');P('M470 274L480 258H546L552 274Z','#d5623f');P('M470 274L480 258H492L486 274Z','#000','opacity=".2"');R(546,238,26,72,'#fff');P('M546 238L559 222L572 238Z','#fff');L('M544 239L559 221L574 239','#d9c9a8',3);round_arch(552,240,14,20,'#5a4336');C(559,252,4,'#e5a823');cross(559,223,.5);R(478,272,72,4,'#d9c9a8');[round_arch(x,284,8,15,'#41608a') for x in(488,506,524)];R(546,238,5,72,'#000','opacity=".1"')
# old walls at the foot, terraces and rock
WA=('#a88a5f','#7f6442','#c9ab7c')
for ps in([(150,462),(230,470),(300,472),(410,482),(414,516),(330,520),(250,506),(170,484)],[(404,478),(480,470),(566,476),(664,496),(744,500),(748,534),(690,552),(560,548),(470,536),(408,520)],[(728,452),(800,452),(838,470),(832,520),(790,548),(740,540)]):poly(ps,WA[0]);pbricks(ps,WA[1],70,.6);L('M'+'L'.join(f'{a} {b}' for a,b in ps[:3 if len(ps)<7 else 4]),WA[2],4)
R(566,452,96,48,'#fffdf6');P('M560 454L574 438H654L668 454Z','#c9553a');[round_arch(578+i*28,468,16,26,'#5a4a50') for i in range(3)]
# white building with the tall arches, thin clock tower beside it
R(662,428,76,80,'#fffdf6');R(662,428,12,80,'#000','opacity=".08"');R(658,424,84,6,'#e6d3a8');R(662,452,76,3,'#e6d3a8');[round_arch(x,470,15,38,'#6a5a5a') for x in(672,693,714)];[R(x,434,9,13,'#41608a') for x in(674,696,718)]
R(774,398,24,62,'#fffdf6');R(774,398,6,62,'#000','opacity=".1"');P('M772 400L786 376L800 400Z','#e6d3a8');C(786,414,7,'#fff');C(786,414,7,'none','stroke="#41608a" stroke-width="2"');L('M786 414v-4M786 414h3','#2b2b33',1.6);round_arch(780,428,12,16,'#5a4336')
# slopes down to the river with golden trees and dark bushes
GP('M0 480Q120 470 220 496Q330 508 440 526T700 546T900 536V640H0Z','#c9a252','#8f8440');[(bush(x,y,q,*c)) for x,y,q,c in((196,504,14,('#b5752a','#d9a03a','#f3cf62')),(286,516,16,('#4f6a40','#6f8a4a','#94a55a')),(372,524,15,('#a5552f','#d07a35','#f0a550')),(452,534,17,('#4f6a40','#6f8a4a','#94a55a')),(540,546,16,('#b5752a','#d9a03a','#f3cf62')),(640,548,17,('#4f6a40','#6f8a4a','#94a55a')),(716,546,15,('#8f8a3a','#b5b048','#d9d070')))];[E(x,y,w,5,'#e0bd74','opacity=".7"') for x,y,w in((120,510,60),(300,540,70),(600,570,60),(820,564,50))]
P('M846 470Q900 440 900 430V470Q860 500 800 560L780 552Q830 500 846 470Z','#d9cdb4');L('M900 450Q850 490 792 556','#fff',2,'stroke-dasharray="8 8"')
[rock(x,y,q,c) for x,y,q,c in((470,592,18,'#8f7f68'),(560,600,22,'#a08e74'),(640,596,16,'#8a7862'),(700,600,20,'#a5937a'),(350,590,15,'#8f7f68'),(842,592,18,'#9a8870'))]
Z()
# the river, muddy green, with the town upside down in it
sea(600,900,'#b5c4a8','#5f8a86',0);mirror('tw',604,.34,(0,600,900,300));ripples(616,890,46,'#eaf2e6');mist(620,628,240,.5);mist(300,640,170,.42);mist(820,668,150,.35)
r2=random.Random(5)
def bank(xs,y,cs,q0=16,q1=28):
    for x in xs:bush(x+r2.uniform(-6,6),y+r2.uniform(-7,5),r2.uniform(q0,q1),*r2.choice(cs))
GOL=(('#b5752a','#d9a03a','#f3cf62'),('#a5552f','#d07a35','#f0a550'),('#8f8a3a','#b5b048','#d9d070'),('#5f7a45','#7f9a50','#a9b562'),('#4f6a40','#6f8a4a','#94a55a'))
bank(range(430,900,34),604,GOL,13,24);[ft(x,614,s,h) for x,s,h in((520,.52,'gold'),(610,.44,'orange'),(742,.56,'gold'),(866,.5,'red'),(448,.46,'lime'))]
P('M0 520Q100 520 190 566Q300 590 420 634Q440 648 410 654Q250 660 120 700L0 740Z','#a59a4a');P('M120 700Q250 660 410 654Q440 648 420 634L434 650Q430 664 400 664Q260 672 130 712Z','#7f6a40')
bank(range(10,200,36),560,GOL,24,36);bank(range(30,400,34),640,GOL,18,30);[ft(x,y,s,h) for x,y,s,h in((60,640,1.0,'gold'),(150,652,.86,'orange'),(236,646,.8,'gold'),(318,648,.66,'red'),(388,650,.52,'lime'))]
# boats: a fisherman who sets out, a canoe with two paddlers in jackets
G(664,736,1.0);E(0,12,84,8,'#3f5f5f','opacity=".35"');bust(-14,-18,86,'#c9452f','#2d3340','#4a3426',SKIN[1],neck='#f0c14b',hat='wool',hatc='#2f6a8f',arms=[(FW,None),(HOLDR,None)]);L('M20 -58L100 -112','#6b4a2c',3);L('M100 -112V-6','#fff',1.4);Z();rowboat(664,740,1.1,'#2f6fb5','#fff')
G(800,690,.8);bust(-26,-6,74,'#e8b23a','#2d3340','#2b2320',SKIN[2],hat='wool',hatc='#c9452f',arms=[(FW,None)]);bust(30,-6,74,'#3f8a5a','#2d3340','#8a5a2c',SKIN[0],hat='wool',hatc='#e0702f',arms=[(FW,None)]);P('M-84 -16Q0 -2 84 -16Q60 10 0 10T-84 -16Z','#d9562f');P('M-84 -16Q0 -2 84 -16L74 -8Q0 6 -74 -8Z','#fff','opacity=".5"');[L(f'M{x-20} -52L{x+34} 14','#6b4a2c',3.4) for x in(8,62)];Z()
[duck(x,y,s,f) for x,y,s,f in((478,686,.8,1),(526,704,.72,1),(424,722,.75,1))]
def heron(x,y,s,f=1):G(x,y,s,f);L('M-4 -44V0M8 -44V0','#8a7a50',3);P('M-36 -48Q-20 -78 14 -70L22 -56Q6 -40 -18 -42Z','#9aaab8');P('M-40 -44Q-14 -66 4 -56Q-10 -42 -40 -44Z','#5f7084');L('M16 -64Q34 -76 22 -96T30 -116','#dfe5ea',8);C(31,-118,7.5,'#eef2f5');P('M37 -121L66 -114L37 -114Z','#e0a52a');L('M26 -122Q12 -126 4 -118','#2b2f3a',3);C(33,-119,1.7,'#111');Z()
# our bank: stony path, friends with coats and a camera, picnic wall, golden poplar in front
P('M0 800Q160 740 340 790Q520 850 900 842V900H0Z','#8f8a44');P('M0 830Q170 776 340 818Q520 868 900 862V900H0Z','#c9a864');[rock(x,y,q,c) for x,y,q,c in((372,812,22,'#a5937a'),(414,824,15,'#8f7f68'),(560,846,20,'#a08e74'),(596,852,13,'#c2b49c'),(716,850,18,'#8f7f68'))]
heron(516,846,.86);tufts(0,360,792,830,20,('#8f9a3f','#c4b255','#6f8a3a'));tufts(440,900,840,870,22,('#8f9a3f','#c4b255','#6f8a3a'))
G(66,842,1);P('M-9 0Q-4 -60 -7 -120H7Q5 -60 11 0Z','#7a6048');Z();[bush(x,y,q,*c) for x,y,q,c in((66,730,48,('#b5752a','#d9a03a','#f3cf62')),(40,690,36,('#a5552f','#d9a03a','#f7dc7a')),(92,676,36,('#b5752a','#e0aa40','#f7dc7a')),(66,636,30,('#c08a2f','#e8b84a','#fbe58a')))]
person(196,880,156,'#8a4a8f','#3f4a5f','#8a5a2c',SKIN[0],neck='#f0c14b',hat='wool',hatc='#d9562f',arms=[(HIP,None),(UPR,None)])
person(270,884,166,'#3f6a4f','#4a4238','#4a3426',SKIN[1],neck='#c9452f',hat='flat',arms=[(HOLD,None),(HOLDR,None)]);G(270,884,166/150);R(-13,-99,26,17,'#2b2b33','rx="3"');C(0,-90,6,'#6f8aa0');Z()
dog(352,884,.86,'#e6d2ab','#a5794a');basket(442,890,.9,'chestnuts');litter(20,900,846,896,34,1.5);pile(98,890,.8);blowing(6,110,420,690,800,1)
pumpkin(816,888,1.0);robin(716,832,1.15,-1)
