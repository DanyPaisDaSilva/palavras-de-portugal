# from the photo: seen from the open end of the square; white church with grey corner stones and two square towers, pointed gable, dark red doors; two very long wings with arcades, walled-up windows and chimneys; stone cross on three square steps right of centre. Autumn: showers just over, puddles, wind, bird watchers (the cape is where the birds leave for Africa)
skyf('fall',421,470);GR='floor';SK=2;FALL=False
pc(90,70,.8,'#fff','#c9c6d6');pc(300,96,.62,'#fff','#c9c6d6');pc(742,60,.86,'#fff','#c9c6d6');pc(520,40,.5,'#fff','#c9c6d6');pc(866,140,.4,'#fff','#c9c6d6');pc(470,170,.46,'#fff','#d5c9cf');pc(130,176,.4,'#fff','#d5c9cf');vee(480,96,1.15,11);vee(236,26,.8,7);birds((610,96,1.2),(640,120,.9),(18,140,1.1),(62,150,.9));starlings(556,238,26,40,30,4)
W,WS,GS,GD,GL_='#fbf6ea','#ded9d6','#a5988a','#7d7166','#c6bbab'
# ---- side buildings and the church, in the measures of the enlarged photo
A('<g transform="translate(330 434) scale(.3) translate(-740 -865)">')
for x0,x1,ax in((150,315,236),(1165,1322,1236)):
    R(x0,600,x1-x0,268,W if x0<300 else WS);P(f'M{x0-6} 604L{x0+20} 545H{x1-4}V604Z','#c96a48');[L(f'M{x} 602l4 -52','#a5502f',5) for x in range(x0+16,x1-10,22)];R(ax-30,622,62,80,GD);R(ax-20,632,42,60,'#6b5a55')
    round_arch(ax-52,726,106,142,'#f3e2c4' if x0<300 else '#6f5a4c');R(x0,860,x1-x0,10,GD)
