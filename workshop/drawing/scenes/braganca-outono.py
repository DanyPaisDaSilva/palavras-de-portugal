# from the photo: the keep seen on its corner, with narrow turrets at the corners, pointed windows high up, dark string course; low wall with round bastions, small arched gate right of the middle, square house with a red roof at the right; bare earth in front
skyf('falldusk',311,520);GR='floor';SK=3
GREEN=.0
SKY_=('#fff1e2','#d9b2b4')
sun(108,120,44,'#fff3cf','#ffd98a')
for x,y,s in((250,60,.62),(668,74,.8),(832,66,.52),(822,176,.44),(626,214,.5),(60,232,.42),(176,322,.5),(604,352,.42),(708,306,.62),(846,272,.46)):pc(x,y,s,*SKY_)
vee(560,60,1.15,9);birds((180,196,1),(214,176,.8),(770,232,1),(706,152,1),(800,110,1.1),(850,118,1),(566,290,.9),(640,276,1),(196,262,.9),(150,284,1),(806,350,1),(846,336,.9),(150,366,.8),(50,40,1))
ridge(420,16,'#a58fa8',3);woods(470,46,16,30,18,0,230);woods(476,30,16,30,18,700,900)
for x,y,s,h in((40,512,1.2,'orange'),(110,506,1.05,'gold'),(178,500,.8,'red')):ft(x,y,s,h)
W=('#c79a5f','#9c7244','#e6bf82');B=('#a98d6c','#80684e','#c7ad89')
STN=('#b5854c','#d9ae6e','#a87a48','#c98f52','#8f6a45')
def st(ps,cs,n,seed=1,w=(12,24),h=7,op=.75):
    """stones inside a shape"""
    r=random.Random(seed);k=len(o);A(f'<clipPath id="z{k}"><path d="M{"L".join(f"{a} {b}" for a,b in ps)}Z"/></clipPath><g clip-path="url(#z{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps]
    for _ in range(n):R(r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys)),r.uniform(*w),r.uniform(h*.7,h*1.2),r.choice(cs),f'rx="2.5" opacity="{op}"')
    Z()
