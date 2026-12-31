# from the photos: tall square golden-grey granite tower with a low tiled roof, dark slatted openings under the eaves, stone box on corbels, twin window, saint in a niche and a wide arched passage onto the bridge; behind it the humped bridge with pointed arches and square cutwaters over the Varosa
skyf('fallgold',234,420);GR='floor';SK=1
lowsun(250,70,38);pc(90,60,.6,'#fff8ea','#f0cfa5');pc(350,96,.44,'#fff8ea','#f0cfa5');pc(822,50,.62,'#fff8ea','#f0cfa5');birds((846,112,1.4),(800,104,1.1),(888,86,1));vee(170,150,1,7);birds((330,168,1.1),(560,30,1.1),(700,60,1),(620,44,.8))
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
ST_=('#b79f72','#a48d63','#c7b184','#957f5a','#ad9468','#bfa87c');MO='#7d6a4a'
# valley side with woods, terraces and houses
ridge(214,20,'#b3a893',3,step=110,to=460);woods(262,40,16,28,22,0,410);woods(262,14,14,26,24,780,900)
GP('M0 300Q120 270 230 300T420 330V700H0Z','#b59a55','#93803f');GP('M780 300Q840 280 900 296V760H780Z','#b59a55','#93803f')
for j in range(4):L(f'M{0} {322+j*26}Q{120} {304+j*26} {250+j*10} {330+j*24}','#cbb98f',5);[C(x,y,rnd(5,8),pick(('#c9553a','#e0a83a','#d9822b','#b5452f','#a9b03f'))) for x,y in[(a,322+j*26-18*math.sin(a/250*3.1)+a*.03-7+rnd(-2,2)) for a in range(4,244+j*8,9)]]
house(262,372,66,34,'#fffdf6','#cf5a3a',n=3,rows=1);cot(196,300,34,26,'#fffaf0','#c9553a');smoke(312,338,90,16,.6,'#fff',3);ft(238,372,.62,'red');cyp(340,378,66);house(830,396,90,46,'#fbf3e2','#cf5a3a',n=3,rows=1,door=2);ft(806,380,.7,'gold')
woods(446,30,14,26,16,0,380);woods(470,16,14,26,20,790,900,('#c98a2f','#d9a53f','#b5653a','#8f8a3a'))
# village at the far end of the bridge: stone houses, brown tiled roofs
for x,y,w,h,c,f in((20,560,96,62,'#d9ccb0','#a5583c'),(112,588,86,54,'#efe4cc','#b5653f'),(192,574,70,58,'#c9bb9c','#a5583c'),(262,602,80,50,'#f3e9d3','#c9603f')):house(x,y,w,h,c,f,n=3,rows=1,g='#4a5a6a')
woods(602,26,11,20,10,0,380,('#c98a2f','#d9a53f','#b5653a','#e0b84a','#a9983a'))
# the river Varosa
i='rv';A(f'<defs>{grad(i,(0,"#b9b489"),(.35,"#7f9f97"),(1,"#3f6f7a"))}</defs>');R(0,640,900,260,f'url(#{i})')
# bridge
B=[(400,664),(344,640),(262,612),(190,604),(104,618),(20,648),(-10,662)]
def blk(ps,seed,bw=22,bh=13,cs=ST_,slope=0):
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">');P(d,MO);y=min(ys)-abs(slope)*(max(xs)-min(xs))
    while y<max(ys)+20:
        x=min(xs)-r.uniform(0,bw)
        while x<max(xs):w=bw*r.uniform(.6,1.4);yy=y+slope*(x-min(xs));pg([(x,yy),(x+w-1.6,yy+slope*w),(x+w-1.6,yy+slope*w+bh-1.6),(x,yy+bh-1.6)],r.choice(cs));x+=w
        y+=bh
    Z()
KE=len(o);blk(B+[(-10,748),(400,818)],3)
L('M400 684L344 662L262 636L190 628L104 640L20 668L-10 682','#6f5e40',3.4);L('M'+'L'.join(f'{a} {b}' for a,b in B),'#d9c79c',7)
R(196,574,13,34,'#b5a276');P('M194 576Q202 562 211 576Z','#d9c79c')
def ogive(x0,x1,ya,ys,yb0,yb1):
    c=(x0+x1)/2;d=f'M{x0} {yb0}V{ys}Q{x0+3} {ya+(ys-ya)*.35:.0f} {c} {ya}Q{x1-3} {ya+(ys-ya)*.35:.0f} {x1} {ys}V{yb1}Z';L(d[:-1],'#cdb98c',13);L(d[:-1],MO,13,'stroke-dasharray="1.5 9" opacity=".8"');P(d,'#54472f')
    k=len(o);A(f'<clipPath id="g{k}"><path d="{d}"/></clipPath><g clip-path="url(#g{k})">');[C(rnd(x0,c),rnd(ya+20,yb0-20),rnd(8,14),pick(('#d9a53f','#c98a2f','#e0b84a'))) for _ in range(30)];R(x0,yb0-24,c-x0+10,60,'#8fa79b');pg([(c+(x1-c)*.1,ya-4),(x1+4,ys-20),(x1+4,yb1+6),(c+(x1-c)*.3,yb1+2)],'#8f7a54');[L(f'M{c+(x1-c)*.2} {q}L{x1} {q+4}','#6f5e40',2) for q in range(int(ya)+16,int(yb1),14)];Z()
