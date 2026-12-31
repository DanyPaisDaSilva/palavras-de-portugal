# from photo 1, in its coordinates: three striped fronts seen straight on (blue, red, blue), broad gable bands, tiled roofs, white windows with flower boxes, lifebuoy, bench between two round shrubs; pavement after photo 2
skyf('falldusk',823,300);GR='floor';SK=1;GREEN=.0
S0,X0,Y0=1.1,2,-106
fc(110,66,.6);fc(330,54,.66);fc(640,70,.62);vee(470,96,1.1,7,'#4a3f6a');birds((250,120,1.2),(560,140,1),(226,150,.9))
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
BL,BD='#1f56c4','#163f96';RE,RD='#dc3529','#a8241c';W,WD='#fdfbf6','#d9d6e0';OR,OD,OL='#e0733c','#a8472a','#f2a16c'
def roof(d,x0,x1,y0,y1,sl):
    P(d,OR);k=len(o);A(f'<clipPath id="rf{k}"><path d="{d}"/></clipPath><g clip-path="url(#rf{k})">');x=x0-160
    while x<x1+160:L(f'M{x} {y0}L{x+sl*(y1-y0):.1f} {y1}',OD,2,'opacity=".6"');L(f'M{x+4} {y0}L{x+4+sl*(y1-y0):.1f} {y1}',OL,1.600,'opacity=".7"');x+=10
    for q in range(int(y0),int(y1)+90,13):L(f'M{x0-20} {q-60}L{x1+20} {q}',OD,1.600,'opacity=".35"')
    Z()
def ridgeT(x0,y0,x1,y1,n):
    """row of round tiles along a gable edge"""
    a=math.degrees(math.atan2(y1-y0,x1-x0));l=math.hypot(x1-x0,y1-y0)/n
    for i in range(n):
        t=(i+.5)/n;G(x0+(x1-x0)*t,y0+(y1-y0)*t,1,1,a);R(-l*.54,-6,l*1.080,11,pick((OR,'#d9683a','#e88a52')),'rx="4"');R(-l*.54,-6,l*1.080,3.400,OL,'rx="2"');R(l*.4,-6,2,11,OD);Z()
def front(xl,xr,ax,ay,ey,stripes,c,cd,bw=38,foot=515):
    """gabled front: left and right wall, apex, eaves height, stripes (x0,x1)"""
    k=len(o);sl=(ey-ay)/((xr-xl)/2)
    A(f'<clipPath id="fh{k}"><path d="M{xl} {foot}V{ey}L{ax} {ay}L{xr} {ey}V{foot}Z"/></clipPath><g clip-path="url(#fh{k})">');R(xl-10,ay,xr-xl+20,foot-ay,W)
    for a in range(int(xl),int(xr),10):R(a,ay,.9,foot-ay,'#cfd3de')
    for a,b in stripes:R(a,ay,b-a,foot-ay,c);R(a,ay,min(4,(b-a)*.3),foot-ay,cd)
    GP(f'M{xl} {ay}H{xr}V{foot}H{xl}Z','#ffd9a8','#ffffff') if 0 else R(xl,ay,xr-xl,foot-ay,'#ffcf8a','opacity=".1"');Z()
    P(f'M{xl-6} {ey+6}L{ax} {ay}L{xr+6} {ey+6}V{ey+6+bw}L{ax} {ay+bw*1.050}L{xl-6} {ey+6+bw}Z',c);P(f'M{xl-6} {ey+6+bw-5}L{ax} {ay+bw*1.050-6}L{xr+6} {ey+6+bw-5}V{ey+6+bw}L{ax} {ay+bw*1.050}L{xl-6} {ey+6+bw}Z',cd)
