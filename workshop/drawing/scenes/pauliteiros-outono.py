# from the photo: the dancers seen from behind and in front, sticks raised and crossed, on the square before the Museu da Terra de Miranda: stone building with columns and iron railing upstairs, white wall with coat of arms and green door; onlookers in coats, piper and drums at the right
skyf('fall',355,140);GR='floor';SK=1
FALL=False
fc(150,40,.46);fc(470,34,.5);fc(806,30,.42);birds((300,34,1.1),(336,54,.9),(620,30,1.1),(664,46,.9))
woods(96,26,16,28,16,560,900);ft(40,170,1.15,'orange');ft(690,170,1.05,'gold')
S=('#cdaa78','#a07c4e','#e6cd9f')
def ash(x,y,w,h,seed,row=26,cs=('#cdaa78','#c09a66','#d9b988','#b78f5c','#d2b07e')):
    """wall of big cut stones; x left, y top"""
    r=random.Random(seed);k=len(o);A(f'<clipPath id="a{k}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#a{k})">');R(x,y,w,h,'#9c7a4e');b=y;j=0
    while b<y+h:
        a=x-r.uniform(0,40)
        while a<x+w:l=r.uniform(38,74);R(a,b,l-2,row-2,r.choice(cs));a+=l
        b+=row;j+=1
    Z()
def roof(x0,x1,y,h):
    P(f'M{x0-10} {y}L{x0+14} {y-h}H{x1-14}L{x1+10} {y}Z','#c9563a');[L(f'M{x0+4+i*15} {y-1}L{x0+20+i*15*(x1-x0-28)/(x1-x0):.0f} {y-h+2}','#9c3d28',2.200) for i in range(int((x1-x0)/15))];[C(x0-4+i*15,y+1,6,'#d9704a') for i in range(int((x1-x0)/15)+1)]
