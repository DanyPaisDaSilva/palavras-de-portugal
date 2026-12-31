start('day',5,430)
# restaurant window with the hills and vines behind
R(0,0,900,900,'#f3dcae');
for i in range(0,900,60):R(i,0,58,430,'#f0d29a' if i%120 else '#f6e0b4')
R(0,0,900,46,'#7a4a2c');R(0,46,900,8,'#5a3420')
for x in(60,300,540,780):R(x-14,0,28,60,'#8d5a36')
A('<g>');R(330,96,330,250,'#7a4a2c');A('<clipPath id="wn"><rect x="342" y="108" width="306" height="226"/></clipPath><g clip-path="url(#wn)">')
R(342,108,306,226,'#8fd0ee');sun(590,150,20);cloud(420,150,.5);cloud(530,130,.3);ridge(235,14,'#6fae8a',3);ridge(262,10,'#86b757',4)
for k in range(4):vines(342,650,290+k*22,20,11,gr=False,post=False)
house(470,262,70,30,'#fff',n=3,rows=1);Z();R(489,96,12,250,'#7a4a2c');R(330,214,330,10,'#7a4a2c');R(318,340,354,16,'#8d5a36');pot(370,342,.8,('#d9362b','#ff8a7a'));pot(622,342,.8,('#f4b41a','#ffe08a'));Z()
# brick oven with fire
R(0,150,280,290,'#b5583a')
for j in range(12):
    for i in range(7):R(i*46-(j%2)*23,152+j*24,43,21,pick(['#c2664a','#b5583a','#a84e33','#c97152']),'rx="2"')
P('M34 420V290Q140 190 246 290V420Z','#4a2a20');P('M50 420V298Q140 214 230 298V420Z','#1f1310')
for x,h,c in((80,90,'#e8481c'),(120,120,'#f07a1c'),(165,100,'#e8481c'),(200,80,'#f07a1c'),(100,60,'#ffc23a'),(140,82,'#ffd85a'),(180,58,'#ffc23a')):P(f'M{x-22} 416Q{x-26} {416-h*.5} {x} {416-h}Q{x+4} {416-h*.6} {x+22} {416-h*.5}Q{x+26} {416-h*.2} {x+20} 416Z',c)
for x,r in((70,-8),(140,5),(200,-4)):A(f'<g transform="rotate({r} {x} 412)">');R(x-34,404,68,14,'#6b4a34','rx="7"');C(x+34,411,7,'#d9b48a');Z()
R(0,420,290,18,'#d9c9a6');
# shelf with wine and copper pans
R(700,190,180,12,'#7a4a2c');
for x,c in((724,'#2f4f33'),(766,'#5a2030'),(808,'#2f4f33'),(850,'#8a6a2c')):wine(x,190,.62,c)
R(700,330,180,12,'#7a4a2c');
for x,r in((740,30),(812,36)):C(x,282,r,'#c9703a');C(x,282,r*.8,'#e08a4c');R(x-4,282-r-22,8,26,'#8a4a24')
# hams, garlic and pans hang from the beam
for x,y in((76,64),(110,70)):L(f'M{x} 40V{y}','#5a3420',3);P(f'M{x-14} {y+56}Q{x-22} {y+26} {x-3} {y}H{x+3}Q{x+22} {y+26} {x+14} {y+56}Q{x} {y+68} {x-14} {y+56}Z','#b5482f');P(f'M{x-14} {y+56}Q{x-22} {y+26} {x-3} {y}Q{x-6} {y+34} {x} {y+62}Z','#8f3420')
for i in range(6):E(222+(i%2)*14,66+i*13,10,8,'#fff6e8');L(f'M{222+(i%2)*14} {60+i*13}v-5','#c9b89a',2)
# table
cloth(440,'#fffdf6','#d9362b')
wine(120,640,1.75,'#2f4f33','#fff6df','#d9a62c');glass(232,650,1.35,'#f0cf6a');
E(480,660,300,118,'#000','opacity=".18"');E(476,648,300,114,'#fff');E(476,648,284,106,'#dfe8f7');E(476,646,270,100,'#fff')
for i in range(26):
    a=i*6.283/26;C(476+277*math.cos(a),648+105*math.sin(a),4.6,'#2c5fb8')
