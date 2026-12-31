# from the photo: from the foot of the stairs up to the church; two spiral columns in front, two small chapels with pointed roofs, white zigzag stairs edged with dark granite, clipped green shrubs beside them
skyf('fall',622,560);GR='grass';SK=1;GREEN=.0
fc(452,52,.62);birds((440,116,1),(474,134,.85),(292,86,.9),(318,104,.8));fc(610,34,.4);fc(300,40,.44)
S,SD,SL,W,WS='#a99b85','#6f6353','#cdc2ac','#f7f2e6','#d8d0c2'
r=random.Random(9)
# hill woods round the church: dark conifers and yellow, orange and red crowns
P('M0 520V230Q160 200 300 260H600Q760 200 900 230V520Z','#7f8a4a')
woods(268,46,18,30,26,220,340);woods(268,46,18,30,26,560,700)
with evergreen():
    for x,y,q in((40,30,60),(110,10,66),(180,30,58),(214,96,46),(150,110,62),(70,120,64),(20,190,60),(236,40,34)):bush(x,y,q,'#24483a','#33604a','#4f7f5a')
    for x,y,q in((880,20,56),(812,14,50),(860,110,52)):bush(x,y,q,'#24483a','#33604a','#4f7f5a')
for x,y,q,h in((246,176,30,'o'),(272,220,24,'y'),(196,186,40,'y'),(100,214,46,'r'),(20,270,44,'o'),(286,150,18,'y'),(748,60,40,'y'),(700,130,34,'o'),(770,140,44,'r'),(664,196,28,'y'),(722,204,34,'y'),(850,200,48,'o'),(640,232,20,'r'),(890,280,40,'y')):
    c={'o':('#b5552f','#dd7f35','#f5a955'),'y':('#c98a1f','#e8b23a','#f7d66a'),'r':('#8f2f28','#c4452f','#e8764a')}[h]
    with evergreen():bush(x,y,q,*c);[C(x+r.uniform(-.8,.8)*q,y+r.uniform(-.8,.8)*q,3.4,c[2]) for _ in range(9)]
# ---- church (coordinates of the enlarged photo, centre 760)
A('<g transform="translate(450 -3) scale(.5) translate(-760 0)">')
def pinn(x,y,h=40,w=14):P(f'M{x-w/2} {y}L{x-w*.3} {y-h*.35}Q{x-w*.7} {y-h*.6} {x} {y-h}Q{x+w*.7} {y-h*.6} {x+w*.3} {y-h*.35}L{x+w/2} {y}Z',SD)
R(640,408,240,156,S);[R(x,428,58,26,W) for x in(662,800)]
for x in(690,834):R(x-24,462,48,72,W);R(x-15,472,30,56,'#5a6478');L(f'M{x} 472v56M{x-15} 498h30','#e8e2d6',3);P(f'M{x-28} 460L{x} 442L{x+28} 460Z',SL)
R(738,470,46,94,W);P('M744 564V490Q762 466 780 490V564Z','#5a4436');R(728,428,64,26,SL);[R(x,412,9,152,SL) for x in(648,724,790,866)]
P('M632 414L761 336L890 414Z',S);P('M668 406L761 350L854 406Z','#c9b594');C(761,386,14,SD);C(761,386,8,'#5a6478');L('M630 414L761 336L892 414','#7d705e',11);R(626,408,270,12,SL);R(626,418,270,5,SD)
L('M761 334v-50M744 300h34','#4a4238',7)
for x0,f in((525,1),(865,-1)):
    x=x0+65;R(x0,230,130,334,S);R(x0 if f>0 else x0+102,230,28,334,SD,'opacity=".45"');[R(x0+a,236,12,328,SL) for a in(8,110)]
    R(x-30,246,60,112,W);P(f'M{x-20} 348V282Q{x} 248 {x+20} 282V348Z','#3f3a44');P(f'M{x-10} 330Q{x-10} 304 {x} 302Q{x+10} 304 {x+10} 330Z','#e5a823');C(x,333,4,'#c98a1c')
    R(x0-8,360,146,14,SL);R(x0-8,372,146,6,SD);R(x0+22,382,86,20,W);R(x0-10,408,150,14,SL);R(x0-10,420,150,6,SD);R(x0+28,436,74,94,W);R(x-17,448,34,66,'#5a6478');L(f'M{x} 448v66M{x-17} 480h34','#e8e2d6',3);R(x0-4,534,138,8,SL)
    R(x0-12,222,154,14,SL);R(x0-12,234,154,6,SD);R(x0+16,166,98,58,S);R(x0+16,166,24,58,SD,'opacity=".4"');round_arch(x-12,176,24,40,'#3f3a44');R(x0+10,160,110,10,SL)
    pinn(x0+16,224,58,18);pinn(x0+114,224,58,18);pinn(x0+24,162,34,12);pinn(x0+106,162,34,12);P(f'M{x-32} 162Q{x-36} 128 {x-12} 116Q{x-14} 98 {x} 86Q{x+14} 98 {x+12} 116Q{x+36} 128 {x+32} 162Z',S);P(f'M{x-32} 162Q{x-36} 128 {x-12} 116Q{x-14} 98 {x} 86Q{x-14} 124 {x-10} 162Z',SD,'opacity=".6"');C(x,80,7,SD);L(f'M{x} 78V54M{x-8} 64h16','#4a4238',4)
