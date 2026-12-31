# from the photo: the long cellar in Gaia. Rows of casks lying at the left, big upright vats on white stone blocks at the right, slab floor, white back wall with casks, dark ceiling with a few warm lamps. Visitors in coats taste the wine
FALL=False;IN=1;GR='none';SK=0
skyf('night',77,10)
A('<defs><radialGradient id="lg"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset=".25" stop-color="#ffc96a" stop-opacity=".45"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient><radialGradient id="dk" cx=".5" cy=".55" r=".75"><stop offset=".55" stop-color="#1a0d08" stop-opacity="0"/><stop offset="1" stop-color="#1a0d08" stop-opacity=".5"/></radialGradient></defs>')
VX,VY=440,420;px=lambda a:VX+(a-775)*.64;py=lambda b:VY+(b-522)*.72
R(0,0,900,900,'#2a1811')
# ceiling: boards that run to the back, heavy cross beams
P('M-200 -90H1100L545 340H342Z','#3b2419')
for i in range(-9,14):L(f'M{VX+i*110} -60L{VX+i*13} 340','#241510',4)
for i in range(-9,14):L(f'M{VX+i*110+42} -60L{VX+i*13+5} 340','#4f3222',3)
for y,h,c in((20,34,'#7a4e30'),(128,26,'#6d452b'),(206,19,'#5f3c26'),(262,14,'#53341f'),(302,10,'#4a2e1c')):k=(y-420)/-420;R(0,y,900,h,c);R(0,y,900,h*.24,'#a5703f','opacity=".6"');R(0,y+h*.78,900,h*.3,'#1b0f0a','opacity=".7"')
# floor of stone slabs
P('M-260 900L365 516H530L1160 900Z','#b08a55');GP('M-260 900L365 516H530L1160 900Z','#8a6a40','#c9a066')
ys=[516,526,539,556,579,610,652,708,784,960]
for j,(a,b) in enumerate(zip(ys,ys[1:])):
    fx=lambda q,y:VX+q*(y-420)/480
    for i in range(-7,7):
        x0=i*150+(j%2)*75
        P(f'M{fx(x0,a):.0f} {a}L{fx(x0+150,a):.0f} {a}L{fx(x0+150,b):.0f} {b}L{fx(x0,b):.0f} {b}Z',pick(('#c49b62','#b58c55','#d0a86e','#a9814c','#bf965c')),'stroke="#7a5a35" stroke-width="2.2"')
P('M396 516H482L640 900H300Z','#ffe3a0','opacity=".22"')
# back wall, white above, casks stacked in front of it
R(330,342,226,176,'#e9dfcf');R(330,336,226,16,'#8d7a66');P('M342 420Q356 384 374 420V516H342ZM506 420Q524 384 548 420V516H506Z','#bfae98')
with evergreen():
    C(441,386,21,'#fffaf0');C(441,386,21,'none','stroke="#7a1f2e" stroke-width="2.600"');grapes(441,402,.4,('#5a2a6a','#7a3f8c','#a36ab4'),False);L('M441 374q-3 -5 -8 -5M441 374l1 -6','#5a3a20',2);P('M443 372q8 -8 13 1q-6 7 -13 -1Z','#5a8a3a')
def cend(x,y,rx,ry,c='#d3a05a',mark=True):
    E(x,y,rx,ry,'#3a271a');E(x-rx*.06,y,rx*.84,ry*.86,c);E(x-rx*.02,y-ry*.02,rx*.84,ry*.86,'none','stroke="#8a5a2c" stroke-width="1.200"')
    if ry>9:
        for q in(-.5,-.17,.17,.5):h=ry*.84*math.sqrt(1-(q/.86)**2);L(f'M{x+q*rx-rx*.06:.1f} {y-h:.1f}V{y+h:.1f}','#a5733a',max(.8,ry*.018))
    if mark and ry>17:
        w=rx*.52;X=x-rx*.06
        for d,k in((-.4,1),(.42,.72)):
            p=f'M{X-w*k:.1f} {y+ry*d:.1f}';n=4
            for i in range(n):p+=f'l{w*k*.12:.1f} {-ry*pick((.05,.1,.13)):.1f}l{w*k*.14:.1f} {ry*.09:.1f}m{w*k*2/n-w*k*.26:.1f} {ry*pick((0,.02,-.02)):.1f}'
            L(p,'#fff7e6',max(1.100,ry*.02),'opacity=".85"')
        A(f'<text transform="translate({X:.1f} {y+ry*.16:.1f}) scale({rx/ry:.2f} 1) rotate(-4)" font-family="Segoe Print,Comic Neue,Arial,sans-serif" font-size="{ry*.44:.1f}" font-style="italic" text-anchor="middle" fill="#fff7e6" opacity=".95">{pick((1908,1912,1920,1927,1931,1935,1937,1944,1945,1948,1950,1955,1958,1963))}</text>')
