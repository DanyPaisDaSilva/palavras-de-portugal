# from the photos: the autumn serenade of the Festa das Latas on the steps of the Se Velha: Romanesque doorway with carved columns and arches, warm light in the middle,
# blue floodlight on the wall at the left and on the pillar with its capital at the right, guitarists seated, singers in closed black capes behind them, listeners in front
skyf('night',305,900);GR='night';SK=0;GREEN=.0
r=random.Random(3)
# right: night sky, moon, old houses with lit windows and a golden tree
stars(16,240);moon(836,86,38);pc(800,190,.42,'#4a5aa0','#38488c')
for x,w,h in((752,70,214),(816,96,250)):
    R(x,560-h,w,h,'#39427e');P(f'M{x-6} {560-h}L{x+w/2} {560-h-26}L{x+w+6} {560-h}Z','#7a3f4a');[(R(x+12+i*26,560-h+16+j*46,15,25,'#ffd76a' if (i+j+x)%3 else '#5a68b0'),R(x+18.500+i*26,560-h+16+j*46,2,25,'#39427e')) for i in range(int((w-10)/26)) for j in range(3)]
with evergreen():[bush(x,y,q,*c) for x,y,q,c in((874,470,34,('#8a5a1e','#c98a2a','#f0b840')),(812,492,28,('#8f4a2a','#c4602f','#e88a4a')),(850,506,26,('#8a5a1e','#d9a03a','#f7d066')))]
# the wall of the old cathedral: big blocks, bluer and brighter where the floodlight stands
def mixc(a,b,t):a=[int(a[i:i+2],16) for i in(1,3,5)];b=[int(b[i:i+2],16) for i in(1,3,5)];t=max(0,min(1,t));return '#'+''.join(f'{round(p+(q-p)*t):02x}' for p,q in zip(a,b))
def blocks(x0,x1,y0,y1,f,row=34):
    y=y0
    while y<y1:
        h=min(row*r.uniform(.8,1.15),y1-y);x=x0-r.uniform(0,30)
        while x<x1:
            w=r.uniform(38,74);a=max(x,x0);b=min(x+w,x1)
            if b-a>3:R(a,y,b-a-2,h-2,f(a+(b-a)/2,y+h/2,r.uniform(-.09,.09)),'rx="2"')
            x+=w
        y+=h
