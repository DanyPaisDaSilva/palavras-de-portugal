# from the photo: the main front seen from the square, drawn in the coordinates of the photo and enlarged; in front the November fair of convent sweets and crates of Alcobaça apples
skyf('fall',421,640);GR='none';SK=3;GREEN=.0
S0,X0,Y0=1.42,78,90;TY=36
# big clouds with blue holes as in the photo
for x,y,s in((90,150,1.25),(250,90,.8),(820,110,1.2),(700,190,1.0),(110,262,.78),(860,262,.9),(480,40,.55),(150,40,.6),(640,44,.7)):pc(x,y,s,'#fff','#c3cedb')
A(f'<g transform="translate({-X0*S0:.1f} {TY-Y0*S0:.1f}) scale({S0})">')
O=('#dcbf8e','#a98a5c','#f1dcb2');D=('#8f7a5c','#635340','#b5a07c');W='#fbf6ec'
def bl(x0,x1,y0,y1,c=O,n=None,op=.35):
    R(x0,y0,x1-x0,y1-y0,c[0])
    for _ in range(n if n is not None else int((x1-x0)*(y1-y0)/200)):a=rnd(x0,max(x0,x1-13));R(a,rnd(y0,y1-5),rnd(7,13),3.4,pick((c[1],c[2],D[0])),f'opacity="{op}" rx="1"')
def cor(x0,x1,y,h=5,c=O):R(x0,y,x1-x0,h,c[2]);R(x0+2,y+h,x1-x0-4,h*.55,c[1]);R(x0,y-1.2,x1-x0,1.6,D[0])
def pil(x,y0,y1,w=11):
    """pilaster with a carved capital"""
    R(x-w/2,y0,w,y1-y0,O[2]);R(x-w/2,y0,w*.35,y1-y0,O[1],'opacity=".55"');R(x-w*.72,y0,w*1.44,4,O[2]);P(f'M{x-w*.7} {y0+4}Q{x-w*.5} {y0+13} {x-w*.45} {y0+14}H{x+w*.45}Q{x+w*.5} {y0+13} {x+w*.7} {y0+4}Z',D[2]);[C(x+a*w*.4,y0+8,1.7,O[2]) for a in(-1,0,1)];R(x-w*.7,y1-6,w*1.4,6,D[2])
def og(x0,x1,ya,yb,k=.95):w=x1-x0;m=(x0+x1)/2;return f'M{x0:.1f} {yb:.1f}V{ya+w*k:.1f}Q{x0+w*.02:.1f} {ya+w*k*.34:.1f} {m:.1f} {ya:.1f}Q{x1-w*.02:.1f} {ya+w*k*.34:.1f} {x1:.1f} {ya+w*k:.1f}V{yb:.1f}Z'
def obel(x,tip,base,w,c=D):
    """stone pyramid on a base"""
    h=base-tip;R(x-w*.6,base-h*.16,w*1.2,h*.16,c[2]);R(x-w*.42,base-h*.3,w*.84,h*.14,c[0]);P(f'M{x-w*.5} {base-h*.3}L{x} {tip}L{x+w*.5} {base-h*.3}Z',c[0]);P(f'M{x-w*.5} {base-h*.3}L{x} {tip}L{x-w*.06} {base-h*.3}Z',c[1]);C(x,tip,w*.13,c[2])
def saint(x,y,h,c=D):
    """statue in a niche, y = feet"""
    P(f'M{x-h*.17} {y}Q{x-h*.24} {y-h*.5} {x-h*.12} {y-h*.76}H{x+h*.12}Q{x+h*.24} {y-h*.5} {x+h*.17} {y}Z',c[0]);P(f'M{x-h*.17} {y}Q{x-h*.24} {y-h*.5} {x-h*.12} {y-h*.76}H{x-h*.02}V{y}Z',c[1],'opacity=".6"');C(x,y-h*.87,h*.12,c[2]);R(x-h*.24,y,h*.48,h*.1,c[2])
