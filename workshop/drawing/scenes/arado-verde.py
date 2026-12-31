# the old summer picture of the Arado with all trees green as in July
start('day',155,300)
GR='lake';SK=1
sun(760,90,40);pc(120,80,.7);pc(560,70,.6);birds((330,110,1.1),(370,134,.9),(660,150,1))
P('M0 420V210Q80 150 180 180T360 240T520 200T700 170T900 230V420Z','#8fae9a');P('M0 430V280Q120 220 230 270T420 330V430Z','#5f8f5a');P('M900 430V270Q780 220 680 270T500 340V430Z','#5a8a55')
R(0,360,900,540,'#4f7f48');random.seed(6)
for _ in range(150):x=rnd(0,900);y=rnd(300,560);(abs(x-450)>130+(y-300)*.2) and C(x,y,rnd(18,34),pick(['#3f7a42','#5a9a4b','#2f6a3a','#7aae52','#6fae4f','#4a8a45']))
# small stone bridge above the falls (from photos)
S=('#b0a899','#857c6d','#cfc7b8');P('M330 330H570V372H330Z',S[0]);pbricks([(330,372),(330,330),(570,330),(570,372)],S[1],24,.6);P('M414 372V360A36 32 0 0 1 486 360V372Z','#7fb5a0');R(326,324,248,9,S[2]);person(400,326,52,'#d9362b','#5a4a40',hat='cap');person(500,326,50,'#2c7fd0','#e8dcc0',arms=[(UP,None)],hat='straw')
# granite walls and waterfall in three steps
RC=['#a59d8f','#8a8274','#bdb5a7','#756d60','#d0c9bc']
P('M300 372H600L640 460L700 560L760 700L900 760V900H0V760L150 690L210 560L260 460Z','#8a8274')
def blk(x,y,w,h,r=0):
    c=pick(RC);G(x,y,1,1,r);P(f'M{-w/2} {h*.4}Q{-w*.56} {-h*.4} {-w*.2} {-h*.5}Q{w*.2} {-h*.6} {w*.46} {-h*.36}Q{w*.6} {h*.2} {w*.4} {h*.5}Q0 {h*.6} {-w/2} {h*.4}Z',c);P(f'M{-w/2} {h*.4}Q{-w*.56} {-h*.4} {-w*.2} {-h*.5}Q{-w*.34} {0} {-w*.1} {h*.52}Z','#000','opacity=".16"');P(f'M{-w*.1} {-h*.5}Q{w*.2} {-h*.58} {w*.42} {-h*.34}Q{w*.1} {-h*.4} {-w*.1} {-h*.5}Z','#fff','opacity=".3"');Z()
for y in range(390,770,32):
    q=(y-372)/400
    for s in(-1,1):
        for i in range(5+int(q*4)):blk(450+s*(64+q*50+i*46+rnd(-10,10)),y+rnd(-8,8),rnd(50,78),rnd(34,54),rnd(-12,12))
def fall(d,ls):P(d,'#dff3f8');[L(l,c,w) for l,c,w in ls]
fall('M414 372H486Q500 430 510 470H392Q400 430 414 372Z',[(f'M{420+i*13} 374Q{416+i*15} 420 {400+i*21} 468',('#fff','#a5dcea')[i%2],5) for i in range(6)])
P('M372 468Q450 452 530 470L556 496H350Z','#7fc8c0');fall('M392 490H508Q530 560 540 610H360Q372 550 392 490Z',[(f'M{398+i*15} 492Q{390+i*18} 550 {368+i*24} 608',('#fff','#a5dcea')[i%2],6) for i in range(8)])
[C(rnd(380,520),rnd(464,480),rnd(6,12),'#fff') for _ in range(16)]
P('M330 606Q450 588 572 608L600 640H300Z','#6fbfb8');fall('M350 632H556Q584 690 600 742H296Q320 690 350 632Z',[(f'M{358+i*17} 634Q{346+i*20} 690 {306+i*26} 740',('#fff','#a5dcea')[i%2],7) for i in range(12)])
[C(rnd(340,570),rnd(602,618),rnd(8,15),'#fff') for _ in range(20)]
# clear green pool at the bottom with bathers
GP('M0 900V780Q120 730 300 738H600Q780 730 900 790V900Z','#5fc4b8','#1f8a8f');[C(rnd(290,610),rnd(734,758),rnd(10,20),pick(['#fff','#e4f7fb'])) for _ in range(34)];ripples(790,890,20)
for x,y,w,h in((60,770,130,70),(170,752,90,54),(840,776,130,70),(730,756,90,50),(20,850,110,60),(880,860,110,60)):blk(x,y,w,h)
def sw(x,y,c,k):C(x,y,13,SKIN[k]);P(f'M{x-13} {y-3}Q{x} {y-22} {x+13} {y-3}Q{x} {y-10} {x-13} {y-3}Z',c);L(f'M{x-14} {y+10}Q{x-30} {y} {x-34} {y-18}',SKIN[k],7);E(x,y+13,26,5,'#e4f7fb')
sw(260,820,'#4a3426',0);sw(480,810,'#8a5a2c',1);sw(640,840,'#2b2b33',2);person(170,742,110,'#d9281c','#2c5fb8','#4a3426',SKIN[1],arms=[(UP,None),(UPR,None)]);person(740,744,104,'#f4b41a','#8a5ad0','#c98a4a',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw')
fish(380,870,.8);fish(540,872,.7,'#f4b41a','#d98a1c',-1)
# roe deer drinking, ferns, holly
def deer(x,y,s,f=1):G(x,y,s,f);E(0,0,40,6,'#000','opacity=".18"');[R(a,-36,6,36,'#8a5230') for a in(-26,-14,14,24)];P('M-34 -34Q-38 -66 -6 -66Q24 -66 32 -56L48 -92L60 -86L44 -40Q28 -26 0 -28Q-26 -26 -34 -34Z','#b9743f');P('M44 -92Q50 -108 64 -104L84 -94Q82 -86 66 -86Q56 -84 48 -84Z','#b9743f');C(82,-93,3.4,'#2b2320');C(62,-98,2.4,'#111');P('M48 -100L40 -118L56 -106Z','#a5612f');L('M56 -106L52 -132M54 -118L62 -128','#6b4a30',3);C(-36,-54,7,'#fff');Z()
deer(90,680,1.15);deer(800,680,1,-1);[ [L(f'M{x} {y}q{a*.6} {-26+abs(a)*.3} {a} {rnd(-6,14)}','#5fae55',5) for a in(-40,-26,-10,10,26,40)] for x,y in((250,690),(660,690),(30,640),(880,650))]
pine(140,560,1.2);pine(760,560,1.2)
