# from the photo: up the cobbled village street to the castle: fat round towers joined by short walls, ochre plaster, mouldings all round, two stone knots over the door, small cone roof on the right tower; white houses, tiled roofs and white chimneys in front
skyf('fallgold',711,600);GR='grass';SK=2;GREEN=.0
lowsun(92,150,42);fc(250,64,.6);fc(700,56,.66);fc(806,120,.4);birds((392,52,1.3),(432,78,1.1),(520,60,1));vee(150,40,1.05,9);birds((196,232,1.1),(158,262,.9));mist(110,318,190,.5,'#fff3e0');fc(60,372,.4);starlings(170,372,30,40,22,5)
def hg(id,*st):A(f'<defs><linearGradient id="{id}" x2="1" y2="0">'+''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in st)+'</linearGradient></defs>')
def lerp(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def troof(a,b,c,d,n=12,m=5,cs=('#cf5f3a','#d9703f','#c2502f','#e08a58'),ln='#8f3a22',seed=1):
    """tiled roof: ridge a-b, eaves d-c"""
    r=random.Random(seed);poly((a,b,c,d),cs[0])
    for i in range(n):
        for j in range(m):
            p=lerp(lerp(a,b,i/n),lerp(d,c,i/n),j/m);q=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),j/m);s=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),(j+1)/m);t=lerp(lerp(a,b,i/n),lerp(d,c,i/n),(j+1)/m)
            P(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{s[0]:.1f} {s[1]:.1f}L{t[0]:.1f} {t[1]:.1f}Z',r.choice(cs));L(f'M{t[0]:.1f} {t[1]:.1f}L{s[0]:.1f} {s[1]:.1f}',ln,1.4,'opacity=".5"')
    for i in range(n+1):p=lerp(a,b,i/n);q=lerp(d,c,i/n);L(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}',ln,2,'opacity=".6"')
    L(f'M{a[0]} {a[1]}L{b[0]} {b[1]}','#e8a37a',4)
def rubble(ps,cs,seed=1,row=11,mortar='#6b5a48'):
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,mortar);A(f'<clipPath id="u{k}"><path d="{d}"/></clipPath><g clip-path="url(#u{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];b=min(ys)-6
    while b<max(ys)+6:
        h=row*r.uniform(.8,1.25);a=min(xs)-r.uniform(0,14)
        while a<max(xs):w=row*r.uniform(1.1,2.5);R(a,b,w-1.8,h-1.8,r.choice(cs),f'rx="{row*.32:.1f}"');a+=w
        b+=h
    Z()
# the wide plain far below, brown ploughed fields and olive groves
P('M0 486Q120 474 300 482V620H0Z','#9fb0c0');P('M0 500Q140 490 300 498V640H0Z','#b5a98a');P('M0 516Q150 506 300 514V660H0Z','#b8935f');[P(f'M{x} {y}q{w*.5} -5 {w} 0q{-w*.4} 5 {-w} 0Z',c) for x,y,w,c in((4,508,70,'#c9a86a'),(96,504,60,'#8f9a5a'),(170,510,64,'#a5703f'),(30,522,80,'#8f6a42'),(150,526,60,'#c9b06a'))];random.seed(4);[C(rnd(0,240),rnd(504,534),rnd(2,4.5),pick(('#5f7a45','#7a8a45','#4f6a40'))) for _ in range(60)]
# ---- the castle, drawn in the measures of the photo
A('<g transform="translate(185 -42) scale(.5)">')
hg('tl',(0,'#dcc190'),(.35,'#e6cd9c'),(.62,'#b8976a'),(.86,'#6f5842'),(1,'#5a4636'));hg('tm',(0,'#6f5a44'),(.12,'#a58a66'),(.45,'#cdb285'),(1,'#dcc496'));hg('tr',(0,'#d2b688'),(.4,'#e3ca98'),(.75,'#c4a272'),(1,'#8a6d4e'));hg('ts',(0,'#e6cfa2'),(1,'#c9ab7c'))
RG='#6a533c';RL='#e9d5a8'
# fourth tower peeping out at the left, behind
P('M112 480Q134 460 162 466V1200H84V1090L96 1078L104 710Z','url(#ts)');[L(d,RG,9) for d in('M106 712Q130 700 160 700','M98 926Q124 914 150 914','M88 1090Q110 1078 140 1078')]
# short wall in the middle with its battlement gaps
P('M520 372Q600 384 674 378V440H716V384Q800 390 852 380Q940 376 1030 352V1112H560Z','url(#tm)');P('M674 378V440H716V384L706 386V430H684V378Z','#5a4636')
# right tower with the low cone roof
P('M1010 356Q1120 344 1240 354L1272 364L1306 372L1310 640L1312 880L1324 890L1328 1066L1340 1078V1152Q1180 1130 1010 1112Q990 760 1010 356Z','url(#tr)');P('M1274 366L1307 374V436L1274 410Z','#6f5842')
P('M1026 348Q1080 324 1108 318H1134Q1180 326 1216 348Q1120 336 1026 348Z','#8f7a62');P('M1026 348Q1120 334 1216 348L1212 356Q1120 344 1030 356Z','#4f4032');P('M1108 320L1111 270Q1120 262 1131 270L1134 320Z','#a5805f');P('M1108 320L1111 270Q1115 265 1119 266L1118 320Z','#6f5442')
# left tower
P('M158 380Q190 364 228 360V404H252V354Q340 344 446 352V414H476V362Q520 362 556 376Q590 400 594 470L596 640L606 880L618 1080L570 1078Q560 1110 480 1130Q300 1160 126 1206V1078L134 1066L138 890L148 650Z','url(#tl)');P('M228 360V404H252V396H236V360ZM446 352V414H476V404H456V352Z','#5a4636')
# base of the left tower and the dry grass in front of the wall
P('M126 1206V1078Q300 1050 574 1076Q556 1112 480 1130Q300 1160 126 1206Z','#a98c66','opacity=".5"')
# rain streaks and patches of fallen plaster
r=random.Random(8)
for x0,x1,y0,n in((170,560,420,30),(610,1010,446,26),(1030,1290,372,20)):
    for _ in range(n):x=r.uniform(x0,x1);h=r.uniform(40,170);P(f'M{x:.0f} {y0}h{r.uniform(5,13):.0f}l-3 {h:.0f}Z','#4a3a2e','opacity=".22"')
for x,y,w,h,c in((960,560,110,90,'#a5835c'),(880,690,110,90,'#a07c55'),(1090,560,50,90,'#b08c60'),(1020,700,90,60,'#e9d9b4'),(1180,980,150,60,'#a5835c'),(1000,930,100,70,'#9f7d58'),(660,720,70,60,'#8f7252'),(300,1100,160,40,'#e6d0a5'),(350,690,170,60,'#e9d3a2'),(250,960,150,70,'#d2b17c'),(1200,460,70,110,'#d9b684'),(780,440,60,80,'#8f7658')):P(f'M{x-w*.5:.0f} {y}Q{x-w*.4:.0f} {y-h*.6:.0f} {x-w*.05:.0f} {y-h*.42:.0f}Q{x+w*.3:.0f} {y-h*.7:.0f} {x+w*.5:.0f} {y-h*.05:.0f}Q{x+w*.35:.0f} {y+h*.5:.0f} {x:.0f} {y+h*.36:.0f}Q{x-w*.4:.0f} {y+h*.5:.0f} {x-w*.5:.0f} {y}Z',c,'opacity=".55"')
# mouldings all round
for d in('M148 656Q370 618 594 656','M594 656Q720 664 850 652T1160 630Q1250 632 1310 652','M138 890Q370 858 606 888','M606 888Q760 898 1000 880Q1160 864 1324 888','M130 1078Q350 1048 576 1080','M900 1076Q1180 1058 1338 1082'):L(d,RG,13);L(d,RL,4,'transform="translate(0 -8)"')
# stone knots
def knot(x,y,s):
    G(x,y,s);L('M-6 14Q-34 -10 -18 -36Q0 -56 18 -36Q32 -10 4 14','#4f3e2f',19);L('M-6 14Q-34 -10 -18 -36Q0 -56 18 -36Q32 -10 4 14','#c9ae82',11);L('M-6 8L-24 44M4 8L26 44','#4f3e2f',19);L('M-6 8L-24 44M4 8L26 44','#c9ae82',11);R(-15,-2,30,20,'#4f3e2f','rx="8"');R(-11,2,22,12,'#dcc496','rx="5"');Z()
knot(714,656,.92);knot(724,896,.74)
# openings
def op(x,y,w,h,c='#3a2c26',fr='#e2cfa5'):R(x-6,y-6,w+12,h+12,fr,'opacity=".7"');R(x,y,w,h,c);P(f'M{x} {y}h{w}l{-w*.25} {h*.3}H{x+w*.2}Z','#1f1714','opacity=".6"')
for a in((204,494,34,44),(192,812,44,34),(458,812,44,38),(186,1008,36,24),(322,1122,50,28),(884,570,28,40),(884,808,24,36),(994,768,54,24),(1164,934,46,24),(1270,486,20,44),(1276,712,20,40)):op(*a)
R(510,494,30,56,'#2f241f')
for x,y,w,h in((756,548,60,66),(690,778,56,66)):op(x,y,w,h,'#4a2f28');L(f'M{x+w/2} {y}v{h}M{x} {y+h/2}h{w}','#8a5a48',4)
R(676,952,122,112,'#8f7658');R(688,964,98,100,'#5a3a2c');[L(f'M{x} 964v100','#3a241b',3) for x in range(700,786,14)];L('M737 964v100','#2b1a14',5);C(728,1016,4,'#d9b25a');C(746,1016,4,'#d9b25a');P('M862 1062V990Q884 954 910 990V1062Z','#e2cfa5');P('M868 1062V994Q885 966 904 994V1062Z','#4f342a');L('M886 978V1062','#2b1a14',3)
rr=random.Random(3);[R(x,y,w,13,c,'rx="4"') for y in range(918,1040,17) for x,w,c in[(q+rr.uniform(-4,4),rr.uniform(24,38),rr.choice(('#8a6f52','#a58a68','#6b533c','#c2a57c'))) for q in range(int(440+abs(y-980)*.35),int(560-abs(y-980)*.3),36)]]
pigeon(420,866,1.15);pigeon(474,868,1.15,-1,'#e8ecf0');[bush(x,y,q,*c) for x,y,q,c in((520,1072,34,('#8f2f28','#c4452f','#e8764a')),(566,1040,28,('#b5552f','#dd7f35','#f5a955')),(590,1000,20,('#8f2f28','#c4452f','#e8764a')),(470,1086,24,('#7a7a3a','#a09a45','#c9b85a')))]
# paved way up to the door
P('M580 1078L934 1080L990 1118L590 1126Z','#a5a28a');[L(d,'#7a7868',4) for d in('M588 1102L960 1098','M650 1078L666 1124','M730 1078L752 1122','M810 1080L842 1122','M880 1080L920 1120')]
Z()
# hill of dry grass under the walls
R(0,600,900,300,'#a08a5a');GP('M0 560Q120 540 236 560Q330 540 470 522Q640 516 860 532L900 540V760H0Z','#c2a95c','#8f8a45');tufts(240,900,540,600,46,('#b0963f','#d9c676','#8f9a4a','#a5823f'));[bush(x,y,q,*c) for x,y,q,c in((716,560,13,('#6f7a3a','#8f9a45','#b5b05a')),(760,566,17,('#a5552f','#c9703a','#e09a55')),(806,556,13,('#7a7a3a','#a09a45','#c9b85a')),(850,566,18,('#6f7a3a','#8f9a45','#b5b05a')),(884,552,12,('#b5832f','#d9a83f','#f0ca66')))]
# two walkers under the tower
person(268,556,44,'#c9452f','#2f3a50','#4a3426');person(290,558,42,'#2f6a8f','#4a3a30','#b9b4ad',hat='flat')
# church tower with pyramid roof, houses down the slope at the left
WH=('#fdfaf2','#d5dbe4','#e9e6dc')
cyp(14,560,62);cyp(150,548,50);R(48,452,60,104,WH[0]);R(48,452,17,104,WH[1]);P('M42 454L78 424L114 454Z','#b5673f');P('M42 454L78 424L72 454Z','#8f4a2c');R(42,452,72,5,'#8f4a2c');round_arch(74,462,16,24,'#4a3a34');C(82,476,4.5,'#d9a53a');random.seed(12)
[cot(x,y,w,h,'#fdfaf2','#cf5f3a') for x,y,w,h in((106,566,44,34),(-8,584,50,36),(40,590,54,38),(150,574,40,30))];R(58,540,9,16,'#fff');R(166,532,8,16,'#fff');smoke(170,530,70,14,.45,seed=2)
# the street of beaten earth and cobbles
GP('M262 566H312Q330 620 366 700L470 900H196Q236 780 246 690Z','#cbb08a','#a88a66');P('M262 566H286Q276 690 262 760L236 900H196Q236 780 246 690Z','#5f5048','opacity=".33"');r=random.Random(2)
for i in range(120):t=r.random()**.8;y=580+t*312;a=262-60*t*t;b=316+150*t;x=r.uniform(a,b-14);w=(5+15*t);R(x,y,w,w*.42,r.choice(('#b89c78','#d9c3a0','#9f8464','#c4a886')),'rx="3"')
# left houses along the street: big white gable, its wall in shade, roofs
poly([(226,612),(264,570),(264,640),(240,742),(226,752)],WH[1]);troof((130,604),(226,604),(262,570),(176,570),8,3)
P('M20 730V652L128 598L228 640V752Z',WH[0]);P('M20 730V652L40 642V734Z',WH[1]);L('M14 656L128 596L232 642','#c2502f',9);L('M14 652L128 592L232 638','#e08a58',3.5);R(66,662,24,28,'#7a4a32');R(70,666,16,20,'#41608a');L('M78 666v20M70 676h16','#fff',2);P('M150 700V648L163 632L176 648V712Z',WH[2]);P('M150 700V648L163 632V706Z',WH[1]);R(146,646,34,5,'#fff')
# grape vine climbing over the wall, yellow and red
KK=len(o);r=random.Random(6);L('M214 760Q190 720 120 706T18 720','#6d4c38',6)
for i in range(74):t=i/74;x=226-218*t+r.uniform(-12,12);y=742-26*math.sin(t*3.1)+r.uniform(-24,20);leaf(x,y,r.uniform(1.15,1.8),r.choice(('#c9553a','#d9822b','#e8b23a','#b5452f','#e0a83a','#a9a03f')),r.uniform(-60,60),'maple')
KEEP.append((KK,len(o)))
# ruin wall with the tile picture of a saint, roof in the corner
P('M66 900V772L148 742L232 776V900Z','#efe4d2');rubble([(70,776),(148,748),(228,780),(228,832),(70,826)],('#c98f74','#b57a5f','#d9a588','#a5684f','#c2856a'),3,10,'#7a5242');L('M62 774L148 740L236 778','#a5623f',7);R(128,768,44,56,'#5f5a60');R(133,773,34,46,'#fdfaf2');P('M138 819V794Q138 778 150 778Q162 778 162 794V819Z','#8fb6ef');P('M143 819Q142 800 150 796Q158 800 157 819Z','#1f4fbf');C(150,790,5,'#e8b48c');C(150,790,8,'none','stroke="#f4b41a" stroke-width="2"');R(184,846,26,54,'#4f7f9a');L('M197 846V900','#36607a',2.4);R(180,842,34,5,'#fff')
troof((-20,806),(70,768),(128,842),(-20,900),9,5,seed=4);P('M-4 906L128 842V906Z',WH[0]);P('M70 906L128 842V906Z',WH[1]);L('M-6 902L130 838','#e08a58',7)
# right side: white house with the orange roof edge, lower annex with red dado, tiled roofs, chimneys
troof((470,606),(606,562),(640,588),(404,664),14,3,('#a5603f','#b56b45','#8f5236','#c27a52'),'#6f3a24',5);P('M476 604V570L484 560L492 570V600Z',WH[0]);P('M476 604V570L484 560V602Z',WH[1]);P('M416 652V604L428 588L440 604V646Z',WH[0]);P('M416 652V604L428 588V648Z',WH[1]);R(412,602,32,5,'#fff');R(522,566,38,24,WH[0]);P('M522 566Q541 554 560 566Z',WH[0])
poly([(392,672),(634,592),(634,792),(392,800)],WH[0]);poly([(606,602),(634,592),(634,792),(606,794)],WH[1]);L('M388 672L638 588','#c2502f',10);L('M388 667L638 583','#e89a68',4);win(540,656,30,38,'#fff','#41608a','#2f6a4f');L('M428 706H600','#c5ccd8',1.6)
poly([(384,752),(502,716),(502,834),(392,840)],'#fffdf6');poly([(388,804),(502,796),(502,834),(392,842)],'#b5603f');L('M380 752L506 712','#c2502f',10);L('M380 747L506 707','#e89a68',4);R(426,782,30,22,'#5a5f68');[L(f'M{x} 782v22','#cfd6d9',2) for x in(434,441,448)];poly([(502,740),(560,730),(560,832),(502,834)],'#e3ddd0');poly([(502,796),(560,792),(560,832),(502,834)],'#9a4a30');R(518,764,28,70,'#6b4630');L('M532 764v70','#4a2f22',2)
troof((744,612),(900,612),(912,660),(724,660),13,3,seed=7);R(744,604,170,8,'#fff');R(724,658,190,30,WH[0]);R(724,658,190,5,'#8f3a22')
P('M676 640V560L690 542L704 560V640Z',WH[0]);P('M676 640V560L690 542V640Z',WH[1]);R(671,558,38,6,'#fff')
# olive trees and the persimmon tree full of fruit
GP('M560 720Q700 670 900 690V900H500Z','#a59a4a','#7f7a38');olive(862,752,1.05);olive(596,848,.9)
KK=len(o);P('M664 830Q672 770 662 730L632 700L640 694L668 716L672 672L682 672L684 716L716 688L724 696L690 734Q684 780 698 830Z','#6d5648');[bush(x,y,q,'#b5552f','#dd7f35','#f0a04a') for x,y,q in((626,690,30),(724,684,32),(676,654,40),(660,706,24),(704,712,24))]
for x,y in((606,690),(630,708),(640,670),(662,640),(690,634),(676,672),(708,660),(738,672),(726,700),(700,694),(652,700),(676,712),(748,694),(616,672)):C(x,y,9.5,'#e8622a');C(x-2.5,y-3,3.2,'#ffb27a');P(f'M{x-6} {y-7}L{x} {y-11}L{x+6} {y-7}L{x} {y-4}Z','#6f7a35')
KEEP.append((KK,len(o)))
# the big white chimney and the roof of our own house, with a cat; smoke
troof((640,846),(910,742),(960,850),(560,930),13,5,seed=9)
P('M716 900L722 852V716H838V846L852 900Z',WH[0]);P('M716 900L722 852V716H762V850L758 900Z',WH[1]);L('M722 852H838','#c5ccd8',3);R(708,704,144,14,'#fff');R(708,716,144,4,'#b9c0cc');P('M722 704Q732 690 734 668H826Q828 690 838 704Z',WH[0]);P('M722 704Q732 690 734 668H764Q760 690 758 704Z',WH[1]);[R(738+i*16,694,9,10,'#4a3f3a') for i in range(6)];[P(f'M{734+i*15.4:.1f} 668q7.7 -14 15.4 0Z',('#d9703f','#c2502f')[i%2]) for i in range(6)];smoke(780,650,200,34,.5,seed=4)
cat(646,874,.86,'#e08a3a','#b9682a')
# up the street: donkey with firewood, village people in coats
G(290,694,1);horse(0,0,.62,'#9a8f85','#5a5048');[L(f'M{-26+i*5} {-60+(i%3)*4}L{8+i*5} {-68+(i%3)*4}',c,5) for i,c in enumerate(('#7a4f30','#a5703a','#8d5a36','#6b3f26','#a5703a'))];P('M40 -84L36 -100L46 -88ZM46 -86L50 -101L53 -85Z','#9a8f85');Z();person(372,706,84,'#6d5a48','#3a3a40','#b9b4ad',SKIN[1],hat='wide',arms=[(FWL,None),(HIPR,None)],neck='#c9452f')
litter(200,470,800,896,26,1.6);litter(536,610,800,860,12,1.5);person(286,884,162,'#8a3f5a','#4a3a4a','#d8d4cc',SKIN[0],skirt=True,bun=True,neck='#e8b23a',arms=[(HOLD,None),(DNR,None)]);person(366,890,168,'#3f6a4f','#4a3a30','#8d8780',SKIN[1],hat='flat',neck='#c9452f',arms=[(HOLD,None),(UPR,None)]);basket(328,892,.72,'mushrooms');dog(436,892,.72,'#4a3a34','#2b2320',-1)
shroom(560,884,.9);shroom(584,890,.7,'#c9452f',True);rubble([(470,850),(556,850),(556,866),(470,868)],('#b5a08a','#9a8672','#c9b69a'),5,9);blowing(5,300,560,24,110,1.3);robin(516,850,.9,-1)
