# the old summer market stall; the clay roosters stand on a solid blue foot with painted claws, as on the photo
start('blue',153,10)
GR='floor';IN=1
R(0,0,900,900,'#f7e3b5')
def heart(x,y,r,c):P(f'M{x} {y+r*.9}Q{x-r*1.4} {y-r*.1} {x-r*.62} {y-r*.72}Q{x-r*.1} {y-r*.9} {x} {y-r*.26}Q{x+r*.1} {y-r*.9} {x+r*.62} {y-r*.72}Q{x+r*1.4} {y-r*.1} {x} {y+r*.9}Z',c)
# market stall with striped awning
[P(f'M{i*75} 0H{i*75+75}V86Q{i*75+37} 122 {i*75} 86Z',('#d9281c','#fffaf0')[i%2]) for i in range(12)];[(L(f'M{x} 96v{h}','#8d5a36',2.4),f(x,h)) for x,h,f in((60,24,lambda x,h:heart(x,112+h,17,'#d9281c')),(255,30,lambda x,h:lantern(x,146+h*.4,.8,'#2c7fd0')),(480,22,lambda x,h:heart(x,112+h,17,'#1b8a4b')),(690,30,lambda x,h:lantern(x,146+h*.4,.8,'#f4b41a')),(870,24,lambda x,h:heart(x,112+h,17,'#1f5fb8')))]
[P(f'M{x} {y}h{w}l-16 {h/2}l16 {h/2}h{-w}Z',c) for x,y,w,h,c in()]
[(C(x,38,19,c),C(x,38,14,'#fffaf0'),heart(x,38,9,c)) for x,c in((112,'#1f5fb8'),(262,'#1b8a4b'),(412,'#d98a1c'),(562,'#8a5ad0'),(712,'#1f5fb8'),(862,'#1b8a4b'))]
[P(f'M{i*75} 0H{i*75+75}V14H{i*75}Z','#000','opacity=".12"') for i in range(12)]
for y in(330,560):R(0,y,900,18,'#a5673a');R(0,y+18,900,8,'#7a4526')
wood(780,'#b97a48','#8a5230')
def fl(x,y,r,c,c2='#f4b41a'):[C(x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.46,c) for a in[i*1.047 for i in range(6)]];C(x,y,r*.36,c2)
def galo(x,y,s,b='#17171f',f=1,cr='#d9281c'):
    """the rooster of Barcelos, painted with hearts and flowers"""
    G(x,y,s,f);E(4,4,66,12,'#000','opacity=".22"');P('M-58 0Q-54 -26 0 -28Q54 -26 58 0Z','#1f5fb8');[C(-42+i*14,-9,4,'#fff' if i%2 else '#f4d03a') for i in range(7)]
    P('M-22 -24Q-30 -40 -26 -72H26Q30 -40 24 -24Q0 -16 -22 -24Z','#1f5fb8');P('M-22 -24Q-30 -40 -26 -72H-14Q-16 -44 -8 -20Z','#000','opacity=".18"');L('M4 -68Q0 -48 4 -34L-6 -18M4 -34L6 -15M4 -34L16 -18','#e8d43a',4)
    P('M-34 -92Q-92 -110 -106 -190Q-110 -232 -74 -238Q-86 -206 -58 -178Q-52 -204 -36 -214Q-40 -176 -20 -152Z',b);[P(d,c) for d,c in(('M-94 -190Q-98 -222 -78 -230Q-88 -206 -66 -178Z',cr),('M-78 -150Q-90 -176 -84 -196Q-72 -168 -52 -156Z','#f4d03a'),('M-60 -128Q-74 -142 -78 -158Q-60 -138 -40 -134Z','#1b8a4b'))]
    P('M-44 -100Q-50 -150 -8 -156Q10 -160 18 -196Q22 -224 44 -224Q68 -222 64 -196Q62 -180 58 -164Q66 -96 34 -70Q0 -48 -28 -66Q-42 -76 -44 -100Z',b)
    P('M26 -218Q14 -246 30 -244Q30 -264 44 -248Q54 -266 60 -246Q76 -248 66 -222Q46 -232 26 -218Z',cr);P('M62 -204L88 -198L62 -190Z','#f4b41a');P('M56 -190Q72 -186 66 -164Q52 -166 54 -186Z',cr);C(50,-206,6,'#fff');C(51,-206,3,'#111')
    heart(2,-106,24,cr);heart(2,-106,14,'#f4d03a');heart(2,-107,7,cr);[C(2+31*math.cos(a),-106+28*math.sin(a),3,'#fff') for a in[i*.524 for i in range(12)]]
    fl(40,-146,10,'#fff');fl(38,-178,8,'#f4d03a','#d9281c');fl(-26,-134,8,'#e2618a');fl(38,-96,9,'#8fd3f0');[C(a,b2,2.6,'#fff') for a,b2 in((-34,-112),(-30,-96),(-22,-80),(46,-120),(24,-162),(54,-172))];Z()
