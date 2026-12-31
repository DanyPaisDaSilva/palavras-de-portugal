# from the photo, in its coordinates: looking uphill from the foot of the stairs, water channel in the middle, a flight on each side, again and again up the hill
skyf('mist',733,500);GR='grass';SK=1;GREEN=.0
S0,X0,Y0=.9,8,-150
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
S1,S2,S3,S4='#c2bea8','#9a957f','#dcdcc4','#6f6b5a';LF=('#c9552f','#d9762f','#b5452f','#e0963a','#a5502a','#e8b23a');MO=('#4a6a34','#6a8f3f','#94b04f');EV=('#23503f','#2f6650','#3d7a5a')
# ---- forest: misty far trees, then evergreens and golden crowns, trunks
random.seed(3)
R(-10,-150,1040,560,'#8fb3a5')
with evergreen():
    [C(rnd(0,1015),rnd(-150,120),rnd(26,48),pick(('#8fb0a0','#7fa595','#9dbaa6','#6f9a88'))) for _ in range(130)]
[C(rnd(400,620),rnd(-60,90),rnd(10,22),pick(('#e0b84a','#d9a53f','#e8c96a','#8fb0a0'))) for _ in range(36)]
with evergreen():
    for _ in range(230):
        x=rnd(-20,1035);y=rnd(-150,330)
        if abs(x-500)<70+max(0,y+20)*.62 or (abs(x-500)<120 and y<60):continue
        C(x,y,rnd(22,42),pick(EV+('#2a5a48',)))
    # trunks
    for d,c in(('M190 340Q206 160 214 -150H256Q246 60 238 180Q234 280 240 340Z','#6d6048'),('M578 180Q574 0 568 -150H594Q600 20 612 178Z','#5f5140'),('M712 200Q716 20 704 -150H720Q734 40 730 200Z','#4f4438'),('M746 190Q752 0 762 -150H776Q764 40 760 190Z','#5a4c3c'),('M330 250Q326 60 344 -150H360Q346 60 348 250Z','#5a4c3c'),('M60 300Q66 100 54 -150H74Q84 80 82 300Z','#4f4438'),('M930 260Q940 60 934 -150H958Q958 60 964 260Z','#5a4c3c')):P(d,c)
    P('M190 340Q206 160 214 -150H226Q216 100 208 340Z','#8f8f5a');[C(206+rnd(-6,6),y,rnd(7,12),pick(MO)) for y in range(140,335,14)]
[ft(x,y,s,h) for x,y,s,h in((126,190,1.25,'gold'),(850,160,1.35,'orange'),(430,70,.62,'gold'),(676,130,1.05,'gold'),(286,150,.95,'red'),(966,200,1.1,'gold'),(20,150,1.2,'orange'),(560,58,.5,'orange'),(652,44,.8,'red'),(366,44,.75,'orange'))]
CR={'gold':('#c98a1f','#e8b23a','#f7d66a'),'orange':('#b5552f','#dd7f35','#f5a955'),'green':('#2a5a48','#3d7a5a','#5f9a6a'),'red':('#8f2f28','#c4452f','#e8764a')}
with evergreen():
    for x,y,r_,h in((64,-120,62,'orange'),(345,-134,52,'green'),(236,-118,72,'gold'),(440,-150,46,'orange'),(712,-126,58,'gold'),(584,-124,66,'red'),(806,-138,60,'green'),(950,-116,74,'orange'),(150,-150,48,'green'),(880,-152,44,'gold')):bush(x,y,r_,*CR[h])
