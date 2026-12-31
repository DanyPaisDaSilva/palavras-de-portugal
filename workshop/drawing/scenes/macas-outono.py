# from the photos: two pickers filling a large dark plastic bin between tall narrow rows of apple trees, grass alley running uphill, orange autumn vineyard and round trees on the hill behind; red apples with pale dots close to us
skyf('fall',238,320);GR='grass';SK=1
lowsun(690,70,36);fc(420,56,.56);fc(560,110,.4);fc(840,50,.44);vee(520,34,.8,7);birds((770,140,1),(620,40,1),(400,120,.9),(806,112,.8))
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
ridge(196,12,'#93a5b8',4);GP('M0 220Q220 190 460 186T900 206V420H0Z','#b98a4a','#a58a45')
# vineyard in orange and rust on the hill, round oaks on the skyline, two poles
kk=len(o)
for j in range(9):
    y=202+j*9.5+j*j*.5;cs=(('#c9653a','#b5503a','#d98a45'),('#e0963a','#e8a845','#d9803a'),('#d9822b','#c9602f','#e8b04a'))[j%3]
    L(f'M0 {y+14}Q450 {y-6} 900 {y+8}','#8f6a3a',2);[C(x,y+5-7*math.sin(x/900*3.14)+(900-x)*.004+rnd(-1.5,1.5),rnd(3.5,5)+j*.35,pick(cs)) for x in range(0,900,9)]
KEEP.append((kk,len(o)))
with evergreen():[(R(x-2,y-6,4,12,'#6d5648'),[C(x+a*r,y-r*.7+b*r,r*k,c) for a,b,k,c in((-.5,.1,.6,'#35603a'),(.5,.1,.62,'#35603a'),(0,-.3,.75,'#457a45'),(.2,-.45,.4,'#6b9a55'))]) for x,y,r in((330,196,17),(372,192,22),(404,196,14),(470,190,24),(520,190,16),(560,192,21),(604,194,14),(650,196,18))]
L('M440 196V146M434 152h12M588 196V150M582 156h12','#6d5a4a',3);[woods(y,8,9,15,5,a,b) for y,a,b in((200,240,320),(204,680,860))]
house(700,222,54,24,'#fffdf6','#cf5a3a',n=3,rows=1)
KE=len(o)
GP('M0 318H900V900H0Z','#9aa84a','#6f8a38')
# far apple rows on the slope, seen end on
P('M200 330L330 282H640L760 330V430H200Z','#8f9a45')
for i in range(-7,9):
    x0,x1=484+i*20,484+i*44
    for q in range(9):t=q/8;x=x0+(x1-x0)*t;y=284+t*70;C(x,y-6-t*6,6+t*7,pick(('#6f9a4a','#85ab55','#5f8a40','#a5b558')))
    if i%2:[C(x0+(x1-x0)*t+rnd(-4,4),282+t*70,2+t,'#cf3a2e') for t in(.3,.5,.7,.9)]
# grass alley with stripes of shade
GP('M478 322H500L980 900H-20Z','#a9b552','#6f8a38');[P(f'M{484-(y-322)*.62:.0f} {y}Q{484} {y-(y-322)*.03:.0f} {492+(y-322)*.6:.0f} {y+(y-322)*.02:.0f}L{492+(y-322)*.6:.0f} {y+(y-322)*.07:.0f}Q{484} {y+(y-322)*.03:.0f} {484-(y-322)*.62:.0f} {y+(y-322)*.05:.0f}Z','#4f6a2c','opacity=".32"') for y in(334,348,366,388,416,450,492,544,606,682,770)]
tufts(330,640,560,890,40,('#5f7f35','#8fa545','#b5bb5a'))
def apple(x,y,r,rot=0,stem=True):
    G(x,y,r/20,1,rot);P('M0 -15Q9 -20 16 -14Q24 -5 18 9Q11 20 0 17Q-11 20 -18 9Q-24 -5 -16 -14Q-9 -20 0 -15Z','#cf2f2a');P('M-9 -18Q-13 -17 -16 -14Q-24 -5 -18 9Q-11 20 0 17Q-13 12 -13 -2Q-13 -12 -9 -18Z','#9c1f24','opacity=".55"');E(1,-13,7,3.2,'#e8a83f');E(0,-13.4,3.6,1.7,'#7a3a22')
    E(9,-5,4.6,6.5,'#fff','opacity=".36" transform="rotate(25 9 -5)"')
    if r>30:P('M-14 -13Q-2 -4 12 -14Q6 -10 0 -10T-14 -13Z','#e8a83f','opacity=".5"');[C(a,b,.62,'#ffe0c0','opacity=".8"') for a,b in((-8,-4),(-4,4),(-12,3),(2,-1),(6,7),(-2,11),(13,5),(1,-7),(-15,-4),(-7,-9),(9,13),(15,-2),(-7,14),(3,3),(-10,9),(10,2),(-3,-1),(4,14),(17,3))]
    if stem:L('M0 -12Q1 -22 5 -27','#5f3f28',2.6)
    Z()
