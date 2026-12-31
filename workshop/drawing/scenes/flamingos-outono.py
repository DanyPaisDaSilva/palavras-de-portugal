# from the photo: a flock of flamingos wading in the salt pans, seen from the side, nearly white bodies, coral and black wing patches, long S necks, pink bent bills with black tip, long thin pink legs; blue shallow water, mud banks with green and straw-coloured grass behind. Autumn: big flocks, reddish glasswort, low light, stilts, herons, bird watchers in coats
skyf('fall',451,140);GR='lake';SK=1;FALL=False
pc(120,58,.72,'#fffaf0','#e9c6b0');pc(300,40,.44,'#fffaf0','#e9c6b0');pc(770,38,.5,'#fffaf0','#e9c6b0');birds((862,28,1.3),(842,62,1),(884,70,.9));birds((236,96,1),(268,110,.8))
PK,PS,CO,BK='#fbeeea','#ecc9c4','#e8604a','#2a2328'
def fly(x,y,s,f=1,up=True):
    """flamingo in the air: neck and legs stretched, coral wings with black edge"""
    G(x,y,s,f,-4);L('M-20 2Q-60 8 -96 4','#f08a92',4);L('M22 -2Q54 -12 86 -6',PK,6);C(88,-6,6,PK);P('M92 -10L104 -2L94 0Z','#f08a92');P('M100 -5L104 -2L99 0Z',BK);P('M-26 2Q-4 -14 26 -4Q10 14 -26 2Z',PK)
    if up:P('M-10 -4Q-26 -46 -10 -72Q20 -44 18 -6Z',CO);P('M-17 -40Q-22 -58 -10 -72Q8 -54 14 -34L4 -40L0 -30L-6 -40L-12 -28Z',BK);P('M-6 -6Q0 -30 14 -34Q20 -20 18 -6Z',PK)
    else:P('M-12 0Q-24 38 -4 62Q18 36 18 2Z',CO);P('M-17 32Q-18 50 -4 62Q8 48 14 28L4 34L-2 24L-8 34Z',BK)
    Z()
for x,y,s,u in((452,44,.62,1),(536,72,.6,0),(610,38,.6,1),(690,78,.56,0),(402,92,.5,0),(566,112,.44,1),(806,86,.5,0)):fly(x,y,s,1,u)
# far shore: dark trees, tall dry reeds, green bushes
r=random.Random(7)
P('M0 150Q220 128 460 142T900 132V330H0Z','#7d7a42')
for _ in range(150):x=r.uniform(0,900);y=r.uniform(138,176);bush(x,y,r.uniform(8,15),*r.choice((('#4a6a3f','#5f8048','#8aa55a'),('#5a6a35','#768540','#a5ad5a'),('#8f6a35','#b58c45','#d9b565'),('#a5562f','#c9753a','#e5a05a'))))
P('M0 214Q240 178 470 214T900 206V300H0Z','#c9a55a')
for _ in range(330):x=r.uniform(-5,905);y=r.uniform(218,256);h=r.uniform(26,62)*(1.25 if x<360 else .75);L(f'M{x:.0f} {y:.0f}q{r.uniform(-3,3):.0f} {-h*.6:.0f} {r.uniform(-9,9):.0f} {-h:.0f}',r.choice(('#e0bd72','#c9a04f','#f0d694','#a57f3a','#d9b060')),2.6)
for x in range(6,360,26):y=196+r.uniform(-14,10);L(f'M{x} {y+44}V{y}','#a57f3a',2.2);E(x,y-6,3.4,11,'#e8d2a5')
for _ in range(60):x=r.uniform(380,900);bush(x,r.uniform(222,244),r.uniform(8,14),*r.choice((('#3f5f3a','#557a45','#7f9f55'),('#4f6a35','#6a8540','#9aad58'),('#8f3f2f','#b5503a','#dd7f55'))))
# little hide of planks with bird watchers on the bank, far white houses would be too much
P('M0 262Q300 250 900 258V290H0Z','#6b5a3c')
i='w1';A(f'<defs>{grad(i,(0,"#7fa9c4"),(1,"#4f86ab"))}</defs>');P('M0 270Q300 262 900 268V334H0Z',f'url(#{i})');ripples(276,316,18,'#d9ecf4')
# avocets, ducks and small waders far away
def smallw(x,y,s,f=1,c='#fff',w='#2f2a30',leg='#d9808a'):G(x,y,s,f);L('M-3 -14V2M5 -14V2',leg,2);P('M-24 -20Q-6 -34 14 -28L20 -20Q8 -10 -10 -12Z',c);P('M-28 -20Q-8 -32 8 -24Q-6 -14 -28 -20Z',w);L('M15 -24Q22 -32 20 -40',c,6);C(21,-42,5.5,c);L('M25 -42L42 -39',BK,2);C(22,-43,1.3,'#111');Z()
for x,y,f in((60,304,1),(130,312,-1),(640,306,1),(700,312,1),(856,302,-1)):smallw(x,y,.78,f)
for x,y,f in((240,304,1),(300,312,-1),(470,306,1),(560,310,-1),(782,308,1)):duck(x,y,.62,f)
# the low bank of the salt pan with green and red plants
R(0,322,900,96,'#6f5a38');P('M0 330Q220 318 460 328T900 322V400Q620 414 420 402T0 408Z','#6f5a38');P('M0 330Q220 318 460 328T900 322V346Q620 362 420 350T0 356Z','#7f8a42')
for _ in range(420):x=r.uniform(-5,905);y=r.uniform(334,404);h=r.uniform(12,30);L(f'M{x:.0f} {y:.0f}q{r.uniform(-3,3):.0f} {-h*.6:.0f} {r.uniform(-8,8):.0f} {-h:.0f}',r.choice(('#7f9a45','#5f7f3a','#a5b055','#c9452f','#b53f35','#dd6f45','#d9b565','#4f6f3a')),2.8)
# shallow blue water in front
i='w2';A(f'<defs>{grad(i,(0,"#5f97ba"),(.5,"#3f7ba5"),(1,"#2f5f8a"))}</defs>');P('M0 402Q220 410 440 402T900 400V900H0Z',f'url(#{i})')
for _ in range(120):
    y=414+470*r.random();q=.5+(y-400)/430;x=r.uniform(-20,880);w=r.uniform(26,56)*q;L(f'M{x:.0f} {y:.0f}q{w/4:.0f} {-5*q:.1f} {w/2:.0f} 0t{w/2:.0f} 0',r.choice(('#a5cbe0','#e9d9c4','#cfe4ee','#7fb0cc')),1.6+1.5*q,f'opacity="{r.uniform(.4,.85):.2f}"')