# ground at both sides: old wall with moss, leaves, stone table
P('M-10 392H1030V704H-10Z','#9a6238')
schist(-10,338,180,66,('#8f8a7a','#a39d8a','#7d7768','#b0aa98'),15,'#5f5a4c',4);schist(850,344,180,56,('#8f8a7a','#a39d8a','#7d7768','#b0aa98'),15,'#5f5a4c',5)
with evergreen():[C(rnd(-10,165) if i%2 else rnd(860,1020),342+rnd(-8,8),rnd(9,16),pick(MO)) for i in range(34)]
random.seed(31);litter(-10,190,412,690,60,1.3,LF);litter(840,1020,406,690,60,1.3,LF)
P('M66 412H128V452H66Z',S2);P('M58 404H138V416H58Z',S3);R(22,430,34,34,S2);R(20,426,38,7,S3)
# ivy and fern banks
with evergreen():
    P('M-10 250Q180 220 330 230Q400 150 474 92L470 230L340 400H-10Z','#2f6650');P('M1025 240Q820 210 700 220Q600 140 524 92L520 230L680 380H1025Z','#2f6650')
    for _ in range(230):
        s_=pick((0,1));y=rnd(110,350);x=rnd(-10,466-(y-92)*1.0) if s_ else rnd(526+(y-92)*.92,1020);x=x if not s_ else min(x,470-(y-92)*.62)
        leaf(x,y,rnd(.8,1.5),pick(('#2a5a48','#3d7a5a','#4f8f5f','#5f9a58','#387050')),kind=pick(('maple','oval')))
def fern(x,y,s=1,n=7):
    with evergreen():
        for i in range(n):
            a=-150+120*i/(n-1);r_=math.radians(a);ex,ey=x+46*s*math.cos(r_),y+44*s*math.sin(r_);mx,my=x+26*s*math.cos(r_),y+38*s*math.sin(r_)-6*s;c=pick(('#5f9a48','#7fb84f','#4a8a44'));L(f'M{x} {y}Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}',c,3*s)
            for k in range(1,7):t=k/7;px=(1-t)**2*x+2*t*(1-t)*mx+t*t*ex;py=(1-t)**2*y+2*t*(1-t)*my+t*t*ey;l=(8-k*.8)*s*1.300;[L(f'M{px:.1f} {py:.1f}l{l*math.cos(r_+q):.1f} {l*math.sin(r_+q):.1f}',c,2.400*s) for q in(1.1,-1.1)]
for x,y,s in((300,262,.9),(120,300,1.1),(760,250,1),(890,300,1.2),(262,300,.8),(720,300,.8)):fern(x,y,s)
# ---- helper: a flight of steps between two lines
def flight(xl0,xr0,y0,xl1,xr1,y1,n,lv=2,rise=.45,c=S1,cd=S2,top=None):
    """top edge (xl0..xr0 at y0), bottom edge (xl1..xr1 at y1); n steps growing towards the viewer"""
    q=[ (i/n)**1.12 for i in range(n+1)]
    for i in range(n):
        a,b=q[i],q[i+1];ya,yb=y0+(y1-y0)*a,y0+(y1-y0)*b;ym=ya+(yb-ya)*(1-rise);X=lambda t:(xl0+(xl1-xl0)*t,xr0+(xr1-xr0)*t);(p,r_),(p2,r2)=X(a),X(b)
        P(f'M{p:.1f} {ya:.1f}H{r_:.1f}L{r2:.1f} {ym:.1f}H{p2:.1f}Z',top or '#a88a66');R(p2,ym,r2-p2,yb-ym+.6,c);R(p2,ym,r2-p2,max(.8,(yb-ym)*.28),S3);R(p2,yb-max(.7,(yb-ym)*.2),r2-p2,max(.7,(yb-ym)*.2),cd)
        for _ in range(int(lv*(r2-p2)/16)):x=rnd(p+3,r_-3);C(x,ym-rnd(0,(ym-ya)*.7),max(1,(yb-ya)*.13),pick(LF))
