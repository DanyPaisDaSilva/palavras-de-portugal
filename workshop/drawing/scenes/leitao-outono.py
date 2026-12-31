# the dish after the photo: square cuts with crackling skin, round potato crisps heaped at the top, half slices of orange at both sides, serving fork and spoon; sparkling wine of the region; table under a vine pergola in October
skyf('fallgold',300,300);GR='table';SK=2;GREEN=.0
lowsun(640,150,30);fc(470,96,.5)
def piece(x,y,w,h,r=0,seed=1,c=('#a8421c','#c95a26','#e88a4a','#7a2a10')):
    """square cut of roast suckling pig: glossy crackling on top, pale meat at the cut side"""
    q=random.Random(seed);G(x,y,1,1,r);j=lambda k=4:q.uniform(-k,k)
    P(f'M{-w+4} {h*.55}L{w-2} {h*.5}L{w+3} {h*.95}Q{w*.3} {h*1.2} {-w*.4} {h*1.08}L{-w} {h}Z','#000','opacity=".22"')
    P(f'M{-w} {h*.3}L{w} {h*.28}L{w-1} {h*.86+j(2)}Q{w*.6} {h*.98} {w*.3} {h*.88}T{-w*.3} {h*.94}T{-w+2} {h*.84}Z','#f3dcc2');L(f'M{-w*.8} {h*.66}q{w*.2} 5 {w*.4} 0t{w*.4} 2t{w*.5} -3','#dcae8c',3);L(f'M{-w*.7} {h*.8}q{w*.3} 4 {w*.6} 0t{w*.6} 0','#e6c3a5',2.4)
    d=f'M{-w+j()} {-h+6+j()}Q{-w*.5} {-h-4+j()} 0 {-h+j(3)}T{w-3+j()} {-h+5+j()}Q{w+5+j(2)} {-h*.3} {w+j(2)} {h*.42}Q{w*.4} {h*.6+j(3)} 0 {h*.48}T{-w} {h*.46}Q{-w-5+j(2)} {-h*.2} {-w+j()} {-h+6}Z'
    P(d,c[0]);P(f'M{-w*.86} {-h*.76}Q0 {-h*1.02} {w*.86} {-h*.72}Q{w*.98} {-h*.2} {w*.84} {h*.2}Q0 {h*.36} {-w*.84} {h*.2}Q{-w*.98} {-h*.3} {-w*.86} {-h*.76}Z',c[1]);P(f'M{-w*.7} {-h*.6}Q{-w*.1} {-h*.86} {w*.5} {-h*.62}Q0 {-h*.5} {-w*.5} {-h*.12}Q{-w*.78} {-h*.2} {-w*.7} {-h*.6}Z',c[2]);L(f'M{-w*.56} {-h*.5}Q{-w*.2} {-h*.7} {w*.16} {-h*.62}','#ffd9ae',4,'opacity=".9"')
    [E(q.uniform(-w*.7,w*.75),q.uniform(-h*.3,h*.26),q.uniform(2,4.5),q.uniform(1.4,2.6),c[3],'opacity=".7"') for _ in range(7)];Z()
def crisp(x,y,r,k=.8,seed=1,rot=0):
    """thin round potato crisp"""
    q=random.Random(seed);G(x,y,1,1,rot);n=16;pts=[(r*q.uniform(.95,1.04)*math.cos(i*6.283/n),r*k*q.uniform(.95,1.04)*math.sin(i*6.283/n)) for i in range(n)];d='M'+' '.join(f'{(pts[i][0]+pts[i-1][0])/2:.1f} {(pts[i][1]+pts[i-1][1])/2:.1f}Q{pts[i][0]:.1f} {pts[i][1]:.1f}' for i in range(n))+f' {(pts[0][0]+pts[-1][0])/2:.1f} {(pts[0][1]+pts[-1][1])/2:.1f}Z'
    A('<g transform="translate(2 5)" opacity=".28">');P(d,'#6b430c');Z();P(d,'#d4922a');A('<g transform="scale(.94 .93)">');P(d,pick(('#f6cc58','#f4c54a','#f9d76e')));Z();A('<g transform="scale(.8 .78)">');P(d,'none','stroke="#e3ab3a" stroke-width="2.4" opacity=".8"');Z()
    L(f'M{-r*.66:.1f} {-r*k*.2:.1f}Q{-r*.5:.1f} {-r*k*.66:.1f} {r*.1:.1f} {-r*k*.68:.1f}','#fff3c0',4.500);[L(f'M{q.uniform(-r*.45,r*.3):.1f} {q.uniform(-r*k*.35,r*k*.45):.1f}q{q.uniform(6,14):.1f} {q.uniform(-7,7):.1f} {q.uniform(14,22):.1f} {q.uniform(-3,3):.1f}','#dfa334',2.600,'opacity=".8"') for _ in range(4)];Z()
