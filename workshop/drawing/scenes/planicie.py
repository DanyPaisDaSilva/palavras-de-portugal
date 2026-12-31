start('blue',84,430)
GR='grass';SK=2
sun(700,110,44);skyfill(0,150,skip=(4,),seed=5);birds((200,190,1.2),(240,216,1));pc(90,220,.55);pc(820,240,.6)
P('M0 330Q200 280 430 320T900 290V460H0Z','#c9b04a');P('M0 370Q260 320 520 370T900 340V480H0Z','#dcc45a')
# white "monte" on the hill: long low house, big chimney, blue band (from photos)
G(560,326,1);R(-110,-46,220,46,'#fffdf6');R(-110,-10,220,10,'#2c6fd0');P('M-118 -44L-104 -64H104L118 -44Z','#d0613c');[win(-92+i*46,-36,12,16,'#2c6fd0') for i in(0,1,3,4)];R(-8,-34,18,34,'#2c6fd0');R(-5,-31,12,31,'#7a4a32');R(60,-88,26,46,'#fffdf6');R(56,-92,34,6,'#2c6fd0');R(-80,-78,16,28,'#fffdf6');Z();stand(633,236,.6,1,long=True);cyp(690,326,90);oak(420,336,.7);oak(330,350,.6);oak(790,340,.8);olive(240,360,.5)
[oak(x,y,s) for x,y,s in((60,382,.7),(150,396,.6),(870,372,.7))]
# bales and tractor
for x,y,s in((330,416,1),(470,430,1.15),(700,414,1)):G(x,y,s);E(2,2,28,6,'#000','opacity=".18"');R(-24,-34,40,34,'#e0b84a','rx="4"');E(16,-17,10,17,'#f4d57a');E(16,-17,6,11,'none','stroke="#c9982c" stroke-width="2"');E(16,-17,2.6,5,'none','stroke="#c9982c" stroke-width="2"');Z()
G(180,440,1.1);R(-10,-44,44,22,'#d9362b','rx="4"');R(-34,-66,30,44,'#d9362b','rx="4"');R(-30,-62,22,20,'#a9dcf0');R(-38,-70,38,6,'#a8261c');C(-22,-14,18,'#2b2b33');C(-22,-14,8,'#f4b41a');C(24,-8,11,'#2b2b33');C(24,-8,5,'#f4b41a');L('M24 -44v-16','#2b2b33',4);Z()
# wheat field with poppies and cornflowers
GP('M0 450Q300 420 600 446T900 440V900H0Z','#ecce5a','#c99a34')
for y in range(462,900,20):
    k=.5+(y-460)/330
    for i in range(int(46/k)):
        x=rnd(-10,910);c=pick(['#f4dc7a','#dcb040','#e8c65a','#c9962c']);L(f'M{x:.0f} {y+8:.0f}Q{x+3*k:.0f} {y-12*k:.0f} {x+rnd(-5,9)*k:.0f} {y-28*k:.0f}',c,1.8*k+.6);E(x+4*k,y-30*k,2.6*k,7*k,c,f'transform="rotate(12 {x+4*k:.0f} {y-30*k:.0f})"')
def pop(x,y,s):L(f'M{x} {y+34*s}Q{x-4*s} {y+16*s} {x} {y}','#5a8a3a',2.4*s);[E(x+a*s,y+b*s,10*s,9*s,c) for a,b,c in((-7,-3,'#d9281c'),(7,-3,'#d9281c'),(0,-9,'#f0402c'),(0,3,'#c01f14'))];C(x,y-3*s,4*s,'#2b2018')
for i in range(64):y=rnd(480,880);pop(rnd(0,900),y,.4+(y-460)/360)
for i in range(26):y=rnd(560,880);x=rnd(0,900);s=.6+(y-560)/500;[P(f'M{x} {y}l{10*s*math.cos(a):.0f} {10*s*math.sin(a):.0f}l{5*s*math.cos(a+1):.0f} {5*s*math.sin(a+1):.0f}Z','#3f6fd0') for a in(0,.9,1.8,2.7,3.6,4.5,5.4)];C(x,y,3*s,'#24408a')
# path, girl with flowers, dog, partridges, butterflies
person(300,820,190,'#fff','#2c7fd0','#8a5a2c',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw');[pop(276+i*12,706-(i%2)*8,.9) for i in range(4)];person(420,830,150,'#1b8a4b','#5a4a40','#4a3426',SKIN[1],arms=[(HIP,None),(HIPR,None)],hat='wide',vest='#6b4a30');dog(530,850,1,'#fff','#b9682a')
butterfly(620,620,1.3,'#fff');butterfly(180,600,1.2,'#f4b41a');butterfly(760,700,1.4,'#5d8fe0');rabbit(780,860,1.3,-1);stand(120,860,1.35,1,long=True)
