# the old summer picture of Coimbra with the big tree in summer green
random.seed(4);o[:]=[o[0].replace('</defs>',grad('s3',(0,'#5b8fd6'),(.45,'#b9b4e6'),(.75,'#ffc7b0'),(1,'#ffe3b0'))+grad('riv',(0,'#ffd0a8'),(.18,'#8fc0e2'),(1,'#2f6fae'))+grad('bank',(0,'#9fc455'),(1,'#5a9440'))+'</defs>')]
R(0,0,900,640,'url(#s3)')
for r,a in((96,.25),(70,.4)):C(196,392,r,'#fff0b8',f'opacity="{a}"')
C(196,392,48,'#fff4c6')
def pc(x,y,s,c1,c2):
    A(f'<g transform="translate({x} {y}) scale({s})">')
    for dx,dy,r in((-90,6,24),(-50,-8,34),(0,-18,42),(52,-4,32),(94,10,20)):C(dx,dy+8,r,c2)
    R(-108,8,216,28,c2,'rx="14"')
    for dx,dy,r in((-90,6,24),(-50,-8,34),(0,-18,42),(52,-4,32),(94,10,20)):C(dx+3,dy,r,c1)
    R(-104,2,212,26,c1,'rx="13"');A('</g>')
pc(330,150,.95,'#fff','#f3cfd6');pc(760,90,1.05,'#fff','#e6d3ee');pc(330,290,.6,'#fff1e6','#ffd3bd');pc(840,232,.55,'#fff6ee','#f7cdd0')
for x,y,s_ in((424,226,1.1),(462,204,.9),(396,196,.8),(690,214,1),(728,196,.8)):P(f'M{x-20*s_} {y-9*s_}Q{x-6*s_} {y-12*s_} {x} {y}Q{x+6*s_} {y-12*s_} {x+20*s_} {y-9*s_}Q{x+8*s_} {y-3*s_} {x} {y+7*s_}Q{x-8*s_} {y-3*s_} {x-20*s_} {y-9*s_}Z','#2b3560')
P('M0 520Q120 470 250 500T520 470V640H0Z','#9bb4c9');P('M0 548Q130 505 300 530T560 520V640H0Z','#7fa58f')
def top(x):
    p=[(200,560),(300,520),(380,440),(460,360),(520,322),(720,318),(800,372),(900,410)]
    for (a,b),(c,d) in zip(p,p[1:]):
        if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
    return 560 if x<200 else 410