Z()
# ---- white zigzag stairways: dark granite edges, pilasters with vases, statues on both sides
def vase(x,y,s,c=SD):P(f'M{x-5*s} {y}L{x-3*s} {y-5*s}Q{x-9*s} {y-12*s} {x-5*s} {y-18*s}H{x+5*s}Q{x+9*s} {y-12*s} {x+3*s} {y-5*s}L{x+5*s} {y}Z',c);C(x,y-22*s,3.6*s,c)
def statue(x,y,s,c=SD,cl=S):R(x-7*s,y-16*s,14*s,16*s,cl);R(x-9*s,y-18*s,18*s,4*s,SL);P(f'M{x-7*s} {y-18*s}Q{x-9*s} {y-40*s} {x-4*s} {y-46*s}H{x+4*s}Q{x+9*s} {y-40*s} {x+7*s} {y-18*s}Z',c);C(x,y-51*s,4.8*s,c);L(f'M{x+3*s} {y-42*s}l{8*s} {-4*s}',c,3.4*s)
P('M330 278H570L650 482H250Z',W)
Y=[278,300,328,362,404,452,488];N_=len(Y)-1
hw=lambda y:112+(y-278)*.42;hc=lambda y:50+(y-278)*.115
for i in range(N_):
    a,b=Y[i],Y[i+1];P(f'M{450-hc(a)} {a}H{450+hc(a)}L{450+hc(b)} {b}H{450-hc(b)}Z',W if i%2 else '#fffdf6')
    for s in(-1,1):
        X=lambda t,y:450+s*(hc(y)+(hw(y)-hc(y))*t)
        poly([(round(X(0,a),1),a),(round(X(1,(a+b)/2),1),round((a+b)/2,1)),(round(X(0,b),1),b)],WS)
        L(f'M{X(0,a):.1f} {a}L{X(1,(a+b)/2):.1f} {(a+b)/2:.1f}L{X(0,b):.1f} {b}',SD,3+i*.7);L(f'M{X(0,a):.1f} {a-2}L{X(1,(a+b)/2):.1f} {(a+b)/2-2:.1f}',SL,1.4)
        L(f'M{X(1,a):.1f} {a}L{X(.5,(a+b)/2):.1f} {(a+b)/2:.1f}',SD,2+i*.5) if i else None
    L(f'M{450-hc(b)} {b}H{450+hc(b)}',SD,3+i*.6)
for i in range(N_):
    a,b=Y[i],Y[i+1]
    for s in(-1,1):x=450+s*hc((a+b)/2);R(x-3-i*.7,a,6+i*1.4,b-a,S);R(x-3-i*.7,a,2.4+i*.4,b-a,SD,'opacity=".6"');vase(x,a+2,.55+i*.09)