for j,y in enumerate((506,482,458,434)):
    for i in range(6):
        x=352+i*34+(17 if j%2 else 0)
        if 340<x<548:C(x,y,13.500,'#4a3020');C(x,y,11,'#e0b478');[L(f'M{x+q} {y-8}v16','#b98a50',1.200) for q in(-4,0,4)]
# ---- casks lying in five rows at the left, from far to near
def body(cx,cy,rx,ry,ln):
    x0=cx-ln;P(f'M{cx:.1f} {cy-ry:.1f}Q{cx-ln*.45:.1f} {cy-ry*1.22:.1f} {x0:.1f} {cy-ry:.1f}V{cy+ry:.1f}Q{cx-ln*.45:.1f} {cy+ry*1.22:.1f} {cx:.1f} {cy+ry:.1f}Z','#5a3c28')
    P(f'M{cx:.1f} {cy-ry:.1f}Q{cx-ln*.45:.1f} {cy-ry*1.22:.1f} {x0:.1f} {cy-ry:.1f}V{cy-ry*.45:.1f}Q{cx-ln*.45:.1f} {cy-ry*.7:.1f} {cx-rx*.7:.1f} {cy-ry*.55:.1f}Z','#8d6440');P(f'M{cx:.1f} {cy+ry:.1f}Q{cx-ln*.45:.1f} {cy+ry*1.22:.1f} {x0:.1f} {cy+ry:.1f}V{cy+ry*.4:.1f}Q{cx-ln*.45:.1f} {cy+ry*.6:.1f} {cx-rx*.7:.1f} {cy+ry*.5:.1f}Z','#36221a')
    if ry>14:
        for q in(.1,.26,.62):a=cx-ln*q;h=ry*(1.03+.35*q*(1-q));L(f'M{a:.1f} {cy-h:.1f}Q{a-rx*1.0:.1f} {cy:.1f} {a:.1f} {cy+h:.1f}','#231714',max(1.6,ry*.085));L(f'M{a-1:.1f} {cy-h*.95:.1f}Q{a-rx*.6:.1f} {cy-h*.7:.1f} {a-rx*.72:.1f} {cy-h*.4:.1f}','#8f7a68',max(1,ry*.022))
for i in range(22,-2,-1):
    for r,(k,off) in enumerate(((.64,.1),(.2,-.1),(-.24,.1),(-.66,-.1),(-1.08,.1))):
        z=1.414+.43*i+off;zz=z-.2
        if zz<.5:continue
        a=1000/z;rx=(1000/(z-.2)-1000/(z+.2))/2*.64;ry=a*.195*.72;cx=VX-a*.64;cy=VY+a*k*.72
        if cx+rx<-4 or cy+ry<-6:continue
        body(cx,cy,rx,ry,a*.36);cend(cx,cy,rx,ry,pick(('#d3a05a','#c98f4a','#dcae6c','#bf8642')))
