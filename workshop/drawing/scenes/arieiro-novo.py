def kes(x,y,s,f=1):G(x,y,s,f);P('M-4 -4Q-30 -40 -70 -34L-58 -24L-66 -20L-48 -14Q-24 -8 -8 8Z','#a5623a');P('M4 -4Q26 -44 64 -44L56 -32L64 -28L46 -20Q24 -10 8 8Z','#c07a48');P('M-70 -34L-58 -24L-66 -20L-54 -16L-46 -28ZM64 -44L56 -32L64 -28L52 -22L44 -36Z','#4a3a34');P('M-10 -6Q0 -16 12 -8L20 -10L18 -2Q6 10 -10 10L-40 26L-44 14Z','#d9a573');P('M-30 14L-40 26L-44 14L-32 8Z','#4a3a34');C(15,-9,6.5,'#8f9aa5');P('M20 -10l7 3l-8 2Z','#e8a52a');C(16,-10,1.5,'#111');Z()
# summer picture of the Pico do Arieiro, corrected after the photo: path of stone slabs with thin posts and steel cables, radar dome on its pale tower, no goats
def red(x,y,s,f=1):
    """red-legged partridge"""
    G(x,y,s,f);E(0,2,34,6,'#000','opacity=".2"');L('M-4 -6V2M8 -6V2','#d9442b',3);P('M-34 -14Q-28 -36 0 -36Q28 -36 26 -16Q14 -2 -8 -4Q-26 -4 -34 -14Z','#c9a887');[L(f'M{-6+i*8} -30q8 10 2 22',('#5f3f2f','#f3e6cd')[i%2],3) for i in range(4)];C(24,-40,10,'#b59a7c');P('M16 -36Q24 -26 32 -36L30 -30Q24 -24 18 -30Z','#2b2320');E(26,-34,7,4.6,'#fff6e8');P('M33 -42L43 -39L33 -36Z','#d9442b');C(27,-42,2,'#111');P('M-34 -14L-50 -8L-32 -6Z','#8a5a3a');Z()
start('gold',125,560,())
GR='grass';SK=2
sun(330,250,56,'#fff8d8','#ffe9a0');pc(150,90,.8,'#fff5e6','#f7cfa8');pc(420,60,.6,'#fff5e6','#f7cfa8');pc(664,70,.62,'#fff5e6','#f7cfa8');pc(824,112,.56,'#fff5e6','#f7cfa8');birds((800,40,1.3),(846,56,1.1),(812,72,1));kes(818,214,1.15);pc(650,206,.62,'#fff5e6','#f7cfa8');birds((520,214,1.7),(566,240,1.4),(500,250,1.3));pc(196,226,.6,'#fff5e6','#f7cfa8');birds((540,150,1.2),(574,170,1),(120,190,1.1),(250,130,.9))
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
C(150,662,30,'#e8eef2');C(140,654,12,'#fff');P('M150 632A30 30 0 0 1 180 662H164Q166 646 150 632Z','#b9c9d4');P('M130 684H170L176 712H124Z','#d5d9dc');P('M130 684H142L138 712H124Z','#a9b2b9');R(126,680,48,7,'#f3f6f8');G(520,540,1);L('M0 0v-46','#6b5a50',5);R(0,-46,36,16,'#d9281c');Z()
PT=[(230,900),(300,840),(250,780),(330,730),(300,690),(380,650),(420,620),(470,590),(512,552)]
SL=[];y=900
def pw(v):
    for (a,b),(c,d) in zip(PT,PT[1:]):
        if d<=v<=b:q_=(b-v)/(b-d);return a+(c-a)*q_,(20+54*(v-520)/380)
    return PT[-1][0],20
P('M'+'L'.join(f'{x-20-54*(b-520)/380:.0f} {b}' for x,b in PT)+'L'+'L'.join(f'{x+20+54*(b-520)/380:.0f} {b}' for x,b in reversed(PT))+'Z','#8a6a4e')
while y>556:
    k=(y-520)/380;h=9+22*k;x,w=pw(y);x2,w2=pw(max(552,y-h));n=2 if k>.12 else 1;c=[-1]+([rnd(-.3,.3)] if n==2 else [])+[1]
    for i in range(n):P(f'M{x+w*c[i]+2:.0f} {y-rnd(0,3):.0f}L{x2+w2*c[i]+2+rnd(0,4):.0f} {y-h+2+rnd(0,3):.0f}L{x2+w2*c[i+1]-2-rnd(0,4):.0f} {y-h+2+rnd(0,3):.0f}L{x+w*c[i+1]-2:.0f} {y-rnd(0,3):.0f}Z',pick(('#e8d2a5','#d9bf90','#f0dfb8','#cdb283')))
    y-=h
# thin posts with two steel cables on both sides, as on the real path
for sd in(-1,1):
    ps=[(x+sd*(26+58*(b-520)/380),b,34+40*(b-520)/380) for x,b in PT[:-1]]
    for v in(1,.5):L('M'+'L'.join(f'{x:.0f} {b-h*v:.0f}' for x,b,h in ps),'#eef1f2',2.6)
    for x,b,h in ps:L(f'M{x:.0f} {b}V{b-h:.0f}','#6b3f2f',4.6);C(x,b-h,3.4,'#dfe4e6')
# hikers, purple flowers of the mountain (massaroco), goats, little petrel flying
def mas_(x,y,s):G(x,y,s);[P(f'M{a} 0Q{a*1.5-9} -40 {a*1.5} {-h}Q{a*1.5+9} -40 {a} 0Z',c) for a,h,c in((-26,84,'#5a5ad0'),(0,104,'#6a6ae0'),(26,86,'#5a5ad0'),(-14,70,'#8a8af0'),(14,72,'#8a8af0'))];[P(f'M0 4Q{a} -26 {a*1.6} -14Q{a} 0 0 4Z','#4a8a45') for a in(-34,-18,18,34)];Z()
for a in((60,890,1.2),(140,896,1),(660,890,1.2),(740,880,1.3),(850,894,1.2),(560,896,.9)):mas_(*a)
person(420,850,200,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(HIP,None),(FW,None)],hat='cap');L('M480 730L492 856','#c9d2d8',5);G(420,734,1);R(-42,-14,24,56,'#1b6a45','rx="7"');Z();person(330,860,180,'#2c7fd0','#8a5ad0','#c98a4a',SKIN[0],arms=[(UP,None),(HIP,None)],hat='cap');person(300,706,60,'#f4b41a','#5a4a40',arms=[(UP,None)]);person(440,622,40,'#e2618a','#2c5fb8');[rock(x,y,r,'#a5826a') for x,y,r in((640,716,24),(668,722,17))];red(790,752,1.35,-1);red(846,772,1.0,-1);kes(600,430,.9,-1);kes(170,540,.7)
