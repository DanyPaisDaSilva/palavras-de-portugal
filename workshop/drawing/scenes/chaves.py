start('day',172,430)
GR='lake';SK=2
sun(140,100,42);skyfill(0,150,skip=(0,),seed=1);birds((330,190,1.2),(370,214,1));pc(560,190,.6)
ridge(330,16,'#8fb0a0',3);ridge(370,12,'#7fa56a',5);forest(390,40,16,30,('#4a8f45','#7aae52','#c9803a','#b5552f','#5a9a4b'),16,0,480)
# church of Madalena with its tower and the white houses on the right bank (from photos)
S=('#c2b08c','#978463','#ddcdaa')
G(640,400,1);R(-60,-86,110,90,'#fffdf6');P('M-68 -84L-44 -118H34L58 -84Z','#c9402f');R(-60,-86,8,90,S[0]);[R(x,-60,14,24,'#41608a') for x in(-36,4)];R(-96,-120,38,124,'#fffdf6');[R(x,-120,7,124,S[0]) for x in(-96,-65)];R(-100,-126,46,7,S[2]);round_arch(-86,-114,18,30,'#4a4038');P('M-98 -126Q-98 -152 -80 -160V-172H-74V-160Q-56 -152 -56 -126Z','#8f8676');cross(-77,-170,.6);Z()
house(700,420,96,110,'#fffdf6','#c9402f',n=3,rows=2);house(796,430,130,150,'#eef3f6','#c9402f',n=3,rows=3,sh='#2c6fd0')
house(520,400,60,50,'#fffdf6','#c9402f',n=2,rows=1)
sea(470,900,'#8fcbd8','#3f86a5',44)
R(0,440,900,40,'#8fae5a')
sea(470,900,'#8fcbd8','#3f86a5',44)
# the Roman bridge with its row of round arches and the two carved Roman columns in the middle
BY=lambda x:418+x*.03
P(f'M0 566V{BY(0):.0f}L900 {BY(900):.0f}V566Z',S[0]);pbricks([(0,560),(0,BY(0)),(900,BY(900)),(900,560)],S,170,.6);P(f'M0 {BY(0)-8:.0f}L900 {BY(900)-8:.0f}V{BY(900)+6:.0f}L0 {BY(0)+6:.0f}Z',S[2])
xs=[(16,104),(158,100),(296,96),(430,92),(560,88),(688,84),(808,82)]
for i,(x,w) in enumerate(xs):
    y=470+i*3;P(f'M{x} 566V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V566Z','#a9dbe2');P(f'M{x} 566V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w*.34:.0f} {y+w*.03:.0f}Q{x+w*.16:.0f} {y+w*.3:.0f} {x+w*.16:.0f} {y+w*.6:.0f}V566Z',S[1])
    [L(f'M{x+w/2+w/2*math.cos(a):.0f} {y+w/2+w/2*math.sin(a):.0f}L{x+w/2+(w/2+14)*math.cos(a):.0f} {y+w/2+(w/2+14)*math.sin(a):.0f}',S[1],2.4) for a in[math.pi+k*.349 for k in range(10)]];L(f'M{x-14} {y+w/2}A{w/2+14} {w/2+14} 0 0 1 {x+w+14} {y+w/2}',S[2],3)
    if i<6:nx=xs[i+1][0];m=(x+w+nx)/2;P(f'M{m-24} 580V{y+50}L{m} {y+30}L{m+24} {y+50}V580Z',S[2]);P(f'M{m-24} 580V{y+50}L{m} {y+30}V592Z',S[0])
E(450,576,460,9,'#fff','opacity=".25"')
L(f'M0 {BY(0)-34:.0f}L900 {BY(900)-34:.0f}M0 {BY(0)-20:.0f}L900 {BY(900)-20:.0f}','#3a4a45',2.6);[L(f'M{x} {BY(x)-8:.0f}v-28','#3a4a45',2.6) for x in range(6,900,22)]
for x in(396,556):R(x-13,BY(x)-110,26,104,S[2]);R(x-13,BY(x)-110,9,104,S[0]);R(x-19,BY(x)-118,38,10,S[0]);R(x-19,BY(x)-14,38,10,S[0]);[L(f'M{x-7} {BY(x)-94+i*13:.0f}h15',S[1],2.6) for i in range(5)]
for x in(90,250,760):lamp(x,BY(x)-6,.62)
[person(x,BY(x)-8,60,c,'#5a4a40',hat=h,arms=[(UP,None)] if k%2 else None) for k,(x,c,h) in enumerate(((180,'#d9362b','straw'),(300,'#2c7fd0','cap'),(460,'#f4b41a',None),(490,'#e2618a','straw'),(640,'#1b8a4b','cap')))]
# weir with foam, stepping stones, ducks, hot spring drinker, fisherman, picnic
P('M0 640Q240 620 460 640T900 630V652Q640 660 460 660T0 664Z','#fff','opacity=".9"');[C(x,646+rnd(-6,10),rnd(5,11),'#fff') for x in range(0,900,24)]
for x,y in((330,730),(400,722),(470,732),(540,722),(610,732)):rock(x,y,26,'#b5ab98')
duck(120,720,1.2);duck(190,744,1.2,-1);duck(700,700,1);sail(800,.1,.01);rowboat(790,760,1.05,'#1b6a45','#f4d03a',-1);bust(772,748,120,'#d9362b',hat='straw',skin=SKIN[1],arms=[(FWL,None)]);fish(560,790,.8);fish(420,776,.7,'#f4b41a','#d98a1c',-1)
GP('M0 900V800Q170 760 330 800T640 850T900 826V900Z','#9cc85a','#5f943a');daisies(20,600,850,892,34);[L(f'M{x} {y}v-{h}','#5a8a3a',4) or E(x,y-h-10,5,13,'#7a4a2c') for x,y,h in((30,800,60),(46,804,76),(62,808,56))]
person(170,872,160,'#fff','#5a4a40','#b9b4ad',SKIN[1],arms=[(HOLD,None),(UPR,None)],hat='wide',vest='#4a3a30');person(260,880,154,'#8a5ad0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],apron='#fff',bun=True);G(262,790,.9);P('M-9 -14H9L7 8H-7Z','#d5eef8');L('M-3 -20q-6 -10 0 -18M5 -20q-6 -10 0 -18','#fff',3);Z()
person(400,886,140,'#d9362b','#2c7fd0','#4a3426',SKIN[2],arms=[(FW,None)]);L('M444 794L560 700L566 780','#5a4a40',3);dog(500,890,.85);bread(690,884,1);cat(800,890,.9)
