# from the photos: the mountain, one steep cone with a small sharp tip and clouds on its side, over green pastures; vineyards as a net of small pens of grey-black stone walls; reddish dirt road; the red windmill of Frade on its round stone base with a red conical roof, red stair and thin white sails, in its round walled yard. Autumn: last days of the harvest, yellow and rusty vine leaves, baskets of white grapes, golden light, cloud cap
skyf('fallgold',834,420);GR='none';SK=2;FALL=False
r=random.Random(21)
lowsun(806,176,40)
for x,y,s in((90,60,.8),(300,40,.55),(716,56,.8),(870,96,.4),(60,170,.5),(520,52,.62),(660,176,.62),(190,150,.36)):pc(x,y,s,'#fff4e2','#e8bd95')
vee(580,110,.9,7)
# ---- the mountain
GP('M-10 330Q90 304 170 258Q240 214 300 172Q340 146 366 138L384 116Q392 110 400 118L418 142Q446 152 474 182Q540 238 620 278Q740 320 910 336V400H-10Z','#6f6a80','#a08a88')
P('M384 116Q392 110 400 118L418 142Q446 152 474 182Q540 238 620 278Q740 320 910 336V400H520Q500 300 452 230Q410 176 392 114Z','#c9a08a','opacity=".62"')
[L(d,'#575268',4,'opacity=".5"') for d in('M366 142Q340 200 270 260','M384 124Q372 190 330 270','M352 152Q300 190 236 232','M392 130Q400 200 396 262')];[L(d,'#e3bd9c',4,'opacity=".55"') for d in('M414 146Q450 200 520 260','M440 162Q510 226 600 280','M402 136Q430 210 470 280')]
for x,y,s in((300,252,.66),(470,232,.72),(400,282,.6),(600,286,.5)):pc(x,y,s,'#fff6ea','#efcdb0')
mist(200,290,200,.6,'#fff1df');mist(640,300,260,.55,'#fff1df')
# pastures with two small volcano cones, hedges and cows
P('M-10 344Q120 312 260 330T520 326T760 330T910 322V420H-10Z','#7f9a4a');P('M560 336Q600 296 640 306Q680 314 720 338Z','#8fa552');P('M640 306Q680 314 720 338H660Z','#6f8a42');P('M-10 370Q140 340 330 356T640 350T910 356V430H-10Z','#93a850')
def dk(x,y,q):
    with evergreen():bush(x,y,q,'#2f4f30','#45683a','#6f8a45')
for i in range(26):dk(i*36+r.uniform(-8,8),372+r.uniform(-5,5)-10*math.sin(i*.35),r.uniform(8,13))
[cow(x,y,s,c,f,patch=p) for x,y,s,c,f,p in((190,350,.26,'#e9dfcf',1,None),(520,346,.24,'#fff',-1,'#2b2523'),(822,350,.28,'#d9b48a',-1,None))]
town(lambda x:340,392,470,366,366,14,wall=['#fff'],roof='#c9553a',w0=17,w1=24,h0=13,h1=17)
# ---- the net of stone walls, drawn as if seen from a low plane
VX,HY=430,250                                 # vanishing point and horizon of the vineyards
def pt(u,v):
    """u across (in pens), v depth (1 far, 0 near) -> picture"""
    y=386+(900-386)*(1-v)**1.45;k=(y-HY)/(900-HY);return VX+(u*132+(1-k)*30)*k*1.0,y,k
GP('M-10 384Q300 372 910 384V900H-10Z','#8a7a5f','#5f5145')
ST=('#4a4644','#5c5753','#3a3735','#6f6963','#7f7871','#8d867e')
def wl(x0,y0,x1,y1,k0,k1,h=16):
    """dry wall of dark rounded stones"""
    d=math.hypot(x1-x0,y1-y0);t=0
    while t<=1:
        k=k0+(k1-k0)*t;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;q=6.4*k
        for j in range(3):E(x+r.uniform(-1.5,1.5)*k,y-j*h*.36*k-q*.4,q*r.uniform(.95,1.3),q*r.uniform(.72,.95),r.choice(ST if j<2 else ST[1:]))
        t+=q*1.55/max(1,d)
