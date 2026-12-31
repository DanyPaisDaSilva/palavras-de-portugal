# from the photo: the Guadiana squeezed into a narrow cleft between dark hollowed rocks, small steps of foam above, the big chute in the middle below; calm river behind, scrub hills, higher at the right with a dirt path, old stone pillar with small arches on the right bank. After the first rains: brown water full of clay, green coming back, a rainbow in the showers
skyf('rainy',855,330);GR='none';SK=2;FALL=False
r=random.Random(31)
pc(44,48,.62,'#dfe5ea','#a3b3c0')
for x,y,s,a,b in((180,54,.85,'#eef1f2','#b9c6d0'),(420,40,.8,'#dfe5ea','#a3b3c0'),(330,112,.5,'#f7f4ee','#c3ced6'),(64,150,.55,'#f7f4ee','#c3ced6'),(640,34,.7,'#e6ebee','#afbdc8')):pc(x,y,s,a,b)
[P(f'M{330-ra} 330A{ra} {ra} 0 0 1 {330+ra} 330H{330+ra-9}A{ra-9} {ra-9} 0 0 0 {330-ra+9} 330Z',c,'opacity=".6"') for ra,c in((262,'#e2604a'),(253,'#f0a040'),(244,'#f7dc5a'),(235,'#7fc06a'),(226,'#5aa5dc'),(217,'#8a6ac0'))]
rain(26,150);vee(236,190,.9,7)
# hills: low ones behind the river, the high one at the right with its path
ridge(262,12,'#7f8f5a',3,110);[C(x,264+r.uniform(-8,10),r.uniform(5,10),r.choice(('#5f7a45','#6f8a4a','#8a9a50','#a5944a'))) for x in range(0,480,12)]
P('M-10 330V214Q40 226 90 262T190 300V330Z','#6f8a4a')
GP('M150 312Q250 280 300 214Q340 160 400 144Q470 128 560 80Q640 62 730 58Q820 40 910 32V330H150Z','#8c9a50','#a59a55')
P('M300 214Q340 160 400 144Q470 128 560 80Q560 150 470 200T330 300L200 312Q270 270 300 214Z','#6f8448','opacity=".75"');P('M480 262Q640 200 900 220V330H440Z','#c4aa5c','opacity=".7"')
def scrub(n,x0,x1,f,cs):
    for x,y in sorted(((x,r.uniform(f(x)+8,300)) for x in[r.uniform(x0,x1) for _ in range(n)]),key=lambda p:p[1]):
        q=4+(y-60)*.045;c=r.choice(cs);E(x,y+q*.7,q*1.2,q*.4,'#5a5a30','opacity=".35"');[C(x+a*q,y+b*q,q*k,cc) for a,b,k,cc in((-.6,.1,.7,c[0]),(.6,.1,.75,c[0]),(0,-.3,.85,c[1]),(.25,-.5,.4,c[2]))]
