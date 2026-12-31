# from the photo: the wide U-shaped valley seen lengthwise from its upper end; brown-ochre slopes with low scrub and many rocks, stream bed with pale stones along the bottom, thin road winding down the right slope, blue hills in the gap, big white clouds
skyf('blue' if 0 else 'fall',351,360);GR='none';SK=2;GREEN=.0
# big clouds like towers
def cum(x,y,s,seed):
    r=random.Random(seed);b=[(r.uniform(-1,1),r.uniform(-.55,.1)) for _ in range(13)];G(x,y,s)
    for a,c in b:C(a*100,c*52*(1.25-abs(a))+12,30*(1.25-abs(a)*.6),'#c5d3dd')
    R(-128,4,256,30,'#c5d3dd','rx="15"')
    for a,c in b:C(a*100+4,c*52*(1.25-abs(a)),27*(1.25-abs(a)*.6),'#fff')
    R(-122,-2,248,24,'#fff','rx="12"');Z()
cum(130,92,1.15,3);cum(430,112,1.05,8);cum(770,86,1.12,5);cum(300,190,.6,9);cum(612,196,.62,12);lowsun(560,34,22);blowing(4,800,884,24,112,1.3);vee(690,56,.95,7);birds((300,60,1),(330,80,.8),(590,120,.9))
# blue hills in the gap
ridge(262,12,'#7fa5c4',3,to=480);P('M290 300Q400 256 520 282T640 300V460H290Z','#6b93b5');P('M330 340Q430 300 560 330V460H330Z','#8fa58f')
# valley floor
GP('M300 380Q450 340 600 380L760 900H120Z','#c9b45a','#8f7f3a')
# far spurs, then the two big curved sides
GP('M0 236Q90 226 190 262Q300 300 372 344Q420 380 446 404Q380 480 300 520L0 640Z','#a5764a','#8a6a40');GP('M900 214Q800 236 720 286Q620 318 540 330Q500 350 472 396Q520 470 620 520L900 640Z','#b5834a','#94733f')
P('M0 236Q90 226 190 262Q300 300 372 344Q300 320 210 300Q100 270 0 276Z','#7f5a3c','opacity=".55"');P('M900 214Q800 236 720 286Q650 308 600 318Q720 316 800 276Q850 250 900 246Z','#d9a55a','opacity=".7"')
def side(d,a,b):GP(d,a,b)
side('M0 330Q120 330 230 420Q330 500 392 560Q420 600 418 640Q360 760 180 900H0Z','#a5693f','#7f5a34');side('M900 330Q800 340 700 420Q600 500 512 548Q476 580 470 640Q520 760 640 900H900Z','#b98a3f','#8a6d35')
P('M0 330Q120 330 230 420Q330 500 392 560Q300 520 210 480Q100 430 0 430Z','#c4824a','opacity=".6"');P('M900 330Q800 340 700 420Q600 500 512 548Q640 510 740 460Q830 420 900 420Z','#dba950','opacity=".75"')
P('M0 560Q140 560 250 640Q330 700 350 740Q290 810 180 900H0Z','#8f5636','opacity=".65"');P('M900 560Q780 580 680 650Q600 700 560 760Q600 850 640 900H900Z','#a57a38','opacity=".6"')
# stream bed winding along the bottom, pale stones and thin water
P('M452 404Q430 440 452 480Q478 530 440 590Q410 640 452 700Q500 770 440 900H560Q590 780 520 700Q470 640 494 590Q520 530 486 480Q462 440 470 404Z','#d6cbb5');P('M458 404Q440 440 462 480Q488 530 454 590Q430 640 474 700Q526 780 480 900H528Q560 780 498 700Q452 640 476 590Q504 530 474 480Q452 440 464 404Z','#6fa5bd');random.seed(11)
for t in range(70):
    q=(t+.5)/70;y=410+490*q**1.25;c=462+16*math.sin((y-404)/62)+22*math.sin((y-600)/95)*q;w=(8+58*q);x=c+rnd(-1,1)*w*1.25;rock(x,y+6,rnd(3,7)*(.6+2.2*q),pick(('#ece4d4','#d9d0bf','#c2b8a5','#f3eee2')))
