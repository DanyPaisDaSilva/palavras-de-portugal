# from the photos: a big nest of dry twigs on the tip of a dark, lichen-spotted schist rock with two storks, behind it rock stacks that stand like slanted blades with more nests, rough turquoise sea with white foam; seen from the cliff top on an autumn evening
skyf('falldusk',522,140);GR='none';SK=0;FALL=False
r=random.Random(21)
lowsun(236,84,34);fc(70,46,.5);fc(420,44,.56);fc(610,70,.4);fc(800,40,.62)
i='ss';A(f'<defs>{grad(i,(0,"#e9b98a"),(.05,"#8fb4b4"),(.3,"#4f9db0"),(1,"#23718c"))}</defs>');R(0,122,900,780,f'url(#{i})')
[E(236+r.uniform(-8,8),128+k*9,r.uniform(20,46)-k*.8,2.4,'#ffe3a8',f'opacity="{.9-k*.05:.2f}"') for k in range(14)]
# headlands far away, a fishing boat on its way home
P('M900 122V84Q850 86 838 98Q800 100 790 112L770 122Z','#8a6f7a');P('M900 122V100Q870 102 850 122Z','#6f5a66')
G(572,130,.42);P('M-60 -20H60L46 6H-46Z','#c9452f');R(-34,-50,40,30,'#fffdf6');R(-28,-44,10,10,'#41608a');R(-12,-44,10,10,'#41608a');L('M24 -20V-70L56 -22','#4a3f3a',3);Z()
# swell and foam
def foam(x,y,w,n=9,op=.92):
    for _ in range(n):a=x+r.uniform(-w,w);b=y+r.uniform(-w*.22,w*.22);l=r.uniform(.25,.6)*w;L(f'M{a:.0f} {b:.0f}q{l*.25:.0f} {-l*.16:.0f} {l*.5:.0f} {r.uniform(-2,4):.0f}t{l*.5:.0f} {r.uniform(-4,5):.0f}t{l*.4:.0f} {r.uniform(-3,5):.0f}',r.choice(('#fff','#eef8f8','#d5ecee')),r.uniform(2.6,6.5),f'opacity="{op}"')
def lace(x,y,w,h):
    P(f'M{x-w} {y}Q{x-w*.7} {y-h} {x-w*.2} {y-h*.6}Q{x+w*.2} {y-h*1.2} {x+w*.6} {y-h*.5}Q{x+w*1.05} {y-h*.3} {x+w} {y+h*.2}Q{x+w*.5} {y+h*.9} {x} {y+h*.6}Q{x-w*.6} {y+h} {x-w} {y}Z','#e8f6f6','opacity=".85"')
    for _ in range(int(w*.24)):a=r.uniform(-.85,.85)*w;b=r.uniform(-.55,.6)*h;E(x+a,y+b,r.uniform(3,9),r.uniform(1.8,4.4),r.choice(('#63abba','#8cc4cc','#4b9aae')),'opacity=".75"')
for y in range(150,900,26):
    k=.4+(y-150)/700
    for _ in range(9):x=r.uniform(-20,900);w=r.uniform(30,90)*k;L(f'M{x:.0f} {y+r.uniform(-8,8):.0f}q{w*.3:.0f} {-9*k:.0f} {w*.6:.0f} 0t{w*.6:.0f} 0',r.choice(('#dff2f3','#8cc6cf','#1f6680','#3a8aa0','#bfe2e6')),1.8+3*k,'opacity=".75"')
for x,y,w,h in((60,208,70,14),(330,196,60,10),(480,236,70,14),(860,236,80,15),(110,330,90,22),(420,330,60,18),(30,420,70,18),(860,420,80,24),(480,470,70,22),(880,560,70,24)):lace(x,y,w,h)
# blades of schist standing on edge
DK=('#3a3d45','#4b4e57','#2b2d34','#5f626a','#44424a','#70706f','#54483f','#6b5a4c')
def blades(ps,lean,n,seed,cs=DK,hi='#a8a79f',w=(5,15)):
    q=random.Random(seed);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys);H=y1-y0;k=len(o)
    P(d,cs[0]);A(f'<clipPath id="bl{k}"><path d="{d}"/></clipPath><g clip-path="url(#bl{k})">');x=x0-abs(lean)*H
    while x<x1+abs(lean)*H:
        t=q.uniform(*w);a=x+q.uniform(-6,6);j=q.uniform(-10,10);P(f'M{a:.0f} {y1}L{a+lean*H*.5+j:.0f} {y0+H*.5:.0f}L{a+lean*H:.0f} {y0}H{a+lean*H+t:.0f}L{a+lean*H*.5+j+t:.0f} {y0+H*.5:.0f}L{a+t:.0f} {y1}Z',q.choice(cs));x+=t*.86
    for _ in range(n):
        a=q.uniform(x0-lean*H*.4,x1);b=q.uniform(y0,y1);l=q.uniform(20,80);L(f'M{a:.0f} {b:.0f}l{lean*l:.0f} {-l:.0f}',q.choice((hi,'#1f2026','#8a8880','#17181d')),q.uniform(1.4,4),'opacity=".7"')
    return Z
