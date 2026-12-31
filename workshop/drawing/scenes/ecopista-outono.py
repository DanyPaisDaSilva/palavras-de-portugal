# from the photo: the long dark-grey iron lattice bridge of Mosteirinho seen from below on tall tapering granite piers, red tiled roofs underneath, wooded valley and far mountains; now in October with the woods in gold, walkers and cyclists in jackets
skyf('fall',236,470);GR='grass';SK=3
lowsun(92,84,40);fc(256,70,.7);fc(120,214,.62);fc(236,300,.4);vee(330,190,1.05,9);birds((60,330,1.2),(110,350,1),(200,160,1));fc(520,372,.72);fc(700,330,.66);fc(850,366,.5);fc(420,394,.36)
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
M=lambda x,y:(1.25*x-30,1.25*y+40)          # photo -> picture
def ln(a,b,c,w,e=''):L(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}',c,w,e)
AU=('#c98a2f','#d9a53f','#b5653a','#a5552f','#e0b84a','#8f8a3a');EV=('#3f6a45','#4f7a4a','#355c3e','#5f8a50')
# valley: blue mountains, pine woods with gold between them, houses
ridge(416,12,'#8fa3bb',3);ridge(436,8,'#7690a0',6);GP('M0 480Q300 470 560 484T900 476V720H0Z','#7f8a45','#a5953f');woods(470,60,12,22,20,0,900,EV+EV+AU);woods(512,60,14,26,20,0,900,AU+EV)
house(388,556,62,40,'#fffdf6','#b5604a',n=3,rows=1);house(446,548,62,58,'#c4503c','#a5452f',n=3,rows=2);cot(566,506,34,24,'#fff');cot(626,500,30,22,'#fffaf0');cot(742,520,36,26,'#fff');house(690,566,74,32,'#fbf3e2','#cf5a3a',n=3,rows=1)
[ft(x,y,s,h) for x,y,s,h in((540,580,.72,'gold'),(606,570,.62,'orange'),(652,592,.7,'red'),(800,574,.8,'gold'),(866,586,.86,'orange'))];woods(596,46,16,28,18,380,900,AU+EV[:1])
# hillside with the village at the left
P('M0 392Q60 380 110 420T200 520V700H0Z','#8a8a45');woods(420,16,12,20,14,0,110,AU+EV);cot(8,420,36,26,'#fff');cot(52,434,34,24,'#fbf3e2');cot(20,470,40,28,'#fffaf0');cot(78,470,30,22,'#fff');woods(500,28,14,24,20,0,170,AU+EV);woods(560,30,16,26,22,0,240,AU+EV);woods(610,26,16,24,14,140,420,AU)
KE=len(o)
# tall granite piers
def pier(ps,seed,bh,cap):
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">');P(d,'#6b6054');x0=min(p[0] for p in ps);x1=max(p[0] for p in ps);y=ps[0][1]
    while y<ps[2][1]:
        x=x0-r.uniform(0,20)
        while x<x1:w=r.uniform(1.4,2.6)*bh;R(x,y,w-1.6,bh-1.6,r.choice(('#a3957f','#b5a78f','#93856f','#c2b49b','#8a7c68')));x+=w
        y+=bh
    W=ps[1][0]-ps[0][0];pg([(x0,y-999),(ps[0][0]+W*.24,y-999),(ps[0][0]+W*.2,y),(x0,y)],'#000','opacity=".2"');[pg([(ps[0][0]+W*q,ps[0][1]),(ps[0][0]+W*(q+.07),ps[0][1]),(ps[0][0]+W*(q+.34),ps[2][1]),(ps[0][0]+W*(q+.24),ps[2][1])],'#2b2622','opacity=".22"') for q in(.3,.46,.62)];Z()
    R(ps[0][0]-cap,ps[0][1]-cap*1.2,W+2*cap,cap*1.3,'#c9bba0');R(ps[0][0]-cap,ps[0][1]-cap*.2,W+2*cap,cap*.5,'#7d705e')
