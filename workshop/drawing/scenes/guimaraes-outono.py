# from the photo: the castle across its lawn; coordinates of the enlarged photo (1545 wide) inside the group, tall keep behind, square towers, all merlons pointed, two dark trees before the wall
skyf('fallgold',611,640);GR='grass';SK=2;GREEN=.0
lowsun(110,128,44);pc(300,64,.62,'#fff8ea','#f0cfa5');pc(792,78,.74,'#fff8ea','#f0cfa5');vee(250,176,1.15,9);birds((690,50,1.1),(730,76,.9),(668,190,1));starlings(816,168,26,56,24,4);blowing(4,640,700,110,170,1.1);pc(40,214,.42,'#fff8ea','#f0cfa5')
r=random.Random(5)
# hills of the Ave valley and woods behind the castle
P('M0 620V436Q80 410 190 430T420 420T640 430T900 400V640H0Z','#a9b5a0');P('M700 640V540Q800 510 900 520V640Z','#7f8f5a');woods(560,16,18,30,20,730,900);woods(470,60,14,26,16,0,900)
S,SD,SL='#bda272','#846b43','#dcc596'
A('<g transform="translate(0 68) scale(.5833)">')
def face(ps,c=S,n=20,b='#94794c'):
    """masonry: rows of long granite blocks"""
    poly(ps,c);k=len(o);A(f'<clipPath id="f{k}"><path d="'+'M'+'L'.join(f'{a} {b_}' for a,b_ in ps)+f'Z"/></clipPath><g clip-path="url(#f{k})">')
    xs=[p[0] for p in ps];ys=[p[1] for p in ps]
    for _ in range(n):w=r.uniform(24,54);a,q=r.uniform(min(xs)-10,max(xs)),min(ys)+8+18*int(r.uniform(0,(max(ys)-min(ys))/18));R(a,q,w,12,r.choice((b,b,SL if c==S else '#a08758',SD if c==S else b)),f'opacity="{r.uniform(.35,.8):.2f}" rx="2"')
    Z()
def mer(x,y,w,h,c=S,d=SD):
    """one pointed merlon: x centre, y foot"""
    P(f'M{x-w/2} {y+4}V{y-h*.62}Q{x-w*.42} {y-h*.86} {x} {y-h}Q{x+w*.42} {y-h*.86} {x+w/2} {y-h*.62}V{y+4}Z',c);P(f'M{x+w*.14} {y+4}V{y-h*.93}Q{x+w*.44} {y-h*.84} {x+w/2} {y-h*.62}V{y+4}Z',d,'opacity=".6"')
def mers(xs,y0,y1,w,h,c=S,d=SD):
    n=len(xs)
    for i,x in enumerate(xs):mer(x,y0+(y1-y0)*i/max(1,n-1),w,h,c,d)
