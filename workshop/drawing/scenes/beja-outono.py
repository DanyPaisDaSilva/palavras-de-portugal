# from the photo: the keep seen from the castle yard through the stone gateway arch: gallery on corbels with corner balconies, narrower top with pointed merlons, small balcony in the middle of the face, low tower at its foot, crenellated walls left and right, bare tree at the right
skyf('fall',310,620);GR='none';SK=0;FALL=False
r=random.Random(8)
lowsun(262,300,40);fc(610,232,.5);fc(300,214,.42);fc(640,440,.42);vee(590,330,1.3,9,'#3a4a5e',-1);birds((262,420,1.1),(290,440,.9))
# everything in the measures of the photo (793 x 594), cut to a square
A('<g transform="matrix(1.515 0 0 1.515 -197 0)">')
S1,S2,S3,S4='#d3b98a','#a88a5f','#ecd8ae','#8a6e4a'
def cl(d):k=len(o);A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">')
def ash(x0,x1,y0,y1,h,cs,j='#a88a5f',op=1):
    y=y0
    while y<y1:
        x=x0-r.uniform(0,9)
        while x<x1:w=r.uniform(7,15);R(x,y,w-.7,h-.7,r.choice(cs),f'opacity="{op}"');x+=w
        y+=h
CS=('#d3b98a','#dcc496','#c6aa7a','#d8be90','#cdb283','#e2cc9f')
RU=('#b89464','#a5845a','#c4a272','#96754e','#cfae7c')
# curtain walls: left one comes towards us, right one runs on behind the tree
d='M228 296L262 300L262 306L346 362H356V458L226 460Z';P(d,'#a3825a');cl(d)
for i in range(330):x,y=r.uniform(226,356),r.uniform(296,460);E(x,y,r.uniform(3,5.6),r.uniform(1.8,3.2),r.choice(('#b89668','#8f6f4a','#c9a878','#7d6040','#a88658','#d3b88a')))
Z()
for i in range(12):t=i/11;x=262+84*t;y=305+57*t;k=8.5-4*t;P(f'M{x-k*.42} {y+2}V{y-k}L{x} {y-k*1.7}L{x+k*.42} {y-k}V{y+4}Z','#d3b88a');P(f'M{x-k*.42} {y+2}V{y-k}L{x} {y-k*1.7}V{y+2}Z','#8f6f4a','opacity=".6"')
P('M250 294L262 299V322L250 318Z','#d3b88a')
d='M440 386H640V456H430Z';P(d,'#a3825a');cl(d)
for i in range(420):x,y=r.uniform(432,640),r.uniform(386,456);E(x,y,r.uniform(3,5),r.uniform(1.8,3),r.choice(('#b89668','#8f6f4a','#c9a878','#7d6040','#a88658','#6f5a44')))
R(430,428,210,30,'#4a3a2c','opacity=".28"');Z();R(462,382,180,5,'#dcc496')
for i in range(12):x=470+i*13.4;y=382;P(f'M{x-4} {y+1}V{y-9}L{x} {y-13}L{x+4} {y-9}V{y+1}Z','#dcc496');P(f'M{x-4} {y+1}V{y-9}L{x} {y-13}V{y+1}Z','#8f6f4a','opacity=".55"')
# the keep: tall shaft, a little narrower at the top
d='M333 388L338 202H456L462 388Z';P(d,S1);cl(d);ash(330,466,200,390,7,CS)
P('M362 392L358 300Q380 282 404 296Q432 284 436 306L442 392Z','#a5845a','opacity=".85"')
for i in range(170):x,y=r.uniform(358,440),r.uniform(296,390);E(x,y,r.uniform(2.4,4.6),r.uniform(1.5,2.6),r.choice(RU))
P('M333 388L338 202H352L349 388Z','#7d6040','opacity=".4"');P('M452 212H456L462 388H456Z','#fff2cf','opacity=".5"');Z()
P('M390 392V366Q391 352 400 350Q409 352 410 366V392Z','#8a6e4a');P('M393 392V367Q394 356 400 354Q406 356 407 367V392Z','#4a382a')
# small balcony on corbels in the middle
P('M396 286V276Q402 268 408 276V286Z','#4a382a');[P(f'M{x} 290h4l-1 9h-2Z',S4) for x in(391,398,405,411)];R(388,283,29,8,S3);R(388,289,29,3,S2);[R(389+i*5.6,279,3.4,5,S3) for i in range(5)];P('M391 299H414L408 304H397Z',S2)
# upper storey with arched windows and pointed merlons
d='M348 186L349 122L352 112H376V130H444L446 188Z';P(d,S1);cl(d);ash(346,448,108,188,6.4,CS);P('M348 190V110H358L357 190Z','#7d6040','opacity=".4"');Z()
def pm(x,y,k,c=S3):P(f'M{x-k*.5:.1f} {y+1}V{y-k}L{x} {y-k*2}L{x+k*.5:.1f} {y-k}V{y+1}Z',c);P(f'M{x-k*.5:.1f} {y+1}V{y-k}L{x} {y-k*2}V{y+1}Z',S4,'opacity=".5"')
R(348,113,30,4,S3);[pm(351+i*7.8,114,5.4) for i in range(4)];R(376,129,70,4,S3);[pm(381+i*10,130,5.4) for i in range(7)]
P('M384 168V154Q389 146 394 154V168Z','#4a382a');L('M383 168V154Q389 145 395 154V168',S3,1.8)
# gallery all round, carried by corbels, with balconies at the corners
R(332,186,132,20,S1);cl('M332 186H464V206H332Z');ash(330,466,186,206,6.6,CS);Z();R(331,185,134,3,S3)
for i in range(21):x=334+i*6.4;P(f'M{x} 206h4.200v5q-1 5 -4.200 6Z',S4)
R(331,204,134,3.4,S3);[pm(336+i*10.1,187,4.6) for i in range(13)]
P('M413 206V199Q418 193 422 199V206Z','#4a382a');P('M414 219V210Q418 203 422 210V219Z','#4a382a')
for x,w in((329,17),(449,17)):R(x,180,w,28,S1);R(x,180,4,28,S4,'opacity=".45"');R(x-1.500,178,w+3,3.6,S3);R(x-1.500,206,w+3,3.4,S3);[P(f'M{x+i*6} 209h4l-1 8h-2Z',S4) for i in range(3)];[pm(x+3+i*5.6,179,4.2) for i in range(3)];R(x+7,190,3,9,'#4a382a')
P('M326 224H336V244H328Z',S1);[P(f'M{327+i*4} 244h3l-1 6h-1Z',S4) for i in range(3)];R(325,221,12,3.4,S3)
# visitors on the top and on the gallery, no bigger than a thumb
for x,y,c,h in((398,130,'#d9362b','#f4b41a'),(408,130,'#2c7fd0','#fff'),(356,187,'#e0a83a','#d9362b'),(434,187,'#8a4a8f','#6fc0d0')):C(x,y-9.5,2.7,'#e8b48c');P(f'M{x-3.400} {y}V{y-5}Q{x} {y-9} {x+3.400} {y-5}V{y}Z',c);P(f'M{x-2.900} {y-10}Q{x} {y-15.500} {x+2.900} {y-10}Z',h);L(f'M{x+3} {y-4}l4 -7',c,1.7)
# low tower at the foot, with a gate and slits
d='M330 456V430L350 418V364H378L380 366H420V386L468 390V456Z';P(d,'#b89668');cl(d);ash(328,470,362,458,6.4,('#c4a272','#b08c5f','#d3b88a','#a5845a','#c9a878'));P('M328 460V360H362V460Z','#5f4a34','opacity=".3"');P('M420 384H470V460H420Z','#e8cf9f','opacity=".25"');Z()
for x0,x1,y in((350,378,364),(378,420,367)):R(x0,y-2,x1-x0,3,S3);[pm(x0+4+i*8,y-1,4) for i in range(int((x1-x0)/8))]
for x,y in((383,402),(414,404)):P(f'M{x-4} {y+22}V{y+4}Q{x} {y-4} {x+4} {y+4}V{y+22}Z','#efdcb4');P(f'M{x-2.300} {y+21}V{y+4}Q{x} {y-1} {x+2.300} {y+4}V{y+21}Z','#3f3026')
P('M394 456V426Q401 414 408 426V456Z','#efdcb4');P('M396.500 456V427Q401 418 405.500 427V456Z','#5a3d2c');R(328,452,142,5,'#5f4a34','opacity=".35"')
# yard of beaten earth
GP('M130 456H660V594H130Z','#dcb888','#b98a58');P('M130 456H660V464Q400 470 130 466Z','#8a6440','opacity=".35"')
for _ in range(120):x,y=r.uniform(150,650),r.uniform(466,592);E(x,y,r.uniform(1.4,4),r.uniform(.5,1),r.choice(('#9a7044','#ecd0a2','#a87c4c')),'opacity=".7"')
P('M390 470L470 594H330Z','#f0d6a8','opacity=".35"');P('M462 458L640 484V500L470 462Z','#8a5a34','opacity=".2"')
Z()
# the tree at the right keeps only its last leaves; the others lie round its foot
E(664,692,86,12,'#6b4428','opacity=".3"')
G(660,694,1.18);P('M-10 0Q-4 -26 -9 -46L-34 -76L-30 -82L-4 -58L-2 -100L4 -101L6 -58L34 -92L39 -88L11 -44Q8 -20 13 0Z','#6d5648')
L('M-20 -66L-62 -84M-30 -78L-44 -116M-38 -92L-60 -104M-1 -96L-18 -140M2 -98L16 -146M-8 -118L-26 -124M9 -122L26 -136M30 -88L60 -108M36 -90L42 -130M48 -100L72 -98M40 -112L56 -128M-50 -80L-70 -70','#6d5648',4);Z()
for _ in range(46):a=r.uniform(0,6.28);q=math.sqrt(r.random());leaf(660+100*q*math.cos(a),576+60*q*math.sin(a),r.uniform(.6,.95),r.choice(('#d9822b','#e0a83a','#f0c14b','#c9553a')),r.uniform(0,360))
litter(560,740,690,730,40,1.1);pile(706,716,.62)
# people: the woman in the red jacket on her way to the tower, a grandfather with his grandchild, a boy with the pigeons
back(424,756,142,'#c9284f','#2b2b33','#6d3f22',arms=[(DN,None),(DNR,None)]);G(424,756,142/150);P('M-14 -127Q0 -118 14 -127L15 -115Q0 -107 -15 -115Z','#f0c14b');P('M-12 -116L-15 -82L-4 -84L-3 -113Z','#e0a83a');Z()
person(596,790,150,'#5f6f4a','#4a4238','#c9c4bb',SKIN[1],arms=[(DN,None),(UPR,None)],neck='#c9452f',hat='flat')
person(552,802,96,'#e0a83a','#3f5f8f','#4a3426',SKIN[0],arms=[(FWL,None),(UPR,None)],neck='#2f6a8f',hat='wool',hatc='#c9452f')
person(262,790,104,'#2f7a8f','#5a4a40','#2b2320',SKIN[2],arms=[(FW,None),(UP,None)],neck='#e8b23a',hat='wool',hatc='#e0702f')
[pigeon(x,y,s,f,c) for x,y,s,f,c in((330,772,.9,1,'#9aa4b4'),(366,796,.95,-1,'#e8ecf0'),(338,806,.9,1,'#8a94a8'),(300,816,.85,-1,'#9aa4b4'))]
puddle(476,848,78,'#a9d0e4');P('M448 838L452 862H486L490 838Z','#c6aa7a','opacity=".75"');[R(449+i*8,858,4,5,'#c6aa7a','opacity=".8"') for i in range(5)];litter(400,560,826,880,9,1.4)
litter(230,700,812,896,38,1.5);blowing(4,190,300,450,640,.9);blowing(6,530,690,300,520,.9)
# ---- the gateway we look through: big worn blocks in rows, wedge stones round the arch
A('<g transform="matrix(1.515 0 0 1.515 -197 0)">')
GB=('#a88b6a','#947758','#b99b78','#9f8262','#866a4e','#c2a684','#8f7a66');GD='#4a392b'
IL=[(266,146),(262,200),(256,260),(248,340),(240,410),(234,480),(228,600)];IR=[(568,146),(582,200),(592,260),(602,330),(612,400),(624,470),(634,540),(640,600)]
ARC=[(415+155*math.cos(a)*(1 if math.cos(a)<0 else .99),150-88*math.sin(a)) for a in [math.pi*(1-i/15) for i in range(16)]]
def xin(E_,y):
    for (x0,y0),(x1,y1) in zip(E_,E_[1:]):
        if y<=y1:return x0+(x1-x0)*max(0,(y-y0)/(y1-y0))
    return E_[-1][0]