def lich(x0,x1,y0,y1,n,cs=('#c98a2f','#d9a540','#b5b0a0','#cfcabb','#a5a03f'),k=1):
    for _ in range(n):x,y=r.uniform(x0,x1),r.uniform(y0,y1);[E(x+r.uniform(-9,9)*k,y+r.uniform(-7,7)*k,r.uniform(2.5,8)*k,r.uniform(2,5)*k,c,'opacity=".8"') for c in[r.choice(cs)] for _ in range(4)]
def green(x,y,s=1):[E(x+a*s,y+b*s,c*s,c*.7*s,q) for a,b,c,q in((-10,2,10,'#4f7a35'),(8,3,11,'#5f8f3f'),(0,-5,10,'#7fa84a'),(6,-7,5,'#a5c060'))];tufts(x-14*s,x+14*s,y+2,y+7,4,('#5f8f3f','#a5a84a'))
def nest(x,y,s,seed=1):
    """round heap of dry twigs, x,y = middle of its rim"""
    q=random.Random(seed);G(x,y,s);P('M-112 6Q-96 -16 0 -18Q96 -16 114 6Q104 60 56 88Q10 106 -40 90Q-98 62 -112 6Z','#5a4636')
    for _ in range(210):
        a=q.uniform(-104,104);b=q.uniform(-8,86);
        if (a/112)**2+((b-6)/92)**2>1:continue
        l=q.uniform(14,34);t=q.uniform(-.7,.7)+(0 if b<30 else a*.006);L(f'M{a-l*math.cos(t):.0f} {b-l*.6*math.sin(t):.0f}L{a+l*math.cos(t):.0f} {b+l*.6*math.sin(t):.0f}',q.choice(('#8a6f56','#a58a6c','#6b5341','#c2a684','#3f3027','#b5987a')),q.uniform(2.2,4.4))
    E(0,-3,94,14,'#4a3a2c');[L(f'M{a} {-3+b}l{q.uniform(12,24):.0f} {q.uniform(-5,5):.0f}',q.choice(('#c2a684','#a58a6c','#8a6f56')),2.6) for a,b in[(q.uniform(-90,66),q.uniform(-9,9)) for _ in range(26)]]
    L('M108 22L142 34M104 34Q128 50 134 78L150 92M110 10L136 -6M-108 14L-132 6M-104 30L-128 42M-114 0L-124 -24','#6b5341',3.4);Z()
def stork(x,y,s,f=1,pose='up'):
    G(x,y,s,f);L('M-6 -58L-10 -30L-6 0M10 -58L8 -30L14 0','#d9442b',4.6);L('M-14 0h16M6 0h16','#d9442b',3.4)
    if pose=='bend':
        L('M34 -86Q62 -88 66 -62Q68 -44 62 -36','#f6f1e6',13);P('M-62 -62Q-46 -98 0 -100Q38 -100 44 -80Q36 -52 -4 -52Q-40 -50 -62 -62Z','#fffdf6');C(62,-34,10,'#fffdf6');P('M57 -28L66 -28L58 16Z','#d9442b');C(65,-36,2,'#111');L('M63 -30l5 -6','#2b2b33',2.4)
    elif pose=='clap':
        L('M30 -84Q54 -96 46 -120Q38 -138 30 -146','#f6f1e6',13);P('M-62 -62Q-46 -98 0 -100Q38 -100 44 -80Q36 -52 -4 -52Q-40 -50 -62 -62Z','#fffdf6');C(28,-150,10,'#fffdf6');P('M22 -158L-16 -186L16 -150Z','#d9442b');P('M24 -152L-20 -172L18 -146Z','#c23a24');C(28,-153,2,'#111')
    else:
        L('M34 -84Q56 -98 46 -124Q42 -134 46 -144','#f6f1e6',13);P('M-62 -62Q-46 -98 0 -100Q38 -100 44 -80Q36 -52 -4 -52Q-40 -50 -62 -62Z','#fffdf6');C(48,-150,10.5,'#fffdf6');P('M55 -156L98 -142L55 -146Z','#d9442b');C(51,-152,2.1,'#111');L('M46 -140L40 -118','#e3dccd',4)
    P('M-84 -56Q-60 -92 -6 -86Q8 -72 -14 -62Q-46 -48 -84 -56Z','#22232b');P('M-60 -72Q-36 -96 4 -94Q18 -86 2 -76Q-24 -70 -60 -72Z','#fffdf6');L('M-70 -58Q-46 -58 -22 -68M-58 -66Q-38 -66 -18 -74','#4a4d58',2.4);Z()
