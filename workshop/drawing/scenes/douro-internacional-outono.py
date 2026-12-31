# from the photo: the gorge seen from the flat rock of São João das Arribas; steep grey cliffs at the left, slope with scrub at the right, the river winding far below, flat hilltops, a holm oak at the left, a visitor with open arms; griffon vultures soar over the valley
skyf('rainy',366,330);GR='grass';SK=2
GREEN=.0
R(0,0,900,330,'#4f9fcb');A('<defs>'+grad('dk',(0,'#4a9ccc'),(.7,'#a5d3e2'),(1,'#f3e8cf'))+'</defs>');R(0,0,900,330,'url(#dk)')
CW=('#f7f3ec','#a9b4bf')
for x,y,s in((70,40,.95),(240,66,.8),(420,36,.7),(646,64,1.0),(840,30,.62),(836,176,.8),(560,176,.62),(330,186,.5),(120,176,.5)):pc(x,y,s,*CW)
ridge(262,8,'#8ea3ad',5);ridge(276,8,'#8a957f',8)
# far part of the gorge
P('M380 330L470 276Q540 268 600 300L640 380L560 420Z','#7f8466');P('M900 330L760 272Q690 276 650 312L610 384L700 420Z','#8a8560');woods(290,30,6,12,10,430,600,('#8f8a4a','#a5823f','#6f7a4a','#b5703a'));woods(290,26,6,12,10,670,860,('#8f8a4a','#a5823f','#6f7a4a','#b5703a'))
# the river
i='rv';A(f'<defs>{grad(i,(0,"#cfe6ee"),(.35,"#7fb8cf"),(1,"#2f6f8f"))}</defs>');P('M606 336Q640 330 664 344Q640 366 670 400Q742 440 720 486Q690 520 620 546Q560 580 530 780H380Q430 560 520 520Q600 480 610 440Q616 410 596 380Q590 350 606 336Z',f'url(#{i})')
ripples(400,560,18,'#e4f3f8',x0=560,x1=700);L('M632 356q14 -5 26 0M628 424h40M636 448q30 -8 60 0','#eaf6fa',2.600)
RC=('#a39a90','#8b8279','#bdb3a6','#766d66','#c9bba8','#958b80')
def crag(d,x0,x1,y0,y1,n,seed,cs=RC,lich=.3,base=None):
    """steep rock: clipped upright slabs with shadow, some orange and yellow lichen"""
    r=random.Random(seed);i=f'c{len(o)}';P(d,base or cs[0]);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">');ps=sorted(((r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:
        k=.55+.75*(y-y0)/(y1-y0);w,h=r.uniform(18,44)*k,r.uniform(48,110)*k;c=r.choice(cs)
        P(f'M{x:.0f} {y:.0f}L{x+w*.36:.0f} {y-h*.16:.0f}L{x+w:.0f} {y+h*.04:.0f}L{x+w*.92:.0f} {y+h:.0f}L{x+w*.1:.0f} {y+h*.94:.0f}Z',c);P(f'M{x:.0f} {y:.0f}L{x+w*.36:.0f} {y-h*.16:.0f}L{x+w*.4:.0f} {y+h*.96:.0f}L{x+w*.1:.0f} {y+h*.94:.0f}Z','#2f2a2c','opacity=".26"')
        if r.random()<lich:P(f'M{x+w*.5:.0f} {y+h*.1:.0f}q{w*.2:.0f} {h*.2:.0f} 0 {h*.5:.0f}q{-w*.16:.0f} {-h*.2:.0f} 0 {-h*.5:.0f}Z',r.choice(('#d99a4a','#e0b45a','#c9803a')),'opacity=".6"')
    Z()
