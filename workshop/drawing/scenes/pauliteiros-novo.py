# corrected after the photo: brown embroidered waistcoats, eight dancers
start('blue',186,440)
GR='floor';SK=2
sun(450,100,42);skyfill(0,150,skip=(2,3),seed=3);birds((230,190,1.1),(270,214,.9),(700,190,1.1))
ridge(330,14,'#b5b07a',3);R(0,336,900,110,'#c9b56a');[rt(x,384,rnd(.45,.65),('#5a8a3f','#7fae4a','#b5cf6a')) for x in(300,350,520,580,620)];[C(x,392,16,'#d9b04a') or R(x-16,380,32,14,'#d9b04a') for x in(410,460)]
# village square of granite houses decorated with bedspreads
S=('#b9ac98','#8d806c','#d9cebc')
def gh(x,y,w,h,rf='#c9502f',n=2):R(x,y-h,w,h,S[0]);bricks(x+4,y-h+4,w-8,h-8,int(w*h/420),S[1]);P(f'M{x-10} {y-h+4}L{x+w*.16} {y-h-38}H{x+w*.84}L{x+w+10} {y-h+4}Z',rf);[win(x+w*(i+.5)/n-13,y-h+24,26,34,'#fff') for i in range(n)];round_arch(x+w*.36,y-64,w*.24,64,'#6b3f28')
gh(-30,470,190,190,n=3);gh(160,450,130,150);gh(740,470,190,190,n=3);gh(610,450,130,150)
for x,y,c in((20,340,'#d9281c'),(100,340,'#2c5fb8'),(200,372,'#1b8a4b'),(800,340,'#1b8a4b'),(870,340,'#d9281c'),(664,372,'#f4b41a')):R(x-28,y,56,42,c);[C(x-18+i*12,y+14+(i%2)*12,5,'#fff') for i in range(4)];R(x-32,y-6,64,6,'#6b3f28')
bunting(150,240,450,220,34,14);bunting(450,220,750,240,34,14);ground(462,'#d5cab8','#a5987f');[L(f'M0 {y}H900','#c2b6a0',3) for y in(484,514,556,612,684,776,870)]
# the dancers: white shirts and petticoats, embroidered waistcoats, black hats full of flowers and ribbons, two sticks
def paul(x,y,h,k,a1,a2):
    s=h/165;c=('#7a5232','#6b4528','#855c3a','#74492a')[k%4];person(x,y,h,'#fff','#fff',('#4a3426','#2b2b33','#8a5a2c')[k%3],SKIN[k%3],skirt=True,arms=[(a1,None),(a2,None)],hat='wide',vest=c)
    G(x,y,s);P('M-20 -76H20L34 -30H-34Z','#fffdf6');[L(f'M{-26+i*10.4} -31v6','#e8e0d0',3) for i in range(6)];[P(f'M{-30+i*10} -30q5 8 10 0Z','#fff') for i in range(6)];P('M-20 -78H20L22 -70H-22Z',c);P('M6 -78L20 -46L6 -40Z',('#f4c52c','#d9281c','#f4c52c','#2c7fd0')[k%4]);P('M-12 -78L-22 -50L-10 -46Z',('#d9281c','#f4c52c','#e2418a','#f4c52c')[k%4])
    [L(d,'#f0d9a8',1.8) for d in('M-19 -112q6 8 0 16t0 16','M19 -112q-6 8 0 16t0 16')];[C(a,-108+b,1.9,q) for a in(-15,15) for b,q in((0,'#d9362b'),(10,'#f4d03a'),(20,'#3f9a5a'))];[(C(a,-158+abs(a)*.12,5.6,q),C(a,-158+abs(a)*.12,2,'#f4d03a')) for a,q in((-14,'#d9281c'),(-5,'#fff'),(5,'#e2418a'),(14,'#f4b41a'))];[L(f'M{-18-i*4} -146q-10 24 -4 {44+i*4}',q,4) for i,q in enumerate(('#d9281c','#f4c52c','#1b8a4b'))]
    R(-14,-28,10,20,'#8a6a4a','opacity=".0"');Z()
def stick(x,y,r,l=74):G(x,y,1,1,r);R(-5,-l/2,10,l,'#a5673a','rx="4"');R(-5,-l/2,4,l,'#7a4526','rx="2"');Z()
U1='M-18 -110Q-40 -124 -52 -148';U2='M18 -110Q40 -124 52 -148';F1='M-18 -110Q-46 -108 -62 -118';F2='M18 -110Q46 -108 62 -118'
PS=[(150,650,186),(335,640,182),(565,640,182),(750,650,186),(196,826,216),(366,834,222),(536,834,222),(706,826,216)]
for i,(x,y,h) in enumerate(PS):
    s=h/165;paul(x,y,h,i,U1 if i%2 else F1,U2 if i%2 else F2)
    if i%2:stick(x-54*s,y-164*s,28,66*s);stick(x+54*s,y-164*s,-28,66*s)
    else:stick(x-64*s,y-124*s,-24,66*s);stick(x+64*s,y-124*s,24,66*s)
for x,y in((240,486),(450,470),(660,486)):[L(f'M{x+14*math.cos(a):.0f} {y+14*math.sin(a):.0f}L{x+26*math.cos(a):.0f} {y+26*math.sin(a):.0f}','#f4b41a',4) for a in[i*.785 for i in range(8)]]
# bagpipe, drum and snare players
def mus(x,y,h,k):
    s=h/165;person(x,y,h,'#fff','#5a4a40','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='wide',vest='#4a3a30');G(x,y,s)
    if k==0:P('M-34 -84Q-42 -118 0 -116Q34 -112 30 -86Q8 -64 -34 -84Z','#8a1f2c');[L(f'M{-30+i*7} -108v26','#f4c52c',2) for i in range(8)];L('M-18 -112L-46 -176','#5a3420',8);L('M-46 -176l-8 -16','#5a3420',11);L('M20 -90L34 -44','#5a3420',7);L('M4 -114L4 -128','#5a3420',5)
    else:E(0,-74,38,34,'#c9862c');E(0,-74,30,27,'#fff6df');E(0,-74,38,34,'none','stroke="#8a1f2c" stroke-width="5"');L('M34 -106L12 -84','#5a3420',6);C(10,-82,8,'#d9281c')
    Z()
mus(58,888,186,0);mus(844,888,186,1);pigeon(280,892,1);pigeon(620,894,1,-1)
