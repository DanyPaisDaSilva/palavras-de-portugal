# from the photos: olive harvest by hand; pale grey and beige cloths laid over each other under the trees, long poles up into the crowns, a ladder at the trunk; old gnarled trees far apart on green grass, hill covered with olive trees, cloudy sky, as in the old groves near Sousel and Campo Maior
skyf('mist',691,400);GR='grass';SK=2;FALL=False
def cl(x,y,w,h,a='#f4f1ea',b='#b9c4cd'):
    r=random.Random(int(x*7+y));n=int(w/26);R(x-w*.47,y+h*.1,w*.94,h*.46,b,f'rx="{h*.2:.0f}"')
    for i in range(n):t=(i+.5)/n;k=math.sin(math.pi*t)**.6;C(x+w*(t-.5),y+h*.16,h*(.24+.38*k)*r.uniform(.85,1.1),b)
    R(x-w*.45,y,w*.92,h*.34,a,f'rx="{h*.17:.0f}"')
    for i in range(n):t=(i+.5)/n;k=math.sin(math.pi*t)**.6;C(x+w*(t-.5)+4,y-h*.02,h*(.2+.38*k)*r.uniform(.85,1.1),a)
cl(150,40,300,64,'#dde2e6','#a3b2be');cl(700,30,360,60,'#e6e8e8','#a9b7c2');cl(430,96,240,56,'#f8f4ea','#b9c5cd');cl(50,130,170,44,'#eef0ee','#b0bdc7');cl(866,120,160,46,'#f3f1ea','#b5c1ca');lowsun(560,64,26)
starlings(300,60,40,54,22,4);vee(692,56,1.35,9,'#4a5a6e');birds((470,166,1.2),(500,190,1),(446,196,.9),(600,150,1.1));cl(712,176,176,44,'#f8f4ea','#b0bdc7');birds((400,30,1.1),(430,48,.9))
OL=('#4d6350','#63795f','#7f9678','#a3b799','#c3d1b5');OD=('#46583f','#556b4c','#6b8260')
# hill covered with olive trees, white houses at its foot
P('M0 300Q200 262 420 270Q640 282 760 260Q840 250 900 244V420H0Z','#8a8f4f')
for i in range(420):
    x=rnd(0,900);y0=300-34*math.sin(math.pi*min(1,x/620))-(max(0,x-620)*.16);y=y0+rnd(6,84);C(x,y,rnd(5,8.5)*(1+(y-y0)/160),pick(OD+OL[1:3]));
P('M0 372Q300 352 560 364T900 350V600H0Z','#a0a54f');random.seed(5);[cot(x,y,w,20,pick(('#fff','#fffaf0')),'#cf5a3a') for x,y,w in((452,372,30),(484,376,26),(512,370,34),(548,376,26),(430,378,22))];cyp(580,376,40);smoke(500,346,50,12,.6)
GP('M0 384Q300 366 560 378T900 364V900H0Z','#a3a850','#747f34')
P('M900 398Q780 410 640 462Q520 510 480 650L640 650Q650 520 900 436Z','#c4683a');[P(d,'none','stroke="#e0935f" stroke-width="6"') for d in('M900 408Q780 424 650 482Q560 530 520 650','M900 426Q780 446 670 512Q620 560 604 650')]
def sol(x,y,s,seed):
    r=random.Random(seed);E(x+8*s,y,52*s,9*s,'#56662c','opacity=".55"');P(f'M{x-13*s} {y}Q{x-2*s} {y-18*s} {x-9*s} {y-36*s}L{x-26*s} {y-54*s}L{x-18*s} {y-60*s}L{x} {y-42*s}L{x+16*s} {y-62*s}L{x+24*s} {y-55*s}L{x+9*s} {y-34*s}Q{x+4*s} {y-16*s} {x+15*s} {y}Z','#4f4238')
    for q,n,k in((OL[0],20,16),(OL[1],18,14),(OL[2],14,11),(OL[3],9,7)):
        for _ in range(n):a=r.uniform(0,6.28);d=math.sqrt(r.random());C(x+50*s*d*math.cos(a)+(3*s if k<16 else 0),y-78*s+34*s*d*math.sin(a)-(5*s if k<14 else 0),k*s*r.uniform(.7,1.1),q)
    for _ in range(int(20*s)+6):a=r.uniform(0,6.28);d=math.sqrt(r.random());u,v=x+58*s*d*math.cos(a),y-80*s+40*s*d*math.sin(a);L(f'M{u:.0f} {v:.0f}l{r.uniform(-8,8)*s:.1f} {r.uniform(-9,-2)*s:.1f}',OL[4],2.2)
