start('blue',182,400)
GR='lake';SK=2
sun(130,100,42);skyfill(0,150,skip=(0,),seed=8);birds((330,190,1.2),(370,214,1),(820,190,1));pc(200,260,.5)
ridge(330,16,'#8fb0a8',3);P('M0 400V360Q200 330 420 350T900 300V400Z','#7fa56a')
town(lambda x:366-max(0,x-420)*.16,230,910,370,410,18,wall=['#fffdf6','#f7ead0','#fff','#f2d5c0'],roof='#c9502f',w0=30,w1=44,h0=24,h1=36)
# palace of the Tavoras on top (town hall): long, grey stone frames, three curly gables
S=('#b5a78f','#8c7f68','#d5cab4');G(680,318,1);R(-110,-96,220,100,'#fffdf6');[R(x-6,-96,12,100,S[0]) for x in(-110,-40,40,110)];R(-118,-102,236,9,S[2]);[(R(x-11,-82,22,32,S[0]),R(x-8,-79,16,26,'#41608a'),R(x-11,-38,22,32,S[0]),R(x-8,-35,16,26,'#41608a')) for x in(-88,-62,-18,18,62,88)];R(-13,-40,26,44,'#6b3f28')
for x,k in((-75,.8),(0,1.1),(75,.8)):P(f'M{x-36*k} -102Q{x-30*k} -124 {x-16*k} -126Q{x-12*k} -146 {x} -150Q{x+12*k} -146 {x+16*k} -126Q{x+30*k} -124 {x+36*k} -102Z',S[0]);C(x,-120,8*k,'#fffdf6');L(f'M{x} -148v-16',S[1],4)
Z();R(824,196,34,110,S[0]);R(824,196,12,110,S[1]);round_arch(834,206,15,28,'#4a4038');P('M818 198L841 174L864 198Z','#c9502f')
# green banks with willows and poplars
R(0,396,900,30,'#8fbf5a');[cyp(x,404,h,'#4a7f3a','#7fae4a') for x,h in((40,110),(74,130),(108,100),(150,120),(190,90))]
sea(420,900,'#8fd3ea','#2f7fb0',50)
# long bridge with 20 arches that get smaller, green lamp posts (from photos)
BY=lambda x:404+x*.035
P(f'M0 {BY(0)+150:.0f}V{BY(0):.0f}L900 {BY(900)-46:.0f}V{BY(900)+40:.0f}Z',S[0]);pbricks([(0,BY(0)+140),(0,BY(0)),(900,BY(900)-46),(900,BY(900)+36)],S,120,.6)
T=lambda x:BY(x)-46*x/900
L('M0 %.0fL900 %.0f'%(T(0)-4,T(900)-4),S[2],9);L('M0 %.0fL900 %.0f'%(T(0)+8,T(900)+8),S[1],4)
x=10
while x<890:
    w=112*(1-x/900*.52);y=T(x)+22;b=BY(x)+150-110*x/900;P(f'M{x} {b:.0f}V{y+w/2:.0f}Q{x+w*.08:.0f} {y+w*.08:.0f} {x+w/2:.0f} {y:.0f}Q{x+w*.92:.0f} {y+w*.08:.0f} {x+w:.0f} {y+w/2:.0f}V{b:.0f}Z','#a5dcee');P(f'M{x} {b:.0f}V{y+w/2:.0f}Q{x+w*.08:.0f} {y+w*.08:.0f} {x+w/2:.0f} {y:.0f}Q{x+w*.2:.0f} {y+w*.2:.0f} {x+w*.17:.0f} {y+w*.6:.0f}V{b:.0f}Z',S[1]);g=w*.26;P(f'M{x+w-2:.0f} {b+8:.0f}V{y+w*.5:.0f}L{x+w+g/2:.0f} {y+w*.36:.0f}L{x+w+g+2:.0f} {y+w*.5:.0f}V{b+8:.0f}Z',S[2]);x+=w+g