# ---- long white wings with red roofs
for s,xs in((0,(83,132,183,232)),(1,(550,598,650,702))):
    a,b=(40,268) if s==0 else (512,760);R(a,378,b-a,124,W);P(f'M{a} 379L{a} 361H{b-(8 if s==0 else 0)}L{b} 379Z','#c4513a') if s==0 else P(f'M{a} 379L{a+20} 361H{b}V379Z','#c4513a')
    [L(f'M{a+i*7} 378v-15','#94341f',1.4,'opacity=".6"') for i in range(int((b-a)/7)+1)];R(a,376,b-a,4,O[2]);R(a,380,b-a,2,O[1]);R(a,440,b-a,3,O[2])
    for x in xs:
        R(x-9,392,18,30,O[2]);R(x-11,389,22,4,O[1]);R(x-6,396,12,26,'#3f5a78');L(f'M{x} 396v26M{x-6} 405h12M{x-6} 413h12','#f4efe2',1.4);R(x-11,420,22,2.4,D[1]);[L(f'M{x-9+i*3} 414v7','#3a3430',1) for i in range(7)];L(f'M{x-10} 414h20','#3a3430',1.3)
        u=x-6 if s==0 else x+4;R(u-9,456,18,42,O[2]);R(u-11,453,22,4,O[1]);R(u-6,460,12,26,'#4a5f74' if s else '#8a6a44');s and L(f'M{u} 460v26M{u-6} 469h12M{u-6} 477h12','#f4efe2',1.3);R(u-6,486,12,12,O[0])
    R(a,498,b-a,5,O[1])
[obel(x,338,364,9) for x in(262,519)];obel(702,338,364,9)
# ---- body of the church
bl(268,513,350,478);bl(270,511,276,348)
# upper storey, towers
for c in(317.5,466.5):
    s=-1 if c<400 else 1
    bl(c-39,c+39,184,266);cor(c-43,c+43,178,5)
    for a in(-31,31):pil(c+a,188,258,11)
    P(f'M{c-14} 258V222A14 14 0 0 1 {c+14} 222V258Z',O[2]);P(f'M{c-9} 252V222A9 10 0 0 1 {c+9} 222V252Z','#3f4a5c');P(f'M{c-6} 243Q{c-5} 228 {c} 226Q{c+5} 228 {c+6} 243Z','#5a4a2f');C(c,245,1.8,'#c99a3a');R(c-9,250,18,3,D[2])
    # dark dome, lantern, spike
    P(f'M{c-29} 178Q{c-26} 160 {c-17} 154H{c+17}Q{c+26} 160 {c+29} 178Z','#6a6258');P(f'M{c-29} 178Q{c-26} 160 {c-17} 154H{c-5}Q{c-14} 162 {c-15} 178Z','#4a443d');[L(f'M{c+a} 154Q{c+a*1.4} 164 {c+a*1.6} 177','#8d857a',1.3) for a in(-9,3,12)]
    R(c-10,138,20,17,O[0]);R(c-10,138,6,17,O[1]);R(c+2,141,4,10,'#4a443d');R(c-13,153,26,3,O[2]);P(f'M{c-12} 138Q{c-9} 126 {c} 124Q{c+9} 126 {c+12} 138Z','#5f574d');C(c,122,3.2,D[2]);L(f'M{c} 121V100',D[1],1.8);C(c,112,2.2,D[2])
    for a in(-36,-22,22,36):R(c+a-3,172,6,6,D[2]);E(c+a,168,3.4,4.6,D[0]);C(c+a,162,2,D[2])
    [saint(c+a,170,15) for a in(-29,29)]