GRN=('#3f7434','#4f8a3a','#6fa548','#5a9440','#8fb552','#35662f');YEL=('#c9b545','#d9c35a','#d9a03f')
def tree_(x,y,h,seed,big=False):
    """a slim apple tree of the row, full of red apples"""
    r=random.Random(seed);w=h*.24;L(f'M{x} {y}Q{x+h*.02} {y-h*.4} {x-h*.01} {y-h*.86}','#6d4c38',max(2,h*.024));R(x+w*.18,y-h*.62,max(1.5,h*.01),h*.62,'#a58a68')
    for t in range(int(26 if h<200 else 40)):
        q=r.random();u=.2+.8*q;ww=w*(1.05-.62*q);C(x+r.uniform(-1,1)*ww,y-h*u+h*.02,h*r.uniform(.045,.075),r.choice(GRN[:4]+GRN[5:]))
    if h>150:
        for t in range(int(min(150,h*.26))):
            q=r.random();ww=w*(1.18-.62*q);leaf(x+r.uniform(-1,1)*ww,y-h*(.18+.83*q),h*r.uniform(.0024,.0034)+.12,r.choice(YEL) if r.random()<.16 else r.choice(GRN),r.uniform(0,360),'oval')
    n=int(9 if h<150 else 12+h*.022)
    for t in range(n):
        q=(t+.5)/n;ww=w*(1.0-.6*q);a,b=x+r.uniform(-1,1)*ww,y-h*(.2+.74*q);rr=max(2.4,h*r.uniform(.024,.031))
        if rr<5:C(a,b,rr,'#cf2f2a')
        else:apple(a,b,rr,r.uniform(-20,20),h>260)
sz=[620*.815**i for i in range(13)]
for i,k in reversed(list(enumerate(sz))):
    if k>330:continue
    for s in(-1,1):E(484+s*.63*k,300+k,k*.2,k*.035,'#3f5a28','opacity=".5"');tree_(484+s*.63*k,300+k,1.12*k,i*2+(s>0))
KEEP.append((KE,len(o)))
# tractor coming down the alley with bins of apples
G(484,532,.62);E(0,2,92,12,'#000','opacity=".25"');R(-62,-64,26,64,'#2b2b30','rx="8"');R(36,-64,26,64,'#2b2b30','rx="8"');R(-26,-92,52,62,'#c9302a');R(-20,-84,40,30,'#8f1f1c');[R(-18,-82+i*7,36,3,'#d9d2c4') for i in range(4)];C(-18,-44,6,'#fff3c0');C(18,-44,6,'#fff3c0');[L(d,'#2b2b30',5) for d in('M-34 -92V-168H34V-92',)];R(-42,-176,84,10,'#c9302a','rx="4"');Z();bust(484,474,58,'#3f6f9a',skin=SKIN[1],hat='flat',neck='#e8b23a');G(484,532,.62);R(-34,-96,68,8,'#8f1f1c');R(-14,-30,28,22,'#4a4a50');Z()
KE=len(o)
for i,k in reversed(list(enumerate(sz))):
    if k<=330:continue
    if i<=1:continue
    for s in(-1,1):E(484+s*.63*k,300+k,k*.2,k*.035,'#3f5a28','opacity=".5"');tree_(484+s*.63*k,300+k,1.12*k,i*2+(s>0))
KEEP.append((KE,len(o)))
# the big dark bin and the two pickers
def bin_(x,y,s):
    G(x,y,s);E(6,2,112,13,'#000','opacity=".28"')
    r=random.Random(3)
    P('M-100 -112L-84 -128H84L100 -112Z','#2a3546')
    for a,b in sorted(((r.uniform(-86,86),r.uniform(-140,-108)) for _ in range(62)),key=lambda p:p[1]):
        if b>-108-34*math.cos(a/92*1.45):apple(a,b,11,r.uniform(-60,60),r.random()<.4)
    R(-100,-112,200,104,'#34435a');R(-100,-112,46,104,'#28344a');R(-104,-116,208,12,'#4a5d7a','rx="3"');[R(-88+i*30,-94+j*24,18,12,'#1f2838','rx="3"') for i in range(6) for j in range(3)];[R(x_,-112,6,104,'#4a5d7a') for x_ in(-100,-3,94)];[R(x_,-10,34,12,'#28344a') for x_ in(-98,-17,64)];Z()