def slab(d,c=S1):P(d,c)
# ---- top of the stairs, far away, with its small white posts and a low arch
P('M466 98H512L546 146H436Z','#b5805a');flight(474,488,98,440,474,146,8,1);flight(496,510,98,512,544,146,8,1)
P('M482 100Q492 84 502 100V104H482Z','#4a4438');P('M478 100Q492 78 506 100L503 101Q492 84 481 101Z',S3)
for x,y,h,w in((466,104,14,5),(457,112,15,5),(448,120,16,6),(437,132,18,7),(513,104,14,5),(522,112,15,5),(531,120,16,6),(543,134,18,7)):R(x-w/2,y-h,w,h+8,'#e6e6da');R(x-w/2,y-h,w*.35,h+8,'#b9b9a8');R(x-w/2-1,y-h-2,w+2,3,'#f6f6ec')
flight(430,474,146,418,472,176,6,1.500);flight(510,550,146,512,562,176,6,1.500)
P('M428 134H438L430 178H418Z',S1);P('M428 134H438L437 140H424Z',S3);P('M552 132H562L570 176H560Z',S1);P('M552 132H562L564 138H553Z',S3)
flight(414,470,178,400,466,226,8,1.800);flight(514,570,178,520,584,226,8,1.800)
P('M402 154H414L402 226H386Z',S1);P('M402 154H414L412 164H398Z',S3);P('M572 150H584L600 224H584Z',S1);P('M572 150H584L587 160H573Z',S3)
# channel between the upper flights, water and ferns
def chan(x0,x1,y0,X0_,X1_,y1,c='#4f4a3c'):P(f'M{x0} {y0}H{x1}L{X1_} {y1}H{X0_}Z',c)
chan(486,498,100,474,512,146);chan(474,512,146,470,514,178);chan(470,514,178,466,520,228)
def water(pts,w0,w1):
    for a,(x,y,x2,y2,wa,wb) in enumerate(pts):
        P(f'M{x-wa/2} {y}H{x+wa/2}L{x2+wb/2} {y2}H{x2-wb/2}Z','#bfe0ee');[L(f'M{x+k*wa*.28:.1f} {y+2}L{x2+k*wb*.28:.1f} {y2-1}','#fff',max(1,wb*.1)) for k in(-1,0,1)];E(x2,y2,wb*.75,max(2,wb*.16),'#fff')
water([(492,108,492,142,4,8),(492,148,493,174,8,11),(493,181,494,222,10,14)],0,0)
with evergreen():[C(x,y,r,pick(MO)) for x,y,r in((476,150,4),(509,152,4),(474,170,5),(512,172,5),(474,200,7),(516,206,8),(471,220,8),(518,222,9),(480,188,5),(507,190,5))]
# ---- second flight, broad, with its lichened walls
flight(370,458,228,346,456,374,13,2.400);flight(530,622,228,542,656,374,13,2.400)
chan(460,530,228,458,540,374,'#5a4a3a')
for x0,x1,x2,x3 in((456,462,460,452),(528,534,546,540)):P(f'M{x0} 226H{x1}L{x2} 374H{x3}Z',S1)
random.seed(8)
for t in range(13):
    y=236+t*11;[rock(x+rnd(-3,3),y+6,rnd(7,11),pick(('#7d7668','#8f8878','#6d6658'))) for x in(470,522+t*.6)]
    with evergreen():
        if t%2:C(468+rnd(0,6),y,rnd(5,8),pick(MO));C(526+t*.6,y+3,rnd(5,8),pick(MO))
    C(rnd(474,520),y+3,2.600,pick(LF));C(rnd(474,520),y+6,2.600,pick(LF))
water([(493,230,495,262,10,14),(498,266,498,296,14,18),(495,300,500,326,16,20),(499,330,500,364,20,26)],0,0)
for f in(1,-1):
    X=(lambda x:x) if f>0 else (lambda x:992-x);P(f'M{X(350)} 192H{X(372)}L{X(337)} 336H{X(306)}Z',S1);P(f'M{X(350)} 192H{X(372)}L{X(369)} 204H{X(347)}Z',S3);P(f'M{X(372)} 192V228L{X(346)} 354L{X(337)} 336Z',S2)
    for k in range(9):t=k/8;x=371-28*t;y=208+128*t;P(f'M{X(x)-2.500} {y+4}l2.500 -5 2.500 5 -2.500 5Z',S3)
    random.seed(40+f)
    with evergreen():[E(X(342-28*t+rnd(-3,9)),200+130*t,rnd(4,7),rnd(3,5),pick(('#e2e4c4','#b0ba84','#cfd4a8'))) for t in[k/11 for k in range(12)]]
