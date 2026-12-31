# from the aerial photo (its own coordinates inside the group): deep blue water between the mountains, near bridge running diagonally, far bridge to the right shore, round wooded hill on the point where they meet; in front the granite viewpoint of the fact
skyf('fall',655,260);GR='lake';SK=2;GREEN=.0
lowsun(118,44,30);fc(330,48,.5);fc(610,40,.6);fc(842,56,.44);vee(470,62,1,9);birds((226,60,1),(256,82,.8),(724,60,.9),(752,82,.8))
r=random.Random(12)
DK=('#2c5b45','#356a4e','#24503d','#3f7855');AU=('#d99a2f','#c9702f','#e8b84a','#b5522f','#c98a35')
A('<g transform="translate(-230 58)">')
@keeps
def wd(ps,n,r0,r1,au=.3,dk=DK,ac=AU,top=True):
    """woods inside the shape: round crowns, dark pines with yellow and orange patches"""
    k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';A(f'<clipPath id="w{k}"><path d="{d}"/></clipPath><g clip-path="url(#w{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];q=[]
    pt=[(r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys))) for _ in range(max(3,n//22))]
    for _ in range(n):x,y=r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys));q.append((y,x))
    for y,x in sorted(q):
        s=r.uniform(r0,r1);near=min(math.hypot(x-a,(y-b)*1.8) for a,b in pt)<s*3.2;c=r.choice(ac if near and r.random()<.35+au else dk);C(x,y,s,c);C(x+s*.25,y-s*.3,s*.55,'#fff','opacity=".13"')
    Z()
i0=len(o)
# far mountains, blue-green with pale rock
P('M200 330V60L214 40L280 62L330 46L400 58L490 34L560 52L640 60L700 72L800 66L870 88L920 104L960 86L1100 50L1180 40V330Z','#8fa9b8')
for ps,c in((((214,40),(280,62),(260,110),(230,120)),'#a9bcc4'),(((330,46),(400,58),(380,100),(340,96)),'#7d99aa'),(((490,34),(560,52),(600,110),(520,96)),'#a9bcc4'),(((640,60),(700,72),(740,130),(660,110)),'#7d99aa'),(((800,66),(870,88),(860,150),(800,120)),'#a9bcc4'),(((1100,50),(1180,40),(1180,120),(1090,110)),'#7d99aa')):poly(ps,c)
P('M200 330V120Q300 60 420 96Q560 120 640 170Q760 210 820 240L810 330Z','#5f8878');[P(f'M{x} {y}l{a} {-a*.5:.0f}l{a*.8:.0f} {a*.3:.0f}l{-a*.5:.0f} {a*.5:.0f}Z','#b9c2b8') for x,y,a in((330,118,26),(420,128,30),(500,150,24),(270,124,20),(590,186,22),(380,160,18),(660,206,18),(460,180,16))]
P('M830 260Q860 180 920 128Q1000 90 1180 80V360H830Z','#6f9583');[P(f'M{x} {y}l{a} {-a*.5:.0f}l{a*.8:.0f} {a*.3:.0f}l{-a*.5:.0f} {a*.5:.0f}Z','#c3c9bb') for x,y,a in((960,130,22),(1030,120,26),(1090,140,22),(930,170,18),(1010,166,20))]
[P(d,c) for d,c in(('M560 52L640 60L700 72L720 96L690 150L650 176L600 120Z','#7d99aa'),('M640 60L700 72L720 96L690 150L672 110Z','#b9c8ce'),('M600 120L650 176L690 150L700 190L640 172Z','#6a8798'),('M720 96L770 80L800 120L784 180L740 170Z','#9fb4be'),('M770 80L800 66L820 110L800 120Z','#c5d2d6'),('M860 150L900 120L920 130L880 180Z','#6a8798'))]
with evergreen():[bush(x,y,q,'#2c5b45','#3f7855','#6f9f7a') for x,y,q in((716,196,9),(742,206,8),(770,222,9),(690,188,8),(664,176,8),(800,236,8),(640,170,7))]
wd([(200,170),(300,120),(420,150),(560,190),(700,240),(790,262),(690,280),(620,300),(560,318),(520,322),(430,312),(200,306)],520,8,15,.3)
wd([(850,262),(900,190),(1000,160),(1180,150),(1180,330),(1000,325),(900,312),(880,290)],300,8,14,.34)
P('M200 304Q330 318 430 312L520 326L560 320L640 298L700 282L800 262L800 268L700 290L640 306L540 334L430 320L200 314Z','#e3d3b0')
Z() if 0 else None
# village on the far right slope
for _ in range(34):
    x=r.uniform(890,1130);y=r.uniform(206,318)+(x-890)*.0
    if y>190+(1130-x)*.12:random.seed(int(x*7));cot(x,y,r.uniform(15,22),r.uniform(11,15),pick(('#fff','#fffaf0','#fbe8d0')),pick(('#d5562f','#c9452f','#e0693f')))