R(566,14,34,60,'#cdaa78');R(566,14,11,60,'#a07c4e');R(560,8,46,9,'#e6cd9f');R(572,-2,22,11,'#c9563a');[R(x,30+j*16,12,7,'#b78f5c') for j,x in enumerate((582,578,584))]
# white house at the left
R(0,110,92,420,'#f3efe6');P('M0 84L84 100L98 116H0Z','#c9563a');[C(6+i*14,113,6,'#d9704a') for i in range(7)];R(0,120,92,5,'#c9c0b0');[(R(x-4,y-4,38,58,S[0]),R(x,y,30,50,'#41608a'),R(x+14,y,2.500,50,'#fff'),R(x,y+22,30,2.500,'#fff')) for x,y in((14,160),(14,300))];R(0,420,92,110,'#e0d8c8');R(20,396,44,134,S[0]);R(26,402,32,128,'#6b3f28')
# stone house with the loggia
roof(94,640,104,46);ash(94,104,546,430,3)
R(94,120,546,176,'#7d5f3c');ash(104,130,526,166,5,24,('#a98658','#9c7a4e','#b59262'));R(94,120,546,14,'#8d6c44')
for x in(190,430):R(x-32,166,64,130,'#8d6c44');R(x-27,171,54,125,'#f3f1ea');[R(a,b,20,32,'#8fa9bd') for a in(x-23,x+3) for b in(178,216)];R(x-1,171,2,125,'#c9c4b8');[R(a,256,20,34,'#e0dccf') for a in(x-23,x+3)]
for x in(312,548):L(f'M{x} 134v14','#2b2f33',3);P(f'M{x-9} 152L{x-13} 180Q{x} 192 {x+13} 180L{x+9} 152Z','#3a4148');P(f'M{x-6} 156L{x-9} 178H{x+9}L{x+6} 156Z','#ffe39a');P(f'M{x-13} 152L{x} 142L{x+13} 152Z','#2b2f33')
for x in(108,248,372,492,626):R(x-13,244,26,54,S[0]);R(x-13,244,9,54,S[1]);R(x-16,240,32,7,S[2]);R(x-7,128,14,112,S[2]);R(x-7,128,5,112,S[1]);R(x-12,122,24,9,S[2]);R(x-10,232,20,8,S[0])
[L(f'M{a} 252H{b}M{a} 292H{b}','#2f4f45',3.500) for a,b in((122,234),(262,358),(386,478),(506,612))];[L(f'M{x} 252V292','#2f4f45',2) for a,b in((122,234),(262,358),(386,478),(506,612)) for x in range(a+6,b,11)]
[pot(x,252,.46,cs,'#a5673a') for x,cs in((150,('#d9822b','#f0c14b')),(288,('#c9452f','#e8764a')),(560,('#f0c14b','#fff2c0')))]
R(86,296,562,14,S[2]);R(86,310,562,6,S[1]);[P(f'M{x-9} 316h18v10q-2 12 -9 12q-7 0 -9 -12Z',S[1]) for x in range(120,640,58)]
P('M300 534V430Q302 366 360 360Q418 366 420 430V534Z',S[2]);[L(f'M{360+48*math.cos(a):.0f} {426+48*math.sin(a):.0f}L{360+64*math.cos(a):.0f} {426+66*math.sin(a):.0f}','#a07c4e',2.200) for a in[math.pi+i*math.pi/8 for i in range(9)]];P('M314 534V432Q316 380 360 376Q404 380 406 432V534Z','#3a2c24');P('M360 376Q404 380 406 432V534H360Z','#4a372b');[L(f'M{x} 390V534','#5f4635',2.500) for x in(330,345,376,391)]
for x in(500,):R(x-30,376,60,72,S[2]);R(x-23,383,46,58,'#41608a');R(x-1.500,383,3,58,'#fff');R(x-23,410,46,3,'#fff');[L(f'M{x-18+i*9} 383V441','#2b2f33',1.800) for i in range(5)]
round_arch(560,398,46,136,'#5a3a28');round_arch(150,398,46,136,'#5a3a28')
# white wall with the coat of arms, the panel, the green door and the real inscription
R(640,84,260,450,'#f6f2ea');R(640,84,16,450,'#000','opacity=".08"');roof(652,912,92,40);R(640,488,260,46,'#d2b48a');[L(f'M{x} 488V534','#a5895f',2) for x in range(676,900,44)]
P('M706 186V134H782V186Z',S[0]);P('M712 128Q710 108 722 104L728 114L744 100L760 114L766 104Q778 108 776 128Z',S[2]);P('M716 134H772V160Q770 180 744 188Q718 180 716 160Z',S[2]);P('M726 142H762V160Q760 172 744 178Q728 172 726 160Z',S[1]);[C(a,b,3,S[2]) for a,b in((744,150),(736,158),(752,158),(744,158),(744,166))];R(698,190,92,72,S[1]);R(704,196,80,60,S[2]);R(692,262,104,10,S[0])
R(694,306,100,228,S[0]);R(690,300,108,14,S[2]);R(706,322,76,212,'#1f4f45');[R(a,b,28,h,'#2f6a5c') for a in(712,748) for b,h in((330,54),(392,54),(454,70))];R(743,322,2,212,'#12332c');C(752,440,3.500,'#e0b04a')
for t,y,z in(('MUSEU',352,21),('DA',372,14),('TERRA DE MIRANDA',391,8.600)):A(f'<text x="848" y="{y}" font-family="Georgia,serif" font-weight="bold" font-size="{z}" text-anchor="middle" fill="#4a4038" textLength="{dict(MUSEU=68,DA=20).get(t,94)}">{t}</text>')
R(816,410,64,5,'#8d8478');lamp(886,534,.0001)
# paved square
ground(530,'#d9cbb4','#a8967c');y=530;q=16
while y<900:L(f'M0 {y}H900','#94826a',2,'opacity=".7"');[L(f'M{x} {y}l{(x-450)*q/620:.0f} {q:.0f}','#94826a',2,'opacity=".6"') for x in range(int(rnd(-40,0)),900,int(60+q*1.500))];y+=q;q*=1.3
litter(0,900,540,896,80,1.500)
# onlookers in coats and scarves
for k,(x,y,h,c,l,hr,kw) in enumerate(((26,566,142,'#6b4a3a','#2b2b33','#7a3f2a',dict(neck='#8a4a8f',arms=[(HOLD,None),(HOLDR,None)])),(120,562,146,'#c9452f','#3a3f4a','#4a3426',dict(neck='#fff6e2',hat='cap',arms=[(HIP,None),(UPR,None)])),(164,570,136,'#8d9a9f','#3a332c','#b9b4ad',dict(neck='#2f6a8f',arms=[(HOLD,None),(HOLDR,None)],beard='#d8d4cc')),(208,564,140,'#d9b98a','#4a3a4a','#8a3f2a',dict(neck='#c9452f',arms=[(HOLD,None),(HOLDR,None)],skirt=True)),(250,574,104,'#7f6f5a','#2f3a4a','#5a3a24',dict(neck='#e0a83a',arms=[(UP,None),(HOLDR,None)],hat='wool',hatc='#3f7a52')),(440,560,138,'#3f5f7a','#3a3f4a','#c98a4a',dict(neck='#e0a83a',arms=[(UP,None),(HOLDR,None)],hat='wool',hatc='#c9452f')),(484,564,134,'#8a4a8f','#4a3a34','#2b2320',dict(neck='#fff6e2',skirt=True,arms=[(HOLD,None),(HOLDR,None)])),(526,570,100,'#e0a83a','#4a5a7a','#8a5a2c',dict(neck='#c9452f',arms=[(UP,None),(UPR,None)],hat='wool',hatc='#2f6a8f')))):person(x,y,h,c,l,hr,SKIN[k%3],**kw)
# the musicians: bagpipe, snare drum, big drum
V=('#8a5228','#3a2116','#d08a3f')
def hat(k=0,back=False):
    """black hat with a patterned band, flowers and ribbons"""
    rc=('#c9302f','#1f8a5a','#e8b23a','#2c5fb8')
    if back:
        for i,(a,c) in enumerate(((3,rc[k%4]),(8,'#f3ead8'),(13,rc[(k+1)%4]))):P(f'M{a-2.600} -143Q{a-1} -124 {a+i*2} {-106+i*5}L{a+5+i*2} {-108+i*5}Q{a+3} -124 {a+2.600} -143Z',c);i==1 and [C(a+1+j*.9,-134+j*8,1.500,'#c9302f') for j in range(4)]
    E(0,-145,25,7.500,'#17171c');P('M-15 -146Q-17 -167 0 -168Q17 -167 15 -146Z','#24242b');P('M-15 -146Q-17 -167 -3 -168Q-8 -158 -7 -146Z','#000','opacity=".35"');R(-15.500,-153,31,6.500,'#f3ead8');[P(f'M{-14+i*6} -147l3 -5l3 5Z','#c9302f') for i in range(5)]
    for i,(a,b) in enumerate(((-13,-158),(-6,-163),(3,-165),(11,-160))):C(a,b,4.200,('#e2418a','#f4d03a','#fff','#d9362b')[(i+k)%4]);C(a,b,1.500,'#f4b41a' if (i+k)%4!=1 else '#d9762f')
    [L(f'M{a} {b}l{c} -5','#3f8a45',2) for a,b,c in((-10,-162,-4),(7,-164,3),(-1,-166,1))]