R(0,0,752,560,'#23286a')
blocks(0,752,0,560,lambda x,y,j:mixc(mixc('#2f3580','#4f74f2',max(0,1-math.hypot(x-60,y-520)/430)+j),'#8a5f9a',max(0,.55-abs(x-420)/620)))
# pier at the left, washed in blue light
R(58,0,86,560,'#2744b8');blocks(58,144,0,560,lambda x,y,j:mixc('#2f49b8','#59b4ff',(y/560)**1.4+j),40);R(58,0,16,560,'#1a2a80','opacity=".5"');R(50,88,102,12,'#6fa8ff');R(50,100,102,6,'#1f3494')
# ----- the doorway
X0,Y0=420,270;WS=('#e6bf78','#b98a48','#f7dfa6','#8d6232')
R(190,0,460,560,WS[1]);blocks(190,650,0,560,lambda x,y,j:mixc('#c79a58','#e8c584',.5+j*4+(280-y)/900),36)
R(184,18,472,14,WS[2]);R(184,32,472,6,WS[3]);[(P(f'M{200+i*32} 38h18v12q-9 12 -18 0Z',WS[0]),P(f'M{200+i*32} 38h6v15q-4 -2 -6 -5Z',WS[3],'opacity=".6"')) for i in range(14)]
RI=(206,178,150,122,96)
def ring(ra,c):P(f'M{X0-ra} 512V{Y0}A{ra} {ra} 0 0 1 {X0+ra} {Y0}V512Z',c)
P(f'M{X0-214} {Y0}A214 214 0 0 1 {X0+214} {Y0}',WS[2])
for i,ra in enumerate(RI):ring(ra,(WS[3],'#a5763a')[i%2]);P(f'M{X0-ra} {Y0}A{ra} {ra} 0 0 1 {X0+ra} {Y0}H{X0+ra-24}A{ra-24} {ra-24} 0 0 0 {X0-ra+24} {Y0}Z',(WS[0],WS[2])[i%2])
def on(ra,n,fn):[fn(X0-ra*math.cos(a),Y0-ra*math.sin(a),a) for a in[math.pi*(k+.5)/n for k in range(n)]]
on(194,34,lambda x,y,a:C(x,y,6.4,WS[1]) or C(x-1.5,y-1.5,3,'#fff0c4'))
on(166,30,lambda x,y,a:P(f'M{x+10*math.cos(a+1.2):.1f} {y+10*math.sin(a+1.2):.1f}L{x-10*math.cos(a):.1f} {y-10*math.sin(a):.1f}L{x+10*math.cos(a-1.2):.1f} {y+10*math.sin(a-1.2):.1f}Z',WS[1]))
on(138,16,lambda x,y,a:([C(x+5.5*math.cos(q*1.257),y+5.5*math.sin(q*1.257),4.2,WS[3]) for q in range(5)],C(x,y,3,'#fff0c4')))
on(110,26,lambda x,y,a:L(f'M{x-8*math.cos(a-.5):.1f} {y-8*math.sin(a-.5):.1f}L{x+8*math.cos(a-.5):.1f} {y+8*math.sin(a-.5):.1f}',WS[1],4))
# red door with iron studs
D=74;P(f'M{X0-D} 512V{Y0}A{D} {D} 0 0 1 {X0+D} {Y0}V512Z','#8f2f22');P(f'M{X0-D} 512V{Y0}A{D} {D} 0 0 1 {X0} {Y0-D}V512Z','#a83a28');L(f'M{X0} {Y0-D}V512','#4a1812',4);[C(X0-60+i*17.2,Y0-40+j*26,3,'#f0c45a') for i in range(8) for j in range(10) if math.hypot(X0-60+i*17.2-X0,min(0,-40+j*26))<66];L(f'M{X0-73} {Y0+4}H{X0+73}','#4a1812',4)
# carved columns, each one different
for i,ra in enumerate(RI):
    for s in(-1,1):
        x=X0+s*(ra-12);w=17;R(x-w/2-3,Y0,w+6,242,WS[3]);R(x-w/2,Y0+24,w,216,WS[(i%2)*2]);R(x-w/2,Y0+24,5,216,WS[1],'opacity=".7"')
        k=len(o);A(f'<clipPath id="k{k}"><rect x="{x-w/2}" y="{Y0+24}" width="{w}" height="214"/></clipPath><g clip-path="url(#k{k})">')
        for j in range(24):
            y=Y0+20+j*18
            if i==0:L(f'M{x-12} {y+12}L{x+12} {y-4}',WS[1],4)
            elif i==1:L(f'M{x-10} {y}L{x} {y+9}L{x+10} {y}',WS[1],3.4)
            elif i==2:P(f'M{x} {y}L{x+7} {y+9}L{x} {y+18}L{x-7} {y+9}Z',WS[1])
            elif i==3:C(x,y+9,4.4,WS[1])
            else:L(f'M{x+12} {y+12}L{x-12} {y-4}',WS[1],4)
        Z();P(f'M{x-14} {Y0-2}H{x+14}L{x+9} {Y0+26}H{x-9}Z',WS[2]);L(f'M{x-9} {Y0+4}q5 14 9 2q4 12 9 -2M{x-6} {Y0+20}h12',WS[1],2.6);R(x-15,Y0-7,30,7,WS[0]);R(x-13,498,26,14,WS[2]);R(x-13,506,26,6,WS[1])
