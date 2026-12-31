# from the two photos: tall pale mottled trunk in a carpet of orange leaves, half-bare branches against the blue sky, dark stream at the left; at the right the group of round Roman milestones beside the old road
SKY['deep']=((0,'#3f8dd0'),(.55,'#9ccbe9'),(.85,'#e3edef'),(1,'#f7ead0'));skyf('deep',677,520);GR='none';SK=0;GREEN=.0
r=random.Random(31)
pc(720,96,.5,'#fff','#d5e4ee');pc(560,250,.4,'#fff','#d5e4ee');pc(90,150,.42,'#fff','#d5e4ee')
# woods behind: hazy crowns and many thin pale trunks, green clearing
for y,q,cs in((360,34,('#d9a85a','#c98f4a','#e0bd74','#b5854a')),(410,26,('#b5702f','#c98a35','#8f7a3a','#d9a03f'))):
    for _ in range(46):C(r.uniform(-10,910),y+r.gauss(0,26),r.uniform(q*.6,q),r.choice(cs),'opacity=".9"')
P('M0 430Q300 410 520 424T900 410V560H0Z','#8f8a3f');P('M430 432Q640 414 900 420V478Q640 470 430 486Z','#86a84a')
for i in range(34):
    x=r.uniform(0,900);h=r.uniform(210,400);w=r.uniform(4,9);b=r.uniform(436,476);c=r.choice(('#b9b2aa','#a39a92','#cfc9c0','#8d837a'));P(f'M{x-w/2:.0f} {b:.0f}Q{x+r.uniform(-8,8):.0f} {b-h*.5:.0f} {x+r.uniform(-14,14):.0f} {b-h:.0f}L{x+w*.4:.0f} {b-h*.6:.0f}L{x+w/2:.0f} {b:.0f}Z',c)
    for _ in range(3):t=r.uniform(.45,.9);a=r.choice((-1,1));L(f'M{x:.0f} {b-h*t:.0f}q{a*14} -8 {a*r.uniform(20,44):.0f} {-r.uniform(16,40):.0f}',c,2)
with evergreen():
    for x,y,s in((38,470,1.5),):  # ivy on a trunk at the left edge
        R(x-9,90,18,390,'#6d5e50');[C(x+r.uniform(-20,20),r.uniform(120,470),r.uniform(7,12),r.choice(('#2f5f3a','#3f7a42','#5a9a4b'))) for _ in range(80)]
horse(700,470,.52,'#7a4a2c','#2f2018',-1);horse(776,476,.42,'#8a5a34','#3a2418',1)
# bank and dark stream at the left
P('M0 470Q120 452 250 470T430 480L470 560L300 640L0 700Z','#8a6a3a');[C(r.uniform(0,420),r.uniform(470,560),r.uniform(5,12),r.choice(('#a5752f','#7f7a3a','#c9853a','#6f6a35'))) for _ in range(70)]
P('M0 566Q80 548 160 552T330 536Q360 546 330 566Q240 600 150 622T0 690Z','#2b3f4a');P('M0 582Q90 560 170 562T300 548Q250 576 150 600T0 650Z','#46697a');[L(f'M{x} {y}q10 -4 20 0t20 0','#a9cbd6',2.6) for x,y in((20,612),(90,590),(160,576),(230,560),(60,640),(130,612))]
[(E(x,y,9,3.4,c)) for x,y,c in((48,600,'#e0a83a'),(110,604,'#d9622f'),(190,584,'#f0c14b'),(26,662,'#c9452f'),(250,556,'#d9822b'),(140,590,'#e8b84a'))]
with evergreen():
    for x,y,q in((20,560,22),(74,548,17),(300,560,18),(250,590,16),(180,620,20),(96,662,24),(30,704,22)):rock(x,y,q,'#8d8a80');P(f'M{x-q*.9:.0f} {y-q*.5:.0f}Q{x-q*.5:.0f} {y-q*1.15:.0f} {x+q*.2:.0f} {y-q*1.08:.0f}Q{x+q*.8:.0f} {y-q*.9:.0f} {x+q*.9:.0f} {y-q*.4:.0f}Q{x+q*.3:.0f} {y-q*.75:.0f} {x-q*.9:.0f} {y-q*.5:.0f}Z','#6f9a3f')
