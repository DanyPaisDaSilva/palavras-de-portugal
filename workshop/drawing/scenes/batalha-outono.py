# from the photo: west front seen from the square, drawn in the coordinates of the photo (795 x 595) and enlarged; wet paving after a shower
skyf('fall',411,640);GR='none';SK=2;GREEN=.0
T0,TY=1.1321,22
def ogp(x0,x1,ya,yb,k=.95):w=x1-x0;m=(x0+x1)/2;return f'M{x0:.1f} {yb:.1f}V{ya+w*k:.1f}Q{x0+w*.02:.1f} {ya+w*k*.34:.1f} {m:.1f} {ya:.1f}Q{x1-w*.02:.1f} {ya+w*k*.34:.1f} {x1:.1f} {ya+w*k:.1f}V{yb:.1f}Z'
H=('#e2a866','#b97c44','#f6d6a0');GY=('#8d8579','#5f594f','#b9b0a0');MX=('#cfa06a','#8f6f4c','#efd0a0')
LC='#f4e0bb'
# rainbow and clouds behind
for i,c in enumerate(('#f58a7a','#ffbe7a','#ffe99a','#c9ecc0','#bfe0ff','#d3c4f5')):A(f'<circle cx="150" cy="560" r="{470-i*9}" fill="none" stroke="{c}" stroke-width="10" opacity=".82"/>')
fc(92,110,.82);fc(250,58,.5);fc(690,92,.86);fc(840,190,.6);fc(610,40,.42);vee(745,176,1.1,9);vee(216,190,1.5,7,'#33425a',-1);blowing(3,140,205,215,245,1.2);blowing(4,400,500,14,86,1.35)
A(f'<g id="igr"><g transform="translate(0 {TY}) scale({T0})">')
def stones_(x,y,w,h,n,cs,op=.5):
    for _ in range(n):a=rnd(x,x+w-12);R(a,rnd(y,y+h-6),rnd(8,15),4.4,pick(cs),f'opacity="{op}" rx="1"')
def blk(x0,x1,y0,y1,c,n=None,sh=.0):
    R(x0,y0,x1-x0,y1-y0,c[0]);stones_(x0+1,y0+2,x1-x0-2,y1-y0-3,n if n is not None else int((x1-x0)*(y1-y0)/230),(c[1],c[2],c[1]),.38)
    if sh:R(x0,y0,(x1-x0)*sh,y1-y0,c[1],'opacity=".5"')
def pin2(x,tip,base,w,c=GY):
    """gothic pinnacle: shaft with a gablet, spire with crockets"""
    h=base-tip;m=tip+h*.55;R(x-w/2,m,w,base-m,c[0]);R(x-w/2,m,w*.36,base-m,c[1]);P(f'M{x-w*.72} {m+3}L{x} {m-w*.5}L{x+w*.72} {m+3}Z',c[2]);P(f'M{x-w*.46} {m}L{x} {tip}L{x+w*.46} {m}Z',c[0]);P(f'M{x-w*.46} {m}L{x} {tip}V{m}Z',c[1])
    for i in range(4):t=(i+.6)/4.6;yy=m-(m-tip)*t;[C(x+s*w*(.5-.42*t),yy,1.5,c[2]) for s in(-1,1)]
    C(x,tip,1.9,c[2])
def bal(x0,x1,y0,y1,c=GY,st=8.5,fin=True):
    """openwork balustrade with lilies on top"""
    n=max(2,round((x1-x0)/st));s=(x1-x0)/n;h=y1-y0;q=y0+h*.36
    R(x0,y1-2.4,x1-x0,3.6,c[2]);R(x0,q,x1-x0,2.6,c[2])
    for i in range(n):
        a=x0+s*(i+.5);L(f'M{a-s*.5:.1f} {q+2}L{a+s*.5:.1f} {y1-2}M{a+s*.5:.1f} {q+2}L{a-s*.5:.1f} {y1-2}',c[0],1.7)
        if fin:P(f'M{a-s*.34:.1f} {q}Q{a-s*.1:.1f} {q-h*.16:.1f} {a:.1f} {y0:.1f}Q{a+s*.1:.1f} {q-h*.16:.1f} {a+s*.34:.1f} {q}Z',c[0])
