start('dusk',96,430)
GR='lake';SK=2
sun(640,300,50,'#fff4c6','#ffe9a0');pc(160,90,.9,'#fff3ea','#f7c6c0');pc(420,60,.6,'#fff3ea','#f7c6c0');pc(740,110,.9,'#fff3ea','#f7c6c0');pc(560,190,.5,'#fff3ea','#f7c6c0');pc(80,220,.5,'#fff3ea','#f7c6c0');birds((260,180,1.2),(300,204,1),(860,220,1),(420,250,.9))
ridge(392,8,'#8f8fb8',4);[pine(x,404,rnd(.3,.45)) for x in range(20,360,34)]
sea(400,900,'#f2b8a8','#4a6fa5',50,'#ffeccf');[E(640+rnd(-6,6),420+i*22,60-i*2,4,'#fff0c0','opacity=".75"') for i in range(9)]
P('M0 432Q120 416 260 430T420 436Q240 452 0 450Z','#8a9a4a');tufts(0,380,424,444,26,('#6f8a3a','#a5b05a'))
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
def hut(x,y,s,c,c2,rf='#7a5a4a',door='#d9362b'):
    G(x,y,s);[L(f'M{a} 34V-4',ST0,6) for a in(-48,-18,14,46)];R(-58,-6,116,9,'#97795f');R(-48,-74,96,68,c);[R(-48+i*12,-74,2,68,c2) for i in range(1,8)];P('M-58 -72L-40 -100H46L58 -72Z',rf);[L(f'M{-46+i*14} -73l5 -26','#000',2,'opacity=".2"') for i in range(8)];R(6,-56,26,50,door);R(-36,-54,24,22,'#8fd3e6');R(-36,-54,24,22,'none','stroke="#fff" stroke-width="3"');C(-24,-18,9,'none','stroke="#fff" stroke-width="5"');C(-24,-18,9,'none','stroke="#d9362b" stroke-width="5" stroke-dasharray="8 6"');Z()
hut(560,500,.8,'#2c7fa5','#1f5f80');hut(800,540,1.05,'#e2618a','#b53a66','#8a4a3a','#fff');hut(100,560,1.1,'#d9a45a','#a5733a','#6b4a3a','#2c7fd0');hut(330,520,.75,'#6fae8a','#4a8a66','#8a4a3a','#f4b41a')
R(0,594,220,7,'#97795f');[pole(x,630,rnd(60,100),6,rnd(-8,8)) for x in range(6,220,30)]
[pole(x,600,rnd(70,120),6,rnd(-8,8)) for x in(680,720,760,870,896)]
rowboat(300,620,.95,'#2c7fd0','#f4b41a',1,True);rowboat(620,610,.85,'#d9362b','#fff',-1);rowboat(790,700,1.15,'#1b8a4b','#f4d03a',-1,True)
# the path of old boards in the middle, coming towards us
for x,y,h in((420,650,90),(470,690,110),(380,730,120),(520,760,130),(340,810,140),(560,850,150),(430,560,60),(500,590,70)):pole(x,y+20,h,7+(y-560)/60,rnd(-8,8))
boards([(470,540),(440,620),(480,700),(440,790),(460,900)],34,170,8)
[pole(x,y,h,w,rnd(-6,6)) for x,y,h,w in((372,900,170,12),(556,900,150,12),(390,760,100,9),(530,740,96,9))]
L('M378 740Q440 780 384 660','#e8d8b0',3);L('M372 740Q300 700 252 640','#e8d8b0',3)
# fisherman mending nets, crates, cat, gulls
person(120,850,180,'#d9362b','#2f4a6a','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='cap',beard='#d8d4cc');R(20,848,240,16,'#97795f');[pole(x,900,50,10) for x in(40,130,230)];P('M96 740Q130 800 220 850H60Q70 790 96 740Z','#4a9a7a','opacity=".55"');[L(f'M{70+i*18} 846Q{90+i*8} 790 {98+i*4} 744','#2f7a5a',2) for i in range(8)];[C(74+i*28,846,6,'#f08a24') for i in range(6)]
R(200,812,52,36,'#2c7fd0');fish(226,808,.6);cat(300,884,.01);stand(560,742,.9);stand(384,650,.6,-1);cat(470,860,.9,'#e08a3a','#b9682a')
rowboat(720,850,1.4,'#f4b41a','#2c7fd0',-1);gull(640,740,1);[E(x,y,40,5,'#ffeccf','opacity=".5"') for x,y in((620,890),(280,700),(840,780))]
