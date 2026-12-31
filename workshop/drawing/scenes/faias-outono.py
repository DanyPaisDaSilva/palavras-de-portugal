# from the photo: the forest track between the beeches; tall slender grey-brown trunks with moss at the right, dark earth bank with trunks at the left, yellow leaves at the left and orange at the right, red-orange carpet of leaves, pale mist at the end of the track
skyf('mist',361,900);GR='none';SK=0;GREEN=.0;FALL=False
A(f'<defs>{grad("bgf",(0,"#f3b94a"),(.35,"#ffe09a"),(.62,"#fff1dc"),(1,"#f3cfa0"))}<radialGradient id="glow" cx="430" cy="440" r="330" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#fff6e6" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>');R(0,0,900,900,'url(#bgf)')
random.seed(21)
YE=('#f7c52e','#ffdb4d','#e8a91f','#f0b52a','#fbe57a');OR=('#f08a2a','#f7a63a','#d96a1f','#e8781f','#ffc25a');RE=('#d9552a','#c43f22','#ec7a35','#a5321f','#f29a4a');PA=('#ffd98a','#f9c978','#ffe3a5','#f5b768')
def lf(x,y,s,c,r):
    G(x,y,s,1,r);P('M0 -10Q8 -4 6 4Q4 10 0 11Q-4 10 -6 4Q-8 -4 0 -10Z',c);Z()
def spray(x,y,w,h,n,cs,s=1,a=0,br=True,seed=0):
    """a layered beech branch: leaves along a nearly level twig"""
    r=random.Random(int(x*7+y*3)+seed);G(x,y,1,1,a)
    for _ in range(int(n*.35)):C(r.uniform(-.8,.8)*w,r.uniform(-.7,.7)*h,r.uniform(9,17)*s,r.choice(cs[:3]),'opacity=".6"')
    if br:L(f'M{-w} {h*.1:.0f}Q0 {-h*.3:.0f} {w} {h*.15:.0f}','#5a3f30',2.6*s)
    for _ in range(n):t=r.uniform(-1,1);q=r.gauss(0,.5)*(1-.5*abs(t));lf(t*w,q*h,s*r.uniform(.75,1.3),r.choice(cs),r.uniform(0,360))
    Z()
def trunk(x0,x1,y1,w0,w1,c=('#83766a','#5f544b','#a89a8a'),moss=True,y0=-10,seed=1,op=None):
    """slender trunk from (x0,y0) down to its foot (x1,y1)"""
    r=random.Random(seed);k=len(o);d=f'M{x0-w0/2} {y0}Q{(x0+x1)/2-w0*.55:.0f} {(y0+y1)/2:.0f} {x1-w1/2} {y1-22}Q{x1-w1*.62:.0f} {y1-6} {x1-w1*.95:.0f} {y1}H{x1+w1*.95:.0f}Q{x1+w1*.62:.0f} {y1-6} {x1+w1/2} {y1-22}Q{(x0+x1)/2+w0*.55:.0f} {(y0+y1)/2:.0f} {x0+w0/2} {y0}Z';P(d,c[0],f'opacity="{op}"' if op else '')
    if op:return
    A(f'<clipPath id="t{k}"><path d="{d}"/></clipPath><g clip-path="url(#t{k})">');L(f'M{x0-w0*.34} {y0}Q{(x0+x1)/2-w0*.4:.0f} {(y0+y1)/2:.0f} {x1-w1*.4} {y1}',c[1],w1*.42);L(f'M{x0+w0*.36} {y0}Q{(x0+x1)/2+w0*.4:.0f} {(y0+y1)/2:.0f} {x1+w1*.4} {y1}',c[2],w1*.16)
    for _ in range(int((y1-y0)/20)):
        y=r.uniform(y0,y1);t=(y-y0)/(y1-y0);x=x0+(x1-x0)*t+r.uniform(-.4,.4)*w1;q=r.random()
        if moss and q<.45:E(x-w1*.15,y,r.uniform(4,8),r.uniform(9,20),r.choice(('#7f8f35','#9aa545','#6a7a2f')),'opacity=".85"')
        elif q<.7:E(x,y,r.uniform(3,6),r.uniform(4,8),'#cfc6b4','opacity=".7"')
        else:L(f'M{x-5:.0f} {y:.0f}q5 4 10 0','#4a4038',2.4)
    Z()