# carpet of leaves
GP('M0 700Q150 640 300 600Q420 500 560 486T900 470V900H0Z','#d9813a','#a84f22')
P('M330 596Q250 660 150 740T-10 850V800Q120 720 230 640T322 586Z','#6b2f18','opacity=".45"');P('M350 598Q300 700 200 800T90 910H170Q280 800 330 710T372 602Z','#6b2f18','opacity=".4"');P('M360 596Q520 620 640 600T900 620V600Q720 590 620 586T370 588Z','#6b2f18','opacity=".3"')
CP=('#e08a35','#c9602a','#f0a94a','#a8441f','#d9752f','#f5c05a','#b5542a','#8f3a1c')
@keeps
def carpet(n):
    for y in sorted(480+420*r.random()**.8 for _ in range(n)):
        x=r.uniform(0,900)
        if y<700-x*.34 or y<484+(900-x)*.01:continue
        k=.35+(y-480)/420;A(f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f} {k*.5:.2f}) rotate({r.uniform(0,360):.0f})">');P('M0 -12Q9 -5 8 3Q5 11 0 13Q-5 11 -8 3Q-9 -5 0 -12Z',r.choice(CP));Z()
carpet(1300)
# the old Roman road: worn slabs, leaves between them
P('M560 900Q600 760 690 660T850 520L900 500V640Q820 740 800 900Z','#8d8377')
for i in range(17):
    t=i/16;y=512+388*t**1.25;x0=870-250*t**.8-40*t;w=44+250*t;n=4 if t>.3 else 3
    for j in range(n):a=x0+w*(j+.5)/n+r.uniform(-4,4);q=w/n*.48;P(f'M{a-q:.0f} {y:.0f}Q{a-q*.8:.0f} {y-q*.42:.0f} {a-q*.1:.0f} {y-q*.4:.0f}T{a+q:.0f} {y-q*.1:.0f}Q{a+q*.8:.0f} {y+q*.36:.0f} {a:.0f} {y+q*.36:.0f}T{a-q:.0f} {y:.0f}Z',r.choice(('#b9afa2','#a59b8e','#cbc2b5','#958b7f')))
with evergreen():[E(x,y,a,a*.35,'#7f9a45','opacity=".8"') for x,y,a in((640,760,14),(760,640,10),(700,860,16),(820,580,8),(610,850,12))]
litter(570,840,560,890,34,1.7,CP)
# the milestones: rounded granite pillars of different heights, carved letters, moss on top
def mile(x,y,w,h,tilt=0,rows=5,flat=False):
    G(x,y,1,1,tilt);E(4,2,w*.7,w*.18,'#000','opacity=".25"');P(f'M{-w/2} 0L{-w*.46} {-h+w*.12}Q0 {-h-w*.16} {w*.46} {-h+w*.12}L{w/2} 0Q0 {w*.16} {-w/2} 0Z','#a39c92');P(f'M{-w/2} 0L{-w*.46} {-h+w*.12}Q{-w*.3} {-h} {-w*.2} {-h}L{-w*.2} {w*.05}Q{-w*.4} {w*.04} {-w/2} 0Z','#6f685f','opacity=".7"');P(f'M{w*.2} {-h+w*.02}Q{w*.36} {-h+w*.05} {w*.46} {-h+w*.12}L{w/2} 0L{w*.24} {w*.05}Z','#d6d0c6','opacity=".8"');E(0,-h+w*.1,w*.46,w*.14,'#c2bbb0')
    for j in range(rows):
        q=-h*.84+j*h*.115;a=-w*.26
        while a<w*.26:L(f'M{a:.1f} {q:.1f}{r.choice(("v7","l3 7l3 -7","v7m0 -7h4m-4 3.500h3","l4 7m0 -7l-4 7","m0 7l3 -7l3 7","m4 1q-6 2 0 5"))}','#5f574e',1.8);a+=r.uniform(7,10)
    KEEP.append((len(o),len(o)+3));P(f'M{-w*.46} {-h+w*.12}Q0 {-h-w*.2} {w*.46} {-h+w*.12}Q{w*.3} {-h+w*.36} {w*.1} {-h+w*.22}Q{-w*.1} {-h+w*.44} {-w*.46} {-h+w*.12}Z','#7f9f45');E(-w*.3,-h*.3,w*.1,h*.08,'#8aa84f','opacity=".7"');E(w*.2,-h*.12,w*.14,h*.05,'#8aa84f','opacity=".7"');Z()