YL=('#d9a92f','#e8c24a','#c9803a','#b5562f','#c9b84a','#a8b04a','#f0d060')
def vin(x,y,k):
    """low vine lying in its pen, in autumn leaves"""
    E(x,y+2*k,40*k,8*k,'#000','opacity=".18"');L(f'M{x-18*k:.1f} {y}Q{x:.1f} {y-16*k:.1f} {x+22*k:.1f} {y-6*k:.1f}','#5a4030',3*k)
    for _ in range(30):a=r.uniform(-1,1);u=x+a*46*k;v=y-r.uniform(2,44)*k*(1-.6*abs(a));E(u,v,8*k,6*k,r.choice(YL),f'transform="rotate({r.randint(-40,40)} {u:.0f} {v:.0f})"')
    if k>.55:[C(x+r.uniform(-14,14)*k,y-r.uniform(2,9)*k,2.6*k,r.choice(('#cfd05a','#b5b83a'))) for _ in range(7)]
vs=[1,.9,.8,.7,.6,.5,.4,.3,.2,.1,0,-.08];U=range(-8,10)
def free(x,y):
    """where no pens are: the road and the yard of the windmill"""
    rd=462+ (900-x)*.0;return not(((x-690)/206)**2+((y-560)/74)**2<1)
def road(x):return 700-(x/900)*0+ -(x-0)*.29+0
BL=((0,86,386,470),(176,290,386,456),(792,900,386,452))      # where bushes and the stone cellar stand
_fr=free
def free(x,y):return _fr(x,y) and not any(a<x<b and c<y<d for a,b,c,d in BL)
def onroad(x,y,m=0):c=742-x*.30+14*math.sin(x*.008);w=17+(y-420)*.052;return abs(y-c)<w+m
for a,b in zip(vs,vs[1:]):
    for u in U:
        off=.5*(int(round(a*10))%2);x,y,k=pt(u+off+.5,(a+b)/2)
        if -40<x<940 and free(x,y) and not onroad(x,y,8):vin(x,y+8*k,k)
    xa,ya,ka=pt(-9,b);xb,yb,kb=pt(10,b);x=xa
    # cross walls with gaps, then the long wall
    for u in U:
        off=.5*(int(round(a*10))%2);x0,y0,k0=pt(u+off,a);x1,y1,k1=pt(u+off,b);xm,ym=(x0+x1)/2,(y0+y1)/2
        if -40<xm<940 and free(xm,ym) and not onroad(xm,ym,10):wl(x0,y0+3*k0,x0+(x1-x0)*.74,y0+(y1-y0)*.74,k0,k1,13)
    n=int((min(xb,940)-max(xa,-40))/(40*kb));xs=[max(xa,-40)+i*40*kb for i in range(n+2)]
    for p,q in zip(xs,xs[1:]):
        if free((p+q)/2,yb) and not onroad((p+q)/2,yb,6):wl(p,yb,q,yb,kb,kb,15)
# green scrub of heather and faya between the vineyards, a fig tree
with evergreen():
    [bush(x,y,q,*c) for x,y,q,c in((10,410,22,('#2f4f30','#45683a','#7f9a4a')),(48,404,18,('#3f5f34','#5f7f3f','#93a850')),(76,424,14,('#2f4f30','#45683a','#7f9a4a')),(20,448,24,('#3f5f34','#5f7f3f','#a5b558')),(60,452,16,('#2f4f30','#45683a','#7f9a4a')),(812,410,20,('#2f4f30','#45683a','#7f9a4a')),(850,404,18,('#3f5f34','#5f7f3f','#93a850')),(884,414,22,('#2f4f30','#45683a','#7f9a4a')),(836,434,17,('#3f5f34','#5f7f3f','#a5b558')))]