def halfor(x,y,r,rot=0):
    """half slice of orange"""
    G(x,y,1,1,rot);P(f'M{-r} 4A{r} {r} 0 0 0 {r} 4Z','#000','opacity=".2"');P(f'M{-r} 0A{r} {r} 0 0 0 {r} 0Z','#f08a1c');P(f'M{-r*.88} 0A{r*.88} {r*.88} 0 0 0 {r*.88} 0Z','#ffe3a8')
    for i in range(5):a,b=math.pi*(i+.07)/5,math.pi*(i+.93)/5;P(f'M{r*.07*math.cos((a+b)/2):.1f} {r*.07*math.sin((a+b)/2)+1:.1f}L{r*.8*math.cos(a):.1f} {r*.8*math.sin(a)+1:.1f}A{r*.8} {r*.8} 0 0 1 {r*.8*math.cos(b):.1f} {r*.8*math.sin(b)+1:.1f}Z','#f9a23a');L(f'M{r*.3*math.cos((a+b)/2):.1f} {r*.3*math.sin((a+b)/2):.1f}L{r*.62*math.cos((a+b)/2):.1f} {r*.62*math.sin((a+b)/2):.1f}','#ffc56a',2.4)
    Z()
# ---- hills with vines and the white house of the winery
ridge(212,16,'#c9a86a',3);ridge(236,10,'#a9984f',5);woods(214,46,9,17,9)
R(700,176,150,66,'#fbf6ea');R(700,176,20,66,'#d8cfc6');P('M688 178L712 146H838L862 178Z','#d5623f');[L(f'M{714+i*13} 147l{-10+i*1.900:.0f} 30','#a8472a',1.800,'opacity=".6"') for i in range(10)];[(R(x-2,194,20,26,'#c9b48f'),R(x,196,16,22,'#56687f')) for x in(732,800)];round_arch(762,198,24,44,'#7a3b2c');R(812,128,16,30,'#fbf6ea');R(809,124,22,6,'#c9b48f');smoke(820,122,90,18,.55)
for i,(y0,y1,h) in enumerate(((250,252,20),(276,280,26),(308,314,34),(346,356,44))):vrow(-20,y0,920,y1,h,h,17-i*2)
# ---- pergola: beams, posts, leaves and grapes hanging down
R(0,0,900,30,'#7a5236');R(0,0,900,8,'#a5744c');R(0,30,900,7,'#523420')
for x in(56,846):R(x-17,0,34,430,'#8a6040');R(x-17,0,11,430,'#5f3f28');R(x+9,0,4,430,'#b58560')
for x in(150,290,430,570,710):R(x-9,0,18,50,'#8a6040');R(x-9,0,6,50,'#5f3f28')
random.seed(8);VC=('#c9452f','#d9762f','#e8b23a','#b5452f','#f0c14b','#a53a2a','#a9b03f')
L('M0 60Q120 30 240 56T470 50T700 58T900 44','#6d4c38',7)
def vl(x,y,s,r=0,c=None):
    c=c or pick(VC);k=len(o);G(x,y,s,1,r);P('M0 24Q-8 14 -20 16Q-18 6 -28 -2Q-18 -6 -18 -18Q-8 -14 0 -26Q8 -14 18 -18Q18 -6 28 -2Q18 6 20 16Q8 14 0 24Z',c);L('M0 -20V28M0 8L-17 -8M0 8L17 -8M0 12L-14 12M0 12L14 12','#6b2f1a',1.700,'opacity=".5"');Z();KEEP.append((k,len(o)))