def flystork(x,y,s,f=1,r_=0):
    G(x,y,s,f,r_);L('M-40 6L-92 14','#d9442b',4);P('M-6 -4Q-30 -60 -76 -86L-58 -58L-70 -62L-50 -42L-60 -42L-36 -22L-42 -20Q-28 -4 -10 6Z','#22232b');P('M-6 -4Q-22 -42 -52 -66Q-12 -54 14 -6Z','#fffdf6');P('M-46 6Q-20 -14 24 -8L62 -14L62 -6Q20 14 -20 14Z','#fffdf6');C(64,-11,7.5,'#fffdf6');P('M70 -15L104 -10L70 -8Z','#d9442b');C(66,-13,1.6,'#111');P('M-4 0Q0 46 -28 92L-22 62L-34 74L-26 48L-38 56L-24 28L-34 30Q-28 12 -16 4Z','#2f3039');P('M-6 0Q6 30 -8 60Q16 36 18 0Z','#efe9db');Z()
# far stack with a nest on its tip (left), then the big blades (right)
E(300,512,230,34,'#eef8f8','opacity=".9"')
Zz=blades([(96,540),(120,470),(168,430),(188,360),(222,316),(236,262),(262,232),(290,226),(318,244),(330,296),(352,330),(356,390),(392,430),(420,500),(456,540)],.32,80,3);lich(200,330,250,420,8);P('M236 262L262 232L290 226L300 300L250 420L190 500Z','#c9a58a','opacity=".25"');Zz()
nest(292,226,.42,4);stork(282,224,.52,1,'up');stork(312,224,.46,-1,'clap');[green(x,y,.7) for x,y in((216,342),(336,330),(170,446))]
E(700,560,270,44,'#eef8f8','opacity=".9"')
Zz=blades([(452,590),(480,520),(520,470),(536,400),(560,372),(566,316),(600,290),(622,232),(664,196),(700,190),(726,226),(772,250),(782,310),(820,340),(834,420),(872,470),(880,540),(910,590)],.42,150,7,hi='#c2beb0');P('M664 196L700 190L726 226L772 250L700 420L620 600H760L910 590L834 420L772 250L726 226Z','#15161b','opacity=".22"');P('M622 232L664 196L560 470L470 590H452L520 470Z','#ffcf9a','opacity=".22"');lich(600,760,220,440,14);Zz()
[green(x,y,s) for x,y,s in((676,226,.8),(752,300,.9),(640,330,.8),(806,382,.8),(700,372,.7))];nest(610,284,.34,9);stork(612,283,.42,-1,'up')
def surf(x0,x1,y,h,seed):
    q=random.Random(seed);x=x0;d=f'M{x0} {y+h}'
    while x<x1:w=q.uniform(26,54);d+=f'Q{x+w*.2:.0f} {y-h*q.uniform(.7,1.5):.0f} {x+w*.6:.0f} {y-h*q.uniform(.1,.5):.0f}T{x+w:.0f} {y+q.uniform(-4,8):.0f}';x+=w
    P(d+f'L{x1+20} {y+h}Q{(x0+x1)/2} {y+h*2.4} {x0} {y+h}Z','#f2fafa');[C(q.uniform(x0,x1),y-h*q.uniform(.6,2.2),q.uniform(2,5),'#fff') for _ in range(int((x1-x0)/14))];[E(q.uniform(x0+20,x1-10),y+q.uniform(-2,h),q.uniform(8,20),q.uniform(2,4),q.choice(('#bfe0e4','#8cc4cc')),'opacity=".8"') for _ in range(int((x1-x0)/16))]
