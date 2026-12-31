# from the photo taken from the air: pointed bastion with its casemates in front, long pale walls with grassy tops going to the bastions left and right, separate triangular outworks in the dry ditch, compact white village with red roofs, church tower and white water tower at the back, the road coming in at the lower right, ploughed fields
skyf('fall',341,300);GR='none';SK=1;GREEN=.0
fc(140,54,.6);fc(690,44,.5);lowsun(430,58,30);vee(300,84,1,9);birds((560,66,1),(590,90,.8))
ridge(132,8,'#8fa5ba',3);ridge(152,8,'#a5a595',8);R(0,166,900,734,'#c2a85e')
random.seed(7)
# land behind: scrub, small fields, woods, farmhouses
P('M0 166Q300 150 900 168V260H0Z','#a89a63')
for d,c in(('M0 196L170 186L230 214L60 236L0 238Z','#d9c07a'),('M230 190L430 180L440 206L280 214Z','#8f9f4a'),('M520 176L700 184L690 212L540 204Z','#d9bd74'),('M700 186L900 178V216L760 224Z','#9aa550'),('M0 244L150 232L120 290L0 300Z','#b0a54f'),('M760 232L900 222V300L820 296Z','#d9c07a')):P(d,c)
for y,n,x0,x1 in((172,40,0,900),(186,16,430,560),(224,14,150,330),(214,10,690,800),(292,9,0,130)):woods(y,n,5,10,5,x0,x1,('#5f7a45','#7a8a45','#c98a2f','#b5653a','#4f6a40','#a5552f'))
[cot(x,y,24,16,'#fffaf0','#c9553a') for x,y in((40,214),(66,220),(816,206),(844,212),(20,276),(48,282),(780,286))]
[house(x,y,w,h,'#fffaf0','#c9553a',n=2,rows=1) for x,y,w,h in((398,226,34,16),(436,230,26,13))];[bush(x,y,r,*c) for x,y,r,c in((388,224,8,('#c98a1f','#e8b23a','#f7d66a')),(474,226,10,('#b5552f','#dd7f35','#f5a955')))];P('M482 214Q500 206 520 214Q512 224 490 222Z','#a9cbd8')
W=('#e0c999','#b89f70','#f3e2ba');GRS='#a9ad58';GRS2='#8f9848';DT='#8f7a45';DT2='#6f6238'
def wl(x0,y0,x1,y1,h0,h1=None,lit=True,n=None):
    """wall face with stones, from its top edge down"""
    h1=h1 or h0;ps=((x0,y0),(x1,y1),(x1,y1+h1),(x0,y0+h0));poly(ps,W[0] if lit else W[1]);pbricks(ps,W[1] if lit else '#94794c',n or int(math.hypot(x1-x0,y1-y0)*max(h0,h1)/260),.6);L(f'M{x0} {y0}L{x1} {y1}',W[2],4);L(f'M{x0} {y0+h0}L{x1} {y1+h1}','#6f6238',3,'opacity=".5"')
# outer glacis and the dry ditch: a star around the star
P('M0 470L60 420L36 372L170 300L330 250L540 232L720 262L842 330L812 372L900 410V596L820 640L700 630L610 660L520 748L452 706L360 640L210 700L110 628L0 610Z','#b59a55')
P('M14 484L84 430L70 384L190 318L340 266L540 250L706 280L800 336L776 376L880 420L884 560L800 596L690 590L604 620L520 700L470 672L372 600L228 646L136 588L20 560Z',DT)
P('M20 500L90 446L200 452L330 470L430 500L520 690L604 612L690 582L800 588L880 552L880 440L770 400L640 420L520 470L300 430Z',DT2,'opacity=".55"')
with evergreen():[E(x,y,a,b,c) for x,y,a,b,c in((170,560,50,9,'#8f9f45'),(420,600,40,9,'#8f9f45'),(650,560,34,8,'#9aa54a'),(120,520,30,7,'#9aa54a'),(840,520,26,7,'#8f9f45'))]
# back bastions
poly(((560,250),(690,232),(742,268),(650,300)),GRS);wl(560,250,650,300,9,10);wl(650,300,742,268,10,9,False);poly(((250,280),(340,240),(420,262),(330,306)),GRS2);wl(250,280,330,306,9,10)
# rampart ring with grassy top: left bastion, right bastion
poly(((60,452),(134,368),(260,320),(330,372),(286,470),(250,494),(70,488)),GRS);poly(((60,452),(134,368),(170,376),(110,440),(230,446),(250,494),(70,488)),'#c9b06a');
with evergreen():E(196,412,46,17,'#7f9f45');E(196,410,36,12,'#93b050')
poly(((630,402),(720,340),(800,360),(856,420),(740,470),(700,448)),GRS);poly(((700,448),(720,430),(800,404),(856,420),(740,470)),'#c9b06a')
# plateau of the village
P('M250 372Q300 290 470 278Q640 276 730 336Q760 380 690 428L600 470L520 484L420 474L330 440Q250 420 250 372Z','#d9c79c');P('M286 456L340 440L430 472L520 486L610 470L700 430','none','stroke="#c9c4b8" stroke-width="11" stroke-linejoin="round"')
# the houses, small ones behind, larger in front
random.seed(16);H=[]
for y,n in((300,15),(318,18),(337,20),(357,21),(378,20),(400,18),(423,14),(446,8)):
    c=492;hw={300:150,318:190,337:214,357:222,378:216,400:190,423:146,446:92}[y]
    for i in range(n):H.append((c-hw+2*hw*(i+.5)/n+rnd(-4,4),y+rnd(-5,5)))