def mus(x,y,h,k):
    person(x,y,h,'#fffdf6','#3a332c',('#b9b4ad','#4a3426','#2b2320')[k],SKIN[k],vest=V[0],arms=None if k else [(HOLD,'#fffdf6'),('M18 -110Q30 -92 16 -74','#fffdf6')],beard='#d8d4cc' if k==0 else None);G(x,y,h/150);G(0,-4);hat(k);Z()
    if k==0:P('M-34 -84Q-42 -114 -4 -112Q30 -108 26 -84Q6 -62 -34 -84Z','#a5302f');[L(f'M{-28+i*8} -106v26','#f4c52c',1.800) for i in range(7)];L('M-20 -108L-40 -168','#4a2c1c',6);L('M-40 -168l-6 -16','#6b3f26',9);L('M-42 -174l-3 -6','#e8d2ac',9);L('M16 -78L24 -44','#4a2c1c',5);L('M2 -112L2 -127','#4a2c1c',4);C(-14,-88,5.500,SKIN[0]);C(18,-70,5.500,SKIN[0])
    if k==1:R(-22,-88,44,24,'#d9b98a');[L(f'M{-20+i*8} -87l5 22','#a5302f',2) for i in range(6)];E(0,-88,22,6,'#fff6e2');R(-23,-68,46,5,'#a5302f','rx="2"');[L(d,'#fffdf6',9) for d in('M-18 -110Q-34 -104 -24 -96','M18 -110Q34 -104 24 -96')];[C(a,-95,5,SKIN[1]) for a in(-22,22)];L('M-22 -96L-4 -90M22 -96L4 -91','#e8c98a',3)
    if k==2:C(0,-72,31,'#a5302f');C(0,-72,26,'#fff1d6');C(0,-72,31,'none','stroke="#e0b04a" stroke-width="3"');[L(f'M{26*math.cos(a):.0f} {-72+26*math.sin(a):.0f}L{31*math.cos(a+.25):.0f} {-72+31*math.sin(a+.25):.0f}','#fff1d6',2) for a in[i*.52 for i in range(12)]];L('M18 -110Q38 -104 32 -88','#fffdf6',9);C(32,-86,5.500,SKIN[2]);L('M32 -86L10 -76','#6b3f26',4);C(9,-76,6,'#e8d2ac')
    Z()