# ---- landing covered in leaves, with the two stone benches
P('M206 432L346 372H456L380 436H206Z','#b5683f');P('M806 432L656 372H542L632 436H806Z','#b5683f');P('M452 372H544L560 440H440Z','#5a4a3a')
litter(230,440,384,430,60,.9,LF);litter(560,790,384,430,60,.9,LF)
for f in(1,-1):
    X=(lambda x:x) if f>0 else (lambda x:1012-x)
    P(f'M{X(206)} 350L{X(338)} 332L{X(346)} 340V358L{X(206)} 388Z',S2);P(f'M{X(204)} 344L{X(336)} 328L{X(350)} 340L{X(206)} 356Z',S3);P(f'M{X(210)} 361L{X(340)} 343V354L{X(210)} 376Z','#e6e4d4')
    for k in range(9):a=214+k*14;b=369-k*2.1;P(f'M{X(a)-6} {b+5}l6 -9 6 9Z','#7d7a66')
    P(f'M{X(210)} 386L{X(350)} 354V366L{X(210)} 400Z',S1);P(f'M{X(210)} 386L{X(350)} 354L{X(350)} 350L{X(206)} 380Z',S3);P(f'M{X(214)} 400H{X(236)}L{X(230)} 424H{X(212)}Z',S2);P(f'M{X(322)} 372H{X(338)}L{X(334)} 388H{X(322)}Z',S2)
    [C(X(rnd(222,340)),rnd(362,376),2.800,pick(LF)) for _ in range(9)]
# ---- lower channel: mossy rocks, white stones, waterfall and the round pool
P('M380 436H634L690 640H330Z','#4a4034')
random.seed(17)
for x,y,r_ in((398,470,22),(400,520,24),(398,560,26),(430,540,26),(446,560,22),(460,470,20),(456,512,18),(556,470,22),(550,510,20),(566,540,28),(600,480,26),(616,520,28),(620,566,30),(590,566,24),(548,560,20)):rock(x,y+10,r_,pick(('#6d6456','#7d7466','#8f8474','#5f574a')))
litter(400,630,470,566,34,1,LF)
P('M476 380H526L528 432H474Z','#7fa9b5');[L(f'M{482+i*8} 384V430','#e4f4fa',3) for i in range(6)];P('M462 366H540L546 382H456Z','#8a5a3c');litter(462,540,368,380,16,.8,LF)
P('M474 432Q502 426 530 432L536 552H470Z','#8fc4da');[L(f'M{477+i*6.200} {434+abs(i-4)*.6}Q{474+i*6.900} 490 {473+i*7.300} 550','#f2fbff' if i%2 else '#cfeaf5',3.200) for i in range(9)];P('M470 430Q502 422 534 430V436Q502 429 470 436Z','#eaf7fc')
GP('M352 612Q356 556 440 552H570Q640 556 652 612Q504 650 352 612Z','#7a5238','#4a3a34');E(503,560,62,13,'#cfe8f2','opacity=".75"');E(503,557,42,9,'#fff');[L(f'M{x} {y}q12 -5 24 0t24 0','#cfe0e4',2.600,'opacity=".8"') for x,y in((390,588),(560,584),(470,606),(420,604),(530,612))];litter(372,630,576,612,20,1.100,LF)
def moss(pts,seed):
    random.seed(seed)
    with evergreen():
        for x,y,r_ in pts:C(x,y,r_,MO[0])
        for x,y,r_ in pts:C(x+r_*.15,y-r_*.2,r_*.72,MO[1])
        for x,y,r_ in pts[::2]:C(x+r_*.25,y-r_*.4,r_*.36,MO[2])
