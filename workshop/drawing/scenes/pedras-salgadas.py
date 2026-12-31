# from the photo: the spring pavilion on the sand path of the park, seen on its corner
start('blue',210,470)
GR='grass';SK=1
sun(130,92,40);pc(330,66,.7);pc(620,54,.6);birds((230,130,1.1),(268,150,.9),(700,120,1),(480,120,1))
random.seed(4)
forest(330,60,30,56,('#2f6a3a','#3f8045','#2c5f3a','#4a8f45'),40);[tree(x,470,w,h,'#1f4a35','#2f6a4a') for x,w,h in((60,130,330),(420,150,400),(560,120,330))]
[rt(x,y,s,c) for x,y,s,c in((650,480,2.3,('#2f7a3f','#4c9c45','#86c052')),(790,470,2.6,('#3a8a3f','#5dad48','#9ccf5a')),(880,490,2.0,('#2f7a3f','#4c9c45','#86c052')))]
hedge(0,900,486,20);GP('M0 496H900V900H0Z','#a5cc62','#6fae45');GP('M0 560Q200 520 470 530Q720 520 900 500V640Q700 660 560 760Q470 830 420 900H0Z','#f3dfb0','#dfc083')
# pavilion: two faces, x0..xm..x1
W='#fff3ea';PK='#f0a5b5';PK2='#e58a9e';GN=('#b5b2ac','#96938c','#cfccc6')
def face(x0,x1,y0b,y1b,y0t,y1t,shade):
    # everything is drawn in a unit square and sheared onto the wall
    w=x1-x0;m=(y1b-y0b)/w;A(f'<g transform="matrix(1 {m:.4f} 0 1 {x0} {y0b})">');h=y0b-y0t
    R(0,-h,w,h,W);R(0,-h*.30,w,h*.30,GN[0]);[L(f'M0 {-h*.30+i*h*.075:.0f}h{w}',GN[1],2.4) for i in range(4)];[L(f'M{q*w:.0f} {-h*.3+i*h*.075:.0f}v{h*.075:.0f}',GN[1],2.4) for i in range(4) for q in((.12,.4,.68,.92) if i%2 else(.24,.55,.82))]
    c=w/2;r=w*.40;yb=-h*.52                                             # pink arch with the red writing
    P(f'M{c-r} {-h*.30}V{yb}A{r} {r*.95} 0 0 1 {c+r} {yb}V{-h*.30}Z',PK);P(f'M{c-r*.72} {-h*.30}V{yb}A{r*.72} {r*.72} 0 0 1 {c+r*.72} {yb}V{-h*.30}Z',W);L(f'M{c-r} {-h*.30}V{yb}A{r} {r*.95} 0 0 1 {c+r} {yb}V{-h*.30}',PK2,3)
    k=len(o);A(f'<path id="t{k}" d="M{c-r*.8} {yb+2}A{r*.8} {r*.78} 0 0 1 {c+r*.8} {yb+2}" fill="none"/><text font-family="Georgia,serif" font-weight="700" font-size="{w*.092:.1f}" fill="#b5281f" text-anchor="middle" textLength="{r*1.85:.0f}" lengthAdjust="spacingAndGlyphs"><textPath href="#t{k}" startOffset="50%">PEDRAS SALGADAS</textPath></text>')
    dw=w*.42;R(c-dw/2-7,-h*.46,dw+14,h*.46,GN[2]);P(f'M{c-dw/2-7} {-h*.46}A{dw/2+7} {dw/2+7} 0 0 1 {c+dw/2+7} {-h*.46}Z',GN[2])          # iron door
    d=f'M{c-dw/2} 0V{-h*.46}A{dw/2} {dw/2} 0 0 1 {c+dw/2} {-h*.46}V0Z';P(d,'#4a6a5a');k=len(o);A(f'<clipPath id="d{k}"><path d="{d}"/></clipPath><g clip-path="url(#d{k})">');[L(f'M{c-dw/2+i*dw/7:.0f} 0V{-h}','#fff',3) for i in range(8)];[L(f'M{c-dw/2} {-h*q:.0f}h{dw}','#fff',4) for q in(.03,.2,.44)];[C(c+a*dw,-h*q,dw*.11,'none','stroke="#fff" stroke-width="3"') for a in(-.25,.25) for q in(.12,.27,.36)];[L(f'M{c} {-h*.46}L{c+dw*.6*math.cos(a):.0f} {-h*.46-dw*.6*math.sin(a):.0f}','#fff',3) for a in(.5,1.05,1.57,2.1,2.64)];Z();L(f'M{c} 0V{-h*.44}','#fff',5)
    for q in range(17):t=q/16;x=c-r*.62+2*r*.62*t;y=-h*.555-math.sin(t*PI_)*h*.035+(12 if q%4==2 else 0);C(x,y,6.500,('#5a9a4b','#7dbb52')[q%2]);C(x+2,y+3,3.4,('#e8b23a','#d94f6a','#fff')[q%3])      # painted garland
    shade and R(0,-h,w,h,'#000','opacity=".08"');Z()