# ---- vats of red-brown wood with black hoops, on white blocks
def vat(cx,yt,yb,ht,hb,hoops,mk=0):
    k=len(o);sg=lambda y,h:(y-VY)*h*.0016
    d=f'M{cx-ht} {yt}Q{cx} {yt+2*sg(yt,ht):.1f} {cx+ht} {yt}L{cx+hb} {yb}Q{cx} {yb+2*sg(yb,hb):.1f} {cx-hb} {yb}Z';A(f'<clipPath id="vt{k}"><path d="{d}"/></clipPath><g clip-path="url(#vt{k})">');R(cx-hb,yt-90,2*hb,yb-yt+200,'#9a4428')
    a=-1.45
    while a<1.45:
        b=a+rnd(.1,.17);x0,x1=math.sin(a),math.sin(b);c=pick(('#b5552f','#a5482a','#8f3a22','#c4653a','#9a4024','#ad5230'));P(f'M{cx+x0*ht:.1f} {yt-90}L{cx+x1*ht+.6:.1f} {yt-90}L{cx+x1*hb+.6:.1f} {yb+90}L{cx+x0*hb:.1f} {yb+90}Z',c);L(f'M{cx+x0*ht:.1f} {yt-90}L{cx+x0*hb:.1f} {yb+90}','#5f2414',1.600);a=b
    P(f'M{cx-hb} {yt-90}H{cx-ht*.62}L{cx-hb*.66} {yb+90}H{cx-hb}Z','#2a100a','opacity=".34"');P(f'M{cx-ht*.34} {yt-90}H{cx-ht*.06}L{cx-hb*.05} {yb+90}H{cx-hb*.36}Z','#ffb070','opacity=".2"')
    for q in hoops:
        y=yt+(yb-yt)*q;h=ht+(hb-ht)*q;w=max(3,(yb-yt)*.034);L(f'M{cx-h-3} {y}Q{cx} {y+2*sg(y,h):.1f} {cx+h+3} {y}','#1f1614',w);L(f'M{cx-h-3} {y-w*.28:.1f}Q{cx} {y+2*sg(y,h)-w*.28:.1f} {cx+h+3} {y-w*.28:.1f}','#6d5c54',max(1,w*.16),'opacity=".7"')
    Z()
HP=(.03,.2,.38,.58,.78,.96)
def blk(x,y0,w,y1):R(x,y0,w,y1-y0,'#e6dccd');R(x+w*.72,y0,w*.28,y1-y0,'#b5a48f');[R(rnd(x+2,x+w*.6),rnd(y0+3,y1-5),4,2,'#c4b6a2') for _ in range(int(w/3))]
for cx,yt,yb,ht,hb in((519,388,494,14,18),(538,370,502,24,29),(569,348,512,36,43),(612,326,520,50,62)):
    blk(cx-hb*.8,yb,hb*.4,yb+(yb-420)*.34);vat(cx,yt,yb,ht,hb,HP)
P('M668 545L700 545V640H668Z','#8f8070');blk(604,540,34,614);blk(660,548,30,628);P('M588 548H706V562H588Z','#d3c6b2');vat(698,275,541,87,106,HP)
P('M690 596L900 640V672L690 616Z','#d9cdb9');P('M690 616L900 672V682L690 622Z','#7a6a58');blk(704,616,58,742);blk(822,650,72,800);vat(862,152,580,144,178,HP)
# lamps with their light
def lampc(x,y0,y,s):L(f'M{x} {y0}V{y-14*s}','#1b0f0a',2.600);P(f'M{x-26*s} {y}Q{x-22*s} {y-18*s} {x} {y-19*s}Q{x+22*s} {y-18*s} {x+26*s} {y}Z','#b5452f');P(f'M{x-26*s} {y}Q{x-22*s} {y-18*s} {x} {y-19*s}Q{x-10*s} {y-14*s} {x-9*s} {y}Z','#7a2a1c');E(x,y,26*s,6*s,'#fff3c4');C(x,y+3*s,8*s,'#fffdf0');E(x,y+20*s,118*s,92*s,'url(#lg)')
lampc(417,46,104,1.35);lampc(536,230,274,.7);lampc(432,306,333,.42);lampc(250,146,196,.8) if 0 else None
# bunches of dried vine shoots with red leaves on the first beam, for the end of the harvest
def garl(x0,x1,y):
    L(f'M{x0} {y}Q{(x0+x1)/2} {y+46} {x1} {y}','#6d4a30',5)
    for i in range(9):t=(i+.5)/9;x=x0+(x1-x0)*t;yy=y+46*2*t*(1-t);leaf(x,yy+4,1.35,pick(('#c9452f','#e08a35','#e8b23a','#a5342f','#d9622f')),rnd(120,240),'maple')
