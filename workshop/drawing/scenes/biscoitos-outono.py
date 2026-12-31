# from the photo taken over the sea: fingers of black lava with pools between them, concrete walkways and a small wooden footbridge, white building with red roof and car park, road, dry yellow field, vineyards as a net of small stone pens. Autumn: big swell breaking on the outer rocks, nobody bathing, yellow and brown vines, last harvest baskets, clouds on the hills
skyf('rainy',1241,130);GR='sea';SK=1;FALL=False
r=random.Random(17)
LVC=('#3a3230','#4a3f3b','#2c2625','#5a4c46','#66564e','#423836')
def jag(ps,amp=7,step=16,seed=1):
    """turns corner points into a rough lava outline"""
    q=random.Random(seed);out=[]
    for (a,b),(c,d) in zip(ps,ps[1:]+ps[:1]):
        n=max(1,int(math.hypot(c-a,d-b)/step))
        for i in range(n):t=i/n;out.append((a+(c-a)*t+q.uniform(-amp,amp),b+(d-b)*t+q.uniform(-amp,amp)))
    return out
def lava(ps,n,s=1,seed=1,amp=7,step=16,band=None,cs=LVC,base='#352d2b',by=0):
    """rough dark lava rock with facets; band: yellowish line at the water's edge"""
    q=random.Random(seed);pp=jag(ps,amp,step,seed);d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in pp)+'Z';i=f'l{len(o)}'
    if band:A(f'<clipPath id="b{i}"><rect x="-20" y="{by}" width="940" height="940"/></clipPath><g clip-path="url(#b{i})">');P(d,'none',f'stroke="{band}" stroke-width="{9*s:.0f}" stroke-linejoin="round"');Z()
    P(d,base);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">');xs=[a for a,_ in pp];ys=[b for _,b in pp]
    for b in sorted(q.uniform(min(ys),max(ys)) for _ in range(n)):
        a=q.uniform(min(xs),max(xs));k=s*q.uniform(9,24);c=q.choice(cs);P(f'M{a-k:.0f} {b+k*.5:.0f}L{a-k*q.uniform(.4,.8):.0f} {b-k*q.uniform(.4,.8):.0f}L{a+k*q.uniform(-.1,.4):.0f} {b-k*q.uniform(.7,1.1):.0f}L{a+k*q.uniform(.7,1.1):.0f} {b-k*.2:.0f}L{a+k*.6:.0f} {b+k*.6:.0f}Z',c)
        if q.random()<.5:L(f'M{a-k*.5:.0f} {b-k*.5:.0f}L{a+k*.2:.0f} {b-k*.85:.0f}L{a+k*.8:.0f} {b-k*.25:.0f}','#8a786c' if q.random()<.6 else '#75645a',2*s**.5,'opacity=".7"')
    Z();return d
for x,y,s,a,b in((80,34,.62,'#f3f5f7','#a9b9c5'),(250,26,.5,'#dfe6ea','#98aab8'),(430,40,.7,'#f3f5f7','#a9b9c5'),(620,26,.5,'#dfe6ea','#98aab8'),(800,40,.74,'#f3f5f7','#a9b9c5')):pc(x,y,s,a,b)
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
# hills of Terceira under the clouds, patchwork of pastures with hedges
P('M0 120Q120 74 260 84Q360 52 470 62Q600 70 690 88Q800 82 900 104V180H0Z','#5f7f68');mist(300,78,260,.55);mist(640,86,220,.5)
P('M0 128Q160 104 330 112T640 108T900 124V240H0Z','#7f9f4c');k=f'p{len(o)}';A(f'<clipPath id="{k}"><path d="M0 128Q160 104 330 112T640 108T900 124V240H0Z"/></clipPath><g clip-path="url(#{k})">')
for j in range(5):
    y0=104+j*17
    for i in range(-1,14):x=i*(62+j*7)+j*23-20;w=62+j*7;pg([(x,y0+6),(x+w,y0+2),(x+w+12,y0+20),(x+10,y0+24)],r.choice(('#8fae52','#7f9f48','#a5b858','#6f9242','#b5b062','#94aa50')),'stroke="#4f6a3a" stroke-width="2.4"')
