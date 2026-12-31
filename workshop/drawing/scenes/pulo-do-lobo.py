start('day',105,330)
GR='lake';SK=1
sun(700,96,42);skyfill(0,150,skip=(4,),seed=5);birds((200,120,1.1),(240,146,.9),(560,190,1))
# golden-green hills on both sides, calm river coming from behind (from photos)
P('M0 330V170Q120 130 240 190T450 300V340H0Z','#9aa04a');P('M900 330V140Q760 130 660 200T450 300V340Z','#b5ad4a')
for _ in range(150):
    s=pick((-1,1));x=rnd(0,380);y=170+x*.36+rnd(20,110);bush(x if s<0 else 900-x,min(y,330),rnd(7,14),*pick([('#5a7a35','#7f9f45','#b5c05a'),('#6f7a30','#969a42','#c9c25a'),('#4a7038','#6f9448','#a5b85a')]))
L('M720 190Q760 220 740 260T790 320','#e0cf8a',7)
GP('M0 420V330Q200 316 380 322L440 296H480L530 322Q700 316 900 330V430H0Z','#8a8a5a','#7a7460');P('M440 298H482Q500 330 520 352T560 420H330Q370 360 400 340T440 298Z','#8fcfe0');ripples(340,410,9,x0=390,x1=520)
# the bare dark rocks of the canyon, full of cracks
RC=('#7d7468','#5a5248','#a09688','#8f8577','#6b6257','#b5ab9c')
P('M0 900V400Q100 380 200 396T390 420L430 470L440 560L400 660L420 760L380 900Z',RC[0]);P('M900 900V400Q780 380 680 396T520 420L500 480L520 570L560 680L530 770L570 900Z',RC[0])
random.seed(3)
def shards(px,n,y0,y1):
    for i in range(n):
        y=y0+(y1-y0)*i/n;x=px(y);w=rnd(30,78)*(.6+(y-y0)/(y1-y0)*.8);h=w*rnd(.5,.9);a=rnd(-14,14);c=pick(RC)
        G(x,y,1,1,a);P(f'M{-w*.5} 0L{-w*.42} {-h*.7}L{-w*.05} {-h}L{w*.42} {-h*.75}L{w*.52} {-h*.05}L{w*.1} {h*.2}Z',c);P(f'M{-w*.5} 0L{-w*.42} {-h*.7}L{-w*.05} {-h}L{-w*.14} {-h*.2}L{w*.1} {h*.2}Z','#000','opacity=".2"');P(f'M{-w*.05} {-h}L{w*.42} {-h*.75}L{w*.2} {-h*.62}L{-w*.14} {-h*.76}Z','#fff','opacity=".3"');Z()
shards(lambda y:rnd(0,390-abs(y-600)*.05),95,410,890);shards(lambda y:rnd(550,900),95,410,890)
# the waterfall squeezing between the rocks, foam and the round pool
GP('M400 418H540Q520 440 516 470L524 560L556 660Q560 720 540 770L590 900H370L400 770Q430 720 410 660L446 560L436 470Q430 440 400 418Z','#c9eef5','#3f9ac0')
P('M440 424H510Q496 460 500 500L512 580L540 660Q500 690 430 664L458 570L452 490Q452 450 440 424Z','#fff');[L(f'M{452+i*12} 440Q{460+i*9} 520 {452+i*13} 650','#a5dcea',4) for i in range(5)]
for _ in range(46):C(rnd(400,570),rnd(640,712),rnd(8,20),pick(['#fff','#e4f7fb','#d0eef5']))
ripples(730,880,12,x0=400,x1=560);fish(480,830,.7);fish(520,870,.6,'#f4b41a','#d98a1c',-1)
[rock(x,y,r,c) for x,y,r,c in((410,470,26,RC[2]),(540,480,28,RC[3]),(560,600,30,RC[2]),(420,600,26,RC[5]),(390,740,30,RC[2]),(580,760,32,RC[5]))]
# the wolf that jumps across (the name means "wolf's leap")
G(478,392,1.35,1,-8);P('M-52 -4Q-44 -30 -8 -30Q24 -32 40 -40L46 -54L54 -44Q70 -40 76 -30L66 -24Q56 -18 44 -16Q28 6 -10 0Q-34 6 -52 -4Z','#8a8f98');P('M40 -40L46 -54L54 -44Z','#5a5f68');P('M-52 -6Q-84 -22 -100 -6Q-84 0 -72 6Q-60 6 -46 0Z','#6b7078');L('M34 -8L70 8M26 -4L58 18','#8a8f98',9);L('M-40 -2L-72 22M-32 0L-58 30','#6b7078',9);P('M-30 -2Q0 10 40 -14Q20 -8 -10 -10Z','#d0d4da');C(59,-36,2.4,'#111');C(76,-30,3.4,'#111');Z()
[L(f'M{360+i*14} {362-i*3}q6 -10 14 -12','#fff',3) for i in range(0)]
# visitors on the rocks, a goat, an otter
person(150,560,130,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='cap');person(214,566,96,'#f4b41a','#2c7fd0','#6b3f22',SKIN[0],arms=[(UP,None)]);person(760,540,126,'#2c7fd0','#e8dcc0','#b9b4ad',SKIN[0],arms=[(UP,None)],hat='straw');goat(670,640,1.2,-1);goat(820,720,1.35);goat(250,740,1.3,1,'#e8dcc4');stand(120,740,1,1,long=True)
[bush(x,y,r,'#4a7038','#6f9448','#a5b85a') for x,y,r in((40,640,24),(330,850,22),(860,860,26),(620,860,20),(60,860,28),(860,600,20))];daisies(20,90,830,850,8,('#e2618a','#fff'));daisies(840,890,836,850,6,('#f4b41a','#fff'))
