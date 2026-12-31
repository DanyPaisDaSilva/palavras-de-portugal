# from the photo: swimmers in the dark clear inlet between jagged black-brown lava, seen from the rocks above; yellowish band at the waterline, painted yellow sun and white words on the rock, low rocks with surf further out, flat horizon. Summer: bathers, parasols, ladders
start('blue',1141,190,[('deep',(0,'#2f7fb0'),(.3,'#1f6a9a'),(1,'#124a72'))])
GR='sea';SK=1
r=random.Random(5)
LVC=('#3a3230','#4a3f3b','#2c2625','#5a4c46','#66564e','#423836')
def jag(ps,amp=7,step=16,seed=1):
    """turns corner points into a rough lava outline"""
    q=random.Random(seed);out=[]
    for (a,b),(c,d) in zip(ps,ps[1:]+ps[:1]):
        n=max(1,int(math.hypot(c-a,d-b)/step))
        for i in range(n):t=i/n;out.append((a+(c-a)*t+q.uniform(-amp,amp),b+(d-b)*t+q.uniform(-amp,amp)))
    return out
def lava(ps,n,s=1,seed=1,amp=7,step=16,band=None,cs=LVC,base='#352d2b',by=0):
    """rough dark lava rock with facets; band: yellowish line at the water's edge"""
    q=random.Random(seed);pp=jag(ps,amp,step,seed);d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in pp)+'Z';i=f'l{len(o)}'
    if band:A(f'<clipPath id="b{i}"><rect x="-20" y="{by}" width="940" height="940"/></clipPath><g clip-path="url(#b{i})">');P(d,'none',f'stroke="{band}" stroke-width="{9*s:.0f}" stroke-linejoin="round"');Z()
    P(d,base);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">');xs=[a for a,_ in pp];ys=[b for _,b in pp]
    for b in sorted(q.uniform(min(ys),max(ys)) for _ in range(n)):
        a=q.uniform(min(xs),max(xs));k=s*q.uniform(9,24);c=q.choice(cs);P(f'M{a-k:.0f} {b+k*.5:.0f}L{a-k*q.uniform(.4,.8):.0f} {b-k*q.uniform(.4,.8):.0f}L{a+k*q.uniform(-.1,.4):.0f} {b-k*q.uniform(.7,1.1):.0f}L{a+k*q.uniform(.7,1.1):.0f} {b-k*.2:.0f}L{a+k*.6:.0f} {b+k*.6:.0f}Z',c)
        if q.random()<.5:L(f'M{a-k*.5:.0f} {b-k*.5:.0f}L{a+k*.2:.0f} {b-k*.85:.0f}L{a+k*.8:.0f} {b-k*.25:.0f}','#8a786c' if q.random()<.6 else '#75645a',2*s**.5,'opacity=".7"')
    Z();return d
sun(90,74,36)
for x,y,s in((246,60,.72),(420,100,.5),(560,46,.62),(730,96,.66),(860,44,.5)):pc(x,y,s,'#fff','#cfe3f0')
birds((330,130,1),(360,146,.8),(640,132,.9));gull(172,128,.62)
R(0,168,900,740,'url(#deep)');R(0,168,900,3,'#bfe0f0');sail(120,196,.24,'#fff','#c9301f');sail(196,192,.18,'#f4b41a');P('M20 186h46l-6 9h-34Z','#fff');R(32,178,18,8,'#e8ecef')
for _ in range(150):
    y=176+720*r.random()**1.1;k=.3+(y-170)/700;x=r.uniform(-10,900);w=r.uniform(30,70)*k;L(f'M{x:.0f} {y:.0f}q{w*.25:.0f} {-6*k:.0f} {w*.5:.0f} 0t{w*.5:.0f} 0',r.choice(('#3f8fc0','#2a78a8','#5fa9d0','#7fc4de')),2+1.6*k,'opacity=".6"')
