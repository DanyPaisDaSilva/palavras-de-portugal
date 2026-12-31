start('blue',8,420)
sun(120,110,42);cloud(300,90,.8);cloud(560,70,.6);cloud(790,120,.75);cloud(430,190,.45);birds((210,200,1),(250,180,.8),(660,190,.9),(700,170,.7))
# row of art nouveau houses along the main canal
def art(x,w,h,c,t,n,az=None):
    y=404;R(x,y-h,w,h,c);R(x,y-h,w*.06,h,'#000','opacity=".1"')
    if az:azulejo(x+6,y-h+16,w-12,h-70,22)
    P(f'M{x-4} {y-h}Q{x+w*.2} {y-h-10} {x+w*.3} {y-h-26}Q{x+w*.5} {y-h-48} {x+w*.7} {y-h-26}Q{x+w*.8} {y-h-10} {x+w+4} {y-h}Z',t);C(x+w/2,y-h-20,9,'#41608a');R(x-4,y-h-2,w+8,8,t);r=int((h-50)//56)
    for j in range(r):
        for i in range(n):
            a=x+w*(i+.5)/n-10;b=y-h+22+j*56;round_arch(a,b,20,34)
        R(x+6,y-h+60+j*56,w-12,4,'#3a4856');[R(x+8+k*7,y-h+50+j*56,2,12,'#3a4856') for k in range(int((w-14)//7))]
    for i in range(n):a=x+w*(i+.5)/n-13;round_arch(a,y-46,26,46,'#7a3b2c' if i%2 else '#2f6a4a')
house(-10,404,96,150,'#ffe7b5',n=3,rows=3,door=2);art(86,112,176,'#fff6e2',ST,3);house(198,404,84,140,'#fff','#c9553a',n=2,rows=3,band='#2c6fd0',door=1);art(282,130,196,'#f7c9b0','#fff',3);house(412,404,92,150,'#dfeaf2',n=3,rows=3,door=2);art(504,118,184,'#eaf2ff','#efe0bd',3,True);house(622,404,86,146,'#ffdccb',n=2,rows=3,door=1,sh='#2f7a52');art(708,104,170,'#ffe7b5','#fff',2);house(812,404,100,140,'#fff',n=3,rows=3,band='#d9362b',door=2)
for x in(90,300,520,730):rt(x,412,.62)
R(0,404,900,16,'#d9c9a6');R(0,418,900,34,'#a99877');bricks(0,420,900,30,60,'#8d7d60')
for x in range(20,900,74):lamp(x,410,.34)
for x,h,t,l in((160,46,'#d9362b','#2d3340'),(178,48,'#2c7fd0','#5a4a40'),(436,46,'#f4b41a','#2d3340'),(640,47,'#1b8a4b','#3b4f8f'),(660,40,'#e2618a','#fff')):person(x,414,h,t,l)
sea(450,900,'#7cc6dc','#23719c',90)
for x,w,c in((100,80,'#fff6e2'),(300,90,'#f7c9b0'),(520,90,'#eaf2ff'),(720,80,'#ffe7b5')):
    for j in range(5):R(x+rnd(-8,8),458+j*17,w-j*8,8,c,f'opacity="{.42-j*.07:.2f}" rx="4"')
# moliceiros after the photo: high curved bow, painted panels at bow and stern, big black rudder
KEEP=[]
def tri(x0,y0,x1,y1,n,cs,h=9):
    for i in range(n):a,b=i/n,(i+1)/n;P(f'M{x0+(x1-x0)*a:.1f} {y0+(y1-y0)*a:.1f}L{x0+(x1-x0)*b:.1f} {y0+(y1-y0)*b:.1f}L{x0+(x1-x0)*(a+b)/2:.1f} {y0+(y1-y0)*(a+b)/2+h:.1f}Z',cs[i%len(cs)])
def flower(x,y,r,c='#c8332f',c2='#8f1f22'):
    [P(f'M{x} {y}Q{x+r*2.1*math.cos(a-.35):.1f} {y+r*2.1*math.sin(a-.35):.1f} {x+r*2.5*math.cos(a):.1f} {y+r*2.5*math.sin(a):.1f}Q{x+r*2.1*math.cos(a+.35):.1f} {y+r*2.1*math.sin(a+.35):.1f} {x} {y}Z',q) for a,q in((.35,'#1f7a45'),(2.800,'#1f7a45'),(-.5,'#f0b429'),(3.700,'#f0b429'),(1.200,'#2f8f55'),(1.900,'#2f8f55'))]
    [C(x+r*.72*math.cos(k*1.047),y+r*.72*math.sin(k*1.047),r*.56,c) for k in range(6)];C(x,y,r*.56,c2);C(x,y,r*.42,'#f7c93a')
def frame(q,scene,c1='#c8332f',c2='#2456a8'):
    """painted panel in the four corners q (tl,tr,br,bl)"""
    d='M'+'L'.join(f'{a} {b}' for a,b in q)+'Z';P(d,c2);cx=sum(a for a,b in q)/4;cy=sum(b for a,b in q)/4
    for i in range(4):
        (a,b),(c,e)=q[i],q[(i+1)%4];n=max(3,int(math.hypot(c-a,e-b)/9))
        for j in range(n):t=(j+.5)/n;px,py=a+(c-a)*t,b+(e-b)*t;C(px+(cx-px)*.09,py+(cy-py)*.09,2.700,('#f7c93a',c1,'#fff')[j%3])
    k=len(o);d='M'+'L'.join(f'{cx+(a-cx)*.8:.1f} {cy+(b-cy)*.8:.1f}' for a,b in q)+'Z';P(d,'#fdf3d8');A(f'<clipPath id="fr{k}"><path d="{d}"/></clipPath><g clip-path="url(#fr{k})">');scene(cx,cy);Z()
def couple(x,y):
    R(x-60,y+12,120,40,'#7fae5a');R(x-60,y-60,120,72,'#bfe0ee');C(x+20,y-20,6,'#f7c93a')
    P(f'M{x-20} {y+26}Q{x-22} {y-2} {x-10} {y-4}Q{x} {y-2} {x-2} {y+26}Z','#c8332f');C(x-10,y-11,7.500,'#e8b48c');P(f'M{x-19} {y-12}Q{x-18} {y-23} {x-9} {y-21}Q{x-1} {y-20} {x-1} {y-13}Q{x-10} {y-18} {x-19} {y-12}Z','#f7c93a')
    P(f'M{x+4} {y+26}Q{x+2} {y-2} {x+13} {y-4}Q{x+24} {y-2} {x+22} {y+26}Z','#2456a8');C(x+12,y-11,7.500,'#d99a70');P(f'M{x+2} {y-13}H{x+22}Q{x+20} {y-23} {x+12} {y-23}Q{x+4} {y-23} {x+2} {y-13}Z','#1f2430');P(f'M{x+1} {y-20}q-5 -8 -8 -2q-1 4 8 9q9 -5 8 -9q-3 -6 -8 2Z','#e2415a')
def duckp(x,y):R(x-60,y+4,120,40,'#6fb0cc');R(x-60,y-60,120,64,'#ffe9b8');C(x-14,y-14,7,'#f08a24');P(f'M{x-20} {y+6}Q{x-14} {y+18} {x+4} {y+16}Q{x+22} {y+14} {x+22} {y-2}Q{x+10} {y+4} {x-4} {y}Z','#fff');C(x-14,y-6,8,'#fff');P(f'M{x-20} {y-6}l-9 3 9 3Z','#f08a24');C(x-15,y-8,1.600,'#222');L(f'M{x-26} {y+18}q8 -4 16 0t16 0t16 0','#fff',2)
def star(x,y,r):P('M'+'L'.join(f'{x+(r if i%2==0 else r*.42)*math.sin(i*.6283):.1f} {y-(r if i%2==0 else r*.42)*math.cos(i*.6283):.1f}' for i in range(10))+'Z','#c8332f')
def mol(x,y,s,f=1,low='#c8332f',mid='#fbf6ea',ins='#2f9fd0',edge='#1c1c22',crew=(),bow=couple,stern=duckp,top='#c8332f'):
    """moliceiro seen from the side, bow at the left; 640 long"""
    k=len(o);G(x,y,s,f)
    E(10,6,300,12,'#1f4a58','opacity=".35"')
    # rudder
    P('M276 -124L304 -122Q330 -70 340 6H282L262 -70Z',edge);P('M276 -124L304 -122L309 -108L272 -108Z','#1f7a45');P('M272 -108L309 -108L313 -96L268 -94Z',top);[L(f'M{277+i*2.500} {-74+i*26}l{42+i*4} 2','#4a4a52',2) for i in range(3)];C(294,-80,11,'#fff');star(294,-80,9);L('M262 -112H200','#8d5a30',5)
    # inside and benches
    P('M-232 -84Q-120 -52 0 -48Q150 -52 258 -96L250 -40H-220Z',ins);[R(a,-58+abs(a+20)*-.03,16,20,'#f0e6d0') for a in(-180,-110,-40,30,100,170)]
    for fn in crew:fn()
    # hull
    P('M-262 -206Q-284 -186 -298 -138Q-310 -84 -284 -42Q-262 -8 -226 4H262L276 -122Q238 -62 150 -44Q40 -30 -80 -36Q-196 -44 -238 -92Q-262 -122 -262 -206Z',mid)
    P('M-292 -56Q-268 -10 -226 4H262L267 -36Q120 -14 0 -14Q-180 -14 -292 -56Z',low);P('M-226 4H262L263 -6H-244Z','#000','opacity=".25"')
    L('M-262 -204Q-262 -122 -238 -92Q-196 -44 -80 -36Q40 -30 150 -44Q238 -62 275 -120',edge,9);tri(-196,-57,-96,-34,9,('#f7c93a','#c8332f'));tri(-20,-29,160,-39,15,('#f7c93a','#c8332f'))
    # the bow: high curved beak with its ornaments
    P('M-262 -206Q-284 -186 -298 -138Q-310 -84 -284 -42Q-262 -8 -226 4L-236 4Q-276 -10 -298 -46Q-324 -92 -310 -142Q-296 -192 -264 -212Z',edge);P('M-264 -212L-256 -222L-250 -210L-262 -198Z',top)
    P('M-266 -190Q-282 -170 -291 -140L-262 -136Q-264 -160 -266 -190Z','#2456a8');P('M-291 -140L-262 -136L-260 -124L-294 -128Z','#f7c93a');P('M-294 -128L-260 -124L-256 -112L-296 -116Z',top);[C(-276+i*1.500,-150-i*13,3.200-i*.4,'#f7c93a') for i in range(3)]
    flower(-272,-88,11)
    frame([(-250,-84),(-168,-42),(-170,-4),(-234,-6)],bow);frame([(176,-44),(248,-78),(250,-6),(178,-6)],stern)
    # life ring and mooring rope
    C(214,-92,15,'#e8622a') if 0 else None;C(-120,-22,10,'#f08a4a');C(-120,-22,5.500,low);C(96,-24,10,'#f08a4a');C(96,-24,5.500,low)
    Z();KEEP.append((k,len(o)))
def pas(x,t_,hr,ht,sk,h=104):return lambda:person(x,-5,h,t_,'#3b4f8f',hr,sk,hat=ht)
mol(578,592,.74,-1,'#d9362b','#fff6df','#f4b41a',crew=[lambda:person(214,-14,142,'#fff','#2d3340','#4a3426',SKIN[1],arms=[(FW,None),(DN,None)],hat='cap')]+[pas(*q) for q in((-140,'#e2618a','#4a3426',None,SKIN[1]),(-72,'#fff','#8d6a48','straw',SKIN[0]),(-4,'#2c7fd0','#2b2b33',None,SKIN[2]),(64,'#1b8a4b','#c98a4a','cap',SKIN[0]),(132,'#d9362b','#4a3426','straw',SKIN[1]))],top='#1b8a4b')
L('M392 458L352 640','#c98a4a',6)
def moss():
    """the seaweed of the lagoon, a wet green heap"""
    P('M-150 -20Q-150 -78 -96 -92Q-40 -128 20 -108Q88 -104 112 -62Q132 -40 126 -20Z','#5f7a2f');P('M-138 -34Q-120 -84 -80 -90Q-36 -118 14 -102Q60 -98 84 -72Q20 -84 -30 -66T-138 -34Z','#86a045')
    r=random.Random(4);[L(f'M{x:.0f} {y:.0f}q{r.uniform(-16,16):.0f} 12 {r.uniform(-12,12):.0f} {r.uniform(18,34):.0f}',c,3.4) for x,y,c in[(r.uniform(-130,108),r.uniform(-92,-44),r.choice(('#3f5a22','#a9c060','#4f6a28','#c3d47a'))) for _ in range(46)] if y>-104+abs(x+10)*.42]
mol(312,806,.98,-1,'#1b8a4b','#fff6df','#c98a4a',crew=[moss,lambda:person(206,-14,150,'#d9362b','#2d3340','#4a3426',SKIN[0],arms=[(FW,None),(DN,None)],hat='straw')],bow=lambda x,y:(R(x-60,y-60,120,100,'#ffe9b8'),flower(x,y+1,12,'#d9362b','#8f1f22')),stern=couple,top='#f4b41a')
L('M56 664L30 860','#c98a4a',6)
rowboat(110,560,1.05,'#2c7fd0','#fff');person(100,552,96,'#f4b41a','#2d3340','#4a3426',SKIN[0],arms=[(HOLDR,None)],hat='straw');P('M32 541Q100 554 184 526L166 564Q100 578 46 566Z','#2c7fd0');P('M32 541Q100 554 184 526L181 534Q100 562 36 551Z','#fff');L('M124 506L176 596','#c98a4a',6);gull(700,300,.8);gull(820,520,1,-1);duck(720,740,1.3);duck(790,776,1.2,-1);duck(836,720,1)
for x in(640,660):R(x,690,14,170,'#7a5a40');R(x,690,5,170,'#5a4030');E(x+7,690,7,3,'#c9a070')
stand(655,690,1.1)
