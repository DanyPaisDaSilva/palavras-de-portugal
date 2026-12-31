# from the photos: seen from the riverside path with a big plane tree at the left and a low wall along the water; the long bridge of unequal pointed arches with big sloping cutwaters and green railing; church tower and red roofs behind; still blue river
skyf('fall',322,400);GR='lake';SK=2
GREEN=.0
lowsun(770,92,42);fc(420,64,.66);fc(610,60,.46);fc(560,150,.5);birds((330,150,1.1),(372,176,.9),(690,186,1),(500,110,.9),(824,196,1));fc(850,232,.4);vee(600,214,.8,7)
group('town')
ridge(312,12,'#a89a86',5);ridge(332,8,'#b59f6a',8)
random.seed(8);G(0,0,.82);town(lambda x:412-max(0,(x-560)*.10),350,1100,440,506,22,wall=['#fffdf6','#f7ead0','#fff','#f2d5c0'],roof='#cf5a3a',w0=36,w1=54,h0=30,h1=42);Z()
# mother church with its tall stone tower, white palace beside it
S=('#c2ab84','#92795a','#e0cda8')
G(706,344);mas(-50,0,62,46,S,.2,14);P('M-56 -46L-19 -72L18 -46Z','#cf5a3a');R(12,-128,34,128,S[0]);R(12,-128,12,128,S[1]);bricks(26,-124,18,118,22,S[1]);R(8,-132,42,7,S[2]);R(8,-88,42,5,S[2]);round_arch(20,-118,18,26,'#4a4038');[R(12+i*9.500,-141,6,10,S[0]) for i in range(4)];P('M20 -132V-150H38V-132Z',S[0]);R(18,-153,22,5,S[2]);cross(29,-153,.6);C(-19,-34,7,'#5a4a40');Z()
R(792,300,92,50,'#fffdf6');P('M786 302L804 284H872L890 302Z','#cf5a3a');[win(800+i*22,310,11,17,'#cbb894') for i in range(4)];[R(800+i*22,332,11,18,'#7a4a32') for i in range(4)]
# trees along the far bank: planes and poplars in gold, some palms
woods(396,46,10,18,9,340,900);[ft(x,410,s,h) for x,s,h in((352,.5,'gold'),(388,.62,'orange'),(560,.5,'gold'),(618,.6,'red'),(676,.56,'gold'),(884,.62,'orange'))]
[palm(x,414,.34) for x in(740,776,812,846)]
R(330,404,570,20,'#b9a88a');[R(340+i*26,410,18,5,'#96845f') for i in range(22)]
# the bridge: coming from the right side, big and near, to the left, far and small (seen from the wall)
B=('#d9b684','#a5804f','#f0d8ac')
def Y(x):t=(900-x)/900;return 396+0*t
TOP=lambda x:372+(900-x)*.030
FOOT=lambda x:470-(900-x)*.052
A(f'<clipPath id="br"><path d="M200 {TOP(200):.0f}L900 {TOP(900):.0f}V500H200Z"/></clipPath>')
P(f'M200 {TOP(200):.0f}L900 {TOP(900):.0f}V{FOOT(900):.0f}L200 {FOOT(200):.0f}Z',B[0]);pbricks([(200,TOP(200)),(900,TOP(900)),(900,FOOT(900)),(200,FOOT(200))],B[1],260,.5)
pbricks([(200,TOP(200)),(900,TOP(900)),(900,FOOT(900)),(200,FOOT(200))],'#f7e3b8',120,.7)
ARC=((850,82),(745,62),(666,42),(598,50),(530,30),(480,34),(434,22),(398,24),(364,17),(336,16));DROP={745:4,666:16,530:12,434:8,364:5}
def parch(x,w,yb,yt):
    """pointed arch: dark vault, light ring of long stones"""
    d=f'M{x-w/2:.1f} {yb:.1f}V{(yb+yt)/2+4:.1f}Q{x-w*.40:.1f} {yt+w*.16:.1f} {x:.1f} {yt:.1f}Q{x+w*.40:.1f} {yt+w*.16:.1f} {x+w/2:.1f} {(yb+yt)/2+4:.1f}V{yb:.1f}Z'
    P(d,'#a9c9d6');P(f'M{x-w/2:.1f} {yb:.1f}V{(yb+yt)/2+4:.1f}Q{x-w*.40:.1f} {yt+w*.16:.1f} {x:.1f} {yt:.1f}Q{x+w*.2:.1f} {yt+w*.06:.1f} {x+w*.3:.1f} {yt+w*.22:.1f}Q{x-w*.1:.1f} {yt+w*.3:.1f} {x-w*.14:.1f} {(yb+yt)/2+10:.1f}V{yb:.1f}Z','#5f4c3c');L(d[:-1],B[2],max(3,w*.085));L(d[:-1],B[1],max(1.200,w*.03),f'stroke-dasharray="1.500 {max(4,w*.09):.1f}"')
