start('blue',112,520)
GR='grass';SK=2
sun(760,100,42);skyfill(0,150,skip=(5,),seed=9);birds((120,200,1.2),(160,226,1),(560,120,1));pc(420,200,.5)
ridge(420,20,'#8fb08a',3);ridge(450,14,'#a5bb70',6)
# the red sandstone castle: long walls with blocky teeth and square towers of the same dark red stone (from photos)
W=('#b5583c','#86392a','#d97f5c')
GP('M0 640V520Q200 470 450 474T900 500V640Z','#b9864f','#8a7a42')
def cw(x0,y0,x1,y1,b):
    poly([(x0,b),(x0,y0),(x1,y1),(x1,b)],W[0]);pbricks([(x0,b),(x0,y0),(x1,y1),(x1,b)],W,int((x1-x0)/4.2),.75);smerl(x0,y0,x1,y1,W,max(3,int((x1-x0)/19)),13)
cw(0,400,150,392,540);cw(236,384,420,380,520);cw(500,376,640,384,520);cw(716,392,900,404,540)
def tw(x,y,w,h,n=5):
    mas(x,y,w,h,W,.3,int(h/6));smerl(x-3,y-h+2,x+w+3,y-h+2,W,n,15);L(f'M{x} {y-h+14}H{x+w}',W[1],3)
tw(150,540,86,190);tw(420,530,80,176,4);tw(640,540,76,200,4);tw(30,530,60,160,3);tw(820,540,70,176,4)
round_arch(182,400,22,40,'#4a1f18');round_arch(448,404,22,40,'#4a1f18');round_arch(666,390,22,40,'#4a1f18')
# double white Moorish arch inside, garden with cypresses
R(540,404,74,56,'#fffdf6');[(P(f'M{x} 460V432Q{x} 418 {x+12} 412Q{x+24} 418 {x+24} 432V460Z','#7a3a28')) for x in(548,582)];[cyp(x,480,h) for x,h in((520,120),(628,110),(250,110),(276,96),(740,120))];[rt(x,490,.55) for x in(330,370,780)]
for x,f in((180,'#d9362b'),(678,'#1b8a4b')):y=350 if x<300 else 340;L(f'M{x} {y}V{y-90}','#4c3a30',4);P(f'M{x+2} {y-90}q16 -7 28 1t28 0v28q-14 7 -28 0t-28 -1Z',f)
[bush(rnd(0,900),rnd(520,560),rnd(12,22),*pick([('#3a7a3f','#5a9a4b','#8ab85a'),('#5a7a35','#7f9f45','#b5c85a')])) for _ in range(34)]
# the statue of king Sancho in front of the gate
# white town below with orange roofs, the cathedral in red and white
town(lambda x:566+10*math.sin(x/60),-10,900,590,700,28,wall=['#fffdf6','#fff','#ffe7b5','#f7ead0'],roof='#d9683c',w0=44,w1=66,h0=36,h1=52)
# orange groves and people picking them (Silves is orange country), palm trees
ground(692,'#9cc25a','#5f943a')
def lar(x,y,s):
    rt(x,y,s,('#2f7a3f','#4c9c45','#6fb04a'))
    for _ in range(13):a=rnd(0,6.28);q=math.sqrt(random.random())*36*s;C(x+q*math.cos(a),y-80*s+q*math.sin(a),6.5*s,'#f08a1c')
for x,y,s in((60,760,1),(200,750,.95),(330,752,.9),(700,752,.95),(840,760,1)):lar(x,y,s)
palm(520,770,.95)
for x,y,s in((120,880,1.35),(780,884,1.35)):lar(x,y,s)
person(270,860,170,'#2c7fd0','#5a4a40','#4a3426',SKIN[1],arms=[('M-18 -110Q-46 -118 -62 -140',None),(HIP,None)],hat='straw');person(640,866,166,'#e2618a','#5a4a40','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw',apron='#fff')
def cx(x,y,s):G(x,y,s);[C(-32+i*16,-34-(i%2)*8,11,'#f08a1c') for i in range(5)];R(-46,-32,92,32,'#c98a4a','rx="4"');[L(f'M-46 {-24+i*10}H46','#a5662a',2) for i in range(3)];Z()
cx(400,870,1.2);cx(520,886,1.15);orange(460,884,14);dog(340,888,.8);horse(560,820,.8,'#9a8f85','#5a5048',-1);stand(900,410,.01)
tufts(0,900,770,890,30);daisies(180,240,870,892,8);daisies(690,730,860,890,8)