def tw(x0,x1,ya,yb,c=H,g='#3c5866',n=1,lat='#f2e6cc',rim=5):
    """pointed window with a carved frame and white tracery"""
    w=x1-x0;P(ogp(x0-rim,x1+rim,ya-rim*1.4,yb+3),c[1]);P(ogp(x0-rim*.5,x1+rim*.5,ya-rim*.7,yb+2),c[2]);d=ogp(x0,x1,ya,yb);P(d,g);k=len(o);A(f'<clipPath id="tw{k}"><path d="{d}"/></clipPath><g clip-path="url(#tw{k})">')
    sp=ya+w*.95;[L(f'M{x0+w*i/(n+1):.1f} {yb}V{sp-w*.1:.1f}',lat,1.7) for i in range(1,n+1)]
    y=sp
    while y<yb:L(f'M{x0} {y:.1f}H{x1}',lat,.9,'opacity=".8"');y+=9
    m=(x0+x1)/2;C(m,ya+w*.52,w*.2,'none',f'stroke="{lat}" stroke-width="1.8"');[C(m+a*w,ya+w*.86,w*.13,'none',f'stroke="{lat}" stroke-width="1.5"') for a in(-.25,.25)];Z()
def flyer(x0,y0,x1,y1,c=GY):
    """flying buttress: sloping openwork band with an arch under it"""
    P(f'M{x0} {y0}L{x1} {y1}V{y1+15}L{x0} {y0+13}Z',c[0]);n=5
    for i in range(n):t=(i+.5)/n;C(x0+(x1-x0)*t,y0+(y1-y0)*t+7,3.7,'#a9cde0');C(x0+(x1-x0)*t,y0+(y1-y0)*t+7,3.7,'none',f'stroke="{c[2]}" stroke-width="1.3"')
    L(f'M{x0} {y0}L{x1} {y1}',c[2],2.6);[P(f'M{x0+(x1-x0)*t-2.6:.1f} {y0+(y1-y0)*t:.1f}l2.6 -8l2.6 8Z',c[0]) for t in(.12,.3,.48,.66,.84)]
    L(f'M{x0} {y0+30}Q{x0+(x1-x0)*.3} {y1+26} {x1} {y1+20}',c[1],4.5);L(f'M{x0} {y0+28}Q{x0+(x1-x0)*.3} {y1+24} {x1} {y1+18}',c[2],1.6)