ft(872,452,.62,'gold')
# small cellar of black lava stone with red door and shutters, where the wine is made
schist(188,404,92,50,('#4a4644','#5c5753','#3a3735','#6f6963'),9,'#262322',5);P('M180 408L198 384H270L288 408Z','#c9553a');[L(f'M{x} 407l{(234-x)*.16:.0f} -21','#9a3f2a',1.8) for x in range(190,284,11)];R(222,420,20,34,'#fff');R(224,422,16,32,'#c9231a');[(R(x-2,420,17,18,'#fff'),R(x,422,13,14,'#c9231a')) for x in(198,254)]
for x,y,s_ in((166,456,.8),(300,456,.8)):R(x-8,y-16,16,16,'#8d5a36','rx="4"');R(x-9,y-12,18,2.4,'#3a3735');R(x-9,y-6,18,2.4,'#3a3735')
# the red dirt road between its walls
ct=lambda x:742-x*.30+14*math.sin(x*.008);hw=lambda y:17+(y-420)*.052
pts=[(x,ct(x)) for x in range(-10,921,30)];P('M'+'L'.join(f'{x} {y-hw(y):.0f}' for x,y in pts)+'L'+'L'.join(f'{x} {y+hw(y):.0f}' for x,y in reversed(pts))+'Z','#b5603f')
L('M'+'L'.join(f'{x} {y-hw(y)*.3:.0f}' for x,y in pts),'#9a4c32',4,'opacity=".7"');L('M'+'L'.join(f'{x} {y+hw(y)*.4:.0f}' for x,y in pts),'#9a4c32',4,'opacity=".7"');L('M'+'L'.join(f'{x} {y+hw(y)*.05:.0f}' for x,y in pts),'#cf8460',5,'opacity=".7"')
for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
    for sg in(-1,1):
        if sg<0 and 556<x0<700:continue
        wl(x0,y0+sg*(hw(y0)+4),x1,y1+sg*(hw(y1)+4),.2+(y0-250)/650,.2+(y1-250)/650,14)
# ---- the round yard and the windmill
E(690,566,196,66,'#3a3533');E(690,560,184,58,'#6a605a');E(690,556,176,52,'#7d726a')
for i in range(74):
    t=math.pi*(1.02+i/73*.96);x,y=690+186*math.cos(t),560+60*math.sin(t);[E(x+r.uniform(-2,2),y-j*6-3,7,5,r.choice(ST)) for j in range(3)]
G(690,566,1.62)
E(8,2,50,12,'#000','opacity=".28"');P('M-37 0L-31 -44H31L37 0Q0 14 -37 0Z','#6b645f');[E(x,y,5.4,3.6,r.choice(ST)) for y in range(-40,6,7) for x in range(-32+(y%2)*4,34,9)];P('M-37 0L-31 -44H-16L-18 8Q-30 5 -37 0Z','#000','opacity=".2"')
P('M-31 -42L-28 -88H28L31 -42Q0 -34 -31 -42Z','#d9281f');P('M-31 -42L-28 -88H-12L-13 -37Q-24 -39 -31 -42Z','#a81a14');[L(f'M{x*.9} -87L{x} -39','#a81a14',1.2) for x in(-6,2,10,18,25)]
P('M-31 -86Q0 -76 31 -86L4 -122Q0 -126 -4 -122Z','#e0362b');P('M-31 -86Q-22 -82 -12 -81L-2 -124L-4 -122Z','#a81a14');L('M-31 -86Q0 -76 31 -86','#8a1410',2);C(0,-125,3,'#8a1410')
R(12,-74,22,32,'#c9231a');R(16,-70,14,28,'#5a1a16');P('M9 -76L36 -80L38 -73L10 -70Z','#e0362b');P('M12 -44H44V-39H12Z','#e0362b')
P('M36 -42L62 10H71L45 -42Z','#e0362b');[L(f'M{38+i*4.600} {-36+i*8.200}h9','#7a1410',2.2) for i in range(6)];L('M45 -58L72 -8M45 -58V-42M72 -8V8M58 -34v14','#e0362b',2.4);L('M36 -60H46','#e0362b',2.4)
L('M-26 -92L0 -98','#5a3a28',4)
G(-26,-94,1,1,12);[(L(f'M0 0V{-46}','#fff',3.2),R(-7,-46,9,34,'#fff'),[L(f'M-7 {-44+i*6}h9','#c9c2b8',1) for i in range(6)],A('<g transform="rotate(90)">')) for _ in range(4)];[Z() for _ in range(4)];C(0,0,4.4,'#5a3a28');Z();Z()
for i in range(74):
    t=math.pi*(.02+i/73*.96);x,y=690+190*math.cos(t),562+64*math.sin(t)
    if 24<i<34:continue
    [E(x+r.uniform(-2,2),y-j*7,8.4,6,r.choice(ST)) for j in range(3)]
