start('day',161,420)
GR='lake';SK=1
sun(560,90,40);skyfill(0,150,skip=(3,4),seed=6);birds((640,190,1.1),(676,212,.9))
# hill of the old town with the cathedral and the bishop's palace on top
P('M0 480V210Q120 170 260 200T470 330L560 420V480Z','#9a8f7a');town(lambda x:252+max(0,(x-230))*.42,-10,520,270,470,24,wall=['#f7c98b','#e88f6a','#fff','#f2dcae','#d96a5a','#c9dbe8'],roof='#c9502f',w0=30,w1=46,h0=34,h1=50)
S=('#b5a78e','#8a7d66','#d2c6ae')
R(60,140,150,84,'#fffdf6');P('M52 142L78 112H192L218 142Z','#c9502f');[(win(72+i*22,152,11,18),win(72+i*22,186,11,18)) for i in range(6)]
G(300,240,1);mas(-58,0,34,120,S,.3);mas(24,0,34,120,S,.3);smerl(-60,-118,-22,-118,S,3,9);smerl(22,-118,60,-118,S,3,9);R(-26,-80,52,80,S[0]);C(0,-52,14,S[2]);C(0,-52,10,'#41608a');round_arch(-11,-32,22,32,'#4a3428');[P(f'M{x-18} -118Q{x} -142 {x+18} -118Z',S[2]) for x in(-41,41)];Z()
# cliff and the round white monastery of Serra do Pilar on the other side
P('M900 480V210Q820 200 760 236T690 330L640 480Z','#8a9a6a');P('M900 480V280Q820 290 760 340T700 480Z','#7a7266');G(820,226,1);R(-66,-56,132,60,'#fffdf6');P('M-72 -54Q-64 -76 -40 -78H40Q64 -76 72 -54Z','#d9cfba');R(-50,-96,100,20,'#fffdf6');P('M-54 -94Q-46 -142 0 -146Q46 -142 54 -94Z','#8a857c');P('M-54 -94Q-46 -142 0 -146Q-26 -130 -28 -94Z','#6b665e');R(-9,-162,18,18,'#fffdf6');cross(0,-160,.7);[R(-46+i*20,-44,9,18,'#41608a') for i in range(5)];[R(-42+i*18,-92,8,12,'#41608a') for i in range(5)];Z();[bush(x,y,r,'#4a7a40','#6fa04a','#9fc05a') for x,y,r in((730,290,22),(700,340,20),(880,300,24),(780,300,18))]
# river
R(500,420,240,60,'#a59a86');bricks(510,430,200,40,16,'#7f7563');sea(470,900,'#7fc9dc','#2f7aa0',50)
# iron bridge: big arch, upper deck for the metro, lower deck for cars (from photos)
IR=('#5f6f7a','#46545e','#8a9aa5')
def arc(t,r):a=math.pi*(1-t);return 610+262*math.cos(a),470-230*r*math.sin(a)
N=18
for k in range(N):
    (a,b),(c,d)=arc(k/N,1),arc((k+1)/N,1);(e,f),(g,h)=arc(k/N,.84+.0*k),arc((k+1)/N,.84);L(f'M{a:.0f} {b:.0f}L{g:.0f} {h:.0f}M{e:.0f} {f:.0f}L{c:.0f} {d:.0f}',IR[2],2.6)