# golden trees and cypresses behind the cloister wall
for x,y,s,h in((18,392,1.05,'gold'),(76,396,1.0,'orange'),(150,398,1.25,'gold'),(196,398,.95,'red')):ft(x,y,s,h)
with evergreen():cyp(26,380,46);cyp(112,384,66)
# left wall, dark and weathered, with the small red door
blk(0,222,392,528,('#8b847a','#5c564e','#aaa294'),190);[R(a,b,c,d,'#4d4841','opacity=".32" rx="6"') for a,b,c,d in((0,398,46,30),(104,404,70,24),(122,452,84,70),(6,440,36,80),(176,420,40,28))]
bal(0,216,364,392);R(0,390,222,4,GY[2]);R(100,470,14,58,'#6d665c');P('M108 480h70v48h-70Z','#6d665c','opacity=".4"')
P(ogp(50,102,440,526,.8),H[2]);P(ogp(54,98,446,526,.8),H[1]);P(ogp(58,95,453,526,.8),'#8f2f2a');L('M76.500 456V525','#5a1b18',1.6);[C(66+i*20,470+j*12,1.4,'#e5a823') for i in range(2) for j in range(4)]
# ---- Founder's chapel at the right
blk(600,722,256,316,MX,30);bal(600,712,238,258);tw(619,637,276,312,GY,'#33485e',1);tw(668,690,272,312,GY,'#33505a',1);[pin2(x,t,b,w,GY) for x,t,b,w in((645,212,300,9),(699,212,300,9),(719,228,300,8))]
P('M704 246L778 302V318H704Z',GY[1],'opacity="0"');flyer(772,300,706,246,GY)
blk(598,795,335,528,H,150);[R(a,b,c,d,'#d98f4a','opacity=".45" rx="7"') for a,b,c,d in((602,470,60,50),(712,470,76,46),(604,344,50,16))];R(598,512,197,16,GY[0]);R(598,512,197,3,GY[2]);R(598,450,197,4,H[2])
bal(600,795,313,335);tw(616,650,360,452,H,'#2f4858',2,rim=6);tw(704,768,358,446,H,'#2f4858',4,rim=7)
for a,b in((664,14),(782,13)):P(f'M{a-6} 300H{a+b}L{a+b+18} 524H{a+6}Z',GY[0]);P(f'M{a-6} 300H{a+2}L{a+14} 524H{a+6}Z',GY[1]);[R(a-6+i*3.4,340+i*52,b+10,4,GY[2]) for i in range(4)]
pin2(668,250,306,10);pin2(772,258,308,10);pin2(790,276,316,8)
# ---- aisles left and right of the middle
blk(232,332,248,528,H,120);blk(488,590,248,528,H,120)
[R(a,b,c,d,'#d98f4a','opacity=".5" rx="8"') for a,b,c,d in((240,396,82,60),(498,400,70,54),(246,470,74,50),(500,466,70,56))];[R(a,248,b,60,GY[0],'opacity=".32"') for a,b in((232,100),(488,102))]
bal(258,330,222,248,GY,8);bal(494,564,222,248,GY,8);[R(a,392,b,4,H[2]) for a,b in((232,100),(488,102))]
tw(286,313,286,383,H,'#5a6f78',1,'#f7eed8');tw(513,539,286,383,H,'#5a6f78',1,'#f7eed8')
P('M232 248H300L330 330V528H232Z','#5a3a2a','opacity=".24"');flyer(262,214,332,160);flyer(560,214,490,160)
# outer buttresses, tall and grey, with pinnacles
for s,(a,b,c,d) in((1,(212,232,232,258)),(-1,(604,584,584,560))):
    x0,x1=min(a,b),max(a,b);blk(x0,x1,228,528,GY,30);R(x0,228,(x1-x0)*.4,300,GY[1],'opacity=".6"');u0,u1=min(c,d),max(c,d);blk(u0,u1,206,528,MX,40);R(u0,206,(u1-u0)*.32,322,MX[1],'opacity=".6"')
    for y in(268,330,392,456):R(x0-2,y,x1-x0+4,4,GY[2]);R(u0-2,y-14,u1-u0+4,4,MX[2])
    R(x0-5,462,x1-x0+10,66,GY[0]);R(x0-5,462,x1-x0+10,4,GY[2])