PI_=math.pi
R(70,640,330,8,'#000','opacity="0"');P('M40 690L210 716L440 688L470 706L210 744L20 708Z','#000','opacity=".14"');P('M52 676L210 706L432 674V694L210 730L52 694Z',GN[1])
face(62,196,678,704,392,372,True);face(224,424,704,676,372,388,False)
P('M62 390L196 366H224V396L196 424L62 424Z','#ebdfd8');P('M196 704L224 704V372H196Z',GN[0]);P('M196 372H224V560H196Z','#e8a5a0');[L(f'M196 {y}l14 10l14 -10',PK2,3) for y in range(400,560,26)];[L(f'M196 {y}h28',GN[1],2.4) for y in(600,640,676)]
# steep tiled roof with turned-up corners, dolphins on the pillars, red point on top
P('M18 398Q80 372 122 318L176 224H252L300 312Q362 372 474 398L424 402L210 380L62 402Z','#cf4a2f');P('M18 398Q80 372 122 318L176 224H204L196 380L62 402Z','#a83824')
for j in range(8):L(f'M{30+j*20:.0f} {396-j*21:.0f}Q{120+j*9} {388-j*21:.0f} {210} {372-j*18:.0f}Q{310-j*8} {384-j*20:.0f} {462-j*27:.0f} {396-j*21:.0f}','#8f2f1f',2.6,'opacity=".6"')
[L(f'M{a} {b}L{c} {d}','#8f2f1f',2.4,'opacity=".45"') for a,b,c,d in((60,390,150,270),(110,386,170,250),(160,380,190,234),(250,380,226,234),(300,384,240,240),(350,390,256,260),(400,394,280,290))]
L('M18 398Q120 408 210 384Q320 408 474 398','#fff3ea',7)
R(186,196,56,34,W);P('M178 198H250L236 180H192Z',PK);P('M200 180Q198 130 214 92Q230 130 228 180Z','#cf4a2f');C(214,90,7,'#f4b41a');[L(f'M{203+i} {168-i*14}h{22-i*2}','#8f2f1f',2.4) for i in range(5)]
def dolph(x,y,f=1):R(x-13,y-6,26,40,W);R(x-17,y-10,34,8,PK2);G(x,y-10,1,f);P('M-13 0Q-20 -16 -4 -22Q12 -26 6 -42Q0 -52 -12 -48Q-2 -66 14 -54Q26 -42 16 -24Q10 -12 14 0Z','#b5aa94');P('M-13 0Q-20 -16 -4 -22Q-12 -8 -2 0Z','#8f8570');C(-9,-9,1.8,'#2b2320');Z()
dolph(62,330);dolph(210,300);dolph(414,334,-1)
# flowers, red benches, fountain with a cup, summer visitors, bicycle
pot(118,742,1.1,('#8a3fa0','#c06ad0'));pot(318,734,1.1,('#d9362b','#ff8a7a'))
def bench(x,y,s):G(x,y,s);E(0,2,64,7,'#000','opacity=".18"');[R(a,-34,7,34,'#7a2f28') for a in(-50,43)];[R(-60,b,120,8,'#c9402f') for b in(-34,-46,-58)];R(-62,-26,124,8,'#d9553f');Z()
bench(610,574,1);bench(806,556,.9);daisies(500,890,680,880,60);bush(560,700,26,'#2e7a45','#4a9a4b','#7dbb52');bush(868,670,28,'#2e7a45','#4a9a4b','#7dbb52');[C(x+rnd(-20,20),y+rnd(-20,10),4.6,pick(['#e2618a','#fff'])) for x,y in((560,696),(868,664)) for _ in range(12)]
person(604,566,120,'#2c7fd0','#d9c08a','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='straw');G(706,650,1);E(0,4,44,10,'#000','opacity=".18"');R(-13,-70,26,70,GN[0]);R(-13,-70,8,70,GN[1]);E(0,-72,38,11,GN[2]);E(0,-73,30,8,'#9fd8e8');L('M0 -74V-104Q0 -116 14 -112','#8d939b',5);L('M14 -110q8 12 6 34','#cfeef8',4);Z()
person(498,850,182,'#f4b41a','#2c7fd0','#8a5a2c',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],hat='straw');person(580,866,186,'#fff','#c9a06a','#4a3426',SKIN[1],arms=[(HOLD,None),(HIPR,None)]);G(498,744,.9);P('M-9 -14H9L7 8H-7Z','#d5eef8');Z()
person(664,872,116,'#d9362b','#5f8f5a','#4a3426',SKIN[2],arms=[(UP,None)]);C(730,850,22,'#fff');P('M709 843Q730 860 751 843L752 853Q730 872 708 853Z','#2c7fd0');dog(800,874,1);butterfly(842,740,1.2,'#f4b41a');duck(70,862,.01)
daisies(20,210,868,892,14);pigeon(260,824,1.1);pigeon(320,850,1.1,-1,'#e8ecf0');pigeon(110,846,1);rabbit(858,800,.9,-1)