# roofs behind the fronts, chimney with its aerials
roof('M75 60L270 130L262 170H214L75 72Z',75,270,58,172,.5);roof('M392 36L575 128L590 156H556L395 50Z',392,590,34,160,.5);roof('M766 6L840 40V70L766 20Z',760,840,4,72,.5)
R(441,30,42,62,'#e8a7a0');R(441,30,13,62,'#c07f7a');R(436,26,52,9,'#f3c4bd');L('M446 28V-14M438 -8h16M488 60V-22M478 -14h22M480 -4h18M482 -18v18M496 -18v18','#5a5f70',2.400)
front(-60,222,75,68,160,((-8,10),(30,46),(63,69),(77,83),(105,121),(141,157),(177,193),(212,222)),BL,BD)
front(238,566,395,46,142,((238,243),(258,275),(297,313),(336,353),(376,390),(402,406),(428,447),(470,490),(514,533),(556,566)),RE,RD)
front(588,960,768,16,150,((588,607),(626,643),(665,683),(703,720),(742,759),(771,775),(804,820)),BL,BD)
ridgeT(-6,98,72,62,5);ridgeT(76,60,214,136,9);ridgeT(246,136,392,40,10);ridgeT(398,38,566,132,11);ridgeT(590,132,764,10,12);ridgeT(770,10,826,38,4);C(395,36,12,OR);C(392,32,5,OL);C(766,8,11,OR);C(763,4,5,OL);C(74,58,10,OR);C(71,55,4,OL)
# white gutter boxes and downpipes
for x,y,pb in((208,154,224),(556,138,572)):R(x,y,36,56,W);R(x,y,10,56,WD);R(x-2,y-4,40,7,'#fff');R(pb,y+56,11,515-y-56,'#fff');R(pb,y+56,3.600,515-y-56,'#c3c7d4');[R(pb-2,q,15,4,'#aeb4c4') for q in(270,400)];P(f'M{pb} 505h11l6 12h-12Z','#c3c7d4')
def wd(x,y,w,h,inner):
    R(x-8,y-8,w+16,h+18,'#000','opacity=".1"');R(x-9,y-10,w+18,h+20,'#fff');R(x-9,y+h+6,w+18,4,WD);inner(x,y,w,h);R(x,y,w,4,'#000','opacity=".2"');R(x+w/2-2.500,y,5,h,'#fff');R(x,y+h/2-2.500,w,5,'#fff')
