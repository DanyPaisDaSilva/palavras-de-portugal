# from the photo: the long golden-brown bridge rising to the right, white church of Santo António with its ornate tower at the left end, palm, blue hills; on the near sand the big Monday market in autumn
skyf('mist',721,330);GR='floor';SK=1
GREEN=.05
S=1.6;X=lambda p:(p-105)*S;Y=lambda p:(p-165)*1.85
def gc(x,y,s):pc(x,y,s,'#fffaf0','#e3d3c4')
i='cs';A(f'<defs>{grad(i,(0,"#5b9fce"),(.5,"#b9d8e2"),(1,"#fbe2bd"))}</defs>');R(0,0,900,330,f'url(#{i})')
group('cena')
gc(120,44,.5);gc(420,40,.62);gc(596,72,.42);gc(840,46,.6);vee(716,34,.95,9);birds((520,110,1.1),(690,110,1),(800,112,1.1),(170,92,.9))
# blue hills, golden woods, the palm
P('M0 330V150Q30 118 74 122T150 168T250 196V330Z','#6f9db0');P('M150 330V196Q220 160 300 164T400 172T470 186V330Z','#7fa9b8');P('M320 330V176Q372 146 410 150Q470 160 540 196T900 214V330Z','#6d9aad');P('M380 170Q410 154 440 162T500 188Q440 180 380 170Z','#c9b58a','opacity=".7"');[C(x,y,4,'#4f7f8f') for x,y in((48,124),(58,121),(66,121),(76,122),(90,128))];L('M80 122V104','#5a6a74',2)
mistband(196,30,.55,'#fff6e6')
woods(236,40,8,17,20,0,140);woods(232,34,9,18,12,230,560);woods(222,26,9,18,14,500,900)
[ft(x,y,s,h) for x,y,s,h in((262,236,.5,'gold'),(300,236,.62,'orange'),(338,236,.55,'gold'),(384,236,.7,'red'),(420,232,.5,'gold'),(566,226,.62,'gold'),(606,222,.52,'orange'),(652,216,.6,'red'),(700,212,.55,'gold'),(8,262,.7,'gold'),(52,256,.45,'orange'))]
with evergreen():[tree(x,y,w,h,'#3d6a52','#4f8064') for x,y,w,h in((182,200,16,40),(204,202,16,44),(116,196,14,36))]
palm(20,262,.62)
# vineyard, wall and bank at the far side
R(0,258,96,30,'#a5714a');bricks(0,258,96,28,16,'#7f5436',.5);[bush(x,258,10,'#8f8a3a','#b5a045','#d9c45a') for x in(6,28,50,72)];P('M0 288H130L180 306V314H0Z','#94a052')
# ---- church: white walls, granite corners, red roof
G_='#a89878';GD='#7d6c52';GL_='#cfc0a0';W='#fffaf0'
P(f'M{X(159)} {Y(292)}V{Y(265)}L{X(262)} {Y(277)}V{Y(290)}Z',W);P(f'M{X(157)} {Y(270)}L{X(161)} {Y(263)}H{X(196)}L{X(203)} {Y(258)}L{X(213)} {Y(269)}L{X(246)} {Y(271)}L{X(258)} {Y(279)}Z','#d9573a');P(f'M{X(196)} {Y(266)}L{X(203)} {Y(258)}L{X(212)} {Y(270)}Z','#a8432f');[L(f'M{X(163+i*5)} {Y(264.500)}l{-3} 9','#a8432f',1.6) for i in range(17)];L(f'M{X(157)} {Y(270.500)}L{X(258)} {Y(279.500)}',G_,4)
[R(X(p)-3,Y(a),6,Y(b)-Y(a),G_) for p,a,b in((160,268,293),(212,273,292),(235,275,290))];[(R(X(p)-6,Y(a)-3,12,Y(b)-Y(a)+5,G_),R(X(p)-3.500,Y(a),7,Y(b)-Y(a),'#5a4a42')) for p,a,b in((190,283,291),(220,283,290),(228,284,290))]
P(f'M{X(138)} {Y(296)}V{Y(272)}L{X(141)} {Y(264)}L{X(149)} {Y(255)}L{X(157)} {Y(264)}L{X(160)} {Y(272)}V{Y(295)}Z',W);P(f'M{X(138)} {Y(272)}L{X(141)} {Y(264)}L{X(149)} {Y(255)}L{X(157)} {Y(264)}L{X(160)} {Y(272)}','none',f'stroke="{G_}" stroke-width="5"');[R(X(p)-3,Y(270),6,Y(296)-Y(270),G_) for p in(139,159)];C(X(149),Y(272),7,G_);C(X(149),Y(272),4.5,'#5f7f98');cross(X(149),Y(255),.62,GD);[pin(X(p),Y(266),18,5) for p in(139.5,159)];P(f'M{X(135)} {Y(284)}L{X(143)} {Y(279)}L{X(153)} {Y(284)}V{Y(286)}H{X(135)}Z','#c9553a');R(X(136),Y(285),27,20,W);R(X(144),Y(287),12,17,'#7a3b2c');cross(X(202.500),Y(262),.55,GD)
# ornate bell tower
tx=X(254);tw=38
R(tx-tw/2,Y(262),tw,Y(290)-Y(262),W);[R(tx+a,Y(262),7,Y(290)-Y(262),G_) for a in(-tw/2,tw/2-7,-3)];C(tx+9,Y(268),4.5,GD);R(tx-tw/2-4,Y(260)-3,tw+8,7,GL_);R(tx-tw/2,Y(234),tw,Y(260)-Y(234),G_);R(tx-tw/2,Y(234),tw*.4,Y(260)-Y(234),GD,'opacity=".5"');[ (round_arch(tx+a,Y(241),11,26,'#4a3a34'),C(tx+a+5.5,Y(241)+16,3.4,'#e5a823')) for a in(-15,3)];R(tx-tw/2-5,Y(232)-2,tw+10,7,GL_);[(R(tx+a-2.5,Y(232)-14,5,14,G_),P(f'M{tx+a-3} {Y(232)-13}L{tx+a} {Y(232)-28}L{tx+a+3} {Y(232)-13}Z',GD)) for a in(-19,19)]
y=Y(232)-2;P(f'M{tx-14} {y}Q{tx-3} {y-10} {tx-5} {y-20}Q{tx-14} {y-24} {tx-13} {y-31}Q{tx-3} {y-36} {tx-2} {y-52}H{tx+2}Q{tx+3} {y-36} {tx+13} {y-31}Q{tx+14} {y-24} {tx+5} {y-20}Q{tx+3} {y-10} {tx+14} {y}Z','#e9edf0');P(f'M{tx-14} {y}Q{tx-3} {y-10} {tx-5} {y-20}Q{tx-14} {y-24} {tx-13} {y-31}Q{tx-3} {y-36} {tx-2} {y-52}M{tx+2} {y-52}Q{tx+3} {y-36} {tx+13} {y-31}Q{tx+14} {y-24} {tx+5} {y-20}Q{tx+3} {y-10} {tx+14} {y}','none',f'stroke="{GD}" stroke-width="3.4"');L(f'M{tx} {y-52}V{y-72}M{tx-6} {y-63}h12',GD,3)
# ---- the bridge
B,BD,BL='#b9804f','#7f5434','#e0b684';DK=lambda p:Y(288.500-(p-262)*.0705)
P(f'M{X(150)} {Y(299)}L{X(262)} {DK(262)-1}L{X(700)} {DK(700)}V{Y(334)}H{X(184)}V{Y(322)}H{X(150)}Z',B)
P(f'M{X(150)} {Y(299)}L{X(178)} {Y(296)}V{Y(323)}H{X(150)}Z','#a59a55','opacity=".6"')
pbricks([(X(152),Y(299)),(X(262),DK(262)),(X(700),DK(700)),(X(700),Y(333)),(X(186),Y(330))],BD,190,.55);pbricks([(X(152),Y(299)),(X(262),DK(262)),(X(700),DK(700)),(X(700),Y(333)),(X(186),Y(330))],BL,110,.6)
P(f'M{X(150)} {Y(298)}L{X(262)} {DK(262)-4}L{X(700)} {DK(700)-5}V{DK(700)+6}L{X(262)} {DK(262)+6}L{X(150)} {Y(303)}Z',BL);L(f'M{X(150)} {Y(303)}L{X(262)} {DK(262)+8}L{X(700)} {DK(700)+8}',BD,2.6)
def pt(a,b,t,base):
    """pointed arch; a, b feet, t top, in photo measures"""
    m=(a+b)/2;d=lambda u,v:f'M{X(a)+u:.0f} {Y(base)}Q{X(a)+u:.0f} {Y(t+(base-t)*.38):.0f} {X(m):.0f} {Y(t)+v:.0f}Q{X(b)-u:.0f} {Y(t+(base-t)*.38):.0f} {X(b)-u:.0f} {Y(base)}Z';P(d(-5,-7),BL);P(d(0,0),'#4f382a');k=len(o);A(f'<clipPath id="a{k}"><path d="{d(0,0)}"/></clipPath><g clip-path="url(#a{k})">');w=X(b)-X(a)
    c0=X(a)+w*.36;P(f'M{c0} {Y(base)}Q{c0} {Y(t+(base-t)*.45):.0f} {X(m)+w*.14:.0f} {Y(t)+w*.06:.0f}H{X(b)+9}V{Y(base)}Z','#d9e3da');woods(Y(base)-26,int(w/5),6,12,12,c0,X(b)+8);R(c0-20,Y(base)-9,w,12,'#a0a552');P(f'M{c0-w*.5} {Y(base)+2}V{Y(t)-4}H{X(m)+w*.12}Q{c0} {Y(t+(base-t)*.45):.0f} {c0} {Y(base)+2}Z','#5f4330');Z()
