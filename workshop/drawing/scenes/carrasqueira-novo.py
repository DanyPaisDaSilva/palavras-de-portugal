# corrected: sheds of weathered boards with flat cane roofs instead of painted beach huts, low hills on the horizon, more uneven posts (photos/carrasqueira-outono.png)
start('dusk',96,430)
GR='lake';SK=2
sun(640,300,50,'#fff4c6','#ffe9a0');pc(160,90,.9,'#fff3ea','#f7c6c0');pc(420,60,.6,'#fff3ea','#f7c6c0');pc(740,110,.9,'#fff3ea','#f7c6c0');pc(560,190,.5,'#fff3ea','#f7c6c0');pc(80,220,.5,'#fff3ea','#f7c6c0');birds((260,180,1.2),(300,204,1),(860,220,1),(420,250,.9))
P('M0 404V350Q70 322 150 340T300 352Q360 330 430 366T560 392Q700 384 900 394V404Z','#8f8fb8');P('M0 404V382Q120 362 240 384T470 396V404Z','#7d86a8')
sea(400,900,'#f2b8a8','#4a6fa5',50,'#ffeccf');[E(640+rnd(-6,6),420+i*22,60-i*2,4,'#fff0c0','opacity=".75"') for i in range(9)]
sail(228,414,.42,'#fff3df','#7a3f2c');sail(846,424,.5,'#fff3df','#2f5f8a',-1);birds((300,322,1.2),(180,316,1),(800,340,1.1));P('M0 432Q120 416 260 430T420 436Q240 452 0 450Z','#8a9a4a');tufts(0,380,424,444,26,('#6f8a3a','#a5b05a'))
ST0='#7a6250';ST1='#a58a70'
def pole(x,y,h,w=6,l=0):L(f'M{x} {y}l{l} {-h}',ST0,w);L(f'M{x-w*.2} {y}l{l} {-h}',ST1,w*.35)
def boards(ps,w0,w1,n):
    """a wonky path of boards through the points ps"""
    seg=[(a,b) for a,b in zip(ps,ps[1:])];N=0;tot=len(seg)*n
    for (x0,y0),(x1,y1) in seg:
        for i in range(n):
            t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;w=w0+(w1-w0)*(N/tot);h=(abs(y1-y0)/n+3);N+=1
            P(f'M{x-w/2+rnd(-3,3):.0f} {y+rnd(-2,2):.0f}L{x+w/2+rnd(-3,3):.0f} {y+rnd(-2,2):.0f}V{y+h:.0f}L{x-w/2+rnd(-3,3):.0f} {y+h:.0f}Z',pick(['#b59a80','#a58a70','#c4aa90','#97795f']));L(f'M{x-w/2:.0f} {y+h:.0f}H{x+w/2:.0f}','#6b5242',2)
# far piers with poles sticking out of the water
for y,k in((470,.5),(500,.62)):
    R(420,y,480,5*k*2,'#97795f');[pole(x,y+26*k,rnd(40,90)*k,5*k,rnd(-6,6)) for x in range(424,900,int(26*k+6))]