galo(150,330,.78,'#17171f');galo(370,330,.84,'#d9281c',1,'#f4b41a');galo(590,330,.8,'#1f5fb8');galo(790,330,.82,'#17171f',-1)
# second shelf: painted pots, yellow-dotted brown dishes, whistles and an oxen cart with yoke
def jug(x,y,s,c='#a5481f',d='#f4d58a'):G(x,y,s);E(3,2,40,8,'#000','opacity=".18"');P('M-22 0Q-44 -34 -34 -62Q-26 -82 -20 -92V-108H22V-92Q26 -82 34 -62Q44 -34 22 0Z',c);P('M32 -92Q62 -88 54 -56Q48 -38 34 -36','none',f'stroke="{c}" stroke-width="9"');fl(0,-50,16,d,'#1b6a45');[C(-30+i*10,-78+abs(i-3)*2,3,d) for i in range(7)];[C(-26+i*8.6,-22,3,d) for i in range(7)];R(-24,-112,48,7,d);Z()
jug(80,560,1.15);G(210,508,1);C(2,2,48,'#000','opacity=".15"');C(0,0,47,'#a5481f');C(0,0,38,'#8a3a18');fl(0,0,22,'#f4d58a','#1b6a45');[C(42*math.cos(a),42*math.sin(a),2.6,'#f4d58a') for a in[i*.393 for i in range(16)]];Z()
galo(330,560,.62,'#f4b41a',1);jug(440,560,.95,'#1b6a45','#fff');galo(560,560,.62,'#17171f',-1);G(690,508,1);C(2,2,48,'#000','opacity=".15"');C(0,0,47,'#1f5fb8');C(0,0,38,'#fff');heart(0,2,24,'#d9281c');heart(0,2,12,'#f4d03a');[C(42*math.cos(a),42*math.sin(a),2.6,'#fff') for a in[i*.393 for i in range(16)]];Z();jug(820,560,1.1)
[(L(f'M{x} 356v{h}','#8d5a36',2.4),heart(x,372+h,18,c),C(x,400+h,5,'#f4b41a')) for x,h,c in((690,20,'#d9281c'),(640,40,'#1b8a4b'),(820,24,'#1f5fb8'),(870,44,'#e2418a'),(80,30,'#8a5ad0'))]
# the biggest one on the table, the seller, small ones, paint brushes
person(150,900,300,'#fff','#5a4a40','#b9b4ad',SKIN[1],arms=[(HOLD,None),(UPR,None)],hat='straw',vest='#1b6a45');person(750,900,290,'#e2618a','#5a4a40','#4a3426',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],bun=True,apron='#fff');galo(752,770,.42,'#17171f')
R(-10,840,920,70,'#a5673a');R(-10,840,920,8,'#c98a55');[R(x,848,4,60,'#8a5230') for x in range(40,900,86)]
for x,b in((60,'#d9281c'),(270,'#17171f'),(640,'#1f5fb8'),(860,'#17171f')):galo(x,892,.36,b)
galo(450,884,1.5)
