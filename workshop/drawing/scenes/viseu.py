start('blue',201,560)
GR='floor';SK=2
sun(120,100,42);skyfill(0,150,skip=(0,),seed=5);birds((640,190,1.1),(680,214,.9),(210,200,1));pc(780,220,.55)
S=('#bcae98','#8f8069','#dacdb6');D='#4a4038'
# stone palace on the left (museum), gallery with columns on the right
R(-10,350,190,270,S[0]);bricks(-6,356,182,260,70,'#a0927c');R(-10,340,196,12,S[2]);[(R(x-15,390,30,44,S[2]),R(x-10,396,20,34,'#41608a')) for x in(30,86,142)];[(R(x-13,500,26,36,S[2]),R(x-9,505,18,27,'#41608a')) for x in(30,86,142)];round_arch(66,556,40,64,'#5a3420');[P(f'M{x-6} 342V322L{x} 306L{x+6} 322V342Z',S[2]) for x in(20,166)]
R(640,470,270,150,S[0]);bricks(644,476,262,140,56,'#a0927c');R(640,390,270,80,'#fffdf6');P('M632 392L652 356H910V392Z','#c9402f');[L(f'M{640+i*17} 391L{658+i*16} 358','#9c2f22',2) for i in range(17)];[ (R(x,398,8,64,S[2]),R(x-3,394,14,7,S[2])) for x in range(646,910,36)];[R(x,404,26,58,'#7a6a55') for x in range(655,900,36)];R(636,462,280,12,S[2]);round_arch(700,540,34,80,'#5a3420')
# the cathedral: two square towers with twin bell arches and little round caps, between them a front like an altar, three storeys with statues (from photos)
def tw(x):
    R(x,210,130,410,S[0]);R(x,210,38,410,S[1]);bricks(x+44,220,80,390,50,'#a0927c');[R(x-4,y,138,8,S[2]) for y in(300,430,540)];R(x-6,202,142,10,S[2])
    for a in(x+22,x+74):round_arch(a,226,34,60,D);P(f'M{a+17} 244q11 6 11 24h-22q0 -18 11 -24Z','#c9982c')
    for a in(x+8,x+122):R(a-7,176,14,28,S[0]);P(f'M{a-9} 178Q{a-8} 160 {a} 156Q{a+8} 160 {a+9} 178Z',S[2]);C(a,152,3.4,S[2])
    P(f'M{x+34} 204V176Q{x+36} 146 {x+65} 140Q{x+94} 146 {x+96} 176V204Z',S[0]);P(f'M{x+34} 204V176Q{x+36} 146 {x+65} 140Q{x+52} 160 {x+52} 204Z',S[1]);round_arch(x+56,170,18,32,D);R(x+59,128,12,14,S[2]);cross(x+65,130,.8,'#5a4f42');round_arch(x+54,350,22,50,'#41608a');round_arch(x+56,470,18,40,D)
tw(186);tw(498)
R(314,250,186,370,S[0]);[R(x,250,12,370,S[2]) for x in(314,370,432,488)];[R(x,250,4,370,S[1]) for x in(314,370,432,488)];[R(308,y,198,10,S[2]) for y in(246,336,430)]
P('M330 248Q340 226 366 222L407 190L448 222Q474 226 484 248Z',S[0]);L('M330 248Q340 226 366 222L407 190L448 222Q474 226 484 248',S[2],7);cross(407,190,.8,'#5a4f42');[pin(x,248,20) for x in(326,488)]
def st(x,y,h):P(f'M{x-h*.3} {y}V{y-h*1.1}A{h*.3} {h*.3} 0 0 1 {x+h*.3} {y-h*1.1}V{y}Z',S[1]);P(f'M{x-h*.18} {y-2}Q{x-h*.24} {y-h*.7} {x} {y-h*.84}Q{x+h*.24} {y-h*.7} {x+h*.18} {y-2}Z','#efe6d6');C(x,y-h*.96,h*.13,'#efe6d6')
st(407,330,58);st(348,330,44);st(466,330,44);st(348,424,52);st(466,424,52);R(384,352,46,66,S[2]);R(391,359,32,52,'#41608a');L('M407 359V411M391 384H423',S[2],3)
P('M368 620V506A39 39 0 0 1 446 506V620Z',S[2]);P('M377 620V508A30 30 0 0 1 437 508V620Z','#3a3028');[L(f'M{x} 482V620','#6b5a4a',3) for x in(392,407,422)];L('M377 548H437','#6b5a4a',3);st(348,540,44);st(466,540,44);[P(f'M{332+i*14} 444h8v10h-8Z',S[1]) for i in range(12)]
# paved square with the stone cross on a column, flower pots, visitors
ground(616,'#ded2be','#b5a78e');[L(f'M0 {y}H900','#c9bca4',3) for y in(634,658,692,738,796,866)];[L(f'M{450+i*86} 618L{450+i*235} 900','#c9bca4',2.4) for i in range(-6,7)]
G(600,770,1);[(R(-60+i*13,-10-i*10,120-i*26,11,S[i%2*2]),) for i in range(4)];R(-9,-200,18,162,S[2]);R(-9,-200,6,162,S[0]);R(-17,-208,34,10,S[0]);L('M0 -208V-262M-20 -240H20',S[1],8);Z()
person(300,780,150,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='cap');person(364,788,146,'#f4b41a','#8a5ad0','#c98a4a',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw');person(430,796,104,'#1b8a4b','#2c7fd0','#4a3426',SKIN[2],arms=[(UP,None)]);person(120,790,150,'#8a5ad0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],bun=True);person(180,796,150,'#1b6a45','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(UPR,None)],hat='wide');person(690,740,120,'#e2618a','#fff','#4a3426',SKIN[0],skirt=True,arms=[(UPR,None),(HOLD,None)],hat='straw');person(780,780,150,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(FWL,None)],hat='straw')
[pot(x,896,1.5,c) for x,c in((60,('#e2418a','#ffa5cc')),(210,('#d9281c','#ff8a7a')),(360,('#8a5ad0','#c3a5ee')),(520,('#e2418a','#ffa5cc')),(690,('#d9281c','#ff8a7a')),(840,('#f4b41a','#fff')))];pigeon(500,840,1.1);pigeon(290,846,1,-1);dog(860,800,.85)