hl=lambda x:300-(x-200)*.95 if x<300 else 214-(x-300)*.7 if x<400 else 144-(x-400)*.4 if x<560 else 80-(x-560)*.14
scrub(150,290,900,hl,(('#4f6a3a','#6a8548','#8aa35a'),('#4f6a3a','#6a8548','#8aa35a'),('#5f6f38','#7f8f45','#a5ad5a'),('#8a7a35','#a8963f','#cbb95a')))
P('M806 60Q826 78 850 84Q878 92 872 112Q862 132 868 156Q874 190 850 214Q826 236 790 262L826 264Q872 236 890 208Q900 170 888 140Q884 116 894 100Q890 84 858 74Q830 68 818 58Z','#d9b080');P('M850 84Q878 92 872 112Q862 132 868 156Q874 190 850 214L858 212Q880 188 874 156Q868 132 878 112Q884 94 858 82Z','#a5764a','opacity=".6"')
[ft(x,y,s,h) for x,y,s,h in((250,316,.42,'gold'),(286,312,.36,'orange'),(560,292,.4,'gold'),(596,298,.34,'red'),(100,312,.4,'gold'),(134,316,.32,'orange'),(34,314,.44,'lime'))];olive(690,64,.32)
# calm water upstream, weir wall, pillar with the little arches
GP('M120 308Q300 300 470 304Q440 330 452 356Q470 380 440 400H290Q250 350 120 330Z','#b9a982','#a58c62');[L(f'M{x} {y}q10 -5 20 0t20 0',c,2.4,'opacity=".8"') for x,y,c in((190,316,'#e6dcc0'),(270,322,'#e6dcc0'),(350,316,'#d9cba6'),(400,330,'#e6dcc0'),(320,340,'#efe6cf'))]
R(334,294,90,14,'#a58a72');R(334,294,90,4,'#cbb097')
G(470,282,1);R(-9,-86,16,88,'#a07a62');R(-9,-86,6,88,'#7a5846');[R(-9,-80+i*12,16,2.4,'#7a5846') for i in range(7)];R(-11,-90,20,6,'#c9a58c');L('M8 -74H92M10 -72Q20 -70 24 -50M44 -50Q48 -70 58 -72M44 -50Q40 -68 28 -72M78 -52Q80 -68 92 -72M78 -52Q74 -68 62 -72M24 -50V-40M44 -50V-26M78 -52V-34','#a58a72',5);Z()
# rock shelves: every stone a rounded, layered lump, some with a dark hollow
GRY=('#7d7a78','#8f8b86','#6b6866','#9f9a92','#5f5c5c','#86796c','#a59b8c')
def lump(x,y,w,h,ang=0,c=None,cave=False,lic=0,layers=4):
    """worn block of layered rock: broad light top, dark underside, wavy layers, now and then a hollow washed out by the river"""
    c=c or r.choice(GRY);n=9;sg=lambda v,e:math.copysign(abs(v)**e,v);o0=r.uniform(0,.6)
    ps=[(sg(math.cos(q),.62)*w*r.uniform(.8,1.06),sg(math.sin(q),.7)*h*r.uniform(.78,1.1)) for q in[o0+6.283*i/n for i in range(n)]];d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in ps)+'Z';j=max(4,h*.32)
    A(f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f})" stroke-linejoin="round">');P(d,'#292627',f'transform="translate(2 {5+h*.08:.0f})" stroke="#292627" stroke-width="{j:.0f}"');P(d,c,f'stroke="{c}" stroke-width="{j:.0f}"')
    k=len(o);A(f'<clipPath id="l{k}"><path d="{d}"/></clipPath>');top=[(a,b) for a,b in ps if b<h*.2];top.sort()
    if len(top)>2:
        q='M'+'L'.join(f'{a*.97:.0f} {b:.0f}' for a,b in top)+f'L{w*.55:.0f} {h*r.uniform(-.2,.15):.0f}L{w*r.uniform(-.1,.2):.0f} {h*r.uniform(-.3,0):.0f}L{-w*.6:.0f} {h*r.uniform(-.1,.2):.0f}Z';P(q,'#fff1d8',f'opacity="{r.uniform(.22,.4):.2f}"')
    A(f'<g clip-path="url(#l{k})">');P(f'M{w*.3:.0f} {-h*1.2:.0f}L{w*.62:.0f} 0L{w*.4:.0f} {h*1.3:.0f}H{w*1.4:.0f}V{-h*1.3:.0f}Z','#26232a',f'opacity="{r.uniform(.12,.34):.2f}"')
    for i in range(layers):b=-h*.8+1.7*h*(i+r.uniform(.1,.9))/layers;x0=r.uniform(-1,-.3)*w;x1=r.uniform(.2,1)*w;L(f'M{x0:.0f} {b:.0f}q{(x1-x0)*.25:.0f} {h*r.uniform(-.22,.2):.0f} {(x1-x0)*.5:.0f} {h*r.uniform(-.06,.06):.0f}t{(x1-x0)*.5:.0f} {h*r.uniform(-.1,.1):.0f}',r.choice(('#3f3b3b','#d6cfc0','#4f4a48')),r.uniform(1.4,3),'opacity=".5"')
    for _ in range(lic):a,b=r.uniform(-.7,.7)*w,r.uniform(-.8,.1)*h;cc=r.choice(('#d9822b','#c9702a','#e0a040','#b5a040'));[E(a+r.uniform(-8,8),b+r.uniform(-4,4),r.uniform(4,10),r.uniform(2,4),cc,'opacity=".75"') for _ in range(4)]
    if cave:
        q=[(math.cos(v)*w*.46*r.uniform(.7,1.15)+w*.05,math.sin(v)*h*.5*r.uniform(.7,1.15)+h*.12) for v in[6.283*i/7 for i in range(7)]];m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);z=m(q[-1],q[0]);e=f'M{z[0]:.0f} {z[1]:.0f}'+''.join('Q%.0f %.0f %.0f %.0f'%(*q[i],*m(q[i],q[(i+1)%7])) for i in range(7))+'Z'
        P(e,'#1a1719');P(e,'#4a4242','transform="translate(6 9) scale(.7)" opacity=".7"');L(e[:-1],'#d6cdbd',2.6,'opacity=".45"')
    Z();Z()
