# from the photo: the village from the level of the river; schist and stone houses with slate roofs, one white wall, red-brown window frames, wooden verandas; small arched stone bridge in the distance, green lantern posts on the grassy bank at the right, orange and red trees, hill in the mist, everything mirrored in the still water
skyf('mist',377,440);GR='lake';SK=1
GREEN=.0
random.seed(31)
fc(470,48,.6);fc(690,44,.72);fc(866,84,.44);birds((560,96,1.1),(596,120,.9),(790,30,1),(336,34,.9));vee(610,170,.8,7)
WL=442
group('vil')
# the hill: heath, small oaks, pines in the mist
P('M380 330Q520 270 640 214Q780 140 900 96V450H380Z','#a5a27a');P('M430 340Q560 300 700 262Q820 226 900 214V450H430Z','#b59a80')
woods(300,30,7,13,8,470,640,('#8f9a6a','#a58f55','#7f8f6a'));r=random.Random(4);k0=len(o)
for _ in range(120):x=r.uniform(560,900);y0=330-(x-430)*.47;y=r.uniform(max(120,y0+12),330);C(x,y,r.uniform(5,11),r.choice(('#a8a266','#b5895a','#8f9a6a','#c9a55a','#a5705a','#c4844a')))
KEEP.append((k0,len(o)));mistband(236,46,.55);mistband(300,34,.4)
with evergreen():
    for x,y,s in((560,338,.62),(592,344,.74),(708,330,.66),(738,336,.56)):
        for j in range(4):P(f'M{x-34*s*(1-j*.2):.0f} {y-22*s-j*26*s:.0f}Q{x} {y-34*s-j*26*s:.0f} {x+34*s*(1-j*.2):.0f} {y-22*s-j*26*s:.0f}L{x} {y-70*s-j*26*s:.0f}Z',('#4f7f74','#5f9184')[j%2])
        R(x-3*s,y-24*s,6*s,24*s,'#6b5a4c')
