start('night',163,900)
GR='night';SK=2
stars(60,330)
fireworks(150,120,84,'#f4d03a');fireworks(740,110,90,'#ff7ab0');fireworks(330,70,60,'#8fd3f0');fireworks(560,180,64,'#7fe09a');fireworks(40,260,50,'#ff9a5a');fireworks(868,214,46,'#c9a8f2')
# paper sky balloons going up with a little fire
def bal(x,y,s,c1,c2,c3):
    G(x,y,s);C(0,-6,70,'#ffd87a','opacity=".14"');P('M-14 40L-46 -6L-30 -52L0 -64L30 -52L46 -6L14 40Z',c1);P('M-14 40L-46 -6L-30 -52L-10 -60L-12 -4L-6 40Z',c2);P('M14 40L46 -6L30 -52L10 -60L12 -4L6 40Z',c3);P('M-46 -6H46L42 4H-42Z','#fff','opacity=".5"');R(-13,40,26,6,'#8d5a36');P('M-7 46Q-9 58 0 68Q9 58 7 46Z','#ffb02e');P('M-3 46Q-4 54 0 60Q4 54 3 46Z','#fff3b0');Z()
bal(230,220,1,'#d9281c','#f4b41a','#fff');bal(450,160,.85,'#2c7fd0','#fff','#f4b41a');bal(650,250,1,'#1b8a4b','#f4d03a','#d9281c');bal(400,300,.6,'#8a5ad0','#ffa5cc','#fff');bal(792,196,.62,'#f07a1c','#fff','#2c7fd0');bal(536,286,.5,'#e2418a','#fff','#f4d03a')
# city with lights, bridge arch with bulbs, river
town(lambda x:392+14*math.sin(x/80),-10,910,410,480,24,wall=['#3a4474','#46508a','#2f3866'],roof='#262e58',lit=1,w0=38,w1=56,h0=40,h1=58)
# Serra do Pilar above the bridge on the Gaia side: the round church with its dome, lit orange, and the long arcades under it
P('M690 480V402Q760 372 900 366V480Z','#26305f');bush(700,410,14,'#1f4a3a','#2a5f45','#3a7a52');bush(890,384,14,'#1f4a3a','#2a5f45','#3a7a52')
R(730,372,170,26,'#8a5a3a');[round_arch(735+i*15,376,10,20,'#ffc45a') for i in range(11)];R(728,368,172,5,'#e8a45a')
R(770,316,92,52,'#f3dcc0');R(770,316,24,52,'#c9a58a');[R(x,316,5,52,'#d9a878') for x in(768,792,814,836,858)];[round_arch(x,326,11,22,'#ffb84a') for x in(777,799,821,843)];R(765,311,102,7,'#e8c49a');R(765,364,102,5,'#e8c49a')
P('M774 311Q774 276 806 268H826Q858 276 858 311Z','#e8862f');P('M774 311Q774 276 806 268H812Q794 282 794 311Z','#b5601f');[L(f'M{816+(a-816)*.25:.0f} 268Q{a} 280 {a} 310','#ffc070',2) for a in(800,816,832)];R(807,254,18,15,'#f3dcc0');round_arch(812,257,8,12,'#ffb84a');P('M805 254Q808 244 816 242Q824 244 827 254Z','#e8862f');cross(816,243,.42,'#ffe9a0')
R(0,476,900,90,'#22306a');ripples(486,560,26,'#8f9ad8');[E(rnd(0,900),rnd(486,560),rnd(10,26),2.4,pick(['#ffd87a','#ff9ac0','#8fd3f0']),'opacity=".6"') for _ in range(40)]
# the bridge as it is: flat upper deck resting on the crown of the arch, lattice arch with two chords, lower deck hung between its feet
ea=lambda rx,ry,a:(450-rx*math.cos(a),484-ry*math.sin(a))
BC,BD_='#a9b8ea','#7485c4'
AN=[i*math.pi/22 for i in range(23)]
[L(f'M{x} 340L{x+d} 480M{x+w} 340L{x+w-d} 480M{x} 372L{x+w} 410M{x+w} 372L{x} 410M{x} 410L{x+w} 450M{x+w} 410L{x} 450',BD_,3) for x,w,d in((190,22,-4),(690,22,-4))]
[L('M%.0f %.0fV462'%ea(166,118,a),BD_,2.600) for a in(.62,.92,1.24,1.57,1.9,2.22,2.52)]
[L('M%.0f %.0fV338'%ea(206,140,a),BD_,3.400) for a in(.36,.66,2.48,2.78)]
for a,b in zip(AN,AN[1:]):L('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f'%(*ea(206,140,a),*ea(166,118,b),*ea(166,118,a),*ea(206,140,b)),BD_,2)
for rx,ry,w in((206,140,6),(166,118,5)):L('M%.0f 484A%d %d 0 0 1 %.0f 484'%(450-rx,rx,ry,450+rx),BC,w)
R(-10,326,742,4,BC);R(-10,340,742,4,BC);[L(f'M{-8+i*13} 341L{-1.5+i*13} 329L{5+i*13} 341',BD_,1.800) for i in range(57)];[L(f'M{-8+i*13} 326v-8',BC,1.300) for i in range(57)];L('M-10 318H730',BC,1.600)
R(226,458,448,4,BC);R(226,468,448,3.500,BC);[L(f'M{226+i*11.2:.1f} 469L{231.6+i*11.2:.1f} 461L{237.2+i*11.2:.1f} 469',BD_,1.500) for i in range(40)]
[(R(x,470,34,18,'#59629a'),R(x-3,467,40,5,'#8a93c8')) for x in(230,636)]
[C(8+i*20,318,3.400,'#ffe9a0') for i in range(37)];[C(*ea(206,140,i*.157),3.200,'#ffe9a0') for i in range(1,20)]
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
