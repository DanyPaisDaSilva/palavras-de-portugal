start('night',203,900)
GR='night';SK=2
stars(70,360);moon(120,90,34);fireworks(330,90,64,'#8fd3f0');fireworks(150,250,50,'#ff9ac0')
# big wheel with colored cabins and light bulbs
CX,CY,RR=620,300,220
L(f'M{CX} {CY}L{CX-110} 610M{CX} {CY}L{CX+110} 610','#8a9ad0',13);L(f'M{CX-66} 486H{CX+66}','#8a9ad0',8)
for i in range(16):a=i*math.pi/8;L(f'M{CX} {CY}L{CX+RR*math.cos(a):.0f} {CY+RR*math.sin(a):.0f}','#5f70b5',4)
C(CX,CY,RR,'none','stroke="#8a9ad0" stroke-width="8"');C(CX,CY,RR-34,'none','stroke="#5f70b5" stroke-width="5"')
[C(CX+RR*math.cos(i*math.pi/32),CY+RR*math.sin(i*math.pi/32),4.6,('#ffe27a','#ff9ac0','#8fd3f0','#a5e8a0')[i%4]) for i in range(64)];[C(CX+(RR*k)*math.cos(i*math.pi/8),CY+(RR*k)*math.sin(i*math.pi/8),4,('#ffe27a','#ff9ac0')[i%2]) for i in range(16) for k in(.3,.5,.68)]
C(CX,CY,30,'#d9281c');C(CX,CY,20,'#f4c52c');C(CX,CY,9,'#fff')
CB=['#d9281c','#f4b41a','#2c7fd0','#1b8a4b','#e2418a','#8a5ad0','#f07a1c','#3fbfd0']
for i in range(8):
    a=i*math.pi/4+math.pi/8;x,y=CX+RR*math.cos(a),CY+RR*math.sin(a);G(x,y,1);L('M0 0V14','#c5cdf0',4);P('M-30 14H30L24 6H-24Z',CB[i]);R(-26,14,52,14,'#141c4a','opacity=".25"');[C(b,26,7,SKIN[(i+k)%3]) for k,b in enumerate((-10,10))];P('M-28 32H28Q26 56 0 56Q-26 56 -28 32Z',CB[i]);R(-28,32,56,5,'#fff','opacity=".5"');L('M-26 14V34M26 14V34','#c5cdf0',3);Z()
# strings of lamps, merry-go-round with a stripy roof and horses
for y,d in((380,30),(430,24)):
    L(f'M-10 {y}Q220 {y+d*2} 420 {y-10}','#8a9ad0',2.4);[C(12+i*30,y+d*4*(i/14)*(1-i/14)-10*i/14+6,6,('#ffe27a','#ff9ac0','#8fd3f0','#a5e8a0','#ffb84a')[i%5]) for i in range(14)]
ground(604,'#5f5488','#3f3866');E(200,690,190,26,'#000','opacity=".25"');P('M20 470Q200 372 380 470L392 500H8Z','#d9281c');[P(f'M{200+a*.1:.0f} 424L{200+a} {478-abs(a)*.05:.0f}L{200+a+36} {478-abs(a+36)*.05:.0f}Z','#fffaf0') for a in(-174,-102,-30,42,114)];P('M200 424V396','#fff');L('M200 426V392','#f4c52c',5);P('M200 392l24 8l-24 8Z','#f4c52c');[P(f'M{8+i*32} 498h32q-4 24 -16 24t-16 -24Z',('#f4c52c','#fffaf0')[i%2]) for i in range(12)];[C(24+i*32,500,4.6,'#ffe9a0') for i in range(12)]
R(180,516,40,150,'#f4c52c');[R(184,524+i*20,32,8,'#d9281c') for i in range(7)];R(16,664,368,24,'#d9281c');R(16,664,368,7,'#f4c52c')
for x,c,m,f in((70,'#fffaf0','#d9281c',1),(140,'#8fd3f0','#2c5fb8',1),(258,'#ffa5cc','#8a5ad0',1),(330,'#fffaf0','#1b8a4b',1)):L(f'M{x} 520V664','#ffe27a',5);horse(x,652,.62,c,m,f);bust(x-2,596,66,pick(['#d9362b','#2c7fd0','#f4b41a','#1b8a4b']),skin=SKIN[x%3],arms=[(UP,None)])
# stall with farturas (long fried dough) and stall with toys, people with candy floss
def stall(x,y,w,c,t):
    R(x,y-110,w,110,'#7a3f2c');R(x+8,y-102,w-16,50,'#ffe9b0');R(x-8,y-56,w+16,12,'#c98a55');[P(f'M{x-10+i*(w+20)/8:.1f} {y-150}h{(w+20)/8:.1f}v34q{-(w+20)/16:.1f} 20 {-(w+20)/8:.1f} 0Z',(c,'#fffaf0')[i%2]) for i in range(8)];R(x-10,y-186,w+20,38,c,'rx="6"');A(f'<text x="{x+w/2}" y="{y-159}" font-family="Georgia,serif" font-weight="700" font-size="27" fill="#fff" text-anchor="middle">{t}</text>');[C(x-6+i*(w+12)/9,y-188,4.4,'#ffe27a') for i in range(10)]
stall(470,760,190,'#d9281c','FARTURAS');bust(530,706,96,'#fff',hat='cap',skin=SKIN[1],arms=[(UPR,None)]);[P(f'M{590+i*14} 698q-7 -8 0 -16t0 -16','none','stroke="#d99a4a" stroke-width="10" stroke-linecap="round"') for i in range(4)];[L(f'M{498+i*20} 702h12','#d99a4a',8) for i in range(2)]
stall(710,740,170,'#1b8a4b','FEIRA');[C(736+i*28,664+(i%2)*14,11,c) for i,c in enumerate(('#d9281c','#f4b41a','#2c7fd0','#e2418a','#8a5ad0'))];bust(795,688,84,'#f4b41a',skin=SKIN[0],bun=True,arms=[(UP,None)])
def floss(x,y,s,c):L(f'M{x} {y}v{40*s}','#fffaf0',4);[C(x+a*s,y+b*s,r*s,c) for a,b,r in((-10,-8,14),(10,-8,14),(0,-20,15),(0,2,14))]
person(100,870,180,'#f4b41a','#5a4a40','#4a3426',SKIN[1],arms=[(HIP,None),(UPR,None)],hat='cap');floss(144,690,1.1,'#ffb5d5');person(190,876,174,'#e2618a','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)]);person(280,884,120,'#2c7fd0','#d9362b','#4a3426',SKIN[2],arms=[(UP,None)]);L('M252 768L220 660','#fff',2);[ (E(x,y,22,27,c),P(f'M{x-5} {y+30}h10l-5 -6Z',c),L(f'M{x} {y+30}L252 768','#dfe4ff',1.6)) for x,y,c in((214,630,'#d9281c'),(262,618,'#f4b41a'),(240,592,'#1b8a4b'))]
person(400,884,170,'#1b8a4b','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(FW,None)],hat='wide');person(690,880,170,'#8a5ad0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],bun=True);person(770,884,170,'#d9362b','#2c4f8a','#4a3426',SKIN[1],arms=[(UP,None),(HIP,None)]);floss(560,800,1,'#a5d8f5');person(590,886,116,'#f07a1c','#2c5fb8','#8a5a2c',SKIN[0],arms=[(UP,None)]);dog(860,888,.8)