# far trees dissolving in the mist
for x,y,w in((150,560,10),(205,580,9),(262,590,8),(318,600,8),(352,604,6),(392,606,7),(432,606,6),(478,604,8),(560,600,10),(636,600,11),(682,610,9),(756,620,12),(842,630,12),(108,540,12)):trunk(x+rnd(-8,8),x,y,w*.8,w,('#c99f78',)*3,False,op=.55)
[spray(x,y,w,h,n,PA,1.05,a,False) for x,y,w,h,n,a in((180,120,150,70,46,4),(400,60,140,60,44,-6),(560,150,130,70,42,6),(330,210,110,50,30,-4),(700,240,130,70,40,3),(820,90,130,80,44,0),(260,330,90,40,24,5),(560,330,90,40,24,-6),(760,420,120,60,34,2),(160,440,110,50,28,-4),(620,470,80,40,20,4))]
R(0,0,900,900,'url(#glow)')
[L(d,'#fff',w,'opacity=".28"') for d,w in(('M430 -10L250 620',36),('M470 -10L420 620',28),('M510 -10L560 600',34),('M392 -10L120 520',20))]
# slope falling away at the right, bank at the left
GP('M470 610Q640 590 900 640V900H560Z','#e8963f','#a5522a');GP('M0 520Q90 540 170 590Q250 620 300 624L260 700L0 780Z','#5f3f2c','#3f2a20')
# middle trunks with their leaves
for x0,x1,y,w0,w1,s in((150,132,600,13,18,3),(98,104,560,10,14,4),(588,570,668,15,20,5),(668,655,690,17,23,6),(300,286,622,8,11,8)):trunk(x0,x1,y,w0,w1,('#a5897a','#8a6d5f','#c2a996'),True,seed=s)
[spray(x,y,w,h,n,cs,s,a) for x,y,w,h,n,cs,s,a in((230,70,130,60,62,YE,1.25,8),(330,150,90,42,40,YE,1.15,-8),(150,190,130,56,62,YE,1.25,6),(270,266,100,44,44,YE,1.2,10),(130,322,130,54,58,YE,1.25,-5),(240,412,96,40,40,YE,1.15,12),(100,456,100,40,40,('#f0b52a','#e8a91f','#f7c52e','#d98a1f'),1.2,-8),(220,520,90,32,30,YE,1.1,10),(610,70,110,60,54,OR,1.25,-8),(650,210,100,54,50,OR,1.25,6),(590,300,90,40,36,('#f9b548','#f7a63a','#ffc25a','#f08a2a'),1.15,-10),(660,376,100,46,46,OR,1.2,8),(590,470,80,36,30,('#f9b548','#f7a63a','#ffc25a','#f08a2a'),1.1,-8),(680,540,100,40,40,OR,1.15,6))]
# trunks close to us
trunk(16,14,720,50,64,('#6f6256','#4a4038','#94877a'),True,seed=11);trunk(72,66,640,28,34,('#7a6c5f','#54483f','#a09282'),True,seed=12)
trunk(520,508,716,28,38,seed=13);L('M516 70Q490 20 470 -10','#83766a',13);L('M524 60Q548 20 556 -10','#6f6256',12);trunk(626,594,752,24,32,seed=14);trunk(740,722,806,26,36,('#7d6f62','#5a4e45','#a59686'),seed=15);trunk(812,792,860,24,34,seed=16);trunk(886,874,930,46,62,('#5f544a','#40372f','#857869'),seed=17)
[spray(x,y,w,h,n,cs,s,a) for x,y,w,h,n,cs,s,a in((60,40,90,50,44,YE,1.4,4),(770,40,110,56,58,OR,1.4,-6),(860,170,80,50,40,('#ec7a35','#f08a2a','#d9552a','#f7a63a'),1.4,8),(760,170,80,40,34,OR,1.35,-10),(780,300,110,50,52,('#f08a2a','#ec7a35','#f7a63a','#d96a1f'),1.4,8),(850,420,80,44,38,RE,1.4,-8),(700,470,90,36,34,OR,1.3,10),(800,560,100,44,44,('#f7a63a','#f0b52a','#ec7a35','#ffc25a'),1.35,-6),(30,250,60,36,26,YE,1.4,10),(660,630,70,26,22,OR,1.2,6),(850,690,66,34,26,RE,1.3,8))]
# the carpet of leaves
GP('M0 760Q150 690 262 640Q380 606 500 622Q560 680 640 760L790 900H0Z','#e0683a','#b03a22');P('M262 640Q380 606 500 622L520 646Q380 634 236 654Z','#f7c39a','opacity=".7"')
def carpet(n,seed,cs):
    r=random.Random(seed)
    for y in sorted(626+274*r.random()**.8 for _ in range(n)):
        t=(y-626)/274;x0=max(0,262-t*600);x1=500+t*290;x=r.uniform(x0,x1);k=.45+1.15*t;A(f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f} {k*.6:.2f}) rotate({r.uniform(0,360):.0f})">');P('M0 -11Q8 -5 7 3Q5 10 0 12Q-5 10 -7 3Q-8 -5 0 -11Z',r.choice(cs));Z()