def hut(x,y,s,c,c2,rf='#8a705c',net=0,f=1):
    """fisherman's shed of old boards on stilts, nearly flat roof of cane and boards, nothing painted"""
    G(x,y,s,f);[L(f'M{a} {40+b}L{a+d} -4',ST0,6) or L(f'M{a+1.5} {40+b}L{a+d+1.5} -4',ST1,2) for a,b,d in((-54,4,3),(-30,-2,-4),(-6,6,3),(20,0,-3),(46,5,4))];R(-66,-6,132,9,'#97795f');L('M-66 3H66','#5a4438',2)
    R(-46,-68,92,62,c);[R(-46+i*9.2,-68,2.2,62,c2) for i in range(1,10)];[R(-46+i*9.2+2.2,-68,7,62,'#000','opacity=".08"') for i in(1,4,7)]
    P('M-60 -66L-54 -80H56L62 -62L58 -58H-58Z',rf);[L(f'M{-52+i*8} -79l{-3+i*.4:.1f} 18','#5f4a3c',2) for i in range(14)];L('M-54 -80H56','#b89a7c',3)
    R(4,-52,26,46,'#6b5242');[R(4+i*6.5,-52,1.8,46,'#4f3b30') for i in(1,2,3)];C(26,-28,2,'#d9c08a');R(-34,-50,22,18,'#4a3a34');L('M-34 -41H-12M-23 -50V-32','#a58a70',2.4)
    L('M-52 -6L-60 -98',ST0,4);L('M54 -6L62 -92',ST0,4)
    if net:P('M34 -58Q44 -30 40 -8H66Q58 -34 62 -60Z','#4a9a7a','opacity=".6"');[L(f'M{38+i*6} -56Q{42+i*5} -30 {42+i*6} -9','#2f7a5a',1.6) for i in range(5)];[C(42+i*8,-10,4,'#f08a24') for i in range(4)]
    else:R(40,-22,24,16,'#2c7fd0');R(40,-22,24,4,'#6fb0e6')
    Z()
hut(560,500,.8,'#a58a70','#7a6250');hut(800,540,1.05,'#b09478','#86694f','#7d6350',1);hut(100,560,1.1,'#ab8c6c','#7f6349','#85694f',1);hut(330,520,.75,'#9a8472','#705a4b')
R(0,594,220,7,'#97795f');[pole(x,630,rnd(60,100),6,rnd(-8,8)) for x in range(6,220,30)]
[pole(x,600,rnd(70,120),6,rnd(-8,8)) for x in(680,720,760,870,896)]
rowboat(300,620,.95,'#2c7fd0','#f4b41a',1,True);rowboat(620,610,.85,'#d9362b','#fff',-1);rowboat(790,700,1.15,'#1b8a4b','#f4d03a',-1,True)
# the path of old boards in the middle, coming towards us
[pole(x,y+20,h,7+(y-560)/60,l) for x,y,h,l in((400,640,96,-5),(512,668,118,6),(376,704,130,-8),(548,730,140,5),(336,790,150,-6),(588,830,160,7),(424,560,70,3),(504,580,84,-4))]
for x,y,h in((420,650,90),(470,690,110),(380,730,120),(520,760,130),(340,810,140),(560,850,150),(430,560,60),(500,590,70)):pole(x,y+20,h,7+(y-560)/60,rnd(-8,8))
boards([(470,540),(440,620),(480,700),(440,790),(460,900)],34,170,8)
[pole(x,y,h,w,rnd(-6,6)) for x,y,h,w in((372,900,170,12),(556,900,150,12),(390,760,100,9),(530,740,96,9))]
L('M378 740Q440 780 384 660','#e8d8b0',3);L('M372 740Q300 700 252 640','#e8d8b0',3)
# fisherman mending nets, crates, cat, gulls
person(120,850,180,'#d9362b','#2f4a6a','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='cap',beard='#d8d4cc');R(20,848,240,16,'#97795f');[pole(x,900,50,10) for x in(40,130,230)];P('M96 740Q130 800 220 850H60Q70 790 96 740Z','#4a9a7a','opacity=".55"');[L(f'M{70+i*18} 846Q{90+i*8} 790 {98+i*4} 744','#2f7a5a',2) for i in range(8)];[C(74+i*28,846,6,'#f08a24') for i in range(6)]
R(200,812,52,36,'#2c7fd0');fish(226,808,.6);cat(300,884,.01);stand(560,742,.9);stand(384,650,.6,-1);cat(470,860,.9,'#e08a3a','#b9682a')
rowboat(720,850,1.4,'#f4b41a','#2c7fd0',-1);gull(690,756,.9);[E(x,y,40,5,'#ffeccf','opacity=".5"') for x,y in((620,890),(280,700),(840,780))]