pier([(116,462),(147,462),(149,640),(112,640)],1,9,4);pier([(148,452),(209,452),(215,690),(140,690)],2,13,6);pier([(254,424),(384,424),(400,760),(238,760)],3,21,10)
# ---- iron bridge: every line runs to one point far away at the left
VX,VY=57,351;U=lambda x:308-.815*(x-110);N=lambda x:332-.363*(x-110);FA=lambda x:VY-.232*(x-VX)
xs=[VX+1/(.00173+.000467*i) for i in range(-2,38)];D1,D2,D3,LG,LG2='#2f353e','#434b56','#5a6370','#98a2ad','#b9c2cb'
q=lambda f,x:M(x,f(x));mid=lambda k:(lambda x:U(x)+(N(x)-U(x))*k)
# under side with cross beams
for i,x in enumerate(xs):
    s=(x-VX)/600;a=q(N,x);b=M(x+(x-VX)*.05,FA(x+(x-VX)*.05));ln(a,b,D1,max(1.6,15*s))
    if i:x2=xs[i-1];ln(q(N,x),M(x2+(x2-VX)*.05,FA(x2+(x2-VX)*.05)),D2,max(1,7*s));ln(q(N,x2),b,D2,max(1,7*s))
pg([M(VX+40,FA(VX+40)),M(800,FA(800)),M(800,FA(800)+22),M(VX+40,FA(VX+40)+1)],D1);pg([M(VX+40,FA(VX+40)),M(800,FA(800)),M(800,FA(800)+6),M(VX+40,FA(VX+40)+.6)],D3)
# far lattice wall, deck, blue screens of the handrail
pg([q(mid(.52),108),q(mid(.52),800),q(mid(.66),800),q(mid(.66),108)],D1)
for i,x in enumerate(xs):
    s=(x-VX)/600;z=x-(x-VX)*.07
    ln(q(U,z),q(mid(.95),z),D2,max(1.2,9*s))
    if i:z2=xs[i-1]-(xs[i-1]-VX)*.07;ln(q(U,z2),q(mid(.95),z),D2,max(1,8*s))
pg([q(mid(.30),108),q(mid(.30),800),q(mid(.52),800),q(mid(.52),108)],'#6fa9d6','opacity=".62"')
for i in range(len(xs)*3):x=VX+1/(.00173+.000467*(i/3-2));s=(x-VX)/600;ln(q(mid(.29),x),q(mid(.53),x),D1,max(1,4*s))
KEEP.append((KE,len(o)))
# people on the bridge, behind the handrail
def onb(x,h,*a,**k):p=q(mid(.5),x);bust(p[0],p[1],h,*a,**k)
onb(584,122,'#c9452f',skin=SKIN[0],hat='wool',hatc='#e8b23a',neck='#2f6a8f',arms=[(UP,None),(FW,None)]);onb(478,104,'#e0a83a',skin=SKIN[1],hat='flat',neck='#c9452f',arms=[(FW,None)]);onb(400,78,'#2f7a6a',skin=SKIN[2],hat='cap',arms=[(UPR,None)]);onb(350,62,'#8a4a8f',skin=SKIN[0],hat='wool',hatc='#c9452f',arms=[(FW,None)]);onb(312,48,'#d9702f',skin=SKIN[1])
KE=len(o)
pg([q(mid(.415),108),q(mid(.40),800),q(mid(.425),800),q(mid(.43),108)],LG);pg([q(mid(.5),108),q(mid(.5),800),q(mid(.56),800),q(mid(.56),108)],D2)
# near lattice wall: dark uprights, light sloping bars
for i,x in enumerate(xs):
    s=(x-VX)/600;ln(q(U,x),q(N,x),D1,max(1.6,19*s));ln((q(U,x)[0]-5*s,q(U,x)[1]),(q(N,x)[0]-5*s,q(N,x)[1]),D3,max(.8,5*s))
    if i:x2=xs[i-1];s2=(x2-VX)/600;ln(q(U,x),q(N,x2),LG,max(1.4,13*s));ln((q(U,x)[0]-3*s,q(U,x)[1]+3*s),(q(N,x2)[0]-3*s,q(N,x2)[1]+3*s),LG2,max(.8,4*s))
def band(f,a,b,c):pg([M(108,f(108)-a*.09),M(800,f(800)-a*1.24),M(800,f(800)+b*1.24),M(108,f(108)+b*.09)],c)
band(U,0,26,D2);band(U,0,7,D3);band(N,20,20,D3);band(N,20,-12,LG);band(N,-14,20,D1)
for i in range(len(xs)*8):
    x=VX+1/(.00173+.000467*(i/8-2));s=(x-VX)/600
    if s>.3:p=q(N,x);C(p[0],p[1]-6*s,2.3*s+.4,D1);C(p[0],p[1]+7*s,2.3*s+.4,D1)
