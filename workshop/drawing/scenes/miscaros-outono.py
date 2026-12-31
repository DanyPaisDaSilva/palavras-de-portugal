# from the photo: the mushroom walk of Alcaide, the guide with black beret, grey beard and green jacket holds a mushroom up high among people with wicker baskets, golden oak leaves overhead, olive trees and a dry stone wall behind; yellow miscaros under the pine needles in front
skyf('fallgold',317,330);GR='grass';SK=1
GREEN=.0
lowsun(560,70,40);fc(330,40,.42);fc(720,52,.6)
ridge(190,26,'#9fa9b5',2);ridge(226,20,'#8f9f8a',5);woods(262,60,14,24,14)
# the village up on the hill: white houses and the church
random.seed(4);town(lambda x:150,96,300,206,240,18,w0=26,w1=40,h0=22,h1=32);bell(196,204,.42,'#fffdf6')
GP('M0 256Q240 230 480 252T900 240V430H0Z','#a5a052','#8a8440')
[ft(x,y,s,h) for x,y,s,h in((388,300,.8,'red'),(452,296,.62,'gold'),(620,292,.66,'orange'))]
[olive(x,y,s) for x,y,s in((60,330,1.35),(208,322,1.15),(332,330,1.05),(520,326,1.2),(690,330,1.4),(846,326,1.3))]
[pine(x,y,s) for x,y,s in((772,316,1.05),(134,312,.8))]
# dry stone wall in the sun
random.seed(9);R(0,330,900,34,'#8f7a58')
for y,h_ in((328,13),(340,13),(352,13)):
    x=-10
    while x<900:w=rnd(14,34);R(x,y+rnd(-1.5,1.5),w-2,h_-1,pick(('#d9c49a','#c9b184','#b89f72','#e6d4ae','#c2a87c')),'rx="4"');x+=w
GP('M0 364H900V900H0Z','#b5a052','#7a6a38');litter(0,900,372,600,90,1.1)
# people listening, two rows
def glasses(x,y,h,f=1,c='#2b2b33'):G(x,y,h/150,f);[(E(a,-137,5.500,4.600,c)) for a in(-5.500,6.500)];L('M-1 -138h3',c,1.800);Z()
def pbas(x,y,s,what='mis'):
    G(x,y,s);E(2,2,38,7,'#000','opacity=".2"');L('M-28 -28Q0 -92 28 -28','#8d5a30',6);L('M-28 -28Q0 -92 28 -28','#c98f50',2.400,'stroke-dasharray="5 4"')
    r=random.Random(int(x*3+y));[miscaro(r.uniform(-24,24),-26-r.uniform(0,8),.52,r.uniform(-30,30)) for _ in range(9)] if what=='mis' else None
    P('M-34 -30H34Q34 -8 24 0H-24Q-34 -8 -34 -30Z','#b8803f');[L(f'M{-33+i*1.8} {-23+i*7}Q0 {-19+i*7} {33-i*1.8} {-23+i*7}','#8d5a30',2.400) for i in range(4)];[L(f'M{-27+i*9} -28L{-20+i*6.700} -2','#dca35c',2) for i in range(7)];R(-37,-34,74,8,'#a5703a','rx="4"');[L(f'M{-34+i*8} -33l5 6','#dca35c',2) for i in range(9)];Z()
MY=('#e8b524','#f7d24a','#c98f1a','#fbe58a')
def miscaro(x,y,s,r=0,needles=False):
    """the yellow miscaro: broad yellow cap, yellow gills, thick pale yellow stem"""
    k=len(o);G(x,y,s,1,r);P('M-9 0Q-12 -16 -7 -30H8Q12 -14 11 0Q0 6 -9 0Z','#f7e08a');P('M-9 0Q-12 -16 -7 -30H-2Q-5 -14 -3 2Z','#d9b84a');P('M-32 -28Q-30 -52 -4 -56Q26 -58 34 -30Q18 -18 0 -18T-32 -28Z',MY[0]);P('M-32 -28Q0 -12 34 -30Q20 -22 0 -22T-32 -28Z',MY[3]);[L(f'M{a} -21L{a*.4:.0f} -28',MY[2],1.500) for a in(-20,-12,-4,4,12,20)];P('M-26 -34Q-22 -50 -2 -52Q-14 -44 -16 -32Z',MY[1]);E(4,-42,13,6,'#c9851a','opacity=".45"')
    if needles:[L(d,'#a5622a',2.200) for d in('M-24 -44l22 6M8 -52l14 12M-6 -30l20 -6')]
    Z();KEEP.append((k,len(o)))