SCR=('#8f8a3a','#b5a03a','#d9b23a','#c9803a','#a5552f','#6f7a3f','#e0c04a')
def scrub(x0,x1,f,n,r0,r1,seed,cs=SCR):
    r=random.Random(seed);k=len(o);ps=sorted(((lambda x:(x,f(x)+r.uniform(-1,1)*0))(r.uniform(x0,x1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:q=r.uniform(r0,r1);c=r.choice(cs);C(x,y,q,'#4a3f2a','opacity=".25"');C(x-1,y-2,q*.94,c);C(x+q*.25,y-q*.4,q*.45,'#fff','opacity=".16"')
    KEEP.append((k,len(o)))
# left cliffs, one behind the other
crag('M300 290Q400 262 470 292L540 322L600 380L612 430L570 486L500 540H300Z',300,620,280,500,110,2,('#8f8d88','#7d7a78','#a5a196','#6d6a6a','#b0a898'),.2)
scrub(300,560,lambda x:288+(x-300)*.09+rnd(-6,16),60,6,12,3)
crag('M0 700V238Q160 226 300 268Q380 300 420 352Q470 400 462 470Q500 520 470 600L430 720H0Z',0,480,250,680,190,4)
scrub(0,330,lambda x:246+(x/330)**2*34+rnd(-10,22),110,8,17,5);scrub(60,440,lambda x:330+rnd(-30,250),44,7,15,6)
# right slope: scrub with rocks looking out, golden in the low sun
crag('M900 236Q820 250 760 270Q700 290 676 330Q664 370 700 410Q746 450 728 490Q700 530 630 552Q572 590 540 720L520 860H900Z',540,900,250,820,170,7,('#a5915a','#b59f66','#8f7d4a','#a39a90','#c2ad74','#8b8279'),.2,'#a08c56')
k0=len(o);r=random.Random(11)
for _ in range(420):
    y=r.uniform(262,830);lim=(700-(y-262)*.15 if y<340 else 690+(y-340)*.35 if y<470 else 736-(y-470)*.9 if y<640 else 583-(y-640)*.3);x=r.uniform(lim+8,905)
    if x>lim+6:q=r.uniform(5,9)+(y-262)*.022;C(x,y,q,'#4a3f2a','opacity=".25"');C(x-1,y-2,q*.92,r.choice(SCR))
for _ in range(34):y=r.uniform(330,740);x=r.uniform(740,890);rock(x,y,r.uniform(8,20),r.choice(('#b5aca0','#9a9188','#c9bfae')))
KEEP.append((k0,len(o)))
[ft(x,y,s,h) for x,y,s,h in((790,430,.6,'gold'),(860,500,.75,'orange'),(742,560,.62,'red'),(830,610,.8,'gold'))];oak(884,392,.42);oak(800,340,.32)
# small white boat far below on the river
G(676,452,.42);P('M-70 -10H64L78 -26Q74 10 52 12H-52Q-68 8 -70 -10Z','#fff');P('M-68 0H70Q64 12 52 12H-52Q-64 10 -68 0Z','#1b6a6a');R(-50,-36,86,26,'#fff');[R(-44+i*16,-31,11,14,'#4a7a9a') for i in range(5)];R(-54,-41,96,6,'#d9452b');Z();L('M600 462L640 458M604 470L646 464','#fff',2.400,'opacity=".8"')
# griffons soaring, one sitting on its ledge
def vul(x,y,s,f=1,r=0):G(x,y,s,f,r);P('M0 0Q-40 -30 -100 -22L-124 -8L-104 -4L-120 8L-98 8L-106 22Q-56 14 -14 16Z','#9a7448');P('M0 0Q40 -30 100 -22L124 -8L104 -4L120 8L98 8L106 22Q56 14 14 16Z','#b58a58');P('M-14 16Q-56 14 -106 22L-98 8Q-56 2 -10 8ZM14 16Q56 14 106 22L98 8Q56 2 10 8Z','#3a2c22');P('M-100 -22L-124 -8L-104 -4L-120 8L-98 8Q-90 -8 -100 -22ZM100 -22L124 -8L104 -4L120 8L98 8Q90 -8 100 -22Z','#2f241d');E(0,6,15,24,'#7a5638');P('M-12 26L0 42L12 26Z','#2f241d');E(0,-18,13,7,'#f4ecdc');C(0,-27,7.500,'#f4ecdc');P('M-3 -32L0 -44L4 -31Z','#6b665e');Z()
vul(500,120,.95,1,-8);vul(200,140,.6,-1,10);vul(760,130,.55,1,-12);vul(380,236,.42,1,6);vul(600,250,.4,-1,-6);birds((60,120,1),(690,190,.8),(880,110,1),(330,100,.9))
G(392,372,.62);P('M-34 0H34L22 14H-26Z','#c9bba8');P('M-22 0Q-30 -40 -8 -62Q18 -66 22 -30L18 0Z','#9a7448');P('M-22 0Q-30 -40 -8 -62Q-12 -30 -6 0Z','#3a2c22');E(8,-62,14,8,'#f4ecdc');L('M10 -62Q18 -78 14 -90','#f4ecdc',8);C(15,-94,8,'#f4ecdc');P('M21 -98L34 -92L22 -88Z','#6b665e');C(17,-95,1.800,'#111');Z()
# the flat pale rock where the visitors stand
GP('M0 900V628Q90 596 210 606Q330 618 420 664Q520 716 640 742Q780 770 900 846V900Z','#dcc3a4','#b0906e');P('M0 628Q90 596 210 606Q330 618 420 664Q520 716 640 742Q780 770 900 846L900 866Q770 792 630 764Q500 738 400 684Q310 636 200 626Q90 616 0 650Z','#f0dcc0')
[L(d,'#8f7355',w,'opacity=".7"') for d,w in(('M176 612Q200 690 150 760T170 896',4),('M430 676Q420 760 470 896',3),('M0 742Q90 722 158 752',3),('M620 746Q600 820 640 896',3),('M150 800Q300 780 440 812',2.500),('M480 830Q560 812 616 832',2.500))]
k0=len(o);LED=lambda x:606 if x<210 else 606+(x-210)*.276 if x<420 else 664+(x-420)*.355 if x<640 else 742+(x-640)*.4
[(lambda x:E(x,rnd(LED(x)+44,892),rnd(9,24),rnd(3,7),pick(('#b5a86a','#c9b23f','#8f9a5a','#e8d9b8','#a58a6c')),'opacity=".6"'))(rnd(10,760)) for _ in range(44)];KEEP.append((k0,len(o)))
# bottom right: bushes of broom and heather, rusty fern
GP('M640 900Q700 800 790 800Q860 800 900 780V900Z','#8a7a3a','#6b5a2f');scrub(690,900,lambda x:836+rnd(-34,56),46,12,22,14)
def fern(x,y,s,c='#c4672f'):
    for a in(-60,-34,-10,16,42,66):
        G(x,y,s,1,a);L('M0 0Q-2 -34 4 -66','#7a4526',2.400);[P(f'M0 {-10-i*8}L{-15+i*1.700} {-17-i*8}L0 {-16-i*8}L{16-i*1.700} {-18-i*8}Z',c if i%2 else '#dd8a42') for i in range(7)];Z()
fern(700,884,.95);fern(812,876,.9,'#b5552a')
k0=len(o)
for x,y in((860,846),(876,870),(756,858),(740,880),(850,884)):[(L(f'M{x+a} {y}q{a*.3} -16 {a*.8} -30','#5f6a3a',2.400),[C(x+a+a*.13*j,y-8-j*6,3.200,pick(('#a5528f','#c46fae','#8a3f7a'))) for j in range(5)]) for a in(-10,-4,3,9)]
KEEP.append((k0,len(o)))
# the holm oak at the left stays green
i0=len(o);P('M70 664Q96 590 88 520L40 456L52 446L94 494L100 420L114 420L116 500L160 450L170 460L122 530Q116 600 134 660Z','#6b5644');P('M70 664Q96 590 88 520L100 420L104 420Q108 560 92 662Z','#4a3a2f')
for x,y,q in((30,440,42),(100,398,54),(170,440,44),(60,372,40),(140,360,40),(20,490,30),(188,488,28)):bush(x,y,q,'#40562f','#5f7a3c','#8a9f50')
[E(rnd(0,200),rnd(350,500),4.500,2.500,pick(('#a9b86a','#35482a'))) for _ in range(70)];KEEP.append((i0,len(o)))
bare(560,752,.7,leaves=16)
litter(20,640,790,896,24,1.500)
# visitors in autumn clothes, seen from behind like in the photo
E(300,776,54,9,'#000','opacity=".2"');back(300,776,196,'#2c86c9','#4a4a50','#6b4a34',SKIN[0],arms=[('M-20 -110Q-46 -114 -74 -122','#2c86c9'),('M20 -110Q46 -114 74 -122','#2c86c9')],hat='cap')
E(420,800,44,8,'#000','opacity=".2"');back(420,800,176,'#c9452f','#3a3f58','#8a5a2c',SKIN[0],arms=[('M20 -110Q34 -122 22 -138','#c9452f'),('M-20 -110Q-28 -90 -22 -74','#c9452f')],bun=True);G(420,800,1.17);P('M-15 -126Q0 -114 15 -126L15 -114Q0 -106 -15 -114Z','#f0c14b');P('M-15 -106Q-18 -76 -13 -72H13Q18 -76 15 -106Q0 -112 -15 -106Z','#3f6f4a');R(-9,-94,18,14,'#5a8f62','rx="3"');Z()
person(182,858,170,'#8a6a3f','#4a4038','#c9c4bc',SKIN[1],arms=[(HOLD,None),(FWL,None)],hat='flat',neck='#c9452f',beard='#e0dcd2');L('M128 742L122 862','#7a5236',6)
person(500,866,118,'#e0a83a','#3f5a8a','#4a3426',SKIN[1],arms=[(UPR,None),(HOLD,None)],hat='wool',hatc='#c9452f',neck='#e8f0f2');dog(72,868,.95)
basket(268,884,1,'mushrooms');shroom(594,872,1.25);shroom(628,884,.95,'#c98f4a');[(E(x,y,5,7,'#c98a3f'),P(f'M{x-6} {y-3}Q{x} {y-12} {x+6} {y-3}Z','#7a5a3a')) for x,y in((352,880),(368,888),(384,878))];robin(420,884,1.05)