mile(884,560,34,86,2,3);mile(838,548,30,70,-3,2);mile(560,578,42,112,-2,4);mile(606,592,46,158,1,6);mile(656,600,44,96,4,3);mile(512,600,40,78,-5,2)
# trunks in the middle distance, pale with mottled bark
def trunk(x,y,w,h,lean=0,top=0,c=('#c9c2ba','#8f877f','#ece7e0')):
    P(f'M{x-w*1.1} {y}Q{x-w*.55} {y-h*.05} {x-w*.5} {y-h*.2}L{x-w*.36+lean} {y-h}H{x+w*.36+lean}L{x+w*.5} {y-h*.2}Q{x+w*.6} {y-h*.05} {x+w*1.2} {y+w*.1}Q{x} {y+w*.35} {x-w*1.1} {y}Z',c[0]);P(f'M{x-w*1.1} {y}Q{x-w*.55} {y-h*.05} {x-w*.5} {y-h*.2}L{x-w*.36+lean} {y-h}H{x-w*.1+lean}L{x-w*.2} {y-h*.2}Q{x-w*.3} {y-h*.04} {x-w*.4} {y+w*.12}Z',c[1],'opacity=".6"')
    for _ in range(int(h*w/260)+4):t=r.uniform(.03,.97);a=x+lean*t+r.uniform(-.36,.4)*w*(1-.25*t);E(a,y-h*t,w*r.uniform(.05,.15),w*r.uniform(.04,.09)+1,r.choice((c[1],'#6d655d',c[2],c[2],'#a5b07a')),'opacity=".85"')
trunk(470,506,24,520,10);trunk(556,494,15,500,-6) if 0 else trunk(690,488,13,490,8);trunk(742,482,10,480,-8);trunk(186,612,20,640,-26,c=('#b0a79e','#7a7169','#dcd6ce'))
P('M172 616Q186 604 204 618Z','#6f9a3f')
# the great tree
trunk(338,596,62,560,26)
P('M344 60Q352 20 340 -6H396Q392 30 390 70Z','#c9c2ba')
def br(d,w,c='#b5ada4'):L(d,'#7a7169',w+2);L(d,c,w)
for d,w in(('M352 170Q300 110 250 96T120 30T40 -6',13),('M356 230Q330 190 290 176T190 130T70 116',10),('M372 130Q440 90 500 92T640 40T760 10',13),('M374 210Q450 170 520 176T680 150T900 170',11),('M368 270Q430 250 470 262T610 300T740 306',8),('M250 96Q230 60 236 -6',7),('M500 92Q520 50 516 -6',7),('M640 40Q700 60 780 56T900 40',7),('M520 176Q560 210 620 214T760 240',6),('M290 176Q250 180 214 210T120 250',6),('M680 150Q720 120 790 114T900 96',5),('M190 130Q150 150 130 190',4),('M366 60Q420 30 430 -6',9)):br(d,w)
with evergreen():
    for cx,cy,sx,sy,n in((90,60,60,40,34),(180,190,60,34,44),(250,240,60,26,34),(270,140,40,20,20),(520,250,60,26,40),(640,300,60,26,44),(740,250,50,30,34),(850,180,40,24,28),(620,110,60,34,36),(780,70,60,30,34),(480,40,40,26,24),(860,300,40,30,22),(430,310,40,20,22),(560,20,40,16,16),(700,180,50,16,18),(110,300,40,30,24),(300,300,50,24,24),(20,240,24,40,16),(330,40,60,26,20)):
        for _ in range(n):leaf(cx+r.gauss(0,sx*.62),cy+r.gauss(0,sy*.62),r.uniform(.8,1.35),r.choice(('#e0a83a','#d9822b','#f0c14b','#c9602f','#e8b84a','#b5452f','#f5d060','#a9a03f')),r.uniform(0,360),r.choice(('oval','oval','oak')))
    P('M300 606Q318 560 316 520Q330 560 336 604Z','#7f9f45','opacity=".85"');[E(x,y,a,b,'#7f9f45','opacity=".8"') for x,y,a,b in((322,470,7,20),(364,560,9,12),(330,400,5,16),(388,596,20,6))]