garl(470,890,34);garl(158,392,34);[grapes(x,y,.72,leaf_=False) for x,y in((594,110),(764,110),(275,112))]
R(0,0,900,900,'url(#dk)')
# far visitors with their guide in the aisle
for x,y,h,t,l,f,hh in((386,606,88,'#3f7a52','#3a3f4f',1,'wool'),(420,612,92,'#8a3f5f','#4a3a30',1,None),(486,614,94,'#2d2f3a','#23232c',-1,None)):person(x,y,h,t,l,pick(('#4a3426','#8a5a2c')),pick(SKIN),neck=pick(WARM),hat=hh,f=f,arms=[(HOLD,None),(FW if f<0 else HIPR,None)])
litter(150,890,720,896,26,1.5,('#c9452f','#e08a35','#e8b23a','#a5342f'))
# ---- the cooper drives a hoop down on a new cask
def upc(x,y,s,c=('#d9a45f','#b57f42','#eec084')):
    G(x,y,s);E(0,2,50,9,'#000','opacity=".3"');P('M-40 -100Q-56 -50 -40 0Q0 12 40 0Q56 -50 40 -100Z',c[0]);P('M-40 -100Q-56 -50 -40 0Q-30 4 -20 5Q-32 -50 -20 -96Z',c[1]);[L(f'M{a*.84} -98Q{a*1.18} -50 {a*.84} 5','#8a5a2c',1.800) for a in(-34,-20,-6,8,22,35)];[L(f'M{-w} {y_}Q0 {y_+13} {w} {y_}','#33302f',7) for w,y_ in((42,-90),(48,-70),(48,-30),(42,-9))];E(0,-100,40,9,'#8a5a2c');E(0,-100,34,6.500,c[2]);Z()
person(214,892,186,'#e9dfc8','#4a5a6a','#8a8378',SKIN[1],hat='flat',beard='#b9b4ad',apron='#8a5430',vest='#5a4636',arms=[(HIP,None),(UPR,None)]);L('M259 712L250 668','#6b4a34',7);P('M226 668L268 660L272 676L230 685Z','#8f9298');upc(316,890,.96);R(300,786,30,8,'#6b4a34','rx="2" transform="rotate(-8 315 790)"');E(330,786,0.1,0.1,'#fff')
# ---- visitors and the lady who pours at the tasting cask
person(438,888,178,'#b5542a','#3a4a6a','#4a3426',SKIN[0],skirt=True,neck='#f3e6cd',hat='wool',hatc='#2f6a8f',arms=[(DN,None),(FW,None)]);person(526,882,190,'#2f4f6a','#3a3034','#d8d4cc',SKIN[0],neck='#e0a83a',arms=[(HOLD,None),(UPR,None)],beard='#d8d4cc')
glass(497,776,.52,'#a5421f');glass(573,700,.6,'#8a1f3c')
L('M392 800L380 886','#4a3a30',4);P('M388 800Q376 840 381 880Q392 842 396 802Z','#c9452f');L('M392 800q2 -14 12 -10','#8d5a36',5);E(376,890,26,5,'#8a6a45')
person(746,888,180,'#23232c','#2f2a33','#5f3a28',SKIN[1],skirt=True,neck='#a51f2c',arms=[(FWL,None),(HOLDR,None)],bun=True)
upc(650,896,1.12,('#a5703f','#7f522c','#c9955a'));E(650,784,58,12,'#6b4126');E(650,781,58,12,'#b97f48');E(650,780,50,9,'#cb935a')
wine(626,784,.66,'#231a1c','#f3e6cd','#a5421f');wine(688,783,.62,'#3a1620','#f3e6cd','#a51f2c');glass(655,788,.62,'#b5562a');glass(604,790,.0001) if 0 else None
[nut(a,b,.75,r_) for a,b,r_ in((668,790,10),(676,786,-30),(664,784,40))];P('M598 788l22 -9l8 7l-6 6h-20Z','#f0cf6a');P('M598 788l22 -9l1 5l-20 9Z','#ffe9a0')
# crate with bottles in straw, a basket of roasted chestnuts, a cat, vine leaves on the floor
P('M806 850H896V894H806Z','#b5803f');[L(f'M806 {y}H896','#7a4f28',2.400) for y in(864,879)];[L(f'M{810+i*7} 850q{rnd(-6,6):.0f} -10 {rnd(-8,8):.0f} -16','#f0d584',2.600) for i in range(13)];[wine(x,852,.5,'#231a1c','#f3e6cd',c) for x,c in((826,'#a51f2c'),(850,'#a5421f'),(875,'#c98a1c'))];R(806,850,90,14,'#c9955a')
basket(110,886,1.05,'chestnuts');cat(42,892,.86,'#e08a3a','#b9682a')