[pin2(x,t,b,w) for x,t,b,w in((222,168,236,11),(240,146,214,11),(252,140,214,10),(594,168,236,11),(576,146,214,11),(565,140,214,10))]
# ---- raised middle
blk(330,492,136,528,H,170);R(355,136,112,34,GY[0],'opacity=".5"');[R(358+i*9,140,3,22,GY[2]) for i in range(12)];bal(356,468,111,138,GY,8);R(354,136,116,4,GY[2])
for x0 in(332,466):blk(x0,x0+25,104,300,GY,24);R(x0,104,9,196,GY[1],'opacity=".6"');[R(x0-2,y,29,4,GY[2]) for y in(140,182,226)]
[pin2(x,t,b,w) for x,t,b,w in((337,86,112,8),(346,66,112,9),(353,76,112,8),(471,76,112,8),(478,66,112,9),(486,86,112,8))]
# the big window with its ogee hood
P('M376 256V206Q380 172 408 160Q411 152 412 143Q413 152 416 160Q444 172 448 206V256Z',H[1]);L('M376 250V206Q380 174 408 161Q411 152 412 144Q413 152 416 161Q444 174 448 206V250',H[2],3.6);tw(386,438,170,254,H,'#39566a',3,'#f7ecd0',4);[C(a,b,r,'none','stroke="#f7ecd0" stroke-width="2"') for a,b,r in((412,196,12),(400,216,7),(424,216,7),(412,212,5))];C(412,143,3.4,H[2])
bal(355,470,253,279,H,8);R(353,278,118,4,H[2])
# blind arcades under it
for i in range(15):x=358+i*7.4;P(ogp(x,x+5.4,284,306),H[1]);L(f'M{x} 306V288',H[2],1.2)
R(354,307,116,3,H[2]);[R(360+i*11.6,312,2.6,60,H[2]) for i in range(10)];[R(363+i*11.6,312,2,60,H[1],'opacity=".6"') for i in range(9)]
# lower buttresses of the middle, with pinnacles on their shoulders
for x0 in(326,470):blk(x0,x0+28,186,528,MX,40);R(x0,186,9,342,MX[1],'opacity=".7"');[R(x0-3,y,34,4.500,MX[2]) for y in(228,292,384,446)];R(x0-5,440,38,88,H[0]);R(x0-5,440,11,88,H[1],'opacity=".7"');R(x0-5,440,38,4,H[2]);[P(ogp(x0+10,x0+20,y,y+34),MX[1],'opacity=".55"') for y in(240,310,344)]
pin2(345,142,192,12);pin2(479,142,192,12)
# ---- portal: ogee gable, seven carved arches, saints, tympanum, red-brown door
P('M348 432Q352 372 404 340Q411 326 412 292Q413 326 420 340Q472 372 478 432L470 432Q440 366 412 350Q384 366 356 432Z',H[1]);L('M349 430Q353 374 404 341Q411 327 412 296Q413 327 420 341Q471 374 477 430',LC,3);[P(f'M{x-3} {y+4}l3 -10l3 10Z',LC) for x,y in((360,392),(372,372),(388,354),(436,354),(452,372),(465,392))];C(412,293,4,LC);R(409,300,6,16,LC);P('M405 318h14l-3 6h-8Z',LC)
for i in range(8):k=i*4.9;P(ogp(347+k,479-k,346+k*1.12,524,.62),(LC,'#b07a45','#eccb92','#9f6b3c')[i%4])
for i in range(7):                                       # little angels along the arches
    k=i*4.9+2.4
    for q in range(15):
        t=q/14;a,b,m=347+k,479-k,412;y0=346+k*1.12;sp=y0+(b-a)*.62
        for s in(0,1):x=(a if s==0 else b);t2=t;px=(1-t2)**2*x+2*t2*(1-t2)*(x+(2 if s==0 else -2))+t2*t2*m;py=(1-t2)**2*sp+2*t2*(1-t2)*(y0+(sp-y0)*.34)+t2*t2*y0;C(px,py,1.25,'#8a5a34' if i%2==0 else LC)
for s in(0,1):
    for i in range(6):x=(352+i*5.8) if s==0 else (474-i*5.8);C(x,462,2.9,'#e8c795');P(f'M{x-3} 465h6l1.200 24h-8.400Z',('#d2a266','#e8c795')[i%2]);P(f'M{x-3.4} 458l3.400 -9l3.400 9Z',LC);R(x-3.4,490,6.8,4,LC);R(x-2,494,4,26,'#a5713e')
