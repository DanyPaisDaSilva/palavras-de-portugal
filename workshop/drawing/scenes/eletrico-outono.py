# from the photo: tram 28 on the curve at Portas do Sol, red house at the left, São Vicente de Fora with its two towers behind; a rainy autumn day with wet cobbles and umbrellas
skyf('rainy',311,620);GR='floor';SK=2
fc(520,70,.62);pc(690,120,.5,'#eef2f2','#b9c6cc');fc(850,64,.6);pc(600,196,.44,'#eef2f2','#b9c6cc');birds((560,150,1.2),(596,168,1),(776,128,.9))
# São Vicente de Fora: two bell towers with domes and lanterns, the long monastery at the right
S=('#e9dfcb','#c4b699','#f8f1e0');H='#6b665f'
def svt(x):
    R(x-24,250,48,64,S[0]);R(x-24,250,15,64,S[1]);R(x-28,246,56,7,S[2]);R(x-28,312,56,7,S[2]);[round_arch(x-15+i*18,262,12,34,H) for i in(0,1)];[pin(x+a,248,20,6) for a in(-25,25)]
    P(f'M{x-19} 246Q{x-22} 224 {x-9} 216H{x+9}Q{x+22} 224 {x+19} 246Z',S[0]);P(f'M{x-19} 246Q{x-22} 224 {x-9} 216H{x-4}Q{x-10} 226 {x-8} 246Z',S[1]);R(x-9,194,18,24,S[0]);R(x-9,194,6,24,S[1]);R(x-3,199,6,15,H);R(x-11,191,22,5,S[2]);P(f'M{x-9} 192Q{x-6} 178 {x} 172Q{x+6} 178 {x+9} 192Z',S[0]);L(f'M{x} 173v-12M{x-4} 166h8',H,2)
R(690,318,150,100,S[0]);R(690,318,20,100,S[1]);R(686,314,158,7,S[2]);[R(x,320,6,96,S[2]) for x in(712,744,786,832)];[(round_arch(x,330,15,30,H),R(x,372,15,24,H)) for x in(722,758,803)];svt(716);svt(812)
R(840,330,60,100,'#f3ecdd');P('M836 334L852 306H900V334Z','#7f868c');[win(850+i*24,346+j*34,11,18,S[1]) for i in(0,1) for j in(0,1)];[pin(850+i*16,308,18,5) for i in range(4)]
# white houses with red roofs going down the hill
for x,y,w,h,c in((640,470,60,96,'#fffaf0'),(690,452,54,70,'#f6ead8'),(742,462,70,74,'#fffaf0'),(806,456,52,62,'#f9e3cf'),(852,466,60,76,'#fffaf0'),(664,520,66,60,'#fbf0dd'),(724,520,60,50,'#fffaf0')):cot(x,y,w,h,c,'#cf5a3a')
# kiosk of the square and its white sunshades, a street lamp
R(782,470,104,92,'#33413c');P('M772 474L796 452H872L896 474Z','#6b4a3a');P('M798 454Q800 428 834 424Q868 428 870 454Z','#4a5a55');C(834,422,5,'#33413c');R(792,482,84,34,'#ffdf9a');[R(800+i*20,492,12,24,c) for i,c in enumerate(('#c9452f','#7a4a2c','#3f7a52','#e0a83a'))];R(788,516,94,8,'#8d5a36')
P('M700 520L744 492L788 520Z','#fffaf0');P('M700 520L744 492L738 520Z','#d9cfba');R(742,518,4,48,'#8a8378')
GP('M640 560H900V640H640Z','#cfc6b4','#bdb3a0')
with evergreen():R(679,236,11,346,'#3f7a5a');R(679,236,4,346,'#2f5f45');R(675,232,19,8,'#2f5f45');R(674,574,21,10,'#2f5f45')
ft(884,594,1.02,'gold')
# the red house: stone frames, iron balconies with flowers, green grille
R(0,0,300,900,'#b0483c');R(0,0,300,900,'#8f352c','opacity=".18"');[P(f'M{x} {y}q{w*.5} {-w*.3} {w} 0t{-w*.2} {w*.5}t{-w*.7} {-w*.1}Z','#c9695a','opacity=".55"') for x,y,w in((20,150,50),(150,20,60),(200,170,44),(96,96,36))];R(300,0,110,620,'#dc9488');R(300,0,16,620,'#e9d3c0');P('M410 0V560L424 566V0Z','#a86a60')
def bal(x,y,w,h,fl):
    R(x-8,y-8,w+16,h+10,'#ead9c4');R(x,y,w,h,'#3f5568');R(x+w/2-2.5,y,5,h,'#fffaf0');[R(x,y+h*k,w,3,'#fffaf0') for k in(.3,.62)];R(x,y,w,3,'#fffaf0');P(f'M{x} {y}H{x+w*.45}L{x} {y+h*.5}Z','#fff','opacity=".15"')
    R(x-18,y+h,w+36,8,'#d9c5ac');R(x-16,y+h-36,w+32,4,'#2f3a38');[R(x-15+i*8,y+h-34,2.6,34,'#2f3a38') for i in range(int((w+32)/8))]
    for i in range(3):a=x+w*(.1+.4*i);P(f'M{a-10} {y+h-46}h20l-4 14h-12Z','#c5684a');bush(a,y+h-52,11,*fl);[C(a+rnd(-10,10),y+h-54+rnd(-7,7),3,pick(('#f4b41a','#e8743b','#fff'))) for _ in range(6)]