CW=('#3f5f7a','#7a3f55','#c9a45f','#5a6a3f','#b5452f','#4a3f5a')
for x,h,a,hr,sk,kw in((36,196,'#3f4a5f','#8a5a2c',0,dict(neck='#c9452f')),(112,206,'#6d7a4a','#2b2320',1,{}),(640,206,'#4a5a6a','#2b2320',1,{}),(716,192,'#c9a45f','#a5622a',0,dict(neck='#3f7a52')),(792,204,'#5a4a3a','#b9b4ad',1,dict(hat='flat')),(866,196,'#2f6a8f','#4a3426',0,dict(hat='wool',hatc='#4a3f7a'))):person(x,536,h,a,'#3a3a48',hr,SKIN[sk],arms=[(HOLD,None),(HOLDR,None)],**kw)
person(58,650,250,'#2b3340','#2d3340','#6b3a2a',SKIN[1],arms=[(DN,None),(HIPR,None)]);glasses(58,650,250,c='#5a4a50');G(58,650,250/150);C(-5.5,-137,3.2,SKIN[1]);C(6.500,-137,3.2,SKIN[1]);C(-5,-137,1.7,'#2b2320');C(6,-137,1.700,'#2b2320');Z()
person(168,640,262,'#5f4a3a','#3f5a85','#4a3426',SKIN[0],arms=[(HIP,None),(DNR,None)],hat='cap',vest='#4a382c');G(168,640,262/150);P('M-17 -142Q-17 -160 0 -160Q17 -160 17 -142Z','#e6dfd0');R(-17,-145,30,5,'#c9c0ae','rx="2"');Z()
person(560,640,252,'#f0ebe0','#2d3340','#2b2320',SKIN[0],arms=[(HOLD,None),(HOLDR,None)],neck='#8fb6cf');G(560,640,252/150);R(-12,-92,22,14,'#fff','transform="rotate(-12)"');[L(f'M{-9} {-90+i*4}l16 -3','#7a90a8',1.200) for i in range(3)];L('M10 -96l-6 10','#c9452f',2.400);[C(a,-137,5.200,'none','stroke="#3a2a2a" stroke-width="1.500"') for a in(-5.500,6.500)];Z()
person(674,646,250,'#c42f6f','#2d3340','#2b2320',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='wool',hatc='#7d8a99',neck='#f3ead8')
person(846,650,262,'#5a4c3c','#3f5a85','#2b2320',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],beard='#2b2320',vest='#7a9a3a');G(846,650,262/150);L('M-14 -112Q0 -84 12 -112','#2b2b33',2);R(-9,-88,18,12,'#2b2b33','rx="2"');C(0,-82,4.500,'#8fb6cf');Z()
# the guide, large, in profile towards the raised mushroom
def guide(x,y,h):
    G(x,y,h/150);E(2,0,34,7,'#000','opacity=".22"');P('M-20 -70L-18 -4H-3L1 -48L5 -4H20L21 -70Z','#2f2f3a');E(-8,-3,12,5,'#3a2a20');E(15,-3,12,5,'#3a2a20')
    P('M-25 -40Q-30 -108 -14 -119H12Q27 -108 25 -40Q0 -34 -25 -40Z','#3f6f5f');P('M-25 -40Q-30 -108 -14 -119H-4Q-15 -96 -12 -37Z','#000','opacity=".18"');R(-26,-86,51,3.400,'#e8eee6');L('M4 -118L6 -38','#2c5347',2);R(8,-64,13,3,'#2c5347')
    L('M-17 -108Q-36 -88 -30 -60','#3f6f5f',12.500);C(-30,-55,5.600,SKIN[0])
    R(-5,-127,11,10,SKIN[0]);P('M-13 -146H11Q16 -138 13 -126Q4 -118 -8 -122Q-15 -132 -13 -146Z',SKIN[0]);P('M12 -141L19.500 -134L12 -132Z',SKIN[0]);P('M-8 -132Q-4 -128 4 -131L14 -131Q19 -122 12 -113Q0 -108 -7 -118Z','#d9d6d0');P('M-14 -146Q-17 -132 -10 -124L-7 -136L-6 -146Z','#b9b4ad');C(7,-139,1.900,'#2b2320');L('M3 -143.500l8 -1','#8a857f',2);L('M9 -128q4 1 6 -1','#9c4a3a',1.700);C(-6,-135,3.400,'#d99a70')
    P('M-19 -146Q-24 -159 -6 -161Q14 -162 15 -147Q0 -143 -19 -146Z','#23232b');L('M-4 -161v-1.5','#23232b',2.4);P('M-19 -146Q-24 -159 -6 -161Q-14 -154 -10 -145Z','#fff','opacity=".12"')
    L('M15 -106Q34 -118 46 -152','#3f6f5f',13);L('M15 -106Q34 -118 46 -152','#335c4f',2,'opacity=".6"');C(48,-159,6.200,SKIN[0]);Z()