for x,w in ARC:parch(x,w,FOOT(x)+5,TOP(x)+20-(900-x)*.012+DROP.get(x,0))
def cut(x,w,s):
    """sloping cutwater in front of a pier"""
    y=FOOT(x);h=(y-TOP(x))*.78;P(f'M{x-w/2:.1f} {y+5*s:.1f}V{y-h*.62:.1f}L{x:.1f} {y-h:.1f}L{x+w/2:.1f} {y-h*.62:.1f}V{y+5*s:.1f}Z','#b08a58');P(f'M{x-w/2:.1f} {y-h*.62:.1f}L{x:.1f} {y-h:.1f}L{x+w/2:.1f} {y-h*.62:.1f}L{x+w*.1:.1f} {y-h*.5:.1f}Z','#8d7a60');P(f'M{x+w*.1:.1f} {y+5*s:.1f}V{y-h*.5:.1f}L{x+w/2:.1f} {y-h*.62:.1f}V{y+5*s:.1f}Z','#8f6d44');[L(f'M{x-w/2:.1f} {y-h*q:.1f}H{x+w*.1:.1f}','#8f6d44',1.300) for q in(.12,.3)]
for (a,wa),(b,wb) in zip(ARC,ARC[1:]):g0=b+wb/2;g1=a-wa/2;cut((g0+g1)/2,(g1-g0)*1.32,1.6)
cut(906,44,1.6)
L(f'M200 {TOP(200)+2:.0f}L900 {TOP(900)+3:.0f}',B[2],7);L(f'M200 {TOP(200)+8:.0f}L900 {TOP(900)+9:.0f}',B[1],3)
# people walking, green railing and lantern posts
[person(x,TOP(x),h,c,'#4a3f48',hr,SKIN[k%3],hat=ht,neck=n_,**({'f':-1} if k%2 else {})) for k,(x,h,c,hr,ht,n_) in enumerate(((862,58,'#c9452f','#4a3426','wool','#fff6e2'),(720,54,'#2f6a8f','#8a5a2c',None,'#e0a83a'),(696,52,'#e0a83a','#b9b4ad','flat',None),(546,46,'#3f7a52','#4a3426','cap',None),(420,42,'#8a4a8f','#c98a4a',None,'#fff6e2')))]
KG=len(o);L(f'M200 {TOP(200)-14:.0f}L900 {TOP(900)-22:.0f}','#1f6a4a',3);L(f'M200 {TOP(200)-7:.0f}L900 {TOP(900)-11:.0f}','#1f6a4a',1.800);[L(f'M{x} {TOP(x):.0f}v{-13-(x-200)*.0125:.0f}','#1f6a4a',2) for x in range(330,900,13)]
for x in(800,646,512,400):
    s=.30+x/2100;G(x,TOP(x),s);R(-3.500,-112,7,112,'#1b5a40');R(-9,-10,18,10,'#1b5a40');P('M-12 -114L-17 -146H17L12 -114Z','#fff0c0');R(-18,-150,36,5,'#1b5a40');P('M-16 -150L0 -164L16 -150Z','#1b5a40');Z()