for a,b,t,base in((184,206,302,326),(226,264,299,330),(295,339,297,331),(373,429,292,332),(471,539,286,333),(592,678,280,335)):pt(a,b,t,base)
for a,b,t,h in((276,286,297,320),(352,364,293,321),(445,459,287,321),(558,576,284,314)):round_arch(X(a),Y(t),X(b)-X(a),Y(h)-Y(t),'#4f382a')
# feet of the piers
for a,b,t,f in((264,296,320,331),(338,374,320,332),(425,472,320,333),(536,592,314,335)):R(X(a),Y(t),X(b)-X(a),Y(f)-Y(t),'#c98f5c');R(X(b)-(X(b)-X(a))*.24,Y(t),(X(b)-X(a))*.24,Y(f)-Y(t),BD);bricks(X(a),Y(t),(X(b)-X(a))*.8,Y(f)-Y(t),6,BD,.6);R(X(a)-3,Y(t)-3,X(b)-X(a)+6,5,BL)
# lamps and walkers on the bridge
for p in(262,340,476,586,640):q=DK(p)-3;L(f'M{X(p)} {q}v-40m-1 4h-10','#3a3f4a',3);P(f'M{X(p)-16} {q-34}h10l-2 11h-6Z','#ffd77a');R(X(p)-4,q-16,8,4,'#c9452f')
for p,c,l,n in((300,'#c9452f','#2d3340','#fff'),(309,'#2f6a8f','#3a3440','#e8b23a'),(396,'#3f7a52','#4a3a30','#c9452f'),(438,'#8a4a8f','#2d3340','#fff'),(532,'#e0a83a','#3a3440','#2f6a8f'),(541,'#b5452f','#2d3340','#fff'),(618,'#2f6a8f','#4a3a30','#c9452f')):person(X(p),DK(p)+7,40,c,l,pick(['#4a3426','#2b2320','#b9b4ad']),neck=n)
P(f'M{X(150)} {Y(302)}L{X(262)} {DK(262)+2}L{X(700)} {DK(700)+1}V{DK(700)+7}L{X(262)} {DK(262)+7}L{X(150)} {Y(305)}Z',BL)
Z()
# ---- the river with the mirror image, golden water plants
i='rv';A(f'<defs>{grad(i,(0,"#f3d9b5"),(.35,"#a9c4c9"),(1,"#6f9fb5"))}</defs>');R(0,310,900,340,f'url(#{i})')
mirror('cena',316,.5,(0,316,900,300));R(0,308,900,6,'#fff6e0','opacity=".75"')
for x0,x1,y0,y1,n in((0,300,336,372,70),(330,700,328,346,50),(560,900,356,396,80),(0,180,420,452,34),(420,620,440,466,30)):
    for _ in range(n):E(rnd(x0,x1),rnd(y0,y1),rnd(5,13),rnd(1.6,3),pick(['#c9a53a','#a59a45','#e0c05a','#b5863a']))
