# from the photo: the whole village seen from the opposite slope: tight cluster of dark schist houses with grey-blue slate roofs, deep V valley with steep rocky ridges closing behind, dirt road from the left; bracken turned rust, smoke from the chimneys
skyf('fall',235,260);GR='grass';SK=1
lowsun(566,60,34);fc(150,44,.52);fc(330,30,.42);fc(820,30,.34);vee(420,52,.9,7);birds((700,40,1.1),(660,74,.9),(240,60,.9))
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
def shards(ps,n,cs,lean,seed,s0=8,s1=20):
    """broken rock and scrub inside a slope; lean: how the slope falls"""
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">')
    for _ in range(n):x,y=r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys));s=r.uniform(s0,s1);pg([(x,y),(x+s*.5+lean*s,y-s*1.1),(x+s*1.2+lean*s*.4,y-s*.3),(x+s*.7-lean*s,y+s*.7)],r.choice(cs))
    Z()
def scrub(ps,n,cs,seed,a=5,b=11):
    r=random.Random(seed);k=len(o);d='M'+'L'.join(f'{x} {y}' for x,y in ps)+'Z';xs=[p[0] for p in ps];ys=[p[1] for p in ps];A(f'<clipPath id="q{k}"><path d="{d}"/></clipPath><g clip-path="url(#q{k})">')
    for y in sorted(r.uniform(min(ys),max(ys)) for _ in range(n)):E(r.uniform(min(xs),max(xs)),y,r.uniform(a,b),r.uniform(a,b)*.62,r.choice(cs))
    Z()
def patch(x,y,w,cs,seed,n=26):
    """a patch of bracken or heather lying on the slope"""
    q=random.Random(seed);ps=sorted(((x+q.gauss(0,w*.45),y+q.gauss(0,w*.2)) for _ in range(n)),key=lambda p:p[1]);[E(a,b+3,q.uniform(8,15),q.uniform(4,7),cs[0]) for a,b in ps];[(E(a,b,q.uniform(6,12),q.uniform(4,7),q.choice(cs[1:])),L(f'M{a-5:.0f} {b:.0f}l-3 -7M{a:.0f} {b-1:.0f}v-8M{a+5:.0f} {b:.0f}l3 -7',q.choice(cs[1:]),2)) for a,b in ps]
HEA=('#6f4a5f','#a56a7c','#b57a86','#8f5f6f','#c98f9a');BRA=('#7d4424','#b5602f','#c9743a','#a5522a','#d98f45');GRS=('#6f7034','#9a9a42','#8f8f3f','#b5b04a','#a99a45')
KE=len(o)
pg([(300,300),(700,300),(700,520),(300,520)],'#8a7a5c')
# mountain that closes the valley
BKM=[(330,300),(400,150),(470,104),(540,84),(600,96),(660,130),(720,190),(720,420),(400,420)];pg(BKM,'#8d8a86');shards(BKM,60,('#9c988f','#7d7a78','#a8967a','#8f8068'),.3,2,10,24);mist(560,196,150,.4)
# left slope: long, warm, heather and bracken with pale stones
LS=[(0,96),(110,64),(230,82),(340,120),(430,176),(500,240),(560,320),(566,380),(500,440),(400,500),(0,560)];pg(LS,'#b88f58')
pg([(0,96),(110,64),(230,82),(340,120),(300,220),(180,300),(0,330)],'#c4a06a');pg([(340,120),(430,176),(500,240),(560,320),(566,380),(500,440),(470,330),(410,230)],'#93764f')
[patch(x,y,w,c,q) for q,(x,y,w,c) in enumerate(((70,130,70,HEA),(230,120,60,HEA),(20,210,50,HEA),(120,236,64,BRA),(320,180,46,BRA),(60,300,70,BRA),(250,250,40,HEA),(180,330,80,GRS),(40,392,70,BRA),(300,400,60,GRS),(150,430,70,BRA),(390,300,44,BRA),(380,420,50,BRA),(20,470,50,GRS),(250,470,50,BRA)))]
L('M0 270Q90 262 150 290T270 268T360 300Q420 330 452 380','#e3cba0',6);L('M0 270Q90 262 150 290T270 268T360 300Q420 330 452 380','#a8834f',1.6,'stroke-dasharray="6 9"')
shards([(20,120),(330,130),(480,260),(520,400),(380,440),(200,330),(60,260)],38,('#d9c4a0','#cbb594','#9c8a74','#b5a58c','#85745f'),.35,5,6,13)
shards([(400,190),(500,250),(556,330),(540,400),(470,420),(420,320)],46,('#7d7468','#968b7b','#a89c88','#6b6257'),.5,6,10,24)
# right slope: steep ribs of grey rock, one behind the other
RS=[(560,330),(600,240),(650,160),(716,96),(790,58),(860,74),(900,66),(900,640),(700,640),(600,560),(500,440)];pg(RS,'#8a7a5c')
def rib(cr,w,seed):
    """a rocky crest: shaded on its left, lit on its right"""
    r=random.Random(seed);l=[(x-w*(.4+q*.13)+r.uniform(-8,8),y+w*(.35+q*.05)) for q,(x,y) in enumerate(cr)];ri=[(x+w*(.35+q*.12)+r.uniform(-8,8),y+w*.55) for q,(x,y) in enumerate(cr)]
    pg(cr+l[::-1],'#625a50');pg(cr+ri[::-1],'#a2967f');shards(cr+l[::-1],70,('#4f4942','#6f665a','#7d7364','#8a6a45'),-.4,seed,8,17);shards(cr+ri[::-1],80,('#b8ad97','#8f8470','#c9bda5','#a5703f','#9a8a55'),.4,seed+1,8,18)