# gable between the towers: niche with the Virgin, volutes, cross
P('M362 262V240Q374 238 374 226V198Q366 194 366 184H416Q416 194 408 198V226Q408 238 420 240V262Z',O[0]);R(364,182,54,5,O[2]);P('M368 182Q369 170 378 172Q382 160 391 160Q400 160 404 172Q413 170 414 182Z',D[2]);[C(x,176,4.4,D[0]) for x in(371,411)];C(391,170,5,O[2]);cross(391,160,.78,D[1])
[pil(x,188,240,7) for x in(377,405)];P('M382 242V210A9 9 0 0 1 400 210V242Z',O[1]);saint(391,240,30,('#efe2c4','#bfa77c','#fff6df'));[(C(x,246,8.5,O[2]),C(x,246,5,O[1]),C(x,246,2.2,O[2])) for x in(367,415)];P('M383 262h16l-8 14Z',D[2])
cor(264,517,262,7);[C(x,273,2,D[2]) for x in range(272,514,11)]
# second storey: rose window, two small windows, four saints
for x in(284,338,443,499):pil(x,280,346,12)
C(391,318,33,O[2]);C(391,318,29,D[1]);C(391,318,26,O[2]);C(391,318,24,'#4a5a6e')
[(C(391+17*math.cos(a),318+17*math.sin(a),5.6,'none',f'stroke="{O[2]}" stroke-width="2"')) for a in[i*.5236 for i in range(12)]];[L(f'M{391+11*math.cos(a):.1f} {318+11*math.sin(a):.1f}L{391+24*math.cos(a+.26):.1f} {318+24*math.sin(a+.26):.1f}',O[2],1.6) for a in[i*.5236 for i in range(12)]];C(391,318,11,O[2]);C(391,318,8.6,'#33425a')
for x in(311.5,471):P(og(x-11,x+11,298,346),O[2]);P(f'M{x-3} 299L{x} 286L{x+3} 299Z',O[2]);C(x,286,2.2,D[2]);P(og(x-7,x+7,308,344),'#3f5a78');L(f'M{x} 312v32M{x-7} 326h14M{x-7} 335h14','#f1e6cc',1.3)
for x in(278,335,446,504):saint(x+(3 if x<400 else -3),344,30)
cor(264,517,346,6);[P(f'M{x} 355l3.500 5l3.500 -5Z',D[2]) for x in range(270,508,9)]
# ground storey: saints in tall niches, pilasters
for x in(281,331,450,500):pil(x,362,474,13)
for x in(306,476):P(f'M{x-11} 430V384A11 11 0 0 1 {x+11} 384V430Z',D[0]);P(f'M{x-8} 430V385A8 8 0 0 1 {x+8} 385V430Z',D[1]);saint(x,424,42,('#c9b083','#8f7a55','#efdcb0'));P(f'M{x-13} 430h26l-5 14h-16Z',D[2]);C(x,372,4,O[2]);P(f'M{x-9} 372l9 -8l9 8Z',D[2])
# portal: seven pointed arches one inside the other, columns, dark wooden door
P('M334 474V424Q338 376 391 366Q444 376 448 424V474Z',O[2])
for i in range(7):k=i*4;P(og(340+k,442-k,371+k*1.18,474,.56),(D[2],O[2],O[1])[i%3]);
for s in(0,1):
    for i in range(6):x=(343.5+i*4) if s==0 else (438.5-i*4);R(x-1.3,430,2.6,44,O[2] if i%2 else D[2]);R(x-2,427,4,4,O[2])