ripples(330,560,26,'#fff8ea');swan(250,430,.95);swan(330,452,.8,-1);duck(700,452,.95);duck(752,470,.9,-1);duck(840,430,.85)
rowboat(540,520,1,'#2f6a4f','#f0d9a0');G(540,500,.72);person(-6,4,130,'#8a5a34','#3a3440','#b9b4ad',SKIN[1],arms=[(FW,None),(HOLD,None)],hat='flat',neck='#c9452f');Z();P('M476 497L604 484L601 496L479 508Z','#f0d9a0');P('M480 508L601 496L592 522Q540 532 492 526Z','#2f6a4f');L('M572 470L640 520','#a5703a',4)
litter(20,880,400,560,22,1.7)
# ---- the sand of the Monday market
GP('M0 900V604Q160 570 330 586T620 580T900 596V900Z','#ecd6ab','#cfa873');L('M0 604Q160 570 330 586T620 580T900 596','#fff3d6',5);[E(rnd(0,900),rnd(620,890),rnd(14,40),3.4,'#c49c66','opacity=".5"') for _ in range(34)];litter(0,900,612,760,22,1.5)
def stall(x,y,w,c1,c2,h=150):
    """market stall: x left, y ground"""
    [R(a,y-h,5,h,'#8d6a48') for a in(x+8,x+w-13)];R(x+8,y-h+18,w-16,h-78,'#7d5a42','opacity=".28"')
    n=int(w/24);q=w/n;P(f'M{x+14} {y-h-32}H{x+w-14}L{x+w+8} {y-h+8}H{x-8}Z',c1)
    for k in range(0,n,2):a=x-8+(w+16)*k/n;b=x-8+(w+16)*(k+1)/n;a2=x+14+(w-28)*k/n;b2=x+14+(w-28)*(k+1)/n;P(f'M{a2:.0f} {y-h-32}H{b2:.0f}L{b:.0f} {y-h+8}H{a:.0f}Z',c2)
    for k in range(n):a=x-8+(w+16)*k/n;b=x-8+(w+16)*(k+1)/n;P(f'M{a:.0f} {y-h+7}H{b:.0f}V{y-h+15}Q{(a+b)/2:.0f} {y-h+30} {a:.0f} {y-h+15}Z',c1 if k%2 else c2)