ogive(186,296,654,722,780,798);ogive(330,376,706,752,808,814);ogive(80,126,684,716,763,771)
blk([(284,734),(334,740),(338,822),(280,812)],5);pg([(276,736),(298,722),(342,728),(338,742)],'#c9b68a');blk([(126,712),(172,718),(174,788),(124,780)],6);pg([(120,714),(138,702),(180,708),(176,720)],'#c9b68a');Z() if 0 else None
KEEP.append((KE,len(o)))
bust(118,616,54,'#c9452f',hat='wool',hatc='#e8b23a',skin=SKIN[0]);bust(148,612,58,'#2f6a8f',hat='flat',skin=SKIN[1],neck='#e8b23a')
for x,y,w,h in((230,836,60,20),(90,800,40,14),(350,850,30,10)):E(x,y,w,h,'#c9b27c','opacity=".35"')
ripples(800,890,16,'#e4efe6',x0=0,x1=330);litter(4,300,790,892,34,1.7)
# golden trees on the bank
P('M30 780Q40 640 26 500H52Q56 640 70 780Z','#5f4636');L('M40 600L8 540M46 580L84 528','#5f4636',9)
with evergreen():
    for x,y,r,c in((10,470,46,'#c98a1f'),(66,452,50,'#c98a1f'),(36,412,44,'#d9a02a'),(100,500,34,'#c98a1f'),(-4,530,38,'#c98a1f'),(6,446,30,'#e8b23a'),(58,430,34,'#e8b23a'),(96,486,22,'#e8b23a'),(34,398,24,'#f2cc58'),(74,420,16,'#f7da7a'),(0,520,20,'#e8b23a')):C(x,y,r,c)
    [C(rnd(-10,130),rnd(384,556),rnd(4,8),pick(('#f7d66a','#c98a1f','#e0a030','#f2cc58'))) for _ in range(60)]
bush(20,778,20,'#6f7a35','#8f9a45','#b5b25a');bush(66,790,15,'#a5622a','#c98a2f','#e0b04a')
# ---- the tower
TL,TR,BR,BL=(405,100),(782,150),(806,722),(386,772)
def Q(u,v):
    a=TL[0]+(TR[0]-TL[0])*u,TL[1]+(TR[1]-TL[1])*u;b=BL[0]+(BR[0]-BL[0])*u,BL[1]+(BR[1]-BL[1])*u;return a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v
def qp(ps,f,e=''):pg([Q(*p) for p in ps],f,e)
def qr(u0,u1,v0,v1,f,e=''):qp([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],f,e)
KE=len(o)
# left side in shadow, with its own stone box and eaves
blk([(405,100),(386,772),(362,742),(374,240)],8,14,13,('#8a7550','#7a6746','#968059'));blk([(338,236),(376,226),(376,306),(338,300)],9,16,12,('#8f7a55','#a08a60','#7f6c4a'));[P(f'M{x} {y}h10v16q-2 12 -10 14Z','#6f5e40') for x,y in((342,300),(356,302),(368,304))];pg([(334,234),(378,222),(378,230),(334,242)],'#b5a276')
r=random.Random(12);nr=38
qp([(0,0),(1,0),(1,1),(0,1)],MO)
for j in range(nr):
    v=j/nr;u=-r.uniform(0,.05)
    while u<1:
        w=r.uniform(.045,.115);a,b=max(0,u),min(1,u+w-.005)
        if b>a:
            c=r.choice(ST_);qr(a,b,v,v+1/nr-.0032,c)
        u+=w
qp([(.0,.0),(.34,.0),(.12,.5),(0,.62)],'#ffe2a0','opacity=".22"');qp([(.72,.36),(1,.2),(1,1),(.8,1)],'#4a3a20','opacity=".17"')
# eaves: slatted openings
for u0,u1 in((.15,.45),(.63,.9)):
    qr(u0,u1,.018,.098,'#2f2219');[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(u0,.03+q*.014),*Q(u1,.03+q*.014)),'#6b4a32',3) for q in range(5)]