P(ogp(386,438,402,524,.5),'#d9ab6c');C(412,420,9,LC);C(412,419,5,'#a5713e');[C(a,b,2.4,LC) for a,b in((397,428),(403,422),(421,422),(427,428))]
R(388,434,49,90,'#8a2f2a');P('M388 440Q394 428 400 434Q406 426 412 434Q418 426 424 434Q430 428 437 440V434H388Z','#f3e2c0');[L(f'M{x} 440V522','#5f1d1a',1.4) for x in(396,404,420,428)];L('M412.500 438V524','#4a1512',2.4);[R(x,482,17,42,'#2b1614') for x in(391,417)];[L(f'M{x} {y}h18','#c98a4a',1.4) for x in(391,416) for y in(450,466)]
R(340,522,146,8,GY[2]);R(0,526,795,4,GY[1],'opacity=".5"')
Z();Z()
# wet square: big slabs, the front mirrored in the rain water, strips of autumn grass
GP(f'M0 620H900V900H0Z','#b9ab98','#8a8177');mirror('igr',622,.42,(0,622,900,200))
y=622;d=15;r=random.Random(4);rows=[]
while y<900:rows.append((y,d));y+=d;d*=1.22
for j,(y,d) in enumerate(rows):
    L(f'M0 {y:.0f}H900','#6f675d',2,'opacity=".5"')
    for i in range(-9,10):x=450+(i+(j%2)*.5)*d*4.6;L(f'M{x:.0f} {y:.0f}L{x+(x-450)*.10:.0f} {y+d:.0f}','#6f675d',1.8,'opacity=".45"')
for x,y,w in((210,668,96),(640,690,120),(400,776,90),(820,800,84),(66,770,72)):puddle(x,y,w,'#c4dbe6')
for x,y,w,c in((640,690,26,'#e2a866'),(400,776,20,'#e2a866'),(210,668,20,'#8b847a')):E(x+w,y,w,3.5,c,'opacity=".6"');E(x+w*1.5,y+5,w*.7,2.6,c,'opacity=".5"')
litter(0,900,634,700,46,1);litter(0,900,710,896,60,1.7);[leaf(x,y,.9,c) for x,y,c in((196,664,'#e0a83a'),(664,692,'#c9553a'),(420,778,'#d9822b'))]
# visitors in warm clothes with umbrellas; one small person at the door as in the photo
person(462,640,58,'#c9301f','#3a4a6a','#4a3426',SKIN[0],neck='#f0c14b');person(300,652,66,'#6a5a9a','#4a3a30','#8a5a2c',SKIN[1],skirt=True,neck=True,hat='wool');person(560,660,72,'#3f7a52','#3a3f4a','#4a3426',SKIN[0],neck=True,hat='flat')
umbrella(176,712,1.15,'#c9301f','#f0a03a',-4);person(160,812,176,'#2f5f7a','#3f3a44','#b9b4ad',SKIN[1],neck='#e8b23a',arms=[('M18 -108Q30 -96 12 -86',None),(HIP,None)],hat='flat',beard='#d8d4cc');person(232,816,164,'#8a3f5f','#4a3a50','#b9b4ad',SKIN[0],skirt=True,neck='#f3e6cd',arms=[(HOLD,None),(HOLDR,None)],bun=True)
person(352,846,112,'#f0b92e','#2c7fd0','#4a3426',SKIN[0],arms=[(UP,None),(UPR,None)],hat='wool',hatc='#c9301f');[L(d,'#e4f1f8',3) for d in('M322 850l-14 -10','M330 856l-18 2','M384 850l14 -10','M376 856l18 2')]
umbrella(735,716,1.1,'#2c6fb0','#f3e6cd',5);person(720,814,172,'#d9762f','#3a4a6a','#4a3426',SKIN[2],neck='#2f6a8f',arms=[('M18 -108Q30 -96 14 -86',None),(FWL,None)],hat='wool',hatc='#3f7a52')
G(660,700,.75);R(-15,-12,30,21,'#2b2b33','rx="3"');R(-6,-16,12,6,'#2b2b33');C(0,-1,7,'#8fb6d0');Z()
dog(610,872,.92);pigeon(466,846,1.1);pigeon(526,860,1,-1,'#e8ecf0');pigeon(496,816,.85);pile(806,884,1.15);pigeon(84,862,1.15);pigeon(140,880,.95,-1,'#e8ecf0');robin(690,878,1.05,-1);puddle(260,868,60,'#c4dbe6');litter(210,310,860,876,5,1.6)