for x,y,s,k in((40,418,.5,1),(470,414,.46,2),(560,424,.5,3),(880,470,.62,13),(30,520,.95,7),(424,540,.8,8)):sol(x,y,s,k)
# trailer with full crates on the red track
G(572,520,.94);R(-58,-44,116,26,'#c9452f');R(-58,-44,116,7,'#e0705a');R(-58,-20,116,5,'#8f2f22');L('M-58 -24L-92 -14','#4a4a50',6);[(C(a,-8,15,'#2b2b30'),C(a,-8,6,'#c9c2b6')) for a in(-26,28)];Z();[crate(572+a,480-b,.43,'olives') for a,b in((-34,0),(2,0),(37,0),(-16,17),(20,17))]
# ---- cloths under the trees
def cloth(ps,c,fold,seed):
    r=random.Random(seed);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,'#4f5a28','transform="translate(3 7)" opacity=".5"');k=len(o);P(d,c[0]);A(f'<clipPath id="cl{k}"><path d="{d}"/></clipPath><g clip-path="url(#cl{k})">')
    for x,y,w in fold:P(f'M{x} {y}Q{x+w*.3:.0f} {y-16} {x+w*.55:.0f} {y-2}T{x+w} {y-8}Q{x+w*.7:.0f} {y+12} {x+w*.45:.0f} {y+10}T{x} {y}Z',c[1]);L(f'M{x} {y-3}Q{x+w*.3:.0f} {y-20} {x+w*.55:.0f} {y-6}T{x+w} {y-12}',c[2],3)
    Z();L(d,c[1],2.6)
GR1=('#c9cacb','#a5a8ab','#e6e7e6');BE=('#e6d6b4','#c4b088','#f7ecd2');GR2=('#b5b8ba','#8f9396','#d6d9da')
cloth([(40,640),(180,604),(420,598),(520,640),(470,720),(250,748),(80,726)],BE,((90,660,130),(260,640,160),(200,706,150),(400,676,90),(330,716,120)),1)
cloth([(470,630),(640,594),(840,600),(896,650),(860,730),(660,752),(520,722)],GR1,((520,650,140),(700,640,150),(600,706,130),(760,700,110)),2)
cloth([(20,724),(150,700),(330,716),(470,700),(620,730),(600,800),(420,836),(190,828),(50,800)],GR2,((70,752,140),(250,744,150),(130,800,130),(420,744,140),(320,800,150),(500,790,90)),3)
cloth([(560,744),(700,720),(890,716),(904,800),(800,842),(620,824)],BE,((620,760,130),(770,748,110),(690,806,140)),4)
def drops(x0,x1,y0,y1,n):
    for _ in range(n):
        x,y=rnd(x0,x1),rnd(y0,y1);q=random.random()
        if q<.72:E(x,y,4.6,3.8,pick(('#2f2538','#4a3550','#3a2c40','#5f6f35','#7a8a45')));C(x-1.4,y-1.2,1.1,'#fff','opacity=".5"')
        else:L(f'M{x:.0f} {y:.0f}l{rnd(-9,9):.0f} {rnd(-4,4):.0f}',pick(('#7f9678','#6b8260','#a3a95a')),3.6)