for i in range(74):x=rnd(-10,910);vl(x,30+rnd(-10,34)+22*abs(math.sin(x*.012)),rnd(.85,1.35),rnd(-50,50))
for x,y,s in((206,142,1.050),(372,120,.9),(742,128,.95),(520,112,.8)):grapes(x,y,s)
[vl(x,y,1,r) for x,y,r in((110,110,20),(300,104,-15),(610,112,10),(806,120,-20),(18,130,10),(884,128,-10))]
# barrels by the vines
def barrel(x,y,s):
    k=len(o);G(x,y,s);P('M-34 0Q-48 -44 -34 -90H34Q48 -44 34 0Z','#a5703f');P('M-34 0Q-48 -44 -34 -90H-18Q-28 -44 -18 0Z','#6d4528');[L(f'M{a} -89Q{a*1.35:.0f} -44 {a} -1','#7a5030',2.200) for a in(-16,0,16)];[L(f'M{-w} {y_}H{w}','#4a4f58',6) for y_,w in((-80,36),(-64,40),(-24,40),(-9,36))];E(0,-90,34,7,'#c99a62');E(0,-90,26,4.600,'#8d5f38');Z();KEEP.append((k,len(o)))
barrel(664,430,1.150);barrel(746,430,1.050);basket(748,338,.72,'grapes',False);barrel(120,430,1.050);barrel(200,430,.95);pumpkin(200,346,.7)
# ---- two people at the table raise their glasses
def flute(x,y,s,r=0):
    G(x,y,s,1,r);E(0,0,15,3.600,'#dbe9ee');R(-1.500,-32,3,32,'#dbe9ee');P('M-9 -96Q-14 -50 0 -32Q14 -50 9 -96Z','#eef6f8','opacity=".85"');P('M-9.500 -84Q-13 -50 0 -33Q13 -50 9.500 -84Z','#f3cf62');E(0,-84,9.500,2.600,'#fff3c0');[C(a,b,1.500,'#fffbe0') for a,b in((-2,-50),(3,-60),(-3,-70),(2,-76),(0,-42))];L('M-6 -90V-60','#fff',2,'opacity=".7"');Z()