for i in range(1,N_+1):
    b=Y[i]
    for s in(-1,1):x=450+s*(hw(b)+2);statue(x,b+3,.52+i*.09);vase(x+s*(13+i*1.6),b+2-8,.6+i*.08)
# baroque fountains one above the other in the middle, dark granite
for i in range(N_-1,-1,-1):pass
for i in range(N_):
    b=Y[i+1];q=.44+i*.17;P(f'M{450-20*q} {b}Q{450-34*q} {b-10*q} {450-20*q} {b-20*q}Q{450-26*q} {b-34*q} {450-10*q} {b-42*q}Q{450-14*q} {b-56*q} 450 {b-64*q}Q{450+14*q} {b-56*q} {450+10*q} {b-42*q}Q{450+26*q} {b-34*q} {450+20*q} {b-20*q}Q{450+34*q} {b-10*q} {450+20*q} {b}Z',SD);P(f'M{450-9*q} {b-14*q}Q{450-9*q} {b-34*q} 450 {b-36*q}Q{450+9*q} {b-34*q} {450+9*q} {b-14*q}Z','#8fd3e6');L(f'M450 {b-28*q}V{b-6*q}','#eef8fb',4*q);E(450,b-5*q,20*q,5*q,SL);E(450,b-6*q,16*q,3.4*q,'#8fd3e6');C(450,b-50*q,5*q,S);C(450,b-66*q,4.5*q,SL)
# clipped shrubs stay green, on their terraces with grey walls
with evergreen():
    cl=('#3a7a35','#57a03c','#8fce4a')
    def dome(x,y,a,b):P(f'M{x-a} {y}Q{x-a} {y-b*1.25} {x} {y-b*1.25}Q{x+a} {y-b*1.25} {x+a} {y}Z',cl[0]);P(f'M{x-a*.5} {y}Q{x-a*.5} {y-b*1.12} {x+a*.12} {y-b*1.2}Q{x+a} {y-b*1.1} {x+a} {y}Z',cl[1]);P(f'M{x+a*.1} {y-b*.5}Q{x+a*.16} {y-b*1.05} {x+a*.42} {y-b*1.02}Q{x+a*.78} {y-b*.9} {x+a*.72} {y-b*.45}Q{x+a*.5} {y-b*.7} {x+a*.1} {y-b*.5}Z',cl[2])
    for s in(-1,1):
        for dx,y,a,b in((156,300,20,20),(192,298,24,24),(230,304,22,24),(172,334,20,22),(208,338,24,26),(240,346,18,22),(182,370,18,22),(214,380,18,24),(186,406,13,20)):dome(450+s*dx,y,a,b)
for s in(-1,1):
    P(f'M{450+s*184} 402H{450+s*300}V486H{450+s*220}Z',WS);P(f'M{450+s*184} 402H{450+s*300}V409H{450+s*187}Z',SD);P(f'M{450+s*184} 402l{s*36} 84h{s*12}l{-s*36} -84Z',SL);[R(450+s*x-3,416,6,70,S) for x in(238,268)]
with evergreen():
    for s in(-1,1):
        for dx,y,a,b in((214,404,14,20),(244,404,15,24),(272,404,13,18)):dome(450+s*dx,y,a,b)
# ---- terrace wall with red creeper, chapels on top
P('M0 480H352L300 640L160 900H0Z',S);P('M900 480H548L600 640L740 900H900Z',S);pbricks([(0,488),(350,488),(300,700),(0,840)],SD,90,.5);pbricks([(900,488),(550,488),(600,700),(900,840)],SD,90,.5)
[(R(a,474,b-a,10,SL),R(a,484,b-a,5,SD)) for a,b in((0,356),(544,900))];[(R(x,488,14,170,SL),R(x,488,4,170,SD,'opacity=".5"')) for x in(118,300,586,768)]
def chapel(cx,f):
    G(cx,480,.86,f);R(-80,-150,160,150,W);P('M-80 -150H-34V0H-80Z',WS);[R(x,-150,9,150,S) for x in(-82,-38,72)];R(-88,-10,176,12,S);R(-90,-158,180,12,SL);R(-90,-148,180,5,SD)
    P('M-96 -156L-4 -262L4 -262L98 -156Z','#75695c');P('M-96 -156L-4 -262L-30 -156Z','#554b41');[L(f'M{-84+i*17:.0f} {-164-i*20}H{88-i*17}','#8f8272',2,'stroke-dasharray="9 4"') for i in range(5)];C(0,-268,9,S);P('M-6 -272L0 -294L6 -272Z',SD)
    R(-2,-84,50,60,SL);R(4,-78,38,48,'#4a5568');L('M23 -78v48M4 -62h38M4 -46h38','#cfc8ba',2.4);P('M-8 -92Q0 -110 23 -112Q46 -110 54 -92L48 -88Q40 -100 23 -101Q6 -100 -2 -88Z',S);R(-62,-84,12,46,'#4a5568');Z()
