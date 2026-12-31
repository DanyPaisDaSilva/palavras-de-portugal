start('blue',102,330)
GR='grass';SK=2
sun(760,100,42);skyfill(0,150,skip=(5,),seed=2);birds((160,190,1.2),(200,214,1));pc(560,190,.55)
ridge(300,14,'#b5a57a',3);ridge(330,16,'#a5985f',5,120)
[bush(rnd(0,900),rnd(320,400),rnd(6,12),'#5a7a3a','#7f9a48','#a5b55a') for _ in range(60)]
GP('M0 380Q300 340 900 390V900H0Z','#b9a868','#8f9a4a')
# river Guadiana with the bridge
GP('M470 356Q560 360 640 420T790 560T900 660V900H760Q770 780 700 660T560 460Q500 390 420 362Z','#7fc0dc','#2f7fae');ripples(480,880,16,x0=640,x1=860);L('M400 352H640','#e8dcc4',9);[R(x,352,9,26,'#cbb98f') for x in range(414,640,30)]
# castle on the hill, square keep and dark walls
S=('#a08a6a','#7a6547','#c2ac88');GP('M0 560V400Q90 330 220 330T420 420L520 560Z','#b5a565','#8a9a48')
poly([(20,400),(20,330),(330,320),(330,400)],S[0]);pbricks([(20,400),(20,330),(330,320),(330,400)],S,40,.6);smerl(20,330,330,320,S,15,9);mas(196,340,96,160,S,.34,30);smerl(192,182,296,182,S,6,12);round_arch(248,216,14,30,'#3a2a24');round_arch(248,280,12,24,'#3a2a24');rtower(40,400,42,86,S,3);rtower(130,396,34,76,S,3);L('M244 172V124','#4c3a30',3);P('M246 124q12 -6 22 1t22 0v22q-12 6 -22 0t-22 -1Z','#1b8a4b')
for x,y,s in((60,460,.7),(150,470,.6),(360,440,.6),(300,450,.7)):olive(x,y,s)
# white houses tumbling down to the river
town(lambda x:440+max(0,(x-360))*.32,330,700,470,640,26,wall=['#fffdf6','#fff','#f7f2e6'],roof='#c9603a',w0=36,w1=56,h0=30,h1=44)
# the mother church, once a mosque: white, low, big red roof, pointed cones on top of the buttresses, square bell tower (from photos)
G(40,0,1)
P('M0 720L60 560H420L470 720Z','#c9603a');[L(f'M{20+i*24:.0f} 716L{74+i*18.4:.0f} 562','#a5482c',2) for i in range(19)]
R(0,712,470,130,'#fffdf6');R(0,712,18,130,'#d9cfba');R(0,828,470,14,'#d9cfba')
def cone(x,y,w,h):R(x-w/2,y-h*.4,w,h*.4+4,'#fffdf6');R(x-w/2,y-h*.4,w*.32,h*.4+4,'#d9cfba');P(f'M{x-w*.62} {y-h*.4}L{x} {y-h*1.15}L{x+w*.62} {y-h*.4}Z','#fffdf6');P(f'M{x-w*.62} {y-h*.4}L{x} {y-h*1.15}L{x-w*.1} {y-h*.4}Z','#d9cfba')
[cone(60+i*52,566,16,34) for i in range(8)]
for i in range(8):x=12+i*64;R(x-13,704,26,138,'#fffdf6');R(x-13,704,9,138,'#d9cfba');cone(x,708,24,52)
R(186,742,76,100,'#e8c98a');R(196,752,56,90,'#cbb07a');round_arch(204,762,40,80,'#4a6a4a');L('M224 768V842','#2f4a30',2.4);P('M180 742L224 718L268 742Z','#e8c98a')
[round_arch(x,756,16,34,'#5a4a44') for x in(100,328)];C(414,768,11,'#5a4a44')
R(408,520,74,322,'#fffdf6');R(408,520,24,322,'#d9cfba');R(402,614,86,9,'#e8dcc4');round_arch(430,540,34,60,'#5a4a44');P('M447 566q14 6 13 26h-26q-1 -20 13 -26Z','#c9982c');R(402,512,86,10,'#e8dcc4');[cone(x,514,18,40) for x in(412,445,478)];C(445,660,15,'#fff');C(445,660,15,'none','stroke="#5a4a44" stroke-width="2.4"');L('M445 660v-9M445 660l6 3','#2b2b33',2.4);round_arch(436,740,20,40,'#5a4a44')
Z()
# in front: path, Arab lamp market (letters say ARABICA), storks, wolf? -> people with rugs and pottery
GP('M0 842H560Q700 850 760 900H0Z','#e2cf9c','#cdb67c');[bush(x,y,18,'#4a7038','#6f9448','#a5b85a') for x,y in((570,800),(600,830),(20,850))]
person(610,890,150,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');person(668,894,146,'#e2618a','#8a5ad0','#4a3426',SKIN[2],skirt=True,arms=[(HOLD,None)],hat='straw')
rowboat(790,720,.9,'#d9362b','#fff');rowboat(840,830,1.05,'#f4b41a','#2c7fd0',-1);sail(700,560,.5);stand(484,474,.7,1,long=True);duck(750,790,1);olive(850,600,1.1);olive(780,480,.8);olive(860,460,.7);rock(850,680,24);dog(520,884,.8)
