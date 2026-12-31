start('night',163,900)
GR='night';SK=2
stars(60,330)
fireworks(150,120,84,'#f4d03a');fireworks(740,110,90,'#ff7ab0');fireworks(330,70,60,'#8fd3f0');fireworks(560,180,64,'#7fe09a');fireworks(40,260,50,'#ff9a5a');fireworks(870,280,52,'#c9a8f2')
# paper sky balloons going up with a little fire
def bal(x,y,s,c1,c2,c3):
    G(x,y,s);C(0,-6,70,'#ffd87a','opacity=".14"');P('M-14 40L-46 -6L-30 -52L0 -64L30 -52L46 -6L14 40Z',c1);P('M-14 40L-46 -6L-30 -52L-10 -60L-12 -4L-6 40Z',c2);P('M14 40L46 -6L30 -52L10 -60L12 -4L6 40Z',c3);P('M-46 -6H46L42 4H-42Z','#fff','opacity=".5"');R(-13,40,26,6,'#8d5a36');P('M-7 46Q-9 58 0 68Q9 58 7 46Z','#ffb02e');P('M-3 46Q-4 54 0 60Q4 54 3 46Z','#fff3b0');Z()
bal(230,220,1,'#d9281c','#f4b41a','#fff');bal(450,160,.85,'#2c7fd0','#fff','#f4b41a');bal(650,250,1,'#1b8a4b','#f4d03a','#d9281c');bal(400,300,.6,'#8a5ad0','#ffa5cc','#fff');bal(800,190,.62,'#f07a1c','#fff','#2c7fd0');bal(90,370,.62,'#e2418a','#fff','#f4d03a')
# city with lights, bridge arch with bulbs, river
town(lambda x:392+14*math.sin(x/80),-10,910,410,480,24,wall=['#3a4474','#46508a','#2f3866'],roof='#262e58',lit=1,w0=38,w1=56,h0=40,h1=58)
R(0,476,900,90,'#22306a');ripples(486,560,26,'#8f9ad8');[E(rnd(0,900),rnd(486,560),rnd(10,26),2.4,pick(['#ffd87a','#ff9ac0','#8fd3f0']),'opacity=".6"') for _ in range(40)]
L('M250 476A200 150 0 0 1 650 476','#8a9ad0',7);L('M190 356H710','#8a9ad0',8);[L(f'M{450-200*math.cos(a):.0f} {476-150*math.sin(a):.0f}V356','#8a9ad0',3) for a in(.6,.9,1.2,1.57,1.94,2.24,2.54)];[C(190+i*20,350,3.4,'#ffe9a0') for i in range(27)];[C(450-200*math.cos(i*.157),476-150*math.sin(i*.157),3.4,'#ffe9a0') for i in range(1,20)]
bunting(-10,560,450,556,34,18);bunting(450,556,910,560,34,18);[C(20+i*50,584+10*math.sin(i*.35*3.14/3),6,pick(['#ffe27a','#ff9ac0','#8fd3f0','#a5e8a0'])) for i in range(18)]
ground(610,'#5a5480','#3f3a63');[L(f'M{450+i*70} 610L{450+i*200} 900','#4c4672',3) for i in range(-6,7)]
# people hitting each other on the head with squeaky plastic hammers
def ham(x,y,s,c,c2,r):G(x,y,s,1,r);R(-4,-6,8,60,c2);R(-34,-26,68,26,c,'rx="8"');[L(f'M{-22+i*11} -26v26','#000',2,'opacity=".18"') for i in range(5)];R(-38,-28,10,30,c2,'rx="4"');R(28,-28,10,30,c2,'rx="4"');Z()
P_=[(90,760,180,'#d9362b','#3a4a6a','#4a3426',1,'cap'),(250,770,176,'#f4b41a','#8a5ad0','#8a5a2c',0,None),(420,764,184,'#1b8a4b','#5a4a40','#2b2b33',2,None),(590,770,176,'#e2618a','#fff','#c98a4a',0,'straw'),(770,762,182,'#2c7fd0','#5a4a40','#b9b4ad',1,'cap')]
for i,(x,y,h,t,l,hr,k,ht) in enumerate(P_):person(x,y,h,t,l,hr,SKIN[k],skirt=i in(1,3),arms=[(UPR,None),(UP if i%2 else HIP,None)],hat=ht)
for x,y,c,c2,r in((150,560,'#d9281c','#f4d03a',24),(306,570,'#f4d03a','#1b8a4b',-20),(482,556,'#2c7fd0','#fff',26),(646,566,'#1b8a4b','#f4d03a',-18),(834,556,'#e2418a','#fff',22)):ham(x,y,.9,c,c2,r)
# grill with sardines, basil pots with a paper carnation, leeks with violet flowers, caldo verde
G(190,870,1.15);R(-86,-36,172,30,'#6b7078','rx="6"');R(-70,-6,8,20,'#4a4e56');R(62,-6,8,20,'#4a4e56');[E(-64+i*18,-37,11,5,pick(['#ff8a2e','#ffc24a','#d9441c'])) for i in range(8)];[L(f'M{-80+i*16} -44V-34','#3a3e46',2) for i in range(11)];R(-88,-46,176,4,'#3a3e46');[fish(-52+i*36,-52,.62,'#a5b8c4','#6a8294') for i in range(4)];[L(f'M{x} -66q-10 -20 0 -38t0 -34','#fff',7,'opacity=".3"') for x in(-40,0,40)];Z()
def man(x,y,s,c):G(x,y,s);P('M-22 -26H22L16 0H-16Z','#c5684a');R(-25,-32,50,9,'#d97a58');C(0,-54,31,'#2f9a4a');[C(rnd(-24,24),rnd(-78,-34),5,pick(['#5fc06a','#1b7a3a'])) for _ in range(26)];L('M14 -70L22 -98','#1b7a3a',3);[C(22+7*math.cos(a),-102+7*math.sin(a),6,c) for a in[i*1.257 for i in range(5)]];C(22,-102,4,'#fff');P('M-16 -84L-16 -110L10 -104L-16 -98Z','#fff');Z()
man(420,884,1.15,'#e2418a');man(520,890,.95,'#d9281c');man(330,892,.01,'#fff')
for x,a in((640,-10),(664,0),(690,10)):L(f'M{x} 892Q{x+a} 830 {x+a*2} 790','#8fc97a',7);[C(x+a*2+13*math.cos(t),784+13*math.sin(t),5.4,'#c9a0f0') for t in[i*.785 for i in range(8)]];C(x+a*2,784,11,'#a57ae0')
G(800,880,1.1);E(0,0,54,12,'#000','opacity=".25"');P('M-44 -30H44Q40 2 0 4Q-40 2 -44 -30Z','#a5562c');E(0,-30,44,11,'#d98a5a');E(0,-30,37,8,'#5a9a3a');[C(a,-31,5,'#a5301c') for a in(-16,4,20)];[L(f'M{x} -42q-8 -14 0 -26','#fff',5,'opacity=".4"') for x in(-12,12)];Z()