SLT=('#666c76','#4c525c','#868d97');STO=('#ab8f70','#947857','#bfa584','#80684c','#a07f5c','#b7966c')
def slate(ps,seed,n=60):
    """roof of slates inside the polygon ps"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,SLT[0]);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];y=min(ys)
    while y<max(ys):
        x=min(xs)-r.uniform(0,14)
        while x<max(xs):w=r.uniform(12,22);R(x,y,w-1.500,8.500,r.choice(('#666c76','#737a85','#5a606a','#868d97','#7a7f80')));x+=w
        L(f'M{min(xs)} {y+9:.1f}H{max(xs)}',SLT[1],1.300);y+=9.500
    Z();L(d,SLT[1],3)
def rw(x,y,w,h,cur=True):
    """window with the red-brown frame of the village"""
    R(x-5,y-5,w+10,h+10,'#d9c4a4');R(x,y,w,h,'#8a3422');R(x+4,y+4,w-8,h-8,'#33404f')
    if cur:P(f'M{x+4} {y+4}h{w*.3}q-2 {h*.4} -{w*.3} {h*.6}Z','#f3ece0');P(f'M{x+w-4} {y+4}h-{w*.3}q2 {h*.4} {w*.3} {h*.6}Z','#f3ece0')
    R(x+w/2-2,y,4,h,'#8a3422');R(x,y+h*.36,w,2.500,'#8a3422')
# houses farther away on the slope
for x,y,w in((640,322,50),(800,300,56),(858,306,50)):R(x,y-26,w,26,'#cdb79a');bricks(x+2,y-24,w-6,22,10,'#a58f70');P(f'M{x-6} {y-24}L{x+w*.2} {y-46}H{x+w*.8}L{x+w+6} {y-24}Z','#8a909a');win(x+w*.2,y-18,9,11,'#f3ece0');win(x+w*.62,y-18,9,11,'#f3ece0')
smoke(690,274,70,16,.45,'#fff',5)
# coloured trees round the bridge
for x,y,s,h in((520,372,.62,'gold'),(664,392,.72,'red'),(612,366,.6,'orange'),(748,404,.92,'orange'),(806,410,.84,'gold'),(880,414,1.05,'red')):ft(x,y,s,h)
# the old bridge with its two unequal arches
P('M500 442V368Q560 344 612 350Q660 354 700 372V442Z','#a8977e');schist(500,362,200,80,('#a8977e','#94836b','#bbaa90','#857560'),9,'#75664f',5);P('M500 372Q560 346 612 350Q660 354 700 374V350H500Z','#b9b08a','opacity="0"');L('M498 370Q560 342 612 347Q662 351 704 372','#c9b99a',8)
for x,w,h in((556,64,54),(648,34,34)):P(f'M{x-w/2-5} 442V{442-h*.45}Q{x-w/2-3} {442-h-6} {x} {442-h-6}Q{x+w/2+3} {442-h-6} {x+w/2+5} {442-h*.45}V442Z','#c9b99a');P(f'M{x-w/2} 442V{442-h*.45}Q{x-w/2} {442-h} {x} {442-h}Q{x+w/2} {442-h} {x+w/2} {442-h*.45}V442Z','#3f3a3a');L(f'M{x-w/2-2} 442V{442-h*.45}Q{x-w/2-1} {442-h-3} {x} {442-h-3}Q{x+w/2+1} {442-h-3} {x+w/2+2} {442-h*.45}V442','#857560',5,'stroke-dasharray="1.500 6"')
person(604,349,44,'#c9452f','#3a332c','#4a3426',neck='#fff6e2',hat='flat');person(626,350,42,'#2f6a8f','#5a3a4a','#b9b4ad',SKIN[0],skirt=True,scarf='#e0a83a')
# far big house with the two wooden verandas
P('M318 392V150L352 118L470 146V392Z','#a58a6c');schist(320,150,82,230,('#a58a6c','#8f7556','#b89c7c','#7d664c'),11,'#6b563f',8);R(400,150,74,230,'#b9a184');R(400,150,74,230,'#000','opacity=".08"')
slate([(300,152),(344,100),(436,96),(490,150)],3);R(438,72,16,42,'#c98a5a');R(434,68,24,6,'#8a5a3c');R(352,70,14,36,'#a58a6c');R(348,66,22,6,'#6b563f')
[rw(x,y,18,26,False) for x,y in((336,176),(368,178),(350,238))]
for y in(206,268):
    R(398,y-46,82,48,'#4a3426');[R(x,y-40,14,40,'#6b4630') for x in(412,448)];R(394,y,92,6,'#7a5a40');R(394,y-22,92,4,'#8d6c4c');[R(396+i*8,y-20,3.500,20,'#a08360') for i in range(12)]
[R(x,150,5,232,'#5f4630') for x in(396,436,478)]
with evergreen():[(C(x,y,7,'#4f7f4a'),C(x+5,y-4,4.500,c)) for x,y,c in((404,180,'#d9452b'),(422,181,'#e0a83a'),(462,180,'#d9452b'),(410,242,'#e2618a'),(456,242,'#e0a83a'))]
# red creeper climbing the wall, garden shed with red doors
k0=len(o);r=random.Random(8);[leaf(300+r.gauss(0,15),r.uniform(170,330),r.uniform(.7,1.150),r.choice(('#c4522f','#d9702f','#a53a28','#e08a3a'))) for _ in range(120)];KEEP.append((k0,len(o)))
R(318,322,80,70,'#8f7556');slate([(312,326),(322,308),(396,308),(406,326)],6);R(330,334,24,58,'#8a2f22');R(358,334,24,58,'#8a2f22');[L(f'M{x} 334V392','#5f1f18',1.500) for x in(338,346,366,374)]
# the stone house in front: gable side and long side
P('M150 392V84L278 128V392Z','#a58a6c');schist(152,84,72,308,STO,12,'#75604a',11);schist(224,112,56,280,('#c4ab8a','#b0946f','#d1ba9a','#a08562'),11,'#8a7256',12)
P('M224 112L280 130V392H224Z','#fff','opacity=".10"');P('M150 40L302 110L298 140L150 80Z',SLT[0]);[L(f'M150 {50+i*10}L300 {118+i*8}',SLT[1],1.500) for i in range(3)];L('M150 80L298 141',SLT[1],4);P('M150 40V84L224 113L280 132V120L150 60Z','#000','opacity="0"')
rw(160,174,48,34);[rw(x,258,20,13,False) for x in(158,192)];R(160,300,52,46,'#d9c4a4');R(164,304,44,38,'#33404f');[L(d,'#d5d0c6',1.800) for d in[f'M{164+i*9} 304v38' for i in range(1,5)]+[f'M164 {304+i*9}h44' for i in range(1,4)]]
[R(x,y,10,26,'#efe6d5') or R(x+2,y+2,6,22,'#4a5a6a') for x,y in((234,176),(256,184),(234,300),(256,304))];P('M238 226L272 234V252L238 244Z','#b5c4cf')
# white wall above, stone below, big slate roof with its chimney
R(24,132,126,130,'#f3ebdd');R(24,132,126,130,'#000','opacity=".02"');schist(50,258,100,134,STO,13,'#75604a',14);R(24,254,126,7,'#7a5a40');rw(52,152,36,36)
slate([(-10,136),(-10,44),(136,40),(156,136)],2);R(118,18,24,66,'#bfa584');R(118,18,9,66,'#94785a');R(113,12,34,8,'#d9c9b0');R(116,0,28,6,'#7a6a58');R(28,18,26,30,'#5f8f8a');R(24,12,34,8,'#4f7a76')
smoke(130,4,20,10,.5,'#fff',2)
R(78,290,42,102,'#7a2f20');R(72,284,54,7,'#d9c4a4');[L(f'M{x} 294V390','#521d14',1.800) for x in(92,106)];C(112,344,3,'#e0b04a')
# dark veranda at the left edge
P('M-10 392V170L40 196L62 206V392Z','#6b563f');slate([(-10,196),(-10,164),(70,196),(66,208)],9);R(-4,212,60,50,'#3f2d22');R(-6,238,68,40,'#7d6a55');[L(f'M{x} 240V278','#5a4a3a',2) for x in range(2,62,8)];R(-6,234,68,6,'#94806a');R(-4,280,54,112,'#5a4336');R(4,296,26,96,'#8a2f22');[C(x,232,6,c) for x,c in((8,'#d9452b'),(22,'#e0a83a'),(38,'#d9452b'),(52,'#e2618a'))]
# wall along the river, plants, pumpkins put out in the sun
schist(-4,388,330,56,('#8f8070','#7a6c5c','#a09080','#6b5e50'),11,'#564a3e',21);R(-4,384,330,7,'#b5a58f');schist(322,398,186,46,('#a59078','#8f7a62','#b8a48a'),10,'#6b5a48',22);R(322,394,186,6,'#c4b498')
[pumpkin(x,386,.42) for x in(176,200,222)];woodpile(292,386,.42,4)
k0=len(o);[C(rnd(330,508),438-rnd(0,26),rnd(5,11),pick(('#c9a53a','#8f8f3a','#b5653a','#d9b84a','#6f7f3a','#a5452f'))) for _ in range(60)];[C(rnd(4,320),440-rnd(0,8),rnd(3,7),pick(('#7f8f3f','#a59a45','#c9a53a'))) for _ in range(34)];KEEP.append((k0,len(o)))
[bush(x,390,14,'#a5452f','#d9702f','#e8a04a') for x in(250,140)];person(68,386,74,'#8a4a8f','#4a3a34','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],scarf='#c9452f',apron='#f3ead8')
bare(486,398,.92,leaves=22)
# washing place with a slate roof on posts
[R(x,392,4,36,'#5a4636') for x in(704,732,760)];slate([(692,394),(702,376),(764,376),(776,394)],16);R(700,424,68,10,'#a59a8c')
# green lantern posts
def lamp2(x,y,s):
    G(x,y,s);R(-3.200,-150,6.400,150,'#2f5f52');R(-6,-60,12,60,'#2f5f52');R(-9,-12,18,12,'#2f5f52');R(-14,0,28,20,'#a59a8c');P('M-15 -182L-9 -154H9L15 -182Z','#fff0c4');[L(d,'#2f5f52',2) for d in('M-15 -182L-9 -154','M15 -182L9 -154','M0 -182V-154')];P('M-18 -182L0 -200L18 -182Z','#2f7a66');C(0,-202,3.500,'#2f7a66');R(-11,-156,22,4,'#2f5f52');Z()
with evergreen():lamp2(690,424,.62);lamp2(734,430,.86);lamp2(840,436,1.32)
R(640,430,260,20,'#b5a045')
Z()
# still water with the mirror picture
i='rv';A(f'<defs>{grad(i,(0,"#b9bfc9"),(.4,"#c3cad8"),(1,"#7f93ad"))}</defs>');R(0,WL,900,460,f'url(#{i})');k0=len(o);mirror('vil',WL,.62);KEEP.append((k0,len(o)))
R(0,WL-1,640,4,'#5a5046','opacity=".45"')
# grassy bank with the path at the right
GP('M620 442Q700 436 760 440T900 446V520Q800 508 730 480Q680 462 620 442Z','#c9b23f','#a58f35');P('M690 436Q790 432 900 442V456Q800 446 690 440Z','#dccaa8');litter(680,890,446,496,26,1.300);with_=0
person(790,458,84,'#c9452f','#3a4a5a','#4a3426',SKIN[1],arms=[(HIP,None),(HOLDR,None)],neck='#e0a83a',hat='wool',hatc='#2f6a8f');dog(872,474,.46,'#8d8a90','#4a4a55',-1)
L('M20 520H190M250 560H420M480 500H610M560 640H700M80 660H230M760 590H880M640 548H740M330 700H480','#e9eef4',2.600,'opacity=".6"');ripples(520,725,22,'#e9eef4',x0=20,x1=880)
random.seed(77);litter(20,880,500,745,30,1.900);duck(560,560,1.05);duck(622,586,1.05,-1);duck(488,606,.85);swan(760,672,1.0,-1)
rowboat(250,650,1.0,'#7a4a2c','#c9a25a');[leaf(x,y,1) for x,y in((230,628),(262,630))]
# near bank: mushrooms and chestnuts, bread from the common oven, old friends in warm clothes
GP('M0 900V784Q140 742 300 764T560 796Q720 812 900 756V900Z','#b0a045','#7f7034');P('M0 784Q140 742 300 764T560 796Q720 812 900 756','none','stroke="#d9c468" stroke-width="6"');litter(0,900,800,896,56,1.800)
person(82,888,176,'#5a4a6a','#2f2a30','#b9b4ad',SKIN[0],skirt=True,long=True,arms=[(HOLD,None),(HOLDR,None)],scarf='#3a3440',apron='#d9c9b0');bread(82,790,.62)
person(174,892,168,'#c9452f','#4a4038','#4a3426',SKIN[0],skirt=True,long=True,arms=[(FWL,None),(HIPR,None)],neck='#f0c14b',bun=True);basket(254,890,1.1,'mushrooms');shroom(306,888,1);shroom(330,892,.75,'#c98f4a')
cat(386,884,.85,'#d9853a','#a5602a');basket(462,892,1.15,'chestnuts');burr(514,882,.95);nut(536,890,1.1,16);burr(552,874,.75);robin(600,858,1.1)
person(690,890,178,'#4a6a4a','#3f362f','#c9c4bc',SKIN[1],arms=[(FWL,None),(HIPR,None)],hat='flat',neck='#c9452f',beard='#e0dcd2',vest='#6b4a34');L('M633 764L624 892','#7a5236',6.500)
sheep(850,868,.88,1,'#efe6d2');sheep(796,890,1.1,-1)
