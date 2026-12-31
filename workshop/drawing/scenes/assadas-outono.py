# from the photos: chestnut seller at the cart, metal cone with two wooden handles, bluish smoke, dark dress with checked bib, black gloves, price plate, grey roasted chestnuts with yellow slits; Lisbon street in November
skyf('fall',351,600);GR='floor';SK=2
fc(470,64,.6);fc(560,150,.42)
# the avenue: tiled houses with iron balconies, a shop with an awning, a café
def facade(x,w,top,c,trim,tile=None,cols=2,rows=3,roof='#c4553a',h=118,ww=34):
    R(x,top,w,590-top,c)
    if tile:
        for i in range(int(w//18)+1):
            for j in range(int((590-top)//18)+1):
                if x+i*18+9<x+w:C(x+i*18+9,top+j*18+9,5.4,tile[0]);C(x+i*18+9,top+j*18+9,2.2,tile[1])
    P(f'M{x-6} {top}L{x+14} {top-34}H{x+w-14}L{x+w+6} {top}Z',roof);R(x-6,top-2,w+12,10,trim);R(x,top,6,590-top,trim);R(x+w-6,top,6,590-top,trim)
    for j in range(rows):
        for i in range(cols):
            a=x+w*(i+.5)/cols-ww/2;b=top+30+j*h;R(a-6,b-6,ww+12,76,trim);R(a,b,ww,68,'#4a5f73');R(a+ww/2-1.5,b,3,68,'#fffaf0');[R(a,b+q,ww,3,'#fffaf0') for q in(20,44)];P(f'M{a} {b}H{a+ww*.5}L{a} {b+34}Z','#fff','opacity=".16"');R(a-12,b+68,ww+24,6,trim);R(a-10,b+42,ww+20,3,'#2f3a38');[R(a-9+k*7,b+43,2.2,26,'#2f3a38') for k in range(int((ww+20)/7))]
facade(-10,170,60,'#e9cf9a','#fff3df',cols=2);facade(160,190,116,'#dfeaf2','#fffaf0',('#3f7ab8','#f4c84a'),cols=2);facade(610,150,96,'#f3b9a0','#fff3e6',cols=2,ww=30);facade(760,160,40,'#cfe3d3','#fffaf0',('#3f8a6a','#e9f3ea'),cols=2)
P('M600 430H770L786 478H586Z','#c9452f');[P(f'M{600+i*34} 430h17l{(i-2)*1.6+1.6:.1f} 48h-19Z','#fff3e0') for i in range(5)];R(604,478,162,112,'#5a3d2c');[R(612+i*52,486,44,76,'#ffe2a0') for i in range(3)];[bread(634+i*52,560,.34) for i in range(3)]
R(786,470,110,120,'#4a3a30');R(794,478,94,84,'#ffe2a0');[C(806+i*17,548-(i%2)*8,8,c) for i,c in enumerate(('#e8812b','#c9301f','#e0b83a','#7a9a4a','#e8812b'))];P('M776 446H900V478H764Z','#3f7a5a')
R(16,470,128,120,'#5a3d2c');[R(24+i*42,480,34,74,'#ffe2a0') for i in range(3)];P('M4 440H156L170 478H-10Z','#2f6a8f')
for x,y,w,h,c in((346,592,60,128,'#fff3df'),(452,592,56,150,'#f6d9a8'),(500,592,60,116,'#e9c0b0'),(556,592,60,140,'#fffaf0'),(398,592,58,104,'#dfe8ea')):cot(x,y,w,h,c,'#c4553a')
# pavement of black and white waves
calcada(586,900,'#f0e8da','#6d727a')
# plane tree between the cart and the houses, its yellow leaves hang over the street
P('M392 600Q402 400 390 200L340 40L352 30L404 150L420 -10H444L432 160L520 40L532 50L440 220Q428 400 440 600Z','#a5937a');P('M392 600Q402 400 390 200L340 40L352 30L404 170Q410 400 406 600Z','#6d5c4c','opacity=".6"');[E(x,y,a,b,c) for x,y,a,b,c in((418,300,9,16,'#d9ccb0'),(410,380,8,20,'#c9b994'),(424,460,8,15,'#d9ccb0'),(414,250,7,12,'#8d7a60'),(426,540,8,14,'#8d7a60'))]
r_=random.Random(12);BG=('#e0a83a','#d9822b','#c9553a','#f0c14b','#b5822f')
for cx,cy,n,a_,b_ in((330,24,26,90,40),(430,10,22,90,30),(540,30,26,80,44),(660,14,16,80,26),(250,10,14,60,24),(800,10,14,90,24)):
    for _ in range(n):q=r_.uniform(0,6.283);u=math.sqrt(r_.random());leaf(cx+a_*u*math.cos(q),cy+b_*u*math.sin(q),r_.uniform(1.5,2.3),r_.choice(BG),r_.uniform(0,360),'maple')
[leaf(x,y,s,c,q,k_) for x,y,s,c,q,k_ in((462,176,1.7,'#c9553a',20,'maple'),(592,204,1.6,'#e0a83a',-30,'oval'),(468,268,1.5,'#d9822b',60,'oak'),(560,196,1.3,'#b5452f',10,'oval'))]
# people going by in coats
person(470,592,128,'#2f6a8f','#3a3f4f','#8a5a2c',SKIN[0],neck='#e8b23a',hat='wool',hatc='#c9452f',arms=[(HOLD,None),(DNR,None)]) if 0 else None
person(690,612,136,'#6a4a7a','#2d3340','#b9b4ad',SKIN[1],neck='#e8dcc0',hat='flat',arms=[(DN,None),(HIPR,None)]);person(742,616,130,'#c9762f','#3f4f6a','#4a3426',SKIN[0],skirt=True,neck='#2f6a5a',arms=[(HIP,None),(DNR,None)])
person(32,606,150,'#3f7a5a','#4a3a30','#4a3426',SKIN[1],hat='wool',hatc='#e0a83a',neck='#c9452f',arms=[(DN,None),(DNR,None)])
def gc_(x,y,s,q=0,sd=0):
    """a roasted chestnut: skin grey-white with ash and salt, slit with the yellow inside"""
    r=random.Random(sd*7+3);G(x,y,s,1,q);E(0,0,14,11,'#a9b2bc');P('M-14 1Q-12 12 0 11Q12 11 14 1Q6 7 -4 6T-14 1Z','#7f8993');E(-4,-5,6,3,'#d9e0e6');[C(r.uniform(-9,9),r.uniform(-6,7),r.uniform(1,2),'#5f5a5f') for _ in range(5)];P('M-8 3Q0 -7 9 -2Q2 5 -8 3Z','#3a2418');P('M-6 2Q0 -5 7 -1Q2 3 -6 2Z','#efb03c');Z()
# ---- the seller, large behind the counter
E(596,330,24,58,'#1f1a1e');C(588,300,12,'#c9452f')
H_=505;Y_=760;k_=H_/150
person(540,Y_,H_,'#232a3d','#232a3d','#1f1a1e',SKIN[1],arms=[('M-18 -110Q-34 -98 -30 -84',None),('M18 -110Q34 -98 28 -84',None)])
G(540,Y_,k_);P('M-15 -140Q-17 -158 0 -158Q17 -158 15 -140Q10 -147 3 -148Q-8 -140 -15 -140Z','#1f1a1e');C(-14.2,-133,1.5,'#e8b23a');C(14.2,-133,1.5,'#e8b23a');[E(a,-132,2.6,1.6,'#d9705a','opacity=".5"') for a in(-8,9)]
P('M-13 -118H-6Q0 -108 6 -118H13L16 -66H-16Z','#2f3a55');P('M-15 -94H15.500L17 -66H-17Z','#eef0f2');[R(-16+i*2.7,-94,1.3,28,'#4a5468','opacity=".75"') for i in range(12)];[R(-16,-93.500+i*2.7,32,1.3,'#4a5468','opacity=".55"') for i in range(10)]
L('M-13 -118L-16 -66M13 -118L16 -66','#fff',1.5,'stroke-dasharray="1.6 1"');L('M-6 -118Q0 -107 6 -118','#fff',1.5,'stroke-dasharray="1.6 1"');L('M-15 -94H15.500','#fff',1.2);P('M-9 -121Q0 -113 9 -121L10 -114Q0 -106 -10 -114Z','#c9452f')
L('M-30 -86L-23 -80','#1a1c24',8.5);L('M28 -86L20 -80','#1a1c24',8.5);[L(d,'#1a1c24',3) for d in('M-23 -81l6 2','M-23 -78l6 4','M20 -81l-6 2','M20 -78l-6 4')];L('M-31 -90l4 5M29 -90l-4 5','#c3ccd0',1.6);Z()
def cone(x,y,s,q=0,n=7,sd=0):
    """paper cone with a dozen chestnuts"""
    G(x,y,s,1,q);[gc_(a,b,.82,c,sd+i) for i,(a,b,c) in enumerate(((-15,-62,20),(0,-68,-30),(15,-62,50),(-8,-55,0),(9,-55,-20))[:n])];P('M-28 -54L28 -58L4 6H-3Z','#f3e9d2');P('M-28 -54L-8 -56L0 6H-3Z','#d6c7a5');P('M28 -58L14 -40L-28 -54Z','#fffaf0');[L(f'M{-14+i*3} {-40+i*9}h{22-i*5}','#a89c84',1.8) for i in range(4)];Z()
cone(462,520,1.12,-8,sd=3)
# ---- the cart
P('M70 792H650L640 900H84Z','#3a2f2a','opacity=".25"')
for x in(170,560):C(x,842,48,'#2b2b30');C(x,842,38,'#c9a57a');C(x,842,31,'#efe0c4');[L(f'M{x} 842L{x+34*math.cos(a*.7854):.0f} {842+34*math.sin(a*.7854):.0f}','#8d5a36',5) for a in range(8)];C(x,842,8,'#8d5a36')
R(30,556,650,262,'#e6d8c2');R(30,556,650,262,'none','stroke="#8d7a66" stroke-width="5"');[L(d,'#cdbca2',3) for d in('M60 600q30 -8 60 4','M380 780q40 -10 70 2','M430 610q20 60 8 110','M60 770q40 8 90 0')];R(18,530,674,18,'#7f868c');R(18,530,674,5,'#c3cad0');R(18,546,674,12,'#4a4f55')
MR='#5a2a2a'
# ornament and words on the front, as on the real cart
G(218,636,1);L('M-150 10H150','#7a3a34',4);[C(a,2,6.5,'none','stroke="#7a3a34" stroke-width="3.6"') for a in(-146,146)];[L(d,'#7a3a34',4) for d in('M-140 8Q-120 -26 -96 -18Q-80 -8 -92 2Q-104 6 -104 -6','M140 8Q120 -26 96 -18Q80 -8 92 2Q104 6 104 -6','M-92 8Q-66 -46 -36 -38Q-16 -26 -28 -10Q-42 -2 -46 -16','M92 8Q66 -46 36 -38Q16 -26 28 -10Q42 -2 46 -16','M-40 8Q-14 -4 0 -40Q14 -4 40 8')];P('M0 -62L9 -42L0 -20L-9 -42Z','#7a3a34');Z()
A(f'<text x="218" y="704" font-family="Arial,sans-serif" font-size="46" font-weight="700" text-anchor="middle" fill="{MR}" textLength="312" lengthAdjust="spacingAndGlyphs">CASTANHAS</text><text x="218" y="750" font-family="Arial,sans-serif" font-size="27" font-weight="700" text-anchor="middle" fill="{MR}" textLength="312" lengthAdjust="spacing">QUENTES E BOAS</text>')
# the sack of chestnuts painted on the front
P('M452 700Q440 770 456 808H640Q656 770 646 696Q550 676 452 700Z','#c9a06a');P('M452 700Q440 770 456 808H500Q480 760 490 694Z','#a57c4a');[L(f'M{456+i*4} {724+i*17}Q550 {708+i*17} {648-i*2} {720+i*17}','#a57c4a',2,'opacity=".7"') for i in range(5)];[L(f'M{478+i*22} {694-abs(3-i)}V806','#a57c4a',1.8,'opacity=".5"') for i in range(8)]
for i,(a,b) in enumerate(((478,676),(512,682),(548,684),(584,682),(618,674),(494,650),(530,654),(566,656),(602,648),(516,628),(550,630),(584,626),(550,606))):gc_(a,b,1.62,(i*47)%90-45,i)
P('M446 706Q446 684 470 690Q550 672 630 686Q656 682 652 704Q640 716 624 706Q550 696 472 710Q452 718 446 706Z','#dbb680');[L(f'M{456+i*13} {698-6*math.sin(i*.2)}l3 11','#a57c4a',1.8) for i in range(15)]
# roaster: steel pan with embers, cone with two wooden handles, bluish smoke
P('M66 500H350L336 536H80Z','#8d949a');R(60,490,296,14,'#5d646a','rx="4"');R(96,512,220,12,'#3a2a26');[C(104+i*15,518,5,pick(('#ff8a2c','#ffd23f','#e8481c'))) for i in range(15)]
P('M92 492L160 296H262L326 492Z','#d9dcdc');P('M92 492L160 296H190L160 492Z','#a9aeb0');P('M240 296H262L326 492H284Z','#f3f4f2','opacity=".8"');E(211,296,51,12,'#5d5a58');E(211,295,44,8.500,'#2f2a2a');P('M92 492H326L320 474H98Z','#8a7f76','opacity=".6"');[E(rnd(170,280),rnd(330,480),rnd(2,6),rnd(1.500,4),'#8a8580','opacity=".6"') for _ in range(20)];L('M160 296L92 492M262 296L326 492','#7f8689',4)
for f in(1,-1):
    G(211,390,1,f);L('M52 -86L108 -104','#2f3034',8);L('M78 14L112 4','#2f3034',8);R(98,-110,26,120,'#8a5a36','rx="6"');R(98,-110,9,120,'#5f3a22','rx="4"');Z()
for sd,x,h,w,op in((3,196,300,40,.5),(8,226,280,46,.42),(5,180,250,30,.4)):smoke(x,284,h,w,op,'#e6eff8',sd)
[C(x,y,r,'#cfdfee','opacity=".42"') for x,y,r in((150,150,34),(108,110,38),(196,90,34),(60,60,40),(250,180,24),(230,236,20),(186,214,24))]
# counter: tray with roasted chestnuts, cones ready, price plate
P('M352 516H440L430 540H362Z','#6d747a');[gc_(366+i*15,512-(i%2)*7,.95,(i*53)%80-40,i+20) for i in range(5)];[gc_(374+i*16,498,.95,(i*71)%80-40,i+30) for i in range(3)]
for i in range(3):cone(604+i*0+i*0,0,.0001) if 0 else None
R(596,486,92,46,'#3f5a70','rx="4"');P('M610 532l-8 10h80l-8 -10Z','#2f4250');A('<text x="642" y="507" font-family="Arial,sans-serif" font-size="21" font-weight="700" text-anchor="middle" fill="#fff">3,00€</text><text x="642" y="526" font-family="Arial,sans-serif" font-size="17" font-weight="700" text-anchor="middle" fill="#fff">dúzia</text>')
# customers in front at the right, warm clothes, each with a cone
person(756,884,262,'#8f3a4a','#3a3f4f','#8a5a2c',SKIN[0],neck='#f3e2c0',hat='wool',hatc='#2f6a5a',arms=[(HOLD,None),(DNR,None)]);cone(744,742,.72,6,sd=9)
person(848,892,176,'#e0a83a','#2f6a8f','#4a3426',SKIN[1],neck='#c9452f',hat='wool',hatc='#c9452f',arms=[(HOLD,None),(HOLDR,None)]);cone(850,800,.62,-6,sd=14)
dog(664,890,.72);pigeon(372,872,1.15);pigeon(330,886,1,-1,'#e8ecf0');pile(34,886,.9);litter(90,640,852,896,20,1.5)
