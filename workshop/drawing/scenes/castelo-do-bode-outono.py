# from the photo: high view over the winding blue reservoir, dark pine woods, a band of orange-tan earth along every shore, cream buildings on the near peninsula, white village on the hill at the right; the island of Lombo with its empty old house in the middle (the fact)
skyf('fallgold',631,300);GR='lake';SK=1;GREEN=.0
lowsun(166,74,34);pc(330,54,.6,'#fff8ea','#f0cfa5');pc(560,84,.56,'#fff8ea','#f0cfa5');pc(800,52,.7,'#fff8ea','#f0cfa5');vee(486,72,1.4,7);birds((670,34,1.2),(716,52,1),(58,40,.9));pc(700,104,.42,'#fff8ea','#f0cfa5')
ridge(136,16,'#b3b9c9',2);ridge(160,18,'#97a9b8',5);mistband(176,18,.5);ridge(186,16,'#7f9ca3',8)
PN=('#2c5a45','#356a4c','#3f7853','#27503f','#4b8258','#5a8a55');FAR=('#4f7f76','#5b8b7c','#47766f','#6a9682');GO=('#e0b23a','#d9862f','#c9632f','#f0cb55','#b8742f')
def inside(x,y,p):
    k=False;j=len(p)-1
    for i in range(len(p)):
        if (p[i][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0]:k=not k
        j=i
    return k
def smooth(p,close=True):
    n=len(p);d=f'M{(p[-1][0]+p[0][0])/2:.0f} {(p[-1][1]+p[0][1])/2:.0f}'
    for i in range(n):a=p[i];b=p[(i+1)%n];d+=f'Q{a[0]} {a[1]} {(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2:.0f}'
    return d+'Z'
def land(p,base,earth='#d9a067',band=7,refl=26):
    """a headland: dark reflection, band of bare earth, green top"""
    P(smooth(p),'#1f5170',f'opacity=".42" transform="translate(0 {refl})"');P(smooth(p),'#b97a48',f'transform="translate(0 {band*1.25:.0f})"');P(smooth(p),earth,f'transform="translate(0 {band*.7:.0f})"');P(smooth(p),base)
def trees(p,n,s0,s1,cs=PN,seed=1,gold=.04,holes=()):
    """n small pines and eucalyptus inside p, the near ones larger, sometimes a yellow poplar"""
    r=random.Random(seed);xs=[a for a,b in p];ys=[b for a,b in p];y0,y1=min(ys),max(ys);q=[]
    while len(q)<n:
        x,y=r.uniform(max(-8,min(xs)),min(908,max(xs))),r.uniform(y0,y1)
        if inside(x,y+3,p) and not any(a<x<c and b<y<d for a,b,c,d in holes):q.append((y,x))
    for y,x in sorted(q):
        s=s0+(s1-s0)*(y-y0)/max(1,y1-y0);s*=r.uniform(.8,1.25)
        if r.random()<gold:c=r.choice(GO);C(x,y-s*.7,s*.62,c);C(x+s*.18,y-s*.9,s*.26,'#fff3b0','opacity=".4"');continue
        c=r.choice(cs)
        if r.random()<.6:P(f'M{x-s*.48:.1f} {y:.1f}Q{x-s*.42:.1f} {y-s*.9:.1f} {x:.1f} {y-s*1.7:.1f}Q{x+s*.42:.1f} {y-s*.9:.1f} {x+s*.48:.1f} {y:.1f}Z',c);P(f'M{x:.1f} {y-s*1.7:.1f}Q{x+s*.42:.1f} {y-s*.9:.1f} {x+s*.48:.1f} {y:.1f}H{x+s*.12:.1f}Z','#fff','opacity=".1"')
        else:E(x,y-s*.85,s*.52,s*.8,c);E(x+s*.14,y-s*1.1,s*.24,s*.34,'#9fc07a','opacity=".3"')
k0=len(o)
i='rv';A(f'<defs>{grad(i,(0,"#cfdce0"),(.12,"#8fbdd6"),(.45,"#3f86b5"),(1,"#1f5788"))}</defs>');R(0,222,900,678,f'url(#{i})')
# far hills on both sides of the first arm
H=[(420,232),(470,206),(560,186),(660,164),(780,140),(960,132),(960,270),(640,268),(470,258)];land(H,'#4a786c',band=4,refl=9);trees(H,300,8,12,FAR,2,.05,((770,196,890,240),))
P('M756 236Q800 196 900 194V240Q820 246 756 236Z','#b9b083');[cot(x,y,24,17,'#fffdf6',c) for x,y,c in((772,232,'#c9603f'),(800,222,'#b5492f'),(826,232,'#d6733f'),(846,216,'#c9603f'),(872,228,'#b5492f'),(812,240,'#c9603f'),(856,240,'#d6733f'))];smoke(862,204,60,12,.6,'#fff',2)
F=[(-40,214),(40,196),(130,166),(210,172),(300,210),(400,246),(470,276),(440,294),(330,298),(200,310),(120,328),(-40,336)];land(F,'#5a8068',band=5,refl=12);trees(F,330,9,14,FAR+PN[:2],3,.05,((30,196,150,250),))
P('M20 256Q40 226 84 214Q104 190 138 184Q160 188 146 208Q160 226 138 236Q96 236 66 252Q36 268 20 256Z','#cfa873');L('M10 288Q60 250 100 244T160 206','#ecd2a2',3.4);L('M196 186Q240 200 270 226','#ecd2a2',3)
mist(560,238,260,.6,'#fff6e6');mist(130,322,240,.5,'#fff6e6');mist(380,270,180,.45,'#fff6e6');mist(700,282,240,.5,'#fff6e6')
# the long wooded headland in the middle
M=[(196,424),(250,392),(330,356),(470,322),(600,304),(740,268),(960,250),(960,392),(830,396),(760,420),(716,452),(600,462),(470,460),(500,436),(420,424),(330,442),(282,440),(300,424)];land(M,'#33604a',band=9,refl=30);trees(M,560,12,19,PN,5,.07)
P('M640 470Q690 456 716 452L704 462Q670 472 640 470Z','#d9a067');cot(648,452,30,18,'#f3e6cd');cot(690,440,26,16,'#fffdf6')
R(716,470,64,4,'#f3ead8');[(R(x,462,3,18,'#f3ead8'),rowboat(x+6,482,.12,c)) for x,c in((722,'#fff'),(738,'#d9362b'),(754,'#fff'),(770,'#2c7fd0'))]
ripples(486,540,14,'#e4f1f6',250,900);mist(120,470,300,.42,'#fff6e6');mist(830,512,240,.4,'#fff6e6')
def wake(x,y,s,f=1):L(f'M{x} {y}l{-46*s*f} {-7*s}M{x} {y}l{-46*s*f} {9*s}','#fff',2.6*s,'opacity=".8"');G(x,y,s,f);P('M-14 -7Q0 -3 20 -10L15 2H-11Z','#fff');R(-6,-14,12,7,'#2c7fd0');Z()
wake(150,404,.9);wake(560,520,1,-1)
# island of Lombo with the old empty house
IS=[(566,622),(590,596),(650,580),(716,592),(744,620),(700,636),(610,638)];land(IS,'#3f6f4c',band=9,refl=24)
R(622,556,74,44,'#f3e9d6');R(622,556,12,44,'#cbbfa8');P('M614 558L634 534H686L704 558Z','#b5603c');[L(f'M{630+i_*10} 557l{4-i_*.8:.1f} -21','#84402a',2) for i_ in range(7)];[R(x,570,9,15,'#5a5a5a') for x in(640,658,676)];R(656,584,11,16,'#6b4a34');[C(x,y,r_,c) for x,y,r_,c in((624,590,8,'#c9452f'),(630,578,7,'#d9702b'),(626,566,6,'#b5452f'),(696,594,8,'#c9452f'))]
trees([(574,616),(596,600),(622,604),(690,604),(716,598),(736,618),(700,630),(612,632)],13,14,18,PN,9,.16)
with evergreen():pine(592,612,.42);pine(724,612,.46);cyp(712,606,62)
R(604,640,30,5,'#8d6a48');R(606,640,4,14,'#6b4a34');R(626,640,4,14,'#6b4a34')
# the near peninsula with its cream buildings
N=[(-60,604),(40,592),(110,564),(230,536),(340,530),(430,552),(505,578),(534,604),(500,640),(420,660),(330,664),(296,672),(330,700),(300,722),(236,744),(226,780),(180,812),(140,850),(136,940),(-60,940)]
land(N,'#33604a',band=16,refl=34);P('M96 634Q120 590 250 584Q330 582 392 600Q440 620 380 634Q250 654 96 634Z','#c99a68')
trees(N,400,17,27,PN,7,.07,((88,560,326,650),(330,580,404,640)))
def blockh(x,y,w,h,n):
    R(x,y-h,w,h,'#f6e6bd');R(x,y-h,w*.1,h,'#d9c08a');R(x-3,y-h-5,w+6,7,'#fff6df')
    for j in range(2):
        for i_ in range(n):a=x+w*(i_+.5)/n-6;b=y-h+6+j*h*.48;round_arch(a,b,12,h*.32,'#6d5a48') if j else (R(a,b,12,h*.28,'#41608a'),R(a-2,b+h*.28,16,3,'#fff'))
blockh(112,626,94,50,5);blockh(214,616,104,52,5);R(300,556,30,16,'#fff');cot(66,640,40,18,'#f3e6cd','#c9452f');cot(236,644,34,16,'#f3e6cd','#c9452f');L('M20 652Q120 640 230 636T390 612','#ecd2a2',6)
trees([(96,646),(330,640),(400,620),(404,650),(300,668),(120,668)],26,19,26,PN,12,.12)
ft(30,686,.62,'gold');ft(180,706,.55,'orange');ft(440,634,.5,'gold');ft(84,770,.7,'orange')
rowboat(372,676,.34,'#1b8a4b');rowboat(338,734,.4,'#d9362b');R(300,672,40,4,'#8d6a48')
# water in front: anglers in a boat, grebes, leaves, mist
ripples(670,890,34,'#cfe4ef',250,700);mist(560,700,220,.34,'#fff6e6');mist(330,860,200,.3,'#fff6e6');litter(240,640,700,890,14,1.7)
E(426,822,112,10,'#153f63','opacity=".5"');bust(392,790,124,'#c9452f','#3a3f4a','#b9b4ad',SKIN[1],neck='#e8b23a',hat='wool',hatc='#2f6a8f',arms=[(HOLD,None),(FW,None)]);bust(462,790,120,'#3f7a52','#3a3f4a','#4a3426',SKIN[0],neck='#c9452f',hat='flat',arms=[(HOLDR,None)]);rowboat(426,814,1.35,'#b5452f','#f3e6cd');L('M430 700L520 640Q540 690 536 760','#6b4a34',2.6);C(536,764,5,'#d9362b');C(536,760,3.4,'#fff')
duck(262,832,1.1);duck(214,866,1,-1);duck(306,884,.9)
# our slope at the right: heath, eucalyptus on the crest, two walkers and their dog
SL='M900 566Q850 600 800 650Q730 700 676 760Q640 800 650 840Q664 880 690 900H900Z';P('M900 566Q850 600 800 650Q730 700 676 760Q630 800 636 846Q650 886 676 906H900Z','#1f5170','opacity=".4" transform="translate(-14 8)"');GP(SL,'#8f7f45','#5f5a34')
with evergreen():
    for x,y,s in((694,744,.62),(728,712,.7),(764,684,.6),(796,654,.8),(838,624,.95),(878,596,1.05)):
        L(f'M{x} {y}Q{x-3} {y-50*s} {x+2} {y-96*s}M{x} {y-54*s}L{x-13*s} {y-76*s}M{x} {y-60*s}L{x+14*s} {y-84*s}','#a58c78',4.4*s);[E(x+a*s,y+b*s,w*s,h*s,c) for a,b,w,h,c in((-14,-80,17,12,'#3f7853'),(15,-88,18,13,'#356a4c'),(0,-106,20,17,'#4b8258'),(6,-114,9,8,'#7fae74'))]
    [bush(x,y,r,*c) for x,y,r,c in((700,800,17,('#6d4a7a','#8f62a0','#b58ac2')),(676,846,15,('#356a4c','#4b8258','#7fae74')),(746,760,16,('#356a4c','#4b8258','#7fae74')),(884,680,18,('#6d4a7a','#8f62a0','#b58ac2')),(836,672,14,('#356a4c','#4b8258','#7fae74')),(720,872,16,('#6d4a7a','#8f62a0','#b58ac2')))]
[bush(x,y,r,'#a5622a','#cf8a35','#efbe5a') for x,y,r in((784,730,15),(860,716,14),(672,806,12))]
KEEP.append((k0,len(o)))
P('M700 900Q760 850 830 842T900 822V900Z','#cdb184');litter(700,900,850,894,16,1.5)
person(778,884,144,'#c9452f','#4a4a5a','#8a5a2c',SKIN[0],neck='#e8b23a',hat='wool',hatc='#2f6a8f',arms=[(FWL,None),(HIPR,None)]);person(848,888,150,'#2f5f7a','#4a3f38','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',beard='#d8d4cc',arms=[(HOLD,None),(DNR,None)]);L('M878 818L886 892','#8d5a36',5)
shroom(714,896,.8)