ripples(700,890,9,'#e4f4f7',x0=478,x1=520)
# scrub and rocks on the slopes: heather brown, broom gold, a few small birches
def inside(x,y):
    if x<446:return y>330+max(0,x-60)*.62+rnd(0,20) and x<392-max(0,y-600)*.52
    return y>330+max(0,840-x)*.62+rnd(0,20) and x>520+max(0,y-600)*.42
pts=[]
while len(pts)<235:
    x,y=rnd(0,900),rnd(340,880)
    if inside(x,y):pts.append((x,y))
for x,y in sorted(pts,key=lambda p:p[1]):
    k=.45+1.15*(y-340)/540
    if random.random()<.46:rock(x,y,rnd(7,15)*k,pick(('#c9c0b0','#b0a595','#9a8f80','#dcd4c5')))
    else:bush(x,y,rnd(7,13)*k,*pick([('#8f4a2c','#b5653a','#d9853a'),('#a5752a','#c99a35','#e8c25a'),('#7a4a4a','#9a605a','#b9807a'),('#6f6a35','#8f8a45','#b0aa5a'),('#a5452f','#c9653a','#e88f55')]))
for _ in range(60):
    s_=random.random()<.5;x=rnd(0,340) if s_ else rnd(560,900);y=(250+x*.34 if s_ else 236+(900-x)*.3)+rnd(8,66);rock(x,y,rnd(4,9),pick(('#c9c0b0','#b0a595','#d6cdbd')))
# the road down the right slope, with a bend, a wall of stones and a small red car
RD='M474 404Q520 414 560 446Q590 474 636 480Q664 486 650 508Q640 526 676 548Q740 588 772 640Q800 690 900 720';L(RD,'#6f6250',17);L(RD,'#cfc8bb',12);L('M650 508Q640 526 676 548Q740 588 772 640Q800 690 900 720','#fff',1.8,'stroke-dasharray="9 9"');P('M650 520L700 566L690 600L640 560Z','#e6dcc5','opacity=".0"');[rock(x,y,6,'#e6dcc5') for x,y in((622,498),(634,514),(646,532),(664,554),(690,574),(714,592),(736,616),(752,640),(766,664),(788,690),(818,712))]
G(716,574,.95,1,34);R(-15,-13,30,12,'#d9362b','rx="4"');P('M-9 -13L-5 -21H6L11 -13Z','#a9d5e2');C(-8,-1,4,'#2b2b30');C(8,-1,4,'#2b2b30');Z();G(566,446,.6,1,24);R(-15,-13,30,12,'#2c7fd0','rx="4"');P('M-9 -13L-5 -21H6L11 -13Z','#fff');C(-8,-1,4,'#2b2b30');C(8,-1,4,'#2b2b30');Z()
# low cloud in the valley, eagle, flock on the way down
mist(420,392,190,.55);mist(560,372,130,.4);mist(170,420,150,.3)
def eagle(x,y,s,f=1):G(x,y,s,f,-8);P('M0 0Q-34 -26 -84 -18L-104 -6L-86 -4L-100 8L-80 6L-88 18Q-50 10 -14 14Z','#7a5230');P('M0 0Q34 -26 84 -18L104 -6L86 -4L100 8L80 6L88 18Q50 10 14 14Z','#94683e');E(0,4,12,20,'#5a3a22');P('M-9 20L0 38L9 20Z','#e6d5b0');C(0,-16,7,'#e6c088');Z()
eagle(486,246,.5)
hut=lambda x,y,s:(G(x,y,s),R(-52,-48,104,50,'#a59d90'),bricks(-48,-44,96,42,16,'#7a7266'),P('M-66 -42L-36 -98H36L66 -42Z','#b5854a'),[L(f'M{-62+i*11.3} -43L{-36+i*6.6} -96','#8f6430',2.4) for i in range(12)],R(-12,-36,24,38,'#4a3426'),Z())
hut(150,560,.8);smoke(168,480,70,12,.5,'#fff',2);hut(806,506,.62)
def birch(x,y,s,c):
    G(x,y,s);P('M-5 0Q-3 -70 -2 -150H3Q3 -70 6 0Z','#f0ebdf');[L(f'M-4 {-14-i*17}h6','#5a5048',2.4) for i in range(8)];Z();[bush(x+a*s,y-b*s,r*s,*c) for a,b,r in((-18,112,24),(20,122,26),(0,156,28),(4,96,20))]