# clear shallow water over pale stones
for x,y,a,b,c,op in((470,520,210,84,'#1f8f9a',.6),(560,560,170,74,'#2fb5a5',.6),(420,480,90,34,'#3fc4b0',.55),(560,540,96,38,'#6fe0c0',.5),(640,600,84,44,'#5fd6b5',.55),(700,680,90,56,'#3fc4b0',.6),(330,800,150,70,'#1f8f9a',.6)):i=f'rg{len(o)}';A(f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{min(1,op*1.5)}"/><stop offset=".6" stop-color="{c}" stop-opacity="{op}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>');E(x,y,a*1.15,b*1.2,f'url(#{i})')
[E(r.uniform(400,690),r.uniform(470,640),r.uniform(9,20),r.uniform(5,9),r.choice(('#b5e8c9','#8fd6b5','#cfeec9')),'opacity=".5"') for _ in range(26)]
YB='#c9a545'
def foam(x,y,w,h,n,seed=1):
    q=random.Random(seed)
    for _ in range(n):a=q.uniform(0,6.283);d=math.sqrt(q.random());C(x+w*d*math.cos(a),y+h*d*math.sin(a),q.uniform(3,9),q.choice(('#fff','#eaf7fb','#d3eef5')),'opacity=".9"')
# low rocks far out with surf
foam(130,240,150,16,70,2);lava([(8,232),(40,216),(100,208),(160,216),(210,210),(290,214),(300,232),(240,250),(170,258),(90,244),(20,246)],60,.55,3,4,10,YB,by=238);foam(190,262,60,7,22,4);foam(30,250,30,5,12,5)
# the big rock with sun and words
main=[(212,262),(250,238),(300,214),(350,214),(400,198),(446,192),(474,206),(505,176),(524,202),(566,204),(622,198),(680,196),(728,182),(790,200),(850,192),(910,196),(910,770),(868,742),(836,668),(806,604),(764,560),(716,524),(676,508),(640,486),(632,454),(598,432),(586,392),(560,372),(504,374),(480,396),(452,424),(400,434),(334,430),(300,404),(262,380),(256,326),(214,304)]
lava(main,560,1.15,7,7,16,YB,by=300)
for (x0,y0),(x1,y1) in zip(main[17:-1],main[18:]):
    for _ in range(int(math.hypot(x1-x0,y1-y0)/7)):t=r.random();E(x0+(x1-x0)*t+r.uniform(-4,14),y0+(y1-y0)*t-r.uniform(0,20),r.uniform(5,12),r.uniform(4,8),r.choice(('#c9a545','#b58f3a','#dcc070','#a5803a')),'opacity=".85"')
P('M560 372L586 392L598 432L632 454L640 400Q620 340 590 350Z','#1f1a1a','opacity=".5"')
foam(530,408,60,30,90,6);foam(610,456,18,10,20,7);foam(430,440,50,6,16,8);foam(236,318,26,8,14,9)
P('M560 330Q600 300 700 306Q730 350 716 410Q640 420 580 390Z','#3f3836');P('M330 240Q390 214 450 230Q470 290 440 320Q370 330 330 296Z','#3f3836')
# painted sun
[L(f'M{390+19*math.cos(a):.0f} {268+19*math.sin(a):.0f}q{10*math.cos(a+.7):.0f} {10*math.sin(a+.7):.0f} {21*math.cos(a):.0f} {21*math.sin(a):.0f}','#f7cf2f',4.6) for a in[i*.571 for i in range(11)]];C(390,268,16,'#f7cf2f');C(390,268,10,'#ffe46a')
A('<g font-family="Arial" font-weight="700" fill="#f3f0ea" text-anchor="middle" letter-spacing="3"><text x="652" y="358" font-size="22" transform="rotate(4 652 358)">BELO</text><text x="650" y="382" font-size="22" transform="rotate(4 650 382)">ABISMO</text></g>')
# swimmers
def floatp(x,y,s,a,suit,hair,sk=SKIN[0]):
    """somebody floating on the back, seen from above"""
    G(x,y,s,1,a);E(4,4,62,30,'#bfe6f0','opacity=".45"');L('M-8 -6L-26 -40M-8 6L-26 40',sk,9);L('M24 -5L66 -12M24 5L66 12',sk,10);R(-16,-13,42,26,sk,'rx="11"');R(-6,-13,34,26,suit,'rx="9"');C(-28,0,12,hair);C(-25,0,9.5,sk);C(-23,-3.5,1.4,'#2b2320');C(-23,3.5,1.4,'#2b2320');L('M-19 -3q3 3 0 6','#9c4a3a',1.5);Z()
def crawl(x,y,s,a,suit,hair,sk=SKIN[0]):
    """somebody swimming with splashing feet"""
    G(x,y,s,1,a);E(0,2,60,22,'#bfe6f0','opacity=".45"');L('M20 -8Q40 -26 62 -16',sk,9);L('M8 8Q-6 24 -20 22',sk,9);R(-26,-12,52,24,sk,'rx="11"');R(-40,-10,26,20,suit,'rx="8"');L('M-36 -5H-62M-36 5H-60',sk,8);C(36,0,12,hair);Z();foam(x-math.cos(math.radians(a))*70*s,y-math.sin(math.radians(a))*70*s,22*s,14*s,16,int(x))
floatp(118,452,.82,200,'#e8452f','#4a3426');floatp(214,474,.8,-14,'#f4b41a','#2b2320',SKIN[1]);crawl(330,566,.84,196,'#2c5fb8','#4a3426',SKIN[1]);crawl(96,600,.9,-62,'#e2618a','#8a5a2c')
floatp(232,640,.92,160,'#1b8a4b','#6b4a34',SKIN[2]);crawl(500,640,.86,-28,'#f4b41a','#2b2320')
# diver with mask and snorkel, an air ring, fish in the clear water
G(424,704,1);E(0,8,46,16,'#bfe6f0','opacity=".5"');C(0,-4,17,'#4a3426');P('M-14 0Q0 14 14 0V-8H-14Z',SKIN[0]);R(-14,-10,28,13,'#2c7fd0','rx="5"');R(-10,-7,20,7,'#bfe6f7','rx="3"');L('M15 -2Q24 -4 22 -30','#f4b41a',5);Z()
G(166,724,1);E(0,6,52,20,'#0f3f62','opacity=".4"');E(0,0,48,24,'#fff');[P(f'M{48*math.cos(a):.0f} {24*math.sin(a):.0f}A48 24 0 0 1 {48*math.cos(a+.52):.0f} {24*math.sin(a+.52):.0f}L{24*math.cos(a+.52):.0f} {12*math.sin(a+.52):.0f}L{24*math.cos(a):.0f} {12*math.sin(a):.0f}Z','#d9362b') for a in(0,1.047,2.094,3.142,4.189,5.236)];E(0,0,24,12,'#1f6a9a');Z()
for x,y,s,c,cd,f,a in((560,560,.5,'#f4b41a','#c98a1c',1,8),(612,590,.46,'#e8e2d0','#8fa0ad',1,-6),(530,600,.42,'#f08a24','#c9601f',-1,4),(660,628,.44,'#8fd0f0','#4a8fc0',1,10),(600,530,.36,'#f4b41a','#c98a1c',-1,0)):fish(x,y,s,c,cd,f,a)
# concrete ledge with ladder on the right
P('M690 730L900 700V900H640L656 760Z','#c9c4ba');P('M640 900L656 760L690 730L684 780L672 900Z','#8f897f');[L(d,'#a8a298',2.6) for d in('M690 762L900 734','M680 820L900 800','M760 722L744 900','M840 710L836 900')]
L('M650 742V850M676 734V850M650 742Q650 716 668 716M676 734Q676 706 694 708','#d5dde2',6);[L(f'M650 {y}H676','#aab5bd',5) for y in(770,794,818,842)];foam(648,856,30,14,34,12)
G(836,768,1);L('M0 40V-110','#f3ead6',6);P('M-86 -92Q-78 -156 0 -164Q78 -156 86 -92Q0 -116 -86 -92Z','#e8452f');[P(f'M{a} {b}Q{a*.8} -150 0 -164Q{c*.8} -150 {c} {d}Q{(a+c)/2} {min(b,d)-4} {a} {b}Z','#fff') for a,b,c,d in((-54,-99,-20,-104),(20,-104,54,-99))];Z()
P('M690 846L770 836L784 872L700 884Z','#2c7fd0');P('M700 852L716 850L728 880L712 882Z','#fff')
def sit(x,y,s,suit,hair,sk,f=1,hat=None,two=True):
    """bather sitting with stretched legs"""
    G(x,y,s,f);E(20,2,62,7,'#000','opacity=".18"');L('M4 -12Q34 -34 48 -6L70 -4',sk,13);L('M0 -8Q30 -22 44 -4L66 0',sk,12);P('M-16 0Q-22 -44 -10 -56H10Q20 -40 16 0Z',sk);P('M-16 0Q-20 -30 -14 -46Q0 -38 13 -46Q18 -24 16 0Z' if two else 'M-16 0V-18H16V0Z',suit);L('M-10 -50Q-26 -28 -24 -4',sk,9);R(-5,-64,10,12,sk);C(0,-76,15,sk);C(5,-78,1.8,'#2b2320');C(-5,-78,1.8,'#2b2320');L('M-4 -71q4 4 9 0','#9c4a3a',1.9);P('M-16 -74Q-18 -94 0 -94Q18 -94 16 -76Q8 -86 0 -86T-16 -74Z',hair)
    if hat:E(0,-86,28,6,'#e8c667');P('M-15 -87Q-14 -104 0 -104Q14 -104 15 -87Z','#f0d584');R(-15,-91,30,4,hat)
    Z()
sit(812,874,1.02,'#8a4a9f','#4a3426',SKIN[0],1,'#c9301f');person(726,836,120,'#f4b41a',SKIN[1],'#6b4a34',SKIN[1],arms=[(UP,None),(HIPR,None)]);G(726,836,.8);P('M-20 -74L-20 -38H-2L0 -50L3 -38H20L21 -74Z','#2c5fb8');Z()
# the rocks in front, where we stand: towels, a crab, sandals
lava([(-10,742),(40,752),(96,742),(150,772),(210,800),(262,824),(330,812),(396,836),(458,812),(520,830),(580,790),(628,776),(640,830),(660,910),(-10,910)],240,1.35,9,9,18,YB)
P('M20 800L120 786L144 836L34 852Z','#f4b41a');P('M26 812L126 798L130 808L30 822ZM34 834L136 818L140 828L38 844Z','#fff');sit(74,884,1.05,'#2f9a8a','#b9b4ad',SKIN[0],1,'#2c5fb8');person(214,890,132,'#e2618a','#fff6e2','#8a5a2c',SKIN[0],skirt=True,arms=[(UPR,None),(HIP,None)],hat='straw')
G(330,872,1);E(0,2,30,6,'#000','opacity=".3"');[L(f'M{f*16} -8Q{f*30} -20 {f*36} {b}','#b5341f',4) for f in(-1,1) for b in(0,-8,6)];E(0,-9,22,13,'#d9452b');[(L(f'M{f*16} -14Q{f*30} -30 {f*24} -36','#d9452b',5),C(f*22,-38,7,'#e8623f'),P(f'M{f*22} -38l{f*-5} -9l{f*10} 1Z','#352d2b')) for f in(-1,1)];[(L(f'M{a} -20v-7','#d9452b',3),C(a,-28,3.4,'#fff'),C(a,-28,1.7,'#111')) for a in(-6,6)];L('M-6 -6q6 5 12 0','#7a1f12',2);Z()
bk=(430,884);G(*bk,1);P('M-34 -34H34L28 0H-28Z','#2f9a8a');P('M-34 -34H-14L-12 0H-28Z','#000','opacity=".15"');L('M-22 -34Q0 -66 22 -34','#f3ead6',5);P('M-20 -36Q-10 -56 2 -36Z','#e8452f');C(14,-40,9,'#f4d13a');Z()
P('M520 874q14 -12 34 -6l24 8q-6 12 -30 10Z','#2c7fd0');P('M540 890q14 -10 32 -4l24 8q-4 6 -30 6Z','#2c7fd0');L('M536 870q8 6 16 0M556 886q8 6 16 0','#f4b41a',4);gull(330,330,.86,-1);stand(566,216,.7,1);stand(816,206,.62,-1)