carpet(620,4,('#f08a3a','#c93f22','#e8602a','#f7b04a','#a52f1c','#d9552a','#f29a4a','#8f2a1a'))
# earth bank: roots, moss, stones
[L(d,'#8a6a50',w) for d,w in(('M40 600Q80 620 100 660T170 690',7),('M66 636Q110 640 140 620T220 640',6),('M20 660Q50 700 40 740',8))];[E(x,y,a,b,c) for x,y,a,b,c in((110,572,34,9,'#7f8f35'),(190,606,30,7,'#8f9a3a'),(30,560,28,9,'#6a7a2f'))];[rock(x,y,r,c) for x,y,r,c in((150,680,17,'#a59a8a'),(96,716,14,'#8f8475'),(214,664,12,'#a59a8a'))];litter(0,240,600,730,26,1.3,('#d9552a','#f08a3a','#c93f22','#f7b04a'))
# roe deer in the mist
def deer(x,y,s,f=1,c='#b0764a'):
    G(x,y,s,f);E(0,0,40,5,'#000','opacity=".12"');[P(f'M{a-4} -44L{a-3} 0H{a+3}L{a+5} -44Z',c) for a in(-26,-16,18,27)];P('M-34 -44Q-38 -66 -14 -66L20 -66Q34 -68 34 -48Q20 -34 -6 -38Q-28 -36 -34 -44Z',c);P('M18 -62L32 -92L44 -84L34 -50Z',c);P('M28 -92Q32 -106 46 -100L62 -90Q62 -82 50 -82L36 -80Z',c);P('M30 -98L18 -108L34 -106Z',c);C(44,-94,2.2,'#2b2018');C(61,-88,2.4,'#2b2018');E(-34,-54,5,8,'#fff6e6');L('M36 -102Q34 -116 40 -122M42 -102Q44 -114 52 -118','#6d4c38',2.6);Z()