mus(630,574,156,0);mus(704,570,152,1);mus(776,574,156,2)
# the dancers
CL=(('#1f2c5a','#e0a03a','#c9302f'),('#1f6a4a','#e8b23a','#d9452b'),('#c9302f','#f0c14b','#fff'),('#f0c14b','#c9302f','#1f6a4a'),('#5a2a6a','#f0c14b','#e2618a'))
def dancer(x,y,h,k,back,a1,a2,s1,s2,f=1,step=0):
    """a1,a2: elbow and hand of the left and right arm; s1,s2: angle of the sticks"""
    sk=SKIN[k%3];G(x,y,h/150,f);E(0,0,34,6,'#000','opacity=".22"')
    def leg(a,lift):
        G(a,-lift,1,1,-14 if lift else 0);P('M-6 -46H6L5 -12H-5Z','#f0e6d0');[L(f'M-6 {-42+i*6}l3 3l3 -3l3 3l3 -3','#6b4a34',1.800) for i in range(5)];P('M-7 -17H7V-6Q18 -5 18 0H-7Z','#8a4a26');P('M-7 -17H-2V0H-7Z','#5f3018');R(-7,-2,25,3,'#3a2014');[L(f'M2 {-14+i*4}h5','#e8d2ac',1.300) for i in range(3)];Z()
    leg(-13,0 if step%2 else 9);leg(12,9 if step%2 else 0)
    P('M-17 -80Q-32 -56 -37 -33Q-26 -27 -18 -31Q-8 -26 0 -30Q9 -26 18 -31Q27 -27 37 -33Q32 -56 17 -80Z','#fffdf6');P('M-17 -80Q-32 -56 -37 -33Q-30 -29 -24 -30Q-18 -56 -9 -80Z','#cfc8c0','opacity=".6"');L('M-32 -47Q-16 -41 0 -45T33 -47','#d9d2c6',2);[L(f'M{a} -78Q{a*1.500} -58 {a*1.900} -36','#d9d2c6',1.500) for a in(-8,1,9)];[C(-34+i*5.700,-32+(i%2)*2,2.400,'#fff','stroke="#d9d2c6" stroke-width=".8"') for i in range(13)]
    for q,(a,b,c_) in enumerate(((7,24,CL[k%5]),(-24,-9,CL[(k+2)%5]))):
        d=f'M{a if q==0 else b} -80L{b-4 if q==0 else a+3} -79Q{b+4 if q==0 else a-6} -58 {b+2 if q==0 else a-3} -41Q{(a+b)/2} -36 {a+2 if q==0 else b-1} -43Z';P(d,c_[0]);L(d,c_[1],1.500)
        for j in range(4):u=(a+b)/2+(1.500 if j%2 else -2)+(j*.6 if q==0 else -j*.6);C(u,-73+j*8.500,3.300,c_[1]);C(u,-73+j*8.500,1.500,c_[2]);C(u+4,-69+j*8.500,1.300,c_[2])
    # shirt and waistcoat
    P('M-21 -76Q-26 -112 -12 -120H12Q26 -112 21 -76Z','#fffdf6')
    if back:
        P('M-20 -73Q-24 -108 -11 -119Q0 -114 11 -119Q24 -108 20 -73Q10 -69 0 -72Q-10 -69 -20 -73Z',V[0]);P('M-9 -78Q-13 -100 -8 -113Q0 -110 8 -113Q13 -100 9 -78Q0 -74 -9 -78Z',V[1]);L('M-9 -78Q-13 -100 -8 -113Q0 -110 8 -113Q13 -100 9 -78Q0 -74 -9 -78Z',V[2],1.300)
        L('M0 -80V-108M0 -84q-6 -1 -6 -7M0 -84q6 -1 6 -7M0 -94q-6 -1 -6 -7M0 -94q6 -1 6 -7M0 -103q-4 -1 -4 -5M0 -103q4 -1 4 -5',V[2],1.700);[L(f'M{s*16} -78q{s*3} -7 {-s*.5} -13q{s*4} -6 0 -13q{s*2} -4 -{2 if s>0 else -2} -8',V[1],1.900) for s in(-1,1)]
    else:
        for s in(-1,1):P(f'M{s*20} -73Q{s*24} -108 {s*11} -119L{s*6} -98L{s*5} -72Q{s*12} -69 {s*20} -73Z',V[0]);L(f'M{s*9} -76V-98L{s*13} -112',V[1],3);L(f'M{s*16} -78q{s*3} -7 {-s*.5} -13q{s*4} -6 0 -13',V[1],1.900);[C(s*8.800,-80-i*7,1.200,V[2]) for i in range(4)]
        P('M-5 -119L0 -110L5 -119Z',sk)
    R(-16,-80,32,5,CL[(k+3)%5][0]);[C(-13+i*5.200,-77.500,1.300,CL[(k+3)%5][1]) for i in range(6)]
    # head
    R(-5,-127,10,10,sk)
    if back:C(0,-137,14,sk);P('M-14 -138Q-15 -122 -8 -121Q0 -118 8 -121Q15 -122 14 -138Z',('#3a2820','#2b2320','#7a4a2c')[k%3])
    else:C(0,-136,14,sk);P('M-14 -138Q-15 -130 -12 -127L-11 -142H11L12 -127Q15 -130 14 -138Z',('#3a2820','#2b2320','#7a4a2c')[k%3]);C(-5,-135,1.800,'#2b2320');C(5,-135,1.800,'#2b2320');L('M-5 -129.500Q0 -124 5 -129.500','#9c4a3a',1.900);k%3==1 and P('M-12 -133Q-11 -121 0 -120Q11 -121 12 -133Q6 -126 0 -127T-12 -133Z','#4a3426','opacity=".55"')
    G(0,0 if back else -4);hat(k,back);Z()
    # arms with rolled sleeves, a stick in each hand
    for s,(ex,ey,hx,hy),r_ in((-1,a1,s1),(1,a2,s2)):
        G(hx,hy,1,1,r_);R(-3.300,-44,6.600,58,'#dfb980','rx="3"');R(-3.300,-44,2.400,58,'#b58a52','rx="1.200"');E(0,-43,3.200,1.800,'#f3dcb0');Z()
        L(f'M{ex} {ey}L{hx} {hy}',sk,7.500);L(f'M{s*17} -110L{ex} {ey}','#fffdf6',12);L(f'M{s*17} -104L{ex} {ey+5}','#d9d2c6',2);C(ex,ey,6.500,'#fffdf6');C(hx,hy,5.800,sk)
    Z()
# back row, faces to us
dancer(196,726,212,1,False,(-30,-122,-24,-152),(33,-120,34,-150),-24,30,step=0)
dancer(408,730,212,0,False,(-32,-120,-34,-152),(32,-122,28,-154),-34,26,step=1)
dancer(620,730,212,4,False,(-32,-122,-28,-154),(32,-120,34,-152),-26,34,step=0)
dancer(834,726,212,3,False,(-33,-120,-34,-150),(30,-122,22,-152),-30,22,step=1)
# front row, seen from behind
dancer(88,888,258,0,True,(-31,-120,-34,-150),(32,-122,30,-154),-36,32,step=1)
dancer(300,892,262,1,True,(-32,-122,-30,-154),(32,-122,30,-154),-32,32,step=0)
dancer(514,892,262,4,True,(-32,-122,-30,-154),(32,-122,30,-154),-32,32,step=1)
dancer(728,888,258,2,True,(-32,-122,-30,-154),(31,-120,34,-150),-32,36,step=0)
# round the edges: dog in the cold, pigeons, chestnuts in a basket
basket(850,890,1,'chestnuts');pigeon(194,884,.9);pigeon(408,888,.9,-1,'#e8ecf0')
