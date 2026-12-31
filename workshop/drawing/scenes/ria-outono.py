# from the photo (Canal Central seen from the bridge): plaza with palms and house fronts at the left, the white house with arches at the far end; the moliceiros after photo 2: high curved bow, painted panels at bow and stern, big black rudder
skyf('fallgold',515,330);GR='lake';SK=1;GREEN=.0
S0,X0,Y0=1.15,78,176
lowsun(792,64,34);fc(110,40,.62);fc(640,38,.5);fc(330,26,.4)
W,WS_='#fbf6ea','#d8cfc6';OR,OD='#dd6f38','#a8472a'
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
def rows(x0,x1,ys,n,w,h,fr='#fff',g='#56687f'):
    s=(x1-x0)/n
    for y in ys:
        for i in range(n):a=x0+s*(i+.5)-w/2;R(a-1.2,y-1.2,w+2.4,h+2.4,fr);R(a,y,w,h,g);R(a+w/2-.4,y,.8,h,fr)
def rf(d,x0,x1,y0,y1,st=5):
    P(d,OR);k=len(o);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');x=x0
    while x<x1:L(f'M{x:.1f} {y0}V{y1}',OD,1,'opacity=".4"');x+=st
    Z()
# tall block behind with its aerials
R(504,204,104,56,'#c9c8c6');R(482,202,24,40,'#dcd6cc');R(500,199,86,6,'#8d949c');[R(508+i*8.500,208+j*10,5.500,6,'#6d7f92') for i in range(11) for j in range(5)];L('M536 200V166M532 178h8M534 170h4M553 200V182','#7d848c',1.600)
# the houses from left to right
R(60,238,130,110,W);rf('M56 240L70 230H180L194 240Z',56,194,228,242);rows(66,184,(252,276,302),7,8,13)
R(188,262,96,84,'#f3c9b4');rf('M184 264L200 243H280L292 264Z',184,292,240,266);rows(192,280,(274,298),6,8,14)
P('M252 346V262L280 241L308 262V346Z',W);P('M248 264L280 239L312 264L308 267L280 245L252 267Z','#e8dcc8');rows(258,302,(270,296),3,8,14);round_arch(274,252,12,14,'#56687f')
rf('M284 262L292 245H350L362 266H310Z',284,362,243,268);R(306,266,54,80,'#f0b79a');rows(308,358,(274,300),4,7,14)
rf('M306 246L322 229H400L430 215H470L528 247H392L386 252H330Z',306,530,213,254);R(388,246,140,94,W);R(388,246,140,3,'#e6dcc8');P('M430 217L452 214L470 228H414Z',W);R(446,218,8,7,'#56687f');rows(398,526,(256,282,308),10,7.500,13)
R(360,268,42,76,'#f7dd7a');P('M362 270V252Q368 250 370 246Q374 238 381 238Q388 238 392 246Q394 250 400 252V270Z','#f7dd7a');P('M360 254Q368 250 370 245Q374 236 381 236Q388 236 392 245Q394 250 402 254','none','stroke="#fff" stroke-width="2.400"');C(381,248,4,'#fff');C(381,248,2.600,'#56687f');rows(363,399,(262,288,314),3,7,14)
rf('M526 266L540 250H586L632 270V276H526Z',526,634,248,278);R(526,268,40,74,W);R(566,264,30,78,'#e9dfd0');rows(528,564,(276,298,318),4,6,12);rows(568,594,(274,296,316),3,6,12)
P('M578 252L600 238H640L704 268H620Z','#8d7a68');rf('M620 252L632 239H646L706 268H652Z',618,708,238,270);R(594,270,58,72,'#efe3cc');rows(597,650,(278,298),5,6,13);R(594,316,58,3,'#fff');P('M596 330H648L654 338H590Z','#c9452f');R(604,338,40,10,'#6d5a50')
R(650,274,12,70,'#f4c23a');rows(651,661,(282,304),1,5,12);R(662,264,42,82,W);P('M660 266L682 254L706 266Z',W);rows(664,702,(272,294,316),4,6,12)
# the big white house with the arches at the far end
R(702,262,142,88,'#efe6d6');R(794,262,50,88,WS_);R(700,258,146,5,'#fff');rf('M698 260L716 246H752L768 240H796L830 250L848 260Z',698,848,238,262);P('M750 258V250L770 240L790 250V258Z',W);round_arch(764,246,11,12,'#56687f');[R(700,y,146,1.800,'#fff') for y in(284,306)]
rows(704,792,(267,290),8,6,12);rows(796,842,(267,290),4,6,12);[round_arch(x,318,16,32,'#4a4650') for x in(708,731,754,777)];[round_arch(x,320,12,30,'#4a4650') for x in(800,822)]
R(846,300,40,50,'#d8d2c8');rows(848,884,(306,322),4,6,9);R(846,296,42,5,'#8d949c')
# trees of the plaza, planes turned yellow, and people strolling
[ft(x,y,s,h) for x,y,s,h in((92,362,.52,'gold'),(176,356,.5,'orange'),(214,352,.42,'gold'),(292,354,.5,'red'),(330,352,.44,'gold'),(378,350,.4,'orange'),(600,352,.3,'gold'),(660,352,.3,'orange'),(690,352,.26,'gold'))]
# far water and the bridge ramp
P('M640 366L720 354L900 350V420H600Z','#8fb4bd');P('M720 354Q800 344 890 350V356Q800 352 720 362Z','#f4efe2')
# plaza and white quay wall
P('M60 348H700L720 354L640 366L540 380L300 408L60 446Z','#e9dcc2');[L(f'M60 {y}L{x} {y2}','#cdb996',1.500,'opacity=".7"') for y,x,y2 in((366,690,354),(388,600,366),(414,440,384))];[L(f'M{x} 350L{x-(700-x)*.2:.0f} {356+(700-x)*.13:.0f}','#cdb996',1.500,'opacity=".6"') for x in range(120,680,44)]
P('M60 446L300 408L540 380L640 366L720 354V362L640 377L540 394L300 428L60 470Z','#fbf8ee');P('M60 470L300 428L540 394L640 377L720 362V367L640 386L540 404L300 442L60 488Z','#7d8a5a');P('M60 446L300 408L540 380L640 366L720 354V356L640 369L540 383.500L300 412L60 451Z','#fff')
litter(70,560,360,400,26,.7)
def palm2(x,y,h,r,s=1):
    """stout palm with a full crown: h trunk, r crown"""
    with evergreen():
        P(f'M{x-6*s} {y}Q{x-4*s} {y-h*.5} {x-5*s} {y-h}H{x+5*s}Q{x+4*s} {y-h*.5} {x+7*s} {y}Z','#8a6a48');[L(f'M{x-5*s} {y-h*k/9}l{10*s} {-2*s}','#5f4630',1.500) for k in range(1,9)]
        for a,c in[(q,'#2c6a3e') for q in(-10,16,40,64,90,116,140,164,190)]+[(q,'#4a9150') for q in(4,28,52,78,102,128,152,176)]+[(q,'#7fb45a') for q in(34,70,110,146)]:
            t=math.radians(a);ex,ey=x+r*math.cos(t),y-h-r*.8*math.sin(t)+r*.34;mx,my=x+r*.55*math.cos(t),y-h-r*.95*math.sin(t)-r*.08;P(f'M{x} {y-h}Q{mx-r*.05:.1f} {my-r*.09:.1f} {ex:.1f} {ey:.1f}Q{mx+r*.02:.1f} {my+r*.12:.1f} {x} {y-h}Z',c)
        [C(x+d,y-h+3*s,3*s,'#d98a2b') for d in(-5*s,0,5*s)]