A('<defs><linearGradient id="fl"><stop offset="0" stop-color="#3a4fd0" stop-opacity=".62"/><stop offset="1" stop-color="#3a4fd0" stop-opacity="0"/></linearGradient><linearGradient id="fr"><stop offset="0" stop-color="#3a4fd0" stop-opacity="0"/><stop offset="1" stop-color="#3a4fd0" stop-opacity=".62"/></linearGradient></defs>');R(184,0,120,512,'url(#fl)');R(546,0,110,512,'url(#fr)')
# little owl on the ledge, light in the slit window, pillar with its capital at the right, bright blue
P('M668 560V96H744V560Z','#2744b8');blocks(668,744,96,560,lambda x,y,j:mixc('#3a55cc','#6fc0ff',(y/560)**1.6+j*1.5),44);R(668,96,14,464,'#1a2a80','opacity=".5"')
P('M660 22H752L742 42H670Z','#8fd0ff');R(656,10,100,14,'#b9e4ff');P('M672 42H740L734 92H678Z','#4f86ee');[L(f'M{x} 90Q{x-12} 64 {x-2} 48Q{x+4} 60 {x} 90M{x} 90Q{x+14} 66 {x+4} 50','#b9e4ff',3) for x in(684,706,728)];R(668,90,76,9,'#8fd0ff')
G(100,88,1.1);P('M-16 0Q-20 -34 0 -36Q20 -34 16 0Z','#a5835a');P('M-9 -2Q-10 -18 0 -20Q10 -18 9 -2Z','#e6d2ab');[L(f'M{a} {b}v4','#6b4f34',2.4) for a,b in((-4,-14),(4,-14),(0,-8),(-5,-6),(5,-6))];C(-7,-26,7,'#fff3c8');C(7,-26,7,'#fff3c8');C(-6,-26,3.4,'#1b1513');C(6,-26,3.4,'#1b1513');P('M-3 -21h6l-3 6Z','#e8a52a');P('M-15 -34L-12 -44L-4 -36ZM15 -34L12 -44L4 -36Z','#8a6a45');Z()
for x in(18,160):P(f'M{x} 230q9 -14 18 0v80h-18Z','#141a50');P(f'M{x+4} 234q5 -8 10 0v72h-10Z','#ffcf6a')
# ----- steps
ST_=(('#e8c584','#b98a48','#fbe6b4'),('#dcb674','#a87c40','#f4dca4'))
for i in range(6):
    y=512+i*24;w=300+i*22;c=ST_[i%2];R(X0-w,y,2*w,24,c[0]);R(X0-w,y,2*w,6,c[2]);R(X0-w,y+20,2*w,4,c[1])
    P(f'M{X0-w} {y}h110l-30 24h-80Z','#3a5fe0','opacity=".62"');P(f'M{X0+w} {y}h-120l30 24h90Z','#3a5fe0','opacity=".62"')
ground(656,'#5a5488','#2f2c58')
for k_ in range(9):
    y=664+k_*27
    for i in range(-1,17):R(i*58+(k_%2)*29,y,54,23,pick(('#6a6398','#5f588c','#756ea5','#544d80')),'rx="5"')
E(420,676,330,34,'#ffd98a','opacity=".2"')
litter(30,870,640,672,14,1);
# ----- the students
BK=('#15151d','#262633','#3a3a4c')
def cape(x,y,h,hair,skin,arms=(),beard=None,sing=False,gl=False,f=1):
    """standing, wrapped in the closed cape"""
    person(x,y,h,BK[0],BK[1],hair,skin,beard=beard,f=f);G(x,y,h/150,f);P('M-15 -121Q-40 -112 -40 -40Q-40 -14 -34 -10H34Q40 -14 40 -40Q40 -112 15 -121Q0 -110 -15 -121Z',BK[0]);P('M15 -121Q40 -112 40 -40Q40 -14 34 -10H18Q26 -70 4 -115Z',BK[1]);L('M-22 -96Q-26 -50 -24 -14M-6 -108Q-10 -60 -8 -12M10 -104Q18 -60 14 -14',BK[2],2.2)
    P('M-17 -122Q0 -106 17 -122L18 -112Q0 -96 -18 -112Z',BK[2]);P('M-7 -121L0 -112L7 -121Z','#fff')
    for d in arms:L(d,BK[1],12);t=d.replace('Q',' ').replace('M',' ').split();C(float(t[-2]),float(t[-1]),6.4,skin)
    if sing:E(1,-129,4,4.6,'#7a2a22')
    if gl:[C(a,-137,4.6,'none','stroke="#e5c06a" stroke-width="1.6"') for a in(-5,6)]
    Z()