for r,w in((1,8),(.84,7)):L('M'+'L'.join(f'{arc(k/40,r)[0]:.0f} {arc(k/40,r)[1]:.0f}' for k in range(41)),IR[0],w)
R(270,222,630,16,IR[0]);R(270,218,630,5,IR[2]);[L(f'M{x} 222L{x+14} 238M{x+14} 222L{x} 238',IR[2],2) for x in range(272,900,20)];L('M270 206H900',IR[1],3);[R(x,206,2.4,14,IR[1]) for x in range(274,900,18)]
for x in(330,390,830,884):R(x-5,238,10,(470-238) if x!=390 else 170,IR[0]);[L(f'M{x-5} {y}L{x+5} {y+16}',IR[2],2) for y in range(240,460,20)]
for k in(.18,.3,.42,.58,.7,.82):a,b=arc(k,1);R(a-3,238,6,max(0,b-238),IR[1])
R(346,424,530,12,IR[0]);R(346,420,530,4,IR[2]);[L(f'M{arc(k,1)[0]:.0f} {arc(k,1)[1]:.0f}V424',IR[1],2.6) for k in(.28,.36,.44,.5,.56,.64,.72)]
G(560,216,1);R(-84,-28,168,26,'#f4c52c','rx="8"');R(-78,-23,156,11,'#2f4a6a');[R(-52+i*26,-28,3,26,'#fff') for i in range(5)];Z();[R(x,408,24,11,c,'rx="4"') for x,c in((470,'#d9281c'),(600,'#2c7fd0'),(720,'#fff'))]
R(336,440,30,50,S[0]);R(854,440,30,50,S[0])
# tall narrow painted houses of the Ribeira with arches at the bottom, quay with umbrellas
HC=[('#f4b41a','#fff'),('#d9553a','#fff'),('#fffdf6','#1b6a45'),('#e8a04a','#fff'),('#7fb0d0','#fff'),('#c9402f','#f4d03a'),('#f2dcae','#2c5fb8')]
for i,(c,fr) in enumerate(HC):
    x=-14+i*52;h=250-abs(i-2)*14-(i%2)*18;R(x,640-h,52,h,c);R(x,640-h,10,h,'#000','opacity=".1"');P(f'M{x-3} {642-h}L{x+10} {620-h}H{x+42}L{x+55} {642-h}Z','#c9502f')
    for j in range(4):
        for q in(0,1):y=640-h+14+j*46;R(x+9+q*20,y,14,28,fr);R(x+11+q*20,y+2,10,24,'#41608a');R(x+7+q*20,y+26,18,4,'#2f3a44')
    if i%3==1:[P(f'M{x+8+k*13} {640-h+56}h10v14h-10Z',cc) for k,cc in enumerate(('#d9362b','#fff','#2c7fd0'))]
    round_arch(x+11,600,30,40,'#4a3a34')
R(-10,640,380,18,'#d9cfba');P('M-10 658H370L350 690H-10Z','#a59a86');bricks(-8,660,360,28,26,'#7f7563')
for x,c in((30,'#d9281c'),(110,'#f4b41a'),(190,'#fff'),(270,'#1b8a4b'),(330,'#d9281c')):L(f'M{x} 642V604','#5a4a40',3);P(f'M{x-28} 610L{x} 588L{x+28} 610Z',c)
[person(x,644,60,c,'#5a4a40',hat=h,arms=[(UP,None)] if k%2 else None) for k,(x,c,h) in enumerate(((66,'#2c7fd0','straw'),(150,'#e2618a',None),(232,'#d9362b','cap'),(304,'#8a5ad0','straw')))]
# rabelo boats with barrels, gulls and reflections
def rab(x,y,s,f=1,sl='#fff6df'):
    G(x,y,s,f);P('M-130 -24Q-110 24 -60 26H60Q120 20 146 -46Q100 -8 40 -6T-130 -24Z','#6b3a22');P('M-130 -24Q-60 -4 40 -6T146 -46L142 -34Q100 2 40 4T-126 -14Z','#f4b41a');R(-6,-160,7,156,'#8d5a36')
    if sl:P(f'M-62 -152H60L52 -40H-56Z',sl);P('M-62 -152H-30L-28 -40H-56Z','#000','opacity=".08"');(G(0,0,1,f),A('<text x="0" y="-88" font-family="Georgia,serif" font-weight="700" font-size="24" fill="#8a1f2c" text-anchor="middle">PORTO</text>'),Z())
    for i in range(4):E(-76+i*30,-20,16,15,'#a5673a');E(-76+i*30,-20,16,15,'none','stroke="#5a3420" stroke-width="3"');C(-76+i*30,-20,3,'#5a3420')
    R(84,-60,34,34,'#8d5a36');L('M116 -44L176 10','#8d5a36',6);E(0,30,140,8,'#e4f7fb','opacity=".8"');Z()
rab(560,700,1);rab(250,820,1.2,1,None);rab(720,850,1.15,-1);bust(236,796,130,'#fff',hat='wide',skin=SKIN[1],arms=[(FW,None)]);gull(430,600,1.1);gull(420,780,1,-1);duck(80,780,1);duck(130,800,1,-1);fish(60,870,.8);fish(440,890,.8,'#f4b41a','#d98a1c');stand(850,.1,.01)