palm2(566,366,34,20,.6);palm2(517,378,50,26,.7);palm2(468,381,74,30,.8);palm2(412,388,66,32,.85);palm2(333,392,30,30,.9);palm2(250,402,42,36,1);palm2(124,418,128,50,1.350)
# lamp, sunshade, walkers
L('M172 408V338','#2f4a7a',3);E(166,337,10,3,'#2f4a7a');L('M204 398V364','#e8e2d4',2);P('M184 366Q204 350 224 366Z','#2f8f9a')
for x,y,h,t,l in((292,398,34,'#c9452f','#3a3f4a'),(362,390,31,'#e0a83a','#3f4a6a'),(438,386,28,'#2f6a8f','#3a3f4a'),(612,366,20,'#c9452f','#3a3f4a'),(624,366,19,'#3f7a52','#3a3f4a'),(154,414,38,'#8a4a8f','#4a3a52')):person(x,y,h,t,l,neck='#f0c14b',hat='wool')
Z()
# ---- the water of the ria
GP('M0 350L255 299L531 256L646 235L738 214H900V900H0Z','#a9c4c0','#3f6f7f')
R(720,212,180,10,'#a9c4c0');L('M680 222Q800 212 900 216','#fffaf0',4)
random.seed(4)
for x,w,c in((560,40,'#f7dd7a'),(610,60,'#fbf6ea'),(690,34,'#efe3cc'),(740,120,'#efe6d6'),(470,60,'#e0a07a'),(400,60,'#f3c9b4'),(330,50,'#7fae7a')):
    for i in range(8):y=max(300 if x<540 else 262,304-(x-330)*.12)+i*13;R(x+rnd(-10,14),y,w*rnd(.5,1),5,c,'rx="2.500" opacity=".5"')