person(330,600,300,'#8a3f5f','#4a3a52','#c9c4bc',neck='#f0c14b',bun=True,arms=[('M18 -110Q38 -104 44 -128',None),(DN,None)])
person(560,604,306,'#3f6a58','#3a3f4a','#8a8580',neck='#c9452f',hat='flat',beard='#e0dcd2',arms=[('M-18 -110Q-36 -104 -44 -128',None),(DNR,None)])
flute(420,352,.95,8);flute(470,352,.95,-8)
# ---- table with a beige woven cloth
R(0,424,900,476,'#cbb48e');k=len(o);[L(f'M0 {y}H900','#b39a72',2.200,'opacity=".55"') for y in range(430,900,9)];[L(f'M{x} 424V900','#e0cda8',2.200,'opacity=".6"') for x in range(4,900,9)];R(0,424,900,10,'#e8d9b8');R(0,424,900,3,'#fff6df')
[R(0,y,900,7,c,'opacity=".8"') for y,c in((444,'#a5452f'),(456,'#d9a53a'),(880,'#a5452f'))]
basket(690,494,.8,'chestnuts')
# the oval dish
E(458,668,340,206,'#000','opacity=".22"');E(450,654,340,206,'#fff');E(450,654,326,195,'#e3e8ea');E(450,650,318,188,'#fff');E(450,652,268,152,'#eef1f1');E(450,650,262,147,'#fff')
random.seed(77)
for i,(x,y,r) in enumerate(((236,536,50),(312,500,52),(394,482,52),(480,478,54),(566,494,52),(644,532,48),(276,556,50),(352,534,54),(436,520,56),(522,528,54),(604,552,48),(318,584,44),(398,570,48),(484,572,50),(560,586,42))):crisp(x,y,r,.8,i,rnd(-24,24))
halfor(196,640,66,74);halfor(704,640,66,-74);halfor(210,742,50,40)
for i,(x,y,w,h,r) in enumerate(((330,634,52,34,-4),(446,622,54,34,3),(562,630,50,34,-3),(288,704,50,36,5),(398,696,54,36,-3),(514,694,54,37,4),(622,700,46,34,-5),(350,772,54,36,3),(466,768,56,37,-2),(576,766,48,35,5))):piece(x,y,w,h,r,i+3)
# serving fork and spoon across the dish
G(640,640,1.150,1,-34);P('M-5 0L-8 150Q0 158 8 150L5 0Z','#a9b4bb');P('M-5 0L-8 150Q-4 154 -2 154L-1 0Z','#dfe6ea');P('M-20 -52Q-20 0 0 4Q20 0 20 -52Q16 -84 0 -86Q-16 -84 -20 -52Z','#c3cdd3');P('M-13 -50Q-13 -10 0 -6Q13 -10 13 -50Q10 -74 0 -76Q-10 -74 -13 -50Z','#8d9aa3');P('M-10 -56Q-8 -72 0 -73Q-4 -50 -4 -20Q-11 -30 -10 -56Z','#e6edf0');Z()
G(716,690,1.100,1,-48);P('M-4 0L-7 140Q0 147 7 140L4 0Z','#a9b4bb');P('M-4 0L-7 140Q-3 144 -1 144L0 0Z','#dfe6ea');P('M-20 -84V-26Q-18 0 0 2Q18 0 20 -26V-84H14V-34H8V-84H3V-34H-3V-84H-8V-34H-14V-84Z','#c3cdd3');L('M-17 -80V-28Q-15 -8 -4 -4','#eef3f5',3);Z()
# ---- sparkling wine, glasses, salad with orange, bread, sauce
G(92,588,1.080);E(8,0,42,10,'#000','opacity=".25"');P('M-34 -4V-122Q-34 -160 -14 -186V-240H14V-186Q34 -160 34 -122V-4Q0 6 -34 -4Z','#2f4f33');P('M-34 -4V-122Q-34 -160 -14 -186V-240H-5V-184Q-20 -156 -20 -120V0Z','#5f8a5f','opacity=".7"');P('M-15 -176L-14 -240Q0 -254 14 -240L15 -176Q0 -168 -15 -176Z','#d9a62c');P('M-15 -176L-14 -240Q-10 -246 -5 -248L-6 -172Z','#f7d56a');R(-15,-216,30,5,'#a5781a');P('M-34 -112H34V-40H-34Z','#fff6df');R(-34,-108,68,4,'#d9a62c');R(-34,-48,68,4,'#d9a62c');grapes(2,-54,.62);Z()
flute(168,604,1.350);flute(216,474,.0001)
G(792,546,1);E(6,24,104,22,'#000','opacity=".22"');P('M-98 -26Q-88 34 -40 34H40Q88 34 98 -26Z','#fffaf0');P('M-98 -26Q-88 34 -40 34H-14Q-60 20 -68 -26Z','#000','opacity=".08"');L('M-92 -2Q0 22 92 -2','#2c5fb8',5);E(0,-26,98,24,'#e3e8ea');Z()
random.seed(9)
with evergreen():
    for i in range(20):a=rnd(0,6.283);q=math.sqrt(random.random());x,y=792+76*q*math.cos(a),508+20*q*math.sin(a)-rnd(0,16);P(f'M{x-22:.0f} {y+8:.0f}Q{x-28:.0f} {y-12:.0f} {x-10:.0f} {y-14:.0f}Q{x-2:.0f} {y-26:.0f} {x+10:.0f} {y-15:.0f}Q{x+28:.0f} {y-12:.0f} {x+22:.0f} {y+8:.0f}Q{x:.0f} {y+18:.0f} {x-22:.0f} {y+8:.0f}Z',pick(('#5fa03f','#86c052','#4a8f3a','#a8d468')));L(f'M{x:.0f} {y+8:.0f}Q{x-2:.0f} {y-4:.0f} {x+3:.0f} {y-14:.0f}','#dff0b0',2.200)
[orange(x,y,18) for x,y in((744,494),(800,480),(844,502))];[E(x,y,15,6,'none','stroke="#f3e6f0" stroke-width="4"') for x,y in((774,510),(822,518))]
bread(100,800,1.350,'#c98140');G(214,858,1);E(4,8,62,14,'#000','opacity=".2"');P('M-54 4Q-56 -26 0 -30Q56 -26 54 4Q0 18 -54 4Z','#e8bf7a');P('M-54 4Q0 18 54 4L50 -4Q0 10 -50 -4Z','#a5622a');Z();[C(x,y,3,'#c98a4a') for x,y in((190,844),(214,838),(236,846),(204,854),(228,856))]
G(838,772,.92);E(5,12,66,18,'#000','opacity=".2"');P('M-62 -14Q-56 24 0 24Q56 24 62 -14Z','#b5683f');E(0,-14,62,18,'#8f4a26');E(0,-14,52,13,'#c98a2f');E(-10,-17,24,5,'#e8b45a');Z();[C(rnd(806,868),rnd(750,764),2.600,'#3a2418') for _ in range(12)]
burr(716,858,1.200);nut(762,872,1.400,10);nut(794,856,1.300,-20);vl(840,850,1.200,30,'#d9762f');vl(30,680,1.300,-20,'#c9452f');vl(330,874,1.050,60,'#e8b23a');vl(870,640,1.100,-30,'#e8b23a');nut(40,872,1.300,20);vl(262,846,.0001)
