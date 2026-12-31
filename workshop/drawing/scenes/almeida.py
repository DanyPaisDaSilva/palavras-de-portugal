start('blue',192,240)
GR='grass';SK=2
sun(780,90,40);pc(130,70,.7);pc(360,110,.55);pc(560,60,.6);birds((250,140,1.1),(290,162,.9),(640,140,1))
ridge(220,8,'#9fb5b0',3);ridge(238,8,'#8fa57a',5);R(0,250,900,650,'#a5b565')
# patchwork of fields seen from the air
random.seed(3)
for d,c in(('M0 250H240L200 330L0 350Z','#c9c06a'),('M240 250H470L440 300L200 330Z','#8fae55'),('M470 250H700L720 310L440 300Z','#d9c57a'),('M700 250H900V340L720 310Z','#9ab55a'),('M0 350L120 340L90 470L0 480Z','#8fa84f'),('M900 340L800 330L830 460L900 470Z','#c9b565'),('M0 480L70 480L110 640L0 660Z','#d5c270'),('M900 470L840 480L800 640L900 660Z','#8fae55'),('M0 660L120 650L220 780L160 900H0Z','#93b052'),('M900 660L790 650L690 790L760 900H900Z','#c5b965'),('M160 900L230 790L450 830L680 800L760 900Z','#a9bb5c')):P(d,c);P(d,'none','stroke="#7f9444" stroke-width="3"')
[[C(x+i*17,y+(i%2)*4,6,'#5f8a3f') for i in range(6)] for x,y in((30,290),(280,282),(760,290),(20,560),(850,560))]
# the star: 6 big points, 6 small outworks, green ditch, then the walls with the grassy top (from aerial photos)
CX,CY=450,545
def star(r1,r2,n,rot,k=.62):
    p=[]
    for i in range(n):
        a=rot+i*2*math.pi/n;w=math.pi/n
        for da,r in((-w*.98,r2),(-w*.52,r2*1.02),(-w*.46,r1*.86),(0,r1),(w*.46,r1*.86),(w*.52,r2*1.02)):p.append((CX+r*math.cos(a+da),CY+r*math.sin(a+da)*k))
    return p
pp=lambda p:'M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in p)+'Z'
R0=-math.pi/2+.26
P(pp(star(402,330,6,R0)),'#7f9f45');P(pp(star(402,330,6,R0)),'none','stroke="#d9c79a" stroke-width="9"');P(pp(star(378,306,6,R0)),'#6a8a3c')
for i in range(6):
    a=R0+(i+.5)*2*math.pi/6;x,y=CX+318*math.cos(a),CY+318*math.sin(a)*.62;ux,uy=math.cos(a),math.sin(a)*.62;vx,vy=-math.sin(a),math.cos(a)*.62
    d=lambda s:pp([(x+ux*62*s,y+uy*62*s),(x+vx*58*s-ux*22*s,y+vy*58*s-uy*22*s),(x-ux*4*s-ux*22*s,y-uy*4*s-uy*22*s),(x-vx*58*s-ux*22*s,y-vy*58*s-uy*22*s)]);A(f'<g transform="translate(0 14)">');P(d(1),'#8f7c5c');Z();P(d(1),'#cbb48c');P(d(.74),'#a5bf5f')
S1=star(318,226,6,R0)
A('<g transform="translate(0 26)">');P(pp(S1),'#8a7555');Z()
[P(f'M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}V{d+26:.0f}L{a:.0f} {b+26:.0f}Z',('#b59e78' if c<a else '#a08a66')) for (a,b),(c,d) in zip(S1,S1[1:]+S1[:1]) if b>CY-60 or d>CY-60]
P(pp(S1),'#d8c49c');P(pp(star(296,210,6,R0)),'#a9c463');P(pp(star(262,190,6,R0)),'#c9b88c');P(pp(star(248,180,6,R0)),'#b5cb70')
# little trees on the walls, the town of red roofs inside, church tower, old castle ruins, square
E(CX,CY,206,130,'#d9cbab');random.seed(6);H=[]
for _ in range(170):
    a=rnd(0,6.28);q=math.sqrt(random.random());H.append((CX+190*q*math.cos(a),CY+116*q*math.sin(a)))
for x,y in sorted(H,key=lambda t:t[1]):
    if math.hypot(x-470,y-560)>30:w,h=rnd(20,30),rnd(12,18);R(x-w/2,y-h*.4,w,h*.8,pick(['#fffdf6','#f7ead0','#e8dcc6']));P(f'M{x-w/2-2} {y-h*.36}L{x-w*.3} {y-h*1.1}H{x+w*.3}L{x+w/2+2} {y-h*.36}Z',pick(['#c9502f','#d9683c','#b5482c']));R(x-3,y-h*.2,5,6,'#5a4a50')
R(452,472,20,58,'#cfc2a8');R(452,472,7,58,'#a59779');P('M448 473L462 452L476 473Z','#c9502f');R(458,482,7,12,'#4a4038');R(470,556,.1,.1,'#000')
[C(x,y,8,'#4a8a45') for x,y in((470,560),(486,566),(458,572),(330,560),(570,520),(540,600),(380,480))]
for a in range(0,360,12):
    t=math.radians(a);C(CX+216*math.cos(t),CY+138*math.sin(t),6,pick(['#4a8a45','#6fa04a']))
# road through the double gate of Sao Francisco at the bottom, cars, bridge over the ditch
P('M420 900Q440 800 452 738L470 690L486 696L474 740Q470 800 480 900Z','#e8dcbc');R(440,694,62,36,'#cbb48c');P('M436 696Q471 660 506 696Z','#d8c49c');round_arch(460,702,22,30,'#4a3a2c');C(471,672,6,'#cbb48c');[ (R(x,y,w,w*.5,c,'rx="4"')) for x,y,w,c in((446,850,26,'#d9281c'),(440,790,20,'#2c7fd0'))]
# hot air balloon near us with people, storks flying, a girl flying a kite on the hill in front
balloon(140,420,1.5,('#d9362b','#f4b41a','#2c7fd0'));balloon(800,400,1,('#1b8a4b','#fff','#d9362b'))
def fly(x,y,s,f=1):G(x,y,s,f);P('M-6 0Q-34 -34 -92 -30L-80 -20L-86 -10L-70 -8Q-40 4 -14 14Z','#fff');P('M-92 -30L-80 -20L-86 -10L-70 -8Q-52 -2 -40 2Q-52 -22 -92 -30Z','#2b2b33');P('M10 0Q40 -44 96 -44L86 -32L92 -22L76 -18Q46 -4 20 12Z','#fff');P('M96 -44L86 -32L92 -22L76 -18Q58 -10 46 -4Q56 -32 96 -44Z','#2b2b33');E(4,8,34,11,'#fff');L('M34 6L66 2','#fff',7);C(68,1,7,'#fff');P('M74 -2L100 2L74 5Z','#d9442b');L('M-28 10L-64 18','#d9442b',4);Z()
fly(240,760,1);fly(700,770,.85,-1);fly(690,180,.6)
P('M0 900V840Q120 800 260 850T330 900Z','#7fa544');person(80,892,130,'#e2618a','#8a5ad0','#4a3426',SKIN[0],skirt=True,arms=[(UPR,None)],hat='straw');person(150,896,126,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[(UP,None),(HIP,None)],hat='cap');dog(230,896,.7);P('M900 900V840Q800 810 690 860T640 900Z','#7fa544');rt(850,880,1.1);sheep(720,892,.9);sheep(780,884,.85,-1);daisies(650,700,884,896,6)