ripples(330,890,64,'#e9f4f2',0,900,.8);[L(f'M{x} {y}q18 -8 36 0t36 0','#ffe0a0',3,'opacity=".75"') for x,y in((730,300),(764,330),(700,352),(780,380),(740,412),(800,440),(720,470))]
# ---- moliceiros
def tri(x0,y0,x1,y1,n,cs,h=9):
    for i in range(n):a,b=i/n,(i+1)/n;P(f'M{x0+(x1-x0)*a:.1f} {y0+(y1-y0)*a:.1f}L{x0+(x1-x0)*b:.1f} {y0+(y1-y0)*b:.1f}L{x0+(x1-x0)*(a+b)/2:.1f} {y0+(y1-y0)*(a+b)/2+h:.1f}Z',cs[i%len(cs)])
def flower(x,y,r,c='#c8332f',c2='#8f1f22'):
    [P(f'M{x} {y}Q{x+r*2.1*math.cos(a-.35):.1f} {y+r*2.1*math.sin(a-.35):.1f} {x+r*2.5*math.cos(a):.1f} {y+r*2.5*math.sin(a):.1f}Q{x+r*2.1*math.cos(a+.35):.1f} {y+r*2.1*math.sin(a+.35):.1f} {x} {y}Z',q) for a,q in((.35,'#1f7a45'),(2.800,'#1f7a45'),(-.5,'#f0b429'),(3.700,'#f0b429'),(1.200,'#2f8f55'),(1.900,'#2f8f55'))]
    [C(x+r*.72*math.cos(k*1.047),y+r*.72*math.sin(k*1.047),r*.56,c) for k in range(6)];C(x,y,r*.56,c2);C(x,y,r*.42,'#f7c93a')
def frame(q,scene,c1='#c8332f',c2='#2456a8'):
    """painted panel in the four corners q (tl,tr,br,bl)"""
    d='M'+'L'.join(f'{a} {b}' for a,b in q)+'Z';P(d,c2);cx=sum(a for a,b in q)/4;cy=sum(b for a,b in q)/4
    for i in range(4):
        (a,b),(c,e)=q[i],q[(i+1)%4];n=max(3,int(math.hypot(c-a,e-b)/9))
        for j in range(n):t=(j+.5)/n;px,py=a+(c-a)*t,b+(e-b)*t;C(px+(cx-px)*.09,py+(cy-py)*.09,2.700,('#f7c93a',c1,'#fff')[j%3])
    k=len(o);d='M'+'L'.join(f'{cx+(a-cx)*.8:.1f} {cy+(b-cy)*.8:.1f}' for a,b in q)+'Z';P(d,'#fdf3d8');A(f'<clipPath id="fr{k}"><path d="{d}"/></clipPath><g clip-path="url(#fr{k})">');scene(cx,cy);Z()
