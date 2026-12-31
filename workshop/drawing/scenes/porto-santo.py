# from the photo: Porto Santo in August seen from above the sand: nine kilometres of golden beach running into the distance, sea at the right, brown bare hills and the sharp dark cone with its rocky tip at the left, white houses, low dunes with green tufts; people, sunshades and boats of high summer
import re
start('blue',611,280,[('sn',(0,'#f0cf8a'),(1,'#f2bd62')),('se',(0,'#1c62ad'),(.18,'#1f86b8'),(.5,'#26a9b2'),(1,'#5fd0bd'))])
def crag(pts,cs,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',lean=0,e=''):
    """rock face of broken stone inside the outline pts; bed: number of layers, lean: how much the layers sink to the right"""
    q=random.Random(seed);d=pts if isinstance(pts,str) else 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);ns=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)] if isinstance(pts,str) else [v for p in pts for v in p];xs=ns[0::2];ys=ns[1::2];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y+(x-min(xs))*lean:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {w*.85*lean+q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def clipd(d):k=len(o);A(f'<clipPath id="z{k}"><path d="{d}"/></clipPath><g clip-path="url(#z{k})">')
def foam(x,y,w,s=1,seed=1,slope=0):
    q=random.Random(seed);n=max(2,int(w/(9*s)))
    for i in range(n):t=i/n;C(x+w*t,y+w*t*slope+q.uniform(-4,5)*s,q.uniform(4,9)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
def para(x,y,s,c,c2='#fff'):G(x,y,s);E(6,0,34,6,'#000','opacity=".14"');L('M0 0L-6 -70','#8d5a36',4);P('M-52 -62Q-40 -104 -8 -108Q30 -106 42 -70Q-4 -84 -52 -62Z',c);P('M-24 -71Q-20 -100 -8 -108Q8 -100 14 -75Q-6 -80 -24 -71Z',c2);Z()
def towel(x,y,w,c,c2):P(f'M{x} {y}h{w}l{w*.22} {w*.34}h{-w}Z',c);[P(f'M{x+w*(.1+i*.24)} {y}h{w*.1}l{w*.22} {w*.34}h{-w*.1}Z',c2) for i in range(4)]
def along(pts,t):
    """point at the height y=t on the line pts (sorted by y)"""
    for a,b in zip(pts,pts[1:]):
        if a[1]<=t<=b[1]:return a[0]+(b[0]-a[0])*(t-a[1])/max(1e-6,b[1]-a[1])
    return pts[-1][0]
GR='none';SK=1
sun(742,82,40);pc(116,76,.74,'#fff','#d5e6ee');pc(560,48,.46,'#fff','#d5e6ee');pc(872,150,.42,'#fff','#d5e6ee');gull(258,64,1.1);birds((596,130,1.3),(640,150,1.05),(560,158,1));pc(486,176,.36,'#fff','#d5e6ee');birds((58,150,1),(92,166,.85));gull(848,54,.8,-1)
# far shore: long low table of land at the right, blue peaks in the middle
P('M600 272L640 258L700 256L780 248L860 238L900 234V282H600Z','#8fa5cc');P('M676 276L696 262L730 260L760 272Z','#6f86b0');P('M470 280L506 244L524 256L548 238L574 252L600 262L640 270L664 280Z','#7a8fb8');P('M548 238L574 252L600 262L640 270L664 280H580Z','#6579a6')
# brown bare hills
HB=('#a5764f','#8a5e3f','#c0926a','#94694a','#b5855c')
crag([(0,166),(46,170),(96,184),(140,204),(176,214),(214,236),(262,252),(330,262),(330,300),(0,300)],HB,3,300,10,26);[L(f'M{x} {y}q{a} 14 {b} {h}','#7a5236',2,'opacity=".5"') for x,y,a,b,h in((20,176,-6,4,40),(44,182,6,-2,42),(72,190,-4,8,38),(104,200,5,0,40),(136,212,-3,6,34),(160,222,4,2,28))]
P('M120 214Q160 196 196 214L238 244L180 240Z','#94694a','opacity=".7"')
crag([(378,268),(420,254),(480,250),(530,258),(570,270),(600,278),(600,292),(360,292)],HB,5,200,7,18)
# the cone, dark green-brown with a rocky tip
crag([(196,280),(238,254),(276,228),(300,206),(310,190),(318,184),(326,191),(334,204),(362,226),(398,248),(446,276),(446,290),(196,290)],('#5f5a44','#4a4636','#77704f','#6b6a45','#858055'),8,150,8,20)
P('M318 184L326 191L334 204L362 226L398 248L446 276V288H340Q352 240 318 184Z','#2f2c26','opacity=".3"');P('M306 196L312 187L318 182L326 190L331 200L322 198L316 204Z','#8f8266')
# plain with scrub, white houses with red roofs, palms and tamarisks
GP('M0 278Q200 268 420 278L606 284L560 312L420 330Q200 344 0 372Z','#8fae5c','#a9b565');random.seed(5)
for x,y in((90,290),(118,296),(146,290),(178,297),(208,290),(238,296),(270,288),(300,295),(332,290),(362,296),(396,290),(428,294),(464,290),(500,292),(20,300),(52,296)):cot(x,y,rnd(20,27),rnd(13,18),pick(('#fff','#fffaf0','#fbf0dc')),pick(('#d5623f','#c9553a')))
for x,y,r in((8,300,11),(82,300,9),(134,302,8),(196,304,9),(256,300,8),(318,302,9),(382,302,8),(450,300,8),(524,296,7),(552,294,6)):bush(x,y,r,'#3f7a3f','#5f9a4b','#94bf62')
for x,y,s in((46,322,.42),(74,326,.36),(222,316,.34),(348,312,.3),(478,304,.24)):palm(x,y,s,1 if x%4 else -1)
# ---- shoreline
SH_=[(604,284),(596,296),(574,316),(546,344),(520,380),(492,424),(470,470),(446,524),(414,590),(380,660),(338,740),(300,820),(262,905)]
S=lambda y:along(SH_,y)
# sea
wd='M604 281H900V900H262L'+'L'.join(f'{x} {y}' for x,y in reversed(SH_))+'Z';P(wd,'url(#se)');clipd(wd)
P('M604 281H900V330Q760 316 660 306T604 290Z','#1a5aa3','opacity=".55"')
P('M596 296Q640 340 660 420T690 620T700 900H250L'+'L'.join(f'{x} {y}' for x,y in reversed(SH_))+'Z','#7fdcc8','opacity=".55"')
P('M560 330Q600 400 596 500T560 700T520 900H250L'+'L'.join(f'{x} {y}' for x,y in reversed(SH_))+'Z','#c9e8b9','opacity=".5"')
Z();random.seed(12)
for y,x,w,s in((300,640,120,.3),(312,780,110,.35),(330,630,110,.42),(352,770,120,.5),(420,790,100,.7),(470,640,150,.75),(560,800,110,.85),(640,640,150,.95),(700,800,120,1),(780,600,150,1.1),(850,760,150,1.15)):crest(x,y,w,s,'#e6f8f4','#8fdcd2')
# foam: lace that runs up the sand
def lace(off,w,c,seed,op=1):
    q=random.Random(seed);y=290;pl=[];pr=[]
    while y<=915:k=(y-272)/620;pl.append((S(min(y,900))+off*k+q.uniform(-7,7)*k*2,y));pr.append((S(min(y,900))+(off+w)*k+q.uniform(-7,7)*k*(1+w/70),y));y+=8+16*k
    k=1.06;pl.append((S(900)+off*k,925));pr.append((S(900)+(off+w)*k,925));P('M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in pl)+'L'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in reversed(pr))+'Z',c,f'opacity="{op}" stroke="{c}" stroke-width="3" stroke-linejoin="round"')
    return q
lace(-26,90,'#c99a52',1,.55);lace(-6,150,'#fff',2,.96);lace(214,34,'#fff',6,.92)
q=random.Random(4)
for _ in range(210):
    y=300+590*q.random()**.8;k=(y-272)/620;x=S(y)+q.uniform(22,138)*k;E(x,y,q.uniform(6,16)*k,q.uniform(3.5,8)*k,q.choice(('#a5e0cf','#bfe8d2','#8fd8c9')))
for _ in range(60):
    y=320+570*q.random();k=(y-272)/620;x=S(y)+q.uniform(220,254)*k;E(x,y,q.uniform(5,12)*k,q.uniform(3,5)*k,'#8fd8c9')
# ---- the golden sand
sand='M604 284L'+'L'.join(f'{x} {y}' for x,y in SH_[1:])+'L262 905H-5V356Q60 350 130 340T300 322T460 304T604 284Z';P(sand,'url(#sn)');clipd(sand);lace(-74,72,'#d9a352',3,.75)
for _ in range(170):y=q.uniform(330,890);k=(y-272)/620;x=q.uniform(0,S(y));L(f'M{x:.0f} {y:.0f}q{10+20*k:.0f} {-2-5*k:.0f} {20+40*k:.0f} 0',q.choice(('#dba24a','#fbe0a5')),1.2+2*k,'opacity=".6"')
Z()
# dunes with tufts
P('M0 332Q60 318 120 334T250 324T360 316T470 304L520 300Q440 316 380 324T240 340T110 356T0 376Z','#f7dda0');P('M0 352Q70 340 130 352T260 336Q200 356 110 364T0 382Z','#d9a65a','opacity=".6"')
random.seed(3);tufts(0,330,330,364,46,('#5f8f3f','#8fae4a','#a9bf5f'));tufts(330,480,310,322,14,('#5f8f3f','#8fae4a'));[bush(x,y,r,'#4f8a3f','#6fa54b','#a5c95f') for x,y,r in((40,344,13),(150,340,11),(222,336,10),(296,330,8),(96,362,10))]
palm(24,396,.8);palm(66,388,.62,-1)
_pp=person
def person(x,y,h,top='#3f8fd0',leg='#2d3340',hair='#4a3426',skin=None,**k):
    if k.get('skirt'):return _pp(x,y,h,top,leg,hair,skin,**k)
    sk=skin or SKIN[0];_pp(x,y,h,top,sk,hair,sk,**{**k,'arms':None});G(x,y,h/150,k.get('f',1));P('M-20 -76L-20 -40H-2L0 -50L2 -40H20L20 -76Z',leg);P('M-20 -76L-20 -40H-12L-9 -76Z','#000','opacity=".18"')
    for d,c in k.get('arms') or ():L(d,c or top,10);v=d.replace('Q',' ').replace('M',' ').split();C(float(v[-2]),float(v[-1]),6,sk)
    Z()
# ---- a row of sunshades beside the water, small far away, big near us
UC=('#d9362b','#2c7fd0','#f4b41a','#1b8a4b','#e2618a','#8a5ad0','#f08a24')
for i,(x,y) in enumerate(((548,322),(530,330),(508,342),(484,356),(452,372),(508,364),(420,362),(388,374))):k=(y-272)/620;para(x,y,.16+1.35*k,UC[i%7],('#fff','#ffe9a8')[i%2])
for x,y,c,d in((566,322,'#d9362b','#2c5f9a'),(560,334,'#f4b41a','#fff'),(470,390,'#e2618a','#fff'),(436,398,'#1b8a4b','#f3e6cd')):_pp(x,y,12+160*(y-272)/620,c,d,skin=pick(SKIN))
for x,y,w,c,c2 in((352,404,34,'#2c7fd0','#fff'),(262,424,42,'#d9362b','#ffe9a8'),(150,436,46,'#f4b41a','#1b8a4b')):towel(x,y,w,c,c2)
para(356,414,.42,'#f4b41a','#fff');para(262,436,.5,'#1b8a4b','#fff');para(148,450,.55,'#e2618a','#fff')
def lying(x,y,s,sk,c,h,f=1):G(x,y,s,f);E(4,8,64,9,'#000','opacity=".12"');L('M-22 0L52 4',sk,11);L('M-22 0H8',c,14);C(-42,-4,12,sk);P('M-54 -2Q-54 -18 -40 -17Q-34 -12 -46 -8Q-46 0 -54 -2Z',h);L('M-26 -2Q-34 -18 -46 -14',sk,7);Z()
lying(286,436,.38,SKIN[1],'#2c7fd0','#4a3426');lying(182,452,.42,SKIN[0],'#d9362b','#8a5a2c')
person(410,446,58,'#fff','#2c7fd0','#4a3426',SKIN[1],hat='straw');person(444,470,46,'#f4b41a','#d9362b','#8a5a2c',SKIN[0],arms=[(UP,None),(DNR,None)])
# paddle ball
def boyp(x,y,h,c,sk,hr,f=1):person(x,y,h,sk,c,hr,sk,arms=[(DN,None),('M18 -108Q34 -112 46 -128',None)],f=f);G(x,y,h/150,f);L('M46 -128L52 -140','#8d5a36',5);E(57,-152,11,14,'#d9362b');Z()
boyp(60,530,88,'#2c7fd0',SKIN[1],'#2b2320');boyp(214,540,90,'#f4b41a',SKIN[0],'#8a5a2c',-1);C(138,420,.1,'#fff');C(140,424,6,'#fff')
# big sunshade, grandmother in a low chair with a book, cool box
def chair(x,y,s,c='#2c7fd0'):
    G(x,y,s);E(0,2,48,7,'#000','opacity=".15"');L('M-34 0L22 -52M34 0L-26 -50','#a5703a',5);P('M-32 -92L-22 -40H30L26 -34H-26L-40 -90Z',c);Z()
para(92,716,1.6,'#d9362b','#fff6e2');G(126,716,1);E(0,0,46,7,'#000','opacity=".15"');L('M-34 0L-26 -34H34L38 0','#8d5a36',5);P('M-46 -96L-26 -30H38V-38H-16L-36 -98Z','#2c7fd0');P('M-34 -92Q-30 -104 -14 -102Q4 -100 6 -84L10 -44H-16Z','#8a5ad0');P('M-14 -46Q14 -58 40 -46L46 -4H34L28 -30H-6Z','#f4b41a');E(42,-2,10,5,SKIN[0]);R(-15,-112,9,12,SKIN[0]);C(-10,-122,13.5,SKIN[0]);P('M-24 -122Q-24 -140 -8 -138Q4 -136 3 -128Q-10 -132 -14 -114Q-24 -112 -24 -122Z','#d9d5cc');E(-8,-133,25,6,'#e8c667');P('M-22 -134Q-20 -150 -8 -150Q6 -150 7 -134Z','#f0d584');R(-22,-138,29,4,'#d9362b');C(-3,-122,1.6,'#2b2320');L('M-6 -115q5 3 8 -1','#9c4a3a',1.8);L('M-8 -88Q10 -66 28 -76',  '#8a5ad0',9);C(29,-77,5.5,SKIN[0]);P('M22 -94L38 -98L44 -76L28 -72Z','#1f7a5a');P('M38 -98L54 -92L58 -72L44 -76Z','#2f9a72');Z()
R(180,684,44,30,'#fff','rx="4"');R(180,684,44,9,'#d9362b','rx="4"');L('M188 684Q202 664 216 684','#d9362b',4)
# children with a sand castle, bucket and spade
def castle(x,y,s):
    G(x,y,s);E(0,1,62,8,'#000','opacity=".14"');P('M-54 0L-46 -24H-38V-52H-32V-44H-26V-52H-20V-44H-14V-52H-8V-26H8V-52H14V-44H20V-52H26V-44H32V-52H38V-24H46L54 0Z','#d9943f');P('M-54 0L-46 -24H-38V-52H-32V-28L-36 0Z','#b5732a');P('M-20 -52V-78H-13V-70H-6V-78H6V-70H13V-78H20V-26H-20Z','#e3a24f');P('M-20 -52V-78H-13V-26H-20Z','#c08034');round_arch(-9,-22,18,22,'#8a5228');L('M0 -78v-24','#7a4a2c',3);P('M0 -102l20 7l-20 7Z','#d9362b');[C(a,-9,4,'#fff6e2') for a in(-40,-26,26,40)];Z()
person(66,866,132,'#f4b41a','#2c7fd0','#8a5a2c',SKIN[0],hat='straw',arms=[(HOLD,None),(FW,None)]);G(116,784,.9);P('M-14 -20H14L10 6H-10Z','#d9362b');L('M-14 -20Q0 -40 14 -20','#fff',3);Z()
castle(166,872,1.05);person(248,846,112,'#e2618a','#fff','#4a3426',SKIN[1],skirt=True,arms=[(FWL,None),(UPR,None)],hat='straw')
[C(x,y,r,c) for x,y,r,c in((20,888,6,'#f5dfd0'),(212,890,5,'#e8a58a'))]
# grandparents walking hand in hand at the edge of the water, a child running before them
person(292,640,140,'#fffaf0','#4f8fc4','#b9b4ad',SKIN[1],hat='straw',arms=[(DN,None),('M18 -110Q30 -90 34 -74',None)]);person(348,632,132,'#1b8a4b','#fffaf0','#d9d5cc',SKIN[0],skirt=True,hat='wide',arms=[('M-18 -110Q-26 -92 -24 -72',None),(UPR,None)]);dog(250,650,.42,'#fff','#8a5a36')
C(206,614,17,'#fff');P('M190 608Q206 624 222 608L223 616Q206 632 189 616Z','#d9362b');C(206,601,4,'#2c7fd0')
# ---- on the water
def swim(x,y,s,sk,h,arm=True,cap=None):
    G(x,y,s);E(0,2,34,7,'#e9fbf6','opacity=".8"');C(0,-11,11,sk);P('M-11 -12Q-12 -26 0 -26Q12 -26 11 -12Q5 -18 -11 -12Z',cap or h);L('M-3 -6q4 3 7 0','#9c4a3a',1.6)
    if arm:L('M-14 0Q-26 -18 -22 -30M14 0Q26 -18 24 -30',sk,7)
    Z()
def ring(x,y,s,c,sk,h):G(x,y,s);E(0,6,42,9,'#e9fbf6','opacity=".8"');E(0,0,34,14,c);[P(f'M{a-6} -13h10v27h-10Z','#fff','opacity=".85"') for a in(-20,20)];E(0,-5,17,6,'#5a3f34');R(-10,-28,20,24,sk,'rx="7"');C(0,-36,12,sk);P('M-12 -36Q-13 -52 0 -52Q13 -52 12 -36Q5 -44 -12 -36Z',h);C(-4,-36,1.6,'#2b2320');C(5,-36,1.6,'#2b2320');L('M-4 -30q4 3 8 0','#9c4a3a',1.6);L('M-10 -22L-28 -12M10 -22L28 -12',sk,7);Z()
swim(640,384,.5,SKIN[0],'#4a3426');swim(614,420,.6,SKIN[1],'#8a5a2c');ring(636,520,1.05,'#d9362b',SKIN[1],'#4a3426');swim(560,610,1,SKIN[0],'#8a5a2c');swim(520,704,1.1,SKIN[2],'#2b2320',True,'#d9362b')
sail(706,340,.36,'#fff');sail(860,318,.24,'#f4b41a');sail(620,300,.15);sail(800,300,.16)
G(812,420,.92);E(0,6,70,9,'#1c7f8f','opacity=".45"');P('M-70 -14H64Q74 -14 70 -2Q60 8 40 8H-56Q-72 4 -70 -14Z','#fff');R(-70,-8,138,6,'#d9362b');P('M-6 -14L10 -38H34L42 -14Z','#a9dcf0');R(-50,-24,30,10,'#2c7fd0');Z();bust(784,408,56,'#f4b41a','#fff',hat='cap',skin=SKIN[1]);foam(712,430,40,.8,3)
def pedal(x,y,s):
    G(x,y,s);E(0,10,96,12,'#17808a','opacity=".45"')
    Z();bust(x-20*s,y-16*s,96*s,'#d9362b',hair='#4a3426',skin=SKIN[1],hat='straw',arms=[(HOLD,None),(FW,None)]);bust(x+26*s,y-16*s,92*s,'#fff',hair='#8a5a2c',skin=SKIN[0],arms=[(HOLD,None),(UPR,None)])
    G(x,y,s);P('M-92 -10Q-60 -26 -40 -22V-46Q-40 -52 -34 -52H-26V-24H56L92 -12Q96 8 74 12H-74Q-96 8 -92 -10Z','#f4b41a');P('M-92 -4H94Q92 10 74 12H-74Q-92 10 -92 -4Z','#e08a1c');[C(a,2,4,'#fff') for a in(-60,-30,0,30,60)];Z()
pedal(776,592,.98)
# paddle board, dolphins, kayak
E(752,742,84,9,'#17808a','opacity=".35"');P('M664 736Q750 716 840 734Q836 750 750 752Q676 750 664 736Z','#fff');P('M664 736Q750 716 840 734L836 738Q750 726 668 740Z','#e2618a');person(748,738,128,'#2c7fd0','#d9362b','#4a3426',SKIN[1],arms=[('M18 -106Q34 -92 40 -80',None),('M-18 -108Q4 -112 34 -122',None)]);L('M782 628L792 766','#8d5a36',5);P('M786 752h12l6 34h-14Z','#f4b41a')
dolphin(852,840,.62,-1);dolphin(662,846,.74);foam(604,868,64,.9,6);foam(812,866,56,.8,7);dolphin(870,520,.0001)
P('M420 838Q520 812 620 840Q560 866 520 866T420 838Z','#1b8a4b') if 0 else None
ring(470,826,1.25,'#f4b41a',SKIN[0],'#8a5a2c')
gull(700,464,.9,-1);kite(396,128,1.05,'#d9362b','#f4b41a');L('M396 176Q430 300 446 416','#6d7a86',1.4,'opacity=".7"')
stand(330,884,.0001)