_g=len(o);guide(338,742,430);KEEP.append((_g,len(o)));G(476,284,1);[L(f'M{-14+i*8} 10l{2-i} -16',SKIN[0],8) for i in range(3)];Z();miscaro(478,286,1.25,8)
# rays of light round the raised mushroom
[L(f'M{482+66*math.cos(a):.0f} {244+58*math.sin(a):.0f}L{482+84*math.cos(a):.0f} {244+74*math.sin(a):.0f}','#ffe9a8',4) for a in(-2.7,-2.2,-1.57,-.95,-.4,.1)]
pbas(250,618,1.35)
# man kneeling to cut a mushroom, girl with the crocheted purple hat
G(700,806,1.55);E(4,0,50,8,'#000','opacity=".2"');P('M-34 -4L-30 -34Q-6 -46 18 -30L30 -4H12L4 -18L-14 -4Z','#4a4438');P('M-38 -30Q-44 -78 -8 -88Q14 -84 18 -56L8 -28Q-14 -22 -38 -30Z','#c9ad72');P('M-38 -30Q-44 -78 -8 -88Q-26 -66 -20 -26Z','#000','opacity=".14"');C(20,-86,15,SKIN[1]);P('M34 -88L41 -81L34 -78Z',SKIN[1]);P('M7 -92Q4 -80 10 -74L15 -84Z','#b9b4ad');C(26,-88,1.900,'#2b2320');L('M24 -79q5 2 8 -1','#9c4a3a',1.800);C(26,-88,5,'none','stroke="#8a8f95" stroke-width="1.300"');P('M4 -92Q0 -106 18 -107Q38 -108 36 -94Q20 -90 4 -92Z','#23232b');L('M2 -70Q26 -56 40 -30','#c9ad72',12);C(42,-25,6,SKIN[1]);L('M44 -22l10 9','#cfd6d9',4);Z()
person(556,806,184,'#d9304f','#3f5a85','#2b2320',SKIN[0],arms=[(HIP,None),(UPR,None)],hat='wool',hatc='#8a4fb0');G(556,806,184/150);[C(-12+i*6,-150-(i%2)*6,1.800,'#e6c9f5') for i in range(5)];P('M-15 -138Q-20 -116 -13 -110L-10 -132ZM15 -138Q20 -116 13 -110L10 -132Z','#2b2320');Z()
miscaro(796,818,.8,6,True);dog(176,752,.98);squirrel(436,750,1.15)
# branch of the oak hanging into the picture
i_=len(o);L('M900 26Q760 10 640 34T500 24','#6d4c38',9);L('M700 24Q690 60 660 84M600 30Q596 60 574 86M800 18Q800 60 780 92','#6d4c38',5)
random.seed(21)
for x,y in((520,30),(550,52),(574,88),(600,62),(626,36),(650,92),(672,62),(700,40),(724,70),(752,34),(776,96),(796,58),(824,30),(850,62),(880,36),(560,18),(690,96),(812,92),(884,84)):leaf(x,y,rnd(1.900,2.700),pick(('#e8a02a','#d9822b','#f0b93f','#c98a1f','#e0b04a')),rnd(120,240),'oak')
KEEP.append((i_,len(o)))
# forest floor in front: pine needles, cones, the yellow miscaros pushing through
GP('M0 900V776Q160 742 330 768T660 838T900 800V900Z','#8a6a3a','#5f4526');random.seed(5)
for _ in range(330):x=rnd(0,900);y=rnd(790+max(0,x-330)*.1 if x<660 else 846,896);a=rnd(-.7,.7);l=rnd(12,26);L(f'M{x:.0f} {y:.0f}l{l*math.cos(a):.0f} {l*math.sin(a)*.7:.0f}',pick(('#c98f4a','#a5703a','#d9a860','#7f5528')),2)
def cone(x,y,s,r=0):G(x,y,s,1,r);E(0,-14,13,18,'#6b4326');[P(f'M{-12+abs(j-1)*2} {-26+j*8}q6 9 12 0q6 9 12 0l-3 7h-18Z',('#a5703f','#8d5a30')[j%2]) for j in range(4)];Z()
[miscaro(x,y,s,r,True) for x,y,s,r in((70,868,1.5,-6),(146,888,1.15,8),(24,894,1,-12),(222,862,1.05,4),(420,872,1.35,-4),(478,892,1,10),(362,892,.85,-8),(700,894,1.1,6),(846,888,1.45,-5),(776,884,.95,10))]
pbas(628,862,1.05);cone(292,890,1.1,20);cone(548,894,.95,-60);litter(0,900,800,896,26,1.6);G(850,786,1.45);P('M-34 0L-28 -44H28L36 0Q0 10 -34 0Z','#7a5a40');P('M-34 0L-28 -44H-10L-12 5Q-26 4 -34 0Z','#000','opacity=".2"');E(0,-44,28,9,'#d9b184');E(0,-44,17,5,'none','stroke="#a5703f" stroke-width="2"');E(0,-44,7,2.4,'#a5703f');Z();shroom(884,794,.8,'#a5622a');robin(850,716,1.45,-1)