deer(392,644,.72,-1,'#c4926a');deer(330,650,.56,1,'#cf9f78')
# walkers: grandparents from behind arm in arm, a child throwing leaves, a dog, basket with mushrooms
back(262,790,176,'#2f6a8f','#3f3a44','#b9b4ad',SKIN[1],arms=[('M-19 -110Q-32 -92 -28 -70',None)],hat='flat');back(326,792,166,'#8f3a5a','#4a3a4a','#d0cbc4',arms=[('M18 -110Q32 -92 28 -72',None)],bun=True);L('M284 690Q296 716 310 694','#8f3a5a',11);[P(f'M{x-12} {y}Q{x} {y+9} {x+12} {y}L{x+13} {y+9}Q{x} {y+19} {x-13} {y+9}Z',c) for x,y,c in((262,652,'#e8b23a'),(326,662,'#f3e6c4'))]
person(454,852,142,'#e8b23a','#2f5f7a','#8a5a2c',SKIN[0],neck='#c9452f',hat='wool',hatc='#3f7a52',arms=[(UP,None),(UPR,None)]);[leaf(x,y,s,c,a,k) for x,y,s,c,a,k in((404,694,1.5,'#f7c52e',20,'oval'),(438,664,1.3,'#d9552a',-40,'oak'),(480,672,1.5,'#f7c52e',60,'oval'),(506,700,1.4,'#c93f22',10,'oval'),(420,724,1.1,'#ec7a35',80,'oval'))]
dog(566,872,1.05,'#f0dcc0','#a5703a',-1);pile(150,886,1.15,('#d9552a','#f08a3a','#f7c52e','#c93f22','#a5321f'));G(54,868,.98);Z();basket(54,884,1.12,'mushrooms')
# animals of the forest: woodpecker, squirrel, jay, robin, hedgehog, mushrooms, ferns
def wood_p(x,y,s,f=1):G(x,y,s,f);P('M-4 34L-12 58L2 44Z','#1f1f26');P('M-12 30Q-22 -6 -4 -26Q14 -24 12 6Q8 30 -4 40Z','#1f1f26');P('M4 20Q14 6 10 -14Q0 -8 -4 12Q-4 26 4 20Z','#f7f0e4');P('M-8 26Q-6 40 2 36L6 22Z','#d9362b');C(2,-30,11,'#1f1f26');E(7,-28,6,5,'#f7f0e4');P('M-8 -36Q-2 -44 6 -40L0 -34Z','#d9362b');P('M12 -33L30 -30L12 -27Z','#4a4a50');C(6,-32,2,'#111');[E(-8,a,5,2.2,'#f7f0e4') for a in(-10,-2,6,14)];Z()
wood_p(482,300,1.05,1);squirrel(182,592,1.0,-1)
def jay(x,y,s,f=1):G(x,y,s,f);P('M-40 18L-16 2L-10 12Z','#2b2b33');P('M-24 12Q-20 -14 6 -18Q26 -16 22 4Q12 20 -8 18Z','#d9a58a');P('M-22 12Q-14 -8 4 -6Q0 10 -16 16Z','#2b2b33');P('M-6 0Q2 -8 8 -4L2 8Z','#2c7fd0');[L(f'M{-3+i*4} {-2-i}l-2 7','#fff',1.6) for i in range(3)];C(20,-20,11,'#d9a58a');P('M29 -22L44 -18L29 -15Z','#4a4a50');L('M26 -13L34 -8','#2b2b33',3.4);C(23,-23,2.2,'#111');L('M2 18v10M10 17v10','#8a5a3a',2.4);Z()
jay(690,436,1.1,1);robin(56,826,1.05,1);hedgehog(672,890,1.05,-1)
[shroom(x,y,s,c,sp) for x,y,s,c,sp in((746,880,1.15,'#c9452f',True),(778,892,.85,'#c9452f',True),(188,744,.9,'#b5652f',False),(210,752,.7,'#c98f4a',False))]
def fern(x,y,s,a=0,c=('#c98a3a','#e0a84a')):
    G(x,y,s,1,a);L('M0 0Q-4 -50 0 -100','#8f5a2c',3)
    for i in range(9):b=-12-i*10;w=36-i*3.4;[P(f'M0 {b}Q{q*w*.5:.0f} {b-12} {q*w:.0f} {b-6}Q{q*w*.5:.0f} {b} 0 {b+5}Z',c[(i+(q>0))%2]) for q in(-1,1)]
    Z()
[fern(x,y,s,a) for x,y,s,a in((828,894,.95,-12),(664,776,.6,14),(752,760,.62,-10),(836,790,.7,10))]
def fall1(n,seed):
    r=random.Random(seed);[leaf(r.uniform(170,560),r.uniform(60,600),r.uniform(.9,1.4),r.choice(('#f7c52e','#ec7a35','#d9552a','#e8a91f')),None,'oval') for _ in range(n)]
fall1(16,6)
