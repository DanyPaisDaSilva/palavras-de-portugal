# from the photo: looking straight down on the open copper pan, prawns like spokes, blue-black mussels with orange flesh, clams in red sauce; the lid lies open on its hinge like the other half of a shell; clay dish with parsley and lemon. Autumn: sweet potatoes from Aljezur, chestnuts, pomegranate, red wine, plaid cloth, leaves
RK=('#c99a68','#8f6440','#e8c594','#b07f50','#d9ae7c')
def crag(pts,cs=RK,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',e=''):
    """cliff of broken stone; bed: number of layers"""
    q=random.Random(seed);d='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);xs=[p[0] for p in pts];ys=[p[1] for p in pts];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def foam(x,y,w,s=1,seed=1):
    q=random.Random(seed)
    for i in range(int(w/(9*s))):t=i/(w/(9*s));C(x+w*t,y+q.uniform(-4,5)*s+math.sin(t*3.14)*6*s,q.uniform(5,10)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
skyf('fallgold',88,10);GR='none';SK=0;FALL=False
R(0,0,900,900,'#2f5a58');q=random.Random(2)
for j in range(8):
    y=j*113;R(0,y,900,111,('#33625f','#2c5653','#386966','#2f5c59')[j%4]);L(f'M0 {y+111}H900','#1b3a39',4)
    for _ in range(7):x=q.uniform(0,800);w=q.uniform(60,200);yy=y+q.uniform(14,98);L(f'M{x:.0f} {yy:.0f}q{w/2:.0f} {q.uniform(-9,9):.0f} {w:.0f} 0','#224947' if q.random()<.6 else '#4d817c',2.2,'opacity=".7"')
CU=('#d98146','#a5532a','#f3b07c','#8a4020','#ffd9b3')
def sh(x,y,r):E(x+12,y+16,r,r,'#0f2524','opacity=".38"')
# plaid wool cloth under the pan, at the left
G(120,640,1,1,-14);R(-210,-120,420,420,'#a5352f');[R(-210+i*70,-120,24,420,'#e8b23a','opacity=".55"') for i in range(6)];[R(-210,-120+i*70,420,24,'#2f4a6a','opacity=".5"') for i in range(6)];[R(-210+i*70+30,-120,5,420,'#fff3dc','opacity=".8"') for i in range(6)];[R(-210,-120+i*70+30,420,5,'#fff3dc','opacity=".8"') for i in range(6)];Z()
# ---- the lid: hollow half, open on the hinge
sh(372,70,262);C(372,62,264,CU[1]);C(372,62,250,CU[0]);C(372,62,226,'#c46c36');C(372,70,196,'#b35c2b');C(372,80,150,'#a5522a')
# hammered dents, bright at one side and dark at the other
for j,r_ in enumerate((44,84,124,164,204,238)):
    n=max(6,int(r_*6.283/(26+j*3)))
    for k in range(n):
        a=(k+.5*(j%2))*6.283/n;x,y=372+r_*math.cos(a),66+r_*math.sin(a);u=8.5+j*1.2;E(x,y,u,u*.8,CU[3],'opacity=".5"');E(x+2,y+2.4,u*.82,u*.62,('#e8955a','#d9834a')[k%2],'opacity=".85"')
P('M150 60A224 224 0 0 0 330 284Q210 230 186 60Z',CU[4],'opacity=".45"');P('M560 170A224 224 0 0 1 470 262Q540 200 552 120Z',CU[4],'opacity=".4"');L('M126 62A247 247 0 0 0 618 62',CU[4],4,'opacity=".7"')
# wooden spoon left across the lid, bay leaves
L('M206 34L452 176','#3a1a0c',17,'opacity=".35" transform="translate(6 12)"');L('M206 34L452 176','#c98a4a',15);L('M206 30L452 171','#edbd80',4.5);A('<g transform="translate(486 196) rotate(30)">');E(5,12,50,33,'#3a1a0c','opacity=".35"');E(0,0,50,33,'#c98a4a');E(4,1,37,23,'#a5682f');E(8,4,28,16,'#c9431f');Z()
[(G(x,y,1.5,1,r_),P('M0 -26Q15 -8 0 26Q-15 -8 0 -26Z','#4f7a3a'),P('M0 -26Q15 -8 0 26Z','#6f9a4a'),L('M0 -22V32','#d3d09a',1.8),Z()) for x,y,r_ in((258,196,40),(306,232,100),(520,70,-30),(460,42,60))]
# hinge and side clasps
R(318,306,108,30,CU[3],'rx="6"');[R(322+i*21,302,17,38,CU[2] if i%2 else CU[0],'rx="5"') for i in range(5)];[C(330.500+i*21,321,3,CU[3]) for i in range(5)]
# ---- the pan with its food
cx,cy=372,598
for s in(-1,1):R(cx+s*286-26,cy-30,52,60,CU[1],'rx="14"');R(cx+s*290-18,cy-20,36,40,'#d9b45a','rx="9"');R(cx+s*290-9,cy-10,18,20,'#8a6a2a','rx="5"')
sh(cx,cy,280);C(cx,cy,282,CU[1]);C(cx,cy,276,CU[0]);C(cx,cy,264,CU[2]);C(cx,cy,256,CU[1]);C(cx,cy,250,'#b5351c');C(cx,cy,238,'#c9431f');L(f'M{cx-262} {cy-60}A268 268 0 0 1 {cx-60} {cy-262}',CU[4],7,'opacity=".9"');L(f'M{cx+266} {cy+40}A268 268 0 0 1 {cx+90} {cy+252}',CU[4],6,'opacity=".7"')
q=random.Random(9)
for _ in range(120):a=q.uniform(0,6.283);t=math.sqrt(q.random())*236;C(cx+t*math.cos(a),cy+t*math.sin(a),q.uniform(3,9),q.choice(('#d9582a','#a52f18','#e8763a','#f0944a')),'opacity=".6"')
def at(a,r_,rot=0):
    """group that looks outward from the middle of the pan"""
    t=math.radians(a);A(f'<g transform="translate({cx+r_*math.cos(t):.1f} {cy+r_*math.sin(t):.1f}) rotate({a+rot})">')
def prawn(a,f=1,k=1):
    """tail in the middle, body curls at the rim; x points outward"""
    at(a,30);A(f'<g transform="scale({k} {f*k})">')
    d='M34 0Q80 -34 130 -30Q188 -22 190 18Q184 48 150 46'
    L(d,'#8a2a14',47,'opacity=".45" transform="translate(3 6)"');L(d,'#e0764a',42);L(d,'#f5a67c',32);L('M44 -8Q86 -40 130 -38Q176 -30 180 2','#ffd6b8',9)
    [L(e_,'#cf5a34',3.6) for e_ in('M70 -36Q80 -14 72 2','M100 -48Q104 -22 96 -8','M130 -52Q128 -26 122 -10','M162 -46Q152 -24 142 -10','M192 -20Q174 -8 160 2','M206 18Q184 18 168 18')]
    P('M44 -12L-6 -24L6 -6L-14 2L8 8L-2 22L42 12Z','#c42a1c');L('M36 -4L4 -14M36 2L0 2','#f0705a',2.6);[L(f'M{84+i*16} {6-i*2}q-4 14 4 24','#e8825a',4) for i in range(4)];C(152,44,11,'#d9583a');C(158,46,3.8,'#1b1210');L('M146 52Q120 70 84 62M150 56Q134 84 98 86','#c9402a',2.6)
    Z();Z()
def mussel(a,r_,rot=0,s=1):
    at(a,r_,rot);A(f'<g transform="scale({s})">');P('M-84 0Q-46 -50 26 -48Q84 -40 86 4Q80 46 24 48Q-44 46 -84 0Z','#0f1626','transform="translate(4 7)" opacity=".5"');P('M-84 0Q-46 -50 26 -48Q84 -40 86 4Q80 46 24 48Q-44 46 -84 0Z','#1b2540');P('M-70 0Q-38 -38 26 -37Q70 -30 72 4Q66 34 24 37Q-36 34 -70 0Z','#8fa9cc');P('M-70 0Q-38 -38 26 -37Q40 -34 48 -30Q-10 -24 -70 0Z','#d3e0f0');L('M-52 26Q-10 48 40 42','#4a6294',4)
    P('M-16 4Q-14 -24 20 -26Q58 -22 60 4Q54 28 20 28Q-10 26 -16 4Z','#d9671f');P('M-10 0Q-6 -18 20 -20Q50 -16 52 2Q30 -8 14 0T-10 0Z','#f7a043');L('M-10 12Q10 20 26 12T54 10','#4a2418',4.5);C(34,-8,4,'#ffd08a');Z();Z()
def clam(a,r_,rot=0,s=1):
    at(a,r_,rot);A(f'<g transform="scale({s})">');P('M-44 0Q-46 -44 0 -46Q46 -44 44 0Q30 34 0 36Q-30 34 -44 0Z','#7a2a16','transform="translate(3 6)" opacity=".5"');P('M-44 0Q-46 -44 0 -46Q46 -44 44 0Q30 34 0 36Q-30 34 -44 0Z','#f3e6cd');P('M-36 0Q-36 -36 0 -38Q36 -36 36 0Q24 26 0 28Q-24 26 -36 0Z','#fffaf0');[L(f'M{-38+i*15} {-20-(3-abs(i-2.5))*8:.0f}l{(i-2.5)*-3:.0f} 9','#c9a87a',2.6) for i in range(6)];P('M-22 2Q-22 -20 2 -20Q26 -18 24 4Q14 20 -2 18Q-20 16 -22 2Z','#e0762c');P('M-14 -2Q-10 -14 4 -13Q18 -10 18 0Q4 -4 -14 -2Z','#ffb35f');Z();Z()
def cori(x,y,s,r):G(x,y,s,1,r);L('M0 30Q2 10 0 -4','#2f7a35',4);[(C(a,b,9,'#3f9a40'),C(a+6,b-5,7,'#5fb850'),C(a-6,b-4,7,'#2f8038')) for a,b in((0,-14),(-15,-2),(15,-2))];Z()
for a,f,k in((192,1,1.0),(262,1,1.02),(302,-1,1.0),(5,1,1.0),(72,1,1.0),(112,-1,1.04),(146,1,1.0)):prawn(a,f,k)
mussel(222,166,180,.96);mussel(330,170,180,.98);mussel(38,168,180,1.0);mussel(170,170,180,.94) if 0 else None;mussel(166,168,180,.95)
clam(92,176,40,.98);clam(282,184,-70,.86);clam(240,70,20,.01) if 0 else None;clam(20,206,60,.01) if 0 else None
[cori(x,y,s,r) for x,y,s,r in((378,560,1.15,20),(352,628,1.1,-60),(240,690,.95,-20),(500,500,.95,60),(470,740,.95,140))]
[(E(x,y,17,17,'#a51f14'),E(x,y,14,14,'#e0392a'),C(x,y,5,'#ffcfb8'),[C(x+9*math.cos(i*1.57),y+9*math.sin(i*1.57),2,'#ffe9c0') for i in range(4)]) for x,y in((404,604),(330,470),(560,660),(196,560))]
# ---- clay dish with parsley and lemon
sh(764,470,138);C(764,466,140,'#8a3a22');C(764,466,132,'#b5522f');C(764,466,116,'#9a4226');C(768,472,104,'#a84a2b');L('M642 420A130 130 0 0 1 760 336','#e08a62',6)
q=random.Random(14)
[L(f'M{790+i*5} 470q{-10+i*8} -30 {-24+i*18} -62','#3f8a3a',4) for i in range(5)]
for _ in range(80):a=q.uniform(0,6.283);t=math.sqrt(q.random());x,y=800+66*t*math.cos(a),412+50*t*math.sin(a);c=q.choice(('#1f6a2f','#2f8038','#4aa045','#6fbf55'));[C(x+7*math.cos(b),y+7*math.sin(b),5.4,c) for b in(0,1.26,2.5,3.77,5)]
G(736,508,1,1,-24);E(4,8,62,46,'#5a1f10','opacity=".4"');P('M-62 0Q-52 -44 0 -46Q50 -44 60 -6L74 0L60 8Q48 46 0 46Q-52 44 -62 0Z','#f2c81f');P('M-52 -8Q-40 -36 0 -38Q30 -36 44 -20Q0 -30 -52 -8Z','#fff09a');P('M-56 12Q-30 44 10 42Q46 38 58 10Q20 34 -56 12Z','#d9a010');[C(q.uniform(-44,44),q.uniform(-26,30),1.7,'#c99a10') for _ in range(22)];Z()
G(812,538,1,1,20);P('M-38 0Q0 -46 38 0Q0 14 -38 0Z','#f2c81f');P('M-31 -3Q0 -36 31 -3Q0 8 -31 -3Z','#fff6c0');[L(f'M0 -2L{-20+i*13} {-14-(1.5-abs(i-1.5))*5:.0f}','#f2c81f',2.4) for i in range(4)];Z()
# red wine and olives seen from above
sh(708,118,62);C(708,114,64,'#dcebf0','opacity=".9"');C(708,114,56,'#5f1428');C(708,114,48,'#8a1f3c');L('M672 96A40 40 0 0 1 706 72','#fff',6,'opacity=".7"');C(728,136,6,'#c9506a')
sh(842,196,66);C(842,190,66,'#fffaf0');C(842,190,60,'#2f6a9f');C(842,190,53,'#fffaf0');[(C(842+a,190+b,14,c),C(838+a,185+b,4.6,'#fff','opacity=".5"')) for a,b,c in((0,0,'#5a6a2f'),(-26,-10,'#3a2a3a'),(-10,-30,'#6f7f35'),(20,-24,'#4a3040'),(28,8,'#6f7f35'),(6,30,'#3a2a3a'),(-22,20,'#5a6a2f'))]
# roasted sweet potatoes
R(600,690,290,196,'#0f2524','rx="16" opacity=".35" transform="translate(10 12)"');R(600,690,290,196,'#b97a48','rx="16"');R(606,696,278,184,'#c98a55','rx="12"');[L(f'M612 {y}q120 -9 266 0','#a5683a',2.6,'opacity=".8"') for y in(724,762,804,846)]
def batata(x,y,s,r,open_):
    G(x,y,s,1,r);P('M-92 6Q-70 -40 4 -38Q66 -36 96 -4Q70 40 2 40Q-66 40 -92 6Z','#6a2f3f','transform="translate(4 7)" opacity=".4"');P('M-92 6Q-70 -40 4 -38Q66 -36 96 -4Q70 40 2 40Q-66 40 -92 6Z','#a5485a')
    if open_:P('M-78 4Q-58 -30 4 -28Q58 -27 80 -3Q58 30 2 30Q-56 30 -78 4Z','#e8862a');P('M-64 0Q-44 -22 4 -21Q46 -20 64 -5Q20 -12 -64 0Z','#ffb95f');[L(f'M{-44+i*22} {8-(i%2)*8}q8 6 16 0','#b95a14',3) for i in range(5)]
    else:P('M-74 -4Q-50 -30 4 -30Q40 -30 60 -18Q0 -24 -74 -4Z','#d98a96');[L(f'M{-50+i*26} {6+(i%2)*10}q8 -4 14 0','#6a2333',3) for i in range(5)]
    Z()
batata(704,740,.98,-8,False);batata(734,826,1.05,6,True);nut(846,740,1.9,10);nut(858,790,1.7,-26);nut(612+232,846,1.8,30)
# bread, pomegranate, garlic, leaves
sh(86,206,84);C(86,200,86,'#e9dcc0');C(86,200,78,'#fffaf0');[(G(x,y,1,1,r_),P('M-50 24Q-60 -22 -26 -30Q0 -40 26 -30Q60 -22 50 24Q0 34 -50 24Z','#a5622a'),P('M-42 18Q-50 -16 -22 -23Q0 -32 22 -23Q50 -16 42 18Q0 26 -42 18Z','#f7dfae'),[E(a,b,4,2.8,'#e0b878') for a,b in((-22,-4),(-4,-14),(16,-6),(-8,8),(26,8),(8,2))],Z()) for x,y,r_ in((76,176,-10),(98,222,12))]
G(76,832,1);E(8,10,70,66,'#0f2524','opacity=".4"');C(0,0,68,'#c4352f');P('M-50 -46A68 68 0 0 0 -40 55Q-66 0 -50 -46Z','#8a1f24');P('M-14 -66L-20 -88L-6 -76L2 -92L10 -76L24 -86L16 -64Z','#a52a28');P('M-34 -24Q0 -46 38 -22Q50 10 26 38Q-4 50 -30 34Q-46 6 -34 -24Z','#f7e2b0');q=random.Random(3);[(C(a,b,8.4,'#a5142c'),C(a-2,b-2.6,2.8,'#ff8a96')) for a,b in((-20,-16),(-2,-24),(18,-18),(-28,2),(-10,-4),(8,-4),(28,-2),(-20,18),(-2,14),(16,16),(-6,32),(12,32))];Z()
[(C(x,y,8,'#a5142c'),C(x-2,y-2,2.6,'#ff8a96')) for x,y in((158,860),(178,880),(150,886))]
[leaf(x,y,s,c,r_,'maple') for x,y,s,c,r_ in((28,40,2.6,'#e0a83a',20),(70,82,2.2,'#c9452f',-30),(622,52,.01,'#fff',0),(872,46,2.6,'#d9762f',30),(832,86,1.9,'#e8b23a',-20),(748,650,1.7,'#d9762f',10),(28,470,.01,'#fff',0))]
G(232,860,1);[nut(x,y,1.9,r_) for x,y,r_ in((0,0,-12),(38,14,24),(74,4,-6))];Z();burr(566,874,1.35);G(480,884,.01);Z()
[(L(f'M{x} {y}v{h}','#fff',.01)) for x,y,h in((0,0,1),)]