def couple(x,y):
    R(x-60,y+12,120,40,'#7fae5a');R(x-60,y-60,120,72,'#bfe0ee');C(x+20,y-20,6,'#f7c93a')
    P(f'M{x-20} {y+26}Q{x-22} {y-2} {x-10} {y-4}Q{x} {y-2} {x-2} {y+26}Z','#c8332f');C(x-10,y-11,7.500,'#e8b48c');P(f'M{x-19} {y-12}Q{x-18} {y-23} {x-9} {y-21}Q{x-1} {y-20} {x-1} {y-13}Q{x-10} {y-18} {x-19} {y-12}Z','#f7c93a')
    P(f'M{x+4} {y+26}Q{x+2} {y-2} {x+13} {y-4}Q{x+24} {y-2} {x+22} {y+26}Z','#2456a8');C(x+12,y-11,7.500,'#d99a70');P(f'M{x+2} {y-13}H{x+22}Q{x+20} {y-23} {x+12} {y-23}Q{x+4} {y-23} {x+2} {y-13}Z','#1f2430');P(f'M{x+1} {y-20}q-5 -8 -8 -2q-1 4 8 9q9 -5 8 -9q-3 -6 -8 2Z','#e2415a')
def duckp(x,y):R(x-60,y+4,120,40,'#6fb0cc');R(x-60,y-60,120,64,'#ffe9b8');C(x-14,y-14,7,'#f08a24');P(f'M{x-20} {y+6}Q{x-14} {y+18} {x+4} {y+16}Q{x+22} {y+14} {x+22} {y-2}Q{x+10} {y+4} {x-4} {y}Z','#fff');C(x-14,y-6,8,'#fff');P(f'M{x-20} {y-6}l-9 3 9 3Z','#f08a24');C(x-15,y-8,1.600,'#222');L(f'M{x-26} {y+18}q8 -4 16 0t16 0t16 0','#fff',2)
def star(x,y,r):P('M'+'L'.join(f'{x+(r if i%2==0 else r*.42)*math.sin(i*.6283):.1f} {y-(r if i%2==0 else r*.42)*math.cos(i*.6283):.1f}' for i in range(10))+'Z','#c8332f')
def mol(x,y,s,f=1,low='#c8332f',mid='#fbf6ea',ins='#2f9fd0',edge='#1c1c22',crew=(),bow=couple,stern=duckp,top='#c8332f'):
    """moliceiro seen from the side, bow at the left; 640 long"""
    k=len(o);G(x,y,s,f)
    E(10,6,300,12,'#1f4a58','opacity=".35"')
    # rudder
    P('M276 -124L304 -122Q330 -70 340 6H282L262 -70Z',edge);P('M276 -124L304 -122L309 -108L272 -108Z','#1f7a45');P('M272 -108L309 -108L313 -96L268 -94Z',top);[L(f'M{277+i*2.500} {-74+i*26}l{42+i*4} 2','#4a4a52',2) for i in range(3)];C(294,-80,11,'#fff');star(294,-80,9);L('M262 -112H200','#8d5a30',5)
    # inside and benches
    P('M-232 -84Q-120 -52 0 -48Q150 -52 258 -96L250 -40H-220Z',ins);[R(a,-58+abs(a+20)*-.03,16,20,'#f0e6d0') for a in(-180,-110,-40,30,100,170)]
    for fn in crew:fn()
    # hull
    P('M-262 -206Q-284 -186 -298 -138Q-310 -84 -284 -42Q-262 -8 -226 4H262L276 -122Q238 -62 150 -44Q40 -30 -80 -36Q-196 -44 -238 -92Q-262 -122 -262 -206Z',mid)
    P('M-292 -56Q-268 -10 -226 4H262L267 -36Q120 -14 0 -14Q-180 -14 -292 -56Z',low);P('M-226 4H262L263 -6H-244Z','#000','opacity=".25"')
    L('M-262 -204Q-262 -122 -238 -92Q-196 -44 -80 -36Q40 -30 150 -44Q238 -62 275 -120',edge,9);tri(-196,-57,-96,-34,9,('#f7c93a','#c8332f'));tri(-20,-29,160,-39,15,('#f7c93a','#c8332f'))
    # the bow: high curved beak with its ornaments
    P('M-262 -206Q-284 -186 -298 -138Q-310 -84 -284 -42Q-262 -8 -226 4L-236 4Q-276 -10 -298 -46Q-324 -92 -310 -142Q-296 -192 -264 -212Z',edge);P('M-264 -212L-256 -222L-250 -210L-262 -198Z',top)
    P('M-266 -190Q-282 -170 -291 -140L-262 -136Q-264 -160 -266 -190Z','#2456a8');P('M-291 -140L-262 -136L-260 -124L-294 -128Z','#f7c93a');P('M-294 -128L-260 -124L-256 -112L-296 -116Z',top);[C(-276+i*1.500,-150-i*13,3.200-i*.4,'#f7c93a') for i in range(3)]
    flower(-272,-88,11)
    frame([(-250,-84),(-168,-42),(-170,-4),(-234,-6)],bow);frame([(176,-44),(248,-78),(250,-6),(178,-6)],stern)
    # life ring and mooring rope
    C(214,-92,15,'#e8622a') if 0 else None;C(-120,-22,10,'#f08a4a');C(-120,-22,5.500,low);C(96,-24,10,'#f08a4a');C(96,-24,5.500,low)
    Z();KEEP.append((k,len(o)))