KEEP.append((KG,len(o)));Z()
# river
i='rv';A(f'<defs>{grad(i,(0,"#7fb9d6"),(.35,"#3f8fc0"),(1,"#1f5f95"))}</defs>');P('M0 424L200 433.600L900 470V900H0Z',f'url(#{i})')
A('<clipPath id="wt"><path d="M200 433.600L900 470V900H200Z"/></clipPath>')
k=len(o);A(f'<g clip-path="url(#wt)"><g opacity=".62"><use href="#town" transform="matrix(1 .104 0 -1 0 846.400)"/></g></g>')
ripples(500,860,50,'#cfe6f2',x0=330,x1=890);ripples(482,520,14,'#dff0f7',x0=340,x1=880);L('M420 566H700M520 604H860M470 640H640','#cfe6f2',3,'opacity=".5"')
# the grassy riverside with its wall, running away to the bridge
GP('M0 900V416H238L300 432L560 900Z','#b0a552','#8f8238');P('M0 900V470Q120 470 214 440L236 440L420 900Z','#d9c39a');P('M0 900V560Q110 520 214 446L224 446L330 900Z','#e6d3ae');litter(0,260,480,890,70,1.700)
P('M236 416L262 416L600 900H452Z','#c9b79a');P('M262 416L280 424L660 900H600Z','#8f7a62');P('M236 416H262L600 900H564Z','#e2d2b4');[L(f'M{270+i*36} {440+i*50}L{284+i*39} {444+i*48}','#7a664f',2.400) for i in range(9)];[R(270+i*30+rnd(0,16),452+i*45,14,6,'#7a664f','rx="2" opacity=".6"') for i in range(9)]
[leaf(x,y,1.1) for x,y in((300,480),(352,556),(420,640),(470,730),(560,850),(330,512))]
# the plane tree: white patched trunk, thick branches, golden crown hanging over the water
def plane():
    P('M54 742Q80 640 66 560Q58 490 30 430L0 396V350L56 410Q74 340 60 262L84 262Q96 330 96 392Q140 320 212 268L226 284Q150 350 122 430Q112 500 118 580Q122 670 150 742Z','#e6dcc6');P('M54 742Q80 640 66 560Q58 490 30 430L0 396V376L40 428Q74 490 84 560Q92 650 76 742Z','#b9a78a');[E(x,y,a,b,c) for x,y,a,b,c in((98,470,9,20,'#c9b48c'),(104,540,8,16,'#a99a78'),(92,610,10,18,'#cfc09a'),(118,690,11,20,'#a99a78'),(80,340,6,16,'#a99a78'),(150,356,13,6,'#c9b48c'),(108,428,7,12,'#f5eedd'),(110,640,8,12,'#f5eedd'))]
plane();E(104,744,70,10,'#6b5a35','opacity=".35"')
r=random.Random(5);GOLDS=('#d9952b','#e8b23a','#c9862a','#f0c14b','#d9a33a','#b5782a')
i0=len(o)
for x,y,q in((20,60,78),(110,40,84),(200,60,76),(276,96,60),(60,150,82),(158,146,78),(244,170,58),(20,236,60),(110,232,56),(196,236,46),(322,140,34),(290,212,30)):
    C(x,y,q,'#c9862a')
