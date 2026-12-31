start('day',45,420)
GR='floor'
sun(740,100,42);skyfill(0,150,skip=(4,5),seed=3);
sea(300,520,'#9fd8ea','#5fb0d0',26);ridge(300,8,'#8fb6c4',2,x0=300,to=312)
for x,s,c in((560,.4,'#fff'),(700,.3,'#f4b41a'),(820,.36,'#fff')):sail(x,372,s*.8,c)
G(460,360,.7);P('M-90 -10H100L84 20H-76Z','#fff');P('M-76 20H84L88 10H-82Z','#d9362b');R(-50,-34,110,24,'#fff');R(-30,-54,70,20,'#fff');[C(-60+i*16,2,4,'#41608a') for i in range(10)];R(0,-76,18,24,'#f4b41a');Z()
# church dome and towers of Sao Vicente and Santa Engracia
f=lambda x:250 if x<330 else 330+max(0,(x-560))*.12
P('M0 300Q150 200 340 270T620 420H0Z','#8dbb6a')
# Sao Vicente de Fora, two lantern towers and the long monastery; the white dome of the Pantheon (from photos)
W='#fffaf0';D='#d9cfba'
def sv(x):
    R(x-26,150,52,160,W);R(x-26,150,15,160,D);R(x-31,146,62,7,ST);R(x-31,206,62,6,ST);[(round_arch(x-19+i*21,162,15,38,'#6a7a8a'),round_arch(x-19+i*21,222,15,34,'#6a7a8a')) for i in(0,1)]
    [pin(x+a,148,22,7) for a in(-28,28)];R(x-15,116,30,32,W);R(x-15,116,9,32,D);[round_arch(x-11+i*13,122,9,22,'#6a7a8a') for i in(0,1)];R(x-18,112,36,5,ST);P(f'M{x-16} 113Q{x-15} 92 {x} 88Q{x+15} 92 {x+16} 113Z',W);P(f'M{x-16} 113Q{x-15} 92 {x} 88Q{x-7} 98 {x-6} 113Z',D);R(x-3,78,6,12,W);cross(x,78,.5)
R(110,200,100,110,W);[(round_arch(122+i*28,214,18,34,'#6a7a8a'),round_arch(122+i*28,262,18,40,'#6a7a8a')) for i in range(3)];R(104,196,112,6,ST);[C(112+i*12,192,3.5,ST) for i in range(9)];sv(92);sv(226)
R(254,226,240,84,W);P('M248 228L262 204H484L500 228Z','#d0613c');[(win(268+i*24,238,11,18,ST),win(268+i*24,270,11,20,ST)) for i in range(9)];R(254,262,240,4,ST)
R(700,270,120,60,W);R(690,266,140,7,ST);[win(716+i*30,284,14,26,ST) for i in range(4)];R(724,226,72,42,W);[round_arch(730+i*17,232,11,30,'#6a7a8a') for i in range(4)];R(718,222,84,6,ST);P('M724 223Q724 166 760 160Q796 166 796 223Z',W);P('M724 223Q724 166 760 160Q742 178 742 223Z',D);[L(f'M{a} 223Q{760+(a-760)*.9} 178 760 160','#cfc4ac',2) for a in(748,772)];R(751,136,18,26,W);R(753,142,5,18,'#6a7a8a');R(762,142,5,18,'#6a7a8a');P('M750 137Q760 122 770 137Z',W);cross(760,128,.6)
town(lambda x:290 if x<520 else 352,0,900,330,560,34,w0=48,w1=78,h0=44,h1=64)
for x,y in((70,470),(300,520),(640,480),(820,540),(480,440)):palm(x,y,.5)
# belvedere: tiled wall, pergola and bougainvillea
R(0,590,900,60,'#fffaf0');R(0,582,900,12,ST)
for i in range(6):panel(24+i*150,602,102,40)
for i in range(6):G(75+i*150,640,.5);sail(0,0,.3,AZ2,AZ) if i%2 else (P('M-50 0V-30L-30 -48L-10 -30V0ZM10 0V-40L30 -60L50 -40V0Z',AZ2),R(-36,-18,10,18,'#fff'),R(26,-22,10,22,'#fff'));Z()
tilefloor(650,'#e9dcc0','#cdb98f')
for x in(30,870):R(x-14,250,28,400,'#fffaf0');R(x-14,250,10,400,'#d9cfba');R(x-20,244,40,12,ST)
R(-10,226,920,16,'#8d5a36');[R(x,206,12,30,'#a5703f') for x in range(10,900,54)]
for x,y,r in((20,232,40),(90,226,34),(150,236,28),(60,280,30),(30,340,28),(20,400,22),(880,232,36),(820,226,30),(870,290,26)):bush(x,y,r,'#a8187a','#d43fa0','#f07ac4')
# musician, couple, painter, cat
person(200,850,200,'#2b2b33','#5a4a40','#4a3426',SKIN[1],arms=[(HOLD,None),('M18 -110Q44 -104 40 -86',None)],hat='beret');G(200,736,1,1,-24);L('M20 0H104','#4a2a18',9);P('M-52 0Q-52 -30 -28 -30Q-14 -30 -8 -20Q4 -26 18 -20Q28 -10 28 0Q28 10 18 20Q4 26 -8 20Q-14 30 -28 30Q-52 30 -52 0Z','#c9803a');C(2,0,8,'#3a2014');L('M-34 -3H100M-34 3H100','#f6e6b8',1.4);R(100,-7,22,14,'#4a2a18');Z()
G(420,790,1);L('M-40 60L0 -110L40 60M-36 0H36','#8d5a36',7);R(-56,-110,112,84,'#fff');R(-50,-104,100,72,'#a9dcf0');[P(f'M{-50+i*26} -32v-24l13 -12l13 12v24Z',pick(WALLS)) for i in range(4)];[P(f'M{-52+i*26} -56l15 -14l15 14Z','#d5623f') for i in range(4)];C(30,-86,9,'#fff3b0');Z()
person(520,840,190,'#f4b41a','#2c5fb8','#c98a4a',SKIN[0],skirt=True,arms=[('M-18 -110Q-42 -108 -56 -96',None),(HOLDR,None)],hat='straw');G(560,756,1);E(0,0,26,16,'#c98a4a');[C(a,b,4.6,c) for a,b,c in((-12,-4,'#d9362b'),(0,-8,'#2c7fd0'),(12,-3,'#f4b41a'),(4,6,'#1b8a4b'))];Z()
person(700,800,160,'#d9362b','#2d3340','#b9b4ad',SKIN[0],arms=[(HIP,None)],hat='cap');person(766,806,150,'#8a5ad0','#fff','#b9b4ad',SKIN[1],skirt=True,arms=[(HIPR,None)],bun=True)
pot(860,880,1.5,('#d9362b','#ff8a7a'));pot(60,884,1.5,('#f4b41a','#fff'));cat(640,876,1,'#4a4a55','#2f2f38');pigeon(320,860,1.2);pigeon(370,880,1.1,-1)