P(og(369,413,400,474,.62),'#4a2f1f');L('M391 402V474','#241710',2);[L(f'M{x} 416V474','#6b4630',1.3) for x in(376,383,399,406)];[L(f'M371 {y}H411','#6b4630',1.3) for y in(428,442,456)];[C(x,y,1.2,'#d9a53a') for x in(379,387,395,403) for y in(435,449,463)]
# ---- wide steps and the side walls with stone pyramids
bl(200,583,476,520,D,60,.5);R(200,474,96,4,O[2]);R(486,474,97,4,O[2])
for i in range(9):R(293-i*2.6,474+i*5.2,196+i*5.2,5.4,O[2]);R(293-i*2.6,474+i*5.2+3.3,196+i*5.2,2.1,O[1])
[obel(x,t,478,w) for x,t,w in((210,424,12),(228,430,11),(246,432,11),(262,430,11),(290,436,10),(492,436,10),(520,430,11),(537,432,11),(555,430,11),(573,424,12))]
R(196,516,96,5,D[1]);R(494,516,92,5,D[1])
Z()
vee(796,332,1.6,9);blowing(4,120,235,300,372,1.3);blowing(2,30,110,330,370,1.2)
# trees beside the steps
[ft(x,y,s,h) for x,y,s,h in((24,640,2.15,'gold'),(148,640,1.3,'red'),(884,640,1.4,'orange'))]
# sandy square
GP('M0 636H900V900H0Z','#e8c48c','#cf9f62');[L(f'M{x} {y}q{w*.5} -5 {w} 0','#b98a50',2.4,'opacity=".5"') for x,y,w in((60,660,90),(300,668,110),(620,664,120),(420,700,90),(200,720,70),(760,690,80),(380,760,60),(440,840,80))]
[person(x,y,h,c,l,hr,SKIN[k%3],neck=True,**e) for k,(x,y,h,c,l,hr,e) in enumerate(((372,652,62,'#2f6a8f','#3a4a6a','#4a3426',{}),(410,656,62,'#e0a83a','#4a3a50','#8a5a2c',dict(skirt=True)),(462,612,46,'#c9301f','#2d3340','#4a3426',{}),(520,664,64,'#3f7a52','#3a3f4a','#4a3426',dict(hat='flat')),(552,662,46,'#d9762f','#2c5f9a','#4a3426',dict(hat='wool')),(430,596,40,'#8a4a8f','#3a3f4a','#b9b4ad',{}),(478,590,38,'#f1e2c0','#3a4a6a','#4a3426',{})))]
litter(0,900,650,690,34,.9);litter(0,900,720,890,40,1.7)
# ---- left stall: Alcobaça apples
def stall(x,y,w,c1,c2,h=170):
    """y foot, x left"""
    for a in(x+6,x+w-12):R(a,y-h,7,h,'#8d5a36')
    n=8;s=w/n
    for i in range(n):a=x-10+i*(w+20)/n;b=(w+20)/n;c=c1 if i%2==0 else c2;P(f'M{a+ (n/2-i)*2.200:.1f} {y-h-44}H{a+b+(n/2-i-1)*2.200:.1f}L{a+b:.1f} {y-h}H{a:.1f}Z',c);P(f'M{a:.1f} {y-h}H{a+b:.1f}V{y-h+9}A{b/2:.1f} {b/2:.1f} 0 0 1 {a:.1f} {y-h+9}Z',c);P(f'M{a:.1f} {y-h}H{a+b:.1f}V{y-h+4}H{a:.1f}Z','#000','opacity=".12"')
bust(96,820,120,'#8a4a2f','#3a3f4a','#b9b4ad',SKIN[1],neck='#3f7a52',hat='flat',beard='#d8d4cc',arms=[(HIP,None),(HOLDR,None)],apron=None);bust(196,820,118,'#2f6a8f','#3a3f4a','#8a5a2c',SKIN[0],neck='#f0c14b',hat='wool',hatc='#c9452f',arms=[(HOLD,None),(UPR,None)])
stall(18,884,250,'#c9301f','#fff6df',186)
def box(x,y,w,h,cs,seed=1,r=11):
    q=random.Random(seed);P(f'M{x} {y-h}H{x+w}L{x+w-3} {y}H{x+3}Z','#7a4f2c')
    for j in range(2):
        for i in range(int(w/(r*1.75))):a=x+r+i*(w-2*r)/max(1,int(w/(r*1.75))-1);b=y-h-(3 if j==0 else -5)+q.uniform(-1.500,1.500);c=q.choice(cs);C(a,b,r,c);C(a-r*.3,b-r*.35,r*.28,'#fff','opacity=".55"');L(f'M{a} {b-r*.8}q1 -4 4 -6','#5a3a20',1.8)
    P(f'M{x-2} {y-h*.62}H{x+w+2}V{y}H{x}Z','#c4915a');L(f'M{x} {y-h*.32}H{x+w}','#8d5a30',2.4);R(x-2,y-h*.62,w+4,4,'#e0b47a')