for x,y,q in((10,40,60),(96,24,66),(186,44,58),(262,84,44),(50,130,62),(146,126,58),(232,154,42),(10,216,42),(100,212,36)):C(x,y,q,'#e0a336')
for x,y,q in((40,16,34),(130,10,36),(216,30,30),(84,110,34),(176,112,30),(274,76,20),(20,200,24)):C(x,y,q,'#f2c552')
for _ in range(150):a,b=r.choice(((20,60),(110,40),(200,60),(276,96),(60,150),(158,146),(244,170),(20,236),(110,232),(196,236),(322,140),(290,212)));leaf(a+r.uniform(-74,60),b+r.uniform(-54,64),r.uniform(.75,1.250),r.choice(GOLDS+('#c9652f','#f7d875')),None,'maple')
[L(d,'#e6dcc6',w) for d,w in(('M88 268Q92 200 120 130',10),('M70 270Q50 200 20 150',9),('M150 320Q190 240 250 180',7),('M120 130Q132 100 160 70',6))];KEEP.append((i0,len(o)))
# on the wall and the path: woman from behind looking at the river, walkers with an umbrella-less autumn day, child with leaves, dog, basket
G(470,752,1.45);P('M-34 0Q-40 -30 -26 -44H26Q40 -30 34 0Z','#3a4a6a');P('M-24 -30Q-30 -86 -14 -94H14Q30 -86 24 -30Z','#e2418a');P('M24 -30Q30 -86 14 -94H6Q16 -70 12 -30Z','#000','opacity=".12"');L('M-22 -84Q-38 -60 -30 -34','#e2418a',11);L('M22 -84Q38 -60 30 -34','#e2418a',11);P('M-16 -98Q0 -84 16 -98L15 -86Q0 -76 -15 -86Z','#f0c14b');C(0,-112,15,'#7a4a2c');P('M-15 -114Q-19 -92 -11 -90H11Q19 -92 15 -114Z','#7a4a2c');Z();basket(560,802,.95,'apples')
person(212,884,182,'#2f6a8f','#3a332c','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HIPR,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');person(292,890,170,'#c9452f','#5a4a6a','#b9b4ad',SKIN[0],skirt=True,long=True,arms=[(HIP,None),(HOLDR,None)],neck='#e8b23a',bun=True)
person(112,888,118,'#e0a83a','#3f5f8f','#8a5a2c',SKIN[1],arms=[(UP,None),(UPR,None)],hat='wool',hatc='#3f7a52',neck='#fff6e2');[leaf(x,y,1.5) for x,y in((70,752),(150,744),(110,706),(52,790),(174,778))];pile(56,888,.8);dog(394,888,.82,'#fff','#8a5a36')
# rowing club boat, ducks, swan, heron, leaves on the water
def eight(x,y,s):
    P(f'M{x-150*s} {y-4*s}Q{x} {y+20*s} {x+156*s} {y-6*s}Q{x} {y-10*s} {x-150*s} {y-4*s}Z','#fff6e2');[bust(x-62*s+k_*62*s,y-2*s,92*s,c,skin=SKIN[k_],hat=h,neck=None,arms=[(FW,None),(HOLD,None)]) for k_,(c,h) in enumerate((('#1b6a4a','wool'),('#1b6a4a','cap'),('#1b6a4a',None)))];P(f'M{x-150*s} {y-4*s}Q{x} {y+20*s} {x+156*s} {y-6*s}Q{x} {y+8*s} {x-150*s} {y-4*s}Z','#d9452b');[(L(f'M{x-40*s+k_*62*s} {y-22*s}L{x+20*s+k_*62*s} {y+22*s}','#6b4a34',3.500*s),E(x+24*s+k_*62*s,y+25*s,12*s,5*s,'#f4d03a')) for k_ in range(3)]
litter(610,890,690,890,18,2);litter(560,890,520,600,10,1.300);eight(716,650,.95);swan(828,742,1.100,-1);duck(676,760,1);duck(720,790,1,-1);duck(610,716,.8)
rock(676,886,30,'#a89a86');rock(716,892,20,'#c2b49c');[L(f'M{x} 890q{a} -40 {a*2} -74','#8f8a3a',3.500) for x,a in((744,-5),(756,2),(768,7),(780,-3))];[E(x,y,4,12,'#6b4226') for x,y in((734,812),(782,812))]
G(842,890,.8);L('M-4 0V-52M8 0V-52','#c9a24a',3.500);P('M-40 -58Q-20 -88 16 -76Q28 -64 12 -50Q-14 -44 -40 -58Z','#9fb0bc');P('M-44 -54Q-20 -80 4 -68Q-14 -48 -44 -54Z','#7a8d9c');L('M12 -72Q34 -88 18 -108T26 -134','#dfe6ea',8);C(28,-137,8,'#dfe6ea');P('M34 -141L66 -134L34 -133Z','#e8a23a');P('M30 -144Q14 -150 4 -140Q18 -142 26 -138Z','#2b3a4a');C(30,-139,1.600,'#111');Z()