P('M876 306Q940 330 1010 328L1130 334V344L1000 338Q930 338 876 314Z','#e3d3b0')
# water
j='wt';A(f'<defs>{grad(j,(0,"#8fc0e0"),(.25,"#4a8fce"),(.6,"#1f5fa5"),(1,"#123f78"))}</defs>');k=len(o)
P('M200 314L430 320L540 334L640 306L700 290L800 268L880 262L876 314Q930 338 1000 338L1130 344V900H200Z',f'url(#{j})')
# reflections of hills and woods
for _ in range(70):x=r.uniform(210,700);y=326+r.random()**2*70;R(x,y,r.uniform(20,50),4,r.choice(DK+AU[:3]),'opacity=".45" rx="2"')
for _ in range(30):x=r.uniform(880,1120);y=346+r.random()*26;R(x,y,r.uniform(16,40),4,r.choice(('#f3e6d0',)+DK),'opacity=".5" rx="2"')
ripples(350,470,16,'#d5ebf7',240,1110);ripples(520,900,40,'#8fc0e6',560,1120,.7);ripples(660,900,26,'#8fc0e6',236,760,.7)
# sail and motor boats
def mb(x,y,s,c,f=1):G(x,y,s,f);P('M-30 6Q-90 0 -150 18Q-90 16 -30 14Z','#fff','opacity=".85"');P('M-40 10Q-90 14 -130 34Q-80 26 -30 16Z','#fff','opacity=".6"');P('M-34 -8H20Q34 -10 46 -18Q42 6 28 12H-28Q-34 4 -34 -8Z','#fff');P('M-34 -2H40Q36 8 28 12H-28Q-33 6 -34 -2Z',c);P('M-6 -8L2 -22H18L26 -8Z','#8fd3f0');C(-14,-20,7,SKIN[0]);P('M-22 -8Q-22 -15 -14 -15T-6 -8Z','#e0a83a');P('M-21 -21Q-21 -30 -14 -30T-7 -21Z','#c9301f');Z()
sail(700,392,.3,'#fff','#7a4a2c');sail(400,384,.26,'#fff','#c9452f',-1);mb(806,364,.62,'#d9362b')
for x,y in((770,424),(790,432),(812,424),(836,434),(858,426),(780,446),(848,448)):P(f'M{x-7} {y}h15l-3 5h-9Z','#fff');L(f'M{x} {y}v-13','#f3f6f8',1.8)
# ---- far bridge: deck on eight pillars
def pil(x,y0,y1,w):P(f'M{x-w/2} {y0}H{x+w/2}V{y1}H{x-w/2}Z','#d9d3c5');P(f'M{x-w/2} {y0}H{x-w*.1}V{y1}H{x-w/2}Z','#a59d8d');R(x-w*.75,y1-4,w*1.5,6,'#c2b9a6')
B2=lambda x:476-(x-690)*.074
for x in(727,767,806,845,883,920,956,992):pil(x,B2(x)+6,B2(x)+36,9);P(f'M{x-4} {B2(x)+42}h9l3 24h-9Z','#d9e2e6','opacity=".28"')
pts=(690,727,767,806,845,883,920,956,992,1030)
for a,b in zip(pts,pts[1:]):P(f'M{a} {B2(a)+4:.1f}L{b} {B2(b)+4:.1f}V{B2(b)+14:.1f}Q{(a+b)/2} {B2((a+b)/2)+4:.1f} {a} {B2(a)+14:.1f}Z','#c9c2b2')
P(f'M686 {B2(686)-4:.1f}L1040 {B2(1040)-4:.1f}V{B2(1040)+6:.1f}L686 {B2(686)+6:.1f}Z','#efeadd');L(f'M686 {B2(686)-4:.1f}L1040 {B2(1040)-4:.1f}','#b5ad9c',2);P(f'M690 530Q860 522 1030 500L1030 506Q860 530 690 538Z','#d9e2e6','opacity=".25"')
for x,c in((770,'#d9362b'),(884,'#f4b41a'),(960,'#fff')):R(x,B2(x)-11,15,8,c,'rx="2"');R(x+3,B2(x)-14,8,5,'#41608a','rx="1.5"')
# ---- right headland: road, woods, houses
P('M880 400Q920 392 960 398L1000 384L1130 370V574Q1076 546 1034 502Q1006 470 984 446Q940 418 880 408Z','#e3d3b0');P('M892 398Q930 380 990 376L1130 340V540Q1080 510 1046 478L1010 440Q960 410 892 398Z','#7f9a4a');wd([(900,394),(960,374),(1020,372),(1010,384),(950,392)],22,8,13,.2)
P('M980 402Q1030 420 1046 452L1130 476V492L1040 466Q1022 430 976 410Z','#d9d3cb')
wd([(1040,430),(1052,360),(1090,322),(1130,300),(1130,452),(1080,446)],90,10,17,.45)
random.seed(3)
for x,y,w,h in((1086,476,30,22),(1112,470,26,20),(1062,500,26,18),(1098,510,30,22)):cot(x,y,w,h,'#fff','#d5562f')
# ---- the point: round wooded hill, road, houses, green field, pale shore
P('M200 560V508Q300 492 330 486Q470 440 610 474Q660 470 694 482Q690 508 640 522Q560 540 540 556L486 592Q500 620 476 640Q430 662 380 650Q340 636 300 632Q250 650 200 644Z','#e8d8b5')
P('M200 556V510Q300 490 330 482Q470 440 610 472Q660 468 688 480Q680 500 634 512Q560 528 532 548L482 584Q490 612 466 628Q430 646 384 636Q340 622 300 618Q250 632 200 628Z','#7f9a48')
P('M388 612Q410 580 440 580L468 598Q440 622 404 626Z','#a5c25a')
with evergreen():
    q=[]
    for _ in range(210):
        x=r.uniform(330,612);top=486-math.sqrt(max(0,1-((x-478)/136)**2))*84;q.append((r.uniform(top+8,506),x))
    for y,x in sorted(q):s=r.uniform(9,15);C(x,y,s,r.choice(('#214d38','#2a5a42','#1d4433','#336a4b')));C(x+s*.25,y-s*.35,s*.5,'#5f9a6c','opacity=".55"')
    [C(x,y,s,r.choice(AU)) for x,y,s in((352,494,9),(372,480,9),(600,498,9),(586,506,8),(428,506,8),(520,508,9))]
