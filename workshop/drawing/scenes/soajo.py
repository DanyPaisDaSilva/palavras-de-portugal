start('blue',145,430)
GR='grass';SK=2
sun(780,100,42);skyfill(0,150,skip=(5,),seed=8);birds((160,190,1.2),(200,214,1),(520,170,1))
P('M0 440V260Q120 190 240 240T460 220T680 260T900 200V440Z','#7f9fb5');P('M0 450V320Q140 270 280 310T560 300T900 290V450Z','#6f9a70');[L(f'M{x} {y}q60 -16 130 -4','#5a8560',4) for x,y in((40,370),(180,390),(330,360),(520,380),(700,360),(620,410),(90,420),(800,400))];town(lambda x:404,640,900,420,456,16,wall=['#c9bfae','#e2dacb','#fff'],roof='#c9603a',w0=24,w1=36,h0=22,h1=30);forest(446,40,12,22,('#3f7f45','#5a9a4b','#7aae52'),12,0,620)
R(0,440,900,460,'#8fbf5a');[oak(x,452,s) for x,s in((210,.75),(262,.55),(590,.6))]
# the bare granite rock and the stone corn stores on legs, with slits for air and a cross on top (from photos)
GP('M0 900V560Q100 500 220 520T440 480T680 510T900 490V900Z','#c5bdae','#958c7c');random.seed(3)
[P(f'M{x} {y}q{rnd(30,70)} {rnd(-14,10)} {rnd(90,190)} {rnd(-6,16)}','none',f'stroke="{pick(["#a59c8c","#b5ac9c","#d9d2c4"])}" stroke-width="{rnd(3,8)}" stroke-linecap="round"') for x,y in[(rnd(-20,800),rnd(540,890)) for _ in range(46)]]
S=('#b5ada0','#857d70','#d5cec2')
def esp(x,y,s,n=9,f=1):
    """x,y = middle of the feet"""
    G(x,y,s,f);E(0,4,150,12,'#000','opacity=".18"')
    for a in(-104,-36,36,104):P(f'M{a-12} 0L{a-9} -36H{a+9}L{a+12} 0Z',S[1]);E(a,-40,21,6,S[2]);R(a-21,-40,42,5,S[0])
    R(-128,-56,256,14,S[2]);R(-128,-46,256,5,S[1]);R(-122,-128,244,74,S[0]);w=244/n
    for i in range(n):R(-122+i*w+w*.12,-124,w*.76,66,S[2]);[R(-122+i*w+w*(.24+j*.27),-118,w*.11,54,'#3a342c') for j in range(2)]
    P('M-136 -126L-122 -156H122L136 -126Z','#9a9184');[L(f'M{-126+i*28} -127L{-114+i*25.5:.0f} -155','#756d60',2.4) for i in range(10)];P('M-136 -126H136V-118H-136Z',S[2]);[E(rnd(-110,110),rnd(-150,-132),rnd(6,12),4,'#a5b05a') for _ in range(6)]
    for a in(-118,118):R(a-7,-170,14,16,S[0]);P(f'M{a-9} -170L{a} -184L{a+9} -170Z',S[2]);L(f'M{a} -184V-210M{a-9} -200H{a+9}',S[1],5)
    Z()
def espf(x,y,s):
    """seen from the front"""
    G(x,y,s);E(0,4,60,9,'#000','opacity=".18"')
    for a in(-32,32):P(f'M{a-12} 0L{a-9} -36H{a+9}L{a+12} 0Z',S[1]);E(a,-40,20,6,S[2])
    R(-52,-56,104,14,S[2]);R(-46,-134,92,80,S[0]);R(-46,-134,26,80,S[1]);R(-15,-122,34,66,'#6b4a34');L('M2 -122V-56','#4a3224',2);P('M-60 -132L0 -178L60 -132Z','#9a9184');P('M-60 -132L0 -178L-14 -132Z','#756d60');L('M0 -178V-212M-11 -200H11',S[1],6);Z()
espf(90,560,.85);esp(300,540,.82);espf(480,520,.8);esp(690,550,.86)
[bush(x,y,r,'#5a8a3f','#7fae4a','#b5cf6a') for x,y,r in((20,530,26),(170,540,18),(400,530,20),(600,534,18),(870,530,28))];esp(210,720,1.12,10);espf(450,690,1.15);esp(700,730,1.16,10)
# threshing floor: corn cobs, woman with a basket, man with a flail, hens
def cob(x,y,r=0,s=1):G(x,y,s,1,r);P('M-6 14Q-22 0 -12 -14L0 8Z','#a5b85a');P('M6 14Q22 0 12 -14L0 8Z','#c9cf7a');E(0,-10,9,24,'#f4b41a');[C(a,b,2.4,'#ffd95a') for a in(-4,1,5) for b in range(-28,8,7)];Z()
E(450,840,200,40,'#e8c05a');[cob(rnd(290,610),rnd(822,866),rnd(-90,90),.8) for _ in range(34)]
person(150,870,170,'#fff','#d9281c','#4a3426',SKIN[0],skirt=True,arms=[('M-18 -110Q-34 -150 -22 -186',None),(HIP,None)],scarf='#f4b41a',apron='#2c5fb8');G(150,716,1);P('M-40 -12H40L30 24H-30Z','#c98a4a');[L(f'M{-34+i*11} -10l2 32','#a5662a',2) for i in range(7)];Z();[cob(120+i*15,700-(i%2)*6,rnd(-30,30),.8) for i in range(5)]
person(740,876,170,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[(FWL,None),(HIP,None)],hat='wide',vest='#4a3a30');L('M690 780L640 860','#8d5a36',6);rooster(840,884,1.4,'#a5482c');[ (E(x,y-16,20,14,c),C(x+16*f,y-32,8,c),P(f'M{x+22*f} {y-34}l{9*f} 3l{-9*f} 3Z','#f4a51a'),C(x+16*f,y-41,4,'#d9281c'),L(f'M{x-4} {y-4}v8M{x+5} {y-4}v8','#f4a51a',2.4)) for x,y,c,f in((60,880,'#fff',1),(250,890,'#c98a4a',-1),(640,892,'#fff',1))];daisies(10,100,600,640,8,('#f4d03a','#fff'))