FL=('#8a6a2a','#b5892f','#d9b84a')
bal(36,24,62,112,FL);bal(176,24,62,112,('#a5452f','#c9652f','#e0a04a'))
[(R(x-6,y-6,w+12,h+12,'#fff3e2'),R(x,y,w,h,'#41586a'),R(x+w/2-1.5,y,3,h,'#fffaf0'),R(x,y+h*.4,w,3,'#fffaf0'),R(x-10,y+h+6,w+20,6,'#c9b49a')) for x,y,w,h in((336,18,44,72),(336,130,44,66))]
R(330,96,58,4,'#2f3a38');[R(331+i*8,96,2.4,-0+26,'#2f3a38') for i in range(8)];R(326,120,66,5,'#d9c5ac')
# washing between the windows, brought in when it rains: only two dishcloths left
L('M112 40H164','#e9e0d0',2);P('M118 40h18v30q-9 4 -18 0Z','#fff6e2');R(118,52,18,5,'#2c7fd0');P('M142 40h18v26q-9 4 -18 0Z','#e0a83a')
G(434,150,.9);L('M-22 -30Q0 -34 14 -18','#2f3a38',5);P('M0 -16L4 26H28L32 -16Z','#ffe9a8');P('M-2 -18L6 -34H26L34 -18Z','#2f3a38');R(2,24,28,6,'#2f3a38');L('M16 -34v-10M16 -16v40','#2f3a38',2.6);Z()
# pavement at the left and wet cobbles with the curved rails
CB=('#8f9298','#7b7f87','#a3a6aa','#6d717a','#9a958f')
R(0,590,900,310,'#565a63');y=594;h=8
while y<900:
    x=-rnd(0,20);w=h*1.75
    while x<900:q=w*rnd(.8,1.15);R(x,y,q-2.4,h-2.2,pick(CB),f'rx="{h*.22:.1f}"');x+=q
    y+=h;h*=1.075
for _ in range(36):x,y=rnd(0,880),rnd(610,890);R(x,y,rnd(16,44)*(y/760),3,'#dfeaf0','rx="1.5" opacity=".55"')
P('M0 700L36 690L40 900H0Z','#d9d0be');[L(f'M{rnd(0,20):.0f} {y}h{rnd(8,14):.0f}','#a59c8a',2) for y in range(710,900,14)];L('M37 690L42 900','#f3ecdd',6)
def rail(d):L(d,'#4a4e57',10);L(d,'#e6eef2',4)
rail('M330 778Q190 826 44 874');rail('M150 786Q100 806 44 824');rail('M330 910Q640 800 764 700Q832 640 742 606');rail('M470 910Q730 812 834 706Q900 632 800 598')
P('M640 570H900V612Q800 580 640 588Z','#cfc6b4');L('M640 590Q800 582 900 616','#f3ecdd',6)
# people at the stop with umbrellas and coats
for x,y,h,t,l,um,f in((716,592,74,'#2f5f7a','#3a3f4f','#c9452f',1),(752,598,78,'#7a4a6a','#2d3340',None,1),(784,598,80,'#e0a83a','#4a3a30','#2f7a7a',1),(826,606,84,'#3f5a4a','#3a3f4f',None,1),(868,614,88,'#a5452f','#2d3340','#e0a83a',-1)):
    person(x,y,h,t,l,pick(('#4a3426','#8a5a2c','#2b2320')),pick(SKIN),neck=pick(WARM),hat=None if um else 'wool',arms=[(UPR,None),(DN,None)] if um else [(HOLD,None),(HIPR,None)],f=f)
    if um:umbrella(x+f*36*h/150,y-146*h/150,.52*h/80,um,'#fff6e2')