P('M200 594Q300 580 400 552Q520 512 694 478L694 486Q540 520 470 552L450 574L480 582L470 592L430 578Q330 596 200 608Z','#e2ddd4')
for x,y,w,h in((318,514,34,20),(462,506,34,18),(230,534,34,20),(262,560,30,20),(236,590,36,22),(300,596,34,22)):cot(x,y,w,h,'#fffaf0','#d5562f')
for x,y,s,h in((284,536,.34,'gold'),(212,556,.4,'orange'),(292,566,.36,'red'),(346,566,.36,'gold'),(362,600,.34,'orange'),(280,624,.34,'gold'),(340,626,.3,'red'),(402,576,.3,'orange'),(248,628,.36,'orange'),(436,560,.28,'red')):ft(x,y,s,h)
with evergreen():cyp(382,560,40);cyp(224,620,42)
# little marina
[L(d,'#d9cfba',5) for d in('M236 470L312 458','M250 484L300 476','M262 466L268 490')];[P(f'M{x} {y}l16 -3l4 -5h-20Z',c) for x,y,c in((238,464,'#fff'),(262,460,'#f0c04a'),(286,456,'#fff'),(246,496,'#d9362b'),(274,492,'#fff'))]
# ---- near bridge, running diagonally on seven pillars with flat arches
B1=lambda x:580+(x-486)*.36+max(0,x-800)*.05
px=(486,535,576,620,667,719,775,835,900)
P(''.join(f'{"M" if n==0 else "L"}{x} {B1(x)+84+n*3:.0f}' for n,x in enumerate(px))+''.join(f'L{x} {B1(x)+94+(8-n)*3:.0f}' for n,x in enumerate(reversed(px)))+'Z','#cfe0ec','opacity=".35"')
for n,x in enumerate(px[1:-1]):w=15+n*1.3;h=40+n*4.500;pil(x,B1(x)+8,B1(x)+h,w);P(f'M{x-w/2} {B1(x)+h+5:.0f}h{w}l4 34h{-w}Z','#cfe0ec','opacity=".28"')
for n,(a,b) in enumerate(zip(px,px[1:])):t=15+n*1.6;P(f'M{a} {B1(a)+6:.1f}L{b} {B1(b)+6:.1f}V{B1(b)+t+7:.1f}Q{(a+b)/2} {B1((a+b)/2)+t*.42:.1f} {a} {B1(a)+t+7:.1f}Z','#cfc8b8');L(f'M{a} {B1(a)+t+7:.1f}Q{(a+b)/2} {B1((a+b)/2)+t*.42:.1f} {b} {B1(b)+t+7:.1f}','#a59d8d',2.4)
P('M474 566L520 582L700 648L912 734L900 758L690 670L508 602L470 590Z','#f3efe4');P('M486 580L510 588L696 656L906 744L904 750L692 662L506 594Z','#b9b4ac');L('M470 588L508 602L690 670L900 757','#a59d8d',3);L('M474 566L520 582L700 648L912 734','#c9c2b2',2.4)
for x,c in((566,'#d9362b'),(676,'#f4b41a'),(800,'#fff')):y=B1(x)-1;G(x,y,1,1,21);R(-13,-9,27,12,c,'rx="4"');R(-6,-14,14,8,'#41608a','rx="2"');C(-7,4,3.4,'#2b2b33');C(8,4,3.4,'#2b2b33');Z()
# ---- near shore at the right: tawny trees, houses with red roofs, the road
P('M806 860Q800 800 850 768Q900 734 960 722Q1030 690 1130 656V860Z','#e3d3b0');P('M822 860Q816 806 860 776Q910 744 966 732Q1040 700 1130 668V860Z','#93984a')
P('M898 736Q960 750 1000 776Q1050 806 1076 860H1050Q1020 812 980 788Q940 764 890 756Z','#d9d3cb')
for x,y,s,h in((1064,712,.5,'gold'),(1112,690,.55,'orange'),(1010,734,.42,'red'),(964,744,.4,'gold')):ft(x,y,s,h)
bare(930,748,.44,'#8d7560',10);bare(1088,712,.42,'#8d7560',8)
random.seed(9);house(1030,784,68,34,'#fffaf0','#d5562f',2,rows=1);house(1092,824,60,36,'#fff','#c9452f',2,rows=1);house(946,848,56,34,'#fbe8d0','#d5562f',2,rows=1)
for x,y,s,h in((872,824,.72,'orange'),(912,812,.6,'gold'),(1010,856,.6,'red'),(842,862,.7,'gold'),(1124,770,.6,'red'),(1068,850,.5,'gold')):ft(x,y,s,h)
with evergreen():cyp(1020,800,60);cyp(1000,856,66)
Z()
mb(740,664,.86,'#2c7fd0',1);
def can(x,y,s,c,ps):
    for a,t,h in ps:bust(x+a*s,y+2*s,92*s,t,hat='wool',hatc=h,neck=True,arms=[(FW,None)]);L(f'M{x+(a-24)*s} {y-44*s}L{x+(a+40)*s} {y+16*s}','#c98a4a',5*s);E(x+(a+42)*s,y+18*s,6*s,12*s,'#c98a4a')
    P(f'M{x-90*s} {y-14*s}Q{x} {y+6*s} {x+90*s} {y-14*s}Q{x+64*s} {y+20*s} {x} {y+20*s}T{x-90*s} {y-14*s}Z',c);E(x,y+21*s,84*s,5*s,'#d5ebf7','opacity=".7"')