def wood_(x,y,w,h):R(x,y,w,h,'#ffd27a');[R(x+i*9,y,8,h,'#a8703a' if i%2 else '#b98048') for i in range(int(w//9)+1)];C(x+w*.55,y+h*.45,11,'#4a3426');C(x+w*.55,y+h*.45,8,'#ffd98a')
def curt(x,y,w,h):R(x,y,w,h,'#4a5a6e');R(x,y,14,h,'#a8703a');R(x+w-12,y,12,h,'#a8703a');P(f'M{x+14} {y}H{x+36}Q{x+30} {y+h*.5} {x+20} {y+h}H{x+14}Z','#f3f6f8');P(f'M{x+w-12} {y}H{x+w-32}Q{x+w-26} {y+h*.5} {x+w-18} {y+h}H{x+w-12}Z','#f3f6f8')
def blind(x,y,w,h):R(x,y,w,h,'#e8e6ea');[L(f'M{x} {y+7+i*8}H{x+w}','#cbcbd6',1.600) for i in range(int(h//8))];P(f'M{x} {y}H{x+w*.7}L{x} {y+h*.7}Z','#fff','opacity=".5"')
wd(122,276,62,82,wood_);wd(-24,278,56,80,curt);wd(286,272,60,84,curt);wd(450,266,76,88,blind)
wd(812,256,60,44,curt)
def fbox(x,y,w,c,cs):
    with evergreen():
        for i in range(int(w//9)):bush(x+5+i*9,y-6,8,'#3f6a3a','#5a8a48','#8ab062')
    [C(rnd(x+2,x+w-2),rnd(y-18,y-3),rnd(3,4.600),pick(cs)) for _ in range(20)];P(f'M{x-3} {y}H{x+w+3}L{x+w-3} {y+19}H{x+3}Z',c);P(f'M{x-3} {y}H{x+w+3}V{y+5}H{x-2}Z','#fff','opacity=".25"')
fbox(110,380,58,'#8f5232',('#e0a83a','#d9762f','#f7d66a'));fbox(272,382,64,'#5d6b62',('#a34a8a','#c96ab0','#e6a8d2'));fbox(446,376,64,'#5d6b62',('#d9502b','#f0a03a','#f7d66a'));fbox(-20,382,34,'#8f5232',('#d9502b','#f0a03a'))
# lifebuoy
L('M396 246L372 278M396 246L420 278','#8a6a48',2.600);C(399,304,40,'#000','opacity=".18"');C(396,300,30,'none','stroke="#fffdf6" stroke-width="18"');[A(f'<path d="M{396+30*math.cos(a-.3):.1f} {300+30*math.sin(a-.3):.1f}A30 30 0 0 1 {396+30*math.cos(a+.3):.1f} {300+30*math.sin(a+.3):.1f}" fill="none" stroke="{RE}" stroke-width="18"/>') for a in(.785,2.356,3.927,5.498)];C(396,300,39,'none','stroke="#8a7a68" stroke-width="2"');C(396,300,21,'none','stroke="#c9c3b4" stroke-width="2"')
# white door
R(640,242,126,273,WD);R(644,244,116,271,'#fff');R(654,256,96,259,'#f1f0f4');R(654,256,96,6,'#c9ccd8');[R(664,y,76,h,'none','stroke="#cfd2de" stroke-width="3"') for y,h in((272,60),(344,60),(416,84))];C(662,388,5,'#8d949c');R(660,388,4,14,'#8d949c');G(702,300,1);[leaf(24*math.cos(a),24*math.sin(a),.95,pick(('#c9452f','#e0a83a','#d9762f','#a9b03f')),math.degrees(a)+90) for a in[i*.4 for i in range(16)]];[C(24*math.cos(a),24*math.sin(a),3.400,'#b5281f') for a in[.2+i*.8 for i in range(8)]];P('M-9 22L-16 42L-4 34L4 42L6 22Z','#c9452f');Z()
R(770,120,26,34,'#f3f4f8');R(773,124,20,12,'#7fc0c9')
# plinth and pavement
R(-10,505,860,14,'#fff');R(-10,516,860,5,'#b9b4c4')
Z()
GP('M0 688H900V900H0Z','#e6dccb','#cdbfa8');R(0,688,900,14,'#d6c9b4')
random.seed(6)
for j in range(13):
    y=708+j*15+j*j*.4
    if y<896:[E(x+rnd(-4,4),y+rnd(-2,2),9+j*.5,4.600+j*.2,pick(('#f3ecdf','#ded2bf','#efe4d2','#d2c5b0'))) for x in range(-6+j%2*12,910,25)]
P('M0 812Q240 772 470 786T900 758V790Q640 776 470 816T0 846Z','#6d6c78');[E(x,802-24*math.sin((x-80)/300)+rnd(-8,8)-(x>470)*8,8,3.600,pick(('#83828e','#5d5c69'))) for x in range(10,900,17)]
A(f'<g transform="translate({-X0*S0:.1f} {-Y0*S0:.1f}) scale({S0})">')
# bench between the two round shrubs
def bench():
    E(385,538,92,8,'#000','opacity=".2"')
    for x in(306,458):L(f'M{x} 538V494Q{x} 470 {x+(6 if x<400 else -6)} 434M{x-4} 482H{x+10}','#26242c',5.500)
    [R(314,y,142,6.500,c,'rx="2"') for y,c in((434,'#b97a42'),(466,'#a5683a'))];[L(f'M{x} 441L{x+9} 465M{x+9} 441L{x} 465','#b97a42',3) for x in range(320,446,13)];[R(304,y,162,6,c,'rx="2"') for y,c in((484,'#c98a4c'),(491,'#a5683a'))]
bench()
for x in(277,474):
    P(f'M{x-13} 498H{x+13}L{x+16} 540H{x-16}Z','#7d7a80');[L(f'M{x-14+i*7} 498l{7} 42M{x-7+i*7} 498l{-7} 42','#a9a6ac',1.700) for i in range(4)]
    with evergreen():C(x,482,16,'#2c5a38');C(x+3,478,12,'#417a48');[C(x+rnd(-11,11),482+rnd(-11,11),2,'#7fae68') for _ in range(18)]
cat(350,486,.62,'#e08a3a','#b9682a')
Z()
# ---- in front: a fisherman mends his net, neighbours in warm clothes
def seated(x,y,s,top,leg,skin,hair,neck):
    k=len(o);G(x,y,s);E(6,2,52,8,'#000','opacity=".18"');R(-34,-40,56,40,'#a5703f');[R(-34,-40+i*13.500,56,3,'#7a4e2a') for i in range(3)];R(-34,-40,6,40,'#7a4e2a')
    P('M-22 -58Q-24 -34 -4 -36L30 -36L26 -4H44L50 -48Q48 -56 34 -57Z',leg);E(40,-2,14,5.500,'#2b2b33')
    P('M-24 -46Q-30 -98 -10 -104H10Q28 -98 20 -46Z',top);P('M-24 -46Q-30 -98 -10 -104H-2Q-14 -84 -12 -46Z','#000','opacity=".15"');L('M10 -94Q26 -78 40 -68',top,11);L('M-10 -92Q8 -70 28 -64',top,11);C(42,-67,6,skin);C(31,-63,6,skin)
    R(-4,-112,10,12,skin);C(2,-120,14.500,skin);C(-1,-121,1.700,'#2b2320');C(10,-121,1.700,'#2b2320');P('M-10 -116Q-8 -102 4 -101Q14 -103 16 -116Q8 -110 3 -111T-10 -116Z',hair);L('M0 -113q4 3 8 0','#9c4a3a',1.700);P('M-15 -126Q-18 -143 2 -144Q20 -144 19 -129L26 -124Q14 -123 8 -126Z','#2f4a6a');P('M-11 -108Q2 -98 15 -108L16 -98Q2 -88 -13 -98Z',neck);Z();KEEP.append((k,len(o)))
with evergreen():
    P('M150 838Q168 778 214 768Q270 772 300 812Q340 836 352 868Q250 884 140 872Q120 856 150 838Z','#2f8a6a','opacity=".85"');k=len(o);A(f'<clipPath id="nt{k}"><path d="M150 838Q168 778 214 768Q270 772 300 812Q340 836 352 868Q250 884 140 872Q120 856 150 838Z"/></clipPath><g clip-path="url(#nt{k})">');[L(f'M{a} 760L{a-90} 890M{a-120} 760L{a} 890','#bfe6d2',1.900,'opacity=".8"') for a in range(100,480,14)];Z()
    [(C(x,y,8,'#e8702a'),C(x-2,y-3,2.600,'#ffd0a8')) for x,y in((158,870),(192,876),(228,879),(264,879),(300,876),(334,870))]
seated(120,852,1.120,'#e8b23a','#3a4a5e','#d99a70','#e6e2da','#c9452f')
L('M166 778Q190 790 214 780','#bfe6d2',3);basket(52,884,1,'bread',False)
umbrella(604,732,1.150,'#2f7f8a','#f3e6cd',5)
person(566,850,172,'#b5452f','#4a3f5a','#c9c4bc',neck='#f0c14b',skirt=True,hat='wool',hatc='#8a4a8f',arms=[(DN,None),(UPR,None)])
person(652,856,180,'#3f5f7f','#4a4038','#8a8580',neck='#d9762f',hat='flat',beard='#e0dcd2',arms=[(DN,None),(DNR,None)])
puddle(780,868,72,'#c9a5c0')
person(778,858,118,'#f0b429','#2c5fb8','#6a4a2a',neck='#c9452f',hat='wool',hatc='#3f7a52',arms=[(UP,None),(UPR,None)]);[E(x,853,10,6,'#c9302a') for x in(771,788)];R(765,836,11,16,'#c9302a');R(782,836,11,16,'#c9302a');[C(x,y,3.400,'#e6d5e6') for x,y in((730,846),(742,832),(822,834),(834,848),(728,862))]
dog(442,874,.86);stand(866,794,1.050,-1);pumpkin(392,808,.62);stand(236,152,.001)
stand(530,176,.9);gull(690,150,.7,-1)
litter(20,880,712,890,34,1.350);pile(860,890,.55);blowing(7,60,840,220,640,1.150)