def lett(x,y,r):
    """curly lettuce leaf"""
    G(x,y,1,1,r);P('M-24 8Q-32 -8 -18 -14Q-14 -28 0 -22Q14 -30 20 -14Q34 -8 24 8Q14 20 0 14Q-14 20 -24 8Z','#4a9a3a');P('M-17 5Q-22 -6 -11 -10Q-8 -19 1 -15Q12 -20 15 -9Q24 -4 17 5Q8 12 0 8Q-10 12 -17 5Z','#86c052');L('M-12 2Q0 -2 12 -4M0 10V-10','#c9e68f',2.4);Z()
for i in range(15):
    a=3.5+i*.42
    if 3.4<a<9.4:lett(476+238*math.cos(a),650+84*math.sin(a),i*37%60-30)
for x,y in((262,640),(300,598),(368,570),(452,556),(540,560),(616,582),(676,620),(690,664)):orange(x,y,25)
# square cuts with crackling skin and pale meat, as in the photo
def piece(x,y,w,h,r=0,seed=1,c=('#a8421c','#c95a26','#e88a4a','#7a2a10')):
    """square cut of roast suckling pig: glossy crackling on top, pale meat at the cut side"""
    q=random.Random(seed);G(x,y,1,1,r);j=lambda k=4:q.uniform(-k,k)
    P(f'M{-w+4} {h*.55}L{w-2} {h*.5}L{w+3} {h*.95}Q{w*.3} {h*1.2} {-w*.4} {h*1.08}L{-w} {h}Z','#000','opacity=".22"')
    P(f'M{-w} {h*.3}L{w} {h*.28}L{w-1} {h*.86+j(2)}Q{w*.6} {h*.98} {w*.3} {h*.88}T{-w*.3} {h*.94}T{-w+2} {h*.84}Z','#f3dcc2');L(f'M{-w*.8} {h*.66}q{w*.2} 5 {w*.4} 0t{w*.4} 2t{w*.5} -3','#dcae8c',3);L(f'M{-w*.7} {h*.8}q{w*.3} 4 {w*.6} 0t{w*.6} 0','#e6c3a5',2.4)
    d=f'M{-w+j()} {-h+6+j()}Q{-w*.5} {-h-4+j()} 0 {-h+j(3)}T{w-3+j()} {-h+5+j()}Q{w+5+j(2)} {-h*.3} {w+j(2)} {h*.42}Q{w*.4} {h*.6+j(3)} 0 {h*.48}T{-w} {h*.46}Q{-w-5+j(2)} {-h*.2} {-w+j()} {-h+6}Z'
    P(d,c[0]);P(f'M{-w*.86} {-h*.76}Q0 {-h*1.02} {w*.86} {-h*.72}Q{w*.98} {-h*.2} {w*.84} {h*.2}Q0 {h*.36} {-w*.84} {h*.2}Q{-w*.98} {-h*.3} {-w*.86} {-h*.76}Z',c[1]);P(f'M{-w*.7} {-h*.6}Q{-w*.1} {-h*.86} {w*.5} {-h*.62}Q0 {-h*.5} {-w*.5} {-h*.12}Q{-w*.78} {-h*.2} {-w*.7} {-h*.6}Z',c[2]);L(f'M{-w*.56} {-h*.5}Q{-w*.2} {-h*.7} {w*.16} {-h*.62}','#ffd9ae',4,'opacity=".9"')
    [E(q.uniform(-w*.7,w*.75),q.uniform(-h*.3,h*.26),q.uniform(2,4.5),q.uniform(1.4,2.6),c[3],'opacity=".7"') for _ in range(7)];Z()