# far right tower, half in the shade
face([(1355,436),(1512,430),(1512,860),(1355,860)],S,44);poly([(1355,500),(1470,560),(1512,620),(1512,880),(1355,880)],'#5a4526','opacity=".5"');mers((1372,1412,1454,1498),440,434,27,50)
# keep
for x in(988,1003):mer(x,112,11,44,SD,'#5f4a2a')
face([(664,100),(976,100),(976,570),(664,570)],S,190);face([(976,100),(1016,108),(1016,570),(976,570)],SD,30,'#5f4a2a')
mers((679,723,763,805,844,900,960),104,104,28,46);mer(679,104,32,42);R(664,96,312,10,SL,'opacity=".7"')
[P(f'M{x} {y}q{r.uniform(-8,8):.0f} 90 4 {l}h{w}q-6 -90 2 {-l}Z',SD,f'opacity="{q}"') for x,y,l,w,q in((690,106,430,22,.4),(744,106,150,30,.35),(842,106,240,26,.45),(900,106,120,16,.4),(930,250,250,24,.35),(780,300,220,18,.3))];[P(f'M{x} {y}h26v44h-26Z','#4a3826') for x,y in((800,196),)];L('M796 194h34','#e8d6ac',7);[R(x,y,9,34,'#4a3826') for x,y in((720,400),(890,420))]
# visitors high up between the merlons
for x,c,h_ in((784,'#c9301f','#e0a83a'),(872,'#2f6a8f','#c9452f'),(928,'#e0a83a','#8a4a8f')):C(x,64,11,SKIN[0]);P(f'M{x-12} 62Q{x-12} 44 {x} 44Q{x+12} 44 {x+12} 62Z',h_);P(f'M{x-16} 98Q{x-16} 76 {x} 76Q{x+16} 76 {x+16} 98Z',c)
L('M940 98V14','#4c3a30',5);P('M942 14q18 -8 32 0t32 0v36q-16 6 -32 0t-32 0Z','#c9301f');P('M942 14q10 -5 18 -3v36q-8 -2 -18 3Z','#1b7a45');C(961,31,7,'#f4c93a')
# turret behind the middle tower
face([(600,440),(648,440),(648,520),(600,520)],SD,8,'#5f4a2a');mers((610,624,638),442,442,13,34,SD,'#5f4a2a')
# left tower
face([(40,432),(112,432),(112,846),(48,846)],S,60);face([(112,432),(268,436),(268,840),(112,846)],SD,70,'#5f4a2a');mers((50,68,88,105),434,434,16,44);mers((126,150,176,206,236,256),436,438,18,42,SD,'#5f4a2a')
# curtain walls
face([(268,572),(434,566),(434,842),(268,842)],S,64);mers((282,305,330,356,382,410),574,568,19,46)
face([(434,500),(598,500),(598,842),(434,842)],S,90);mers((450,479,508,539,570,590),504,502,22,52)
[P(f'M{x} {y}q{r.uniform(-8,8):.0f} 90 4 {l}h14q-6 -90 2 {-l}Z',SD,'opacity=".28"') for x,y,l in((350,590,220),(396,585,200),(455,520,260),(540,540,250),(318,610,190))]
# middle curtain between the towers, shadow of the tower on it
face([(757,562),(1018,560),(1018,842),(757,842)],S,96);poly([(757,566),(850,590),(884,660),(900,842),(757,842)],'#5a4526','opacity=".45"');[P(f'M{x} {y}q6 60 2 {l}h{w}q-4 -60 2 {-l}Z',SD,f'opacity="{q}"') for x,y,l,w,q in((910,566,160,20,.45),(958,566,240,26,.4))];[R(x,640,9,36,'#4a3826') for x in(936,994)];mers((772,812,852,896,940,982),566,564,30,58)
C(812,540,8,SKIN[1]);C(964,546,8,SKIN[0]);P('M800 562Q800 548 812 548T824 562Z','#3f7a52');P('M952 564Q952 552 964 552T976 564Z','#d9762f')
# middle tower
face([(597,498),(714,496),(714,842),(597,842)],S,78);face([(714,496),(757,506),(757,842),(714,842)],SD,24,'#5f4a2a');mers((610,641,673,702),500,498,24,52);mers((722,737,751),502,508,12,48,SD,'#5f4a2a');face([(592,790),(728,788),(728,848),(592,848)],SL,14)
# great right tower
face([(1252,366),(1368,398),(1368,890),(1262,914)],SD,100,'#5f4a2a');mers((1266,1282,1298),370,380,15,56,SD,'#5f4a2a');[R(x,432,13,48,'#d9b88a') for x in(1332,1352)]
face([(1018,360),(1252,362),(1264,914),(1018,852)],S,190);mers((1032,1073,1113,1156,1198,1240),366,366,31,60);R(1131,484,5,44,'#4a3826');[P(f'M{x} {y}q{r.uniform(-8,8):.0f} 90 4 {l}h{w}q-6 -90 2 {-l}Z',SD,f'opacity="{q}"') for x,y,l,w,q in((1040,366,300,22,.4),(1096,366,180,30,.35),(1060,640,200,26,.4),(1140,560,300,14,.35))];R(1084,600,8,40,'#4a3826');P('M1170 380Q1186 600 1172 880L1226 896Q1214 640 1222 380Z',SD,'opacity=".25"')
# low old wall at the left edge
face([(0,700),(58,712),(66,850),(0,850)],SD,14,'#5f4a2a')
Z()
# lawn on its mound, rock, pale curving paths
P('M0 566Q120 548 250 556Q420 548 560 560Q660 566 740 600Q820 616 900 600V900H0Z','#7fa648');P('M0 640Q240 560 520 580Q760 600 900 680V900H0Z','#93b554')
P('M430 560Q452 530 480 540Q530 556 552 566Z','#9c8a66');P('M430 560Q452 530 480 540Q462 548 460 562Z','#000','opacity=".2"')
P('M0 668Q60 640 140 622Q230 600 300 568L322 570Q250 616 160 640Q60 664 0 694Z','#ecd6a4');P('M0 760V716Q60 744 170 752Q330 766 520 744Q720 716 900 740V806Q720 770 540 798Q330 826 150 806Q60 796 0 760Z','#f0dcae');L('M0 716Q60 744 170 752Q330 766 520 744Q720 716 900 740','#c9a86f',4);L('M0 762Q60 798 150 808Q330 828 540 800Q720 772 900 808','#c9a86f',4)
# the two dark trees before the wall stay green
with evergreen():
    R(112,390,10,172,'#5a4434');R(112,390,3.500,172,'#000','opacity=".25"');L('M116 470l-14 -26M118 440l16 -22','#5a4434',4)
    for x,yb,w,top,ct in((120,440,50,250,((0,.12),(.25,.5),(.55,.86),(.8,1),(1,.55))),(322,540,38,348,((0,.1),(.3,.5),(.7,.9),(.9,1),(1,.7)))):
        for i in range(34):
            t=i/33;y=top+(yb-top)*t;q=next(a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]) for a,b in zip(ct,ct[1:]) if a[0]<=t<=b[0])*w;[C(x+rnd(-.85,.85)*q,y+rnd(-3,3),rnd(6,10),pick(('#1c4431','#24563a','#2c6544'))) for _ in range(4)]
        [L(f'M{x+rnd(-w*.5,w*.6):.0f} {rnd(top+30,yb-6):.0f}q4 -6 2 -11','#4a8a5c',2.4) for _ in range(34)]
    R(318,536,7,32,'#5a4434')