def git(x,y,s,pt=True,r_=-24):
    G(x,y,s,1,r_);L('M20 0H100','#4a2a18',9)
    if pt:P('M-46 0Q-46 -36 -10 -36Q18 -32 34 0Q18 32 -10 36Q-46 36 -46 0Z','#e8a94e');P('M-46 0Q-46 -36 -10 -36Q-32 -16 -30 0T-10 36Q-46 36 -46 0Z','#b87a2c');P('M-10 -30Q14 -27 27 0Q14 27 -10 30','none','stroke="#7a4a20" stroke-width="2.4"');P('M98 -8Q128 -24 128 0Q128 24 98 8Z','#5a3420');[L(f'M106 0L{124+3*math.cos(a):.0f} {15*math.sin(a):.0f}','#f0cc74',1.8) for a in(-1,-.5,0,.5,1)]
    else:P('M-52 0Q-52 -30 -28 -30Q-14 -30 -8 -20Q4 -26 18 -20Q28 -10 28 0Q28 10 18 20Q4 26 -8 20Q-14 30 -28 30Q-52 30 -52 0Z','#c9803a');P('M-52 0Q-52 -30 -28 -30Q-40 -14 -38 0T-28 30Q-52 30 -52 0Z','#98582a');R(98,-7,22,14,'#4a2a18','rx="2"')
    C(2,0,8.5,'#3a2014');L('M-34 -3H100M-34 3H100','#fff3c8',1.4);R(-38,-10,5,20,'#4a2a18');Z()
def seat(x,y,s,hair,skin,pt=True,beard=None,hc=0,f=1):
    """sitting on a step with a guitar on the knees"""
    G(x,y,s,f);E(0,2,58,9,'#000','opacity=".25"');P('M-50 0Q-56 -70 -20 -100H20Q56 -70 50 0Z',BK[0]);P('M50 0Q56 -70 20 -100H8Q30 -60 26 0Z',BK[1]);P('M-19 -98H19L24 -44H-24Z','#23232f');P('M-9 -99L0 -72L9 -99Z','#fff');P('M-2.500 -95h5l3 18l-5.500 6l-5.500 -6Z','#0c0c12')
    P('M-32 -52H32L30 -30H-30Z','#2b2b38');R(-30,-40,19,38,'#2b2b38','rx="5"');R(11,-40,19,38,'#2b2b38','rx="5"');E(-22,-1,14,6,'#0c0c12');E(22,-1,14,6,'#0c0c12')
    R(-6,-108,12,12,skin);C(0,-120,17,skin);C(-6,-121,2,'#2b2320');C(6,-121,2,'#2b2320');L('M-5 -112Q0 -108 6 -112','#9c4a3a',2)
    if beard:P('M-16 -118Q-15 -102 0 -100Q15 -102 16 -118Q8 -109 0 -110T-16 -118Z',beard)
    P('M-18 -118Q-21 -141 0 -141Q21 -141 18 -118Q9 -132 0 -131T-18 -118Z',hair);Z()
    git(x+f*2*s,y-54*s,.92*s,pt);G(x,y,s,f);L('M-20 -90Q-42 -66 -22 -56Q-12 -54 -4 -52',BK[1],13);C(0,-52,7.5,skin);L('M20 -90Q46 -84 52 -80',BK[1],13);C(56,-80,7.5,skin);Z()
