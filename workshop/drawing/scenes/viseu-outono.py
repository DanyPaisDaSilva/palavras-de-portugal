# from the photo: main front from the Adro: two dark square granite towers with twin bell openings and balustrades, clock only on the right one, pale front in three tiers with statues, wide arched porch, white museum wing with pointed pediments at the right; after a shower, wet stone
skyf('rainy',232,560);GR='floor';SK=3
for k,c in enumerate(('#e8695a','#f2a24a','#f6dc6a','#8fcf8a','#6fb3e0','#9a8fd6')):C(560,520,560-k*13,'none',f'stroke="{c}" stroke-width="13.5" opacity=".42"')
fc(64,56,.62);fc(70,186,.5);fc(330,60,.54);fc(424,120,.36);fc(690,62,.74);fc(842,150,.6);fc(838,322,.66);vee(760,268,1,7);birds((720,170,1.1),(752,196,.9),(130,120,1));blowing(4,690,780,310,390,1.1);blowing(2,110,130,20,60,1);starlings(846,40,26,44,26,4)
T=('#857d6b','#6c6554','#9b927e');F=('#cdc4b1','#a2977f','#e6dfce');DK='#2f2a28'
def pg(ps,f,e=''):P('M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z',f,e)
def blocks(ps,cols,mort,bw,bh,seed=1,op=1):
    """squared stones inside a polygon"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">');P(d,mort);y=min(ys);j=0
    while y<max(ys):
        x=min(xs)-r.uniform(0,bw)
        while x<max(xs):w=bw*r.uniform(.6,1.4);R(x,y,w-1.8,bh-1.8,r.choice(cols),f'opacity="{op}"');x+=w
        y+=bh;j+=1
    Z()
def statue(x,y,h,mitre=False):
    P(f'M{x-h*.2} {y}Q{x-h*.27} {y-h*.5} {x-h*.17} {y-h*.76}Q{x} {y-h*.86} {x+h*.17} {y-h*.76}Q{x+h*.27} {y-h*.5} {x+h*.2} {y}Z','#f3ecdc');P(f'M{x-h*.2} {y}Q{x-h*.27} {y-h*.5} {x-h*.17} {y-h*.76}L{x-h*.04} {y-h*.8}L{x-h*.07} {y}Z','#cfc5b0');C(x,y-h*.89,h*.1,'#f3ecdc');L(f'M{x+h*.02} {y-h*.62}L{x+h*.14} {y-h*.44}M{x+h*.04} {y-h*.4}V{y-4}','#b9ae97',2)
    if mitre:P(f'M{x-h*.1} {y-h*.95}L{x} {y-h*1.14}L{x+h*.1} {y-h*.95}Z','#f3ecdc');L(f'M{x+h*.26} {y}V{y-h*.9}q8 -8 0 -12','#e6dfce',3)
def niche(x,y,w,h,m=False):round_arch(x-w/2,y-h,w,h,'#7a705c');statue(x,y-2,h*.8,m)
def ball(x,y,s=1):P(f'M{x-9*s} {y}V{y-20*s}H{x+9*s}V{y}Z',F[0]);P(f'M{x-5*s} {y-20*s}L{x-3*s} {y-28*s}H{x+3*s}L{x+5*s} {y-20*s}Z',F[1]);C(x,y-36*s,9*s,F[2]);C(x-3*s,y-34*s,5*s,F[1],'opacity=".4"')
def obel(x,y,h,w):R(x-w*.8,y-h*.22,w*1.6,h*.22,F[0]);R(x-w*.95,y-h*.26,w*1.9,h*.05,F[2]);P(f'M{x-w*.5} {y-h*.26}L{x} {y-h}L{x+w*.5} {y-h*.26}Z',F[2]);P(f'M{x-w*.5} {y-h*.26}L{x} {y-h}V{y-h*.26}Z',F[1])
def star(x,y,r):[L(f'M{x-r*math.cos(a):.1f} {y-r*math.sin(a):.1f}L{x+r*math.cos(a):.1f} {y+r*math.sin(a):.1f}','#3f3a36',2.6) for a in(0,.785,1.57,2.356)];C(x,y,r*.4,'#3f3a36')
R(0,690,900,60,'#a5a092');KE=len(o);group('se');G(-50,15,.78)
# museum wing at the right
R(900,682,330,240,T[0]);blocks([(900,692),(1230,692),(1230,900),(900,912)],('#7f7767','#8d8574','#726a5b','#9a917f'),'#5f584a',34,19,3)
R(900,510,330,32,'#8a7f6c');R(900,512,330,7,F[0]);R(900,540,330,142,'#fbf8f0');P('M898 512L904 498H1230V512Z','#c9502f');[C(908+i*13,510,5,'#a83f26') for i in range(25)];R(900,678,330,13,F[1]);R(900,676,330,5,F[2])
for x in(978,1060,1142,1220):P(f'M{x-32} 592L{x} 560L{x+32} 592Z',F[1]);P(f'M{x-20} 588L{x} 569L{x+20} 588Z',F[2]);R(x-25,590,50,90,F[0]);R(x-17,606,34,74,'#7a2430');L(f'M{x} 606v74M{x-17} 640h34','#4f1620',2.4);L(f'M{x-26} 680v-30M{x+26} 680v-30','#3a3a40',2.4)
R(918,776,54,112,F[0]);R(926,786,38,100,'#1f4a3c');L('M945 786v100','#123026',2.4);L('M1150 742h16','#3a3a40',4);P('M1158 748h18l-4 24h-10Z','#ffe9a8');P('M1154 748L1167 736L1180 748Z','#3a3a40');[R(912-i*3,884+i*7,140+i*8,8,(F[2],F[0])[i%2]) for i in range(5)]
# palace at the left, seen along its long wall
blocks([(40,226),(206,536),(206,924),(40,948)],('#d9cfb8','#cbbf a5'.replace(' ',''),'#e3dac5','#c2b69c'),'#a89c82',36,20,5);L('M40 220L208 532',F[1],12);L('M40 214L208 526',F[2],5)
for x,y,l in((70,352,36),(114,436,30),(148,492,26),(174,540,22)):R(x,y,l,8,F[1]);C(x+l,y+4,5,F[1])
for x,y0,y1,w in((82,432,546,17),(121,492,590,14),(152,548,622,11),(178,592,650,8),(148,664,732,11),(176,690,744,8)):pg([(x-3,y0-8),(x+w+3,y0+w-2),(x+w+3,y1+4),(x-3,y1+8)],F[2]);pg([(x,y0),(x+w,y0+w*.9),(x+w,y1),(x,y1+3)],'#4a4f5c')
pg([(60,598),(76,590),(108,628),(108,690),(130,712),(130,722),(60,690)],F[1]);pg([(64,604),(104,634),(104,686),(64,664)],F[2]);C(84,646,12,F[1]);pg([(56,690),(132,720),(132,730),(56,704)],F[2])
R(62,716,60,220,'#5a4a3e')
for x,w in((66,20),(100,17)):R(x-w*.7,714,w*1.4,16,F[2]);R(x-w/2,730,w,166,F[0]);[L(f'M{x-w/2} {742+i*15}l{w} -10',F[1],4) for i in range(11)];R(x-w*.8,896,w*1.6,44,F[1]);R(x-w*.8,894,w*1.6,7,F[2])
# towers
def tower(ps,seed,cx,top):
    blocks(ps,('#857d6b','#7a725f','#938a76','#8b7f64','#6f6857'),'#57503f',30,17,seed)
    (a,b),(c_,d_)=ps[0],ps[1];r=random.Random(seed);i=len(o);A(f'<clipPath id="lt{i}"><path d="M'+'L'.join(f'{p} {q}' for p,q in ps)+'Z"/></clipPath>');A(f'<g clip-path="url(#lt{i})">')
    for _ in range(26):x,y=r.uniform(a,c_),b+r.expovariate(1/110)+20;E(x,y,r.uniform(5,11),r.uniform(14,40),r.choice(('#b9793a','#a8743f','#c48a45')),'opacity=".5"')
    P(f'M{a-30} {b}H{a+34}L{a+16} 930H{a-60}Z','#000','opacity=".14"');Z()
tower([(228,284),(430,284),(430,920),(200,922)],3,330,284);tower([(690,300),(893,300),(934,912),(690,920)],4,795,300)
[L(f'M{a} {y}H{b}','#5f5848',5) for a,b,y in((210,382,862),(766,930,858),(778,914,624))];R(797,808,20,28,'#4f4838');R(800,811,14,22,F[2]);R(800,718,4,16,DK)
def bells(x,y,w,h):round_arch(x,y,w,h,DK);R(x+3,y+w*.6,w-6,10,'#6b3a28');P(f'M{x+w*.5-13} {y+h-4}Q{x+w*.5-9} {y+h-34} {x+w*.5} {y+h-36}Q{x+w*.5+9} {y+h-34} {x+w*.5+13} {y+h-4}Z','#5f9a86');C(x+w*.5,y+h-2,3.4,'#c9e0d2')
bells(273,303,38,70);bells(335,303,38,70);bells(766,322,34,68);bells(812,322,34,68)
def crown(x0,x1,y,cx,clock):
    P(f'M{x0-14} {y-24}H{x1+14}L{x1} {y+8}H{x0}Z',T[1]);R(x0-16,y-30,x1-x0+32,9,T[2]);R(x0-6,y-8,x1-x0+12,6,T[2])
    # little dome with lantern and star behind the balustrade
    P(f'M{cx-46} {y-32}Q{cx-42} {y-80} {cx} {y-86}Q{cx+42} {y-80} {cx+46} {y-32}Z',T[0]);R(cx-25,y-146,50,64,T[0]);R(cx-25,y-146,16,64,T[1]);[R(cx+a,y-140,7,54,T[2]) for a in(-4,12)];R(cx-30,y-150,60,8,T[2]);P(f'M{cx-26} {y-150}Q{cx-22} {y-172} {cx} {y-178}Q{cx+22} {y-172} {cx+26} {y-150}Z',T[1]);P(f'M{cx-6} {y-176}L{cx} {y-196}L{cx+6} {y-176}Z',T[2]);L(f'M{cx} {y-190}V{y-214}','#3f3a36',3);star(cx,y-214,13)
    R(x0-4,y-66,x1-x0+8,8,T[2]);[(R(a,y-58,7,28,T[2]),E(a+3.5,y-42,5,8,T[2])) for a in range(int(x0)+28,int(x1)-24,14)]
    for a in(x0+10,x1-10):R(a-14,y-68,28,40,T[0]);R(a-17,y-72,34,7,T[2]);P(f'M{a-8} {y-72}L{a-4} {y-82}H{a+4}L{a+8} {y-72}Z',T[1]);C(a,y-91,10,T[2]);P(f'M{a-3} {y-100}L{a} {y-110}L{a+3} {y-100}Z',T[2])
    if clock:R(cx+2-0,y-94,62,68,F[1]);P(f'M{cx-4} {y-94}L{cx+33} {y-112}L{cx+70} {y-94}Z',F[1]);C(cx+33,y-60,28,F[2]);C(cx+33,y-60,24,'#fffaf0');[L(f'M{cx+33+19*math.cos(q*.5236):.1f} {y-60+19*math.sin(q*.5236):.1f}L{cx+33+22*math.cos(q*.5236):.1f} {y-60+22*math.sin(q*.5236):.1f}','#2b2b33',2.4) for q in range(12)];L(f'M{cx+33} {y-60}V{y-76}M{cx+33} {y-60}l11 8','#2b2b33',3)
crown(228,430,284,334,False);crown(696,893,302,768,True);L('M334 70V-20','#5d5a56',2)
# pale front, third tier
L('M409 462V452M729 462V452',F[1],4);obel(409,466,98,22);obel(729,466,98,22)
P('M426 462Q452 440 452 380V310H690V384Q690 440 716 462Z',F[0]);P('M426 462Q452 440 452 380V310H466V462Z',F[1],'opacity=".6"');[R(x,312,24,150,F[2]) for x in(464,654)];[R(x,312,6,150,F[1]) for x in(464,654)]
P('M440 300L570 246L696 300Z',F[1]);P('M470 296L570 256L668 296Z',F[2]);L('M440 298L570 244L696 298',F[2],7);R(440,298,256,15,F[0]);R(440,310,256,5,F[1]);ball(476,284,1.1);ball(662,290,1.1)
R(561,232,18,18,F[1]);L('M570 236V182M552 198H588',F[2],8);L('M573 236V186',F[1],2.4)
P('M520 346Q570 304 622 346Z',F[1]);P('M534 342Q570 316 608 342Z',F[2]);R(526,346,90,8,F[2]);[R(x,354,12,82,F[2]) for x in(530,600)];niche(571,432,38,74,True);R(508,434,128,10,F[1]);obel(501,440,60,15);obel(641,440,60,15)
# second tier
R(380,470,382,182,F[0]);[(R(x,496,w,150,F[2]),R(x,496,6,150,F[1]),R(x-3,492,w+6,8,F[2]),R(x-3,638,w+6,10,F[1])) for x,w in((390,26),(460,24),(664,24),(730,26))];R(370,462,402,10,F[2]);R(376,472,390,14,F[1]);[R(382+i*13,474,7,9,F[2]) for i in range(30)];R(376,486,390,6,F[2])
niche(438,574,32,68);niche(708,576,32,68);[(R(x-4,530,36,80,F[1]),R(x,534,28,72,'#26303f'),L(f'M{x+14} 534v72M{x} 558h28M{x} 582h28','#5d6a7c',2)) for x in(491,625)];E(572,522,20,12,F[1]);E(572,522,15,8,'#26303f')
P('M526 562L571 538L618 562Z',F[1]);P('M542 558L571 543L602 558Z',F[2]);[R(x,562,10,80,F[2]) for x in(538,594)];niche(571,642,34,66)
# lower tier with the wide porch
R(376,672,390,216,F[0]);[(R(x,700,w,142,F[2]),R(x,700,6,142,F[1]),R(x-3,696,w+6,8,F[2]),R(x-6,838,w+12,50,F[1]),R(x-6,838,w+12,7,F[2])) for x,w in((390,26),(458,24),(666,24),(734,26))];R(364,650,412,10,F[2]);R(370,660,402,14,F[1]);[R(376+i*13,662,7,9,F[2]) for i in range(31)];R(370,674,402,6,F[2])
niche(438,766,30,64);niche(710,766,30,64)
P('M478 888V778A95 88 0 0 1 668 778V888Z',F[2]);P('M490 888V780A83 76 0 0 1 656 780V888Z',DK);P('M524 888V798A40 40 0 0 1 606 798V888Z','#5a4a3a');P('M532 888V800A32 32 0 0 1 598 800V888Z','#1d1a1a');[L(f'M{x} 786V888','#6d6458',2.4) for x in(498,510,618,630,642)];L('M490 786H656','#6d6458',4);C(566,826,9,'#ffd98a');E(566,846,18,24,'#ffd98a','opacity=".25"')
for i in range(6):a=400-i*16;b=772+i*15;R(a,886+i*8,b-a,9,F[2] if i%2 else F[0]);R(a,892+i*8,b-a,2.6,F[1])
[L(f'M{x} 700V942','#cfd3d6',5) for x in(200,212,224)]
R(1034,668,58,20,'#fffaf0');R(1034,668,58,4,'#b9322a');R(1126,606,34,74,'#5a4a3a')
[L(d,'#7a2430',7) for d in('M1122 606v74','M1164 606v74')];C(1143,632,13,SKIN[0]);P('M1128 632Q1126 612 1143 612Q1160 612 1158 632Q1150 624 1143 624T1128 632Z','#b9b4ad');C(1138,633,1.7,'#2b2320');C(1149,633,1.7,'#2b2320');L('M1139 640q4 4 8 0','#9c4a3a',1.8);P('M1124 680Q1124 648 1143 646Q1162 648 1162 680Z','#e0a83a');L('M1160 660Q1174 648 1172 632','#e0a83a',8);C(1172,630,6,SKIN[0]);R(1118,676,50,6,'#3a3a40')
Z();Z();KEEP.append((KE,len(o)))
# wet granite paving
i='wt';A(f'<defs>{grad(i,(0,"#b5b0a2"),(1,"#7f8488"))}</defs>');R(0,738,900,162,f'url(#{i})');mirror('se',742,.34);[L(f'M0 {y}H900','#6a6a68',2.2,'opacity=".5"') for y in(750,768,794,830,874)];[L(f'M{450+k*70} 738L{450+k*190} 900','#6a6a68',2.2,'opacity=".5"') for k in range(-7,8)]
puddle(520,790,86);puddle(300,868,92);puddle(772,868,100);puddle(120,776,60)
litter(0,900,752,896,46,1.5)
person(414,730,44,'#c9452f','#3a3a44','#4a3426');person(438,732,42,'#2f6a8f','#3a3a44','#8a5a2c')
# chestnut seller with his smoking cart
person(66,864,142,'#4a5a6a','#3a3230','#b9b4ad',SKIN[1],arms=[(DN,None),(FW,None)],hat='flat',neck='#c9452f',beard='#d8d4cc')
G(150,878,1.05);E(4,0,64,9,'#000','opacity=".22"');C(-34,-14,14,'#2b2b30');C(-34,-14,6,'#b9b4a8');C(38,-14,14,'#2b2b30');C(38,-14,6,'#b9b4a8');R(-52,-58,104,40,'#a5352c');R(-52,-58,104,8,'#7a241e');R(-44,-44,88,18,'#c9503f');P('M-26 -58Q-34 -86 -22 -92H22Q34 -86 26 -58Z','#7a5a48');E(0,-92,24,7,'#4a2f22');[C(rnd(-18,18),-95+rnd(-4,3),5.5,pick(('#5f2f1a','#7a3f22','#8f5230'))) for _ in range(14)];L('M52 -52L70 -66','#4a4a50',5);Z();smoke(150,770,190,20,.85,'#f4f2ee',2);[P(f'M{182+a} 822l-7 -20h14Z','#f3e6c4') for a in(0,12)]
person(252,884,140,'#c9452f','#2d3340','#4a3426',SKIN[0],arms=[(FWL,None),(HIPR,None)],hat='wool',hatc='#2f6a8f',neck='#e8b23a')
# visitors under umbrellas
person(476,886,150,'#e0a83a','#5a4a40','#8a5a2c',SKIN[0],skirt=True,arms=[(HOLD,None),('M18 -110Q32 -100 26 -118',None)],neck='#2f6a8f');umbrella(502,768,.98,'#d9362b','#f5a49a')
person(638,880,156,'#3f5f7a','#3a3230','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-32 -100 -24 -118',None),(DNR,None)],hat='flat',neck='#c9452f');person(696,884,146,'#7a4a8a','#3a3a44','#b9b4ad',SKIN[0],skirt=True,arms=[(DN,None),(HOLDR,None)],neck='#f3e6c4',bun=True)
with evergreen():umbrella(613,760,1.16,'#1f7a5a','#8fd0b0')
person(768,872,100,'#f4b41a','#2f6fa8','#4a3426',SKIN[2],arms=[(UP,None),(UPR,None)],hat='wool',hatc='#d9362b');E(760,870,9,6,'#2f6fa8');E(778,870,9,6,'#2f6fa8')
person(848,878,150,'#b5653a','#3a4a5a','#8a5a2c',SKIN[1],arms=[(HOLD,None),('M18 -110Q32 -100 26 -118',None)],neck=True);umbrella(873,764,1.02,'#2c6fb0','#bcdcf2');pigeon(360,836,1.05);pigeon(336,790,.8,-1);pigeon(404,808,.85,1,'#e8ecf0');pigeon(412,868,1.05,-1)