for i,(x,y,w,h,r) in enumerate(((372,612,44,27,-3),(468,604,45,27,3),(562,612,43,27,-2),(330,664,42,28,4),(424,662,45,29,-3),(520,662,46,29,3),(612,664,41,28,-4),(378,714,44,28,2),(474,718,46,29,-2),(570,712,43,28,4))):piece(x,y,w,h,r,i+3)
# chips, sauce, salad, knife and fork
plate(180,800,120,'#fff','#2c5fb8')
def crisp(x,y,r,k=.8,seed=1,rot=0):
    """thin round potato crisp"""
    q=random.Random(seed);G(x,y,1,1,rot);n=16;pts=[(r*q.uniform(.95,1.04)*math.cos(i*6.283/n),r*k*q.uniform(.95,1.04)*math.sin(i*6.283/n)) for i in range(n)];d='M'+' '.join(f'{(pts[i][0]+pts[i-1][0])/2:.1f} {(pts[i][1]+pts[i-1][1])/2:.1f}Q{pts[i][0]:.1f} {pts[i][1]:.1f}' for i in range(n))+f' {(pts[0][0]+pts[-1][0])/2:.1f} {(pts[0][1]+pts[-1][1])/2:.1f}Z'
    A('<g transform="translate(2 5)" opacity=".28">');P(d,'#6b430c');Z();P(d,'#d4922a');A('<g transform="scale(.94 .93)">');P(d,pick(('#f6cc58','#f4c54a','#f9d76e')));Z();A('<g transform="scale(.8 .78)">');P(d,'none','stroke="#e3ab3a" stroke-width="2.4" opacity=".8"');Z()
    L(f'M{-r*.66:.1f} {-r*k*.2:.1f}Q{-r*.5:.1f} {-r*k*.66:.1f} {r*.1:.1f} {-r*k*.68:.1f}','#fff3c0',4.500);[L(f'M{q.uniform(-r*.45,r*.3):.1f} {q.uniform(-r*k*.35,r*k*.45):.1f}q{q.uniform(6,14):.1f} {q.uniform(-7,7):.1f} {q.uniform(14,22):.1f} {q.uniform(-3,3):.1f}','#dfa334',2.600,'opacity=".8"') for _ in range(4)];Z()
for i,(x,y,r) in enumerate(((108,772,33),(150,752,34),(196,748,35),(242,762,33),(126,796,33),(172,780,35),(218,786,34),(256,796,29),(150,812,31),(200,812,32))):crisp(x,y,r,.72,i,rnd(-24,24))
E(452,842,70,26,'#7d4a30');E(452,834,70,26,'#b5683f');E(452,832,58,19,'#7a3b16');E(440,829,26,7,'#a85a22');
for _ in range(10):C(rnd(410,496),rnd(824,840),2.2,'#2f2018')
plate(720,806,122,'#fff','#2c5fb8')
for _ in range(16):a=rnd(0,6.28);q=math.sqrt(random.random())*70;bush(720+q*math.cos(a),794+q*.34*math.sin(a),15,'#4a9a3a','#7dbb52','#b9dc7a')
for x,y in((670,784),(730,772),(776,796),(708,812)):C(x,y,14,'#d9362b');C(x-4,y-4,4,'#ff8a7a')
for x,y in((694,802),(752,808)):E(x,y,17,8,'none','stroke="#c9a0d0" stroke-width="4"')
G(858,560,1.1,1,8);R(-4,0,8,110,'#c9d2d8','rx="4"');R(-10,-60,20,62,'#dfe6ea','rx="8"');Z()
G(836,560,1.1,1,8);R(-4,0,8,110,'#c9d2d8','rx="4"');
for i in(-9,-3,3,9):R(i-1.6,-56,3.2,40,'#c9d2d8')
R(-11,-20,22,16,'#c9d2d8','rx="7"');Z()
bread(330,540,1.0);bread(760,530,.9,'#c98140',-1)
E(585,470,46,16,'#c98a4a');[C(x,456+rnd(-4,8),13,'#a5622a') for x in(556,580,604,622)]