chapel(178,1);chapel(722,-1)
with evergreen():
    for _ in range(150):x=r.gauss(178,46);y=496+abs(r.gauss(0,54));(18<x<300 and y<640) and leaf(x,y,r.uniform(.8,1.25),r.choice(('#a5281f','#c9452f','#8f2a24','#d9622f','#b5352a')),r.uniform(0,360),'maple')
    for _ in range(90):x=r.gauss(660,34);y=492+abs(r.gauss(0,52));(590<x<790 and y<640) and leaf(x,y,r.uniform(.8,1.2),r.choice(('#3f7a42','#57964a','#2f6a3a','#7aae52','#c98a2f')),r.uniform(0,360),'maple')
for _ in range(170):x=r.gauss(868,26);y=560+r.random()*250;x<900 and leaf(x,y,r.uniform(.9,1.3),r.choice(('#3f7a42','#57964a','#2f6a3a','#c98a2f','#d9622f','#7aae52')),r.uniform(0,360),'maple',) if 0 else KEEP.append((len(o),len(o)+3)) or leaf(min(890,x),y,r.uniform(.9,1.3),r.choice(('#3f7a42','#57964a','#2f6a3a','#c98a2f','#d9622f','#7aae52')),r.uniform(0,360),'maple')
bush(842,540,30,'#c98a1f','#e8b23a','#f7d66a')
# ---- the broad granite stairs in front, leaves on the steps
P('M356 486H544L600 640L770 900H130L300 640Z','#8a7d6a');y=488.;h=7.2
while y<900:
    w=92+(y-486)*.42 if y<622 else 156+(y-622)*.655;R(450-w,y,2*w,h*.62,'#d3c7b0');R(450-w,y+h*.62,2*w,h*.4,'#7d705e');[R(450-w+2*w*r.random(),y+1,2,h*.5,'#a3967f') for _ in range(4)];y+=h;h*=1.062
for s in(-1,1):
    P(f'M{450+s*90} 470L{450+s*116} 470L{450+s*206} 640L{450+s*150} 640Z',W);P(f'M{450+s*90} 470L{450+s*98} 470L{450+s*162} 640L{450+s*150} 640Z',SD,'opacity=".5"')
    P(f'M{450+s*146} 622L{450+s*214} 622L{450+s*404} 900H{450+s*322}Z','#e6decd');P(f'M{450+s*146} 622L{450+s*160} 622L{450+s*342} 900H{450+s*322}Z',SD,'opacity=".6"');P(f'M{450+s*206} 616L{450+s*216} 622L{450+s*406} 900H{450+s*392}Z',S);R(450+s*180-38,604,76,20,SL);R(450+s*180-34,622,68,8,SD,'opacity=".7"')
    [L(f'M{450+s*(a+30)} {640+a}l{s*22} 0','#b5aa96',2.4) for a in range(30,240,34)]
