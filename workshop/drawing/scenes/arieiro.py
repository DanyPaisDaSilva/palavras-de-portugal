start('gold',125,560,())
GR='grass';SK=2
sun(330,250,56,'#fff8d8','#ffe9a0');pc(150,90,.8,'#fff5e6','#f7cfa8');pc(420,60,.6,'#fff5e6','#f7cfa8');pc(740,90,.8,'#fff5e6','#f7cfa8');birds((560,150,1.2),(600,174,1),(120,190,1.1),(250,130,.9))
# jagged peaks over a sea of clouds
def pk(x,y,w,h,c,cd,cl):
    P(f'M{x-w} {y}L{x-w*.62} {y-h*.42}L{x-w*.44} {y-h*.38}L{x-w*.2} {y-h*.8}L{x} {y-h}L{x+w*.14} {y-h*.78}L{x+w*.36} {y-h*.62}L{x+w*.56} {y-h*.3}L{x+w} {y}Z',c);P(f'M{x} {y-h}L{x+w*.14} {y-h*.78}L{x+w*.36} {y-h*.62}L{x+w*.56} {y-h*.3}L{x+w} {y}H{x+w*.1}L{x+w*.2} {y-h*.4}L{x-w*.04} {y-h*.6}Z',cd);P(f'M{x-w*.2} {y-h*.8}L{x} {y-h}L{x-w*.04} {y-h*.6}L{x-w*.2} {y-h*.3}Z',cl)
pk(700,440,200,200,'#a58f9a','#8a7585','#c4aab0');pk(120,450,190,190,'#a58f9a','#8a7585','#c4aab0');pk(480,440,150,120,'#b5a0a8','#9a8592','#d0b8bc')
def fog(y,cs,seed,r0=26,r1=52):
    random.seed(seed);[C(x+rnd(-14,14),y+rnd(-10,10),rnd(r0,r1),cs[0]) for x in range(-20,940,38)];[C(x+rnd(-14,14),y+18+rnd(-6,8),rnd(r0,r1),cs[1]) for x in range(-20,940,40)];R(0,y+20,900,120,cs[1])
fog(420,('#ffe9d0','#fff6ea'),3)
pk(820,640,250,300,'#8a6a5a','#6a4f46','#b08a70');pk(260,620,210,230,'#94705c','#745648','#ba9478');pk(66,660,140,250,'#8a6a5a','#6a4f46','#b08a70');fog(560,('#ffe4cc','#fff8f0'),5,30,60)
# the ridge with the footpath, stairs and a rope fence going up to the radar dome
P('M0 900V700L70 660L130 690L210 610L300 650L380 560L450 600L520 540L600 610L680 590L760 660L900 640V900Z','#8a6450');P('M380 560L450 600L520 540L600 610L560 760L470 700L400 780Z','#a87e62');P('M520 540L600 610L680 590L760 660L900 640V900H700L640 740L580 700Z','#6e4e40')
random.seed(9);[P(f'M{x} {y}l{rnd(14,40)} {rnd(-26,-8)}l{rnd(8,26)} {rnd(16,40)}l{rnd(-40,-16)} {rnd(6,20)}Z',pick(['#a87e62','#6e4e40','#b98f70','#7a5a48'])) for x,y in[(rnd(0,860),rnd(720,890)) for _ in range(60)]]
C(150,662,30,'#e8eef2');C(140,654,12,'#fff');P('M150 632A30 30 0 0 1 180 662H164Q166 646 150 632Z','#b9c9d4');R(122,674,56,18,'#c9603a');G(520,540,1);L('M0 0v-46','#6b5a50',5);R(0,-46,36,16,'#d9281c');Z()
PT=[(230,900),(300,840),(250,780),(330,730),(300,690),(380,650),(420,620),(470,590),(512,552)]
for (a,b),(c,d) in zip(PT,PT[1:]):
    k0=(b-520)/380;k1=(d-520)/380;w0,w1=20+54*k0,20+54*k1;P(f'M{a-w0} {b}L{a+w0} {b}L{c+w1} {d}L{c-w1} {d}Z','#e8d2a5');n=6
    for i in range(n):t=i/n;x=a+(c-a)*t;y=b+(d-b)*t;w=w0+(w1-w0)*t;L(f'M{x-w:.0f} {y:.0f}H{x+w:.0f}','#b5976a',3)
[L(f'M{a+30+54*(b-520)/380:.0f} {b}v{-34-20*(b-520)/380:.0f}','#5a4a40',5) for a,b in PT[:-1]];L('M'+'L'.join(f'{a+30+54*(b-520)/380:.0f} {b-30-20*(b-520)/380:.0f}' for a,b in PT[:-1]),'#f4ead4',4)
# hikers, purple flowers of the mountain (massaroco), goats, little petrel flying
def mas_(x,y,s):G(x,y,s);[P(f'M{a} 0Q{a*1.5-9} -40 {a*1.5} {-h}Q{a*1.5+9} -40 {a} 0Z',c) for a,h,c in((-26,84,'#5a5ad0'),(0,104,'#6a6ae0'),(26,86,'#5a5ad0'),(-14,70,'#8a8af0'),(14,72,'#8a8af0'))];[P(f'M0 4Q{a} -26 {a*1.6} -14Q{a} 0 0 4Z','#4a8a45') for a in(-34,-18,18,34)];Z()
for a in((60,890,1.2),(140,896,1),(660,890,1.2),(740,880,1.3),(850,894,1.2),(560,896,.9)):mas_(*a)
person(420,850,200,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(HIP,None),(FW,None)],hat='cap');L('M480 730L492 856','#c9d2d8',5);G(420,734,1);R(-42,-14,24,56,'#1b6a45','rx="7"');Z();person(330,860,180,'#2c7fd0','#8a5ad0','#c98a4a',SKIN[0],arms=[(UP,None),(HIP,None)],hat='green');person(300,706,60,'#f4b41a','#5a4a40',arms=[(UP,None)]);person(440,622,40,'#e2618a','#2c5fb8');goat(790,740,1.1,-1);goat(640,700,.9,1,'#efe6d6');gull(620,420,1.1);gull(170,540,.9,-1)