REDA=('#c9301f','#d9452b','#b5281f','#e06a3a');YELA=('#f0c14b','#e8b23a','#f5d56a','#dfa52f')
box(24,842,76,44,REDA,1);box(104,842,76,44,YELA,2);box(184,842,78,44,REDA,3);R(14,842,262,10,'#8d5a36');box(14,896,84,46,YELA,4,12);box(102,896,84,46,REDA,5,12);box(190,896,84,46,YELA+REDA,6,12)
# ---- right stall: convent sweets and liqueurs
bust(700,820,118,'#8a4a8f','#3a3f4a','#8a5a2c',SKIN[0],neck='#f3e6cd',arms=[(HOLD,None),(HOLDR,None)],bun=True);bust(808,816,118,'#3f7a52','#3a3f4a','#4a3426',SKIN[1],neck='#e0a83a',hat='flat',arms=[(UP,None),(HIPR,None)])
stall(630,884,252,'#2f6a5a' if 0 else '#2c5f8f','#fff6df',186)
R(624,836,264,14,'#fffaf0');P('M628 850H884V896H628Z','#fffaf0');[P(f'M{628+i*32} 850h32l-16 16Z','#d9452b') for i in range(8)];[P(f'M{628+i*32} 896v-14l16 -10l16 10v14Z','#f0c14b','opacity=".55"') for i in range(8)]
def flask(x,y,s,c):G(x,y,s);E(3,0,14,4,'#000','opacity=".15"');P('M-13 0V-32Q-12 -42 -5 -46V-60H5V-46Q12 -42 13 -32V0Z',c);R(-6,-64,12,8,'#6b3f26');R(-13,-28,26,15,'#fff6df');L('M-9 -5V-34','#fff',2.6,'opacity=".5"');Z()
[flask(x,838,.95,c) for x,c in((646,'#a5281f'),(674,'#d98a1c'),(866,'#6b3a1c'))]
def dish(x,y,w):E(x,y,w,w*.2,'#d9d0bc');E(x,y-3,w,w*.2,'#fff');R(x-5,y,10,1,'#fff')
dish(724,836,32);[(C(724+a,826-b,7.5,'#f0b429'),C(722+a,823-b,2.4,'#ffe59a')) for a,b in((-20,0),(-7,2),(7,2),(20,0),(-13,11),(0,13),(13,11),(-6,23),(7,23))]
dish(806,836,40);P('M772 832V806Q806 796 840 806V832Q806 842 772 832Z','#e8b04a');E(806,806,34,8,'#b5652a');[L(f'M{806+a} {800+abs(a)*.12}l{a*.16} 12','#f7dca4',3) for a in(-22,-8,8,22)];C(806,804,4,'#fff6df')
# visitors and leaves on the sand between the stalls
person(356,868,176,'#6f7f3a','#3f3a44','#b9b4ad',SKIN[1],neck='#c9452f',hat='flat',arms=[(HIP,None),(HOLDR,None)]);person(430,872,166,'#b5452f','#4a3a50','#b9b4ad',SKIN[0],skirt=True,neck='#e8b23a',bun=True,arms=[(FWL,None),(UPR,None)]);C(385,762,8,'#c9301f');C(383,759,2.4,'#fff','opacity=".6"')
person(560,880,112,'#2c7fd0','#5a4a40','#4a3426',SKIN[2],hat='wool',hatc='#f0c14b',neck='#c9301f',arms=[(UP,None),(HIPR,None)]);C(533,768,9,'#d9452b');C(530,765,2.6,'#fff','opacity=".6"');pigeon(312,888,.95);dog(492,890,.72);blowing(3,556,612,690,760,1.1)