# ---- the two spiral columns on their pedestals
for s in(-1,1):
    x=450+s*392
    P(f'M{x-s*20} 772Q{x-s*70} 800 {x-s*112} 792Q{x-s*150} 784 {x-s*152} 816Q{x-s*150} 844 {x-s*122} 842Q{x-s*98} 838 {x-s*104} 818Q{x-s*112} 806 {x-s*122} 816',SL);L(f'M{x-s*20} 772Q{x-s*70} 800 {x-s*112} 792Q{x-s*150} 784 {x-s*152} 816Q{x-s*150} 844 {x-s*122} 842Q{x-s*98} 838 {x-s*104} 818Q{x-s*112} 806 {x-s*122} 816',SD,12);L(f'M{x-s*20} 768Q{x-s*70} 796 {x-s*112} 788Q{x-s*146} 784 {x-s*148} 814',S,5)
    P(f'M{x-s*60} 846H{x-s*176}V900H{x-s*60}Z',S);R(x-66,838,132,62,S);R(x-72,830,144,12,SL);R(x-66,842,132,5,SD);[R(x-60+i*42,858,30,34,'#978a75','rx="3"') for i in range(3)]
    R(x-42,770,84,62,SD);R(x-46,762,92,12,S)
    R(x-22,410,44,356,SD)
    for i in range(12):
        y0=420+i*30;P(f'M{x-36} {y0+20}Q{x-42} {y0+4} {x-20} {y0+2}L{x+30} {y0-10}Q{x+44} {y0-8} {x+38} {y0+6}Q{x+10} {y0+22} {x-24} {y0+28}Q{x-34} {y0+28} {x-36} {y0+20}Z',S);P(f'M{x-34} {y0+12}Q{x-36} {y0+4} {x-18} {y0+3}L{x+30} {y0-9}Q{x+40} {y0-8} {x+38} {y0-2}Q{x+6} {y0+10} {x-34} {y0+12}Z',SL);P(f'M{x+38} {y0+4}Q{x+10} {y0+22} {x-24} {y0+28}Q{x+16} {y0+12} {x+36} {y0}Z',SD)
    R(x-32,398,64,14,SL);P(f'M{x-22} 398L{x-34} 346Q{x} 334 {x+34} 346L{x+22} 398Z',S);[L(f'M{x+a} 350l{-a*.35} 44',SD,3) for a in(-24,-8,8,24)];R(x-38,336,76,12,SL);P(f'M{x-22} 336Q{x-34} 306 {x-14} 296Q{x-20} 278 {x} 270Q{x+20} 278 {x+14} 296Q{x+34} 306 {x+22} 336Z',S);P(f'M{x-22} 336Q{x-34} 306 {x-14} 296Q{x-20} 278 {x} 270Q{x-14} 300 {x-8} 336Z',SD,'opacity=".7"');L(f'M{x-20} 312Q{x} 300 {x+22} 318M{x-12} 292Q{x} 286 {x+12} 294',SD,4)
# walkers in coats on the stairs, leaves
person(398,600,50,'#c9301f','#3a4a6a',neck=True,hat='wool');person(424,604,54,'#2f5f7a','#4a3f38',SKIN[0]) if 0 else person(424,604,54,'#2f5f7a','#4a3f38',neck=True);person(494,566,40,'#e0a83a','#4a3f58',neck=True)
litter(330,570,560,690,22,1.1);litter(240,660,700,890,48,1.9)
person(552,738,96,'#6a4a8f','#3a3f4a','#8a5a2c',SKIN[1],skirt=True,neck='#e8b23a',hat='wool',hatc='#c9452f',arms=[(UPR,None),(HOLD,None)])
person(330,862,172,'#8a3f5f','#3f3a44','#b9b4ad',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(HOLD,None),(DNR,None)]);umbrella(326,764,1.15,'#d9362b','#f3d9a0',-6)
person(434,868,180,'#3f6f5a','#4a3f38','#d8d4cc',SKIN[1],neck='#d9762f',hat='flat',beard='#d8d4cc',arms=[(DN,None),(UPR,None)]);person(526,874,116,'#e0a83a','#2c4f8a','#4a3426',SKIN[0],neck='#c9301f',hat='wool',hatc='#2f6a8f',arms=[(HOLD,None),(HOLDR,None)]);leaf(526,804,1.6,'#c9452f',10,'maple')
squirrel(846,832,1.15,-1);basket(104,832,.8,'chestnuts');pigeon(610,868,1.05);pigeon(574,790,.8,-1,'#e8ecf0');pile(664,884,.62)