Z();[cow(x,y,.13,c,f,patch=q) for x,y,c,f,q in((120,146,'#fff',1,'#2b2523'),(150,150,'#fff',-1,'#2b2523'),(470,138,'#2b2523',1,'#fff'),(498,142,'#fff',1,'#2b2523'),(690,142,'#8a5432',-1,None))]
[bush(x,y,q,'#2f4f38','#45683a','#6f8a45') for x,y,q in((40,166,9),(228,152,8),(350,156,9),(584,150,8),(770,160,10),(868,168,12),(420,168,8))]
town(lambda x:0,170,340,150,166,15,wall=['#fff','#fdf8ee'],roof='#cf6a48',w0=17,w1=24,h0=12,h1=16);town(lambda x:0,610,760,152,166,14,wall=['#fff'],roof='#cf6a48',w0=17,w1=24,h0=12,h1=16)
GP('M0 171H900V420H0Z','#a8965f','#b5a05a')
# vineyards: a net of small pens of black stones with yellow vines
ST=('#3a3633','#4a4541','#5c5650','#6f6861','#2c2927');YL=('#d9a92f','#e8c24a','#c9803a','#b5562f','#c9b84a','#a8b04a','#8a5a30')
def Q(u,v,b):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=b;xa,ya=x0+(x1-x0)*u,y0+(y1-y0)*u;xb,yb=x3+(x2-x3)*u,y3+(y2-y3)*u;w=v**1.15;return xa+(xb-xa)*w,ya+(yb-ya)*w
def wall_(p,q_,k):
    d=math.hypot(q_[0]-p[0],q_[1]-p[1]);n=max(1,int(d/(4.4*k)))
    for i in range(n+1):t=i/n;[E(p[0]+(q_[0]-p[0])*t+r.uniform(-1,1),p[1]+(q_[1]-p[1])*t-j*3.4*k,3.8*k,2.8*k,r.choice(ST)) for j in(0,1)]
def field(b,nu,nv,soil='#8a7558'):
    pg(b,soil)
    for j in range(nv):
        k=.72+.55*(j+.5)/nv
        for i in range(nu):
            x,y=Q((i+.5)/nu,(j+.55)/nv,b)
            for _ in range(9):E(x+r.uniform(-11,11)*k,y+r.uniform(-5,4)*k,4.4*k,3.4*k,r.choice(YL))
        for i in range(nu+1):wall_(Q(i/nu,j/nv,b),Q(i/nu,(j+1)/nv,b),k)
        wall_(Q(0,(j+1)/nv,b),Q(1,(j+1)/nv,b),k)
    wall_(Q(0,0,b),Q(1,0,b),.7)