GP('M-10 318Q140 316 250 326L330 380L420 540L440 640L380 910H-10Z','#6a625e','#3f3a3b');GP('M452 350Q600 300 910 300V910H560L520 640L560 560L450 470Z','#6a625e','#3a3637')
def field(pts,y0,y1,rows,q0,q1,ang,cav,lic,flat=.55):
    for i in range(rows):
        t=i/(rows-1);y=y0+(y1-y0)*t**1.35;q=q0+(q1-q0)*t;x0,x1=pts(y);x=x0 if x0>0 else x0-r.uniform(0,q)
        while x<x1:
            w=q*r.choice((.55,.8,1,1.25,1.6))*r.uniform(.9,1.1);yy=y+r.uniform(-.3,.3)*q*flat;lump(min(x+w*(1.06 if x0>0 else .9),x1-w*(1.06 if x0<0 else .5)),yy,w,q*flat*r.uniform(.75,1.25),ang+r.uniform(-7,7),cave=w>q*.9 and w>34 and r.random()<cav,lic=(r.random()<lic)*2,layers=3+int(w/24));x+=w*1.62
# edges of the cleft: left and right bank for each height
GL_=[(330,262),(360,286),(400,312),(450,326),(500,352),(540,404),(570,424),(606,418),(660,420),(720,410),(800,396),(910,372)]
GR_=[(330,452),(360,440),(400,436),(450,430),(500,480),(540,540),(570,552),(606,548),(660,546),(720,550),(800,566),(910,596)]
def ed(T_,y):
    if y<=T_[0][0]:return T_[0][1]
    for (a,b),(c,d) in zip(T_,T_[1:]):
        if y<=c:return b+(d-b)*(y-a)/(c-a)
    return T_[-1][1]
# the water in the cleft: brown with clay, cream foam
CL='M'+'L'.join(f'{x-16} {y}' for y,x in GL_)+'L'+'L'.join(f'{x+16} {y}' for y,x in reversed(GR_))+'Z'
P(CL,'#a88e64');k=len(o);A(f'<clipPath id="cl{k}"><path d="{CL}"/></clipPath><g clip-path="url(#cl{k})">')
for _ in range(110):
    y=r.uniform(340,600);a,b=ed(GL_,y),ed(GR_,y);x=r.uniform(a,b);L(f'M{x:.0f} {y:.0f}q{r.uniform(4,14):.0f} {r.uniform(-6,2):.0f} {r.uniform(14,30):.0f} {r.uniform(2,10):.0f}',r.choice(('#f7efdc','#fffaf0','#d9c49a','#8f744c','#efe3c4')),r.uniform(3,7),'opacity=".9"')
P('M400 600Q480 582 560 600L570 700L620 910H350L396 720Z','#c4aa7c')
for _ in range(210):
    y=r.uniform(590,840);t=(y-596)/300;x=r.uniform(410-34*t,552+44*t);l=r.uniform(30,80);L(f'M{x:.0f} {y:.0f}q{r.uniform(-7,7):.0f} {l*.5:.0f} {(x-480)*.12+r.uniform(-6,6):.0f} {l:.0f}',r.choice(('#fffaf0','#f7efdc','#e6d3a8','#fffdf8','#b5986a','#f3e6c8')),r.uniform(4,10),'opacity=".88"')