def hs(x,y):
    s=.72+(y-300)/330;w=rnd(20,29)*s;h=rnd(12,16)*s;c=pick(('#fffdf6','#fffdf6','#fbf0da','#f0d9a5'));R(x-w/2,y-h,w,h,c);R(x-w/2,y-h,w*.22,h,'#8a6a5a','opacity=".25"');f=pick(('#c9502f','#d9683c','#b5482c','#d95f38'));P(f'M{x-w/2-2} {y-h+1}L{x-w*.28} {y-h-w*.34}H{x+w*.28}L{x+w/2+2} {y-h+1}Z',f);P(f'M{x-w/2-2} {y-h+1}L{x-w*.28} {y-h-w*.34}H{x-w*.08}L{x-w*.22} {y-h+1}Z','#000','opacity=".18"');[R(x+a*w-1.8,y-h*.62,3.6*s,5*s,'#4a5a7a') for a in(-.12,.24)]
for x,y in sorted(H,key=lambda t:t[1]):
    if not(500<x<560 and 282<y<322 or 292<x<344 and 392<y<440 or 436<x<476 and 372<y<392):hs(x,y)
for x,y,r,h in((300,420,16,'g'),(322,432,17,'o'),(312,404,13,'g'),(456,384,9,'o'),(560,330,12,'g'),(580,324,11,'r'),(604,398,8,'o'),(388,360,8,'r'),(660,372,9,'o')):bush(x,y,r,*{'g':('#c98a1f','#e8b23a','#f7d66a'),'o':('#b5552f','#dd7f35','#f5a955'),'r':('#8f2f28','#c4452f','#e8764a')}[h])
[cyp(x,320,34) for x in(546,556,566,576)]
G(520,322,1);R(-9,-62,18,62,'#e0c48f');R(-9,-62,6,62,'#b59a64');R(-12,-44,24,4,'#f3e2ba');R(-12,-64,24,5,'#f3e2ba');round_arch(-5,-58,10,13,'#4a3a30');P('M-10 -64Q0 -84 10 -64Z','#cfae72');cross(0,-74,.42);Z()
G(594,320,1);P('M-8 0L-6 -40H6L8 0Z','#fff');P('M-8 0L-6 -40H-2L-3 0Z','#cfd3d6');P('M-12 -40H12L10 -60H-10Z','#fff');P('M-12 -40H-4L-4 -60H-10Z','#cfd3d6');R(-12,-62,24,4,'#c9553a');Z()
# long walls of the rampart: left curtain, right curtain
poly(((262,424),(300,440),(440,484),(430,500),(286,470)),'#c9b46a');poly(((590,486),(700,430),(724,446),(610,508)),'#c9b46a')
wl(56,462,248,474,26,28,True);wl(248,474,300,452,28,26,False);wl(300,452,436,498,26,28)
wl(604,500,700,446,28,24,False);wl(700,446,752,468,24,26);wl(752,468,858,424,26,20,False)
# the pointed bastion in front, with the low casemates inside
poly(((404,492),(470,468),(566,466),(634,508),(610,560),(512,628),(420,560),(386,532)),GRS);poly(((404,492),(470,468),(566,466),(634,508),(628,522),(560,482),(474,484),(412,506)),GRS2);[L(d,'#7f7a40',3,'opacity=".7"') for d in('M418 530L510 596L602 534','M430 518L510 576L590 522')]
poly(((444,506),(480,484),(556,484),(584,512),(560,548),(486,562)),'#8a8578');[L(f'M{454+i*17} {506-(i%2)*3}L{486+i*13} {550-i*2}','#c9c3b5',5) for i in range(7)];L('M444 506L480 484L556 484L584 512L560 548L486 562Z','#e0c999',5);[R(470+i*20,492,8,10,'#4a4038') for i in range(5)]
wl(386,532,512,628,34,44);wl(512,628,640,508,44,32,False);[(R(x-4,y,8,7,W[2])) for x,y in((416,551),(446,574),(476,597),(544,594),(574,566),(604,538))]
# triangular outworks standing alone in the ditch
poly(((150,556),(258,520),(318,560),(176,606)),GRS);wl(176,606,318,560,24,20);wl(150,556,176,606,10,24,False)
poly(((640,540),(716,484),(836,552),(824,566),(652,556)),GRS);wl(640,540,836,556,20,24);poly(((690,512),(722,490),(780,520),(772,530)),'#c9b06a');wl(690,512,778,526,12,14)
poly(((40,388),(112,396),(92,420),(24,410)),GRS);wl(24,410,92,420,14,14);wl(92,420,112,396,14,8,False)
# fields in front: ploughed earth, stubble, the first green
P('M0 624L110 640L216 712L360 652L450 716L520 760L470 900H0Z','#b98f52');P('M0 624L110 640L216 712L120 900H0Z','#9fae4c');[L(f'M{-10+i*24} {900}Q{60+i*17} {760} {90+i*12} {646+i*7}','#84943c',3,'opacity=".7"') for i in range(8)]
[L(f'M{140+i*32} 900Q{230+i*24} {790} {250+i*22} {704-min(i,5)*9+max(0,i-5)*22}','#8f6636',4.5,'opacity=".75"') for i in range(11)]
P('M640 660L900 606V900H700Z','#d9b866');[L(f'M{690+i*32} 900Q{668+i*30} {770} {660+i*28} {668-i*6}','#b5914a',3.6,'opacity=".75"') for i in range(9)]
# the road with its row of yellow trees goes through the ditch into the village
L('M590 900Q606 790 640 716Q660 660 640 604Q622 560 638 506Q646 480 632 460','#8a857a',30);L('M590 900Q606 790 640 716Q660 660 640 604Q622 560 638 506Q646 480 632 460','#c9c4b8',24);L('M590 900Q606 790 640 716Q660 660 640 604','#fff',2.6,'stroke-dasharray="12 12"')
L('M596 474L630 463L700 430','#c9c4b8',11);C(632,461,14.500,'#c9c4b8')
for x,y,s,h in((560,888,.62,'gold'),(568,822,.56,'orange'),(584,764,.48,'gold'),(662,856,.6,'red'),(670,792,.52,'gold')):ft(x,y,s,h)
def car(x,y,c,s=1,a=0):G(x,y,s,1,a);R(-9,-16,18,32,c,'rx="5"');R(-7,-8,14,8,'#a9d5e2','rx="2"');R(-7,6,14,5,'#a9d5e2','rx="2"');Z()
car(628,770,'#d9362b',1,12);car(646,668,'#2c7fd0',.8,2)
oak(462,884,.86);basket(414,892,.7,'chestnuts')
# work in the fields: red tractor ploughing, flock with shepherd, walkers on the hill
G(330,812,1.05);E(0,2,48,7,'#000','opacity=".22"');R(-20,-44,50,26,'#c9452f');R(-24,-74,32,34,'#2f3a44');R(-20,-70,24,22,'#a9d5e2');C(-16,-14,18,'#2b2b30');C(-16,-14,7,'#e8c667');C(26,-9,11,'#2b2b30');C(26,-9,4.500,'#e8c667');L('M22 -44v-16','#2f3a44',4);L('M-34 -14L-62 -6','#5d6268',5);[P(f'M{-70+i*14} -10l12 -4l-2 16q-8 2 -14 -2Z','#8d939b') for i in range(3)];Z()
[gull(x,y,.01) for x,y in()];[stand(x,y,.8,f,long=True) for x,y,f in((226,846,1),(262,872,-1))]
for x,y,s,f in((40,760,.72,1),(88,744,.7,-1),(130,772,.76,1),(60,800,.8,-1),(118,816,.84,1),(30,846,.86,1)):sheep(x,y,s,f)
person(176,800,104,'#6b4a30','#4a4038','#b9b4ad',SKIN[1],arms=[(FWL,None),(HOLDR,None)],hat='wide',neck='#c9452f');L('M142 726L138 804','#8d5a36',4)
GP('M690 900Q760 826 900 822V900Z','#a9ad58','#8a8a40');litter(700,890,860,896,12,1.6);person(752,892,150,'#c9452f','#3a4a5e','#8a5a2c',SKIN[0],neck='#e8b23a',hat='wool',hatc='#2f6a8f',arms=[(HOLD,None),(UP,None)]);person(828,896,158,'#e0a83a','#4a3f38','#4a3426',SKIN[1],neck='#2f6a8f',hat='flat',arms=[(HIP,None),(UPR,None)]);bush(884,860,20,'#b5552f','#dd7f35','#f5a955')
blowing(3,640,690,700,740,1)