L('M0 %.0fL900 %.0f'%(T(0)-32,T(900)-28),'#2f6a4a',3);[L(f'M{x} {T(x)-6:.0f}v-26','#2f6a4a',2.4) for x in range(8,900,22)]
for x in(70,260,430,590,740):s=.75-x/2400;G(x,T(x)-6,s);R(-3,-110,6,110,'#1f5a3a');R(-9,-8,18,8,'#1f5a3a');P('M-11 -112L-15 -142H15L11 -112Z','#ffe9a0');P('M-17 -142L0 -160L17 -142Z','#1f5a3a');Z()
[person(x,T(x)-6,66-x*.02,c,'#5a4a40',hat=h,arms=[(UP,None)] if k%2 else None) for k,(x,c,h) in enumerate(((150,'#d9362b','straw'),(190,'#f4b41a',None),(340,'#2c7fd0','cap'),(520,'#e2618a','straw'),(660,'#1b8a4b','cap')))]
# river: canoes, ducks, fountain jet, swans
G(640,610,1);[L(f'M0 0Q{a} -130 {a*2} -20','#fff',5,'opacity=".85"') for a in(-44,-28,-14,14,28,44)];L('M0 0V-130','#fff',7,'opacity=".9"');E(0,4,104,11,'#e4f7fb');Z()
def kay(x,y,s,c,t,f=1):P(f'M{x-80*s} {y-4}Q{x} {y+20*s} {x+80*s} {y-4}Q{x} {y-14*s} {x-80*s} {y-4}Z',c);bust(x,y-2*s,100*s,t,skin=SKIN[1],hat='cap');L(f'M{x-60*s} {y-38*s}L{x+58*s} {y-6*s}','#5a4a40',4*s);E(x-60*s,y-38*s,12*s,6*s,'#f4b41a');E(x+60*s,y-6*s,12*s,6*s,'#f4b41a')
kay(160,606,.95,'#d9281c','#2c7fd0');kay(430,594,.8,'#f4b41a','#1b8a4b');duck(780,660,1.1);duck(850,680,1.1,-1);duck(100,640,1);rowboat(830,560,.6,'#1b6a45','#f4d03a',-1)
# the market on the bank: alheiras, bread, olive oil, chestnuts, cherries; a customer paying
GP('M0 900V740Q220 700 450 730T900 716V900Z','#a5cf5a','#5f943a');P('M0 740Q220 700 450 730T900 716','none','stroke="#e8d59c" stroke-width="9"')
R(250,800,430,70,'#fffaf0');[P(f'M{250+i*43} 800h21.5v70h-21.5Z','#d9281c') for i in range(10)];R(240,790,450,14,'#a5673a');[R(x,640,9,156,'#8d5a36') for x in(256,664)]
[P(f'M{240+i*50} 610H{290+i*50}L{296+i*48} 664Q{270+i*49} 684 {244+i*48} 664Z',('#1b8a4b','#fffaf0')[i%2]) for i in range(9)]
L('M262 700H668','#5a4a40',3);[P(f'M{284+i*42} 700q-16 24 0 40q16 -16 0 -40M{284+i*42} 700','none','stroke="#c9742c" stroke-width="13" stroke-linecap="round"') for i in range(9)];[L(f'M{276+i*42} 716q-2 8 2 14','#e8a562',3) for i in range(9)]
bust(460,792,170,'#2c7fd0',hat='straw',skin=SKIN[1],hair='#b9b4ad',arms=[(UPR,None),(HOLD,None)],apron='#fff')
bread(310,790,.62);bread(370,790,.62);G(560,790,.8);P('M-14 0V-54L-5 -66V-84H5V-66L14 -54V0Z','#b5b83a');R(-12,-40,24,24,'#fff6df');Z();G(600,790,.8);P('M-14 0V-54L-5 -66V-84H5V-66L14 -54V0Z','#c9a83a');R(-12,-40,24,24,'#fff6df');Z();[C(626+i*9,784-(i%2)*8,6,'#a5231c') for i in range(5)]
person(150,880,170,'#e2618a','#5a4a40','#b9b4ad',SKIN[0],skirt=True,arms=[(FW,None),(HIP,None)],bun=True);G(110,862,1);P('M-26 -30H26L20 8H-20Z','#c98a4a');L('M-22 -30Q0 -56 22 -30','#8d5a36',4);[C(-14+i*9,-32,6,c) for i,c in enumerate(('#d9281c','#f4b41a','#8fbf4a','#d9281c'))];Z();person(770,880,166,'#f4b41a','#5a4a40','#4a3426',SKIN[1],arms=[(FWL,None),(HIP,None)],hat='cap');person(840,884,116,'#1b8a4b','#d9362b','#8a5a2c',SKIN[2],skirt=True,arms=[(UP,None)]);dog(50,890,.8);cat(700,890,.8)
