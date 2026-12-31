start('day',124,360)
GR='sea';SK=2
sun(790,90,40);skyfill(0,150,skip=(5,),seed=3);birds((560,160,1.1),(600,186,.9),(300,120,1))
# mountain full of little houses
P('M0 420V190Q120 130 260 170T520 240T740 330L900 390V420Z','#6f9a6a');P('M0 440V260Q140 220 300 260T620 350V440Z','#4f8a4f')
random.seed(6);[cot(rnd(0,430),y,rnd(18,26),rnd(15,20),pick(['#fff','#ffe7b5','#f8d3c5'])) for y in range(240,370,10) for _ in range(5) if True and y>200+0]
[bush(rnd(0,460),rnd(260,380),rnd(8,14),'#3a7a3f','#5a9a4b','#8ab85a') for _ in range(34)]
sea(380,660,'#7fcfe6','#3f9fc4',30)
# the church of Santa Maria Maior (Socorro) behind: white tower with a grey dome
R(214,190,54,150,'#fffdf6');R(214,190,18,150,'#d9d2c4');R(206,182,70,10,'#6a6460');round_arch(232,210,20,44,'#4a4a55');P('M208 182Q212 146 241 138Q270 146 274 182Z','#5a6470');P('M208 182Q212 146 241 138Q224 156 222 182Z','#434c56');R(234,118,14,22,'#fffdf6');P('M230 120L241 100L252 120Z','#5a6470');[pin(x,184,18,7) for x in(212,270)];cross(241,102,.7);R(270,250,90,80,'#fffdf6');P('M262 252L314 220L368 252Z','#d5623f');C(314,240,7,'#fff')
# the yellow fort: stacked terraces, yellow houses with red roofs, sentry boxes, grey stone foot in the sea (from photos)
Y=('#f0b429','#c98a14','#ffd45e')
def yh(x,y,w,h,n):R(x,y-h,w,h,Y[0]);R(x,y-h,w*.18,h,Y[1]);P(f'M{x-8} {y-h+2}L{x+w*.2} {y-h-28}H{x+w*.8}L{x+w+8} {y-h+2}Z','#c9502f');[win(x+w*(i+.7)/(n+.4)-9,y-h+16,18,26,'#fff','#4a3a34','#7a2a20') for i in range(n)]
R(20,384,300,90,Y[0]);R(20,384,300,7,Y[2]);yh(60,390,150,86,3);yh(230,400,130,72,3);yh(150,350,90,60,2)
def yw(x0,y0,x1,y1,b,k=12):
    poly([(x0,b),(x0,y0),(x1,y1),(x1,b)],Y[0]);P(f'M{x0} {y0}L{x1} {y1}V{y1+7}L{x0} {y0+7}Z',Y[2]);n=int((x1-x0)/26)
    for i in range(n):a=x0+(x1-x0)*(i+.2)/n;c=y0+(y1-y0)*(i+.4)/n;P(f'M{a:.0f} {c+3:.0f}V{c-k:.0f}h{(x1-x0)/n*.6:.0f}V{c+3:.0f}Z',Y[0]);P(f'M{a:.0f} {c-k+3:.0f}V{c-k:.0f}h{(x1-x0)/n*.6:.0f}v3Z',Y[2])
def gua(x,y,s):G(x,y,s);R(-17,-50,34,52,Y[0]);R(-17,-50,11,52,Y[1]);R(-5,-38,11,18,'#4a3a34');P('M-22 -50Q-18 -76 0 -80Q18 -76 22 -50Z',Y[2]);P('M-22 -50Q-18 -76 0 -80Q-10 -68 -8 -50Z',Y[1]);C(0,-84,5,Y[1]);P('M-17 2L0 26L17 2Z',Y[1]);Z()
yw(300,370,620,380,470);yw(380,340,540,346,380);round_arch(440,398,34,56,'#4a3a34');gua(616,384,.9);gua(384,346,.8)
yw(20,450,720,462,570);P('M720 460L770 500V590L720 570Z',Y[1]);[P(f'M{x} {466+x*.016}q8 40 0 90q-14 -40 0 -90Z',Y[1],'opacity=".35"') for x in(90,210,330,500,620)];gua(716,462,1.15);gua(30,452,1)
round_arch(200,496,38,74,'#6b3f28');R(420,486,60,40,'#fff');P('M420 486h30v40h-30Z','#1b8a4b');P('M450 486h30v40h-30Z','#d9281c');C(446,506,9,'#f4d03a');L('M560 460V350','#4c3a30',4);P('M562 350q16 -7 30 1t30 0v28q-14 7 -30 0t-30 -1Z','#2c5fb8');P('M584 351h12v29h-12Z','#f4d03a')
P('M0 566H724L780 596L800 650H0Z','#8f8a80');pbricks([(0,650),(0,566),(724,566),(780,596),(800,650)],('#8f8a80','#6b665e','#b0aa9e'),90,.8)
# pebble beach, sunbathers, sea with rocks
sea(640,900,'#5fc4dc','#1f7ab0',44);P('M0 660Q200 640 420 664T560 760T300 860T0 880Z','#b0a99c');random.seed(2);[E(x,y,rnd(8,17),rnd(5,10),pick(['#8f887c','#cfc8ba','#7a746a','#dcd6ca'])) for x,y in[(rnd(0,470),rnd(664,850)) for _ in range(150)]];P('M420 664Q590 680 560 760T300 860T0 880V896Q180 886 320 872T580 764Q610 676 430 656Z','#fff')
def um(x,y,c):L(f'M{x} {y}V{y-96}','#fff',5);P(f'M{x-56} {y-80}Q{x} {y-150} {x+56} {y-80}Z',c);P(f'M{x-18} {y-80}Q{x} {y-150} {x+18} {y-80}Z','#fff')
um(80,770,'#d9362b');um(250,740,'#2c7fd0');um(400,770,'#f4b41a')
def tow(x,y,c,sk,t):G(x,y,1);P('M-66 0L46 -10L62 12L-54 22Z',c);E(-4,2,34,9,t);C(-46,2,12,sk);L('M28 2L56 4','%s'%sk,9);P('M-58 -2Q-50 -14 -36 -8Q-42 0 -58 4Z','#4a3426');Z()
tow(130,810,'#f4b41a',SKIN[1],'#d9362b');tow(330,800,'#e2618a',SKIN[0],'#2c7fd0')
person(500,700,120,'#d9362b','#2c7fd0','#4a3426',SKIN[2],arms=[(UP,None),(UPR,None)]);C(556,570,.1,'#fff');rowboat(700,760,1.1,'#d9362b','#fff');bust(690,744,110,'#f4b41a',hat='straw',skin=SKIN[1]);R(610,762,186,.1,'#000');sail(850,560,.6);sail(840,860,.9,'#f4b41a')
[rock(x,y,r,'#5a5650') for x,y,r in((650,850,34),(700,870,26),(600,880,24),(820,690,30),(870,700,22))];stand(655,818,.8);dolphin(480,870,.01);fish(520,860,.8)
