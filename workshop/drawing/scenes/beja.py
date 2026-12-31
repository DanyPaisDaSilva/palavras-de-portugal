start('day',101,560)
GR='grass';SK=2
sun(140,110,44);skyfill(0,150,skip=(0,3),seed=4);birds((640,190,1.2),(680,214,1),(250,230,1));pc(760,250,.6);pc(90,280,.55)
ridge(500,8,'#c9c27a',3);town(lambda x:470,0,330,500,560,22,wall=['#fffdf6','#fff'],roof='#d5623f',w0=30,w1=46,h0=26,h1=38)
house(-20,570,150,110,'#fffdf6','#d5623f',n=3,rows=2,band='#e8b53a')
# the marble keep, 40 metres: wide body, balcony with pointed teeth, smaller upper tower with a crown of teeth (from photos)
W=('#e4d6bb','#bfa982','#faf0dc');D=('#a08c70','#7a684e','#bda88a')
def teeth(x0,x1,y,n,h=26,c=W):
    w=(x1-x0)/(n*1.55-.55)
    for i in range(n):a=x0+i*w*1.55;P(f'M{a:.1f} {y}V{y-h*.6:.1f}L{a+w/2:.1f} {y-h:.1f}L{a+w:.1f} {y-h*.6:.1f}V{y}Z',c[0]);P(f'M{a:.1f} {y}V{y-h*.6:.1f}L{a+w/2:.1f} {y-h:.1f}V{y}Z',c[1],'opacity=".55"')
P('M340 620L352 250H548L560 620Z',W[0]);P('M340 620L352 250H410L404 620Z',W[1]);pbricks([(410,612),(414,254),(546,254),(556,612)],W,46,.5);pbricks([(346,612),(354,254),(408,254),(402,612)],('#bfa982','#9c875f','#d6c39c'),20,.6)
[P(f'M{x} {y}q14 30 4 80q-16 -10 -18 -40Z','#d99a4a','opacity=".45"') for x,y in((500,270),(520,420),(430,300))]
for i in range(11):x=330+i*22.4;P(f'M{x} 236h13l-3 22h-7Z',W[1])
R(326,206,248,32,W[0]);R(326,206,70,32,W[1]);R(322,202,256,8,W[2]);teeth(328,572,204,11,26)
P('M378 202L382 92H518L522 202Z',W[0]);P('M378 202L382 92H424L422 202Z',W[1]);pbricks([(426,198),(428,96),(516,96),(519,198)],W,14,.5);R(374,84,152,11,W[2]);teeth(376,524,86,7,28);round_arch(462,130,24,42,'#4a3a30');round_arch(396,136,14,30,'#4a3a30')
R(446,300,18,52,'#fffaf0');R(464,300,18,52,'#fffaf0');round_arch(447,304,15,46,'#4a3a30');round_arch(466,304,15,46,'#4a3a30')
R(438,424,54,10,W[2]);P('M442 434h46l-8 16h-30Z',W[1]);R(442,390,46,34,W[0]);round_arch(456,394,18,28,'#4a3a30');teeth(440,490,390,4,12);R(462,520,8,36,'#4a3a30')
L('M450 62V8','#4c3a30',4);P('M452 10q18 -8 34 1t34 0v32q-18 8 -34 0t-34 -1Z','#d9362b');P('M452 10q10 -4 14 -2v32q-6 -2 -14 0Z','#1b8a4b')
# dark castle walls with pointed teeth, gate, ivy
poly([(560,620),(560,470),(900,430),(900,620)],D[0]);pbricks([(560,620),(560,470),(900,430),(900,620)],D,70,.7)
for i in range(11):x=566+i*30.5;y=470-(x-560)*.118;P(f'M{x} {y+4}V{y-16}L{x+9} {y-28}L{x+18} {y-18}V{y+2}Z',D[0]);P(f'M{x} {y+4}V{y-16}L{x+9} {y-28}V{y+3}Z',D[1])
mas(700,620,92,230,D,.3,30);teeth(698,794,392,5,24,D);round_arch(726,540,40,80,'#4a2f22');[L(f'M{734+i*12} 552V620','#6b4a34',2) for i in range(3)]
poly([(130,620),(130,540),(344,520),(344,620)],D[0]);pbricks([(130,620),(130,540),(344,520),(344,620)],D,34,.7);[P(f'M{x} {542-(x-130)*.095}V{520-(x-130)*.095}L{x+9} {510-(x-130)*.095}L{x+18} {519-(x-130)*.095}V{540-(x-130)*.095}Z',D[0]) for x in range(134,340,30)]
[C(rnd(820,900),rnd(470,600),rnd(10,20),pick(['#3a7a3f','#5a9a4b','#7ab05a'])) for _ in range(40)]
# garden: lawn, olive trees, path, flower beds, people
ground(612,'#9cc25a','#5f943a');GP('M700 620H790L880 900H440Q600 740 700 620Z','#e8d8b0','#d6bf8c')
for x,y,s in((70,700,1.3),(230,680,1.1),(60,860,1.5),(400,700,1)):olive(x,y,s)
[E(x,y,54,15,c) for x,y,c in((330,800,'#5a9a3a'),(200,770,'#5a9a3a'))];daisies(285,375,790,808,22,('#d9362b','#ff8a7a','#f4b41a'));daisies(155,245,760,778,20,('#8a5ad0','#fff','#e2618a'));tufts(0,460,640,890,30)
person(600,830,170,'#e2618a','#fff','#4a3426',SKIN[0],skirt=True,arms=[(UPR,None),(HOLDR,None)],hat='straw');person(670,834,120,'#f4b41a','#2c7fd0','#6b3f22',SKIN[1],arms=[(UP,None)]);person(780,850,170,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(FW,None)],hat='wide',vest='#4a3a30');L('M834 736L842 850','#8d5a36',6);cat(520,870,1);stand(256,512,.7,1,long=True);pigeon(450,884,1.1);pigeon(400,862,1,-1);dog(860,886,.8)
