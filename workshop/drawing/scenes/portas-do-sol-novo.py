start('gold',55,460)
GR='grass'
sun(600,190,50,'#fff8d8','#ffe9a0');pc(140,90,.8,'#fff5e6','#f7cfa8');pc(380,70,.6,'#fff5e6','#f7cfa8');pc(790,90,.7,'#fff5e6','#f7cfa8');pc(330,210,.5,'#fff5e6','#f7cfa8');birds((60,200,1.2),(100,224,1),(820,220,1.1),(780,250,.9),(480,140,1))
ridge(330,8,'#c9b0a0',3);ridge(350,6,'#b5b58a',6)
# the plain (leziria) with fields and the river Tejo
R(0,352,900,320,'#a9bf5a')
for i,(y,h) in enumerate(((352,14),(366,16),(382,20),(402,24),(426,28),(454,32),(486,38),(524,44),(568,50),(618,56))):
    x=0;r=random.Random(i)
    while x<900:w=r.uniform(90,220)*(1+i*.12);P(f'M{x:.0f} {y}h{w:.0f}l{-w*.06:.0f} {h}h{-w:.0f}Z',r.choice(['#a9bf5a','#c9c24a','#8fae4a','#dcc85a','#7fa04a','#b5c97a','#e6d27a']));x+=w
    L(f'M0 {y}H900','#7f9a45',1.4,'opacity=".5"')
GP('M520 352Q420 372 560 400T700 450Q640 500 380 520T160 600Q180 660 420 690H760Q500 650 470 610T640 540Q900 500 860 440T640 380Q590 362 600 352Z','#ffe9c0','#6fb0d0');ripples(530,636,12,'#fff6dc',230,450);ripples(494,520,7,'#fff6dc',430,660);ripples(490,508,6,'#fff6dc',690,800)
for x,y,n in((80,420,5),(300,430,6),(760,560,5),(60,560,5),(840,400,4)):[rt(x+i*22,y+rnd(-4,4),.34,('#4a7a35','#6a9a45','#9ab85a')) for i in range(n)]
# long bridge
# corrected after the photo (photos/portas-do-sol-outono.png): long straight bridge with red lattice sides on pale stone pillars, no arches
[(P(f'M{x-9} 440H{x+9}L{x+12} 486H{x-12}Z','#ead8b8'),P(f'M{x-9} 440H{x-2}L{x-3} 486H{x-12}Z','#bda27c'),R(x-13,440,26,5,'#f7ead0'),R(x-15,482,30,6,'#cdb48a')) for x in(466,540,614,688,762,836)]
R(410,414,500,26,'#7d2a38');[L(f'M{x} 415L{x+13} 438M{x} 438L{x+13} 415M{x} 415V438','#e0566a',2.6) for x in range(410,900,13)];R(410,436,500,5,'#c9394f');R(410,412,500,5,'#c9394f');R(406,407,504,6,'#d9d2c6');R(406,405,504,3,'#8d8a8a')
P('M420 405L380 420V444L410 440Z','#a9bf5a');[(R(x-9,398,18,6,c,'rx="2"'),P(f'M{x-5} 398L{x-3} 393H{x+3}L{x+5} 398Z','#a9d5e2'),C(x-5,405,2.4,'#2b2b30'),C(x+5,405,2.4,'#2b2b30')) for x,c in((560,'#2c7fd0'),(700,'#d9362b'),(812,'#f4b41a'))]
[cot(x,y,28,20,'#fff') for x,y in((150,460),(182,462),(214,458),(352,468),(384,470))];G(700,640,.35);cow(0,0,1);cow(120,20,1);cow(-140,30,1);cow(-60,60,1);Z();sail(560,560,.34);horse(300,470,.24)
# the walls of the garden, with people looking out
P('M0 690Q230 640 460 676T900 660V900H0Z','#7fae4a')
wall(0,730,250,130,n=8);wall(250,740,660,90,n=26);cyp(300,790,230);cyp(330,800,180)
tilefloor(744,'#e8d3a2','#c9ab70','#b0935c')
[P(f'M{x-60} 900Q{x} 770 {x+60} 900Z','#5a9a3a','opacity="0"') for x in(0,)]
person(520,820,170,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[0],arms=[(FW,None)],hat='cap');person(596,824,160,'#e2618a','#8a5ad0','#b9b4ad',SKIN[1],skirt=True,arms=[(HOLDR,None)],bun=True)
G(760,850,1);R(-90,-44,180,12,'#2f7a52','rx="3"');R(-90,-84,180,10,'#2f7a52','rx="3"');R(-90,-66,180,10,'#2f7a52','rx="3"');R(-74,-44,9,44,'#1b4a34');R(64,-44,9,44,'#1b4a34');Z();cat(730,808,.75)
for x in(110,430):E(x,850,96,26,'#5a9a3a');daisies(x-80,x+80,834,862,26,('#d9362b','#ff8a7a','#fff') if x<200 else ('#8a5ad0','#f4b41a','#fff'))
olive(200,800,1.35);cyp(30,800,210);lamp(660,820,1.1);dog(330,890,.9);pigeon(620,880,1.1);pigeon(670,886,1.1,-1,'#fff')
