# from the photos: the old coverlet of golden linen with the pink-beige border, hung with black clips in front of a brick wall; vase with red edge, scrolls, pomegranates, grapes, dark pine cones in silk; an embroiderer at her frame by the autumn window
skyf('fall',315,40);GR='none';SK=0;FALL=False
def rubble(ps,cs,seed=1,row=11,mortar='#5f4a35',sk=0):
    """rubble wall of small rounded stones inside the outline ps; sk leans the rows"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';P(d,mortar);A(f'<clipPath id="u{k}"><path d="{d}"/></clipPath><g clip-path="url(#u{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps];b=min(ys)-abs(sk)*(max(xs)-min(xs))-6
    while b<max(ys)+abs(sk)*(max(xs)-min(xs))+6:
        h=row*r.uniform(.8,1.25);a=min(xs)-r.uniform(0,14)
        while a<max(xs):w=row*r.uniform(1.1,2.5);R(a,b+(a-xs[0])*sk,w-1.8,h-1.8,r.choice(cs),f'rx="{row*.32:.1f}"');a+=w
        b+=h
    Z()
def lerp(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def troof(a,b,c,d,n=12,m=5,cs=('#cf5f3a','#d9703f','#c2502f','#e08a58'),ln='#8f3a22',seed=1):
    """tiled roof: ridge a-b, eaves d-c"""
    r=random.Random(seed);poly((a,b,c,d),cs[0])
    for i in range(n):
        for j in range(m):
            p=lerp(lerp(a,b,i/n),lerp(d,c,i/n),j/m);q=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),j/m);s=lerp(lerp(a,b,(i+1)/n),lerp(d,c,(i+1)/n),(j+1)/m);t=lerp(lerp(a,b,i/n),lerp(d,c,i/n),(j+1)/m)
            P(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{s[0]:.1f} {s[1]:.1f}L{t[0]:.1f} {t[1]:.1f}Z',r.choice(cs));L(f'M{t[0]:.1f} {t[1]:.1f}L{s[0]:.1f} {s[1]:.1f}',ln,1.6,'opacity=".55"')
    for i in range(n+1):p=lerp(a,b,i/n);q=lerp(d,c,i/n);L(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}',ln,2.2,'opacity=".7"')
    L(f'M{a[0]} {a[1]}L{b[0]} {b[1]}','#e8a37a',5);L(f'M{d[0]} {d[1]}L{c[0]} {c[1]}','#7a2f1c',3)
# brick wall
R(0,0,900,900,'#7a4a3a');random.seed(2)
for j in range(48):
    for i in range(-1,15):R(i*66+(j%2)*33+1,j*18+1,63,15,pick(('#a5604a','#b56b52','#96543f','#c27a5e','#8a4c3a','#ad6850')),'rx="1.5"')
ground(812,'#b57f4c','#8a5a36');[L(f'M0 {y}H900','#6b4329',2.6,'opacity=".7"') for y in(828,850,878)];[L(f'M{x} {y}v{h}','#6b4329',2.6,'opacity=".7"') for x,y,h in((610,812,16),(720,828,22),(860,828,22),(640,850,28),(790,850,28),(700,878,22),(30,850,28),(10,828,22))];R(0,804,900,10,'#d9b184');R(0,812,900,3,'#5a3a26')
A('<defs><pattern id="hx" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="5" height="1.5" fill="#6b4a2a" opacity=".5"/></pattern><pattern id="hw" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-34)"><rect width="5" height="1.6" fill="#fff" opacity=".65"/></pattern></defs>')
def silk(d,c,h='hx',ln=None,w=1.6):P(d,c,f'stroke="{ln or "#8a6a3a"}" stroke-width="{w}" stroke-linejoin="round" stroke-opacity=".55"');P(d,f'url(#{h})')
def curve(f,w,c,h='hx',k=6,side=1,n=60,lob=.75,tip=1,ln=None):
    """a frilled acanthus leaf along the curve f(t)"""
    a=[];b=[]
    for i in range(n+1):
        t=i/n;x,y=f(t);x1,y1=f(min(1,t+.01));x0,y0=f(max(0,t-.01));q=math.hypot(x1-x0,y1-y0) or 1;nx,ny=-(y1-y0)/q*side,(x1-x0)/q*side
        p=w*(math.sin(math.pi*min(1,.12+t*.88))**.7)*(1-.35*t);u=(t*k)%1;l=1+lob*(u**1.6);a.append((x+nx*p*l,y+ny*p*l));b.append((x-nx*p*.45,y-ny*p*.45))
    silk('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in a+b[::-1])+'Z',c,h,ln)
def sp(cx,cy,r0,r1,a0,a1,sx=1,sy=1):return lambda t:(cx+(r0+(r1-r0)*t)*math.cos(a0+(a1-a0)*t)*sx,cy+(r0+(r1-r0)*t)*math.sin(a0+(a1-a0)*t)*sy)
CR,CR2='#f6eed6','#e8dcb8';TE,TE2,TE3='#2f7f6f','#4f9f8a','#8fc4ae';BL,BL2='#2c5f9a','#7fa5c9';RD='#b51f45';PE='#f0d5bd'
def rose(x,y,r,c,c2,n=6,mid='#d9b25a',h='hx'):[silk(f'M{x+r*.25*math.cos(a-.6):.1f} {y+r*.25*math.sin(a-.6):.1f}Q{x+r*1.15*math.cos(a-.55):.1f} {y+r*1.15*math.sin(a-.55):.1f} {x+r*math.cos(a):.1f} {y+r*math.sin(a):.1f}Q{x+r*1.15*math.cos(a+.55):.1f} {y+r*1.15*math.sin(a+.55):.1f} {x+r*.25*math.cos(a+.6):.1f} {y+r*.25*math.sin(a+.6):.1f}Z',(c,c2)[i%2],h) for i,a in enumerate([i_*6.283/n+.3 for i_ in range(n)])];C(x,y,r*.32,mid);C(x,y,r*.32,'url(#hx)')
def lf(x,y,s,r,c,h='hx'):G(x,y,s,1,r);silk('M0 0Q12 -18 40 -4Q20 14 0 0Z',c,h);L('M2 0L34 -3','#fff',1.4,'opacity=".7"');Z()
def acl(x,y,s,r,c=TE,c2=TE2):
    """the jagged teal leaf"""
    G(x,y,s,1,r);silk('M0 0L-8 -14L-24 -12L-18 -24L-34 -30L-18 -36L-22 -50L-8 -42L0 -58L8 -42L22 -50L18 -36L34 -30L18 -24L24 -12L8 -14Z',c,'hw');L('M0 -2V-46M0 -14L-18 -26M0 -14L18 -26M0 -26L-12 -40M0 -26L12 -40',c2,2.6);Z()
def jug(x,y,s,c):G(x,y,s);E(2,1,24,5,'#000','opacity=".2"');P('M-13 0Q-28 -26 -10 -46V-62H10V-46Q28 -26 13 0Z',c);P('M-13 0Q-28 -26 -10 -46V-62H-3V-46Q-16 -26 -5 0Z','#000','opacity=".18"');R(-13,-66,26,6,'#8fb6cf');L('M-19 -24Q0 -16 19 -24','#d5e6ef',3);Z()
# ---- the coverlet: border cloth, hanging in soft folds
OUT='M34 40Q100 52 160 42T310 46T460 42T586 38Q592 300 590 560Q596 760 612 862Q470 878 310 868T10 866Q26 740 30 560Q28 300 34 40Z'
P(OUT,'#000','opacity=".28" transform="translate(9 10)"');P(OUT,'#cfa489');k=len(o);A(f'<clipPath id="cv{k}"><path d="{OUT}"/></clipPath><g clip-path="url(#cv{k})">');[L(f'M{x} 36V872','#b98a70',1.3,'opacity=".4"') for x in range(14,620,7)];[L(f'M10 {y}H612','#ecd0bd',1.3,'opacity=".4"') for y in range(40,872,7)]
# cream scrolls all along the border
def loop(x,y,r,a,d,kind,sc=1):
    curve(sp(x,y,r,r*.42,a,a+d*4.3),r*.24,CR,'hx',7,-d,ln='#b59468');curve(sp(x,y,r*1.02,r*1.28,a,a-d*1.0),r*.16,CR2,'hx',4,d,ln='#b59468')
    if kind==0:rose(x,y,r*.44,CR,'#fffaf0',6,'#e8d5a5')
    elif kind==1:silk(f'M{x-r*.3} {y+r*.2}Q{x-r*.44} {y-r*.36} {x} {y-r*.5}Q{x+r*.44} {y-r*.36} {x+r*.3} {y+r*.2}Q{x} {y+r*.44} {x-r*.3} {y+r*.2}Z','#fffaf0',ln='#b59468');[L(f'M{x+q*r*.16:.1f} {y-r*.38:.1f}V{y+r*.24:.1f}','#c9a878',2) for q in(-1,0,1)];[lf(x+q*r*.2,y+r*.3,r*.014,90-q*40,CR) for q in(-1,1)]
    elif kind==2:[lf(x,y,r*.016,q,CR if q%2 else '#fffaf0') for q in(-150,-91,-30,60,121)];C(x,y,r*.13,'#e8d5a5')
    else:acl(x,y+r*.42,r*.0155,0,'#fffaf0','#c9a878')
for i,x in enumerate((92,194,300,408,522)):loop(x,90+(i%2)*3,(37,33,37,33,37)[i],(.6,2.6)[i%2],(1,-1)[i%2],(0,1,2,0,3)[i])
for i,(x,r) in enumerate(((66,33),(196,44),(330,30),(436,40),(544,33))):loop(x,(826,822,836,820,826)[i],r,(3.6,1.2,5.6,.4,5.6)[i],(-1,1)[i%2],(2,0,3,1,0)[i])
[lf(x,y,1.1,a,c) for x,y,a,c in((120,806,70,CR),(252,850,-60,'#fffaf0'),(262,806,20,CR),(376,800,60,CR),(380,846,-30,'#fffaf0'),(490,846,-70,CR))];[C(x,y,6,'#fffaf0') for x,y in((130,846),(280,846),(374,826),(488,800))]
def link(x,y0,y1,d,seed):
    r=random.Random(seed);curve(lambda t:(x+d*30*math.sin(t*3.1),y0+(y1-y0)*t),11,CR2,'hx',5,d,ln='#b59468');m=(y0+y1)/2;[lf(x+d*10,m+q,.95,a,c) for q,a,c in((-12,-60 if d>0 else 240,CR),(14,30 if d>0 else 150,'#fffaf0'),(4,200 if d>0 else -20,CR))];C(x-d*22,m+r.uniform(-10,10),6,'#fffaf0');C(x-d*30,m+r.uniform(8,22),4.500,CR)
for i,(y,r,k_) in enumerate(((176,40,0),(322,50,3),(470,46,2),(664,42,1))):
    if i<3:link(82,(248,398,576)[i]-26,(248,398,576)[i]+(22,30,50)[i],(1,1,-1)[i],i)
    loop(82+(4,-3,0,3)[i],y,r,(1.2,4.2,.4,3)[i],(1,-1)[i%2],k_)
for i,(y,r,k_) in enumerate(((172,38,2),(316,46,3),(480,40,0),(622,46,1),(748,36,2))):
    if i<4:link(541,(244,402,552,690)[i]-26,(244,402,552,690)[i]+30,(-1,1,-1,1)[i],i+9)
    loop(541+(-3,3,0,-3,2)[i],y,r,(5.2,2.2,4,.8,2.6)[i],(-1,1)[i%2],k_)
Z()
# ---- golden middle panel
PX0,PX1,PY0,PY1=128,492,134,782;R(PX0,PY0,PX1-PX0,PY1-PY0,'#c9a044');[L(f'M{x} {PY0}V{PY1}','#b58a35',1.2,'opacity=".55"') for x in range(PX0,PX1,6)];[L(f'M{PX0} {y}H{PX1}','#e0bf6a',1.2,'opacity=".5"') for y in range(PY0,PY1,6)];R(PX0,PY0,PX1-PX0,PY1-PY0,'none','stroke="#a5803a" stroke-width="3"');[R(x,PY0,26,PY1-PY0,'#fff','opacity=".07"') for x in(170,300,420)]
def st(d,c,w=6,h=None):L(d,c,w);L(d,'#fff',w*.35,'stroke-dasharray="3 4" opacity=".55"')
def half(gc,gr,pomc):
    """left half; the right half is its mirror image. axis at x=0, photo units"""
    # upper scrolls: jagged leaves, pine cone in its ring, grapes in theirs
    st('M-118 60Q-96 40 -112 14',TE2,5);curve(sp(-56,52,46,34,2.4,2.4+4.6),8,CR,'hx',8,-1,ln=BL);acl(-122,58,.78,-18);acl(-140,88,.5,-46)
    G(-52,54,1,1,24);silk('M-24 0Q-18 -22 6 -20Q26 -14 28 0Q24 14 4 20Q-18 20 -24 0Z','#3a2a2a');[L(f'M{-18+i*9} {-12+abs(i-2)*-1}q5 6 0 12q5 6 0 12','#e8dcc0',1.6) for i in range(5)];Z()
    curve(sp(-122,122,44,36,3.5,.3),8,CR,'hx',8,1,ln=BL2)
    for j,n in enumerate((4,5,4,3,2,1)):
        for i in range(n):C(-122+(i-(n-1)/2)*9.500,96+j*8.500,5,gc[(i+j)%3]);C(-123+(i-(n-1)/2)*9.500,94.500+j*8.500,1.700,'#fff','opacity=".8"')
    lf(-122,92,.6,-120,TE2,'hw');lf(-122,92,.6,-50,TE,'hw');st('M-86 132Q-70 118 -60 128T-74 140T-62 112',CR,4)
    # the two stems in S with teal and blue leaves, pomegranates
    curve(lambda t:(-18-74*t**1.9,96+(150*t)-28*t**4),7,TE2,'hw',9,1,ln=TE);curve(lambda t:(-20-10*math.sin(t*3),100+90*t),5,TE3,'hw',5,-1,ln=TE);acl(-94,238,.52,-150,BL,BL2)
    G(-72,170,1);[silk(f'M0 26Q{a} 14 {a*1.1:.0f} -6Q{a*.8:.0f} -24 {a*.3:.0f} -26Q{a*.3:.0f} 0 0 26Z',c) for a,c in((-30,CR),(30,CR),(-18,PE),(18,PE))];silk('M-7 20Q-12 -10 0 -24Q12 -10 7 20Q0 28 -7 20Z',pomc,'hw');C(0,28,6,BL);[L(f'M{a} -24l{a*.5} -9','#8a6a3a',2.6) for a in(-7,0,7)];Z()
    # columbine at the side
    G(-128,206,1);[silk(f'M0 0Q{a-9} {b*.5} {a} {b}Q{a+11} {b*.5} 0 0Z',c) for a,b,c in((-26,-22,CR),(26,-24,CR),(0,-40,CR),(-30,16,PE),(28,18,PE))];silk('M-10 0H10L6 22H-6Z',CR2);[C(a,b,5,c) for a,b,c in((-9,-20,BL2),(9,-22,BL2),(0,-30,TE2),(0,26,BL),(-9,22,TE),(9,22,TE))];Z();st('M-128 232Q-146 268 -122 278T-88 296',TE2,5);rose(-134,310,20,PE,'#f7e6d6',5,'#a5764a');lf(-104,282,.7,30,TE3,'hw')
    # the great cream C with curling leaves
    curve(sp(-64,294,50,34,.2,-5.0),10,CR,'hx',10,1,ln='#a5925a');[lf(-64,296,.95,a,c) for a,c in((-160,CR),(-100,'#fffaf0'),(-40,CR),(150,CR2))];C(-64,296,6,'#d9b25a')
    # teal buds
    st('M-84 342Q-60 366 -40 350',TE,4.500);G(-40,350,1,1,-14);silk('M-24 0Q-14 -18 10 -14L24 -4L16 0L24 8L8 14Q-14 16 -24 0Z',TE2,'hw');L('M-16 0H12M-10 -6L8 -8M-10 6L8 8',TE,2);Z();lf(-88,340,.95,-140,TE,'hw');acl(-116,392,.62,-30,TE,TE2);lf(-60,384,.55,30,PE)
    # blue-black scroll with a pod
    curve(sp(-92,438,54,30,-1.2,-1.2-4.6),8,'#4a4a6a','hw',9,1,ln='#2b2b40');curve(sp(-84,430,64,58,-1.3,-.1),7,BL2,'hw',5,1,ln=BL);G(-98,446,1,1,-30);silk('M-24 0Q-10 -20 24 -6Q14 18 -10 16Z',CR);silk('M-24 0Q-10 -6 24 -6Q8 4 -24 0Z',PE);Z();lf(-104,424,.8,-70,TE2,'hw');C(-44,440,5,PE);C(-34,420,4.500,PE)
    # cream ring with the blue shell flower
    curve(sp(-92,546,54,44,-.7,-.7-5.0),8,CR,'hx',9,1,ln='#a5925a');G(-90,552,1);[silk(f'M0 -8L{30*math.cos(a-.16):.1f} {-8+34*math.sin(a-.16):.1f}Q{37*math.cos(a):.1f} {-8+41*math.sin(a):.1f} {30*math.cos(a+.16):.1f} {-8+34*math.sin(a+.16):.1f}Z',(BL2,'#dfe8ee')[i%2]) for i,a in enumerate([.2+i*.39 for i in range(8)])];silk('M-8 -8Q-26 -30 -34 -20Q-24 -10 -8 -4ZM8 -8Q26 -30 34 -20Q24 -10 8 -4ZM-6 -10Q0 -34 6 -10Z',CR);Z();lf(-134,498,1,-10,BL2,'hw')
    # bottom scrolls
    curve(lambda t:(-14-138*t+0*t,636-58*math.sin(t*3.0)*(.55+.45*t)),8,BL2,'hw',9,1,ln=BL);curve(sp(-112,600,34,20,2.6,2.6-4.4),7,CR,'hx',7,1,ln='#a5925a');lf(-70,630,.9,170,CR);[(L(f'M-22 636Q{a*.6:.0f} {b+26} {a} {b}',TE2,2.600),C(a,b,5.500,c),C(a,b,2.200,'#f4e3b0')) for a,b,c in((-54,588,RD),(-34,582,PE),(-66,606,PE))]
CXA=310
def GG_(f):A(f'<g transform="translate({CXA} {PY0+8}) scale({1.07*f} .985)">')
GG_(1);half(('#8a2f6a','#b5457a','#6a3f8a'),None,RD);Z();GG_(-1);half(('#c9b3a5','#e6d5c5','#b5697a'),None,'#c94a6a');Z()
GG_(1)
silk('M0 78Q-6 92 -14 108Q-18 128 0 130Q18 128 14 108Q6 92 0 78Z',CR);L('M0 78V68',TE2,4)
silk('M0 240Q-40 226 -78 222Q-60 246 -34 246Q-30 268 -12 262L0 284L12 262Q30 268 34 246Q60 246 78 222Q40 226 0 240Z',PE);silk('M0 232Q-14 214 0 204Q14 214 0 232Z',CR);[L(f'M0 238Q{a*.5:.0f} 244 {a} {b}','#7a5a6a',2) for a,b in((-46,238),(46,238),(-20,256),(20,256),(0,274))]
[C((i-(n-1)/2)*8,392+j*8.500,4.600,(RD,'#8a2f5a')[(i+j)%2]) for j,n in enumerate((2,3,4,5,5,4)) for i in range(n)]
[silk(f'M0 470Q{a*.4:.0f} {b+16} {a} {b}Q{a*.9:.0f} {b+22} 0 470Z',c,'hw') for a,b,c in((-38,446,CR),(38,446,CR),(-26,434,TE3),(26,434,TE3),(-10,430,CR),(10,430,CR))]
silk('M-32 466H32Q28 482 14 488Q8 516 14 534Q34 536 30 552Q18 562 0 560Q-18 562 -30 552Q-34 536 -14 534Q-8 516 -14 488Q-28 482 -32 466Z',CR);L('M-32 466H32Q28 482 14 488Q8 516 14 534Q34 536 30 552Q18 562 0 560Q-18 562 -30 552Q-34 536 -14 534Q-8 516 -14 488Q-28 482 -32 466Z',RD,5);C(0,546,8,BL2);C(0,546,3.500,CR)
[silk(f'M0 566Q{a} 572 {a} 588Q{a*.7:.0f} 600 0 604Q{a*.3:.0f} 584 0 566Z',c,'hw') for a,c in((-24,TE),(24,TE),(-14,TE3),(14,TE3))];silk('M-6 604H6L2 640H-2Z','#7a5a35');[L(f'M-4 {q}h8','#e8d5a5',1.600) for q in(610,617,624)];Z()
# rail and clips
R(0,20,622,9,'#8f959b');R(0,20,622,3,'#d3d8dc')
for x in(70,228,392,552):P(f'M{x-22} 24H{x+22}L{x+18} 56H{x-18}Z','#23232b');R(x-20,50,40,7,'#3f3f4a');L(f'M{x-8} 26q-6 -20 8 -20t8 20','#3f3f4a',4);R(x-16,28,32,3,'#5a5a66')
# ---- the window with the autumn outside, and the embroiderer
R(646,20,240,292,'#d9c3a0');R(656,30,220,268,'#8a5a36');k=len(o);A(f'<clipPath id="wd{k}"><rect x="668" y="42" width="196" height="244"/></clipPath><g clip-path="url(#wd{k})">');R(668,42,196,244,'#9cc9e4');R(668,120,196,90,'#ffe3b5','opacity=".7"');lowsun(720,92,22);fc(824,76,.36);P('M668 214Q740 190 864 206V290H668Z','#a5a04a');cot(676,222,44,32,'#fffdf6','#d0613c');ft(748,262,1,'orange');ft(834,254,.92,'gold');ft(700,276,.7,'red');[leaf(x,y,.9) for x,y in((776,120),(800,150),(846,136),(690,150),(764,280),(820,276))];Z();R(762,42,9,244,'#8a5a36');R(668,158,196,8,'#8a5a36');R(638,300,256,14,'#efe0c4');R(638,312,256,5,'#a58a62')
pot(684,300,.62,('#c9452f','#e8812b'));def_=0
G(836,300,1);[(R(-30+i*22,-26,17,26,c,'rx="3"'),R(-31+i*22,-29,19,5,'#d9ab74'),R(-31+i*22,-3,19,5,'#d9ab74'),[L(f'M{-30+i*22} {-21+j*5}h17','#fff',1.2,'opacity=".5"') for j in range(4)]) for i,c in enumerate((RD,TE,BL2))];Z()
# lamp and finished cushion on the wall
G(668,392,1);R(-26,-32,56,56,'#5a3a26');R(-22,-28,48,48,'#f6eed6');rose(2,-4,17,RD,'#d9627a',6);[lf(2,-4,.6,a,TE2,'hw') for a in(35,145,215,325)];Z()
G(850,392,1);R(-26,-32,54,56,'#5a3a26');R(-22,-28,46,48,'#c9a044');acl(1,18,.72,0,TE,TE2);Z()
# chair, woman with glasses, frame with the work under way
R(706,470,96,12,'#6b4329');[R(x,470,9,200,'#6b4329') for x in(702,797)];[L(f'M{x} 482V600','#8a5a36',5) for x in(726,750,774)]
P('M698 640L672 846H834L806 640Z','#4a3a55');P('M698 640L672 846H712L726 640Z','#000','opacity=".16"');E(724,850,22,9,'#2b2320');E(784,850,22,9,'#2b2320')
person(752,872,440,'#8a3f55','#4a3a55','#b9b4ad',SKIN[0],skirt=True,long=True,bun=True,neck='#e8b23a',arms=[('M-18 -108Q-40 -96 -20 -78',None),('M18 -108Q42 -100 26 -80',None)]);G(752,872,440/150);[C(a,-137,5,'none','stroke="#5a4a40" stroke-width="1.3"') for a in(-5.500,6)];L('M-.5 -137h1.500','#5a4a40',1.300);P('M-22 -104Q-26 -116 -12 -121L-6 -112Q-16 -104 -14 -88ZM22 -104Q26 -116 12 -121L6 -112Q16 -104 14 -88Z','#d9c3a0');Z()
poly(((628,664),(876,664),(898,752),(606,752)),'#8a5a36');poly(((642,672),(862,672),(880,742),(624,742)),'#fbf5e6');k=len(o);A(f'<clipPath id="fr{k}"><path d="M642 672H862L880 742H624Z"/></clipPath><g clip-path="url(#fr{k})">');[L(f'M610 {y}H890','#e6dabb',1.2) for y in range(674,744,6)]
st('M700 742Q704 712 740 706T800 690',TE2,5);curve(sp(676,712,26,14,.4,-4),5,BL2,'hw',7,1,ln=BL);rose(740,704,21,RD,'#e8839a',6);lf(716,716,.8,160,TE,'hw');lf(766,700,.8,20,TE2,'hw');rose(812,694,14,'#e8b23a','#f4d27a',5,'#a5602a');lf(792,712,.7,60,TE3,'hw');L('M824 700Q846 692 856 706','#9a8f7a',2.4,'stroke-dasharray="4 4"');L('M826 716Q844 726 862 716','#9a8f7a',2.4,'stroke-dasharray="4 4"');Z()
poly(((606,752),(898,752),(898,764),(606,764)),'#6b4329');[(poly(((x,764),(x+16,764),(x+16+d,884),(x+d,884)),'#7a4a2c')) for x,d in((618,-8),(870,8))];L('M622 840H884','#7a4a2c',9)
for x,y in((690,664),(832,664)):C(x,y-4,14,SKIN[0]);L(f'M{x-9} {y}l-5 12M{x-2} {y+3}l-2 13M{x+6} {y+2}l2 12',SKIN[0],6)
L('M828 678L806 690','#cfd6d9',2.6);L('M806 690Q776 640 812 694',RD,1.8)
# silk in the basket, thread balls, the cat, chestnuts
G(664,892,1.15);E(0,2,44,7,'#000','opacity=".2"');[C(a,b,13,c) for a,b,c in((-24,-34,RD),(-4,-42,'#e8b23a'),(18,-36,TE),(30,-28,BL),(-10,-28,'#d9627a'))];[L(f'M{a-9} {b-3}q9 -7 18 0M{a-10} {b+3}q10 -7 20 0','#fff',1.4,'opacity=".55"') for a,b in((-24,-34),(-4,-42),(18,-36),(30,-28))];P('M-38 -26H40L32 2H-30Z','#c08a4a');[L(f'M{-36+q*2.2} {-19+q*7}H{38-q*2.2}','#8d5a30',2.2) for q in range(3)];R(-40,-29,82,6,'#a5703a','rx="3"');Z()
basket(322,898,.95,'chestnuts');[L(d,'#6d4c38',4) for d in('M44 800Q40 700 16 610','M48 800Q56 690 62 590','M52 800Q70 720 104 650','M44 780Q30 720 6 690')];[leaf(x,y,1.5,c,a,'oak' if j%2 else 'maple') for j,(x,y,c,a) in enumerate(((14,606,'#d9822b',-20),(30,650,'#e8b23a',-40),(4,650,'#c9553a',-60),(62,584,'#c9553a',5),(44,618,'#f0c14b',-20),(74,630,'#d9822b',30),(106,642,'#e8b23a',40),(84,680,'#c9553a',60),(60,690,'#d9822b',10),(6,690,'#b5452f',-50),(28,716,'#e8b23a',-30),(86,722,'#b5452f',50),(56,744,'#f0c14b',0)))];jug(48,890,1.5,'#3f6f8f');cat(828,892,1.05,'#8d8a90','#6a6870');C(752,884,13,RD);[L(f'M742 {880+q*4}q10 -6 20 0','#f0a5b5',1.6) for q in(0,1,2)];L('M764 888Q790 898 806 886','#b51f45',2.4)