def towr(x,k):
    R(x-90,460,180,408,W);R(x-90,460,34,408,GS);R(x+56,460,34,408,GD);R(x-90,810,180,58,GD);R(x-90,810,180,8,GS);[(R(x-16,y,32,46,GS),R(x-9,y+6,18,34,'#4a3f3c')) for y in(490,582,680)]
    R(x-86,270,172,188,'#b5a797');R(x-86,270,60,188,GS);[R(x-80+ (i%3)*52+(i//3%2)*20,286+(i//3)*28,34,6,GD,'opacity=".55"') for i in range(18)];R(x-34,310,68,120,GL_);round_arch(x-22,320,44,100,'#3f3634');C(x,366,13,'#d9a52a');R(x-6,340,12,18,'#b5842a')
    R(x-100,448,200,18,GL_);R(x-100,462,200,7,GD);R(x-98,252,196,20,GL_);R(x-98,268,196,7,GD)
    for a in(-82,82):P(f'M{x+a-15} 252L{x+a-9} 218L{x+a} 196L{x+a+9} 218L{x+a+15} 252Z',GD)
    P(f'M{x-48} 252Q{x-40} 214 {x} 204Q{x+40} 214 {x+48} 252Z',GS);P(f'M{x-15} 210L{x} 138L{x+15} 210Z',GD);C(x,206,13,GS)
towr(405,0);towr(1075,1)
R(495,450,490,418,W);R(495,450,52,418,GS);R(935,450,52,418,GD);R(522,450,14,418,GL_);R(944,450,14,418,GL_);R(495,812,490,56,GD);R(495,812,490,8,GS)
P('M500 456L745 262L985 456Z',W);L('M500 446L745 256L985 446','#8f8274',30);L('M500 436L745 246L985 436',GL_,8);[P(f'M{x-34} {y+22}Q{x-40} {y-18} {x} {y-20}Q{x+40} {y-18} {x+34} {y+22}Z',GD) for x,y in((658,300),(832,300),(596,350),(894,350))]
R(495,446,490,22,GL_);R(495,464,490,7,GD)
P('M712 320Q745 280 778 320V446H712Z',GS);R(724,332,42,104,'#8d7f72');E(745,362,11,13,GL_);P('M730 432Q732 378 745 376Q758 378 760 432Z',GL_);P('M610 436V400L656 366V436Z',GS);P('M880 436V400L834 366V436Z',GS)
R(727,226,36,28,GS);C(745,218,16,GS);L('M745 214V168M726 184H764',GD,9)
for x in(610,748,886):R(x-40,512,80,104,GS);R(x-46,506,92,12,GL_);R(x-28,526,56,78,'#6f3630');R(x-3,526,6,78,'#8f4c42');R(x-28,562,56,5,'#8f4c42')
for x in(610,886):P(f'M{x-42} 868V752Q{x} 700 {x+42} 752V868Z',GS);P(f'M{x-28} 868V764Q{x} 728 {x+28} 764V868Z','#8a2f2c');R(x-2,740,4,128,'#5f1f20')
R(662,690,168,178,GS);P('M652 694Q700 676 745 618Q790 676 838 694Z',GS);P('M676 684Q716 670 745 638Q774 670 814 684Z',GL_);[P(f'M{x-10} 690V650L{x} 616L{x+10} 650V690Z',GD) for x in(678,814)];R(686,700,16,168,GL_);R(788,700,16,168,GL_);R(706,726,80,142,'#8a2f2c');R(743,726,5,142,'#5f1f20');R(706,726,80,8,GD)
Z()
# ---- the two wings
def wing(x0,x1,tp,ev,gr,n,win_w,ch,lit):
    """x0 far end, x1 near end; tp, ev, gr: (far y, near y) of roof top, eaves and ground"""
    F=lambda p,x:p[0]+(p[1]-p[0])*(x-x0)/(x1-x0);Y=lambda x,f:F(ev,x)*(1-f)+F(gr,x)*f;V=330;d0,d1=x0-V,x1-V;q=d1/d0
    X=lambda i:V+d1/(1+(q-1)*i/n);w0,w1=(W,WS) if lit else (WS,W)
    for a,b,h in ch:x=X(a);k=abs(x-V)/330;R(x-11*k*b,F(tp,x)-26*k*h,22*k*b,34*k*h+8,'#e6dccb');R(x-11*k*b,F(tp,x)-26*k*h,8*k*b,34*k*h+8,GS);R(x-13*k*b,F(tp,x)-29*k*h,26*k*b,6*k,GD)
    poly([(x0,tp[0]),(x1,tp[1]),(x1,ev[1]+4),(x0,ev[0]+2)],'#cf7450');m=int(n*3.2)
    for i in range(m+1):x=V+d1/(1+(q-1)*i/m);xx=x+(x-V)*.02;L(f'M{x:.1f} {F(tp,x):.1f}L{x+(x-V)*.03:.1f} {F(ev,min(x+(x-V)*.03,900) if x1>V else x):.1f}','#a5502f',max(1,abs(x-V)/170))
    L(f'M{x0} {tp[0]}L{x1} {tp[1]}','#e8a07c',4);poly([(x0,ev[0]),(x1,ev[1]),(x1,gr[1]),(x0,gr[0])],w0);poly([(x0,ev[0]),(x1,ev[1]),(x1,ev[1]+9),(x0,ev[0]+3)],GS)
    for i in range(n):
        a,b=X(i+.12),X(i+.88);c=(a+b)/2;dy=abs(b-a);k=abs(c-V)/570
        P(f'M{a:.1f} {F(gr,a):.1f}V{Y(a,.7):.1f}Q{a:.1f} {Y(a,.55):.1f} {c:.1f} {Y(c,.545):.1f}Q{b:.1f} {Y(b,.55):.1f} {b:.1f} {Y(b,.7):.1f}V{F(gr,b):.1f}Z','#8a6550')
        s=a if x1>V else a;P(f'M{b:.1f} {F(gr,b):.1f}V{Y(b,.7):.1f}Q{b:.1f} {Y(b,.58):.1f} {c:.1f} {Y(c,.56):.1f}Q{(b+c)/2:.1f} {Y(c,.62):.1f} {b+(a-b)*.3:.1f} {Y(b,.74):.1f}V{F(gr,b):.1f}Z','#5f4438')
        L(f'M{a:.1f} {Y(a,.7):.1f}Q{a:.1f} {Y(a,.55):.1f} {c:.1f} {Y(c,.545):.1f}Q{b:.1f} {Y(b,.55):.1f} {b:.1f} {Y(b,.7):.1f}',GS,max(1.6,8*k))
        if k>.42:p,u=c-dy*.02,dy*.2;poly([(p-u,Y(p-u,.72)),(p+u*.6,Y(p+u*.6,.72)),(p+u*.6,Y(p+u*.6,.92)),(p-u,Y(p-u,.92))],'#a88468')
    for i in range(n+1):
        e=(X(max(0,i-.13)),X(min(n,i+.13)));x=(e[0]+e[1])/2;poly([(e[0],Y(e[0],.7)),(e[1],Y(e[1],.7)),(e[1],F(gr,e[1])),(e[0],F(gr,e[0]))],GL_ if lit else '#b5a898');L(f'M{e[0]:.1f} {Y(e[0],.7):.1f}L{e[1]:.1f} {Y(e[1],.7):.1f}',GD,max(1.4,6*abs(x-V)/570))
    for i in range(n):
        if i%5==3:continue
        a,b=X(i+.5-win_w/2),X(i+.5+win_w/2);poly([(a,Y(a,.1)),(b,Y(b,.1)),(b,Y(b,.42)),(a,Y(a,.42))],GS);c=(a+b)/2;e=(b-a)*.2;poly([(a+e,Y(a+e,.15)),(b-e,Y(b-e,.15)),(b-e,Y(b-e,.37)),(a+e,Y(a+e,.37))],'#d9d2c6' if i%3 else '#8a93a5');L(f'M{a:.1f} {Y(a,.42):.1f}L{b:.1f} {Y(b,.42):.1f}',GD,max(1.2,5*abs(c-V)/570))
    poly([(x0,gr[0]-1),(x1,gr[1]-3),(x1,gr[1]+4),(x0,gr[0]+2)],GD,'opacity=".6"')
wing(160,0,(352,218),(364,252),(434,486),9,.4,((1.2,1.2,1.9),(3.4,1,1.7),(5,1,1.6),(6.4,1,1.6),(7.6,1,1.6)),False)
wing(504,900,(362,132),(376,196),(434,532),15,.36,((2.6,1.5,1.5),(6.5,1.4,1.4),(9,1.6,1.4),(11.6,1.3,1.3)),True)
# ---- the bare earth square, damp after the shower
GP('M0 484L160 434H504L900 530V900H0Z','#e3bb82','#d2a263');r=random.Random(5)
for i in range(130):y=440+460*r.random()**1.5;k=(y-430)/470;x=r.uniform(0,900);t=434+ (max(0,160-x)*.32 if x<160 else max(0,x-504)*.25);w=r.uniform(20,60)*(.3+k*1.4);(E(x,max(y,t+10),w,w*.09,r.choice(('#c99a5c','#efcd98','#bf8f55')),f'opacity="{r.uniform(.35,.75):.2f}"'))
P('M200 434Q250 600 120 900H330Q400 600 372 434Z','#eed0a0','opacity=".55"')
[puddle(x,y,w,'#a9cbe0') for x,y,w in((250,560,44),(424,664,58),(96,640,52),(330,840,78),(846,640,46),(60,790,40))];
for x0,x1,y0,y1,n in((0,120,506,540,12),(560,880,470,545,0),(740,896,560,600,12),(820,896,700,880,10),(0,60,820,892,8)):tufts(x0,x1,y0,y1,n,('#8f9a45','#b5a855','#6f7f3a'))
# long shadow of the cross and the steps
P('M520 800L700 770L900 842V868L560 838Z','#7a5636','opacity=".28"');L('M650 790L900 858','#7a5636',13,'opacity=".25"')
# ---- stone cross on its three steps
S1,S2,S3='#b9aa98','#93857a','#dcd0be'
def step(cx,y,w,h,d):
    """one square step seen with its left corner towards us: cx,y front corner foot; w to the right, d to the left"""
    poly([(cx,y),(cx+w,y-w*.055),(cx+w,y-w*.055-h),(cx,y-h)],S1);poly([(cx,y),(cx-d,y-d*.52),(cx-d,y-d*.52-h),(cx,y-h)],S2);poly([(cx,y-h),(cx+w,y-w*.055-h),(cx+w-d*.86,y-w*.055-h-d*.5),(cx-d,y-d*.52-h)],S3)
    [R(cx+r.uniform(.05,.85)*w,y-h*.55-r.uniform(0,.3)*h-w*.03,r.uniform(12,24),4,S2,'opacity=".6" rx="2"') for _ in range(5)]
step(572,824,272,36,84);step(590,772,210,34,60);step(608,726,150,32,42)
poly([(614,690),(716,682),(716,596),(614,602)],S1);poly([(614,690),(588,676),(588,592),(614,602)],S2);poly([(610,604),(720,597),(700,572),(690,560),(630,562),(600,576),(584,592)],S3);poly([(622,582),(700,577),(690,560),(630,562)],S1)
P('M638 566L642 262H676L684 562Z',S1);P('M638 566L642 262H652L650 565Z',S2);[C(660+r.uniform(-12,16),r.uniform(290,550),r.uniform(1.6,4),r.choice(('#e8dfd0','#8a7d70','#cdbf9a'))) for _ in range(44)]
P('M560 334L572 322H748L762 334L748 348H572Z',S1);P('M560 334L572 348H748L762 334L748 340H572Z',S2);[C(r.uniform(574,746),r.uniform(326,344),2.2,'#e8dfd0') for _ in range(14)]
P('M640 322V250L650 238V226H668V238L680 250V322Z',S1);P('M640 322V250L650 238V226H656V322Z',S2);R(638,262,46,9,S3);R(646,220,26,9,S3)
# ---- people: walkers, bird watchers, a child in a puddle, all in coats
person(232,474,44,'#c9452f','#2d3340',neck='#fff6e2');person(256,476,42,'#3f6f8f','#4a4038',hat='flat');person(420,470,42,'#8a4a8f','#2d3340',hat='wool');person(480,500,56,'#e0a83a','#3f4a5a',neck='#c9452f',hat='wool',hatc='#2f6a8f');person(330,508,56,'#3f7a52','#4a4038','#b9b4ad',beard='#d8d4cc',hat='flat');dog(366,512,.32,'#fff','#8a5a36')
# telescope and the two watchers
back(136,752,172,'#4f6f4a','#5a4a3a','#6b4a34',hat='flat',arms=[(UPR,None),(DN,None)])
L('M210 660L184 756M210 660L240 756M210 660L212 750','#2f3a44',5);G(212,650,1,1,-24);R(-34,-10,70,19,'#3a4654','rx="7"');R(30,-13,22,25,'#56657a','rx="5"');R(-44,-6,14,12,'#1f2730','rx="4"');Z()
person(302,776,164,'#c9702f','#3f4f6a','#8a5a2c',SKIN[0],neck='#2f6a8f',hat='wool',hatc='#f3e2c0',arms=[('M-18 -110Q-34 -112 -10 -136',None),('M18 -110Q34 -112 12 -136',None)]);G(302,776,164/150);R(-12,-143,10,13,'#2f3a44','rx="3"');R(3,-143,10,13,'#2f3a44','rx="3"');R(-3,-140,7,5,'#2f3a44');Z()
person(430,884,128,'#e8b23a','#c9452f','#4a3426',SKIN[1],neck='#3f7a52',hat='wool',hatc='#c9452f',arms=[(UP,None),(UPR,None)]);[L(f'M{x} {y}q{a} -18 {a*1.7} -6','#d3e9f4',4.4) for x,y,a in((404,876,-12),(396,884,-16),(456,876,12),(466,884,16))];E(430,884,58,11,'#a9cbe0','opacity=".85"');E(430,884,40,6,'#fff','opacity=".5"')
# an old couple with an umbrella
person(782,892,170,'#5a4a7a','#6a4a4a','#cfcac2',SKIN[0],skirt=True,neck='#e0a83a',bun=True,arms=[(DN,None),(UPR,None)]);person(852,892,176,'#6d5a48','#3a3f4f','#cfcac2',SKIN[1],neck='#c9452f',hat='flat',arms=[(DN,None),(HOLDR,None)]);umbrella(822,732,.98,'#2f7a8f','#f3e2c0',6)
dog(196,880,.86,'#e6d2ae','#a5743f');stand(60,722,.95,1);pigeon(520,872,1.05);pigeon(556,888,.95,-1,'#e8ecf0');gull(318,196,1.02);person(430,622,98,'#2f5f7a','#5a4a3a','#4a3426',SKIN[1],neck='#e0a83a',hat='flat',arms=[(FW,None),(DN,None)]);L('M462 556L470 622','#8d5a36',3.4);person(494,616,92,'#a5452f','#3f4a5a','#8a5a2c',neck='#fff6e2',hat='wool',hatc='#e0a83a')
