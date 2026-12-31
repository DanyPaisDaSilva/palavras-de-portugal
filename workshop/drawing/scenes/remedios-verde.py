start('day',202,330)
GR='grass';SK=1
sun(120,90,40);skyfill(0,150,skip=(0,2,3,5),seed=8);birds((220,60,1),(700,190,1.1));pc(820,70,.6)
R(0,280,900,620,'#3f7a45');random.seed(8)
for y in range(200,900,44):
    for x in range(-10,910,46):
        if abs(x-450)>190+(y-200)*.22:C(x+rnd(-14,14),y+rnd(-14,14),rnd(26,42),pick(['#2f6a3a','#3f8045','#4a8f45','#5a9a4b','#7cba55','#35703d','#6fae4f','#58a24c']))
W='#fffdf6';S=('#a99b84','#7f725d','#cdbfa8')
# big white church with two slim bell towers, dark carved frames and curly gable (from photos)
G(450,420,1.12)
R(-74,-190,148,190,W);[R(x,-190,11,190,S[0]) for x in(-74,63)]
for s in(-1,1):
    x=s*102;R(x-32,-232,64,232,W);[R(x+a,-232,10,232,S[0]) for a in(-32,22)];[R(x-37,y,74,8,S[2]) for y in(-118,-196)];round_arch(x-11,-184,22,44,'#41608a');round_arch(x-11,-96,22,40,'#41608a')
    R(x-26,-306,52,74,W);[R(x+a,-306,9,74,S[0]) for a in(-26,17)];R(x-34,-238,68,9,S[2]);round_arch(x-12,-296,24,50,'#3a322c');P(f'M{x} -278q9 5 9 20h-18q0 -15 9 -20Z','#c9982c');R(x-32,-314,64,9,S[2]);P(f'M{x-22} -314Q{x-24} -336 {x-10} -342Q{x-12} -356 {x} -368Q{x+12} -356 {x+10} -342Q{x+24} -336 {x+22} -314Z',S[0]);cross(x,-366,.7,'#5f574b');[pin(x+a,-314,18) for a in(-28,28)]
P('M-76 -188Q-62 -194 -56 -218Q-34 -222 -24 -248Q-8 -254 0 -272Q8 -254 24 -248Q34 -222 56 -218Q62 -194 76 -188Z',W);L('M-76 -188Q-62 -194 -56 -218Q-34 -222 -24 -248Q-8 -254 0 -272Q8 -254 24 -248Q34 -222 56 -218Q62 -194 76 -188',S[0],9);cross(0,-270,.9,'#5f574b');C(0,-214,12,S[0]);C(0,-214,8,'#41608a');R(-72,-122,144,8,S[2])
for x in(-42,0,42):R(x-15,-176,30,48,S[0]);R(x-9,-169,18,36,'#41608a');P(f'M{x-19} -176Q{x} -194 {x+19} -176Z',S[0])
R(-24,-94,48,94,S[0]);R(-15,-84,30,84,'#7a2a24');P('M-30 -94Q0 -118 30 -94Z',S[0]);[(R(x-11,-84,22,34,S[0]),R(x-7,-80,14,26,'#41608a')) for x in(-48,48)];Z()
R(240,418,420,14,S[2])
# double stairs with panels of blue tiles, balustrades with urns and statues
def pan(x,y,w,h):
    R(x-5,y-5,w+10,h+10,S[2]);R(x,y,w,h,'#eaf3fc');P(f'M{x} {y+h}V{y+h*.6}Q{x+w*.25} {y+h*.3} {x+w*.5} {y+h*.55}T{x+w} {y+h*.5}V{y+h}Z','#7fa5de');C(x+w*.8,y+h*.24,h*.1,'#5d8fe0')
    for a in(.24,.5,.74):P(f'M{x+w*a-h*.1} {y+h*.92}Q{x+w*a-h*.14} {y+h*.5} {x+w*a} {y+h*.42}Q{x+w*a+h*.14} {y+h*.5} {x+w*a+h*.1} {y+h*.92}Z','#1f4fbf');C(x+w*a,y+h*.34,h*.08,'#1f4fbf')
    P(f'M{x} {y}H{x+w}V{y+h}H{x}Z','none','stroke="#1f4fbf" stroke-width="5" stroke-dasharray="9 5"')
def urn(x,y,s):P(f'M{x-8*s} {y}L{x-5*s} {y-12*s}Q{x-13*s} {y-24*s} {x} {y-32*s}Q{x+13*s} {y-24*s} {x+5*s} {y-12*s}L{x+8*s} {y}Z',S[2]);C(x,y-35*s,3.4*s,S[0])
Y=[(432,560,210,150),(560,706,270,190)]
for k,(y0,y1,w,pw) in enumerate(Y):
    P(f'M{450-w+20} {y0}H{450+w-20}L{450+w} {y1}H{450-w}Z',W);h=y1-y0
    for s in(-1,1):
        P(f'M{450+s*(pw/2+10)} {y0+6}L{450+s*(w-24)} {y1-12}V{y1}H{450+s*(w-70)}L{450+s*(pw/2+10)} {y0+44}Z',S[0]);[L(f'M{450+s*(pw/2+12+(w-pw/2-60)*i/8):.0f} {y0+12+(h-20)*i/8:.0f}h{s*22}',S[2],5) for i in range(8)]
        L(f'M{450+s*(pw/2+10)} {y0-4}L{450+s*(w-18)} {y1-24}',S[1],7);[urn(450+s*(pw/2+14+(w-pw/2-34)*t),y0+(h-22)*t-2,.8+k*.2) for t in(0,.5,1)]
    pan(450-pw/2+16,y0+30,pw-32,h-50);R(450-w,y1-6,2*w,14,S[2])
# front terrace: fountain with the tall obelisk, statues, visitors
ground(712,'#e8d9b8','#c2ab80');[L(f'M0 {y}H900','#d2bf98',3) for y in(736,770,816,872)]
G(450,860,1.1);E(0,0,112,24,S[1]);E(0,-8,112,24,S[2]);E(0,-9,96,18,'#7fc9dc');R(-20,-70,40,62,S[0]);R(-20,-70,14,62,S[1]);R(-27,-76,54,9,S[2]);P('M-14 -76L-7 -210L0 -224L7 -210L14 -76Z',S[2]);P('M-14 -76L-7 -210L0 -224V-76Z',S[0]);C(0,-228,6,'#e5a823');[L(f'M{s*18} -54Q{s*52} -60 {s*58} -12','#d5f0f8',5) for s in(-1,1)];[C(s*18,-54,7,S[1]) for s in(-1,1)];Z()
for x in(210,690):G(x,800,1);R(-24,-50,48,50,S[0]);R(-29,-56,58,8,S[2]);P('M-14 -56Q-22 -110 0 -122Q22 -110 14 -56Z','#efe6d6');C(0,-134,11,'#efe6d6');P('M-10 -142Q0 -154 10 -142Q6 -136 -10 -142Z','#cfc2ac');L('M12 -106L30 -126','#efe6d6',7);Z()
bush(60,820,44,'#2f6a3a','#4a8f45','#8fc95a');bush(850,820,44,'#2f6a3a','#4a8f45','#8fc95a')
person(120,870,160,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');person(290,880,160,'#f4b41a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw');person(620,884,160,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(FW,None)],hat='wide');person(780,876,112,'#1b8a4b','#d9362b','#8a5a2c',SKIN[2],skirt=True,arms=[(UP,None)]);pigeon(200,886,1.1);pigeon(710,888,1.1,-1);cat(860,890,.8);daisies(10,90,860,890,8)
