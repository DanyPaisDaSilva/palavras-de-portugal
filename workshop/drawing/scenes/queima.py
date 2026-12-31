start('day',25,420)
sun(450,100,38);skyfill(0,150,skip=(3,),seed=4);pc(240,200,.5);pc(690,196,.5)
f=lambda x:250+abs(x-470)*.35;P('M0 420Q200 330 470 250Q700 320 900 400V560H0Z','#6fa05a');town(f,0,900,300,440,32,w0=40,w1=60)
R(400,214,150,56,'#fff7e6');P('M392 216L412 190H540L560 216Z','#c9553a');[round_arch(410+i*24,228,12,24) for i in range(6)];R(452,120,40,100,'#fff3d6');R(452,120,12,100,'#dcc49a');C(474,160,13,'#fff');L('M474 160v-8M474 160l5 3','#41608a',2.4);R(445,114,54,7,LT);R(458,86,28,30,'#fff3d6');round_arch(464,92,7,20,'#6a4a3a');round_arch(474,92,7,20,'#6a4a3a');P('M456 88Q472 62 488 88Z','#c9553a');birds((560,170,1),(380,170,.9))
balloon(80,240,.8);gull(820,240,1);balloon(660,226,.55,('#1b8a4b','#fff','#d9362b'));bunting(-10,300,460,270,24,14);bunting(440,270,910,310,24,14)
ground(440,'#a8a2ac','#8a848e');[bush(x,452,24,'#2f7a3f','#4c9c45','#86c052') for x in range(10,900,48)]
for i in range(34):person(12+i*27,506+(i%3)*5,74,pick(['#d9362b','#2c7fd0','#f4b41a','#1b8a4b','#8a5ad0','#fff','#1b1b24']),'#2d3340',pick(['#4a3426','#2b2b33','#c98a4a','#b9b4ad']),SKIN[i%3],arms=[(UP,None)] if i%4==0 else None)
R(0,516,900,9,'#d9d2c4')
# paper-flower car
G(450,690,1);E(0,8,290,22,'#000','opacity=".2"');R(-260,-120,520,110,'#f4b41a','rx="14"')
for i in range(26):
    for j in range(5):C(-250+i*20,-108+j*22+(i%2)*6,12,pick(['#f4b41a','#ffd23f','#fff','#f7c948']));
for i in range(25):C(-250+i*20.8,-124,14,pick(['#d9362b','#ff6a5a']));C(-250+i*20.8,-124,5,'#ffd23f')
for x in(-180,180):C(x,0,34,'#2b2b33');C(x,0,16,'#c9d2d8')
P('M-90 -130Q-90 -250 0 -260Q90 -250 90 -130Z','#2c7fd0');[C(90*math.cos(a),-140+118*math.sin(a),13,pick(['#fff','#8fb6ef'])) for a in [3.14+i*.24 for i in range(14)]];Z()
def stu(x,y,h,hair,skin,rib,arms=None,hat=None,sk=False):
    person(x,y,h,'#1b1b24','#1b1b24',hair,skin,skirt=sk,arms=arms);G(x,y,h/150);P('M-6 -119L0 -94L6 -119Z','#fff');P('M-2 -114h4l3 20l-5 6l-5 -6Z',rib)
    if hat:R(-14,-188,28,42,hat);E(0,-188,14,4,hat);R(-14,-156,28,7,'#fff');P('M-24 -146Q0 -138 24 -146Q24 -152 0 -151T-24 -146Z',hat)
    Z()
for x,h,sk,s,arm in((250,118,False,'#4a3426',[(UP,None),(UPR,None)]),(330,122,True,'#c98a4a',[(UP,None)]),(570,120,False,'#2b2b33',[(UPR,None)]),(650,118,True,'#6b3f22',[(UP,None),(UPR,None)])):stu(x,572,h,s,SKIN[int(x)%3],'#f4b41a',arm,'#f4b41a',sk)
stu(450,556,140,'#2b2b33',SKIN[0],'#2c7fd0',[(UP,None),(UPR,None)],'#2c7fd0')
# students in front with top hats, canes and ribbons
def cane(x,y,h,c,f=1):G(x,y,h/150,f);L('M42 -96L46 -2M42 -96Q40 -112 52 -108','#1b1b24',6);[P(f'M44 {-90+i*12}l{16+i*3} {12+i*2} -4 6 -14 -8Z',c if i%2 else '#fff') for i in range(4)];Z()
stu(150,860,240,'#5a3a22',SKIN[0],'#d9362b',[(UP,None),('M18 -108Q36 -100 42 -94',None)],'#d9362b');cane(150,860,240,'#d9362b')
stu(400,880,236,'#2b2320',SKIN[1],'#2c7fd0',[('M-18 -110Q-34 -98 -26 -78',None),(UPR,None)],'#2c7fd0',True)
stu(610,868,244,'#b06a2c',SKIN[0],'#f4b41a',[(UP,None),('M18 -108Q36 -100 42 -94',None)],'#f4b41a');cane(610,868,244,'#f4b41a')
G(275,860,1.05);P('M-44 -10L44 -26V-90L-44 -74Z','#6b3f28');P('M-44 -10L44 -26L50 -20L-38 -2Z','#fff6df');[L(f'M{30+i*4} -40Q{60+i*9} {-20+i*7} {44+i*12} {14+i*3}',c,6) for i,c in enumerate(('#d9362b','#f4b41a','#2c7fd0','#1b8a4b','#8a5ad0'))];Z()
P('M760 880Q750 780 790 750Q846 740 860 800L880 880Z','#1b1b24');P('M772 800h70v20h-70Z','#f4b41a');G(812,752,1);P('M-26 0L-16 40H16L26 0Z','#1b8a4b');[C(a,b,12,c) for a,b,c in((-22,-10,'#d9362b'),(0,-20,'#fff'),(22,-10,'#e2618a'),(-10,2,'#f4b41a'),(12,2,'#d9362b'))];Z()
dog(60,890,.9,'#fff','#8a5a36');C(510,866,16,'#f4b41a');P('M480 890Q520 850 560 890Z','#e2618a');
for _ in range(120):x,y=rnd(0,900),rnd(300,900);A(f'<rect x="{x:.0f}" y="{y:.0f}" width="9" height="6" fill="{pick(["#d9362b","#f4b41a","#2c7fd0","#1b8a4b","#e2618a","#fff","#8a5ad0"])}" transform="rotate({rnd(0,180):.0f} {x:.0f} {y:.0f})"/>')
