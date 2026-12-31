# corrected copy of sao-mamede.py: chestnut trees green with closed green burrs as in July, no brown nuts, no autumn crowns, no gull in the hills
start('day',75,460)
GR='grass';SK=2
sun(160,110,42);pc(400,80,.7);pc(640,130,.55);pc(820,70,.6);pc(226,226,.7);birds((60,236,1.3),(100,262,1));birds((330,176,1.4),(420,186,1.1));pc(386,232,.6);pc(800,214,.56);birds((740,262,1.1),(700,190,1))
G(560,220,1.05,1,-8);P('M0 0Q-34 -26 -84 -18L-104 -6L-86 -4L-100 8L-80 6L-88 18Q-50 10 -14 14Z','#7a5230');P('M0 0Q34 -26 84 -18L104 -6L86 -4L100 8L80 6L88 18Q50 10 14 14Z','#94683e');E(0,4,12,20,'#5a3a22');P('M-9 20L0 38L9 20Z','#fff');C(0,-16,7,'#e6c088');P('M-3 -20L0 -30L3 -20Z','#f4b41a');Z()
f=ridge(330,46,'#8fa9b8',6,150);ridge(390,34,'#7f9f8a',9,130);[rock(x,f(x)+14,r,'#b0a99c') for x,r in((330,30),(380,26),(430,30),(520,20),(552,26),(760,28),(810,24))]
ridge(440,26,'#6f9a5a',4,120);forest(470,90,14,30,('#4a7f45','#6fa04a','#86b04f','#3f7540','#5a8f4a'),30)
pine(486,476,.72);pine(548,480,.6)
# terraces with dry stone walls, white farmhouse, orchard
GP('M0 500Q240 470 460 500T900 480V900H0Z','#a9c25a','#6f9a3f')
def sw(d,h=12):L(d,'#8f8779',h+4);L(d,'#bdb5a6',h);
for d in('M0 560Q200 530 420 556T900 540','M0 650Q240 620 470 650T900 630'):
    L(d,'#8a8274',18);L(d,'#b9b1a2',13,'stroke-dasharray="16 5"')
house(600,540,170,80,'#fffdf6','#d0613c',n=4,rows=1,band='#e8b53a',door=2);R(720,430,26,50,'#fffdf6');R(716,424,34,8,'#e8b53a');cyp(800,548,120);rt(570,548,.8)
# chestnut trees with their burrs, cows of the region
def chest(x,y,s):
    rt(x,y,s,('#3f7535','#5f9a42','#95c255'),'#6b4a34')
    for _ in range(11):a=rnd(0,6.28);q=math.sqrt(random.random())*36*s;cx,cy=x+q*math.cos(a),y-80*s+q*math.sin(a);C(cx,cy,6*s,'#b5d65a');[L(f'M{cx:.0f} {cy:.0f}l{9*s*math.cos(b):.0f} {9*s*math.sin(b):.0f}','#a5a83a',1.4) for b in(0,1,2,3,4,5)];C(cx-1.5*s,cy-1.5*s,2.2*s,'#e0f09a')
chest(110,740,1.9);chest(830,760,2);chest(330,640,1.1)
tufts(20,220,750,806,12);tufts(730,890,772,806,10)
cow(480,720,1,'#a5482a',1);cow(620,740,.95,'#8d3a22',-1)
# stream with a small stone bridge, walkers and goats
P('M380 900Q420 820 520 800T700 790L900 850V900Z','#7fcbe0');ripples(806,890,16,x0=460,x1=860);[rock(x,y,r) for x,y,r in((420,880,24),(500,818,18),(600,802,16),(720,806,18),(560,890,20),(860,860,22))]
goat(280,800,1.4);goat(200,860,1.5,1,'#efe6d6');goat(330,880,1.2,-1,'#5a4636')
person(430,790,150,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None),(DN,None)],hat='straw');G(430,690,1);R(-24,-22,18,34,'#1b6a45','rx="5"');Z()
rabbit(80,880,1.1);daisies(20,360,826,892,22);butterfly(700,690,1.2,'#f4b41a');butterfly(400,600,1,'#e2618a')
