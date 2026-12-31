start('blue',65,430)
GR='grass'
sun(180,104,42);skyfill(0,150,skip=(0,1),seed=6);birds((420,190,1.2),(460,214,1),(60,220,1.1));pc(640,210,.55)
peaks(400,170,'#8fb0c9','#7698b5','#fff',4,6,420);ridge(376,20,'#8fb88a',2);forest(400,60,10,20,('#6f9f70','#8fb87a','#f0b8cc','#7dae7a'),14)
town(lambda x:380,560,760,420,444,24,w0=30,w1=44,h0=26,h1=36);
ground(436,'#9fc858','#5f9a3a')
# rows of trees in flower, closer and closer
for y,s,n in((470,.42,14),(500,.54,11),(545,.72,9)):
    for i in range(n):blossom(900*(i+.5)/n+rnd(-8,8),y,s)
P('M430 520H480L640 900H260Z','#e0c98f');P('M430 520H480L486 540H424Z','#cdb274')
for y in range(540,900,22):daisies(0,900,y,y+16,9,('#fff','#ffd23f','#f6b6cf'),3+(y-540)*.012)
for x,y,s in((250,640,1.15),(90,660,1.25),(620,640,1.15),(800,660,1.3)):blossom(x,y,s)
for x,y,s in((60,860,2.1),(840,860,2.1)):blossom(x,y,s)
for _ in range(90):x,y=rnd(0,900),rnd(300,890);E(x,y,4.5,3,pick(['#ffd6e4','#fff','#f6b6cf']),f'transform="rotate({rnd(0,180):.0f} {x:.0f} {y:.0f})"')
# family, bicycle, beehives, lambs
person(400,760,160,'#fff','#2c5fb8','#6b3f22',SKIN[0],skirt=True,arms=[(UP,None),(HOLDR,None)],hat='straw');person(480,770,166,'#2c7fd0','#5a4a40','#4a3426',SKIN[1],arms=[(HIPR,None)]);person(440,800,96,'#f4b41a','#d9362b','#4a3426',SKIN[0],arms=[(UPR,None)])
for x,c in((250,'#f4b41a'),(310,'#fff'),(580,'#4fb3e8'),(640,'#f4b41a')):R(x-24,740,48,44,c);R(x-28,732,56,10,'#8d5a36');R(x-24,762,48,3,'#000','opacity=".2"');R(x-10,774,20,5,'#3a2a20')
[C(x,y,3.4,'#2b2018') or E(x-3,y-4,4,2.4,'#fff','opacity=".8"') for x,y in((280,710),(330,720),(230,716),(610,712),(560,722),(660,708))]
sheep(300,860,1.3);sheep(210,880,1.1,-1);sheep(600,870,1.3,-1);dog(520,886,.8,'#4a3f3a','#2b2320')
G(440,880,1);R(-40,-34,80,34,'#c98a4a','rx="6"');[E(-26+i*17,-38,14,9,'#d9954a') for i in range(4)];[L(f'M{-30+i*17} -42l8 6','#f7dca4',3) for i in range(4)];L('M-30 -34Q0 -78 30 -34','#8d5a36',6);Z()