birch(76,590,.62,('#c98a1f','#e8b23a','#f7d66a'));birch(230,574,.5,('#b5652f','#dd8a35','#f5b955'));birch(872,628,.7,('#c98a1f','#e8b23a','#f7d66a'))
for x,y,s,f in((300,640,.62,1),(344,654,.66,1),(258,650,.64,1),(312,680,.74,1),(262,692,.76,1),(362,692,.74,1)):sheep(x,y,s,f)
person(212,704,112,'#6b4a30','#4a4038','#b9b4ad',SKIN[1],arms=[(HOLD,None),(FW,None)],hat='wide',neck='#c9452f');L('M250 628L258 706','#8d5a36',4)
# our place above the valley: rock, golden grass, ferns, mushrooms; two walkers seen from behind with rucksacks, and a goat
GP('M0 900V800Q110 760 230 800Q330 836 440 872L460 900Z','#b5933f','#7f6428');GP('M900 900V770Q780 760 700 810Q620 856 560 900Z','#c29f45','#7f6428')
P('M560 900Q570 850 640 836Q730 812 800 838Q850 862 850 900Z','#b8b0a2');P('M560 900Q570 850 640 836Q612 860 620 900Z','#918a7d');P('M640 836Q730 812 800 838Q740 836 690 848Q660 850 640 836Z','#dad3c6');[E(x,y,a,b,c) for x,y,a,b,c in((680,868,14,6,'#d9c25a'),(740,860,10,5,'#c9a53f'),(790,876,13,6,'#e6e0cd'),(640,884,10,5,'#a5ad5a'))]
def pack(x,y,h,c,cd):G(x,y,h/150);R(-20,-116,40,46,c,'rx="9"');R(-14,-96,28,20,cd,'rx="5"');R(-22,-124,44,10,'#e8c667','rx="5"');L('M-14 -116V-108M14 -116V-108',cd,4);Z()
back(676,850,176,'#c9452f','#3a4a5e','#8a5a2c',arms=[('M-19 -110Q-30 -92 -26 -72',None),('M18 -110Q38 -118 52 -134',None)],bun=True);pack(676,850,176,'#2f6a8f','#234f6b');P('M660 706Q676 716 692 706L693 715Q676 726 659 715Z','#e8b23a')
back(766,852,188,'#3f7a52','#4a3f38','#4a3426',SKIN[1],arms=[('M-19 -110Q-28 -92 -20 -74',None),('M19 -110Q34 -100 36 -78',None)],hat='flat');pack(766,852,188,'#d9822b','#a5602a');L('M814 754L826 856','#8d5a36',4.4)
goat(128,846,1.15,1,'#8a6248');goat(48,826,.85,1,'#c9b8a0')
def fern(x,y,s,a=0,c=('#b5652f','#d9853a')):
    G(x,y,s,1,a);L('M0 0Q-4 -50 0 -100','#8f4a2c',3)
    for i in range(9):b=-12-i*10;w=36-i*3.4;[P(f'M0 {b}Q{q*w*.5:.0f} {b-12} {q*w:.0f} {b-6}Q{q*w*.5:.0f} {b} 0 {b+5}Z',c[(i+(q>0))%2]) for q in(-1,1)]
    Z()
[fern(x,y,s,a) for x,y,s,a in((214,894,.9,-20),(248,898,1,10),(872,896,1.05,-10),(8,890,.9,14),(898,880,.8,10))]
tufts(0,420,850,896,30,('#d9b04a','#e8c667','#b5853a'));tufts(560,900,880,898,14,('#d9b04a','#e8c667','#b5853a'));shroom(306,886,1.25);shroom(342,894,.95,'#c98f4a');robin(620,834,1.05,-1);litter(20,420,840,896,8,1.4)