can(580,626,.62,'#e0a83a',((-32,'#c9301f','#2f6a8f'),(30,'#3f7a52','#c9452f')))
# granite viewpoint: two people from behind and one with binoculars, warm coats
def bl(x,y,w,h,c=('#a59c8f','#7d7468','#cbc4b6')):
    P(f'M{x-w} {y}Q{x-w*1.05} {y-h*.7} {x-w*.55} {y-h*.92}Q{x-w*.1} {y-h*1.12} {x+w*.4} {y-h*.96}Q{x+w*.98} {y-h*.8} {x+w} {y}Z',c[0]);P(f'M{x-w} {y}Q{x-w*1.05} {y-h*.7} {x-w*.55} {y-h*.92}Q{x-w*.7} {y-h*.4} {x-w*.5} {y}Z',c[1]);P(f'M{x-w*.4} {y-h*.95}Q{x} {y-h*1.08} {x+w*.4} {y-h*.94}Q{x+w*.7} {y-h*.84} {x+w*.82} {y-h*.6}Q{x+w*.2} {y-h*.86} {x-w*.4} {y-h*.95}Z',c[2]);[E(x+r.uniform(-.4,.7)*w,y-h*r.uniform(.15,.7),r.uniform(3,7),r.uniform(2,4),r.choice((c[2],'#c9b24a',c[1])),'opacity=".8"') for _ in range(12)]