P('M352 440Q366 390 384 372Q392 330 412 322Q432 328 440 366Q462 392 470 440Z','#9a957f');moss([(372,424,22),(402,430,24),(436,424,22),(392,392,20),(424,392,20),(404,356,14),(458,430,14),(418,344,9),(392,448,16),(424,450,16)],1);[E(x,y,a,b,'#d6d2c0') for x,y,a,b in((408,340,6,9),(422,362,5,8),(398,374,6,8),(414,404,7,5))]
P('M556 440Q560 390 566 366Q574 322 590 316Q612 322 620 356Q636 392 640 440Z','#9a957f');moss([(576,360,16),(600,340,13),(612,372,17),(582,388,18),(618,402,16),(544,424,20),(626,440,20),(600,454,20),(570,452,14)],2);[E(x,y,a,b,'#d6d2c0') for x,y,a,b in((596,356,5,9),(608,344,4,7),(586,374,5,7))]
def white(d,d2):P(d,'#f6f3ec');P(d2,'#cfc9be')
white('M562 424Q566 402 584 398L616 396Q630 402 628 418L614 444Q600 452 580 448Q562 446 562 424Z','M562 424Q562 446 580 448Q600 452 614 444L620 432Q598 440 580 436Q566 432 562 424Z');L('M584 404L590 430M604 402L600 434','#d9d3c8',2.400)
white('M402 484Q404 466 418 464L456 474Q468 480 464 494L436 516Q418 520 404 512Z','M402 498L404 512Q418 520 436 516L464 494Q440 504 424 504Q410 504 402 498Z');L('M420 470L426 500M440 474L438 500','#d9d3c8',2.400)
# pool wall
P('M346 610Q504 648 660 610L668 676Q504 700 336 676Z',S2);P('M346 606Q504 644 660 606V618Q504 656 346 618Z',S3)
random.seed(6)
with evergreen():
    [C(rnd(350,470),rnd(630,676),rnd(6,13),pick(MO)) for _ in range(26)];[C(rnd(560,650),rnd(632,674),rnd(5,10),pick(MO)) for _ in range(12)]
[L(f'M{x} {y}h{w}',S4,2,'opacity=".5"') for x,y,w in((480,652,30),(520,664,26),(490,674,40),(430,640,24))]
# ---- the two lower flights
flight(206,370,436,106,326,682,8,2.600,.52);flight(644,806,436,692,914,682,8,2.600,.52)
P('M370 434H384L348 676H322Z',S1);P('M370 434H384L381 448H366Z',S3);P('M384 434L388 440L354 676H346Z',S2);P('M628 434H644L696 676H668Z',S1);P('M628 434H644L648 448H631Z',S3);P('M628 434L624 440L660 676H668Z',S2)
random.seed(15);[C(rnd(112+(682-y)*.36,322+(682-y)*.16),y,rnd(2.600,4.400),pick(LF)) for y in[rnd(450,680) for _ in range(70)]];[C(rnd(694-(682-y)*.17,900-(682-y)*.38),y,rnd(2.600,4.400),pick(LF)) for y in[rnd(450,680) for _ in range(70)]]
for f in(1,-1):
    X=(lambda x:x) if f>0 else (lambda x:1012-x)
    P(f'M{X(202)} 338L{X(208)} 432L{X(104)} 676L{X(86)} 560Z',S2)
    for k in range(12):
        t=k/11;xa,ya=200-108*t,352+226*t;xb,yb=205-100*t,416+240*t
        for j in range(4):u=(j+.5)/4;x=xa+(xb-xa)*u;y=ya+(yb-ya)*u;P(f'M{X(x)-4.500} {y}l4.500 -7 4.500 7 -4.500 7Z',S3 if (k+j)%2 else '#7d7a66')
    with evergreen():
        random.seed(3);[C(X(204-100*t+rnd(-4,2)),428+244*t,rnd(6,11),pick(MO)) for t in[k/13 for k in range(14)]]
    P(f'M{X(162)} 336L{X(204)} 336L{X(88)} 560L{X(36)} 560Z',S1);P(f'M{X(162)} 336L{X(204)} 336L{X(198)} 348L{X(155)} 348Z',S3)
    random.seed(20+f)
    with evergreen():[E(X(176-118*t+rnd(-12,16)),346+206*t,rnd(8,15),rnd(5,9),pick(('#e6e8c8','#b0ba84','#d6d9b0','#a9a58c'))) for t in[k/21 for k in range(22)]]
    R(X(66)-42,552,84,142,S1);R(X(66)-42,552,24,142,S2,'opacity=".7"');R(X(66)-28,582,56,92,'none',f'stroke="{S2}" stroke-width="4"');P(f'M{X(66)-48} 554L{X(66)-38} 540H{X(66)+38}L{X(66)+48} 554V562H{X(66)-48}Z',S3)
    with evergreen():[E(X(66)+dx,dy,a,5,c) for dx,dy,a,c in((-20,548,14,'#b0ba84'),(16,550,16,'#e6e8c8'))]
    with evergreen():[C(X(66)+rnd(-36,38),688+rnd(-6,4),rnd(8,13),pick(MO)) for _ in range(9)]