def flam(x,y,s,f=1,neck='up',step=0,ref=True,leg='#e0757f',tint=PK):
    """standing flamingo; x,y: the feet at the bottom of the water line"""
    k=len(o)
    if ref:G(x,y,s,f);P('M-8 0q6 30 -4 60h10q8 -30 4 -60ZM16 0q8 26 0 56h9q8 -28 1 -56Z','#e89aa0','opacity=".45"');[L(f'M{a} {b}q{c} -5 {2*c} 0t{2*c} 0','#f3dcd8',4,'opacity=".55"') for a,b,c in((-34,74,14),(-20,86,12),(-40,98,16))];E(4,0,26,5,'#cfe4ee','opacity=".75"');Z()
    G(x,y,s,f)
    a,b=(-6,20) if not step else (-22,24)
    L(f'M-2 -112L{a+4} -62L{a} -2',leg,5);L(f'M12 -112L{b-6} -60L{b} -2','#d0606c',5);C(a+4,-62,4.6,'#c94f5c');C(b-6,-60,4.6,'#b84552')
    # body: egg, pointed tail, coral and black under the wing
    P('M-66 -112Q-52 -122 -40 -146Q-22 -172 16 -172Q46 -170 52 -150Q50 -118 16 -106Q-14 -98 -38 -106Z',tint);P('M-66 -112Q-48 -116 -30 -112Q0 -106 22 -110Q8 -100 -14 -101Q-30 -101 -40 -105Z',PS)
    P('M-70 -106Q-58 -120 -44 -124Q-28 -122 -14 -114Q-32 -106 -44 -106Z',CO);P('M-72 -102Q-54 -112 -40 -111L-28 -108Q-44 -102 -56 -100Z',BK);P('M-42 -122Q-30 -150 4 -156Q-8 -128 -30 -118Z','#fff','opacity=".85"');L('M-30 -118Q-10 -122 4 -140M-20 -114Q4 -116 20 -132',PS,2.6)
    if neck=='up':
        L('M40 -150Q66 -166 58 -204Q46 -246 60 -276',tint,13);L('M47 -152Q72 -168 64 -204Q53 -246 66 -274',PS,3.4);hx,hy,hr=64,-282,0
    elif neck=='s':
        L('M40 -150Q74 -160 66 -192Q54 -216 38 -230Q30 -252 52 -262',tint,13);L('M47 -151Q80 -162 72 -192Q60 -216 45 -231',PS,3.4);hx,hy,hr=56,-262,6
    elif neck=='down':
        L('M40 -146Q76 -156 84 -116Q88 -70 96 -34',tint,12);hx,hy,hr=98,-28,74
    elif neck=='sleep':
        L('M42 -146Q62 -178 34 -184Q6 -182 -4 -164',tint,13);L('M44 -138Q70 -176 38 -191',PS,3);Z();return
    G(hx,hy,1,1,hr);E(2,0,12.5,10.5,tint);P('M10 -7Q24 -8 29 2Q32 12 27 17Q23 9 17 7Q12 7 8 6Z','#f58f98');P('M27 1Q32 5 31 12Q30 17 26 18Q25 11 21 7Z',BK);C(5,-3,2.6,'#f7d24a');C(5,-3,1.4,BK);Z();Z()