bl(60,906,150,96);bl(300,910,170,84);bl(500,914,92,58);bl(180,908,90,60,('#b5ac9e','#857c6f','#d6cfc1'))
back(150,836,152,'#c9301f','#3a4a6a','#c9c2ba',arms=[('M-20 -108Q-34 -92 -30 -76',None),('M20 -108Q40 -100 52 -112',None)]);P('M0 0',LT);back(226,842,162,'#2f6a52','#4a3f38','#8d8680',SKIN[1],arms=[('M-20 -108Q-36 -96 -44 -104',None),('M20 -108Q34 -92 28 -76',None)],hat='flat')
person(56,834,120,'#e0a83a','#2c4f8a','#6b3f22',SKIN[0],neck='#c9452f',hat='wool',hatc='#8a4a8f',arms=[(UP,None),(HIPR,None)])
with evergreen():
    for x,y in((26,886),(402,884),(556,898),(150,892)):[L(f'M{x} {y}q{a*.5} {-18+abs(a)*.2:.0f} {a} {r.uniform(-24,-12):.0f}',c,4) for a,c in((-24,'#5a7a3a'),(-12,'#7a9a4a'),(0,'#5a7a3a'),(12,'#7a9a4a'),(24,'#5a7a3a'))];[C(x+r.uniform(-22,22),y-r.uniform(14,26),3.6,'#b56aa5') for _ in range(9)]
ft(584,930,.86,'gold') if 0 else None;litter(10,560,850,892,16,1.5);robin(330,832,1,-1);basket(396,846,.8,'chestnuts');burr(446,868,.8)
