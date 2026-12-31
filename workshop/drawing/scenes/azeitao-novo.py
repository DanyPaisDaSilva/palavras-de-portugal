# corrected: the white gauze band that a real Azeitao cheese wears round its side (photos/azeitao-outono.png)
start('day',93,10)
GR='table';IN=1
# cellar wall with a panel of blue tiles showing the vineyards and the mountain
R(0,0,900,560,'#f7ead0');azulejo(0,0,900,60,30);R(0,60,900,8,'#1f4fbf')
def dr():
    R(0,0,360,260,'#eaf3fc');C(300,56,28,'#cfe0f7');[L(f'M{x} {y}q7 -8 13 2q5 -10 14 -3','#2c5fb8',4) for x,y in((40,36),(70,62),(110,28))];P('M0 150Q80 70 160 110T360 90V260H0Z','#a5c4ec');P('M0 180Q120 130 240 160T360 150V260H0Z','#7fa5de');[L(f'M{x} 260L{150+(x-150)*.4:.0f} 176','#2c5fb8',5) for x in range(-40,420,36)];[[C(150+(x-150)*(.4+t*.6),176+84*t,4+t*6,'#1f4fbf') for t in(.1,.35,.6,.85)] for x in range(-40,420,36)]
    R(60,120,90,46,'#fff');P('M52 122L105 92L158 122Z','#2c5fb8');[R(72+i*24,136,12,16,'#1f4fbf') for i in range(3)];R(190,206,40,26,'#2c5fb8','rx="4"');L('M210 206V186','#1f4fbf',4);[C(196+i*7,204,6,'#7fa5de') for i in range(5)];C(210,178,7,'#1f4fbf')
R(260,90,380,280,'#1f4fbf');R(264,94,372,272,'#fff');A('<clipPath id="pn"><rect x="270" y="100" width="360" height="260"/></clipPath><g clip-path="url(#pn)"><g transform="translate(270 100)">');dr();Z();Z();[L(f'M{x} 100V360','#fff',1.4,'opacity=".7"') for x in range(300,630,30)];[L(f'M270 {y}H630','#fff',1.4,'opacity=".7"') for y in range(130,360,30)]
# barrels at both sides
def bar(x,y,r):
    C(x,y,r,'#a5673a');C(x,y,r*.9,'#c98a4a');[L(f'M{x-r*.88+i*r*.22:.0f} {y-math.sqrt(max(0,(r*.9)**2-(r*.88-i*r*.22)**2)):.0f}V{y+math.sqrt(max(0,(r*.9)**2-(r*.88-i*r*.22)**2)):.0f}','#a5673a',2) for i in range(1,8)];C(x,y,r*.96,'none',f'stroke="#4a4a52" stroke-width="{r*.09}"');C(x,y,r*.09,'#6b3f28');R(x-r*.07,y+r*.5,r*.14,r*.2,'#6b3f28')