# ---- the flock, back row first
for a in((150,560,.94,1,'up'),(338,552,.92,1,'up'),(610,556,.94,1,'up'),(766,548,.9,1,'up'),(462,566,.86,-1,'s')):flam(*a)
for a in((62,640,1.02,1,'s',1),(262,650,1.08,1,'up',1),(520,640,1.06,1,'up'),(702,650,1.1,1,'up',1),(850,640,1.0,-1,'up')):flam(*a)
for a in((400,742,1.02,1,'sleep'),(196,748,1.0,1,'down'),(600,752,1.02,-1,'down',1)):flam(*a)
# young grey one, stilts and a grey heron in front
flam(800,752,.86,-1,'s',0,True,'#8d8590','#d9d3cf')
def stilt(x,y,s,f=1):G(x,y,s,f);E(4,0,20,4,'#cfe4ee','opacity=".75"');L('M-2 -52V0M8 -52L12 -26L8 0','#e0757f',3.4);P('M-30 -62Q-8 -82 16 -72L24 -62Q12 -46 -12 -50Z','#fff');P('M-40 -60Q-12 -80 8 -68Q-8 -52 -40 -60Z','#24222c');L('M18 -66Q28 -76 26 -88','#fff',8);C(28,-92,8,'#fff');P('M20 -94Q24 -102 34 -98L30 -92Z','#24222c');L('M35 -92L62 -88',BK,2.8);C(31,-93,1.8,'#c9302f');Z()
stilt(330,846,1.12);stilt(256,872,1,-1);stilt(520,872,1.1,-1);stilt(660,850,1.0)
# near bank with red glasswort; two bird watchers and their telescope
P('M0 800Q60 786 120 812Q180 846 200 900H0Z','#6b5236');P('M900 806Q836 800 790 834Q756 862 744 900H900Z','#6b5236')
for x0,x1,f in((0,190,lambda x:800+max(0,x-60)*.62),(750,900,lambda x:806+max(0,860-x)*.8)):
    for _ in range(120 if x0==0 else 100):
        x=r.uniform(x0,x1);y=f(x)+r.uniform(8,96);h=r.uniform(14,28)
        if y<905:L(f'M{x:.0f} {y:.0f}q-3 {-h*.6:.0f} -8 {-h:.0f}M{x:.0f} {y:.0f}v{-h*1.15:.0f}M{x:.0f} {y:.0f}q3 {-h*.6:.0f} 9 {-h*.95:.0f}',r.choice(('#c9452f','#b5352f','#e0704a','#8f9a4a','#e8b060','#a53a4a')),3.6)
G(70,812,1.15);L('M-4 -44V6M8 -44V6','#8a6a4a',3.6);P('M-40 -40Q-16 -80 22 -70L30 -58Q14 -34 -12 -36Z','#8f9fb5');P('M-42 -38Q-20 -66 6 -58Q-6 -42 -42 -38Z','#5f6f88');L('M24 -64Q42 -82 26 -102Q22 -116 36 -122','#e6e8ee',8);C(37,-123,7,'#f3f3f6');P('M42 -128L74 -120L42 -118Z','#e8a53a');P('M34 -129L12 -126L32 -122Z','#2f3348');C(39,-125,1.7,'#111');Z()
