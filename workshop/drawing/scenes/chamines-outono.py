# from the photos: the round white chimney with its pierced lace band of scrolls and eight-petal flowers, scalloped cap and ball; the tapering old one with a slotted lantern on a roof of round tiles; farther away an ochre and a blue one (the fact). Autumn: smoke, geese, golden hills, wool and scarves on the terrace
RK=('#c99a68','#8f6440','#e8c594','#b07f50','#d9ae7c')
def crag(pts,cs=RK,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',e=''):
    """cliff of broken stone; bed: number of layers"""
    q=random.Random(seed);d='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);xs=[p[0] for p in pts];ys=[p[1] for p in pts];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def foam(x,y,w,s=1,seed=1):
    q=random.Random(seed)
    for i in range(int(w/(9*s))):t=i/(w/(9*s));C(x+w*t,y+q.uniform(-4,5)*s+math.sin(t*3.14)*6*s,q.uniform(5,10)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
SKY['chm']=((0,'#2f78c4'),(.5,'#8fc3e6'),(1,'#ffe0b0'))
skyf('chm',71,470);GR='none';SK=2
pc(350,44,.6,'#fff','#d9d3dc');pc(506,84,.62,'#fff','#d9d3dc');pc(842,60,.66,'#fff','#d9d3dc');pc(560,196,.5,'#fff','#d9d3dc');pc(838,190,.46,'#fff','#d9d3dc');pc(34,150,.55,'#fff','#d9d3dc');vee(600,30,1,9);birds((420,150,1.1),(400,190,.9),(40,60,1.1),(74,84,.9),(800,136,1.1),(866,134,.9),(806,236,1.1))
ridge(360,26,'#9aa7b5',5);ridge(400,24,'#a59a62',8);woods(410,26,8,17,16,0,900)
P('M0 470Q200 400 420 440T900 410V760H0Z','#a8a055');[L(f'M{x} {y}q{w*.5} -12 {w} 0','#d9c08a',5) for x,y,w in((380,500,200),(560,470,300),(0,520,120),(420,560,220))];woods(450,26,10,20,16,0,900);random.seed(3)
[vrow(380,y,900,y-22,16,18,20) for y in(520,556)];olive(420,500,.5);olive(560,480,.46);olive(780,470,.5);olive(24,520,.6);olive(20,640,.9)
def storkf(x,y,s,f=1,r=0):
    G(x,y,s,f,r);L('M-34 6L-78 12','#d9442b',4);P('M-40 4Q-6 -14 34 -6Q20 12 -40 10Z','#fff');L('M26 -4Q44 -12 62 -10','#fff',8);C(64,-11,7,'#fff');P('M69 -15L98 -8L69 -7Z','#d9442b');C(66,-13,1.6,'#111');P('M-14 -4Q-34 -34 -62 -48Q-20 -52 14 -8Z','#fff');P('M-62 -48Q-20 -52 0 -26L-8 -20Q-34 -40 -62 -48Z','#26262e');P('M-6 2Q2 34 30 50Q34 22 18 0Z','#f1f1f4');P('M30 50Q34 22 26 10L16 14Q16 34 30 50Z','#26262e');Z()
storkf(700,76,.86,1,-6)
W0,W1,W2='#fffaf0','#d3cdd2','#ffffff'
def slots(x0,x1,y0,y1,n,c='#4a4048'):w=(x1-x0)/n;[R(x0+i*w+w*.26,y0,w*.5,y1-y0,c,'rx="2"') for i in range(n)]
def tiles_(pts,x0,x1,y0,y1,n,rows,slope=0,seed=1,cs=('#d9764a','#c9603a','#e0895a','#b9552f','#e59f72','#cf6a42','#b98468')):
    """roof of round tiles: channels run down, each tile laps over the next"""
    q=random.Random(seed);d='M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z';k=len(o);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');P(d,'#8a3c22');w=(x1-x0)/n;h=(y1-y0)/rows
    for j in range(rows):
        for i in range(n):
            x=x0+i*w;y=y0+j*h+slope*(x-x0);c=q.choice(cs);P(f'M{x+1:.1f} {y-6:.1f}H{x+w-3:.1f}V{y+h-2:.1f}Q{x+w/2-1:.1f} {y+h+9:.1f} {x+1:.1f} {y+h-2:.1f}Z',c);R(x+w*.2,y-4,w*.16,h,'#fff','opacity=".22"');R(x+w*.72,y-4,w*.2,h,'#5a2010','opacity=".22"')
            if q.random()<.16:C(x+w*.45,y+h*.5,q.uniform(2,4),'#a9a878','opacity=".8"')
    Z()
# far houses with an ochre and a blue chimney
[cot(x,y,w,h,'#fffdf6','#c9603a') for x,y,w,h in((372,690,70,60),(560,676,64,50),(790,664,60,54),(850,672,60,60))]
G(462,668,1.18);R(-26,-190,52,190,'#e0a43c');R(-26,-190,17,190,'#b97f28');R(-33,-96,66,9,'#fffaf0');R(-33,-198,66,10,'#fffaf0');R(-30,-264,60,68,'#e8b04a');R(-30,-264,18,68,'#b97f28');[P(f'M{-28+i*14} {-228+j*32}l7 -14l7 14l-7 14Z','#5a3a1c') for i in range(4) for j in(-1+.55,.6)];R(-37,-274,74,12,'#fffaf0');P('M-30 -274Q-28 -300 0 -304Q28 -300 30 -274Z','#e0a43c');P('M-30 -274Q-28 -300 0 -304Q-16 -296 -14 -274Z','#b97f28');C(0,-310,7,'#fffaf0');P('M-4 -315L0 -334L4 -315Z','#fffaf0');Z()
G(848,664,1.1);P('M-44 0L-28 -130H28L44 0Z','#3f74c0');P('M-44 0L-28 -130H-10L-18 0Z','#2a559a');R(-36,-140,72,11,'#fffaf0');R(-30,-192,60,54,'#5a8fd6');R(-30,-192,18,54,'#2a559a');slots(-29,29,-188,-142,6,'#1f2f56');R(-38,-202,76,11,'#fffaf0');P('M-32 -202L-14 -232H14L32 -202Z','#3f74c0');P('M-32 -202L-14 -232H-3L-10 -202Z','#2a559a');C(0,-240,8,'#fffaf0');P('M-4 -246L0 -264L4 -246Z','#fffaf0');Z()
smoke(462,276,120,22,.5,'#fff',2);smoke(848,378,130,26,.55,'#fff',4)
# roof of the neighbour, as in the second photo, rising to the right
tiles_([(380,770),(900,668),(900,860),(380,870)],380,912,762,966,14,6,-.19,5);P('M372 772L900 664V680L372 790Z','#b98a6a');[C(380+i*26,773-i*5.1,9,('#d9a07a','#c98a66')[i%2]) for i in range(21)]
def oldch(x,y,s):
    G(x,y,s);P('M-84 0L-52 -300H52L84 0Q0 14 -84 0Z','#efeae2');P('M-84 0L-52 -300H-20L-34 6Q-60 5 -84 0Z','#c6c0c0');P('M40 -300H52L84 0L64 4Z','#fff');L('M-68 -152H68','#b0a8a2',3);q=random.Random(5)
    [E(q.uniform(-50,56),q.uniform(-280,-20),q.uniform(4,13),q.uniform(3,7),q.choice(('#cfc8bd','#d9c9a8','#bdb6ae')),'opacity=".45"') for _ in range(40)]
    P('M-60 -300H60L64 -314H-64Z','#d6cdb8');R(-64,-320,128,8,'#b3a88c');R(-54,-392,108,74,'#4a4048');[(R(-56+i*15.4,-392,9,74,'#f4f0e6'),R(-56+i*15.4,-392,3,74,'#b9b2aa')) for i in range(8)]
    P('M-66 -392H66Q60 -414 34 -424H-34Q-60 -414 -66 -392Z','#a59c78');P('M-66 -392Q-60 -414 -34 -424H-14Q-36 -412 -38 -392Z','#7f7858');R(-68,-396,136,8,'#cfc6a2');P('M-34 -424L-26 -440L-38 -452H38L26 -440L34 -424Z','#b9b08c');P('M-34 -424L-26 -440L-38 -452H-14L-10 -424Z','#8a8260');P('M-30 -452L-10 -534H10L30 -452Z','#a59c78');P('M-30 -452L-10 -534H-2L-10 -452Z','#7f7858');C(0,-542,13,'#b9b08c');C(-4,-546,5,'#d9d2b2');Z()
smoke(676,330,190,34,.6,'#fff',5);oldch(676,812,1.06)
# parapet of the terrace, grandmother and boy in wool, figs drying, cat
bust(470,846,190,'#8a4a8f','#4a3a4a','#c9c4bc',SKIN[0],neck='#e8b23a',bun=True,arms=[(UPR,None),(HOLD,None)]);bust(560,848,150,'#d9762f','#3a4a6a','#4a3426',SKIN[0],hat='wool',hatc='#2f6a8f',neck='#f3e6cd',arms=[(UP,None),(HIPR,None)])
R(380,846,520,60,'#fffaf0');R(380,846,520,9,'#fff');R(380,874,520,14,'#3f74c0');R(380,855,520,5,'#c9c2bc')
def esteira(x,y):P(f'M{x-66} {y}L{x-52} {y-20}H{x+58}L{x+66} {y}Z','#d9b36a');[L(f'M{x-60+i*12} {y-1}l10 -18','#a57f3a',1.8) for i in range(11)];[(E(x-46+i*19-(j*4),y-6-j*9,8,5.5,('#6a4a5a','#8a5a4a','#5a3a4a')[(i+j)%3]),E(x-48+i*19-(j*4),y-8-j*9,3,1.8,'#b98a7a')) for i in range(6) for j in range(2)]
esteira(800,850);cat(866,846,.01) if 0 else None;pigeon(886,836,.01) if 0 else None
# ---- the roof under the big chimney
tiles_([(0,812),(392,800),(392,900),(0,900)],-8,394,806,906,11,3,-.02,7);[C(-4+i*25,808-i*.6,10,('#d9a07a','#c98a66')[i%2]) for i in range(17)]
# ---- the lace chimney, coordinates of the photo
G(212-414*.83,24,.83)
def cyl(x0,x1,y0,y1,c=W0,b=0):P(f'M{x0} {y0}V{y1}Q{(x0+x1)/2} {y1+b} {x1} {y1}V{y0}Z',c);P(f'M{x0} {y0}V{y1}Q{x0+(x1-x0)*.13} {y1+b*.45} {x0+(x1-x0)*.26} {y1+b*.8}V{y0}Z',W1);P(f'M{x1-(x1-x0)*.12} {y0}V{y1+b*.4}L{x1} {y1}V{y0}Z','#fff')
cyl(278,560,880,960);cyl(272,566,800,884,W0,22);L('M272 884Q418 908 566 884','#c9a27a',5)
P('M274 744H562V770Q584 776 582 800Q584 822 562 830Q418 856 274 830Q256 822 258 800Q256 776 274 770Z',W0);P('M274 744H340V842Q300 838 274 830Q256 822 258 800Q256 776 274 770Z',W1);L('M259 800Q418 830 581 800','#c9bcb4',4);L('M268 826Q418 850 572 826','#b9a596',4)
# lace band
k=len(o);A(f'<clipPath id="lc{k}"><path d="M274 396H560V748Q418 762 274 748Z"/></clipPath><g clip-path="url(#lc{k})">');R(270,390,300,370,'#54433a');R(270,390,70,370,'#3f322c')
def tr(d,w=13):L(d,'#b3a8a6',w+3);A(f'<g transform="translate(2.500 -2)">');L(d,W0,w);Z()
def both(f):
    f(1);A('<g transform="translate(836 0) scale(-1 1)">');f(-1);Z()
def half(s):
    tr('M356 392Q346 462 322 486Q284 518 286 566Q288 616 322 642Q352 668 352 752');tr('M418 512Q392 506 396 534Q400 552 410 566Q400 582 396 602Q392 628 418 624',10)
    tr('M412 410Q372 400 368 430Q368 452 388 450Q402 446 396 432',10);tr('M412 716Q372 726 368 696Q368 674 388 676Q402 680 396 694',10)
    tr('M276 414Q316 410 318 436Q316 456 300 452Q288 446 296 434',9);tr('M276 716Q316 718 318 692Q316 672 300 676Q288 682 296 694',9);tr('M276 566H290',12)
    tr('M330 480Q352 470 372 486Q388 500 394 520',10);tr('M330 648Q352 660 374 644Q388 632 394 614',10)
both(half)
for cx in(348,488):
    for i in range(8):a=i*math.pi/4;A(f'<g transform="translate({cx} 566) rotate({i*45})">');P('M0 -8Q-17 -30 0 -60Q17 -30 0 -8Z','#b3a8a6','transform="translate(-2 3)"');P('M0 -8Q-15 -30 0 -58Q15 -30 0 -8Z',W0);L('M0 -16V-44','#c9bfb8',2);Z()
    C(cx,566,9,W0);C(cx,566,4,'#c9bfb8')
def lily(y,f):
    A(f'<g transform="translate(418 {y}) scale(1 {f})">');P('M0 78Q-20 44 -8 16H8Q20 44 0 78Z','#b3a8a6','transform="translate(-2 3)"');P('M0 76Q-18 44 -8 14H8Q18 44 0 76Z',W0);P('M-6 18Q-34 22 -44 48Q-18 50 -4 34ZM6 18Q34 22 44 48Q18 50 4 34Z',W0);R(-24,4,48,13,W0,'rx="4"');L('M0 24V62','#c9bfb8',2.4);Z()
lily(396,1);lily(746,-1);tr('M418 470V512',11);tr('M418 624V672',11)
R(270,390,64,370,'#6a5a70','opacity=".22"');Z()
cyl(268,564,340,398,W0,14);L('M268 372Q418 394 564 372','#c9a27a',4)
P('M231 312Q234 290 270 284Q418 262 558 284Q592 290 594 312Q594 340 562 350Q418 374 268 350Q232 340 231 312Z',W0);P('M231 312Q234 290 270 284L340 274V360Q300 356 268 350Q232 340 231 312Z',W1);L('M233 322Q418 356 592 322','#b9a596',4)
P('M262 200H556V292H262Z',W0);P('M262 200H338V292H262Z',W1);P('M274 236H548V280Q418 262 274 282Z',W0);P('M274 236H338V272L274 282Z',W1);[P(f'M{286+i*44} 278l11 -22l11 20Z','#fff') for i in range(6)]
P('M248 236Q242 206 282 192Q352 172 372 96Q376 76 384 66H436Q444 76 448 96Q470 172 540 192Q580 206 574 236Q410 214 248 236Z',W0);P('M248 236Q242 206 282 192Q352 172 372 96Q376 76 384 66H400Q398 160 330 222Q290 226 248 236Z',W1)
[(E(264+i*33,238+abs(i-4.4)*-1.6+4,18,20,('#d3cdd2','#efe9e4','#fffaf0')[min(2,i//2)]),L(f'M{249+i*33} {240+abs(i-4.4)*-1.6:.0f}q15 26 31 0','#b9a596',3)) for i in range(10)]
C(410,44,32,W0);P('M410 12A32 32 0 0 0 410 76Q392 60 392 44T410 12Z',W1);L('M384 68H436','#b9a596',5);Z()
smoke(212,14,1,1,.1);smoke(214,40,40,18,.01)
cat(364,808,.92,'#e08a3a','#b9682a');robin(48,806,1.2)
litter(10,370,830,890,9,1.5);[leaf(x,y,1.2) for x,y in((404,250),(380,360),(548,330))]
R(0,0,.1,.1,'#fff');persimmon=None
[(C(x,y,13,'#c9402a'),P(f'M{x-6} {y-11}l3 -8l3 5l3 -5l3 8Z','#a5331f'),E(x-4,y-4,4,3,'#fff','opacity=".4"')) for x,y in((622,836),(648,838),(635,816))]