pg([M(104,304),M(116,300),M(116,336),M(104,338)],D1)
KEEP.append((KE,len(o)))
# our side: slope with bushes, a lane, tiled roofs of the village under the bridge
GP('M0 700Q240 650 460 690T900 650V900H0Z','#a5954a','#7f7236')
[bush(x,y,r,*c) for x,y,r,c in((560,664,28,('#a5622a','#c98a2f','#e8b84a')),(618,676,22,('#6f7a35','#8f9a45','#b5b25a')),(700,660,26,('#8f3f2a','#c4553a','#e8804f')),(760,672,22,('#a5622a','#d9a53f','#f0cc5a')),(880,656,30,('#a5622a','#c98a2f','#e8b84a')))]
def tiles(ps,n,m,c=('#cf6a48','#b5553a','#dd8058'),ln_='#8f3f28'):
    """roof with rows of tiles between two sloping edges: ps = top left, top right, bottom right, bottom left"""
    tl,tr,br,bl=ps;pg(ps,c[0]);r=random.Random(int(tl[0]+br[1]))
    F_=lambda u,v:((tl[0]+(tr[0]-tl[0])*u)*(1-v)+(bl[0]+(br[0]-bl[0])*u)*v,(tl[1]+(tr[1]-tl[1])*u)*(1-v)+(bl[1]+(br[1]-bl[1])*u)*v)
    for i in range(n):
        for j in range(m):
            if r.random()<.42:pg([F_(i/n,j/m),F_((i+1)/n,j/m),F_((i+1)/n,(j+1)/m),F_(i/n,(j+1)/m)],r.choice(c+('#e39a70','#a54a32')))
    [ln(F_(i/n,0),F_(i/n,1),ln_,2) for i in range(1,n)];[ln(F_(0,j/m),F_(1,j/m),ln_,1.3,'opacity=".6"') for j in range(1,m)];ln(bl,br,'#e8a882',6);ln(tl,tr,'#e8a882',7)
R(-10,720,190,150,'#e9dcc2');tiles([(-20,640),(128,640),(204,728),(-20,728)],13,5);R(196,752,308,120,'#fbf3e2');R(196,752,30,120,'#000','opacity=".08"');tiles([(236,668),(462,668),(524,760),(180,760)],20,6)
R(196,848,308,24,'#b5a58c');R(-10,848,200,24,'#b5a58c')
R(70,600,28,56,'#c9bba0');R(66,594,36,9,'#8f7f68');smoke(84,590,112,16,.62,'#fff',2);R(420,628,24,50,'#fffaf0');R(416,622,32,8,'#c9553a')
for x in(18,120):win(x,758,34,44,'#c9b58f',sh='#3f6f8a')
for x in(236,452):win(x,782,30,38,'#c9b58f')
R(330,776,40,96,'#c9b58f');R(335,781,30,91,'#7a3b2c');C(360,828,2.6,'#e5a823');L('M278 774H322M380 774H440','#8d5a36',4);[corncob(a,b,.85,180) for a,b in((286,776),(300,776),(314,776),(388,776),(402,776),(418,776),(432,776))]
cat(292,666,.62);[pumpkin(x,868,s) for x,s in((214,.7),(258,.95),(300,.66))]
i='ln';A(f'<defs>{grad(i,(0,"#d3c4a2"),(1,"#ab9a76"))}</defs>');P('M0 868H520Q640 850 760 800Q830 770 900 764V900H0Z',f'url(#{i})');[E(x,y,w,w*.3,'#93825f','opacity=".5"') for x,y,w in((90,884,12),(210,890,10),(420,888,12),(640,880,12),(800,820,10),(860,800,9),(720,846,10))]
# persimmon tree with its orange fruit
P('M842 806Q850 740 838 690H856Q860 742 868 806Z','#5f4636');L('M846 716L806 664M850 706L888 656M848 690V636','#5f4636',7)
with evergreen():
    [leaf(848+rnd(-70,52),650+rnd(-52,44),rnd(1.1,1.8),pick(('#c9553a','#d9822b','#b5452f','#e0a83a')),kind='oval') for _ in range(46)];[(C(x,y,9.5,'#ee7a22'),C(x-3,y-3,3,'#ffc48a'),P(f'M{x-5} {y-8}l5 -4l5 4l-5 3Z','#6f7a35')) for x,y in((800,650),(822,628),(846,612),(872,632),(888,656),(812,680),(836,662),(862,668),(880,690),(796,626))]
