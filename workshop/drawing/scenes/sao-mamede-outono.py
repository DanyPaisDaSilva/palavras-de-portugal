# from the photo: view from high in the serra; jagged rock with yellow and orange lichen at the left, a pine leaning out beside it, the pale reservoir between wooded hills, reddish fields, blue ridges, big clouds
skyf('rainy',671,330);GR='grass';SK=2;FALL=False
# heavy autumn clouds with blue gaps
def cl(x,y,w,h,a='#f4f1ea',b='#b9c4cd'):
    r=random.Random(int(x*7+y));n=int(w/26)
    R(x-w*.47,y+h*.1,w*.94,h*.46,b,f'rx="{h*.2:.0f}"')
    for i in range(n):t=(i+.5)/n;k=math.sin(math.pi*t)**.6;C(x+w*(t-.5),y+h*.16,h*(.24+.38*k)*r.uniform(.85,1.1),b)
    R(x-w*.45,y,w*.92,h*.34,a,f'rx="{h*.17:.0f}"')
    for i in range(n):t=(i+.5)/n;k=math.sin(math.pi*t)**.6;C(x+w*(t-.5)+4,y-h*.02,h*(.2+.38*k)*r.uniform(.85,1.1),a)
i='dk';A(f'<defs><linearGradient id="dk" x2="0" y2="1"><stop offset="0" stop-color="#3f7396" stop-opacity=".75"/><stop offset="1" stop-color="#3f7396" stop-opacity="0"/></linearGradient></defs>');R(0,0,900,210,'url(#dk)')
cl(480,44,360,66,'#dfe3e4','#9fb0bd');cl(800,58,300,84,'#f8f5ee','#b5c2cc');cl(250,40,210,60,'#eceae4','#aab8c3');cl(620,150,330,70);cl(300,128,250,56,'#e6e8e6','#a9b7c2');cl(860,190,240,58,'#e9e9e4','#aebbc4');cl(420,224,320,48,'#fbf6ea','#c2cbd0');cl(730,250,300,40,'#f8f2e4','#bcc7cf')
lowsun(548,96,24);vee(690,106,1,9);birds((470,176,1),(500,196,.8),(396,176,.9))
G(812,128,.62,1,8);P('M0 0Q-34 -26 -84 -18L-104 -6L-86 -4L-100 8L-80 6L-88 18Q-50 10 -14 14Z','#6b452a');P('M0 0Q34 -26 84 -18L104 -6L86 -4L100 8L80 6L88 18Q50 10 14 14Z','#8a5f38');P('M-70 -12Q-30 -20 0 -2Q34 -20 74 -12Q34 -8 0 6Q-34 -8 -70 -12Z','#c99a66');E(0,4,11,19,'#5a3a22');P('M-9 18L0 34L9 18Z','#fff');C(0,-15,6.5,'#e6c088');Z()
# blue distance and ridges
P('M0 282H900V420H0Z','#8fb0c6');P('M0 292H900V420H0Z','#7d9fb5')
ridge(306,9,'#6f93a3',3,110);ridge(322,14,'#6a8a8a',5,120);[C(rnd(200,900),rnd(320,336),rnd(4,8),pick(('#7f9a80','#a5955a','#b58a4a','#6f8f7a'))) for _ in range(90)]
P('M200 352Q300 296 380 322Q440 340 500 330Q560 296 620 306Q700 326 760 340Q830 322 900 318V460H200Z','#6f8a5f');[C(rnd(210,900),rnd(338,372),rnd(5,10),pick(('#5f7d4f','#4f6f4a','#b5853a','#c98f3a','#a5653a','#7a8f4a'))) for _ in range(240)]
# valley floor with patchwork
P('M200 366H900V700H200Z','#a39f5a')
def field(ps,c,rows=0,c2=None,n=7):
    k=len(o);poly(ps,c);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z'
    if rows:
        A(f'<clipPath id="fd{k}"><path d="{d}"/></clipPath><g clip-path="url(#fd{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys);sp=(y1-y0)/n
        for i in range(n+2):
            y=y0+i*sp
            if rows==1:L(f'M{x0} {y:.1f}L{x1} {y+sp*.8:.1f}',c2,sp*.36)
            else:
                m=int((x1-x0)/(sp*.55))
                for q in range(m):x=x0+(x1-x0)*(q+.5)/m;C(x,y+sp*.8*q/m,sp*.33,pick(c2))
        Z()
VR=('#c4522f','#d9803a','#e0a83a','#a5382f','#e8b84a');VY=('#e0b84a','#d9a53a','#efcf6a','#c98a2f')
field([(640,372),(780,366),(900,384),(900,412),(720,408)],'#b5694a',1,'#9a543a',5);field([(740,356),(860,352),(900,362),(900,376),(800,370)],'#c9b36a',1,'#a5a04f',4)
field([(520,366),(620,362),(640,384),(540,392)],'#c98f62',1,'#b0744a',4)
[C(rnd(420,900),y+rnd(-9,9),rnd(6,11),pick(('#5f7d45','#4f6f3f','#c98a2f','#b5653a','#d9a53f','#7f9450'))) for y in(394,418,436) for _ in range(46)]
field([(700,428),(900,424),(900,470),(730,474)],'#b0583a',1,'#94452d',6)
# the reservoir with its pointed bays
LK='M446 432Q470 420 512 422L560 414Q600 408 640 414L668 420L640 430L676 436L716 446L742 462L728 484L698 474L684 456L640 448L600 452L560 446L520 462L486 456L500 444Z'
P(LK,'#8a7a5a','transform="translate(0 4)"');i=f'lk{len(o)}';A(f'<defs>{grad(i,(0,"#eef2f0"),(1,"#a9c9d6"))}</defs>');P(LK,f'url(#{i})');[L(d,'#fff',2,'opacity=".9"') for d in('M530 432q14 -4 28 0t28 0','M600 426q12 -4 24 0','M700 460q10 -4 20 0','M520 448q8 -3 16 0')]
R(554,399,11,17,'#f3eee0');R(554,399,4,17,'#c9c3b4');P('M552 399L559.5 392L567 399Z','#cf5a3a');L('M565 414L584 410','#e9e4d6',2.6)
# wooded hills in front of the water: chestnut and oak in all colours, cork oak and pine green
AU=('#c98a2f','#d9a53f','#b5653a','#a5552f','#e0b84a','#c4722f','#6f8a4a','#5a7540','#8f9a45')
def hill(d,c,x0,x1,y0,y1,n,r0,r1,cs=AU):
    k=len(o);P(d,c);A(f'<clipPath id="hh{k}"><path d="{d}"/></clipPath><g clip-path="url(#hh{k})">')
    for y in sorted(rnd(y0,y1) for _ in range(n)):q=rnd(r0,r1)*(.7+.5*(y-y0)/(y1-y0));x=rnd(x0,x1);cc=pick(cs);C(x,y,q,cc);C(x+q*.28,y-q*.32,q*.5,'#fff','opacity=".2"')
    Z()
hill('M200 440Q330 420 430 446Q520 470 590 500Q480 540 200 540Z','#7a8a48',210,600,436,540,190,8,13);hill('M560 476Q640 462 700 486Q780 474 900 490V540H600Z','#8a9048',560,900,474,540,130,8,13)
field([(330,520),(470,500),(560,520),(540,562),(360,566)],'#b9694a',1,'#9a4f35',6);field([(560,516),(720,500),(800,520),(780,566),(560,572)],'#c9a45a',2,VR,7);field([(800,508),(900,500),(900,560),(790,560)],'#b5a04f',2,VY,6)
for x,y,w in((690,498,34),(850,494,30),(470,494,28),(388,574,34)):cot(x,y,w,20,'#fffaf0','#cf5a3a')
smoke(858,470,60,14,.6);cyp(884,500,34);cyp(500,498,30)
hill('M240 570Q420 548 560 580Q700 556 900 572V680H240Z','#8a8a45',240,900,566,672,210,11,17)
field([(560,590),(760,582),(800,612),(600,626)],'#c9a45a',2,VR,5);mist(700,452,150,.35);mist(420,482,160,.4);mist(640,560,220,.32)
house(652,600,62,26,'#fffdf6','#cf5a3a',n=3,rows=1);house(836,612,50,24,'#fffaf0','#cf5a3a',n=2,rows=1)
# ---- the rock at the left with lichen
RK='M0 0H34L58 26L70 60L46 92L28 112L52 142L66 196L92 214L118 236L150 250L186 262L214 268L238 300L246 350L240 402L262 430L304 446L330 470L372 486L440 500L492 532L520 580L528 640L560 700V760H0Z'
k=len(o);P(RK,'#8f8a90');A(f'<clipPath id="sr{k}"><path d="{RK}"/></clipPath><g clip-path="url(#sr{k})">')
random.seed(12)
for y in range(-10,760,34):
    for x in range(-20,570,40):
        a,b=x+rnd(-14,14),y+rnd(-12,12);w=rnd(30,58);h=rnd(30,62);c=pick(('#a59fa5','#7a747c','#bdb7b8','#8a7f80','#6a636c','#9a8d88','#b0a59c'));P(f'M{a:.0f} {b:.0f}l{w*.5:.0f} {-h*.24:.0f}l{w*.5:.0f} {h*.3:.0f}l{-w*.12:.0f} {h*.6:.0f}l{-w*.55:.0f} {h*.24:.0f}l{-w*.4:.0f} {-h*.4:.0f}Z',c,'opacity=".9"')
        if random.random()<.5:L(f'M{a:.0f} {b:.0f}l{w*.3:.0f} {h*.4:.0f}l{-w*.1:.0f} {h*.45:.0f}','#4a444c',2.6,'opacity=".7"')
for _ in range(120):
    x,y=rnd(0,500),rnd(0,690);c=pick(('#e0b63a','#d9952f','#c96f2a','#cdc25a','#e8c94f','#b5552a'));[C(x+rnd(-12,12),y+rnd(-9,9),rnd(2,7),c) for _ in range(5)]
for d in('M66 196Q60 280 110 330T130 470','M186 262Q170 330 200 400','M0 470Q90 440 180 470T330 470','M240 402Q200 420 190 460','M330 470Q340 560 320 640','M440 500Q430 570 450 640'):L(d,'#3f3a42',5,'opacity=".6"')
P('M0 640Q100 590 200 620Q330 660 560 690V760H0Z','#6a636c','opacity=".35"')
Z()
# yellow grass and rust heather on the ledge
def grass(x0,x1,y,n,h,cs=('#d9b23a','#c99a2f','#e8cf6a','#b5852f')):
    for _ in range(n):x=rnd(x0,x1);q=rnd(-14,14);b=y(x) if callable(y) else y;L(f'M{x:.0f} {b+rnd(-3,5):.0f}q{q*.3:.0f} {-h*.6:.0f} {q:.0f} {-h*rnd(.7,1.2):.0f}',pick(cs),2.8)
P('M150 470Q220 452 300 466L372 488Q420 500 440 510Q330 520 240 506Q170 500 150 470Z','#c9a53f');grass(150,430,lambda x:474+(x-150)*.12,120,34);grass(160,440,lambda x:496+(x-150)*.06,60,26)
for x,y,q in((40,512,20),(84,520,24),(130,528,20),(20,548,24),(470,536,14),(492,556,12)):bush(x,y,q,'#8f4a2f','#b5653a','#d98a4a')
for x,y,q in((180,540,15),(210,548,18),(60,556,18)):bush(x,y,q,'#7a4a6a','#a5628a','#c98ab0')
[rock(x,y,q,c) for x,y,q,c in((470,560,22,'#bdb7b8'),(438,552,15,'#a59fa5'))]
# ---- the pine leaning out over the valley
with evergreen():
    P('M250 476Q262 380 240 300Q226 230 226 160L236 160Q240 230 256 296Q280 380 272 478Z','#6d4c3a');P('M250 476Q262 380 240 300Q226 230 226 160L230 160Q232 230 246 298Q268 380 260 477Z','#000','opacity=".25"')
    def needles(x,y,s,a0):
        for q in range(15):a=a0+math.radians(-88+q*12.5);l=s*rnd(.8,1.1);L(f'M{x:.0f} {y:.0f}L{x+l*math.cos(a):.0f} {y+l*math.sin(a):.0f}',pick(('#2a5a3a','#3a7a48','#4f9a55','#234a33','#6fae5a')),3)
    BR=[((230,200),(180,150)),((234,220),(290,176)),((230,176),(216,112)),((232,180),(258,124)),((240,266),(176,214)),((246,284),(326,244)),((252,310),(190,284)),((258,330),(352,318)),((264,360),(392,372)),((262,356),(214,346)),((270,400),(410,414)),((270,410),(336,436))]
    for (a,b),(c,d) in BR:L(f'M{a} {b}Q{(a+c)/2:.0f} {(b+d)/2+12:.0f} {c} {d}','#6d4c3a',6)
    for (a,b),(c,d) in BR:
        an=math.atan2(d-b,c-a)
        for t in(.45,.72,1):x=a+(c-a)*t;y=b+(d-b)*t+12*math.sin(math.pi*t);needles(x,y,30,an-.35);needles(x,y,24,an+.35)
    for x,y in((300,196),(204,240),(340,330),(384,424)):P(f'M{x-6} {y}Q{x-8} {y+14} {x} {y+20}Q{x+8} {y+14} {x+6} {y}Z','#8a5a35');L(f'M{x-5} {y+6}h10M{x-5} {y+12}h9','#5f3a22',1.6)
# walkers on the ledge look out over the valley
back(352,516,108,'#c9452f','#3f3a44','#8a5a2c',SKIN[0],bun=True,arms=[('M18 -110Q38 -120 54 -140',None),('M-18 -110Q-30 -92 -22 -76',None)]);back(414,524,116,'#2f6a5a','#4a3a30','#6d5a48',SKIN[1],hat='flat',arms=[('M-19 -110Q-30 -92 -26 -74',None),('M19 -110Q32 -92 30 -70',None)]);G(414,524,.77);R(-15,-114,30,44,'#e0a83a','rx="8"');R(-12,-88,24,16,'#c98a2f','rx="4"');Z();L('M438 468L444 528','#8d5a36',5)
# ---- forest floor in front with a wild boar family among the chestnuts
GP('M0 900V690Q120 640 260 672Q420 700 560 690Q720 664 900 640V900Z','#b5914a','#7a5f30');litter(0,900,680,890,150,1.5,('#d9822b','#c9553a','#e0a83a','#b5602f','#f0c14b','#a5622a'))
def chtree(x,y,s,hue,seed):
    r=random.Random(seed);P(f'M{x-24*s} {y}Q{x-8*s} {y-60*s} {x-16*s} {y-120*s}L{x-60*s} {y-180*s}L{x-46*s} {y-188*s}L{x-2*s} {y-140*s}L{x+44*s} {y-194*s}L{x+58*s} {y-184*s}L{x+16*s} {y-118*s}Q{x+10*s} {y-60*s} {x+30*s} {y}Z','#6d4c38');P(f'M{x-24*s} {y}Q{x-8*s} {y-60*s} {x-16*s} {y-120*s}L{x-4*s} {y-124*s}Q{x+2*s} {y-60*s} {x-6*s} {y}Z','#000','opacity=".22"')
    for q,n,kk in((hue[0],20,34),(hue[1],20,28),(hue[2],12,18)):
        for _ in range(n):a=r.uniform(0,6.28);d=math.sqrt(r.random());C(x+100*s*d*math.cos(a)+(6*s if kk<30 else 0),y-226*s+70*s*d*math.sin(a)-(8*s if kk<30 else 0),kk*s*r.uniform(.7,1),q)
    for _ in range(9):a=r.uniform(0,6.28);d=math.sqrt(r.random());burr(x+92*s*d*math.cos(a),y-222*s+62*s*d*math.sin(a),.62*s+.12)
chtree(806,812,.98,('#c98a1f','#e8b23a','#f7d66a'),4);chtree(644,762,.62,('#a5452f','#d9702f','#f0a04a'),6);chtree(52,840,.74,('#b5752a','#dd9a35','#f5c955'),8)
def boar(x,y,s,f=1,c=('#5a4a42','#43362f','#7d6a5c')):
    G(x,y,s,f);E(0,0,54,7,'#000','opacity=".22"');[P(f'M{a} -26H{a+12}L{a+10} 0H{a+1}Z',q) for a,q in((-34,c[1]),(-18,c[0]),(12,c[1]),(26,c[0]))];[R(a,-5,10,5,'#2b2220') for a in(-33,-17,13,27)]
    P('M-46 -36Q-48 -66 -18 -70Q10 -78 34 -66Q52 -58 54 -40Q48 -20 20 -20Q-20 -14 -40 -22Q-46 -28 -46 -36Z',c[0]);P('M34 -66Q58 -62 70 -38L84 -26Q86 -18 78 -16Q58 -14 42 -20Q30 -40 34 -66Z',c[0]);E(82,-22,5,6.5,'#a5807a');C(83,-24,1.3,'#3a2624');C(83,-20,1.3,'#3a2624')
    P('M38 -64L36 -84Q50 -80 52 -62Z',c[1]);C(60,-42,2.8,'#1b1513');C(60.8,-43,1,'#fff');L('M70 -20Q75 -26 74 -30','#fff6e2',3);[L(f'M{-36+i*8} {-66-(i%2)*3}l-4 -9',c[1],3) for i in range(9)];L('M-46 -44Q-58 -44 -56 -28',c[1],4);P('M-40 -30Q-10 -20 30 -26Q10 -16 -20 -17Z',c[2],'opacity=".6"');Z()
def piglet(x,y,s,f=1):boar(x,y,s,f,('#a5753f','#7a5228','#d9b07a'));G(x,y,s,f);[L(f'M-40 {-54+i*9}Q-8 {-62+i*9} 30 {-54+i*9}','#e8cf9a',3.4) for i in range(3)];Z()
rock(318,762,30,'#a59fa5');rock(352,768,20,'#c2bcbc');bush(300,764,11,'#7a8a35','#9aa845','#c5cc6a');shroom(376,770,.9,'#c9452f',True);hedgehog(216,752,1.15);boar(470,824,1.5);piglet(300,842,.74);piglet(246,872,.66);piglet(610,862,.66,-1)
shroom(160,884,1.4);shroom(196,892,1,'#c98f4a');[burr(x,y,q) for x,y,q in((386,880,1.1),(426,888,.9),(690,876,1.05),(560,884,.9))];[nut(x,y,1.1,r) for x,y,r in((404,868,20),(446,872,-15),(664,888,30),(574,868,0),(338,890,10))];robin(716,824,1.05);basket(868,892,.95,'mushrooms')