Z()
# rocks along both banks
field(lambda y:(-30,ed(GL_,y)+6),336,880,10,18,84,20,.05,.4,.4);field(lambda y:(ed(GR_,y)-8,930),322,880,9,18,88,-9,.3,.3,.62)
# two rocks that part the stream, spray at the foot
lump(372,404,26,24,8,'#7d7a78');lump(398,430,20,17,-6,'#8f8b86');lump(462,520,30,20,10,'#6b6866')
for _ in range(54):a=r.uniform(0,6.28);q=math.sqrt(r.random());C(478+104*q*math.cos(a),884+44*q*math.sin(a),r.uniform(8,22),r.choice(('#fffaf0','#f7efdc','#fffdf8','#ead9b4')),'opacity=".92"')
for _ in range(34):C(478+r.uniform(-120,120),r.uniform(780,860),r.uniform(2,5),'#fffaf0','opacity=".9"')
mist(480,838,200,.3)
# green after the rain, golden grasses between the stones
def tuft(x,y,s=1,c=('#6f8a3a','#8fa84a','#c4b255')):[L(f'M{x+a*s:.0f} {y}q{b*.4*s:.0f} {-10*s:.0f} {b*s:.0f} {-22*s:.0f}',q,3*s) for a,b,q in((-8,-12,c[0]),(-4,-5,c[1]),(0,1,c[2]),(4,7,c[1]),(8,13,c[0]))]
for x,y,s in((60,352,.8),(170,360,.8),(236,418,.8),(34,500,1),(210,560,1),(330,660,.9),(630,360,.8),(760,346,.8),(870,400,.9),(690,540,1),(850,610,1.1),(610,760,1),(300,820,1)):tuft(x,y,s)
# otter with a fish, heron at the calm water, dipper on a stone, goats on the hill
def otter(x,y,s,f=1):G(x,y,s,f);E(0,1,40,6,'#000','opacity=".25"');P('M-34 0Q-44 -34 -14 -40Q8 -42 14 -62Q18 -80 36 -78Q54 -74 50 -58Q46 -48 34 -46Q34 -16 26 0Z','#6b4a34');P('M34 -46Q34 -16 26 0H10Q22 -24 20 -46Z','#d9b98f');L('M-30 -4Q-60 0 -76 -10','#6b4a34',9);C(22,-76,5,'#6b4a34');E(46,-60,9,7,'#d9b98f');C(53,-63,3,'#2b1d18');C(40,-68,2.4,'#1b1513');L('M48 -57l14 -3M48 -55l13 2','#f3e6cd',1.4);fish(44,-34,.52,'#b5c4cc','#7f93a0',1,-14);Z()
lump(250,498,60,24,6,'#8f8b86');otter(244,484,1.0,1)
G(214,330,.66);L('M-4 -44V0M8 -44V0','#8a7a50',3);P('M-36 -48Q-20 -78 14 -70L22 -56Q6 -40 -18 -42Z','#9aaab8');P('M-40 -44Q-14 -66 4 -56Q-10 -42 -40 -44Z','#5f7084');L('M16 -64Q34 -76 22 -96T30 -116','#dfe5ea',8);C(31,-118,7.5,'#eef2f5');P('M37 -121L66 -114L37 -114Z','#e0a52a');L('M26 -122Q12 -126 4 -118','#2b2f3a',3);C(33,-119,1.7,'#111');Z()
goat(706,246,.62,-1);goat(748,258,.66,1,'#e6dcc8');goat(640,262,.6,1,'#6b4a34')
def kite_(x,y,s,f=1):G(x,y,s,f);P('M0 4Q-26 -22 -70 -16L-58 -8L-66 -2L-44 2Q-22 6 -4 12Z','#8a4a2c');P('M0 4Q26 -26 70 -26L60 -16L68 -10L46 -4Q24 4 6 12Z','#a55a34');P('M-44 2Q-22 6 -4 12L-10 4Q-24 -4 -46 -6ZM46 -4Q24 4 6 12L10 4Q26 -8 46 -12Z','#f3ead8');P('M-8 0Q0 -8 10 -2L14 6L-4 30L-14 34L-10 26L-20 26Z','#b5653a');C(12,-2,6,'#e6dccb');P('M17 -4l6 3l-6 2Z','#e0a52a');Z()
kite_(560,56,.9);None
# visitors on the wide flat shelf at the left, well away from the edge
lump(104,884,190,40,2,'#a59b8c',layers=4);lump(818,892,150,38,-2,'#968c80',layers=4)
person(78,872,196,'#e8b23a','#3f4a5f','#6d3f22',SKIN[0],neck='#c9452f',arms=[(HIP,None),('M18 -110Q32 -98 36 -112',None)],bun=True);umbrella(78+36*196/150,872-112*196/150,1.28,'#c9352b','#f7efe0')
person(186,878,150,'#2f7a8f','#4a4238','#4a3426',SKIN[1],neck='#f0c14b',hat='wool',hatc='#d9562f',arms=[(DN,None),(UPR,None)])
person(800,876,190,'#5f7a4a','#4a4238','#c9c4bb',SKIN[1],f=-1,neck='#d9702b',hat='flat',beard='#d9d4cc',arms=[(HOLD,None),(FW,None)]);L('M738 744L746 874','#8d5a36',5);dog(872,882,.82,'#e6d2ab','#a5794a',-1)
[leaf(x,y,1.3,c,q) for x,y,c,q in((20,880,'#d9822b',20),(250,886,'#c9553a',70),(716,886,'#e0a83a',-30))]