P('M120 -10H760V610H640L'+'L'.join(f'{x} {y}' for x,y in reversed(IR))+'L'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in reversed(ARC))+'L'+'L'.join(f'{x} {y}' for x,y in IL)+'L228 610H120Z',GD)
def blk(ps,c,hi=1):
    cx=sum(p[0] for p in ps)/len(ps);cy=sum(p[1] for p in ps)/len(ps);q=[(cx+(x-cx)*.95+r.uniform(-1.2,1.2),cy+(y-cy)*.93+r.uniform(-1.2,1.2)) for x,y in ps];d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'Z'
    A(f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>');k=len(o);A(f'<clipPath id="w{k}"><path d="{d}"/></clipPath><g clip-path="url(#w{k})">')
    n=len(q);P(f'M{q[0][0]:.1f} {q[0][1]:.1f}L{q[1][0]:.1f} {q[1][1]:.1f}L{(q[1][0]*.75+cx*.25):.1f} {(q[1][1]*.7+cy*.3):.1f}L{(q[0][0]*.75+cx*.25):.1f} {(q[0][1]*.7+cy*.3):.1f}Z','#fff0cf',f'opacity="{.3*hi:.2f}"');P(f'M{q[2][0]:.1f} {q[2][1]:.1f}L{q[3][0]:.1f} {q[3][1]:.1f}L{(q[3][0]*.7+cx*.3):.1f} {(q[3][1]*.7+cy*.3):.1f}L{(q[2][0]*.7+cx*.3):.1f} {(q[2][1]*.7+cy*.3):.1f}Z','#2f2118','opacity=".3"')
    for _ in range(4):x,y=cx+r.uniform(-22,22),cy+r.uniform(-14,14);E(x,y,r.uniform(1.5,4),r.uniform(1,2),r.choice(('#6b543f','#d9c19c')),'opacity=".45"')
    x,y=cx+r.uniform(-12,4),cy+r.uniform(-8,8);L(f'M{x:.1f} {y:.1f}l{r.uniform(5,11):.1f} {r.uniform(-3,4):.1f}l{r.uniform(3,8):.1f} {r.uniform(-4,3):.1f}','#5f4a38',1.1,'opacity=".6"');Z()
def jamb(E_,xo,rows,side):
    k=lambda y,x,xi:440+(y-440)*(1+.62*abs(x-xi)/110)
    for a,b in zip(rows,rows[1:]):
        xi0,xi1=xin(E_,a),xin(E_,b);w=abs(xo-xi0);cuts=[0]+sorted(r.uniform(.28,.42)*w+(r.uniform(.3,.36)*w)*j for j in range(2))+[w]
        for j,(u,v) in enumerate(zip(cuts,cuts[1:])):
            s=-1 if side<0 else 1;x0a=xi0+s*u;x0b=xi1+s*u;x1a=xi0+s*v;x1b=xi1+s*v;ps=[(x0a,k(a,x0a,xi0)),(x1a,k(a,x1a,xi0)),(x1b,k(b,x1b,xi1)),(x0b,k(b,x0b,xi1))]
            if s<0:ps=[ps[1],ps[0],ps[3],ps[2]]
            c=r.choice(GB);c=c if j else r.choice(('#c2a684','#b99b78','#cdb190'));c=r.choice(('#a39a8e','#8f877c','#b3aa9c')) if side>0 and j==2 else c;blk(ps,c,1 if side<0 else .8)
jamb(IL,112,(120,172,214,252,300,338,376,420,456,508,556,620),-1);jamb(IR,748,(118,160,212,246,296,330,382,414,460,500,552,612),1)
# wedge stones of the arch, two rings
def ringst(R0,R1,n,off,cs,hi):
    for i in range(n):
        a,b=math.pi*(1.02-(i+off)*1.04/n),math.pi*(1.02-(i+1+off)*1.04/n);f=lambda t,q:(415+q*155*math.cos(t),150-q*88*math.sin(t)*(1+.18*(q-1)));blk([f(a,R1),f(b,R1),f(b,R0),f(a,R0)],r.choice(cs),hi)
ringst(1.56,2.35,13,.1,('#8f7355','#a88b6a','#9f8262','#7d634a','#b39674'),.7);ringst(1.0,1.55,17,0,('#b08a5c','#9a7448','#c49c6a','#a87f50','#8a653e','#cfa977'),1)
Z()
# life on the stones: tufts of fern in the joints, a cat in the sun, a robin, leaves blown into the corners
def fern(x,y,s=1):[L(f'M{x} {y}q{a*.5*s:.0f} {b*.9*s:.0f} {a*s:.0f} {b*s:.0f}',c,4*s) for a,b,c in((-24,-6,'#5f7f3a'),(-14,-20,'#7a9a48'),(2,-26,'#5f7f3a'),(16,-18,'#8fae55'),(24,-4,'#6f8f42'))]
for x,y,s in((92,372,1),(140,170,.9),(830,300,1),(770,560,.9),(34,560,1),(866,640,.9),(560,60,.8)):fern(x,y,s)
[(P(f'M{x-w} {y}H{x+w}L{x+w-8} {y+h}H{x-w+6}Z','#8f7a66'),P(f'M{x-w} {y}L{x-w+8} {y-7}H{x+w-8}L{x+w} {y}Z','#d9c19c'),P(f'M{x-w+6} {y+h}H{x+w-8}l-6 8H{x-w+14}Z','#2f2118','opacity=".35"')) for x,y,w,h in((86,718,62,24),(814,460,34,14),(66,258,34,14))];cat(84,718,1.05,'#e08a3a','#b9682a');robin(820,447,1.35,-1);robin(62,247,1.2)
G(842,828,1.25);P('M-60 40V-6H54V40Z','#8f7a66');P('M-60 -6L-50 -18H46L54 -6Z','#c2b09a');P('M-60 -6H-30V40H-60Z','#000','opacity=".18"');Z()
person(842,886,190,'#6f3f6a','#3a3a48','#b9b4ad',SKIN[0],neck='#d9d0b8',hat='wool',hatc='#3f7a52',arms=[(HOLD,None),('M18 -108Q30 -92 20 -84',None)]);G(842,776,1);R(-16,-6,34,22,'#fffaf0','rx="2" transform="rotate(-6)"');L('M-10 2l22 -2M-10 8l18 -2','#8aa0b4',2.4);Z()
pile(96,892,1.35);pile(180,896,.9);pile(752,896,.95);litter(0,300,872,898,14,1.7);litter(640,900,880,898,8,1.6);hedgehog(206,884,1.1,1);blowing(5,40,250,480,640,1.2)