# ---- the tram in the measures of the photo
YL=('#eeac1b','#b97d0f','#ffc84a');WT=('#f6f0e2','#cfc6b4','#fffdf6');GY=('#8f9c93','#65716a','#b5c0b5');WD='#9a4a22';WD2='#c46a34';GL='#3a4752';MR='#5a1f22'
P('M36 786L330 794L330 838L660 700V676L330 760Z','#e8a91c','opacity=".28"');P('M40 770H320L330 830Q180 846 44 826Z','#3a3d45','opacity=".55"');P('M320 740L650 640V676L330 800Z','#33363e','opacity=".6"')
A('<g transform="translate(8 172) scale(.46)">')
# under the floor: dark frame, wheels
P('M684 1100L1390 980V1040L1040 1130L700 1210Z','#2b2426');[(C(x,y,r,'#1f1d20'),C(x,y,r*.62,'#5d5f66'),C(x,y,r*.24,'#2b2b30')) for x,y,r in((800,1160,46),(930,1130,40),(1220,1060,34),(1310,1040,30))];P('M690 1110L1040 1062V1100L690 1160Z',MR)
# yellow side and the white band above it
P('M862 800L1402 790L1396 994L905 1102L862 1096Z',YL[0]);P('M862 800L905 799V1102L862 1096Z',YL[1]);L('M916 944L1392 884','#8a5a0a',5);[L(f'M{x} {796}V{y}',YL[1],4) for x,y in((1130,1050),(1275,1018))];P('M905 1080L1396 976V994L905 1102Z',YL[1],'opacity=".7"')
P('M688 306L1408 530L1402 792L862 806V420L692 402Z',WT[0]);P('M862 420L934 440V804L862 806Z',WT[1],'opacity=".6"');L('M700 404L920 424L1404 556',WT[1],6);L('M864 806L1402 792',WT[2],9)
SKP=('#e8b48c','#d99a70','#c98f6b','#e8b48c','#d99a70','#c98f6b');CT=('#c9452f','#2f6a8f','#e0a83a','#6a4a7a','#3f7a52','#a5452f')
for i,(x0,x1,y0,m) in enumerate(((948,1032,452,566),(1045,1118,476,578),(1133,1196,494,588),(1205,1263,510,598),(1272,1323,526,608),(1332,1377,538,616))):
    w=x1-x0;P(f'M{x0} 780V{y0+14}Q{(x0+x1)/2} {y0-12} {x1} {y0+18}V778Z',WD);P(f'M{x0+9} 762V{y0+24}Q{(x0+x1)/2} {y0+2} {x1-8} {y0+28}V760Z',GL);P(f'M{x0+9} {m-26}V{y0+24}Q{(x0+x1)/2} {y0+2} {x1-8} {y0+28}V{m-20}Z','#ffdc93')
    c=(x0+x1)/2+3;R(c-w*.27,700,w*.54,62,CT[i],'rx="12"');C(c,680,w*.2,SKP[i]);P(f'M{c-w*.21} 680Q{c-w*.24} {680-w*.28} {c} {680-w*.28}Q{c+w*.24} {680-w*.28} {c+w*.21} 680Q{c} {680-w*.16} {c-w*.21} 680Z',('#4a3426','#8a5a2c','#2b2320')[i%3]);R(x0,m-22,w,11,WD2);R(x0+w*.5-0,0,0,0,WD)