# walkers and cyclists
def bike(x,y,s,c,top,leg,hel,skin=SKIN[0],hair='#4a3426',f=1,bag=None,neck=None):
    G(x,y,s,f);E(0,0,76,7,'#000','opacity=".2"')
    for a in(-44,44):C(a,-31,29,'none','stroke="#2b2b33" stroke-width="5"');C(a,-31,25,'none','stroke="#cfd6d9" stroke-width="2"');[L(f'M{a} -31L{a+24*math.cos(q):.0f} {-31+24*math.sin(q):.0f}','#9aa4ae',1.3) for q in(0,1.05,2.1,3.14,4.2,5.2)];C(a,-31,4,'#5d6670')
    L('M-18 -88L6 -62L-10 -38',leg,13);L('M-18 -88L6 -62L-10 -38','#000',13,'opacity=".22"');E(-6,-32,10,5,'#3a2a20')
    L('M-44 -31L-4 -29L31 -76H-14ZM-4 -29L-18 -82M31 -76L44 -31M31 -76L36 -96L24 -100',c,5.5);R(-31,-88,26,7,'#3a2a20','rx="3"');C(-4,-29,8,'#5d6670');L('M-4 -29L8 -14','#5d6670',4)
    if bag:R(-70,-78,34,30,bag,'rx="5"');R(-70,-78,34,9,'#000','opacity=".18" rx="4"');L('M-44 -48V-31','#5d6670',3)
    L('M-16 -90L20 -72L8 -22',leg,14);E(13,-15,12,5.5,'#3a2a20')
    P('M-30 -88Q-26 -134 0 -146Q22 -144 20 -126L-2 -84Q-18 -78 -30 -88Z',top);P('M-30 -88Q-26 -134 0 -146Q-16 -120 -16 -82Q-24 -82 -30 -88Z','#000','opacity=".15"');L('M8 -130Q18 -106 32 -102',top,10);C(32,-101,6,skin)
    R(2,-154,10,12,skin);C(9,-164,14,skin);C(6,-166,1.7,'#2b2320');C(16,-166,1.7,'#2b2320');L('M7 -159Q12 -155 17 -159','#9c4a3a',1.8);P('M-6 -160Q-10 -176 4 -178L2 -160L-3 -152Z',hair);P('M-8 -168Q-8 -186 10 -186Q26 -184 25 -169Z',hel);L('M2 -184Q8 -176 6 -170M12 -185Q18 -178 17 -170','#fff',2.6,'opacity=".7"');L('M-4 -168Q0 -152 8 -150','#2b2b33',1.8)
    if neck:P('M-6 -150Q6 -140 19 -148L18 -138Q4 -132 -7 -141Z',neck);P('M-6 -146L-30 -138L-28 -128L-4 -138Z',neck)
    Z()
litter(300,740,870,896,20,1.3);litter(690,900,800,894,26,1.4)
KE=len(o);bike(600,892,.92,'#d9362b','#2f7a6a','#4a4a55','#f4b41a',SKIN[1],neck='#e8b23a',bag='#a5622a');bike(446,894,.84,'#2c6fb0','#c9452f','#3f5270','#fffaf0',SKIN[0],'#8a5a2c',neck='#f3e6c4');KEEP.append((KE,len(o)))
person(748,888,150,'#8a4a5a','#3f3a44','#b9b4ad',SKIN[0],arms=[(HOLD,None),(UPR,None)],neck='#e0a83a',hat='wool',hatc='#3f6f9a');person(808,892,154,'#6f7a3a','#4a3a30','#b9b4ad',SKIN[1],arms=[(UP,None),(DNR,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');person(110,892,132,'#3f5f8a','#4a3a30','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(FW,None)],scarf='#c9452f',apron='#fffaf0');basket(166,892,.8,'apples')
dog(862,892,.62,f=-1);blowing(3,20,170,250,330,1.2);robin(380,662,.8,-1)