# ---- ground in front, deep in leaves
GP('M0 690H1015V860H0Z','#a5703f','#8a5a34');P('M400 700H640L700 860H340Z','#c2b8a0','opacity=".5"')
random.seed(12);litter(0,1015,694,850,240,1.500,LF+('#d9a53a','#8f5a34'))
# picnic table at the right
with evergreen():pass
P('M912 420H1020V432H904Z','#9a7048');P('M912 420H1020V424H908Z','#c29468');L('M930 432L914 500M990 432L1006 500M922 468H1012','#7a5234',7);R(896,464,124,8,'#a87c52');[R(x,410,9,11,c,'rx="1.500"') for x,c in((948,'#c9452f'),(972,'#2f6a8f'))];basket(998,420,.5,'chestnuts')
# ---- visitors
person(262,600,104,'#c9452f','#3f4a5f','#5a4030',neck='#f0c14b',hat='wool',hatc='#2f7f8a',arms=[(DN,None),(UPR,None)])
back(742,548,92,'#2f6a8f','#4a4038','#c9c4bc',arms=[(DN,None),(DNR,None)],hat='flat');back(782,548,84,'#8a4a8f','#4a3f5a','#8a5a34',bun=True,arms=[(DN,None),(DNR,None)])
person(404,300,46,'#e0a83a','#3a3f4a',neck='#c9452f')
person(300,816,160,'#4f7f5f','#5a3f4a','#d6d2ca',neck='#e0963a',skirt=True,hat='wool',hatc='#c9452f',arms=[(DN,None),(HOLDR,None)]);basket(222,826,1.050,'chestnuts')
person(396,822,112,'#e8b23a','#3f5f8a','#7a4a2a',neck='#c9452f',hat='wool',hatc='#3f7a52',arms=[(DN,None),(UPR,None)]);leaf(428,704,1.700,'#d9402b',10,'maple')
hedgehog(560,806,1.500);shroom(660,812,1.500,'#c9452f',True);shroom(700,826,1.200);shroom(634,828,.9,'#c9452f',True);burr(486,824,1.100);nut(520,836,1.200,20)
squirrel(830,812,1.500,-1);fern(940,836,1.700,9);fern(60,846,1.700,9);robin(958,536,1,-1)
Z()
[leaf(x,y,s_,c) for x,y,s_,c in((90,130,1.5,'#f0c14b'),(200,120,1.4,'#e8b23a'),(330,150,1.3,'#d9762f'),(560,100,1.4,'#f0c14b'),(520,210,1.2,'#e8b23a'),(690,120,1.5,'#d9762f'),(300,250,1.1,'#d9502b'),(840,120,1.3,'#f0c14b'),(40,470,1.5,'#e8b23a'),(866,450,1.4,'#d9762f'))]
mistband(120,60,.35)