C(1376,836,17,'#fffdf6');C(1376,836,10,'#6d5a48')
# the folding door
P('M698 402L862 420V1098L700 1096Z','#2b2426');[(P(f'M{a} {b}L{c} {b+6}V1086L{a} 1090Z',YL[0]),P(f'M{a} {b}L{c} {b+6}V752H{a}Z',WT[0]),R(a+5,b+22,c-a-10,280,WD),R(a+13,b+34,c-a-26,256,GL),R(a+13,b+34,c-a-26,56,'#ffdc93'),R(a+10,790,c-a-20,230,'#5a3a14'),R(a+15,796,c-a-30,218,GL)) for a,b,c in((704,418,774),(786,426,842))];L('M848 440V1090','#d9d2c4',7)
# rounded front: white window band, yellow apron, lip, dark red bumper and slatted guard
P('M60 326Q300 284 700 310V768Q300 778 72 768Z',WT[0]);P('M60 326Q90 318 120 314L128 770L72 768Z',WT[1],'opacity=".7"');P('M72 768Q300 780 702 766L700 1062Q300 1076 70 1054Z',YL[0]);P('M72 768L150 773L146 1064L70 1054Z',YL[1],'opacity=".8"');P('M560 773L650 769V1066L560 1069Z',YL[2],'opacity=".5"');L('M70 768Q300 780 704 766',MR,7)
P('M70 1052Q300 1076 700 1060L684 1160Q300 1172 52 1144Z',YL[2]);P('M70 1052L140 1060L126 1154L52 1144Z',YL[0]);P('M52 1144Q300 1172 686 1158V1194Q300 1216 58 1198Z',MR);P('M52 1144Q300 1172 686 1158V1168Q300 1182 54 1156Z','#7a2c2e');[C(x,1182,6,'#3a1215') for x in(120,300,450,620)]
[P(f'M{94-i*8} {1216+i*27}L{440+i*12} {1218+i*28}L{444+i*12} {1234+i*28}L{90-i*8} {1232+i*27}Z',MR if i%2 else '#7a2c2e') for i in range(5)];[L(f'M{x0} 1212L{x1} 1346','#3a1215',9) for x0,x1 in((110,74),(270,272),(430,476))]
# front windows in their wooden frames, the driver
def fw(d,g,lit):P(d,WD);P(g,GL);P(lit,'#ffdc93')
fw('M76 746V410Q100 388 146 384V748Z','M88 730V418Q108 402 136 398V732Z','M88 480V418Q108 402 136 398V476Z')
fw('M172 746V388Q270 358 380 374V744Z','M188 726V400Q270 376 364 388V724Z','M188 462V400Q270 376 364 388V456Z')
fw('M410 742V376Q530 356 662 380V740Z','M428 720V392Q530 374 646 394V718Z','M428 452V392Q530 374 646 394V450Z');R(410,446,252,13,WD2);L('M546 460V720','#7a858c',4)
C(500,560,40,SKIN[1]);P('M452 552Q452 506 500 506Q548 506 548 552Q520 540 500 541T452 552Z','#24324a');R(446,546,108,11,'#17233a','rx="5"');C(486,566,5,'#2b2320');C(515,566,5,'#2b2320');L('M486 584Q500 594 516 584','#9c4a3a',5);P('M432 720Q436 618 500 608Q566 618 570 720Z','#24324a');L('M560 690Q590 676 604 700','#24324a',26);C(606,702,14,SKIN[1]);L('M250 400Q236 540 214 700','#1f1d20',6);R(290,480,60,90,'#6d7f8a','opacity=".5"');C(262,610,30,SKIN[0]);P('M226 606Q226 570 262 570Q298 570 298 606Q262 588 226 606Z','#8a5a2c');P('M208 724Q212 656 262 648Q314 656 318 724Z','#a5452f')
R(196,318,130,32,WT[2],'rx="4"');A('<text x="261" y="346" font-family="Arial,sans-serif" font-size="34" font-weight="700" text-anchor="middle" fill="#23365a">563</text>')
# headlights
C(263,995,50,MR);C(263,995,40,'#2b2426');C(263,995,31,'#fff6cf');C(263,995,18,'#fff');C(468,1108,26,'#4a2a1a');C(468,1108,18,'#fff6cf');E(94,1098,15,24,'#4a2a1a');E(94,1098,9,17,'#fff6cf')
# grey roof with the destination box, vents and the pole
P('M58 326Q84 236 300 186H640Q880 214 1000 286L1394 462Q1412 474 1410 532L690 308Q300 278 58 326Z',GY[0]);P('M58 326Q84 236 300 186H380Q160 236 130 312Z',GY[1],'opacity=".7"');P('M640 186Q880 214 1000 286L1394 462L1398 478L980 306Q860 240 640 212Z',GY[2]);L('M58 326Q300 278 690 308L1410 532','#4a1a1d',8);[L(d,GY[1],6) for d in('M150 280Q260 244 370 262','M396 262Q540 244 660 280','M690 280Q800 262 880 276')]
P('M650 92L820 84L856 110V212L820 222L668 200Z',GY[0]);P('M820 84L856 110V212L820 222Z',GY[1]);P('M820 232Q850 200 900 220Q944 240 942 284Z',GY[2]);[(R(x,y,30,h,'#5a5f5c'),R(x-4,y-6,38,8,'#3f4442')) for x,y,h in((950,196,76),(1026,226,76))];P('M1080 318L1240 330V360L1130 356Z',GY[1]);P('M1200 372Q1250 346 1292 402Z',GY[2]);P('M1262 356L1354 350V436L1290 408Z',GY[1])
L('M700 60Q900 110 1010 150L1126 196M860 128H1010L1060 180','#4a2024',12);L('M960 210L1012 128L1130 -330','#2f3338',11)
P('M124 92L616 50Q650 52 676 92L680 212H598L590 166L156 196V240H124Z',GY[0]);P('M616 50Q650 52 676 92L680 212H640Z',GY[1]);P('M146 104L432 82V164L146 184Z','#22201f');P('M448 80L592 70V154L448 164Z','#22201f');[R(x,176,18,26,'#22201f') for x in(628,652)]
A('<text transform="translate(289 154) rotate(-4.2)" font-family="Arial,sans-serif" font-size="47" font-weight="700" text-anchor="middle" fill="#fff" textLength="262" lengthAdjust="spacingAndGlyphs">PRAZERES</text><text transform="translate(521 141) rotate(-4)" font-family="Arial,sans-serif" font-size="66" font-weight="700" text-anchor="middle" fill="#fff">28</text>')
Z()
# overhead wires
W='#3f454d';[L(d,W,2.2) for d in('M424 60Q600 84 900 30','M528 22Q620 150 684 244','M410 116Q560 160 684 240L900 176','M684 244Q800 150 900 100','M528 22L900 -20','M560 72L700 -10','M620 164L900 230')];[C(x,y,3.4,W) for x,y in((528,22),(560,72),(620,164),(684,244),(780,166),(800,42))]
# in front: lady with a red umbrella on the pavement, a child in a raincoat jumping into a puddle
GP('M900 720Q820 800 780 900H900Z','#e3dac8','#cfc5b2');L('M900 716Q816 798 774 904','#f6efe0',8);[L(f'M{x} {y}h12','#a59c8a',2.4) for x,y in((860,790),(880,770),(840,830),(870,850),(820,880),(850,884),(886,812))]
puddle(560,862,84,'#c2d6e0');puddle(236,872,70,'#c2d6e0')
litter(60,860,640,894,40,1.5)
person(846,882,196,'#a8794e','#3a3f4f','#6b3f22',SKIN[0],neck='#c9452f',arms=[(HOLD,None),(DNR,None)],hat='wool',hatc='#2f6a8f');G(884,790,1,1,8);L('M0 -28V52','#4a3a30',4);P('M-3 -20Q-12 20 0 56Q12 20 3 -20Z','#3f7a52');L('M0 -28q0 -12 10 -10','#8d5a36',5);Z()
person(700,874,128,'#f4c02a','#2f6a8f','#4a3426',SKIN[1],hat='wool',hatc='#c9452f',arms=[(HIP,None),(UPR,None)]);umbrella(731,749,.95,'#c9301f','#f3d9a4',8);[R(700+a*.85-6,858,13,14,'#c9301f','rx="3"') for a in(-10,12)]
pigeon(420,872,1.2);pigeon(476,884,1.1,-1,'#e8ecf0');pigeon(120,880,1.15)
rain(60,560,4)