TP=['#c9452f','#e0a83a','#3f7a52','#8a4a8f','#2f6a8f','#d9762f','#6a5a8a','#b5452f']
def crew(xs,h=112,seed=1,f=1):
    r=random.Random(seed);q=[]
    for i,a in enumerate(xs):
        c=TP[(i+seed)%8];nk=TP[(i+seed+3)%8];hr=r.choice(['#4a3426','#8a5a34','#c9c4bc','#2f2622']);wv=r.random()<.3;ht=('wool',None,'flat')[(i+seed)%3];q.append(lambda a=a,c=c,nk=nk,hr=hr,wv=wv,ht=ht,i=i:person(a,-5,h-10-(i%2)*8,c,'#3a3f4a',hr,neck=nk,hat=ht,arms=[(UPR if wv else DNR,None)],f=f))
    return q
def skipper(a):return[lambda:person(a,-14,134,'#c8332f','#2b2b33','#2f2622',neck='#fff6df',hat='cap',arms=[(DN,None),('M18 -108Q34 -100 44 -92',None)])]
A(f'<g transform="translate(152 402) scale(.42)">');mol(0,0,1,1,'#c8332f','#fbf6ea','#2f9fd0',crew=[]);Z()
A(f'<g transform="translate(640 292) scale(.2)">');mol(0,0,1,1,'#2f8f55','#fbf6ea','#c8332f',crew=crew((-60,30,110),110,2));Z()
A(f'<g transform="translate(792 268) scale(.15)">');mol(0,0,1,-1,'#c8332f','#fbf6ea','#f7c93a',crew=[]);Z()
mol(556,560,.9,1,'#2456a8','#fbf6ea','#f0b429',crew=skipper(206)+crew((-150,-92,-34,24,82,138),112,3))
[L(d,'#fff',4,'opacity=".8"') for d in('M250 566q-30 14 -70 12','M262 580q-30 18 -90 18','M860 566q20 6 40 4')]
mol(374,822,1.04,-1,'#c8332f','#fbf6ea','#2f9fd0',crew=skipper(206)+crew((-150,-92,-34,24,82,138),112,6),bow=lambda x,y:(R(x-60,y-60,120,100,'#ffe9b8'),flower(x,y+1,12,'#2456a8','#1a3a78')),stern=couple,top='#f0b429')
[L(d,'#fff',4,'opacity=".85"') for d in('M690 828q30 14 70 12','M682 842q40 18 96 14','M40 830q-20 6 -40 4')]
duck(812,700,1.200,-1);duck(744,676,.95);[L(f'M{x-40} {y+13}q20 8 40 0t40 0','#e9f4f2',3) for x,y in((812,700),(744,676))]
stand(842,846,1.300,-1);R(834,846,16,60,'#6d5a48');R(834,846,5,60,'#4a3a2c');R(832,842,20,7,'#8f7a62');R(866,862,14,44,'#6d5a48');R(866,862,4,44,'#4a3a2c');R(864,858,18,6,'#8f7a62')
gull(150,466,1.050);birds((520,24,.8),(560,38,.7))
[litter(a,b,c,d,n,1.250) for a,b,c,d,n in((20,240,500,540,4),(20,250,610,650,5),(420,860,350,410,7),(660,900,590,640,5),(700,800,840,880,3),(20,260,860,890,4))];leaf(300,636,1.300,'#e8b23a',40);leaf(210,524,1.200,'#d9502b',10,'maple')
mistband(300,30,.35,'#fff2d8')
