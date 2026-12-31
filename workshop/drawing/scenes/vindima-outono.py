# from the photos: harvesters on a schist path between terraces, grey crates on the shoulder, vines turning yellow and red, the river below
skyf('fall',205,420);GR='grass';SK=2
lowsun(760,96,42);fc(150,70,.8);fc(420,60,.66);fc(590,120,.46);birds((300,140,1.2),(340,166,1),(640,60,1.1))
ridge(230,22,'#8fa5b5',2);ridge(268,20,'#8f9c86',7)
# terraced hills on the other bank: stripes of vines between stone walls, dark woods
def hill(d,c,cx,cy,rx,ry,n,cs,st='#c2ad86',seed=1):
    r=random.Random(seed);i=f'h{len(o)}';kk=len(o);P(d,c);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">')
    for k in range(n):
        t=(k+1)/n;a,b=rx*t,ry*t;L(f'M{cx-a:.0f} {cy}A{a:.0f} {b:.0f} 0 0 1 {cx+a:.0f} {cy}',st,3+t*3);m=int(14+t*60)
        for j in range(m):q=math.pi*(1+(j+.5)/m);C(cx+a*math.cos(q),cy+b*math.sin(q)-5-t*4,3.4+t*4.6,r.choice(cs))
    Z();KEEP.append((kk,len(o)))
HV=('#c9753a','#d9a03f','#b5502f','#a9983a','#e0b84a')
hill('M0 440V270Q150 210 330 262Q470 300 560 380L600 440Z','#b59a66',180,520,470,300,13,HV,seed=2)
hill('M420 440Q560 300 700 268Q820 250 900 276V440Z','#ab9562',820,520,420,280,12,('#d98a3a','#c4602f','#e0b04a','#8f8a3a','#a5452f'),seed=5)
woods(300,16,14,24,14,40,150,cs=('#5f7a45','#7a8a45','#4f6a40'));woods(330,18,12,22,14,640,780,cs=('#5f7a45','#8a8a45','#4f6a40'))
house(236,338,74,30,'#fffdf6','#cf5a3a',n=3,rows=1);cyp(226,340,56);cyp(322,340,50);house(716,352,66,28,'#fffdf6','#cf5a3a',n=3,rows=1)
i='rd';A(f'<defs>{grad(i,(0,"#a9ccd6"),(1,"#5f97ad"))}</defs>');P('M360 470Q420 424 560 420T900 408V520H330Z',f'url(#{i})');ripples(432,500,9,'#e8f4f6',x0=430,x1=880);mist(600,424,230,.45);G(660,446,.36);P('M-130 -24Q-110 24 -60 26H60Q120 20 146 -46Q100 -8 40 -6T-130 -24Z','#6b3a22');R(-6,-150,7,146,'#8d5a36');P('M-62 -146H60L52 -38H-56Z','#fff6df');[C(-76+i*30,-20,15,'#b97a48') for i in range(4)];Z()
# our own slope: bank of broken schist at the left, pale stony path, rows of vines at the right
P('M0 330Q110 330 200 380Q300 430 380 480L300 900H0Z','#a08c74');k=len(o);A(f'<clipPath id="b{k}"><path d="M0 336Q110 336 200 386Q300 436 372 484L250 900H0Z"/></clipPath><g clip-path="url(#b{k})">')
for y in range(350,900,17):
    x=-20
    while x<390:w=rnd(18,54);P(f'M{x:.0f} {y+rnd(-4,4):.0f}l{w:.0f} {w*.36:.0f}l{-w*.16:.0f} 11l{-w:.0f} {-w*.34:.0f}Z',pick(('#8a7864','#756552','#b5a288','#9a8770','#c2b096','#6b5c4c')));x+=w*.9
