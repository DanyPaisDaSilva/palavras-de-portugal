# from the photos: seen from the castle wall: square crenellated keep of brown schist with granite corners and flag, plastered ruin and arched gate at the left, long stair on the dark wall, white village with red roofs along the ridge, white clock tower, big church; the Alqueva lake with its peninsulas below
skyf('fall',721,420);GR='floor';SK=2;GREEN=.0
lowsun(560,86,42);fc(70,60,.62);fc(414,128,.5);fc(800,72,.66);fc(318,40,.46);birds((222,40,1.1),(214,86,.9),(286,92,1.2),(330,112,1),(836,140,1),(690,140,1),(716,162,.8));vee(480,40,1.1,9);starlings(720,214,46,26,24,3);fc(446,226,.42);mist(620,262,190,.55,'#fff3e0');fc(872,190,.4)
S0,X0,Y0=.93,70,81
def hill(d,c):P(d,c)
# lake and plain far below, in our own measures
P('M0 316Q120 304 250 314T520 306Q640 292 760 308T900 304V480H0Z','#8fa5bb');P('M0 326Q200 318 420 326T900 320V480H0Z','#a9ab8f')
i='lk';A(f'<defs>{grad(i,(0,"#8fc0dc"),(1,"#3f86b8"))}</defs>');P('M0 336Q90 328 200 334T430 332Q640 322 900 336V372Q700 380 560 398T330 432Q160 420 0 404Z',f'url(#{i})')
for d,c in(('M0 352Q30 342 62 350Q30 358 0 358Z','#a58a4a'),('M340 350Q400 338 470 346Q520 350 560 344Q540 360 470 358Q400 360 340 350Z','#b08a4a'),('M560 372Q640 352 700 360Q760 364 900 352V392H560Z','#b5934f'),('M330 384Q380 370 452 378Q424 392 330 394Z','#a98a4c')):P(d,c);P(d,'none','stroke="#e6cf9c" stroke-width="2.4"')
r=random.Random(3);[C(r.uniform(a,b),r.uniform(y,y+9),r.uniform(3,6),r.choice(('#5f7a45','#7a8a45','#c98a3a','#4f6a40'))) for a,b,y,n in((4,50,346,8),(380,540,344,22),(600,880,360,26),(340,440,376,14)) for _ in range(n)];[L(f'M{x} {y}q9 -5 18 0t18 0','#e4f4fa',2.2) for x,y in((16,376),(370,364),(480,376),(560,358),(400,404),(350,414))];sail(486,374,.17);sail(20,384,.2,'#f4b41a')
P('M0 396Q160 404 330 420Q420 404 560 392Q700 376 900 380V520H0Z','#c9a45a');[P(f'M{x} {y}q{w*.5} -7 {w} 0q{-w*.4} 8 {-w} 0Z',c) for x,y,w,c in((0,410,70,'#a5703f'),(350,420,70,'#b9853f'),(420,408,60,'#8f7a3a'),(0,424,60,'#d9b964'))]
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
def sch(ps,c,row=11,seed=1,sk=0,mortar='#3f342c',wx=(1.6,4.6)):
    """wall of flat dark stones inside the outline ps; sk leans the rows"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,mortar);xs=[p[0] for p in ps];ys=[p[1] for p in ps];W=max(xs)-min(xs);A(f'<clipPath id="v{k}"><path d="{d}"/></clipPath><g clip-path="url(#v{k})">');b=min(ys)-abs(sk)*W-6
    while b<max(ys)+abs(sk)*W+6:
        h=row*r.uniform(.7,1.3);a=min(xs)-r.uniform(0,30)
        while a<max(xs):w=row*r.uniform(*wx);y=b+(a-min(xs))*sk;P(f'M{a:.1f} {y:.1f}l{w-2:.1f} {(w-2)*sk:.1f}v{h-2:.1f}l{2-w:.1f} {-(w-2)*sk:.1f}Z',r.choice(c));a+=w
        b+=h
    Z()
BR=('#a87f5c','#8f6a4b','#bd9470','#9a7452','#7d5c42','#b0886a');DK=('#6b5444','#5a463a','#7d6452','#8a6f58','#66503f','#946f50');GN=('#c2b6a2','#a99c88','#d3c8b5','#b5a893')
# ---- village on its ridge
P('M440 580Q470 500 560 486Q660 468 740 452L940 470V640H440Z','#b5935a')
def gab(x,y,w,h,k=1,wall='#fdfaf2',roof='#cf5a3a',wn=1,ch=0):
    """white house: gable front and roof running away to the left (k=1) or to the right (k=-1)"""
    G(x,y,1,k);P(f'M0 0V{-h}L{w*.5} {-h-w*.22}L{w} {-h}V0Z',wall);P(f'M0 0V{-h}L{w*.18} {-h-w*.08}V0Z','#d5dbe4');P(f'M-4 {-h+2}L{w*.5} {-h-w*.25}L{w+4} {-h+2}L{w+1} {-h-3}L{w*.5} {-h-w*.32}L-1 {-h-3}Z',roof)
    for i in range(wn):R(w*(.32+i*.34),-h*.62,8,12,'#41608a')
    if ch:R(w*.68,-h-w*.36,9,20,'#fff');R(w*.66,-h-w*.37,13,4,'#fff')
    Z()
def lng(x0,y0,x1,y1,h,roof=('#cf5a3a','#a8432f'),n=3,d=16):
    """long white wall seen at a slant with its roof"""
    P(f'M{x0} {y0}V{y0-h}L{x1} {y1-h*.8:.0f}V{y1}Z','#fdfaf2');P(f'M{x0-3} {y0-h+2}L{x1+3} {y1-h*.8+2:.0f}L{x1-4} {y1-h*.8-d:.0f}L{x0+8} {y0-h-d}Z',roof[0]);[L(f'M{x0+(x1-x0)*q/9:.0f} {y0-h+(y1-h*.8-y0+h)*q/9:.0f}l6 {-d+2}',roof[1],1.6) for q in range(1,9)]
    for i in range(n):t=(i+.5)/n;R(x0+(x1-x0)*t-4,y0+(y1-y0)*t-h*(1-.2*t)*.62,8,12,'#41608a')
# church of Santa Maria da Lagoa at the right: bell tower, long nave, apse with pinnacles
R(742,446,130,42,'#f3efe6');P('M770 446L776 432H868L874 446Z','#a87a45');[L(f'M{780+i*11} 445l1 -12','#8a5f35',1.6) for i in range(9)];[C(x,434,4,'#8f8f3a') for x in(790,822,850)];[R(x,456,9,16,'#6b5a4c') for x in(796,822,848)];R(742,442,30,46,'#e3dccd')
R(750,420,26,34,'#d9cfbd');R(750,420,8,34,'#a99c88');round_arch(757,426,12,20,'#5a4a40');R(747,417,32,5,'#efe7d6');P('M751 417Q752 404 763 401Q774 404 775 417Z','#b9ad98');R(760,392,6,10,'#d9cfbd');L('M763 392v-9M759 387h8','#5a5048',2);[P(f'M{x-3} 417L{x} 406L{x+3} 417Z','#efe7d6') for x in(750,776)]
R(872,438,60,52,'#e9e2d3');R(872,438,14,52,'#b9ad98');P('M870 440Q876 424 890 422L914 424Q930 430 934 440Z','#a5563a');[(R(x-3.5,y,7,14,'#cbbfa8'),P(f'M{x-4.5} {y}L{x} {y-17}L{x+4.5} {y}Z','#b5613f')) for x,y in((874,440),(888,428),(902,424),(918,428),(930,440))];round_arch(894,452,14,24,'#6b5a4c');R(912,456,8,14,'#6b5a4c')
# white clock tower
R(611,438,18,34,'#fdfaf2');R(611,438,6,34,'#d5dbe4');P('M609 438L620 421L631 438Z','#fdfaf2');P('M609 438L620 421L618 438Z','#d5dbe4');round_arch(616,440,8,13,'#5a4a44');C(620,460,4.6,'#fff');C(620,460,4.6,'none','stroke="#5a4a44" stroke-width="1.6"')
gab(640,474,36,20,1,ch=1);gab(676,478,42,22,1);gab(716,486,54,26,1,wn=2);cyp(838,488,46);cyp(658,470,30);[C(x,y,q,c) for x,y,q,c in((700,474,8,'#d9a53f'),(660,476,7,'#c4452f'),(596,480,9,'#e0b84a'))]
gab(580,496,44,20,1);gab(556,508,58,32,1,wn=1,ch=1);lng(620,522,654,498,34,n=2);gab(452,560,64,30,1,wn=1);gab(500,556,60,36,1,ch=1);lng(556,570,640,530,40,n=4);gab(462,584,54,22,1,roof='#e07a4c');P('M548 588L640 536L668 524L678 548L650 596Z','#d9c39a');[L(f'M{x} {y}q8 -4 18 0','#a8926c',2) for x,y in((584,580),(616,570),(640,552),(600,592))]
sch([(676,540),(740,520),(792,528),(792,584),(676,580)],BR,8,4);troof=None
P('M660 520L700 494L768 500L790 524L690 528Z','#c4623c');[L(f'M{670+i*13} 525L{704+i*7} 497','#8f3f24',1.6) for i in range(9)];P('M700 552L760 540L800 552L752 566Z','#cf5a3a');P('M648 536L690 528L700 540L660 548Z','#b5603f');R(700,556,86,40,'#8f7a66');[P(f'M700 552L752 536L790 556Z','#cf5a3a')];R(724,564,10,14,'#4a3a34')
ft(772,556,.42,'orange');ft(744,602,.34,'gold');ft(664,604,.42,'red');smoke(520,502,70,16,.55,seed=3);smoke(712,454,60,12,.5,seed=5)
person(612,574,24,'#c9452f','#4a3a30');person(626,570,24,'#2f6a8f','#4a3a30')
# ---- right block of wall, pillar and opening
sch([(787,506),(870,500),(1010,514),(1012,674),(792,650)],DK,10,7,.03);sch([(800,486),(860,480),(1076,488),(1076,520),(1010,516),(870,502),(800,506)],BR,8,8);R(1012,520,48,150,'#4a3a32');P('M1012 540L1060 528V552L1012 566Z','#7d6452');sch([(976,560),(1060,556),(1060,812),(976,812)],BR,10,21);sch([(1050,498),(1076,498),(1076,800),(1050,800)],('#b5603f','#c9764f','#a5523a','#d98a63'),9,9);P('M800 540Q816 580 808 640','none','stroke="#a8967f" stroke-width="7" opacity=".7"')
# ---- long dark walls behind the stair
sch([(376,560),(470,572),(800,612),(800,660),(376,620)],BR,9,11,.09);L('M376 560L470 572L800 612','#cdb79a',6)
sch([(384,590),(980,672),(980,812),(384,812)],DK,11,12,.11);L('M388 592L980 674','#d3bf9f',9);L('M388 598L980 680','#4a3a32',3)
# ---- left wall: brown stones, brick patch, plaster of an old room, gate
sch([(60,500),(66,512),(150,520),(330,520),(330,600),(300,790),(60,790)],BR,10,13);poly([(60,520),(156,518),(152,540),(60,544)],'#b5613f');[L(d,'#8f4430',2) for d in('M60 527H154','M60 535H152')]
P('M150 524Q190 512 250 516L296 512Q322 556 320 586Q300 616 262 620L160 612Q142 570 150 524Z','#cfa389');P('M150 524Q190 512 250 516Q220 540 190 560Q160 580 156 600Q142 570 150 524Z','#e0bda3');[E(x,y,a,b,'#b5876c','opacity=".6"') for x,y,a,b in((282,540,14,9),(204,590,18,8),(296,586,9,12))];R(240,566,24,58,'#e3c9b0');R(244,570,17,54,'#3f2c26');R(150,636,30,60,'#8f6f56');R(154,640,20,50,'#3a2a24')
P('M60 790V666Q96 646 118 690V790Z','#e3cda5');[L(f'M{60+58*math.cos(a):.0f} {706-52*math.sin(a):.0f}L{60+36*math.cos(a):.0f} {706-32*math.sin(a):.0f}','#a88f68',2) for a in(.1,.45,.8,1.15,1.5)];[L(f'M96 {y}h22','#a88f68',2) for y in(716,734,752,770)];P('M60 790V682Q86 676 96 706V790Z','#4a342a');[L(f'M{x} 690V790','#2f1f18',2.4) for x in(68,78,88)];L('M60 730H96M60 764H96','#2f1f18',4)
# ---- the keep
sch([(131,284),(366,284),(384,540),(330,540),(300,514),(126,520)],BR,9,15)
sch([(366,284),(376,268),(449,298),(449,572),(384,572),(366,560)],('#8f6a4b','#7d5c42','#a5805f','#6b4e39','#987254'),9,16,.05);P('M366 284L449 300V572H384Z','#2f2018','opacity=".2"')
P('M196 470Q240 452 330 466L326 512H200Z','#c9a083','opacity=".75"');P('M160 330Q180 380 170 440Q190 400 186 340Z','#5a4436','opacity=".35"');P('M200 420Q240 430 262 410L246 450Q220 460 200 420Z','#5a4436','opacity=".3"')
def quoin(x,y0,y1,w,seed,sk=0):
    r=random.Random(seed);y=y0;i=0
    while y<y1:h=r.uniform(13,17);q=w*(1 if i%2 else .72);P(f'M{x} {y:.0f}h{q:.0f}v{h-2:.0f}h{-q:.0f}Z',r.choice(GN));y+=h;i+=1
quoin(129,284,512,30,1);[P(f'M{366-(a if i%2 else a*.7):.0f} {284+i*15}H{366+i*.9:.0f}v13H{366-(a if i%2 else a*.7):.0f}Z',pick(GN)) for a in(26,) for i in range(16)];[P(f'M{367+i*.9:.0f} {282+i*15}l{18 if i%2 else 13} 3v13l{-18 if i%2 else -13} -3Z',pick(('#a99c88','#978a76','#b5a893'))) for i in range(19)]
def mr(x,y,w,h,c,cd):R(x,y,w,h,c[0]);R(x,y,w*.3,h,cd,'opacity=".55"');[L(f'M{x} {y+q}h{w}','#5a4436',1.4,'opacity=".6"') for q in(9,18)];P(f'M{x-3} {y}L{x+w*.5} {y-8}L{x+w+3} {y}Z','#c2b6a2');P(f'M{x-3} {y}h{w+6}v3h{-w-6}Z','#7d6452')
for i,x in enumerate((131,161,192,222,253,284,316)):mr(x,266,24,24,(('#a87f5c',),('#b0886a',))[i%2],'#6b4e39')
mr(350,258,30,30,('#b5a893',),'#7d6f5c');[mr(x,y,9,22,('#8f6a4b',),'#5a4436') for x,y in((388,274),(402,278),(416,283),(428,287),(440,291))]
R(233,356,28,54,'#c2b6a2');R(238,361,19,44,'#5f7488');L('M247 361v44M238 383h19','#d9e2e6',2);bush(284,396,14,'#b5552f','#dd7f35','#f5a955');[leaf(x,y,.7,c) for x,y,c in((278,418,'#d9822b'),(292,424,'#c9553a'))];round_arch(204,480,26,36,'#33251f');L('M204 516V493A13 13 0 0 1 230 493V516','#e0d2b8',5)
L('M365 256V204','#5a5f68',3.4);P('M365 206q-10 4 -18 0t-14 6v24q8 -8 14 -4t18 -4Z','#d9362b');P('M365 206q-6 3 -12 2v24q6 0 12 -4Z','#1b8a4b');C(352,220,4,'#f4b41a')
# ---- stair up to the keep, with its own dark wall below
sch([(330,586),(352,586),(560,812),(258,812),(300,600)],DK,10,17);P('M330 586L352 586L560 812H500Z','#2f2018','opacity=".18"')
for i in range(17):t=i/16;x=346+t*196;y=574+t*228;R(x-2,y,46-t*2,7,'#ead9b8');R(x-2,y+7,46-t*2,8,'#a58c6b')
sch([(326,560),(384,560),(392,584),(340,588)],BR,8,18);[R(340+i*3,562+i*7,46,5,'#e3d0ae') for i in range(3)];L('M380 572V536Q396 524 408 552V566M388 566V534M398 566V536','#3a3f48',2.6)
[bush(x,y,q,'#8f8f3a','#b9a94a','#e0c96a') for x,y,q in((470,640,9),(640,668,10),(140,560,8),(860,640,9))];bush(740,628,16,'#8f2f28','#c4452f','#e8764a');bush(766,640,12,'#b5552f','#dd7f35','#f5a955')
Z()
# ---- courtyard of beaten earth with the old stone benches
GP('M0 654H900V900H0Z','#d9bd8c','#b3905e');P('M0 654L210 654L470 680L900 676V654Z','#5a463a','opacity=".25"')
for k,(x,y,w) in enumerate(((700,664,240),(724,686,220),(752,710,200),(784,736,180))):P(f'M{x} {y+22}Q{x+70} {y-16} 900 {y-26}V{y+4}Q{x+80} {y+12} {x+8} {y+34}Z','#8f7a66');P(f'M{x} {y+22}Q{x+70} {y-16} 900 {y-26}V{y-14}Q{x+80} {y-4} {x+6} {y+28}Z',('#d3c3a8','#c2b095')[k%2])
random.seed(6);[L(f'M{x:.0f} {y:.0f}q9 -4 22 0','#96754a',2.4,'opacity=".6"') for x,y in((rnd(0,680),rnd(676,890)) for _ in range(44))];litter(0,900,690,890,44,1.7);puddle(610,716,60,'#a9cfe2')
# wine time: the basket press, crates of grapes, a barrel, people of the village
G(420,850,1.12);E(0,4,92,14,'#000','opacity=".22"');R(-78,-14,156,16,'#6b4630','rx="4"');[R(x,0,14,14,'#4a2f22') for x in(-66,52)];E(0,-14,66,10,'#4a2f22');P('M-52 -92H52V-18Q0 -4 -52 -18Z','#a5703a');[R(-52+i*13,-92,9.5,76,('#c08a4a','#b07a40')[i%2]) for i in range(8)];[R(-54,y,108,6,'#4f555c') for y in(-86,-54,-28)];[C(-44+i*9.8,-95-(i%2)*4,7,('#4f2f6a','#3a2350','#6a3f86')[i%3]) for i in range(10)];R(-46,-112,92,13,'#8d5a36','rx="3"');R(-6,-190,12,80,'#7d8288');[L(f'M-6 {y}l12 -5','#4f555c',2.4) for y in range(-116,-184,-9)];R(-20,-134,40,20,'#4f555c','rx="4"');L('M-74 -136L78 -150','#8d5a36',9);P('M52 -18l20 4l-2 8h-20Z','#7d8288');L('M68 -8Q78 0 78 18','#7a1f3c',6);Z()
P('M484 862H540L534 894H490Z','#a5703a');R(482,870,60,5,'#4f555c');E(512,862,28,6,'#7a1f3c')
person(306,884,178,'#4f6a8f','#4a3a30','#b9b4ad',SKIN[1],hat='flat',neck='#c9452f',beard='#d8d4cc',arms=[('M18 -108Q32 -108 46 -110',None),(HIP,None)]);person(586,872,164,'#b5452f','#5a4a40','#6b3f22',SKIN[0],arms=[(FWL,None),(HOLDR,None)],scarf='#e0a83a',skirt=True)
crate(118,888,1.15);crate(122,842,1.05);crate(34,892,1.1,'white');crate(214,894,.95,'white');cat(188,700,.72,'#4a4a55','#2f2f38');dog(700,884,.92,'#d9a866','#7a5636',-1);basket(766,800,.95,'grapes');person(836,882,132,'#e0a83a','#2f6a8f','#4a3426',SKIN[2],hat='wool',hatc='#c9452f',neck='#3f7a52',arms=[(HIPR,None),(UP,None)]);grapes(799,776,.4);robin(268,694,.8);blowing(6,470,700,120,250,1.2)