pg([(384,90),(806,146),(790,160),(400,108)],'#4a3222');pg([(380,84),(372,250),(362,254),(368,96)],'#a5583c')
[C(369-q*.55,96+q*14.5,6,('#cf7a4e','#b5603c')[q%2]) for q in range(11)];pg([(372,84),(470,40),(690,62),(812,142)],'#c0673f');pg([(372,84),(470,40),(440,92)],'#8f4a30');[L(f'M{388+q*17.4:.0f} {86+q*2.32:.0f}L{476+q*8.8:.0f} {42+q*.9:.0f}','#8f4a30',2.2) for q in range(1,24)]
[C(376+q*14.6,88+q*1.94,7.4,('#cf7a4e','#b5603c')[q%2]) for q in range(30)]
# stone box on three corbels
qr(.445,.675,.062,.07,'#e0cfa4');qr(.455,.665,.07,.168,'#c2ac7e');[qr(a,b,c_,d_,f) for a,b,c_,d_,f in((.46,.53,.074,.102,'#d3bf92'),(.535,.6,.074,.102,'#b09a6e'),(.605,.66,.074,.102,'#c9b588'),(.46,.5,.106,.134,'#b09a6e'),(.505,.59,.106,.134,'#d9c69a'),(.595,.66,.106,.134,'#bca678'),(.46,.55,.138,.165,'#c9b588'),(.555,.66,.138,.165,'#ab9468'))]
qr(.475,.65,.168,.235,'#3a2c1c')
for u in(.455,.545,.63):qp([(u,.168),(u+.036,.168),(u+.036,.262),(u+.02,.268),(u,.252)],'#cdb98c');qp([(u,.168),(u+.01,.168),(u+.01,.262),(u,.252)],'#8f7a54');[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(u,v),*Q(u+.036,v+.004)),'#7d6a4a',2) for v in(.195,.225)]
def arc(u0,u1,vt,vs,vb,n=16,pt=0):
    c=(u0+u1)/2;h=(u1-u0)/2;s=[(u0,vb)]
    for q in range(n+1):a=math.pi*(1-q/n);z=math.sin(a);z=z if not pt else 1-abs(math.cos(a))**1.55;s.append((c+h*math.cos(a),vs-(vs-vt)*z))
    return s+[(u1,vb)]
# twin window
qr(.472,.628,.283,.375,'#d3bf92');[(qp(arc(a,a+.056,.294,.315,.364,pt=1),'#22304a'),[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(a+.004,v),*Q(a+.052,v+.018)),'#6f86ab',1.3) for v in(.312,.324,.336,.346)],[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(a+.052,v),*Q(a+.004,v+.018)),'#6f86ab',1.3) for v in(.312,.324,.336,.346)]) for a in(.485,.558)]
# saint in the niche, slit, old plaque
qp(arc(.462,.592,.512,.542,.606),'#dccb9f');qp(arc(.482,.572,.527,.552,.602),'#8a6a42');x,y=Q(.527,.598);P(f'M{x-8} {y}Q{x-11} {y-22} {x-6} {y-30}H{x+6}Q{x+11} {y-22} {x+8} {y}Z','#3f6fa5');P(f'M{x-3} {y}V{y-29}H{x+5}V{y}Z','#f3e6cd');C(x,y-35,5.4,'#e8c39a');C(x,y-36,9,'none','stroke="#f2cc58" stroke-width="2"')
[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(u,.578),*Q(u,.612)),'#2b2622',1.8) for u in(.462,.478,.494,.51,.526,.542,.558,.574,.59)];L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(.46,.578),*Q(.594,.578)),'#2b2622',2.6);qr(.365,.378,.54,.6,'#1d1712')
qr(.17,.27,.795,.803,'#dccb9f');qp(arc(.19,.255,.822,.835,.866),'#8f7a54');qp(arc(.2,.245,.829,.838,.861),'#c9b588')
# the wide arched passage, stones around it, bridge and gold trees seen through it
U0,U1=.32,.76
for q in range(19):
    a0,a1=math.pi*(1-q/19),math.pi*(1-(q+1)/19);c=(U0+U1)/2;h=(U1-U0)/2;f=lambda a,k,m:(c+h*k*math.cos(a),.835-.145*m*math.sin(a));qp([f(a0,1,1),f(a1-.0,1,1),f(a1,1.2,1.24),f(a0,1.2,1.24)],('#cdb98c','#b39c6e','#c2ac7e')[q%3],f'stroke="{MO}" stroke-width="1.6"')