bin_(478,742,1.02)
person(338,756,226,'#3a4152','#2f2d30','#4a3426',SKIN[1],arms=[(HOLD,None),('M18 -110Q36 -108 46 -96',None)],hat='cap',neck='#c9452f',beard='#4a3426');apple(412,606,12,10);apple(330,630,11,-20)
person(628,760,216,'#26375a','#3a3230','#b9b4ad',SKIN[0],arms=[('M-18 -110Q-34 -112 -44 -100',None),(HOLDR,None)],scarf=None,bun=False,neck='#e8b23a');G(628,760,1.44);E(0,-146,25,6,'#8f8a80');P('M-15 -147Q-13 -165 0 -165Q13 -165 15 -147Z','#a59f94');R(-15,-151,30,4,'#6d685f');P('M-16 -88H18L16 -58Q0 -48 -14 -58Z','#c9452f');L('M-14 -88L-8 -118M16 -88L8 -118','#8f2f22',3);Z();[apple(628+a,634+b,9.5,q,False) for a,b,q in((-14,0,10),(4,-5,-20),(18,1,30))];apple(563,612,12,-8)
# nearest trees frame the picture
KE=len(o)
for i in(1,):
    k=sz[i]
    for s in(-1,1):E(484+s*.74*k,300+k*1.05,k*.2,k*.035,'#3f5a28','opacity=".5"');tree_(484+s*.76*k,300+k*1.08,1.16*k,77+(s>0))
KEEP.append((KE,len(o)))
# branch close to us with big dotted apples
KE=len(o)
L('M-10 60Q90 70 170 40T330 66','#7a4f34',11);L('M-10 57Q90 66 170 37T326 62','#a5744f',3.4);L('M96 60Q110 100 96 130M214 44Q230 70 236 96M20 62Q26 96 20 120','#7a4f34',6)
r=random.Random(9)
for a,b,s_,q,c in((40,36,2.6,-60,1),(80,96,2.7,150,2),(130,30,2.8,30,0),(160,84,2.6,120,3),(200,20,2.5,-20,4),(262,38,2.8,60,1),(290,92,2.5,140,2),(330,50,2.6,90,0),(14,18,2.4,20,3),(52,120,2.3,170,4),(190,110,2.4,190,1),(310,24,2.2,10,3),(250,132,2.2,170,2)):
    G(a,b,s_,1,q);P('M0 -16Q10 -8 9 3Q7 13 0 18Q-7 13 -9 3Q-10 -8 0 -16Z',GRN[c]);P('M0 -16Q10 -8 9 3Q7 13 0 18Z','#000','opacity=".13"');L('M0 -14V22M0 -4L6 -8M0 3L7 -1M0 10L5 7M0 -4L-6 -8M0 3L-7 -1M0 10L-5 7','#c9d98a',1,'opacity=".8"');Z()
apple(100,164,46,-6);apple(238,130,42,10);apple(20,152,38,-14)
KEEP.append((KE,len(o)))
# grass in front with windfalls, hedgehog and birds
litter(120,780,790,896,44,1.4,('#d9c35a','#c9a03f','#d9822b','#a9b03f','#c9b545'));[apple(x,y,q_,a,True) for x,y,q_,a in((150,868,17,30),(214,884,15,-40),(330,846,14,70),(560,870,17,-20),(596,884,14,50),(700,862,16,100),(770,886,15,-60),(420,812,12,20),(690,806,12,-30))]
hedgehog(276,882,1.35);robin(468,874,1.4,-1);E(812,892,40,7,'#000','opacity=".2"');P('M778 836H846L838 892H786Z','#c0392b');P('M778 836H796L800 892H786Z','#000','opacity=".18"');L('M780 838Q812 790 844 838','#4a4a50',4);[apple(790+q*15,832-(q%2)*7,11,q*30,q%2==0) for q in range(4)];R(775,834,74,8,'#e05a45','rx="3"');shroom(70,890,1.1);shroom(98,894,.8)
