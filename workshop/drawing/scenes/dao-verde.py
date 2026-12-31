start('gold',204,360)
GR='grass';SK=2
sun(690,190,50,'#fff8d8','#ffe9a0');pc(140,90,.8,'#fff5e6','#f7cfa8');pc(420,60,.6,'#fff5e6','#f7cfa8');pc(820,80,.6,'#fff5e6','#f7cfa8');birds((300,170,1.2),(340,194,1),(540,140,1),(790,262,1.1),(866,176,1.2));pc(826,226,.62,'#fff5e6','#f7cfa8');pc(210,238,.5,'#fff5e6','#f7cfa8')
P('M0 380V290L110 220L210 270L330 200L450 270L590 230L720 290L900 240V380Z','#a59aa8');ridge(330,16,'#8f9a7a',5);forest(362,46,14,26,('#4f7f45','#6a9a4b','#3f6f3f','#5d9148'),16)
# granite manor house with a chapel-free front, arched stairs and coat of arms, tall palms, stone wall
S=('#b9ad9b','#8c8170','#d8cebd')
G(250,470,1);R(-120,-110,230,112,'#fffdf6');[R(x,-110,12,112,S[0]) for x in(-120,-10,98)];P('M-132 -106L-96 -150H86L122 -106Z','#c9502f');[L(f'M{-126+i*16} -107L{-92+i*11.6:.0f} -148','#9c3a22',2) for i in range(16)];R(-126,-112,242,8,S[2]);[(R(x-14,-92,28,42,S[0]),R(x-10,-88,20,34,'#41608a')) for x in(-88,-48,28,68)];R(-20,-92,30,46,S[0]);R(-15,-87,20,40,'#6b3f28');P('M-70 2V-20L-26 -46H16L60 -20V2Z',S[0]);[L(f'M{-68+i*8} {-18-i*5}H{58-i*8}',S[2],3) for i in range(6)];round_arch(-20,-26,30,28,'#4a3a30');[round_arch(x,-36,24,38,'#5a3d2c') for x in(-102,74)];P('M-14 -112h18v14q0 9 -9 13q-9 -4 -9 -13Z',S[2]);Z()
palm(420,480,.95);cyp(96,476,140);cyp(120,476,110);R(0,462,900,26,S[0]);bricks(4,466,892,18,60,S[1]);R(0,458,900,7,S[2])
# rows of vines in autumn colors going away from us
GP('M0 900V486H900V900Z','#b9c46a','#7f9a48')
VX=520
for i in range(-9,10):
    if abs(i)<1:continue
    for k in range(15):
        t=(k/14)**1.7;y=496+t*300;x=VX+i*(26+t*150);s=.24+t*1.05
        if -60<x<960 and not(y>690 and 300<x<760):
            [C(x+rnd(-26,26)*s,y-rnd(4,46)*s,rnd(13,20)*s,pick(['#8fc04a','#5f9a3a','#4a8a38','#a5cc5a','#3f7a35','#6fae45'])) for _ in range(6)]
            if s>.55:[C(x+b*s,y-10*s+c*s,4.4*s,pick(['#b9d86a','#d3e88a'])) for b,c in((-6,0),(2,0),(-2,8),(6,7))]
for k in range(12):t=(k/11)**1.7;y=500+t*400;w=12+t*70;L(f'M{VX-w} {y}H{VX+w}','#93a650',2+t*4)
# ox cart with a big barrel, two oxen, driver; tasting table
def ox(x,y,s,f=1):cow(x,y,s,'#a5672f',f)
ox(640,740,1.3);G(440,730,1.2);E(20,24,120,12,'#000','opacity=".18"');R(-80,-12,210,14,'#8d5a36');C(-30,6,34,'#7a4a2c');C(-30,6,25,'#c98a55');C(-30,6,9,'#5a3420');[L(f'M-30 6L{-30+30*math.cos(a):.0f} {6+30*math.sin(a):.0f}','#7a4a2c',6) for a in(0,1.05,2.1,3.14,4.2,5.24)];P('M-72 -86H72Q88 -50 72 -14H-72Q-88 -50 -72 -86Z','#b97a48');[L(f'M-76 {-74+i*14}H76','#8a5230',2) for i in range(5)];[R(a,-88,8,76,'#4a4e56') for a in(-52,-8,42)];L('M130 -6L170 -40','#8d5a36',8);Z()
person(300,770,170,'#fff','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(FW,None)],hat='wide',vest='#4a3a30');L('M350 660L520 640','#8d5a36',4)
P('M560 830H880L900 870V900H540Z','#fffaf0');[L(f'M{590+i*46} 830L{580+i*52} 900','#8a1f2c',5,'opacity=".5"') for i in range(7)];L('M552 862H900','#8a1f2c',5,'opacity=".5"');wine(620,866,.95,'#3a2a2c');A('<text x="620" y="836" font-family="Georgia,serif" font-weight="700" font-size="14" fill="#8a1f2c" text-anchor="middle">DÃO</text>');glass(690,866,.95,'#8a1f3c');glass(850,870,.95,'#8a1f3c');bread(770,874,.8)
daisies(300,380,800,890,12,('#fff','#ffd23f','#f58ac2'),6);daisies(16,46,840,890,5,('#fff','#ffd23f','#f58ac2'),6);daisies(470,540,800,890,10,('#fff','#ffd23f','#f58ac2'),6);person(90,870,180,'#e2618a','#fff','#8a5a2c',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw');glass(134,704,.62,'#8a1f3c');person(196,884,172,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(HIP,None),(FW,None)],hat='cap');glass(252,776,.62,'#8a1f3c');dog(420,884,.95);rabbit(330,888,1.05,-1)