drops(80,480,622,730,120);drops(520,860,622,734,110);drops(80,600,736,820,80);drops(620,880,744,814,44)
# ---- the two old trees
def bigolive(x,y,s,seed,flip=1):
    r=random.Random(seed);G(x,y,s,flip);E(8,2,60,9,'#000','opacity=".22"')
    P('M-38 4Q-20 -20 -22 -48Q-34 -70 -26 -92L-70 -140L-58 -150L-18 -116Q-22 -150 -34 -178L-22 -182Q-8 -150 -2 -122L22 -176L34 -170L14 -108L62 -146L70 -136L22 -84Q30 -50 26 -26Q34 -8 48 4Q30 2 22 8Q8 -2 -4 8Q-20 0 -38 4Z','#5a493d');P('M-38 4Q-20 -20 -22 -48Q-34 -70 -26 -92L-70 -140L-58 -150L-18 -116L-12 -92Q-20 -70 -8 -50Q-2 -20 -14 2Q-26 0 -38 4Z','#3f332b')
    P('M2 -66Q12 -58 8 -38Q2 -30 -2 -44Q-4 -60 2 -66Z','#2b221d');[L(q,'#8a7564',2.6) for q in('M14 -100Q22 -66 16 -34T28 -2','M-2 -106Q-6 -84 -14 -70','M10 -20Q4 -8 8 2','M20 -84Q34 -106 52 -126')];Z()
    CR=[(-92,-168,34),(-58,-196,42),(-14,-214,48),(34,-208,46),(76,-184,40),(104,-156,28),(-112,-140,24),(-74,-150,30),(58,-150,30),(4,-172,38),(-34,-160,28),(92,-206,24),(-50,-228,28),(56,-236,26),(-104,-200,20)]
    for cx,cy,q in CR:
        for _ in range(int(q*.5)):a=r.uniform(0,6.28);d=math.sqrt(r.random())*q;C(x+flip*s*(cx+d*math.cos(a)),y+s*(cy+d*.8*math.sin(a)),s*r.uniform(6,12),r.choice(OL[:3]))
    for cx,cy,q in CR:
        for _ in range(int(q*1.25)):
            a=r.uniform(0,6.28);d=math.sqrt(r.random())*q*1.16;u=x+flip*s*(cx+d*math.cos(a));v=y+s*(cy+d*.84*math.sin(a));b=math.atan2(v-(y-150*s),u-x)+r.uniform(-.7,.7);l=r.uniform(9,16)*s;c=r.choice(OL[1:]);P(f'M{u:.1f} {v:.1f}Q{u+l*.5*math.cos(b)-3*s*math.sin(b):.1f} {v+l*.5*math.sin(b)+3*s*math.cos(b):.1f} {u+l*math.cos(b):.1f} {v+l*math.sin(b):.1f}Q{u+l*.5*math.cos(b)+3*s*math.sin(b):.1f} {v+l*.5*math.sin(b)-3*s*math.cos(b):.1f} {u:.1f} {v:.1f}Z',c)
        for _ in range(int(q*.16)+1):a=r.uniform(0,6.28);d=math.sqrt(r.random())*q;u=x+flip*s*(cx+d*math.cos(a));v=y+s*(cy+d*.8*math.sin(a));c=r.choice(('#2f2538','#4a3550','#2f2538','#6f7f3f'));E(u,v,3.8*s,5*s,c);C(u-1.2*s,v-1.8*s,1.2*s,'#fff','opacity=".55"')
bigolive(236,662,1.72,3);bigolive(712,650,1.62,9,-1)
# ladder with a picker, seen from behind
L('M318 716L286 404M372 716L322 404','#b9b4ad',7);[L(f'M{318-32*t:.0f} {716-312*t:.0f}L{372-50*t:.0f} {716-312*t:.0f}','#8f8b86',5) for t in(.07,.17,.27,.37,.47,.57,.67,.77,.87)]
back(330,634,158,'#c9452f','#3a5a80','#4a3426',SKIN[0],hat='cap',arms=[('M-18 -110Q-34 -126 -40 -152',None),('M18 -110Q32 -124 30 -150',None)]);R(306,556,0.1,.1,'#000')
# beating the branches with long poles
def beater(x,y,h,f,px,py,*a,**k):
    person(x,y,h,*a,f=f,arms=[('M-18 -110Q4 -98 26 -104',None),('M18 -110Q34 -116 40 -134',None)],**k);s=h/150;A0=(x+f*s*8,y-62*s);L(f'M{A0[0]:.0f} {A0[1]:.0f}L{px} {py}','#a5703a',6);L(f'M{A0[0]:.0f} {A0[1]:.0f}L{px} {py}','#d9a565',2);t=(A0[1]-(y-104*s))/(A0[1]-py);C(A0[0]+(px-A0[0])*t,y-104*s,6.4*s,SKIN[0]);t=(A0[1]-(y-134*s))/(A0[1]-py);C(A0[0]+(px-A0[0])*t,y-134*s,6.4*s,SKIN[0])