Z();[bush(x,y,r,'#8a7a35','#aa9a42','#cfc05a') for x,y,r in((40,340,30),(104,346,24),(168,374,20),(30,520,18),(210,440,14))]
GP('M372 484L440 470Q470 474 480 490L640 900H140Q250 700 372 484Z','#d9c6a4','#bfa87f');[L(f'M{x-a} {y}q{a*.5} -4 {a} 0','#a08a66',2.4,'opacity=".6"') for x,y,a in((420,520,16),(400,560,22),(450,600,20),(380,640,26),(430,690,30),(350,740,30),(470,760,30),(300,820,36),(420,850,40),(540,860,30))];[rock(x,y,r,'#a8967a') for x,y,r in((344,590,9),(312,660,11),(270,740,13),(520,640,9),(566,760,12),(228,826,15))]
GP('M480 490Q640 478 900 486V900H640Z','#b59f62','#8a7640')
for j,(x0,y0,x1,y1,h0,h1,n) in enumerate(((560,500,900,508,40,48,16),(540,520,900,548,52,70,13),(526,548,900,610,66,100,11))):vrow(x0,y0,x1,y1,h0,h1,n)
# far pickers on the path and a tractor waiting with full crates
G(430,486,.8);R(-34,-52,56,30,'#c9452f');R(-26,-84,34,34,'#2f3a44');R(-22,-80,26,24,'#a9d5e2');C(-20,-14,17,'#2b2b30');C(-20,-14,7,'#d9b84a');C(20,-10,11,'#2b2b30');C(20,-10,4.5,'#d9b84a');Z();[crate(480+i*24,482-j*13,.32) for i in range(2) for j in range(2)]
person(392,612,120,'#6a5a9a','#3f5f8f','#4a3426',SKIN[1],arms=[(DN,None),(DNR,None)],hat='cap');crate(436,602,.62);person(478,618,118,'#2b2b33','#2f8f8f','#8a5a2c',SKIN[0],arms=[(DN,None),(DNR,None)],hat='straw');[L(d,'#5d6268',3) for d in('M410 572h12','M450 574h14')]
person(664,588,104,'#e0a83a','#5a4a40','#b9b4ad',SKIN[0],arms=[(FWL,None),(HOLDR,None)],scarf='#c9452f');person(806,586,104,'#3f7a52','#4a3a30','#4a3426',SKIN[1],arms=[(FW,None),(HIP,None)],hat='flat')
# the man with the full crate on his shoulder
person(300,872,300,'#4f86b5','#3f5270','#2b2320',SKIN[2],arms=[('M-18 -108Q-40 -122 -34 -160',SKIN[2]),('M18 -108Q40 -124 34 -160',SKIN[2])],hat='cap',beard='#2b2320');crate(300,556,1.75,r=-6)
# big vine in front with ripe black grapes
def branch(x,y,s,seed):
    r=random.Random(seed);L(f'M{x} 900Q{x-14*s} {y+120*s} {x+6*s} {y+40*s}T{x-10*s} {y-30*s}','#5f4232',15*s);L(f'M{x-230*s} {y-6*s}Q{x} {y-34*s} {x+230*s} {y+4*s}','#6d4c38',8*s)
    for i in range(46):leaf(x+r.uniform(-215,215)*s,y+r.uniform(-70,54)*s,r.uniform(2.1,3.4)*s,r.choice(VL),r.uniform(-60,60),'maple')
branch(752,700,1,3)
[grapes(x,y,s) for x,y,s in((600,806,1.1),(690,836,1.3),(800,820,1.2),(872,850,1.15))];[leaf(x,y,3.2,c,a,'maple') for x,y,c,a in((590,730,'#c9553a',-20),(700,744,'#e8b23a',15),(790,730,'#b5452f',-8),(866,756,'#d9822b',24),(640,748,'#a9b03f',30))]
# cutting: hands with secateurs, crates on the ground, lunch for the group
person(568,886,176,'#c9452f','#4a5a7a','#8a5a2c',SKIN[0],arms=[(FW,None),(HOLD,None)],hat='straw');G(632,770,1,1,-20);L('M0 0L18 -8M0 6L18 12','#c9301f',5);L('M18 -8L34 6M18 12L34 0','#cfd6d9',5);Z();crate(478,890,1.05);crate(480,846,1.0);crate(106,884,1.3);crate(110,832,1.2,'white');crate(196,892,1.05);litter(200,460,850,896,12,1.7);robin(106,776,1.05);dog(420,826,.9);blowing(5,560,700,250,300,1)