for x,y,r in((66,470,84),(210,488,64),(110,330,64),(834,470,84),(692,488,64),(790,330,64)):bar(x,y,r)
lantern(64,170,1.3,'#ffd87a');L('M510 0V70','#5a4a40',3);lantern(510,112,1.45,'#ffd87a')
# wall clock
C(841,118,43,'#000','opacity=".14"');C(836,112,43,'#7a4a2c');C(836,112,35,'#fffaf0');[L(f'M{836+27*math.cos(i*.5236):.0f} {112+27*math.sin(i*.5236):.0f}L{836+32*math.cos(i*.5236):.0f} {112+32*math.sin(i*.5236):.0f}','#4a3a30',3) for i in range(12)];L('M836 112V89M836 112l15 9','#2b2b33',4);C(836,112,4,'#d9362b')
grapes(180,160,1.2,('#b5b83a','#cfd05a','#e8e68a'));grapes(720,160,1.2,('#b5b83a','#cfd05a','#e8e68a'))
R(380,400,140,150,'#7a4a2c');R(370,392,160,14,'#8d5a36');[wine(410+i*40,470,.55,c) for i,c in enumerate(('#c9802c','#a5561c','#d9982c'))];[wine(410+i*40,548,.55,c) for i,c in enumerate(('#2f4f33','#c9802c','#6b2a2c'))];R(384,472,132,7,'#5a3420')
wood(548,'#c98a55','#9a5f36')
P('M60 600Q450 560 840 600L880 900H20Z','#fffaf0');[L(f'M{100+i*70} {596-abs(5-i)*0:.0f}L{60+i*78} 900','#e8d8c0',3) for i in range(11)];[L(f'M{52-(y-600)*.12:.0f} {y}H{848+(y-600)*.12:.0f}','#e8d8c0',3) for y in(640,700,770,850)];[C(24+i*36,892,8,'#d9362b') for i in range(24)]
# the cheese of Azeitao: small, yellow rind, cut open on top and eaten with a spoon
def qj(x,y,s,op=False):
    G(x,y,s);E(4,4,92,20,'#000','opacity=".2"');P('M-86 -52Q-94 -10 -76 0Q0 22 76 0Q94 -10 86 -52Z','#e8b84a');P('M-86 -52Q-94 -10 -76 0Q-50 8 -40 9Q-58 -20 -50 -44Z','#c9922c');P('M-89 -48Q-94 -10 -78 1Q0 24 78 1Q94 -10 89 -48Q60 -26 0 -24Q-60 -26 -89 -48Z','#faf5ea');P('M-89 -48Q-94 -10 -78 1Q-60 7 -46 10Q-60 -14 -56 -34Q-76 -40 -89 -48Z','#d6cdbf');[L(f'M{-86+(j>1)*1} {-40+j*11}Q0 {-15+j*11} {86-(j>1)*1} {-40+j*11}','#d9d0c0',1.6) for j in range(4)];[L(f'M{i*13} {-25-abs(i)*abs(i)*.45:.0f}L{i*12} {13-abs(i)*abs(i)*.3:.0f}','#d9d0c0',1.6) for i in range(-6,7)];L('M-70 -30Q-20 -6 30 8','#b8ad9c',2.6);L('M-88 -48Q-60 -26 0 -24Q60 -26 88 -48','#fff',5);E(0,-54,86,26,'#f4d57a')
    if op:E(0,-54,70,19,'#fff3cf');P('M-60 -52Q-20 -40 10 -50Q40 -62 62 -50Q50 -36 0 -35Q-50 -36 -60 -52Z','#ffe9a8');P('M30 -44Q36 -10 50 4Q58 -8 52 -42Z','#ffe9a8')
    else:[L(f'M{a} {b}q10 -5 20 0','#d9a83a',2.4) for a,b in((-50,-58),(-10,-66),(20,-52),(-24,-46),(46,-62))]
    Z()
E(300,790,170,40,'#a5673a');E(300,780,170,40,'#c98a4a');qj(300,780,1.35,True);G(420,700,1.2,1,38);R(-4,-70,8,80,'#c9d2d8','rx="4"');E(0,20,14,20,'#c9d2d8');E(0,22,9,14,'#fff3cf');Z()
qj(590,680,.8);qj(660,700,.8);qj(626,636,.8)
# golden muscat wine
wine(130,720,1.5,'#c9802c','#fff6df','#5a2a1c');glass(500,740,1.3,'#e8a02c');glass(800,720,1.25,'#e8a02c')
# "tortas": rolled sponge cakes with egg cream
def torta(x,y,s):G(x,y,s);E(4,4,54,9,'#000','opacity=".18"');R(-46,-38,80,40,'#e8a83a','rx="16"');E(34,-18,18,21,'#f4c85a');L('M34 -18q6 -6 8 2t-8 10t-14 -8t12 -18t18 14','#c9742c',4);[C(-34+i*13,-32+(i%2)*4,2.4,'#fff') for i in range(5)];Z()
E(700,850,130,26,'#dfe8ee');E(700,846,120,22,'#fff');torta(640,846,1);torta(740,850,1);torta(690,816,1)
bread(100,860,1.1);grapes(520,820,1.3,('#b5b83a','#cfd05a','#e8e68a'));orange(440,870,26);[E(x,y,7,10,'#4c8a3a',f'transform="rotate({a} {x} {y})"') for x,y,a in((210,880,30),(240,872,-20),(380,872,60))]