field([(-20,178),(268,172),(240,290),(-60,304)],7,5);field([(292,172),(560,174),(568,276),(270,288)],7,5,'#7f6f50');field([(588,176),(920,184),(960,262),(600,272)],8,4)
P('M268 172L292 172L270 290L238 292Z','#b08a68');P('M560 174L588 176L602 272L568 276Z','#b08a68')
for x,y,c,n,h in((60,240,'#c9452f','#fff6e2','flat'),(170,214,'#2f6a8f','#e8b23a','wool'),(352,236,'#e0a83a','#c9452f','straw'),(430,262,'#8a4a6f','#fff6e2','wool'),(700,232,'#3f7a52','#e8b23a','flat'),(812,254,'#c9702f','#2f6a8f','wool')):person(x,y,56,c,'#3a3a44',neck=n,hat=h,arms=[(HOLD,None),(FW,None)])
for x,y in((90,244),(200,220),(384,240),(464,266),(732,238),(782,256)):G(x,y,.34);P('M-35 -34H35L26 0H-26Z','#c98f4a');[C(-26+i*7,-37-(i%2)*6,7,'#cfd05a') for i in range(8)];Z()
G(254,238,.62);P('M-30 -8V-40H26V-8Z','#c9301f');R(-24,-58,30,22,'#c9301f');R(-20,-54,22,16,'#bfe0ec');[(C(a,-6,q,'#2b2b30'),C(a,-6,q*.45,'#e8b23a')) for a,q in((-16,13),(18,10))];Z()
# road, dry field with low walls, car park, the white building with the red roof
P('M-10 296Q240 286 420 284T910 270V296Q640 306 420 310T-10 324Z','#8a8f96');L('M-10 311Q240 299 420 297T910 283','#f3f1ea',2.6,'stroke-dasharray="16 12"')
P('M-10 324Q240 312 420 310L560 304L520 366Q300 352 160 372L-10 380Z','#c9b05f');[E(r.uniform(0,520),r.uniform(322,360),r.uniform(12,30),r.uniform(2,4),r.choice(('#b59a4a','#dcc57a','#a8a04a')),'opacity=".7"') for _ in range(40)];L('M150 330L210 350L470 342L500 318','#6b6258',4.5);[tufts(a,a+30,342,362,3,('#7f8f3a','#a59a4a')) for a in(40,260,420)]
P('M560 304L900 292V330L800 352H700L680 400H610L590 366L520 366Z','#9aa0a5');[L(f'M{x} {308+ (900-x)*.01:.0f}l{-8} 22','#e8e6e0',2) for x in range(590,890,24)]
def car(x,y,s,c,f=1):G(x,y,s,f);E(0,0,46,6,'#000','opacity=".22"');P('M-44 -4V-16Q-40 -22 -28 -24L-14 -36H18L34 -23Q44 -20 44 -8V-4Z',c);P('M-23 -24L-11 -33H2V-24ZM6 -33H16L27 -24H6Z','#cfe3ec');[(C(a,-4,8,'#23262b'),C(a,-4,3.6,'#b9bfc5')) for a in(-26,26)];Z()
[car(x,y,s,c,f) for x,y,s,c,f in((620,328,.44,'#c9301f',1),(676,326,.44,'#e8ecef',1),(842,322,.46,'#2c6fb8',1),(120,312,.42,'#e8ecef',1),(520,298,.42,'#e0a83a',-1))]
R(700,340,130,30,'#f7f4ee');P('M694 342L716 316H816L836 342Z','#d2553a');[L(f'M{x} {341}l{(765-x)*.12:.0f} -24','#a83f2a',2) for x in range(706,832,11)];R(696,340,140,4,'#fff');[win(x,350,11,14,'#fff','#5a7288') for x in(712,738,790,812)];R(762,348,14,22,'#2f6f73');R(836,350,30,20,'#e6e0d4')
# ---- the sea, dark blue and turquoise
i='sg';A(f'<defs>{grad(i,(0,"#2f7f96"),(.35,"#1f7f8f"),(.7,"#1a5f82"),(1,"#144a70"))}</defs>');P('M-10 392Q120 372 200 372H340L360 420H900V910H-10Z',f'url(#{i})')
def tq(x,y,a,b,c,op):i=f'rg{len(o)}';A(f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{op}"/><stop offset=".6" stop-color="{c}" stop-opacity="{op*.7:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>');E(x,y,a,b,f'url(#{i})')
tq(500,700,420,130,'#2fb0a5',.85);tq(60,560,140,60,'#2fb0a5',.7);tq(820,640,150,110,'#3fc4b0',.6);tq(300,480,60,110,'#2f9fb0',.5)
YB='#c99a3f'
def foam(x,y,w,h,n,seed=1,a=0,mx=11):
    q=random.Random(seed);ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
    for _ in range(n):t=q.uniform(0,6.283);d=math.sqrt(q.random());u,v=w*d*math.cos(t),h*d*math.sin(t);C(x+u*ca-v*sa,y+u*sa+v*ca,q.uniform(2.5,mx)*(1.15-.6*d),q.choice(('#fff','#fff','#eaf7fb','#d3eef5')),'opacity=".92"')
# left tongue of lava with long ribs, right one, and the middle with the pools
foam(70,584,130,46,150,3);foam(180,560,60,34,60,4)
lava([(-20,372),(120,366),(250,366),(262,398),(240,430),(250,470),(210,500),(170,520),(196,540),(130,556),(60,540),(20,556),(-20,540)],250,.9,5,6,14,YB,by=404)
[P(d,c) for d,c in(('M-10 470Q80 462 170 486Q200 492 206 500Q110 500 -10 488Z','#2f9fa5'),('M20 520Q90 506 160 520Q100 532 20 530Z','#3fb0a8'))];[L(d,'#c99a3f',3) for d in('M-10 470Q80 462 170 486Q200 492 206 500Q110 500 -10 488','M20 520Q90 506 160 520Q100 532 20 530Z')];[L(d,'#dff5f2',2.4,'opacity=".8"') for d in('M30 478q12 -5 24 0t24 0','M70 522q10 -4 20 0t20 0')];lava([(20,590),(90,580),(160,572),(214,580),(150,600),(70,606)],40,.6,6,4,10,YB)
[P(f'M{x} {y}q30 -8 64 0t60 4','none','stroke="#8a786c" stroke-width="3" opacity=".6"') for x,y in((10,400),(80,420),(40,444),(120,456))]
foam(560,660,250,44,300,7);foam(700,632,130,36,120,8,-14);foam(470,636,110,26,80,9);foam(620,700,120,34,90,10,0,9);foam(850,470,40,70,60,12)
lava([(328,372),(420,366),(520,372),(600,394),(690,398),(706,384),(850,378),(910,356),(910,440),(880,470),(850,500),(846,540),(800,560),(740,590),(660,604),(580,590),(520,596),(440,588),(370,570),(352,540),(372,510),(340,480),(346,440),(330,410)],480,.9,8,6,14,YB,by=404)
# pools between the ribs
PL=('#2fa5a8','#4fc4b8','#2a8f9f')
for d,c in(('M372 500Q450 482 560 496Q580 504 560 512Q470 504 384 516Z',PL[1]),('M366 546Q470 524 590 540Q650 548 640 560Q540 556 450 562Q400 564 366 556Z',PL[0]),('M660 560Q730 540 800 516Q830 512 834 526Q770 566 680 578Q650 576 660 560Z',PL[0]),('M590 470Q650 462 706 474Q700 486 650 486Q600 484 590 470Z',PL[1]),('M480 580Q560 572 620 580Q600 592 540 590Z',PL[2])):P(d,c,'stroke="#c99a3f" stroke-width="3"');
[L(d,'#dff5f2',2.4,'opacity=".8"') for d in('M420 500q12 -5 24 0t24 0','M480 552q12 -5 24 0t24 0','M560 548q10 -5 20 0t20 0','M720 552q12 -8 26 -8','M630 476q10 -4 20 0t20 0')]
# concrete walkways, steps, the footbridge
CO='#c9c4ba'
P('M610 392H680L668 420Q700 430 760 420L800 430L770 446Q720 452 660 446Q600 470 520 462L380 452L376 436L520 442Q590 440 610 416Z',CO);P('M660 446L690 470L700 500L684 504L668 474L640 452Z',CO);P('M376 452L520 462Q600 470 660 446V454Q600 480 520 470L376 460Z','#8f897f');[L(d,'#a8a298',2) for d in('M430 440V456','M480 442V460','M530 443V461','M580 436L590 460','M640 400L650 444','M720 428V446')]
P('M672 500L688 500L712 556L694 560Z','#b5804a');[L(f'M{674+i*3} {506+i*7.6}l16 -2','#7a5030',2.4) for i in range(8)];L('M670 498L692 560M690 498L714 554','#8d5a36',3.6)
for x,y,h,c,l,n,ht,sk in((640,430,46,'#c9452f','#3a3a44','#fff6e2','wool',0),(664,434,44,'#3f6f8f','#4a4038','#e8b23a','flat',0),(470,456,48,'#e8b23a','#3f4a5a','#c9452f','wool',0),(500,460,34,'#2f7a52','#2d3340',None,'wool',0),(556,460,48,'#8a4a8f','#3a3a5a','#e8b23a',None,1),(740,446,46,'#5a6f4a','#4a3a30','#c9452f','cap',0),(695,534,42,'#d9702f','#3a3a44','#fff6e2','wool',0),(420,454,46,'#f3ead6','#4a4a5a','#2f6a8f','wool',0)):person(x,y,h,c,l,neck=n,hat=ht,skirt=bool(sk))
dog(524,464,.26);L('M396 452v-26M396 426h16','#d5dde2',3);stand(822,372,.0001)
# the outer rocks and the breaking swell
lava([(362,612),(430,602),(500,614),(480,630),(400,632)],34,.6,11,4,10,YB,LVC+('#a5803a',));lava([(560,640),(640,622),(720,604),(800,584),(850,570),(858,592),(790,616),(700,640),(610,656)],70,.7,12,5,12,YB,LVC+('#a5803a','#c99a3f'))
def burst(x,y,s,seed):
    """spray flying up from a wave"""
    q=random.Random(seed)
    for _ in range(46):a=q.uniform(-2.7,-.45);d=q.random()**.8;C(x+70*s*d*math.cos(a),y+92*s*d*math.sin(a),(9-6*d)*s,q.choice(('#fff','#eaf7fb','#dff1f7')),'opacity=".92"')
    foam(x,y+4,58*s,14*s,34,seed)
burst(700,634,1.0,1);burst(826,592,.9,2);burst(430,622,.72,3);burst(140,596,.8,4);burst(580,654,.6,5)
for y,h,x0,x1,sd in((716,16,250,910,1),(764,20,-10,520,2),(806,22,430,910,3)):
    x=x0
    while x<x1:
        w=r.uniform(90,150);P(f'M{x} {y}Q{x+w*.3:.0f} {y-h*1.5} {x+w} {y-3}Q{x+w*.5:.0f} {y+h*.3:.0f} {x} {y}Z','#5fc4bd','opacity=".6"');P(f'M{x} {y-1}Q{x+w*.3:.0f} {y-h*1.5} {x+w} {y-3}Q{x+w*.4:.0f} {y-h*.75:.0f} {x} {y-1}Z','#fff','opacity=".92"');x+=w*r.uniform(1.0,1.3)
ripples(740,890,34,'#8fd0dc',op=.7);ripples(600,720,10,'#8fd0dc',x0=0,x1=240,op=.7)
# fishing boat with its wake, gulls and shearwaters, dolphins
P('M96 846Q40 852 -10 880V896Q60 872 130 862Z','#fff','opacity=".75"');rowboat(176,852,1.15,'#2c6fb8','#fff',1,True);person(214,846,60,'#e8b23a','#3a3a44',hat='wool',hatc='#c9452f') if 0 else None
def farb(x,y,s,f=1,r_=0):G(x,y,s,f,r_);P('M-64 -8Q-30 -26 0 -4Q26 -34 66 -30Q36 -16 12 6Q-4 14 -20 6Q-34 -6 -64 -8Z','#4a423e');E(2,3,17,5,'#fbfaf6');P('M16 0L28 1L17 5Z','#f0b92e');Z()
for x,y,s,f,a in((330,690,.8,1,-6),(60,700,.7,1,4),(250,560,.6,-1,-4),(300,430,.55,1,-10),(470,800,.85,-1,5)):farb(x,y,s,f,a)
gull(860,700,.7,-1);gull(170,760,.72);dolphin(620,850,.62,1);dolphin(744,872,.54,1,-12);foam(574,866,26,6,14,21,0,6);foam(700,884,22,6,12,22,0,6);gull(380,880,.6,-1)