# trees at both sides in autumn colours, clipped green bush as in the photo
ft(884,690,2.0,'gold');ft(826,640,1.05,'orange');ft(872,470,.9,'red') if 0 else None;bush(8,560,26,'#a5452f','#d9702b','#f0a550')
with evergreen():E(196,722,46,8,'#000','opacity=".2"');bush(196,694,33,'#2e6a3f','#3f8a4b','#6fae52')
litter(0,900,600,720,46,1.1);litter(0,900,820,896,60,2)
# little visitors by the wall
for x,y,h,c,l in((172,622,44,'#c9301f','#3a4a6a'),(196,618,40,'#2f6a8f','#3f3a44'),(244,606,42,'#f3e6cd','#4a3a30'),(300,572,36,'#8a4a8f','#2f3a4f')):person(x,y,h,c,l,neck=True)
# foreground: walk in warm coats, a pile of leaves, gardener with a rake and a barrow, chestnuts, robin
person(560,800,150,'#8a3f5f','#3f3a44','#b9b4ad',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(HOLD,None),(UPR,None)]);person(634,806,160,'#2f5f7a','#4a3f38','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',beard='#d8d4cc',arms=[(DN,None),(HIPR,None)])
person(404,812,112,'#c9301f','#3a4a6a','#4a3426',SKIN[0],neck='#f3e6cd',hat='wool',hatc='#2f6a8f',arms=[(UP,None),(UPR,None)]);[leaf(x,y,k,c,None,'maple') for x,y,k,c in((352,690,1.05,'#d9822b'),(336,726,.8,'#e0a83a'),(462,694,1.1,'#c9452f'),(474,740,.85,'#f0c14b'),(384,640,.9,'#b5452f'),(428,636,1,'#e0a83a'),(404,618,.8,'#d9822b'))];dog(480,816,.72)
barrow(84,872,1.25,1,'leaves');rake(196,884,128,8);person(238,884,176,'#5f7a3a' if 0 else '#3f6f8f','#5a4a3a','#6b4a2c',SKIN[1],arms=[(FWL,None),(HIPR,None)],hat='cap',neck='#d9762f');pile(338,884,1.15);basket(716,890,1.15,'chestnuts');burr(776,884,1.1);nut(806,890,1.2,20);burr(652,890,.9);robin(860,876,1.05,-1);squirrel(744,700,1.05,-1);pigeon(470,880,1.1);pigeon(520,868,1,-1,'#e8ecf0')