k=len(o)
cape(282,536,176,'#b06a2c',SKIN[0]);cape(560,536,178,'#2b2320',SKIN[1],gl=True,beard='#2b2320');cape(348,548,184,'#2b2320',SKIN[2],beard='#2b2320');cape(494,546,180,'#6b3f22',SKIN[0])
cape(420,566,204,'#5a3a22',SKIN[0],arms=('M22 -84Q24 -72 -2 -80',),sing=True)
L('M420 662V430','#1b1b24',5);L('M400 664h40','#1b1b24',6);C(420,424,8.5,'#8a8f9a');C(418,421,3.4,'#d5d9e0')
seat(232,650,1.05,'#3a2418',SKIN[0]);seat(330,654,1.02,'#8a5a2c',SKIN[1],True,'#8a5a2c') if 0 else None
seat(566,650,1.05,'#2b2320',SKIN[1],False);seat(706,646,.98,'#a8602e',SKIN[0]);cape(112,640,170,'#4a3426',SKIN[1])
person(826,648,166,'#6a4a7a','#2d3340','#6b3f22',SKIN[0],arms=[(HOLD,None),(HOLDR,None)],neck='#e8b23a',hat='wool',hatc='#c9452f')
# listeners seen from behind, sitting on the square
def sit(x,y,s,c,hair,hat=None,bun=False,cp=False,scarf=None):
    a,b,d=(BK if cp else (c,mixc(c,'#000000',.22),mixc(c,'#ffffff',.2)));G(x,y,s);E(0,0,66,12,'#000','opacity=".28"');P('M-60 2Q-62 -58 -30 -84Q-16 -92 0 -92Q16 -92 30 -84Q62 -58 60 2Q0 14 -60 2Z',a);P('M60 2Q62 -58 30 -84Q20 -90 10 -91Q36 -50 30 8Z',b);L('M-34 -66Q-42 -30 -38 2M-10 -78Q-14 -30 -12 6',d,2.6)
    R(-7,-100,14,14,SKIN[0]);C(0,-114,20,hair);P('M-19 -110Q-18 -94 0 -93Q18 -94 19 -110Z',hair);E(-20,-112,3.4,6,SKIN[0]);E(20,-112,3.4,6,SKIN[0]);L('M-8 -130Q-14 -114 -8 -98M6 -132Q12 -114 6 -96','#fff',1.8,'opacity=".18"')
    if bun:C(0,-137,10,hair)
    if scarf:P('M-19 -96Q0 -84 19 -96L20 -84Q0 -70 -20 -84Z',scarf);P('M4 -80L2 -40L18 -38L16 -82Z',scarf);L('M4 -48l13 2','#fff',2.6,'opacity=".6"')
    if hat:P('M-22 -116Q-24 -146 0 -147Q24 -146 22 -116Z',hat);R(-23,-122,46,11,'#fff6e2','rx="5"');C(0,-149,7.5,'#fff6e2')
    Z()
for x,c,h,kw in((60,'#c9452f','#4a3426',dict(hat='#e8b23a')),(196,0,'#6b3f22',dict(cp=True)),(330,'#2f7f8f','#b06a2c',dict(scarf='#f0d9a5',bun=True)),(520,0,'#2b2320',dict(cp=True)),(652,'#e0a83a','#8a5a2c',dict(hat='#3f7a52')),(790,0,'#a8602e',dict(cp=True,bun=True))):sit(x,776,.92,c or '#000000',h,**kw)
for x,c,h,kw in((118,0,'#2b2320',dict(cp=True)),(268,'#8a4a8f','#4a3426',dict(hat='#c9452f',scarf='#f0d9a5')),(420,0,'#b06a2c',dict(cp=True,bun=True)),(576,'#3f7a52','#b9b4ad',dict(scarf='#c9452f')),(730,0,'#6b3f22',dict(cp=True))):sit(x,890,1.12,c or '#000000',h,**kw)
KEEP.append((k,len(o)))
# tins on strings, the noise of the Festa das Latas
for x,y,a,c in((822,868,10,'#c9d2d8'),(872,852,-16,'#d9a03f'),(846,886,84,'#9fb0bc')):G(x,y,1,1,a);R(-11,-28,22,28,c);R(-11,-28,7,28,'#000','opacity=".18"');E(0,-28,11,4,'#eef2f5');E(0,-28,8,2.6,'#6a7480');L('M-11 -18H11M-11 -9H11','#fff',1.6,'opacity=".6"');Z()
L('M824 842Q800 816 780 836T744 868','#f0d9a5',2.4)
blowing(5,770,890,240,420,1.1);blowing(3,20,130,120,420,1.2);blowing(2,650,760,120,420,1.1)
for x,y,s in((84,330,.9),(700,330,.8),(160,150,.8)):L(f'M{x} {y}v{-30*s}l{18*s} {-7*s}v{30*s}','#ffe08a',4*s);E(x-5*s,y,7.5*s,5.5*s,'#ffe08a');E(x+13*s,y-7*s,7.5*s,5.5*s,'#ffe08a')