for q in range(8):s=q/7;qp(arc(U0+.012*s,U1-.24*s,.69+.07*s,.835+.02*s,1-.052*s),('#8a7248','#776240','#6b5838','#7d6843')[q%4])
qp([(.522,.948),(.76,1),(.76,.86),(.522,.866)],'#a08858');[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(.522,.866+q*.02),*Q(.76,.86+q*.034)),'#75603c',2) for q in range(1,4)];[L('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*Q(u,.87+v),*Q(u,.89+v)),'#75603c',2) for u,v in((.56,0),(.61,.02),(.66,.0),(.7,.035),(.64,.05),(.58,.05),(.72,-.002))]
d='M'+'L'.join('{:.1f} {:.1f}'.format(*Q(*p)) for p in arc(.332,.52,.76,.855,.95))+'Z';k=len(o);A(f'<clipPath id="ps"><path d="{d}"/></clipPath><g clip-path="url(#ps)">');R(500,520,120,240,'#fbe3b0');[C(rnd(505,612),rnd(586,664),rnd(9,17),pick(('#d9a53f','#c98a2f','#b5653a','#e0b84a','#c9553a'))) for _ in range(34)];R(556,628,50,30,'#efe4cc');P('M550 630L580 612L612 630Z','#c9603f');pg([(505,650),(560,664),(560,690),(505,700)],'#c9b68a');pg([(505,700),(560,684),(620,690),(640,760),(505,770)],'#dccba4');Z()
qp([(.32,1),(.76,1),(.522,.948),(.332,.95)],'#cbb78c');[E(*Q(u,v),7,2.4,'#a08c62') for u,v in((.4,.985),(.47,.975),(.56,.985),(.52,.965),(.42,.965),(.63,.992),(.36,.975))]
KEEP.append((KE,len(o)))
person(*Q(.43,.972),92,'#c9452f','#4a3a30','#8a5a2c',SKIN[0],arms=[(UP,None),(HOLDR,None)],hat='wool',hatc='#2f6a8f')
# iron stair against the left side
L('M344 800V604M376 776V588','#26262b',5);[L(f'M344 {796-q*15}L376 {774-q*15}','#3a3a42',4.6) for q in range(13)];L('M340 604L380 584','#26262b',5)
# village street with cobbles, low river wall
GP('M386 772L806 722H900V900H170Q300 830 386 772Z','#cdbd9c','#a89572');[E(x,y,(y-690)*.1,(y-690)*.034,pick(('#b5a27c','#dccdaa','#a38f69')),'opacity=".9"') for x,y in[(rnd(230,900),rnd(752,896)) for _ in range(150)] if x>386-(y-772)*1.6+20 and y>772-(x-386)*.115]
blk([(392,752),(396,790),(196,912),(120,912),(120,880),(372,754)],14,26,14,slope=0);L('M386 752L118 880','#dccb9f',9)
R(806,612,94,120,'#efe4cc');R(806,700,94,32,'#b9a988');P('M800 614L826 574H900V614Z','#b5603c');[L(f'M{814+q*14} 612L{832+q*13} 576','#8f4a30',2) for q in range(7)];win(826,634,24,34,'#cdb98c');R(866,650,28,80,'#cdb98c');R(870,654,20,76,'#7a3b2c')
for u in(.5,.67):x,y=Q(u,1);R(x-9,y-22,18,34,'#c2ac7e');R(x-9,y-22,6,34,'#957f5a');E(x,y-22,9,4,'#dccb9f')
litter(410,890,770,896,40,1.7)
# branch of the plane tree in the street
L('M900 250Q850 262 812 300M868 258Q846 220 820 214','#5f4636',7);[leaf(rnd(792,896),rnd(196,350),rnd(1.5,2.4),pick(('#e0a83a','#d9822b','#c9553a','#f0c14b')),kind='maple') for _ in range(26)];blowing(5,790,890,370,560,1.4);KEEP.append((len(o),len(o)+99));[leaf(a,b,1.2,c,g) for a,b,c,g in((452,330,'#d9822b',40),(506,541,'#c9553a',-10),(716,452,'#e0a83a',70),(430,560,'#e0a83a',130))]
# people
person(424,866,150,'#2f7a6a','#5a4a40','#4a3426',SKIN[1],arms=[(FWL,None),(DNR,None)],hat='cap',neck='#e8b23a');L('M376 770L366 868','#8d5a36',5);person(492,880,146,'#e0a83a','#3f5270','#8a5a2c',SKIN[0],arms=[(DN,None),(UPR,None)],hat='wool',hatc='#c9452f',neck='#7a4a8a')
person(612,882,140,'#8a4a5a','#3a3a44','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(DNR,None)],neck='#f3e6c4',bun=True);basket(648,866,.72,'chestnuts');person(712,872,104,'#d9502f','#2f5fa0','#4a3426',SKIN[2],arms=[(UP,None),(UPR,None)],hat='wool',hatc='#3f7a52');[leaf(712+a,b,1.2) for a,b in((-34,752),(-14,738),(12,744),(34,756))]
person(842,880,152,'#4a5a7a','#4a3a30','#b9b4ad',SKIN[1],arms=[(DN,None),(HOLDR,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');dog(774,892,.72,f=-1);cat(270,838,.62)
duck(86,846,1);duck(158,872,1.05,-1);duck(60,884,.95)