rib([(884,70),(866,150),(850,240),(846,330),(820,430)],64,11);rib([(792,60),(780,130),(752,210),(740,300),(700,390),(690,470)],72,12);rib([(716,98),(690,170),(650,250),(626,330),(580,400),(540,452)],66,13)
[patch(x,y,w,c,q+30) for q,(x,y,w,c) in enumerate(((676,440,34,BRA),(740,400,34,GRS),(800,440,44,BRA),(870,430,40,BRA),(880,520,40,GRS),(720,150,20,GRS),(806,250,22,BRA),(876,240,24,GRS),(650,330,22,BRA),(700,300,16,GRS)))]
# little waterfall in the gully at the right
L('M846 380Q834 420 846 450T838 520T846 580','#d9ecf2',7);L('M843 384Q832 420 843 450T835 520T843 580','#fff',2.6)
# trees in the gully
[C(x+rnd(-1,1)*w,y+rnd(-8,8),rnd(7,13),pick(('#d9a53f','#c98a2f','#e8c04a','#8f9a3f','#c9553a','#6f8a45'))) for x,y,w in((560,316,12),(556,340,18),(548,366,24),(538,392,30),(524,416,38),(500,436,40)) for _ in range(16)];mist(520,344,110,.42)
# village ground, terraces, roads
GP('M0 520Q160 470 330 470T560 440Q680 430 760 470T900 600V900H0Z','#b3a052','#7f7d38')
P('M0 566Q110 540 200 520L330 486L320 512L180 552Q90 580 0 600Z','#c9743f');L('M0 572Q110 548 200 524T330 500','#ecdcb8',13);L('M0 580Q90 596 220 606','#ecdcb8',10);L('M376 474Q400 440 440 424T516 366','#e3d2ab',9);L('M716 474Q690 520 640 556T590 640Q560 670 470 690T420 760Q440 800 520 806','#dccaa2',11)
for y0,y1,a,b in((700,716,600,900),(742,764,560,900),(786,812,600,900),(740,748,0,250)):L(f'M{a} {y0}Q{(a+b)/2} {y0-16} {b} {y1}','#6b6054',9);L(f'M{a} {y0-3}Q{(a+b)/2} {y0-19} {b} {y1-3}','#a5987f',3.4,'stroke-dasharray="14 5"')
[patch(x,y,w,c,q+60,18) for q,(x,y,w,c) in enumerate(((760,540,40,GRS),(840,580,40,BRA),(740,650,36,GRS),(690,560,20,BRA)))]
# stone fold and goats high on the left slope, lone trees
schist(150,196,66,26,('#8a7f74','#6f655c','#9c9186'),8,'#4a423c',5);pg([(142,198),(158,180),(208,180),(224,198)],'#7d8b9c');R(176,204,12,18,'#3a2c22');ft(240,226,.42,'gold');ft(128,224,.36,'red')
[goat(x,y,s,f,c) for x,y,s,f,c in((60,252,.36,1,'#efe6d6'),(96,262,.34,-1,'#a8794e'),(30,262,.34,1,'#7a5236'),(176,382,.42,1,'#efe6d6'),(218,394,.42,-1,'#c9a57c'),(140,396,.42,1,'#7a5236'),(262,380,.4,-1,'#a8794e'))]
[ft(x,y,s,h) for x,y,s,h in((340,310,.5,'orange'),(372,330,.42,'gold'),(24,476,.62,'orange'),(74,484,.5,'gold'),(104,470,.4,'brown'))];[rock(x,y,q_,'#a89c8a') for x,y,q_ in((46,500,12),(116,498,9),(290,300,10),(262,312,8))]
for x,y,s,h in((214,470,.5,'orange'),(700,600,.5,'gold'),(780,610,.62,'red'),(640,694,.5,'orange'),(860,650,.66,'gold')):ft(x,y,s,h)
# houses
SCH=('#6f6458','#5a5046','#857969','#7a6c5a','#938672')
def hs(x,y,w,h,d,seed=0,wall=None,win_=1,door=True,lit=False,roof=('#8394a8','#a3b2c2','#5f6d80')):
    """schist house with a slate hip roof seen from above; x,y: near left foot"""
    r=random.Random(seed*7+int(x));up=d*.5
    if wall:R(x,y-h,w,h,wall)
    else:schist(x,y-h,w,h,SCH,8,'#3f3832',seed+3)
    sd=[(x+w,y),(x+w+d,y-up),(x+w+d,y-up-h),(x+w,y-h)];pg(sd,'#4a423a' if not wall else '#8f7a5c')
    if not wall:shards(sd,int(h*d/60),('#5f5449','#3a332d','#6b5f52'),0,seed,4,8)
    n=max(1,int(w//30))
    for i in range(n):
        for j in range(win_):
            a=x+w*(i+.5)/n-5;b=y-h+8+j*24
            if not(door and j==win_-1 and i==0):R(a-2.5,b-2.5,15,17,'#a5703f');R(a,b,10,12,'#ffdf90' if lit or r.random()<.5 else '#2f3a4a');L(f'M{a+5} {b}v12','#a5703f',1.6)
    if door:a=x+w*.5/n-6;R(a-2,y-22,16,22,'#a5987f');R(a,y-20,12,20,'#7a3f28')
    a,b,c,e=(x-5,y-h+4),(x+w+3,y-h+5),(x+w+d+5,y-h-up+4),(x+d-4,y-h-up);rh=min(w,d+w*.4)*.34;m=min(w*.3,24);r1,r2=(x+d*.5+m-4,y-h-up*.5-rh),(x+w+d*.5-m+4,y-h-up*.5-rh)
    pg([a,e,r1],roof[2]);pg([e,c,r2,r1],roof[2]);pg([a,b,r2,r1],roof[0]);pg([b,c,r2],roof[1])
    for q in range(1,5):
        t=q/5;p0=(a[0]+(r1[0]-a[0])*t,a[1]+(r1[1]-a[1])*t);p1=(b[0]+(r2[0]-b[0])*t,b[1]+(r2[1]-b[1])*t);p2=(c[0]+(r2[0]-c[0])*t,c[1]+(r2[1]-c[1])*t);L(f'M{p0[0]:.0f} {p0[1]:.0f}L{p1[0]:.0f} {p1[1]:.0f}L{p2[0]:.0f} {p2[1]:.0f}',roof[2],1.5,'opacity=".8"')
        for _ in range(int(w/13)):u=r.random();px,py=p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u;R(px,py-4,r.uniform(6,11),4.4,r.choice(('#96a6b8','#6f7f93','#b3bfcc')),'opacity=".85"')
    L(f'M{r1[0]:.0f} {r1[1]:.0f}L{r2[0]:.0f} {r2[1]:.0f}','#c9d3dc',2.4)
def chim(x,y,seed,h=100):R(x-5,y-16,11,18,'#6b6054');R(x-7,y-19,15,5,'#938672');smoke(x,y-22,h,18,.62,'#fff',seed)
H=[(700,466,58,34,26,1,None,1),(556,494,58,28,24,2,None,1),(640,516,44,24,20,3,None,1),(232,524,72,26,24,4,None,1),(290,512,66,36,28,5,None,1),(392,544,64,38,28,6,None,1),(470,560,56,30,24,7,None,1),
 (548,602,92,42,34,8,'#b58f62',1),(322,602,58,80,34,9,'#a58a66',3),(212,622,50,50,26,10,None,2),(264,630,50,28,22,11,None,1),(66,640,96,30,24,12,None,1),(446,612,56,30,24,13,None,1),(368,650,58,32,24,14,None,1),(440,662,60,34,26,15,None,1),(530,664,54,32,24,16,None,1),(300,676,56,30,24,17,None,1),
 (232,712,58,34,26,18,None,1),(358,706,58,32,24,19,None,1),(438,724,62,34,26,20,None,1),(520,716,56,30,22,21,None,1),(246,782,80,46,32,22,None,2),(540,786,64,32,26,23,None,1)]
for x,y,w,h,d,s,wa,n in sorted(H,key=lambda q:q[1]):
    lo=y>700 or s in(3,4,7,11,13,17,21);hs(x,y,w,h,d,s,wa,n,door=s not in(9,4,12) ,roof=('#8394a8','#a3b2c2','#5f6d80') if s%3 else ('#75869c','#96a7ba','#55637a'))
    if s in(5,9,16,22,14):chim(x+w*.55,y-h-16-d*.25,s,{5:90,9:110,16:70,22:80,14:60}[s])
KEEP.append((KE,len(o)))
# vine arbour, haystack, people of the village
[C(x,y,r,c) for x,y,r,c in[(rnd(186,226),rnd(664,690),rnd(5,9),pick(('#c9553a','#d9822b','#e0a83a'))) for _ in range(22)]]
person(486,804,38,'#c9452f','#3a3a44','#b9b4ad',skirt=True);person(36,580,34,'#2f6a8f','#4a3a30','#4a3426',hat='cap');person(66,574,32,'#e0a83a','#4a3a30','#8a5a2c');person(650,602,32,'#8a4a8f','#3a3a44','#b9b4ad',scarf='#c9452f')
# our slope: old chestnut trees, shepherd with goats, basket of chestnuts
GP('M0 900V800Q150 770 300 806T620 822T900 790V900Z','#a89a45','#6f6a30')
for x,y,s,h in((52,800,1.55,'gold'),(150,790,.95,'brown'),(872,812,1.5,'orange'),(782,800,.85,'gold')):ft(x,y,s,h)
litter(0,240,800,892,34,1.6);litter(690,900,806,892,28,1.6);litter(250,690,830,894,18,1.4)
goat(330,872,1.05,1,'#a8794e');goat(420,884,1.1,-1,'#efe6d6');goat(560,880,1.15,1,'#7a5236');goat(500,846,.8,1,'#c9a57c')
person(664,884,138,'#7a5a3c','#3f3a34','#b9b4ad',SKIN[1],arms=[(FWL,None),(DNR,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');L('M620 784L612 886','#8d5a36',5);dog(730,888,.72,'#4a4a55','#fff',f=-1)
person(232,886,130,'#8a4a5a','#4a4a55','#8a5a2c',SKIN[0],skirt=True,arms=[(DN,None),(HOLDR,None)],scarf='#e0a83a');basket(180,890,.85,'chestnuts');burr(120,872,1);burr(92,886,.85);nut(140,892,1.1,20);shroom(806,884,1);shroom(836,890,.8)