beater(98,770,176,1,212,300,'#2f5f7a','#4a4238','#b9b4ad',SKIN[0],hat='flat',neck='#e8b23a',beard='#d8d4cc')
beater(560,752,168,1,690,320,'#8a4a8f','#3a5a80','#7a3f22',SKIN[0],neck='#f0ead8',scarf='#e0a83a')
beater(850,772,172,-1,752,250,'#4f6a3a','#5a4a40','#2b2b33',SKIN[0],hat='wool',hatc='#c9452f',neck='#e0762f')
def crouch(x,y,s,top,leg,hair,f=1,cap=None,scarf=None,skin=None):
    """somebody kneeling and gathering olives into a heap"""
    skin=skin or SKIN[0];G(x,y,s,f);E(0,1,44,7,'#000','opacity=".2"');P('M-36 0Q-44 -20 -28 -36L-4 -40Q18 -36 16 -16L14 0Z',leg);P('M-36 0Q-44 -20 -28 -36L-18 -38Q-28 -18 -20 0Z','#000','opacity=".18"');E(-34,-3,12,5,'#3a2a20');P('M-30 -30Q-32 -68 2 -84L24 -74Q28 -46 12 -26Q-8 -20 -30 -30Z',top);P('M-30 -30Q-32 -68 2 -84L8 -82Q-14 -60 -10 -25Z','#000','opacity=".14"');L('M16 -66Q34 -46 40 -14',top,11);C(41,-10,6.5,skin);L('M4 -60Q18 -36 26 -12',top,11);C(27,-8,6.5,skin)
    R(12,-88,10,12,skin,'transform="rotate(20 17 -82)"');C(26,-96,14,skin);C(27,-95,1.7,'#2b2320');C(36,-94,1.7,'#2b2320');L('M27 -88Q32 -85 37 -88','#9c4a3a',1.8);P('M12 -92Q8 -112 26 -112Q42 -111 41 -98Q32 -105 22 -103Q17 -98 12 -92Z',hair)
    if scarf:P('M10 -84Q4 -114 26 -114Q44 -113 43 -100Q32 -106 22 -102Q16 -94 20 -82Z',scarf);P('M10 -84L2 -74L14 -78Z',scarf)
    if cap:P('M10 -98Q9 -114 26 -114Q42 -113 41 -101Z',cap);P('M36 -104L54 -100L40 -98Z',cap)
    Z()
def heap(x,y,s):
    E(x,y,40*s,9*s,'#4a3550')
    for _ in range(int(80*s)):a=rnd(0,3.14);q=math.sqrt(random.random());u,v=x+38*s*q*math.cos(a),y-20*s*q*math.sin(a);E(u,v,4.8*s,4*s,pick(('#2f2538','#4a3550','#5f4a6a','#6f7f3f','#8a9a4a')));C(u-1.3*s,v-1.2*s,1.1*s,'#fff','opacity=".45"')
heap(470,820,1);crouch(414,830,1.2,'#d9762f','#4a4a55','#4a3426',scarf='#2f6a8f');crouch(690,828,1.12,'#3f7a8a','#5a4a40','#b9b4ad',-1,cap='#6d5a48',skin=SKIN[1]);heap(632,822,.9)
# in front: crates, bread and olive oil for the break, the dog
litter(0,900,846,896,16,1.2,('#c9b04a','#a9b03f','#d9a53f','#8f9a45'));tufts(0,900,846,896,26,('#6f8a3a','#b5a552'))
crate(60,892,1.05,'olives');crate(152,896,1.05,'olives');crate(108,852,1.05,'olives');dog(262,892,.92,'#d9b98a','#8a5a36');basket(352,892,.95,'olives',True)
P('M560 868L790 860L830 896L530 900Z','#fff6e6');[L(d,'#c9452f',3) for d in('M572 872L550 898','M640 868L632 898','M712 864L716 898','M548 886L818 880')];bread(608,890,.9);G(690,890,.62);P('M-18 0V-70Q-18 -92 -7 -100V-130H7V-100Q18 -92 18 -70V0Z','#b5a53a');P('M-18 0V-52H18V0Z','#d9c24a');P('M-18 0V-70Q-18 -92 -7 -100V-130H-2V-98Q-10 -90 -10 -70V0Z','#fff','opacity=".25"');R(-8,-142,16,14,'#a5703a','rx="3"');Z();G(748,888,.9);E(0,0,30,9,'#d9d2c4');E(0,-3,30,9,'#fffaf0');E(0,-4,22,6,'#c9b04a');[E(a,b,5,4,c) for a,b,c in((-10,-6,'#4a3550'),(2,-8,'#6f7f3f'),(11,-5,'#2f2538'),(-1,-3,'#8a9a4a'))];Z();robin(862,892,1.1,-1)