P('M190 600Q300 520 380 440Q460 350 520 320H720Q800 370 900 408V620H190Z','#6fa05a')
WALL=['#fffaf0','#ffe7b5','#f9d0b4','#fff','#ffdccb','#f6e3c0','#f3c98f'];ROOF=['#d5623f','#c9553a','#e07a4c']
def home_(x,y,w,h):
    c=random.choice(WALL);f=random.choice(ROOF);R(x,y-h,w,h,c);R(x,y-h,w*.16,h,'#8a6a5a','opacity=".22"')
    if random.random()<.45:P(f'M{x-4} {y-h}L{x+w/2} {y-h-w*.36}L{x+w+4} {y-h}Z',f);P(f'M{x-4} {y-h}L{x+w/2} {y-h-w*.36}L{x+w*.4} {y-h}Z','#a8432f')
    else:P(f'M{x-4} {y-h}L{x+w*.16} {y-h-w*.26}H{x+w*.84}L{x+w+4} {y-h}Z',f);P(f'M{x-4} {y-h}L{x+w*.16} {y-h-w*.26}H{x+w*.3}L{x+w*.12} {y-h}Z','#a8432f')
    n=max(2,int(w//17));s_=w/n
    for i in range(n):
        for j in range(max(1,int(h//25))):
            a=x+s_*(i+.5)-4.5;b=y-h+7+j*23;R(a,b,9,14,random.choice(['#41608a','#41608a','#ffe08a','#5a4a6a']));R(a-1.5,b+14,12,2.6,'#fff')
# the university on top: long palace, tower, library
R(470,262,300,84,'#fff7e6');R(470,262,24,84,'#dccbb0');P('M460 264L486 214H640L664 264Z','#c9553a');P('M460 264L486 214H508L492 264Z','#9c3f2c')
for i in range(9):L(f'M{496+i*18} 262L{514+i*15} 217','#ab4632',1.8)
P('M652 264L676 224H760L784 264Z','#d5623f');
for i in range(6):L(f'M{672+i*18} 262L{688+i*13} 227','#b94c33',1.8)
R(462,262,320,7,ST);R(462,269,320,3,SH)
for i in range(14):
    if not 5<i<9:round_arch(482+i*21,282,12,24)
R(470,314,300,5,ST)
for i in range(20):R(476+i*15,320,5,24,ST)
R(588,252,74,94,ST);P('M580 256L625 224L670 256Z',ST);P('M590 254L625 230L625 254Z',SH);C(625,221,5,LT)
for i in range(3):round_arch(594+i*23,276,17,70,'#7a4b44')
# tower: square shaft, clock, belvedere with balustrade
R(528,118,56,150,'#fff3d6');R(528,118,17,150,'#dcc49a');R(522,198,68,7,ST);R(522,205,68,3,SH)
C(556,172,17,ST);C(556,172,13,'#fff');L('M556 172V163M556 172L562 175','#41608a',2.8)
for x in(536,564):round_arch(x,214,12,28)
R(518,110,76,9,LT);R(518,119,76,4,SH)
for i in range(9):R(521+i*8.4,97,4,13,ST)
R(518,94,76,5,LT)
for x in(520,592):pin(x,96,24,7)
R(536,62,40,34,'#fff3d6');R(536,62,12,34,'#dcc49a');round_arch(541,68,12,28,'#6a4a3a');round_arch(559,68,12,28,'#6a4a3a');R(530,56,52,7,LT)
P('M534 56Q556 26 578 56Z','#c9553a');P('M534 56Q556 26 556 41V56Z','#9c3f2c');L('M556 38V10','#4c3a30',3);P('M556 10L584 17L556 25Z','#1b8a4b');P('M568 13L584 17L568 22Z','#d9362b')
# old town tumbling down the hill
for k in range(8):
    x=196+random.uniform(-10,10)
    while x<900:
        w=random.uniform(36,58);y=352+k*32+random.uniform(-5,5)
        if y-26>top(x+w/2) and x+w<905 or y-26>top(min(899,x+w/2)):
            home_(x,y,w,random.uniform(38,54));x+=w+random.uniform(-3,6)
            if random.random()<.16:bush(x+6,y-10,13,'#2e7a45','#4a9a4b','#7dbb52');x+=16
        else:x+=22
# old cathedral, like a small fortress
R(690,420,104,96,'#e8cf9e');R(690,420,24,96,'#c4a56c')
for i in range(6):R(692+i*17.5,408,11,14,'#e8cf9e');R(692+i*17.5,408,4,14,'#c4a56c')
round_arch(724,466,36,50,'#6a4a3a');round_arch(732,430,20,26,'#41608a')
# riverside: trees, wall, bridge
for x in range(330,910,46):
    R(x-3,574,6,26,'#6b4a34');bush(x,562,25,'#2f7a3f','#4c9c45','#86c052')
R(300,598,600,16,'#d9c9a6');R(300,612,600,8,'#a99877')
R(0,614,900,286,'url(#riv)')
R(0,568,330,15,'#e9e2d2');R(0,583,330,8,'#b9ae98');R(0,556,330,3,'#6b7a86')
for x in range(4,330,18):R(x,556,2.5,13,'#6b7a86')
for a,b in((-60,96),(96,216),(216,330)):P(f'M{a+10} 591Q{(a+b)/2} 607 {b-10} 591V583H{a+10}Z','#cfc5b0')
for x in(96,216):P(f'M{x-20} 588H{x+20}L{x+12} 634H{x-12}Z','#cfc5b0');P(f'M{x-20} 588H{x-6}L{x-5} 634H{x-12}Z','#a99d86')
P('M316 583H352V626H326Z','#cfc5b0')
for x,c in((40,'#d9362b'),(140,'#f4b41a')):R(x,552,46,16,c,'rx="4"');R(x+8,543,28,11,c,'rx="4"');R(x+11,545,10,8,'#dff0fa');R(x+24,545,9,8,'#dff0fa');C(x+11,568,5,'#2b2b33');C(x+36,568,5,'#2b2b33')
R(248,526,18,42,'#1f4f86');P('M244 526H270L257 508Z','#1f4f86')
# reflections
A('<g opacity=".38">');R(534,620,44,150,'#fff3d6');R(470,620,300,34,'#fffaf0')
for x,w,h,c in((360,40,60,'#ffe7b5'),(412,46,76,'#f9d0b4'),(600,50,84,'#ffe7b5'),(670,44,96,'#fffaf0'),(730,60,70,'#e8cf9e'),(806,50,64,'#f9d0b4')):R(x,620,w,h,c)
A('</g>')
for _ in range(34):
    x,y=random.uniform(230,890),random.uniform(640,880);w=random.uniform(26,70);L(f'M{x:.0f} {y:.0f}q{w/4:.0f} -5 {w/2:.0f} 0t{w/2:.0f} 0',random.choice(['#e4f4fb','#ffe3c2','#a9d3ec']),3)
# water jets
for x,d in((440,1),(860,-1)):
    for i in range(4):L(f'M{x} 648Q{x+d*(20+i*14)} {560-i*7} {x+d*(46+i*24)} 646','#fff',3.4,'opacity=".85"')
    E(x+d*50,650,60,8,'#fff','opacity=".7"')
# traditional Mondego boat with sail
A('<g transform="translate(684 742)">');E(0,46,132,13,'#2a5f97');P('M-128 4Q-116 44 -70 48H70Q116 44 138 -16Q92 16 0 16T-128 4Z','#7a4a2c');P('M-128 4Q-116 44 -70 48H70Q116 44 124 14Q60 34 0 34T-128 4Z','#5a331d');L('M-124 7Q-60 20 0 20T132 -10','#f4b41a',4.6);R(-6,-128,7,146,'#8a5a36');P('M4 -122Q78 -84 82 -14Q40 -2 4 0Z','#fff6e2');P('M4 -122Q36 -84 34 -4Q18 -1 4 0Z','#ecd9b4');P('M30 -58q9-14 18 0q9-14 18 0q-3 13-18 24q-15-11-18-24Z','#d9362b')
R(-86,-6,40,22,'#d9a860','rx="3"');R(-82,-16,32,12,'#a9dcf0','rx="3"');E(100,-32,22,7,'#f2d48c');P('M88 -34Q90 -50 100 -50T112 -34Z','#f2d48c');C(100,-24,10,'#c98f6b');P('M80 16Q80 -14 100 -14T120 10Z','#3f8fd0');A('</g>')
def duck(x,y,s,f=1):A(f'<g transform="translate({x} {y}) scale({s*f} {s})">');P('M-26 0Q-30 -14 -36 -12Q-24 14 0 14Q24 14 24 -2Q8 -10 -4 -6T-26 0Z','#8a6a4a');P('M-14 -2Q0 -10 14 0Q4 10 -8 7Z','#d8c4a0');C(24,-14,10,'#1f7a52');R(17,-7,13,4,'#fff');P('M33 -16L45 -12L33 -9Z','#f4a01a');C(27,-17,1.8,'#111');A('</g>')
duck(424,770,1);duck(478,806,.8);duck(840,850,.95,-1)
# near bank, students in black capes with a Portuguese guitar
P('M0 664Q150 676 250 740T430 900H0Z','#b98f5a');P('M0 654Q150 664 254 730T420 900H0Z','url(#bank)');P('M0 720Q120 730 190 790T290 900H210Q170 820 110 790T0 768Z','#f0d9a0')
for _ in range(56):
    x=random.uniform(0,330);y=random.uniform(690,895)
    if y>664+max(0,x-60)*.62+18 and not(720+x*.28<y<790+x*.4):C(x,y,4.6,random.choice(['#fff','#ffd23f','#ff7a9a','#d94fa0']));C(x+1,y-1,1.6,'#f4a01a')
def student(x,y,s,hair,guit=False,f=1):
    A(f'<g transform="translate({x} {y}) scale({s*f} {s})">');E(4,2,58,10,'#3f7030')
    P('M-44 0Q-46 -62 -16 -84H16Q42 -66 48 0Z','#1d1b26');P('M-44 0Q-46 -62 -16 -84H-6Q-24 -50 -20 0Z','#35324a');P('M-9 -84L0 -62L9 -84Z','#fff');P('M-3 -78L0 -60L3 -78Z','#1d1b26')
    R(-6,-94,12,12,'#e0a57c');C(0,-104,16,'#e8b48c');P(f'M-17 -102Q-20 -126 0 -126Q20 -126 17 -102Q9 -116 0 -115T-17 -102Z',hair)
    if guit:P('M-2 -26Q-34 -46 -38 -18Q-40 10 -10 6Q14 2 10 -16Q22 -20 26 -30L20 -38Q10 -34 -2 -26Z','#d98a3a');C(-14,-14,8,'#5a331d');L('M14 -30L56 -62','#7a4a2c',8);C(62,-67,10,'#d98a3a');L('M-22 -8L56 -62','#ffe9b8',1.6);L('M24 -58Q34 -44 40 -48','#e8b48c',9);L('M-34 -48Q-30 -26 -16 -20','#e8b48c',9)
    else:P('M20 -30L58 -24L54 -4L14 -10Z','#d9362b');P('M20 -30L38 -26L34 -8L14 -10Z','#fff')
    A('</g>')
student(108,850,1.12,'#4a2f22',True);student(222,862,1.0,'#a8602e',f=-1)
# big tree overhanging top left
P('M-10 660Q24 470 10 300Q4 200 -20 140H34Q50 220 62 320Q74 500 66 660Z','#7a5236');P('M-10 660Q24 470 10 300Q4 200 -20 140H0Q26 240 32 330Q44 500 24 660Z','#5b3b27');L('M48 262Q100 200 150 170M54 330Q100 300 128 262','#7a5236',13)
for x,y,r in((10,40,64),(90,30,62),(168,66,54),(40,122,58),(120,134,52),(196,130,36),(16,206,46),(150,190,34),(108,230,30),(228,40,40)):bush(x,y,r,'#2a6e3a','#48963f','#86c052')
for _ in range(50):
    x,y,q,cc=random.uniform(0,250),random.uniform(0,240-0*1),random.uniform(3,6),random.choice(['#a5d868','#5fae4a','#1f5b32'])
    if any(math.hypot(x-a,y-b)<c*1.05 for a,b,c in((10,40,64),(90,30,62),(168,66,54),(40,122,58),(120,134,52),(196,130,36),(16,206,46),(150,190,34),(108,230,30),(228,40,40))):C(x,y,q,cc)