person(604,592,64,'#2f6a8f','#3a3a44',neck='#e0a83a',hat='flat');person(632,596,58,'#8a4a6f','#4a3a4a','#8a5a2c',SKIN[0],skirt=True,neck='#fff6e2')
# pickers among the pens, a cart with grapes on the road
for x,y,h,c,n,hh,ap in((352,452,54,'#c9452f','#fff6e2','flat',None),(396,448,50,'#e0a83a','#2f6a8f','wool',None),(108,500,58,'#3f6f9a','#c9452f','straw',None),(208,520,60,'#8a4a6f','#e8b23a','wool',None),(486,424,42,'#2f7a5a','#e8b23a','straw',None),(452,470,54,'#f3ead6','#c9452f','flat',None)):person(x,y,h,c,'#3a3a44',neck=n,hat=hh,arms=[(HOLD,None),(FW,None)])
for x,y,q in((150,506,.36),(420,456,.3),(250,524,.36)):G(x,y,q);P('M-35 -34H35L26 0H-26Z','#c98f4a');[C(-26+i*7,-37-(i%2)*6,7,'#cfd05a') for i in range(8)];Z()
G(356,628,.8);P('M-58 -44H40L34 -14H-52Z','#3f7a9a');R(-58,-46,100,7,'#5f9aba');[C(-50+i*7.4,-50-(i%3)*5,6.4,r.choice(('#b5b83a','#cfd05a','#dfe07a'))) for i in range(12)];L('M40 -26L78 -34','#5a4030',5);[(C(x,-6,14,'#2b2b30'),C(x,-6,6,'#b9b4a8')) for x in(-34,18)];Z()
cow(446,630,.46,'#8a5432',1);person(300,650,76,'#a5452f','#3a3a44','#b9b4ad',SKIN[1],hat='flat',neck='#e8b23a')
# ---- harvest in front
def gbasket(x,y,s):
    G(x,y,s);E(3,2,40,8,'#000','opacity=".22"');[C(r.uniform(-28,28),-34-r.uniform(0,15),5.8,r.choice(('#b5b83a','#cfd05a','#dfe07a','#a3a838'))) for _ in range(44)];P('M-35 -34H35L26 0H-26Z','#b5803f');[L(f'M{-33+i*2} {-26+i*8}H{33-i*2}','#85562c',2.2) for i in range(4)];[L(f'M{-26+i*13} -34L{-20+i*10} 0','#d9a55f',2) for i in range(5)];R(-37,-38,74,7,'#9a6a35','rx="3"');Z()
person(168,898,196,'#c9452f','#4a4a5a','#6b4a34',SKIN[0],skirt=True,apron='#f3ead6',scarf='#2f6a8f',arms=[(DN,None),(FW,None)]);gbasket(262,898,1.25);L('M232 772L238 786','#5a7a35',3);grapes(236,828,.62,('#8f9a3a','#b5b83a','#dfe07a'),False)
person(350,892,190,'#5a6f4a','#4a3a30','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',beard='#d8d4cc',arms=[(HOLD,None),(DNR,None)]);gbasket(454,892,1.05)
person(46,790,110,'#3f6f9a','#3a3a44','#4a3426',SKIN[1],hat='wool',hatc='#e8b23a',neck='#fff6e2',arms=[(HOLD,None),(HOLDR,None)]);gbasket(46,744,.66)
person(612,846,140,'#2f6a5f','#4a3a4a','#4a3426',SKIN[2],hat='wool',hatc='#d9762f',neck='#e8b23a',arms=[(DN,None),(FW,None)]);gbasket(690,850,.95);robin(806,808,1.15,-1)
dog(540,896,.62,'#c98f4a','#7a4a2c');starlings(240,96,16,34,18,5)
