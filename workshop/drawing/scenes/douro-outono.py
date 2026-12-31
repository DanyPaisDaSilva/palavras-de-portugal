# from the photos: the bend of the river seen from above Pinhão, striped hills, the village and the iron bridge at the foot; autumn vines red, orange and yellow behind curved stone walls
skyf('fallgold',207,360);GR='none';SK=2
lowsun(620,92,44);pc(130,70,.8,'#fff8ea','#f0cfa5');pc(380,54,.62,'#fff8ea','#f0cfa5');pc(820,64,.6,'#fff8ea','#f0cfa5');vee(300,130,1.2,9);birds((740,140,1),(774,160,.85))
ridge(196,18,'#a9b4c0',2);ridge(226,16,'#b0a59a',6);mist(200,226,300,.5,'#fff3e0');mist(660,218,240,.45,'#fff3e0')
RED=('#a5382f','#c4522f','#d9703a','#8f2f2f');ORA=('#d9803a','#e09a3f','#c9652f','#e8b04a');YEL=('#e0b84a','#d9a53a','#c9b04a','#efcf6a');MIX=RED+ORA+YEL
def hill(d,c,rows,st='#d9c9a5',seed=1,r0=4,r1=8,wood=()):
    """rows: list of (path as function t->(x,y), colours) from top to bottom; each row is a stone wall with vines on it"""
    r=random.Random(seed);i=f'h{len(o)}';kk=len(o);P(d,c);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">')
    for j,(f,cs) in enumerate(rows):
        k=r0+(r1-r0)*j/max(1,len(rows)-1);pts=[f(t/40) for t in range(41)];L('M'+'L'.join(f'{x:.0f} {y+k*1.25:.0f}' for x,y in pts),st,k*.62);L('M'+'L'.join(f'{x:.0f} {y+k*1.6:.0f}' for x,y in pts),'#8a7350',k*.26,'opacity=".7"')
        n=int(sum(math.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(pts,pts[1:]))/(k*1.75))
        for q in range(n):x,y=f((q+.5)/n);C(x+r.uniform(-1,1),y-k*.1+r.uniform(-1.5,1.5),k*r.uniform(.72,1.05),r.choice(cs))
    for x,y,n,j,a,b in wood:
        for _ in range(n):C(r.uniform(x-a,x+a),r.uniform(y-j,y+j),r.uniform(b*.7,b*1.2),r.choice(('#4f6a40','#5f7a45','#6f8545','#3f5a38')))
    Z();KEEP.append((kk,len(o)))
def bowl(cx,cy,rx,ry,a0,a1):return lambda t:(cx+rx*math.cos(a0+(a1-a0)*t),cy+ry*math.sin(a0+(a1-a0)*t))
PI=math.pi
# river: from far right behind the hills round the bend to the front left
i='rv';A(f'<defs>{grad(i,(0,"#f3d9ae"),(.35,"#a9c4c4"),(1,"#4f8295"))}</defs>');R(0,262,900,500,f'url(#{i})')
hill('M0 250Q90 214 190 232Q330 262 420 330Q470 372 440 410Q380 452 230 470Q90 484 0 500Z','#b08a55',[(bowl(90,640,110+j*0+j*26,120+0*j+j*0+ (0),PI*1.02,PI*1.98),MIX) for j in range(0)]+[((lambda j:(lambda t:(-20+t*480,(262+j*22)+70*(t**1.6)*(1-j/16)+8*math.sin(t*5+j))))(j),(RED,ORA,YEL,MIX)[j%4]) for j in range(11)],seed=3,r0=4,r1=7.500,wood=((300,300,40,16,60,13),(60,420,30,18,50,13)))
hill('M900 210Q800 214 720 250Q600 306 520 312Q470 318 500 342Q590 392 740 408Q830 416 900 412Z','#a8804a',[((lambda j:(lambda t:(920-t*440,(222+j*19)+(92-j*5)*(t**1.4)+6*math.sin(t*6+j))))(j),(ORA,YEL,RED,MIX)[j%4]) for j in range(10)],seed=6,r0=3.6,r1=6.500,wood=((780,262,34,12,60,11),(600,350,24,10,40,10)))
E(470,352,60,5,'#fff3d5','opacity=".7"');ripples(420,560,22,'#fbeed2',x0=300,x1=890);mist(560,424,260,.4,'#fff3e0');mist(300,520,240,.32,'#fff3e0')
# right bank: Pinhão with white houses, the church and the station, and the iron bridge
GP('M900 470Q740 470 620 510Q520 546 500 600Q560 640 900 650Z','#b59a58','#9a8040');random.seed(9);town(lambda x:476+max(0,(700-x)*.22),560,900,540,622,27,wall=['#fffdf6','#fbf3e2','#fffdf6','#f3e3c3'],w0=34,w1=52,h0=32,h1=46)
bell(742,556,.52,'#fffdf6');[ft(x,y,s,h) for x,y,s,h in((536,604,.7,'gold'),(650,560,.6,'orange'),(846,540,.7,'red'),(884,622,.75,'gold'))];cyp(600,560,60);cyp(812,560,70)
GP('M0 532Q170 520 300 548Q360 566 340 588Q200 616 0 622Z','#a8984f','#8a7a40');woods(536,26,12,22,10,0,270);house(60,580,74,32,'#fffdf6','#cf5a3a',n=3,rows=1);house(150,588,56,28,'#fbf3e2','#cf5a3a',n=2,rows=1);[ft(x,y,s,h) for x,y,s,h in((24,592,.8,'red'),(236,588,.72,'gold'),(286,584,.6,'orange'))]
def iron(x0,x1,y,h,n):
    L(f'M{x0} {y}H{x1}','#5a4a42',7);L(f'M{x0} {y-h}H{x1}','#8a4a35',5);w=(x1-x0)/n
    for i_ in range(n):x=x0+i_*w;L(f'M{x:.0f} {y}V{y-h}L{x+w:.0f} {y}M{x:.0f} {y}L{x+w:.0f} {y-h}','#a55a3f',3)
    L(f'M{x1} {y}v{-h}','#8a4a35',4);[P(f'M{x-9} {y+34}L{x-7} {y+3}H{x+7}L{x+9} {y+34}Z','#b9a88a') for x in(x0+(x1-x0)*q for q in(.02,.34,.66,.98))]