P('M0 584H900V640H0Z','#9c9488');P('M0 580H230V606H0Z','#8f8a48')
# the keep: left face in the light, right face; edge of big blocks between them
KL=[(232,512),(232,196),(332,150),(332,512)];KR=[(332,512),(332,150),(530,184),(530,512)]
poly(KL,'#d3a566');st(KL,('#e6c084','#bd8c50','#c7975a','#dcb271'),230,2);poly(KR,'#b98a55');st(KR,('#a57848','#cc9c62','#94693f','#c08f58','#d6a869'),420,3)
[R(322,y,22 if i%2 else 30,13,('#e8b26a','#d99c55')[i%2],'rx="2"') for i,y in enumerate(range(236,508,14))]
def merlon(x0,y0,x1,y1,n,c,cd,w,h):
    for i in range(n):t=(i+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;R(x-w/2,y-h,w,h+5,c);R(x-w/2,y-h,w*.3,h+5,cd);R(x-w/2-1.500,y-h-3,w+3,4,'#edcb95')
merlon(246,190,320,156,5,'#d3a566','#a87a48',10,15);merlon(356,154,510,180,8,'#b98a55','#8f6a45',13,16)
L('M232 198L332 152','#edcb95',4);L('M332 152L530 186','#dcb27a',4)
L('M232 336L332 306L530 330','#6b4e35',5);L('M232 331L332 301L530 325','#e2b878',3)
def turret(x,y,w,h,s=1):
    P(f'M{x-w} {y+h}Q{x-w*.7} {y+h+16*s} {x-w*.35} {y+h+30*s}H{x+w*.35}Q{x+w*.7} {y+h+16*s} {x+w} {y+h}Z','#94693f');[L(f'M{x-w*(1-i*.2):.1f} {y+h+i*7*s}H{x+w*(1-i*.2):.1f}','#7a5636',2) for i in(1,2,3)]
    R(x-w,y,2*w,h,'#c4935a');R(x-w,y,w*.7,h,'#9c7244');R(x+w*.5,y,w*.5,h,'#dcb27a');[R(x-w+3+r_*(2*w-14),y+8+q*11,10,5,'#a87a48','rx="2"') for q,r_ in enumerate([.1,.7,.4,.9,.2,.6,.3,.8,.5][:max(1,int(h//11)-1)])]
    [(R(x-w+j*(2*w-7*s)/2-1,y-13*s,8*s,15*s,'#c4935a'),R(x-w+j*(2*w-7*s)/2-1,y-13*s,3*s,15*s,'#9c7244'),R(x-w+j*(2*w-7*s)/2-2.500,y-15*s,11*s,4,'#edcb95')) for j in range(3)];R(x-w-3,y-2,2*w+6,6,'#edcb95')
turret(232,186,14,72,.9);turret(330,130,20,104,1.15);turret(530,172,14,82,.95)
def gothic(x,y,w,h,sk=0):
    G(x,y);A(f'<g transform="skewY({sk})">');P(f'M{-w/2-6} {h+5}V{h*.32}Q{-w/2-5} {-3} 0 {-14}Q{w/2+5} {-3} {w/2+6} {h*.32}V{h+5}Z','#e8a968');P(f'M{-w/2} {h}V{h*.34}Q{-w/2} 4 0 {-6}Q{w/2} 4 {w/2} {h*.34}V{h}Z','#4a3428');R(-2.500,h*.3,5,h*.7,'#e8a968');P(f'M{-w/2+2} {h*.42}Q{-w*.25} {h*.1} -2 {h*.42}ZM{w/2-2} {h*.42}Q{w*.25} {h*.1} 2 {h*.42}Z','#7a4f38');Z();Z()
gothic(284,232,18,42,-14);gothic(404,216,24,46,7);P('M446 226Q452 214 456 208L460 230V312H446Z','#5a4230','opacity=".75"');round_arch(474,240,11,22,'#4a3428')
P('M296 262h12l0 28l-12 4Z','#6b4e35');R(272,346,12,28,'#e8a968');R(275,350,6,21,'#4a3428');round_arch(270,410,12,30,'#4a3428')
L('M236 184V120','#5a4638',3)
# outer wall: round bastions with broad teeth, seen from left to right
def bast(x,w,y,h,seed,c=B):
    """x left edge, y foot"""
    P(f'M{x-w*.03} {y}L{x} {y-h}Q{x+w/2} {y-h-9} {x+w} {y-h}L{x+w*1.03} {y}Q{x+w/2} {y+9} {x-w*.03} {y}Z',c[0]);ps=[(x-w*.03,y+4),(x,y-h),(x+w,y-h),(x+w*1.03,y+4)];st(ps,('#c7a87a','#8f7354','#b5946a','#7a624a','#d6bd94','#a07c52'),int(w*h/85),seed,(9,20),7,.85)
    P(f'M{x-w*.03} {y}L{x} {y-h}Q{x+w*.12} {y-h-5} {x+w*.26} {y-h-6}L{x+w*.24} {y+6}Q{x+w*.1} {y+4} {x-w*.03} {y}Z','#3f2f24','opacity=".32"');P(f'M{x+w*.72} {y-h-6}Q{x+w*.86} {y-h-4} {x+w} {y-h}L{x+w*1.03} {y}Q{x+w*.9} {y+4} {x+w*.74} {y+6}Z','#ffe2ae','opacity=".22"')
    n=max(3,round(w/38))
    for i in range(n):a=x+w*i/n+w*.03;q=w/n*.68;t=(a+q/2-x)/w;yy=y-h-14*math.sin(math.pi*t)*.6;R(a,yy-20,q,26,c[0]);R(a,yy-20,q*.3,26,c[1]);P(f'M{a-2} {yy-19}Q{a+q/2} {yy-29} {a+q+2} {yy-19}Z',c[2]);[R(a+3+k*9,yy-13+k*7,8,5,'#c7a87a','rx="2"') for k in(0,1)]
def curt(x0,x1,y,h,seed,n):
    R(x0,y-h,x1-x0,h,B[0]);st([(x0,y),(x0,y-h),(x1,y-h),(x1,y)],('#c7a87a','#8f7354','#b5946a','#7a624a','#a07c52'),int((x1-x0)*h/90),seed,(9,20),7,.85);w=(x1-x0)/n;[(R(x0+i*w+3,y-h-17,w*.62,22,B[0]),R(x0+i*w+3,y-h-17,w*.2,22,B[1]),R(x0+i*w+1,y-h-19,w*.62+4,5,B[2])) for i in range(n)]
P('M770 610V470H900V610Z','#7a624a');st([(770,610),(770,470),(900,470),(900,610)],('#8f7354','#6b5540','#a07c52'),130,8)
curt(196,360,604,104,4,5);curt(516,640,608,110,5,4)
bast(34,72,596,86,11);bast(104,128,602,126,12);bast(352,182,612,142,13);bast(606,176,612,134,14)
[P(f'M{x-5} {y}h10v-11h11v-10h-11v-11h-10v11h-11v10h11Z','#d9bd8f') for x,y in((478,592),(660,598))]
# small arched gate with the open door, sign easel left out; pots beside it
P('M540 612V566Q542 536 566 534Q590 536 592 566V612Z','#e2b878');P('M548 612V568Q550 544 566 542Q582 544 584 568V612Z','#3f2f28');P('M548 612V568Q550 546 562 543V612Z','#6b4630');[L(d,'#8a6a4a',1.500) for d in('M541 580l8 0','M583 580l8 0','M546 556l7 4','M586 556l-7 4','M566 534v8')]
# the square house on the wall with its red roof and chimney
P('M744 488V414L812 404L852 416V488Z','#b9895a');P('M812 404L852 416V488H812Z','#98704a');st([(746,488),(746,416),(810,406),(810,488)],('#cda06a','#a57848','#d9b07a'),60,9);P('M734 418L770 388L826 386L862 418L812 406Z','#d9593a');P('M734 418L770 388L826 386L812 406Z','#e8714a');[L(f'M{770+i*10} 389L{748+i*11} {414-i*1.300:.0f}','#a8432f',1.800) for i in range(6)];R(764,368,16,28,'#c98a5a');R(761,364,22,6,'#e6bf82');R(772,436,15,22,'#e8d2ac');R(775,439,9,16,'#4a3a34');R(826,430,12,20,'#8a3f2c')
# trees at the right, bank of grass
for x,y,s,h in((880,600,1.45,'gold'),(826,612,.85,'orange')):ft(x,y,s,h)
ft(16,604,1.1,'red')
# the esplanade of bare earth
GP('M0 900V604Q220 616 450 616T900 606V900Z','#e6bf8c','#b98d5c');P('M0 604Q220 616 450 616T900 606V622Q700 632 450 632T0 618Z','#9c9488');[E(rnd(0,900),rnd(650,890),rnd(20,60),rnd(2,5),pick(('#c79a68','#f0d0a2','#ad8252')),'opacity=".6"') for _ in range(46)];litter(0,240,622,700,34,1.500);litter(700,900,622,700,34,1.500);litter(0,900,640,896,70,1.900)
[pot(x,628,.52,('#c9452f','#e8b23a'),'#a5673a') for x in(524,612)]
# bench under a bare tree, visitors in coats, a museum guide with children, a man with roasted chestnuts
bare(70,760,1.55,leaves=24);R(790,690,104,8,'#8d5a36');R(790,672,104,7,'#a5673a');R(790,658,104,7,'#a5673a');[R(x,654,5,56,'#4a3a30') for x in(800,880)];cat(838,692,.6,'#8d8a90','#6a6870')
person(436,738,112,'#2f6a8f','#3a3a48','#4a3426',SKIN[1],neck='#e0a83a',arms=[(HIP,None),(UPR,None)],hat='wool',hatc='#c9452f');person(486,742,108,'#c9452f','#5a3f5f','#8a5a2c',SKIN[0],skirt=True,neck='#fff6e2',arms=[(HOLD,None),(HOLDR,None)],long=True)
person(660,742,110,'#6f7f3a','#4a3f38','#b9b4ad',SKIN[1],neck='#c9452f',arms=[(HIP,None),(HOLDR,None)],hat='flat');person(706,744,106,'#8a4a8f','#4a3f58','#c9c4bc',SKIN[0],skirt=True,arms=[(HOLD,None),(HIPR,None)],bun=True,neck='#e0a83a');dog(762,752,.6,'#8a5a36','#4a3426',-1)
# the chestnut seller's cart
G(180,872,1.12);E(0,2,90,9,'#000','opacity=".2"');P('M-72 -64H72L60 -18H-60Z','#8d3a2c');P('M-72 -64H-50L-42 -18H-60Z','#6b2a20');R(-78,-74,156,12,'#c9a25a','rx="3"');[C(a,-6,19,'#3a332c') or C(a,-6,13,'#c9a25a') or C(a,-6,4,'#3a332c') for a in(-38,38)];[C(rnd(-40,40),-78-rnd(0,8),6,pick(('#5f2f1a','#7a3f22','#8f5230'))) for _ in range(30)];R(36,-112,26,40,'#5a5a62');R(32,-116,34,7,'#3a3a42');[P(f'M{a-8} -74L{a} -100L{a+8} -74Z',c) for a,c in((-60,'#f6eedc'),(-46,'#e8dcc0'))];Z();smoke(234,738,120,26,.5,'#fff',2)
person(98,884,176,'#4a5a4a','#3a332c','#b9b4ad',SKIN[1],arms=[(FW,None),(HIP,None)],hat='flat',neck='#c9452f',apron='#efe6d2',beard='#d8d4cc')
person(352,888,166,'#e0a83a','#4a3a50','#4a3426',SKIN[0],arms=[(FWL,None),(HOLDR,None)],neck='#2f6a8f',hat='wool',hatc='#2f6a8f');P('M298 770L304 746L314 772Z','#f6eedc');[C(300+i*4,762-(i%2)*4,3.400,'#7a3f22') for i in range(3)]
person(420,888,116,'#c9452f','#2f4f6f','#8a5a2c',SKIN[1],arms=[(UPR,None),(HOLD,None)],neck='#e8f0f2',hat='wool',hatc='#3f7a52')
# guide with children and a book, telling the story of the tower
person(560,886,172,'#3f5f4a','#3a2f38','#6b2f2a',SKIN[0],skirt=True,arms=[('M-18 -110Q-36 -124 -40 -150',None),(HOLDR,None)],neck='#e8b23a',hat='beret');G(570,790,1,1,8);R(-15,-11,30,22,'#c9452f','rx="2"');R(-12,-9,24,18,'#fff6e2');L('M0 -9v18','#c9452f',2);Z()
back(640,892,112,'#e8b23a','#2f3f5a','#8a5a2c',SKIN[0],arms=[('M20 -110Q36 -124 34 -148',None)]);back(694,894,104,'#2f7a8f','#5a3f38','#2b2320',SKIN[2],bun=True);person(752,888,120,'#8a4a8f','#3a4a5a','#4a3426',SKIN[1],f=-1,arms=[(FW,None),(HIP,None)],neck='#f0c14b',hat='cap')
pile(842,880,.95);robin(842,826,1.05,-1);pigeon(476,800,.95);pigeon(486,868,.95,-1,'#e8ecf0');blowing(5,250,390,630,690,1.1);blowing(3,560,620,650,700,1)