def table(x,y,w,c='#a5703f'):R(x,y-58,w,14,'#c99058');R(x,y-46,w,46,c);[R(x+i*22,y-46,3,46,'#7d5233') for i in range(int(w/22)+1)]
# stall 1: chestnuts, corn, pumpkins
stall(18,770,250,'#c9452f','#fff6e2');person(100,768,140,'#5a7a4a','#3a3440','#b9b4ad',SKIN[1],skirt=True,arms=[(HOLD,None),(HIPR,None)],scarf='#2f5f8a',apron='#fff6e2');person(196,768,146,'#8a5a34','#3a3440','#4a3426',SKIN[0],arms=[(HOLD,None),(UPR,None)],hat='flat',neck='#e8b23a',beard='#4a3426');table(12,790,262);basket(56,734,.72,'chestnuts',False);basket(118,734,.72,'corn',False);basket(178,734,.72,'apples',False);pumpkin(236,736,.62)
# stall 2: enamel and clay pots, scarves
stall(332,752,230,'#2f7a8f','#ffe9b5',142);[(R(352+i*40,634,32,40,c),[C(360+i*40+(j%2)*14,642+j*9,3,d) for j in range(4)],[L(f'M{354+i*40+j*7} 674v7',c,2.4) for j in range(5)]) for i,(c,d) in enumerate((('#c9201c','#f4c52c'),('#1f3f8a','#fff'),('#1b6a45','#f4c52c')))];person(518,750,140,'#a5452f','#3a3440','#6a5548',SKIN[0],skirt=True,arms=[(HIP,None),(HOLDR,None)],neck='#fff6e2',bun=True);table(326,772,242,'#6f8a7a')
def jar(x,y,s,c,cd):G(x,y,s);L('M16 -40Q40 -38 18 -12',cd,6);P('M-12 -50H14L18 -38Q28 -14 14 0H-12Q-26 -14 -16 -38Z',c);P('M-12 -50H-4L-6 -38Q-16 -14 -4 0H-12Q-26 -14 -16 -38Z',cd);R(-14,-54,30,6,cd,'rx="3"');L('M-20 -24Q0 -16 22 -24','#f3e6c4',2.6);Z()
[jar(x,716,s,c,d) for x,s,c,d in((352,.8,'#c9703a','#94482a'),(394,.95,'#3f7f8a','#2a5a64'),(438,.8,'#e0a83a','#b07a24'),(478,.62,'#fffdf6','#cfc4b0'))];jar(546,716,.7,'#b5452f','#7f2a20')
# stall 3: cheese, bread, smoked sausages
stall(628,768,256,'#3f7a52','#fff6e2',148);[P(f'M{650+i*17} 640Q{644+i*17} 664 {652+i*17} 682Q{662+i*17} 664 {658+i*17} 640Z',('#8f3a28','#b5502f','#7a2c20')[i%3]) for i in range(6)];L('M644 640H756','#6b4229',4);person(796,766,146,'#fff6e2','#4a3a30','#2b2320',SKIN[2],arms=[(HOLD,None),(HOLDR,None)],hat='flat',apron='#c9452f',neck='#2f6a8f');table(622,788,268,'#8a5a40');[bread(x,732,.5,c) for x,c in((658,'#d9954a'),(708,'#c47f38'))];[(P(f'M{x-20} 730V718Q{x-18} 710 {x} 710Q{x+20} 710 {x+20} 718V730Z','#e8b84a'),E(x,717,20,6,'#f7dc8a')) for x in(762,846)];wine(806,732,.4)
# buyers seen from behind, on the sand in front
person(302,836,150,'#2f5f7a','#3a3440','#4a3426',SKIN[0],neck='#c9452f',hat='wool',hatc='#e0a83a',arms=[(DN,None),(HOLDR,None)]);basket(334,838,.62,'apples')
back(92,874,162,'#7a3f52','#4a3a4a','#c9c4bd',arms=[(DN,None),(DNR,None)],bun=True);basket(130,880,.8,'chestnuts');back(596,872,170,'#c98a2f','#2d3a4a','#5a3a24',arms=[(DN,None),('M18 -110Q34 -118 44 -130',None)]);back(660,876,108,'#c9452f','#2f5f8a','#8a5a2c',arms=[('M-18 -110Q-34 -124 -34 -140',None),(DNR,None)])
person(780,882,164,'#3f6f5a','#5a3a4a','#b9b4ad',SKIN[1],skirt=True,long=True,arms=[(HOLD,None),(DNR,None)],scarf='#8a2f28');basket(824,886,.8,'corn')
# a hen in a wicker crate, pumpkins, a little dog
[pumpkin(x,y,s,c) for x,y,s,c in((196,868,1,('#c9601f','#e8812b','#f5a24a')),(238,886,.8,('#8f8a3a','#b5a53f','#d6c45e')),(168,892,.66,('#c9601f','#e8812b','#f5a24a')))];crate(386,884,.8,'persimmons');crate(462,888,.8,'white');dog(530,884,.66,'#fff6ea','#a5653a');robin(706,884,.62);litter(260,900,884,898,12,1.5)