iron(318,512,574,30,10);person(400,570,34,'#c9452f','#4a3a30');person(452,570,34,'#2f5f7a','#4a3a30',hat='cap')
# boats on the calm water
G(424,470,.5);P('M-130 -24Q-110 24 -60 26H60Q120 20 146 -46Q100 -8 40 -6T-130 -24Z','#6b3a22');P('M-130 -24Q-60 -4 40 -6T146 -46L142 -34Q100 2 40 4T-126 -14Z','#f4b41a');R(-6,-150,7,146,'#8d5a36');P('M-62 -146H60L52 -38H-56Z','#fff6df');P('M-62 -146H-30L-28 -38H-56Z','#000','opacity=".08"');[C(-76+i_*30,-20,15,'#b97a48') for i_ in range(4)];Z();E(424,486,78,5,'#fbeed2','opacity=".6"')
duck(330,650,.9);duck(382,666,.9,-1);ripples(600,680,10,'#e4f0ec',x0=20,x1=560)
# our slope in front: big rows of vines with stone walls, posts and a small almond tree
GP('M0 900V640Q160 660 330 712Q560 770 900 684V900Z','#b0945a','#7f6a38')
def wallrow(f,h,n,cs,seed):
    r=random.Random(seed);kk=len(o);pts=[f(t/30) for t in range(31)];P('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'L'+'L'.join(f'{x:.0f} {y+h*.5:.0f}' for x,y in reversed(pts))+'Z','#c9b88f')
    for q in range(int(n*3)):x,y=f((q+.5)/(n*3));R(x-10,y+3+r.uniform(0,h*.3),r.uniform(12,24),6,r.choice(('#a8946a','#b9a57c','#8f7c56')),'rx="2"')
    for q in range(n):
        x,y=f((q+.5)/n);R(x-2.500,y-h,5,h,'#6d4c38')
        for _ in range(13):C(x+r.uniform(-.62,.62)*900/n,y-h*r.uniform(.4,1.02),h*r.uniform(.11,.2),r.choice(cs))
    KEEP.append((kk,len(o)))
wallrow(lambda t:(-10+t*930,668+86*math.sin(t*2.7)**1.0-t*10),42,17,ORA+YEL,1);wallrow(lambda t:(-10+t*930,744+70*math.sin(t*2.6)-t*14),56,14,RED+ORA,2)
P('M0 838Q300 890 620 860T900 806V900H0Z','#c9b080');litter(0,900,846,896,34,1.7)
person(126,888,160,'#c9452f','#4a3a30','#b9b4ad',SKIN[1],arms=[(HOLD,None),(UPR,None)],hat='flat',neck='#e8b23a',beard='#d8d4cc');glass(168,734,.6,'#7a1f3c');person(214,892,152,'#2f6a8f','#6a4a7a','#b9b4ad',SKIN[0],skirt=True,arms=[(UPR,None),(HOLD,None)],neck='#c9452f',bun=True);glass(252,742,.6,'#7a1f3c')
R(330,846,150,9,'#8d5a36');R(344,855,8,40,'#6b3f26');R(458,855,8,40,'#6b3f26');wine(372,846,.72,'#2b3a2a');bread(428,846,.7);basket(570,894,1.05,'grapes');grapes(690,888,1.15);grapes(746,894,1.05,('#8f9a3a','#a9b04a','#d3d67a'));robin(838,840,1.25,-1)