surf(70,480,528,16,3);surf(430,930,578,18,4)
[foam(x,y,w,n) for x,y,w,n in((280,552,170,16),(120,520,70,10),(440,560,70,14),(690,612,190,18),(860,560,60,14),(500,196,60,6),(820,196,60,6))]
for x,y,q in((398,276,13),(414,284,8),(40,376,15),(62,384,10),(846,316,12),(434,404,14)):rock(x,y,q,'#4b4e57');foam(x,y+4,q*1.7,5)
stand(40,362,.5,1,'#2b2d34','#1f2026','#4a4038','#8a7a50')
# front rock with the big nest
C0=('#5a5c62','#6b6c70','#4a4b51','#7d7c7a','#8a8478','#625a50','#504a46','#75695c')
d=[(-10,910),(-10,640),(40,600),(96,612),(150,560),(196,548),(232,508),(286,500),(318,540),(362,556),(392,610),(446,622),(486,670),(532,690),(560,664),(720,664),(752,712),(786,742),(812,800),(862,830),(910,890),(910,910)]
Zz=blades(d,.16,70,15,C0,'#c9c4b5',(12,30))
for _ in range(60):a,b=r.uniform(0,900),r.uniform(520,900);w=r.uniform(24,70);P(f'M{a:.0f} {b:.0f}l{w*.4:.0f} {-w*.34:.0f}l{w*.6:.0f} {w*.12:.0f}l{-w*.2:.0f} {w*.44:.0f}l{-w*.6:.0f} {w*.1:.0f}Z',r.choice(C0+('#3f4046','#9a9486')),'opacity=".75"')
for _ in range(20):a,b=r.uniform(0,880),r.uniform(560,900);L(f'M{a:.0f} {b:.0f}l{r.uniform(20,60):.0f} {r.uniform(-14,10):.0f}l{r.uniform(20,50):.0f} {r.uniform(-14,12):.0f}',r.choice(('#e3dccb','#2b2c31','#d9cdb4','#26272c')),r.uniform(1.6,3.4),'opacity=".75"')
lich(180,520,560,860,22,k=1.5);lich(560,880,740,890,14,k=1.4);P('M286 500L318 540L362 556L392 610L446 622L486 670L532 690L420 900H330L300 640Z','#1c1d22','opacity=".22"');P('M150 560L196 548L232 508L286 500L250 620L150 760L60 800Z','#ffcf9a','opacity=".2"');Zz()
[green(x,y,s) for x,y,s in((176,572,1.2),(246,560,.9),(404,634,1),(470,700,1.1),(790,768,1.1),(846,842,1),(560,832,1.2),(372,740,1))]
nest(642,614,1.3,2);stork(700,608,1.16,1,'bend');stork(578,608,1.22,-1,'up')
# in the air: storks, gulls and an osprey with a fish, whose nests these once were
flystork(470,150,.62,-1,6);flystork(120,250,.8,1,-8);gull(846,300,.7,-1);gull(420,470,.72);gull(36,470,.62);gull(852,690,.9,-1)
def osprey(x,y,s,f=1):
    G(x,y,s,f);P('M-8 -2Q-34 -36 -84 -30L-66 -20L-78 -16L-56 -8L-64 -2L-34 6Q-18 8 -6 8Z','#5a4434');P('M8 -4Q22 -42 74 -50L60 -36L74 -34L54 -22L64 -16L36 -4Q24 4 10 8Z','#6b5140');P('M-52 -18Q-28 -22 -8 0L-10 6Q-26 -4 -52 -8ZM52 -34Q30 -22 14 0L18 4Q34 -8 50 -20Z','#efe6d4');P('M-40 14L-30 2Q0 -12 30 -4L38 2Q20 16 -14 12L-36 22Z','#fffaf0');C(36,-3,8,'#fffaf0');P('M30 -7Q38 -10 46 -3L36 -2Z','#4a382a');P('M43 -4L51 0L44 3Z','#2b2b33');C(39,-4,1.6,'#f0b02a');L('M0 10V20','#8a7a50',3);fish(2,26,.42,'#b5c4cc','#7f93a0');Z()
osprey(690,150,.86,-1)
# cliff top in the corner: two walkers of the fishermen's trail with binoculars, warm jackets and a dog
P('M-10 910V776Q40 762 110 772Q210 782 270 826Q318 862 330 910Z','#a58f4a');P('M-10 910V800Q60 790 140 806Q240 832 268 910Z','#d3ab6c');P('M-10 776Q40 762 110 772Q210 782 270 826L262 836Q200 796 110 786Q40 778 -10 792Z','#c9b45a');tufts(0,280,784,820,16,('#8f9a3f','#d9c06a','#6f8a3a'))
person(74,888,170,'#d9562f','#3f4a5f','#6d3f22',SKIN[0],neck='#f0c14b',hat='wool',hatc='#2f7a8f',arms=[('M-18 -110Q-34 -116 -8 -134',None),('M18 -110Q34 -116 14 -134',None)]);G(74,888,170/150);R(-10,-142,9,12,'#2b2b33','rx="2"');R(3,-142,9,12,'#2b2b33','rx="2"');R(-2,-139,6,5,'#2b2b33');Z()
person(164,892,160,'#2f6a5a','#5a4a40','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',arms=[(HIP,None),(UPR,None)]);dog(248,896,.7,'#e6d2ab','#a5794a')
