# from the photo: the thatched houses of Santana seen from the garden path: tall tree fern at the left, two steep houses with the white front turned to the right, red door and small red window in blue frames, red foot, fence of crooked branches, dark cobbles, the white house with the orange roof far right; a grey-blue October day after the rain
import re
skyf('rainy',613,420);GR='floor';SK=2;GREEN=.35
def crag(pts,cs,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',lean=0,e=''):
    """rock face of broken stone inside the outline pts; bed: number of layers, lean: how much the layers sink to the right"""
    q=random.Random(seed);d=pts if isinstance(pts,str) else 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);ns=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)] if isinstance(pts,str) else [v for p in pts for v in p];xs=ns[0::2];ys=ns[1::2];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y+(x-min(xs))*lean:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {w*.85*lean+q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def clipd(d):k=len(o);A(f'<clipPath id="z{k}"><path d="{d}"/></clipPath><g clip-path="url(#z{k})">')
def foam(x,y,w,s=1,seed=1,slope=0):
    q=random.Random(seed);n=max(2,int(w/(9*s)))
    for i in range(n):t=i/n;C(x+w*t,y+w*t*slope+q.uniform(-4,5)*s,q.uniform(4,9)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
def para(x,y,s,c,c2='#fff'):G(x,y,s);E(6,0,34,6,'#000','opacity=".14"');L('M0 0L-6 -70','#8d5a36',4);P('M-52 -62Q-40 -104 -8 -108Q30 -106 42 -70Q-4 -84 -52 -62Z',c);P('M-24 -71Q-20 -100 -8 -108Q8 -100 14 -75Q-6 -80 -24 -71Z',c2);Z()
def towel(x,y,w,c,c2):P(f'M{x} {y}h{w}l{w*.22} {w*.34}h{-w}Z',c);[P(f'M{x+w*(.1+i*.24)} {y}h{w*.1}l{w*.22} {w*.34}h{-w*.1}Z',c2) for i in range(4)]
def along(pts,t):
    """point at the height y=t on the line pts (sorted by y)"""
    for a,b in zip(pts,pts[1:]):
        if a[1]<=t<=b[1]:return a[0]+(b[0]-a[0])*(t-a[1])/max(1e-6,b[1]-a[1])
    return pts[-1][0]
def gc(x,y,s,c='#f4f6f5',d='#b5c3cc'):pc(x,y,s,c,d)
for x,y,s in((330,64,.9),(560,46,.7),(770,84,.95),(470,150,.62),(664,176,.6),(880,190,.5)):gc(x,y,s)
P('M430 0L520 0L700 330L520 330Z','#fff3cf','opacity=".20"');P('M600 0L660 0L880 330L780 330Z','#fff3cf','opacity=".16"');birds((420,214,1.2),(612,110,1.2),(650,132,1),(860,26,1.1));gc(258,206,.0001)
# green slopes behind, half in mist
with evergreen():
    ridge(330,16,'#8aa79a',4);ridge(372,14,'#6d9279',9)
    random.seed(4);[bush(rnd(0,900),rnd(392,430),rnd(18,30),*pick((('#2f5f3f','#4a8050','#7dA565'),('#3f6a3a','#5f8f4a','#93b562'),('#35603f','#547f55','#86a46a')))) for _ in range(46)]
mist(560,352,300,.5);mist(820,372,200,.45)
# ---- fern leaves
def frond(x,y,l,a0,bend,w=.24,cs=('#2f6b3a','#4f9447'),st='#5f7a3a',n=18):
    """one fern leaf from (x,y): starts at the angle a0 (0 right, -90 up) and bends down by bend degrees"""
    a=math.radians(a0);px,py=x,y;pts=[(x,y,a)];d=l/n
    for i in range(n):a+=math.radians(bend)/n;px+=d*math.cos(a);py+=d*math.sin(a);pts.append((px,py,a))
    for s_ in(1,-1):
        for i,(u,v,b) in enumerate(pts[1:],1):
            q=l*w*math.sin(3.14*min(1,(i+1.2)/(n+1.6)))**.8;L(f'M{u:.0f} {v:.0f}l{q*math.cos(b+s_*1.05):.0f} {q*math.sin(b+s_*1.05):.0f}',cs[0] if s_*math.cos(b)>0 else cs[1],max(2,l*.036))
    L('M'+'L'.join(f'{u:.0f} {v:.0f}' for u,v,_ in pts),st,max(1.8,l*.02))
def treefern(x,y,h,r,lean=0,n=11,cs=('#2c6236','#4a8f43'),dry=2):
    tx=x+lean;P(f'M{x-r*.075} {y}Q{x+lean*.3-r*.05} {y-h*.5} {tx-r*.05} {y-h}H{tx+r*.05}Q{x+lean*.3+r*.05} {y-h*.5} {x+r*.09} {y}Z','#5a4334')
    [L(f'M{x+lean*(i/14)**1.4-r*.055:.0f} {y-h*i/14:.0f}l{r*.05:.0f} {-r*.03:.0f}l{r*.06:.0f} {r*.03:.0f}','#3f2f26',2.6) for i in range(1,14)]
    for i in range(dry):frond(tx,y-h+4,r*.55,(150,30,100)[i%3],(-60,60,-10)[i%3],.2,('#8a6237','#a57c45'),'#6b4a2f',12)
    for i in range(n):t=i/(n-1);a=-176+172*t;frond(tx,y-h,r*(1.02 if i%2 else .86),a,(74 if a>-90 else -74)*(1-.45*abs(1-abs(a+90)/90)),.23,cs)
# the big dark tree in the corner, small tree fern
with evergreen():
    P('M-10 560Q24 420 14 300L52 300Q56 420 70 560Z','#4a3a30')
    P('M-10 -10H92Q150 40 138 110Q160 190 128 260Q120 330 60 352Q20 372 -10 356Z','#2b5f3c');r_=random.Random(5)
    for _ in range(150):a=r_.uniform(0,6.28);q=math.sqrt(r_.random());x,y=14+112*q*math.cos(a),170+186*q*math.sin(a);C(x,y,r_.uniform(9,19),r_.choice(('#1f4a33','#2b5f3c','#3a7547','#24553a')))
    for _ in range(60):a=r_.uniform(0,6.28);q=math.sqrt(r_.random());x,y=14+112*q*math.cos(a),160+180*q*math.sin(a);C(x,y,r_.uniform(3,6),r_.choice(('#6fa055','#4f8a4b')))
    treefern(80,560,150,96,8,9,('#4f8238','#7fae48'),1)
# white house with the orange roof, far right
R(796,232,110,170,'#f7f5ee');R(796,232,22,170,'#d5d8dc');P('M776 236L872 176L910 168V226L800 244Z','#e0672f');P('M776 236L872 176L880 182L800 244Z','#a8451f');[R(a,b,20,30,'#3f4a5a') for a in(826,866) for b in(256,322)];[R(a-2,b+30,24,4,'#fff') for a in(826,866) for b in(256,322)];L('M700 246Q800 222 900 214','#6d7a86',1.5)
with evergreen():
    [bush(x,y,22,'#2f5f35','#4a8543','#79ab55') for x,y in((716,408),(750,404),(786,408),(822,404),(858,408),(892,404))];R(700,408,200,46,'#3f7a3f')
    [bush(x,y,17,'#35682f','#548f43','#86b55a') for x,y in((712,436),(742,440),(774,434),(806,440),(838,436),(870,440),(896,434))]
# ---- a thatched house, in the measures of the photo (origin: middle of the door at the ground)
def san(x,y,s,cs=('#b9975c','#d3b476','#94743f','#e0c78d','#a5834b'),seed=1,det=True):
    q=random.Random(seed);G(x,y,s);E(-20,6,112,9,'#000','opacity=".22"')
    P('M-108 -22H62V6H-104Z','#c4281d');P('M-108 -22H-62V6H-104Z','#9a1c14')
    side='M10 -190L-86 -160L-143 -48L-136 -20L-66 -20L4 -150Z';P(side,cs[0]);clipd(side)
    for i in range(210):
        t=q.random();u=q.random();ax,ay=-86+96*t,-160-30*t;bx,by=-140+74*t,-20;px=ax+(bx-ax)*u;py=ay+(by-ay)*u;dx,dy=(bx-ax),(by-ay);k=q.uniform(.08,.2);L(f'M{px:.1f} {py:.1f}l{dx*k:.1f} {dy*k:.1f}',q.choice(cs[1:]),q.uniform(1.2,2.6),'opacity=".85"')
    for u in(.2,.42,.64,.85):L(f'M{-86-54*u:.0f} {-160+140*u:.0f}Q{-40-60*u:.0f} {-178+146*u:.0f} {10-76*u:.0f} {-190+170*u:.0f}','#7d6034',2,'opacity=".55"')
    P('M-143 -48L-136 -20L-66 -20L-62 -30L-134 -36Z','#6f5530','opacity=".55"');Z();P('M-88 -156Q-90 -168 -78 -168L6 -196Q14 -196 14 -186L10 -178L-84 -150Z',cs[2])
    P('M0 -152L58 -20H-64Z','#fffdf7');P('M0 -152L-64 -20H-50L2 -134Z','#d9dfe4')
    band='M8 -194L76 -26L56 -18L0 -150L-62 -18L-78 -20L-4 -188Z';P(band,cs[3]);clipd(band)
    for i in range(150):t=q.random();f_=q.choice((1,-1));X_=(8+66*t) if f_>0 else (0-74*t);Y_=-190+168*t;ln=q.uniform(10,22);X_-=f_*q.uniform(0,20);L(f'M{X_:.1f} {Y_:.1f}l{f_*ln*.4:.1f} {ln:.1f}',q.choice((cs[0],cs[2],cs[1])),q.uniform(1.2,2.4),'opacity=".8"')
    Z();L('M8 -194L76 -26M0 -150L56 -18','#7d6034',1.8,'opacity=".6"')
    B,RD='#1f5fae','#d42a1e'
    R(-14,-126,25,42,B);R(-10,-122,17,34,RD);R(-10,-122,6,34,'#a81d14')
    R(-19,-80,34,80,B);R(-14,-75,24,75,RD);R(-14,-75,8,75,'#a81d14');[R(-10,-68+i*24,16,18,'none','stroke="#8f140d" stroke-width="1.6"') for i in range(3)];C(6,-36,1.8,'#f4c02a')
    for a in(-46,20):R(a,-60,24,31,B);R(a+3,-57,18,25,'#2f5a3f');L(f'M{a+12} -57v25M{a+4} -50h16M{a+4} -44h16M{a+4} -38h16','#1d3f2b',1.4)
    Z()
# third house small, half behind a little tree
G(742,420,.62);P('M-60 0L-20 -106L40 -120L96 0Z','#9a8f7a');[L(f'M{-18+i*10} {-104-i*2}L{-54+i*14} -4',('#7d735f','#b5aa92')[i%2],2.4) for i in range(7)];P('M44 -92L78 0H8Z','#fffdf7');R(34,-60,18,24,'#1f5fae');R(37,-57,12,18,'#d42a1e');P('M40 -120L100 0H84L42 -92L10 0H-2Z','#b5a27a');Z()
with evergreen():R(690,396,7,40,'#5a4334');bush(694,378,30,'#2f5f35','#4a8543','#79ab55')
random.seed(9);san(640,540,1.42,('#8f7f68','#a99a80','#6f604c','#b8a98e','#7d6d57'),3)
# lawn behind the fence
GP('M0 520Q200 500 420 528T900 500V700H0Z','#7fae4a','#5d8f3a');san(372,580,1.82,seed=2)
with evergreen():P('M0 532Q60 506 150 522T250 548L236 590H0Z','#3f6f42');[bush(x,y,r,'#3a6a45','#54875a','#86ad78') for x,y,r in((20,548,24),(64,540,26),(112,548,26),(158,552,24),(204,560,22),(238,572,16))]
with evergreen():treefern(140,566,372,150,16,13,('#2f6b3a','#4f9447'),2)
# man on a ladder who mends the thatch with fresh straw
L('M170 604L234 392M200 610L262 398','#a5703a',6);[L(f'M{176+i*8.8:.0f} {584-i*29}l30 6','#c08a4a',5) for i in range(7)]
back(224,520,118,'#2f5f7a','#5a4a3a','#4a3426',SKIN[1],arms=[('M-18 -108Q-30 -124 -22 -140',None),('M18 -108Q36 -122 48 -136',None)],hat='flat')
def sheaf(x,y,s,r=0):
    G(x,y,s,1,r)
    for i in range(13):a=(i-6)*3.4;L(f'M{a*.9:.1f} 0Q{a*.35:.1f} -34 {a*1.35:.1f} -78',('#d9b25a','#efcf7f','#c4973f')[i%3],3.4);E(a*1.4,-82,2.8,7,('#c4973f','#e3bd63')[i%2])
    R(-13,-38,26,7,'#a5452f','rx="3"');Z()
sheaf(272,384,.5,64)
# fence of crooked branches before the houses
def twig(x0,x1,y0,y1,n,h,w=5):
    q=random.Random(int(x0+y0));c=('#9a8873','#b9a78f','#7d6b58')
    for i in range(n+1):
        t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;L(f'M{x:.0f} {y:.0f}q{q.uniform(-5,5):.0f} {-h*.5:.0f} {q.uniform(-4,4):.0f} {-h:.0f}',c[i%3],w*1.25)
        if i<n:u=x0+(x1-x0)*(i+1)/n;v=y0+(y1-y0)*(i+1)/n;L(f'M{x:.0f} {y-h*.12:.0f}Q{(x+u)/2+6:.0f} {(y+v)/2-h*.36:.0f} {u:.0f} {v-h*.86:.0f}',c[1],w);L(f'M{x:.0f} {y-h*.86:.0f}Q{(x+u)/2-6:.0f} {(y+v)/2-h*.6:.0f} {u:.0f} {v-h*.1:.0f}',c[0],w)
    L(f'M{x0-8} {y0-h*.9:.0f}'+''.join(f'Q{x0+(x1-x0)*(i+.5)/n:.0f} {y0+(y1-y0)*(i+.5)/n-h*(1.02 if i%2 else .82):.0f} {x0+(x1-x0)*(i+1)/n:.0f} {y0+(y1-y0)*(i+1)/n-h*.92:.0f}' for i in range(n)),c[1],w*1.2)
twig(430,820,618,548,8,40,4.4);twig(250,330,612,622,2,38,4.4)
# ---- the dark cobbles, wet
RD='M900 566Q740 590 640 640Q520 690 476 740Q520 820 560 905H905V566Z';P(RD,'#4f4a4a');clipd(RD);q=random.Random(8);y=566;h=9
while y<905:
    k=(y-520)/380;x=440-q.uniform(0,40)
    while x<910:w=q.uniform(26,40)*(.42+k*1.05);R(x,y,w-3,h-2.6,q.choice(('#7f7876','#6d6766','#8f8885','#77706f','#9a9390')),f'rx="{3+3*k:.0f}"');(L(f'M{x+w*.2:.0f} {y+h*.25:.0f}h{w*.4:.0f}','#d5dde2',2,'opacity=".6"') if q.random()<.5 else None);x+=w
    y+=h;h*=1.085
Z();L('M900 566Q740 590 640 640Q520 690 476 740Q520 820 560 905','#3d3836',11);L('M900 562Q740 586 640 636Q520 686 474 738','#8f8885',4)
litter(600,900,690,890,16,1.5,('#d9822b','#c9553a','#e0a83a','#a5622a'));puddle(600,730,40,'#c3d6df');puddle(664,846,60,'#c3d6df')
# lawn in front, flower bed with the last blue flowers, chrysanthemums and rusty ferns
GP('M0 590Q260 584 470 640Q560 640 610 634Q520 690 476 742Q520 820 560 905H-5Z','#86ad4a','#567f35');litter(250,590,632,700,26,1.2,('#d9822b','#c9553a','#e0a83a','#a5622a'));random.seed(6)
lamp(752,470,.82);person(818,636,96,'#e0a83a','#3f4f6a','#4a3426',SKIN[1],neck='#c9452f');person(858,644,94,'#8a4a8f','#2d3340','#8a5a2c',SKIN[0],skirt=True,neck='#e8dcc0',arms=[(HOLD,None),(UPR,None)])
# farmer with the harvest for the loft: wheelbarrow, corn, sweet potatoes, pumpkins
person(352,742,152,'#c9452f','#5a4a3a','#b9b4ad',SKIN[1],hat='wool',hatc='#8a6a4a',vest='#6b5140',arms=[(DN,None),(FW,None)],beard='#d8d4cc');barrow(446,752,1.05,1);[pumpkin(x,y,s) for x,y,s in((428,712,.62),(462,710,.7),(446,694,.55))]
basket(300,756,.95,'corn');sheaf(276,700,.0001);[sheaf(x,y,s,r) for x,y,s,r in((250,676,1,-10),(276,680,1,6),(232,684,.95,-20))]
P('M0 700Q150 660 300 760Q420 820 500 905H-5Z','#3f5f33')
with evergreen():
    for x,y,l,a,b,c in((60,850,150,-120,-50,0),(60,850,160,-75,40,0),(60,850,150,-40,56,1),(60,850,140,-150,-40,1),(66,850,120,-98,8,0)):frond(x,y,l,a,b,.2,(('#5f8f3a','#8fbf4f'),('#a5622a','#cf8a3f'))[c],'#6b5a2f',17)
def mum(x,y,r,cs):
    C(x,y,r,cs[0]);[E(x+r*.62*math.cos(i*.698),y+r*.62*math.sin(i*.698),r*.42,r*.3,cs[1],f'transform="rotate({i*40} {x+r*.62*math.cos(i*.698):.1f} {y+r*.62*math.sin(i*.698):.1f})"') for i in range(9)];C(x,y,r*.4,cs[2])
kk=len(o)
for i in range(60):
    x=q.uniform(140,440);lo=728+max(0,(x-150))*.42+(8 if x>300 else 0);y=q.uniform(lo,896);mum(x,y,q.uniform(8,13),(('#4f5fc0','#8fa0ea','#f4d35a'),('#5a6ad0','#a5b5f2','#f4d35a'),('#d9d8f0','#ffffff','#8a6ad0'))[i%3])
for x,y in((150,716),(172,730),(192,742),(20,734),(44,722),(70,716),(96,712),(122,712)):mum(x,y,12,(('#b5452f','#e0762f','#f4c14b'),('#a5358a','#d95fae','#f4d35a'))[x%4//2])
KEEP.append((kk,len(o)))
# branch fence in front, running out of the picture, as in the photo
for w,c in((17,'#8a7864'),(9,'#c2b19a')):
    L('M452 716Q470 742 500 756T548 800T586 860T600 910',c,w);L('M462 760Q480 790 512 806T560 880',c,w*.72)
[L(d,c,w) for d in('M456 806V712','M484 838L488 742','M522 880L528 772','M566 910L574 836') for c,w in(('#6d5c4b',13),('#a5937c',6))]
# two on the bench, seen from behind
A('<clipPath id="bk"><rect x="0" y="520" width="200" height="134"/></clipPath><g clip-path="url(#bk)">');back(56,712,136,'#6f8a9f','#4a4a55','#d9d5cc',SKIN[0],arms=[('M-19 -110Q-30 -92 -26 -74',None),('M19 -110Q32 -92 34 -74',None)],hat='flat');back(114,712,132,'#d9a5a0','#4a3a50','#4a3426',SKIN[1],arms=[('M-19 -110Q-28 -92 -26 -74',None),('M19 -110Q30 -92 28 -74',None)],bun=True);Z();[L(d,'#4a4a55',11) for d in('M46 658V690','M66 658V690')];[L(d,'#4a3a50',11) for d in('M106 658V688','M124 658V688')];[E(x,692,10,5,'#3a2a20') for x in(46,66,106,124)]
[L(d,c,w) for d in('M10 610Q80 600 156 610','M12 634Q80 628 154 634','M10 658Q80 652 156 658','M14 604L10 700','M152 604L158 704','M84 604V656') for c,w in(('#7d6b58',9),('#b9a78f',4.5))]
# walkers with umbrella on the wet stones, a cat
person(716,824,168,'#c9301f','#3a4a5e','#4a3426',SKIN[0],skirt=True,neck='#f3e6cd',arms=[(HOLD,None),(UPR,None)]);umbrella(756,662,1.05,'#2c6fb0','#f3e6cd');person(800,832,116,'#f4b41a','#2f5f8f','#8a5a2c',SKIN[1],hat='wool',hatc='#c9452f',arms=[(FWL,None),(DNR,None)])
[E(x,896,13,6,c) for x,c in((744,'#c9301f'),)] if 0 else None
cat(868,884,.95,'#e08a3a','#b9682a',-1);blowing(3,690,780,240,330,1.1)