# mossy log with mushrooms, ferns
with evergreen():
    P('M36 806Q30 780 54 774L268 742Q288 744 288 764Q288 780 272 784L66 822Q42 826 36 806Z','#6b4a34');P('M46 778Q150 750 270 742Q286 746 286 760Q200 760 130 778T44 794Z','#7f9f45');E(278,763,13,20,'#d9b184');E(278,763,8,13,'none','stroke="#a5703f" stroke-width="2"');[L(d,'#4a3222',2.4) for d in('M70 806L150 792','M160 794L240 776')]
    for x,y,s in((24,744,1),(440,600,.7),(884,640,.9)):
        for a in(-46,-30,-14,4,20,36,50):L(f'M{x} {y}q{a*.5*s:.0f} {-40*s:.0f} {a*s:.0f} {(-52+abs(a)*.6)*s:.0f}',r.choice(('#6f8f3f','#8fae4a','#c9a03a')),4.6*s);[L(f'M{x+a*s*q:.0f} {y-52*s*q*(1.1-abs(a)*.008):.0f}l-6 5M{x+a*s*q:.0f} {y-52*s*q*(1.1-abs(a)*.008):.0f}l6 4','#9ab552',2.2) for q in(.45,.65,.85)]
shroom(110,776,1.05,'#c98f4a');shroom(136,770,.8,'#b5652f');shroom(208,758,.9,'#d9a05a')
# walkers on the old road, somebody looking at the stones; hedgehog, robin, dog
person(728,800,176,'#c9301f','#3a4a6a','#c9c2ba',SKIN[0],neck='#e8b23a',hat='wool',hatc='#2f6a8f',arms=[(UPR,None),(DN,None)]);L('M700 706L690 804','#a5703a',5)
person(812,812,184,'#3f6f5a','#4a3f38','#d8d4cc',SKIN[1],neck='#d9762f',hat='flat',beard='#d8d4cc',arms=[(HOLD,None),(DNR,None)]);L('M842 716L852 816','#a5703a',5)
back(476,752,120,'#e0a83a','#2c4f8a','#6b3f22',SKIN[0],arms=[('M-20 -108Q-34 -92 -28 -76',None),('M20 -108Q34 -120 44 -128',None)]);R(462,662,28,34,'#d9452b','rx="6"');R(466,676,20,14,'#a8321c','rx="3"')
dog(590,846,.8,'#c98f55','#7a4a2c',-1);hedgehog(340,868,1.35,1);robin(250,744,.9,1);pile(150,892,.95);squirrel(424,690,.95,-1) if 0 else None
[nut(x,y,1.1,a) for x,y,a in((420,874,20),(446,884,-14))];leaf(270,832,1.7,'#f5c05a',30,'oak');leaf(520,884,1.8,'#c9452f',100,'maple');leaf(404,812,1.5,'#f0a94a',200,'oak');leaf(888,870,1.8,'#f5c05a',60,'maple');leaf(644,892,1.6,'#e08a35',130,'oak')
