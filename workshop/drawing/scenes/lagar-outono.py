# from the photo: a tight line of people treading the grapes in a granite tank, schist cellar, long lamp on the ceiling
skyf('dusk',203,10);GR='none';SK=0;FALL=False
schist(0,0,900,520,('#7d7167','#665b52','#93877b','#87786a','#a0917f'),17,'#4f463f',5)
[R(0,y,900,9,'#2f2b2b') for y in(64,86)];[R(0,y,900,3,'#5a5454') for y in(64,86)];[R(x,56,12,46,'#4a4442') for x in(70,300,560,820)]
P('M0 0H900V34H0Z','#5a3d2a');[R(x,0,26,58,'#6f4c34') for x in(40,220,420,640,850)]
P('M90 118L470 100L480 130L98 150Z','#cfd6d9');P('M98 126L462 108L466 124L102 142Z','#fffbe8');P('M60 520L98 146L480 130L640 520Z','#fff6d0','opacity=".12"')
# shelf with bottles, small window with the evening over the vineyards
R(600,150,210,140,'#d6c9b0');R(612,162,186,116,'#f7b36a');A('<clipPath id="jan"><rect x="612" y="162" width="186" height="116"/></clipPath><g clip-path="url(#jan)">');R(612,162,186,50,'#8fb0d0');C(742,216,17,'#fff3cf');P('M612 278V232Q660 206 710 236T798 222V278Z','#b5653a');[L(f'M612 {248+i*9}Q680 {228+i*9} 798 {246+i*9}','#e0a83a',3) for i in range(4)];Z();R(702,162,7,116,'#7a4a2c');R(612,216,186,6,'#7a4a2c')
def tranca(x,y):L(f'M{x} {y}v120','#d9c08a',5);[(C(x+a,y+22+i*20,13,'#c98a4a'),C(x+a-3,y+19+i*20,6,'#e0a96a'),L(f'M{x+a} {y+8+i*20}l{-a*.5} -5','#d9c08a',3)) for i in range(5) for a in(-12,12)]
tranca(545,20);[L(f'M{x} 40v18','#5a3a2a',4) or corncob(x,58,1.25,180) for x in(700,740,780)]
def cask(x,y,s):
    G(x,y,s);C(0,-62,62,'#6b3f26');C(0,-62,55,'#a5703f');[L(f'M{a} {-62-math.sqrt(max(0,55*55-a*a)):.0f}V{-62+math.sqrt(max(0,55*55-a*a)):.0f}','#7a4a2c',2.4) for a in range(-44,50,15)];C(0,-62,58,'none','stroke="#4a4a50" stroke-width="7"');R(-8,-24,16,14,'#4a3426');C(0,-62,6,'#6b3f26');Z()
cask(60,392,1.25);cask(206,392,1.1);cask(132,268,1.05)
# the concertina player sits on the wall of the tank
def conc(x,y,s):G(x,y,s);R(-30,-14,13,28,'#7a2f28','rx="2"');R(17,-14,13,28,'#7a2f28','rx="2"');[P(f'M{-17+i*6.8} -12l3.4 3v18l-3.400 3Z','#f3e6cd') or P(f'M{-13.600+i*6.8} -9l3.4 -3v24l-3.400 -3Z','#c9452f') for i in range(5)];Z()
person(852,470,190,'#fffaf0','#3a3440','#4a3426',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='wide',vest='#7a2f28');conc(852,344,1.05)
person(486,430,150,'#c98a2f','#4a3a30','#8a5a2c',SKIN[0],arms=[(HOLD,None),(UPR,None)],neck='#2f6a8f');glass(530,300,.55,'#7a1f3c');person(560,432,158,'#2f5f7a','#4a3a30','#4a3426',SKIN[1],arms=[(UP,None),(HOLDR,None)],hat='flat');glass(516,304,.0001)
# granite tank: far edge, purple must
GR_=('#c9c2b2','#a59d8d','#dfd9cb')
P('M0 432H900V476H0Z',GR_[0]);R(0,432,900,8,GR_[2]);bricks(0,440,900,34,60,GR_[1],.6)
i='mo';A(f'<defs>{grad(i,(0,"#6b2450"),(.5,"#8f3a6a"),(1,"#a8527f"))}</defs>');R(0,474,900,330,f'url(#{i})')
def must(y0,y1,n):
    for y in sorted(rnd(y0,y1) for _ in range(n)):
        x=rnd(-10,910);k=.6+(y-474)/420;q=random.random()
        if q<.55:C(x,y,6.5*k,pick(('#3a1838','#4f2050','#2b1230')));C(x-2*k,y-2*k,1.8*k,'#8f5a90')
        elif q<.8:E(x,y,24*k,5*k,pick(('#c98fb0','#d9a5c0')),'opacity=".55"')
        else:leaf(x,y,.8*k,pick(('#7f8f3a','#a9a03f','#c98a2f')))
must(480,560,90)
# back row looks at us, arms round each other's shoulders
def tread(x,y,h,top,leg,hair,skin,front=True,**k):
    f=person if front else back;n=len(o);A(f'<clipPath id="t{n}"><rect x="{x-h}" y="{y-h*2}" width="{h*2}" height="{h*2}"/></clipPath><g clip-path="url(#t{n})">')
    if front:G(x,y+h*.22,h/150);[R(a,-52,10,50,skin) for a in(-15,5)];Z();person(x,y+h*.22,h,top,'none',hair,skin,**k);G(x,y+h*.22,h/150);P('M-20 -74L-19 -44H-2L0 -54L2 -44H19L20 -74Z',leg);Z()
    else:back(x,y+h*.22,h,top,leg,hair,skin,shorts=True,**k)
    Z();[E(x+a*h/150,y,15*h/150,5*h/150,'#c98fb0','opacity=".8"') for a in(-11,11)]
AR=('M-18 -108Q-40 -112 -60 -104','M18 -108Q40 -112 60 -104')
P1=[(60,'#c9452f','#2f3a5a','#4a3426','cap'),(158,'#fffaf0','#c9452f','#8a5a2c',None),(256,'#2f6a8f','#5a4a40','#2b2320',None),(354,'#e8b23a','#2c5fb8','#b9b4ad','straw'),(452,'#3f7a52','#8a4a2f','#c98a4a',None),(550,'#fffaf0','#2f3a5a','#4a3426','cap'),(648,'#8a4a8f','#4a3a30','#6b3f26',None),(746,'#d9762f','#2f5f7a','#2b2320','straw'),(844,'#2c7fd0','#5a4a40','#4a3426',None)]
for i,(x,c,l,hr,ht) in enumerate(P1):tread(x,560+(i%2)*4,214,c,l,hr,SKIN[i%3],hat=ht,arms=[(AR[0],SKIN[i%3]),(AR[1],SKIN[i%3])],bun=i in(1,6))
must(566,690,110)
# front row from behind
P2=[(20,'#6f7f3a','#4a3a30','#4a3426',None,0),(148,'#d9762f','#2c5fb8','#2b2320',None,0),(276,'#f3efe6','#b5452f','#8a5a2c',None,1),(404,'#2f4f7a','#5a4a40','#b9b4ad',None,0),(532,'#c9452f','#2f8f8f','#4a3426',None,1),(660,'#2b2b33','#b5452f','#2b2320','cap',0),(788,'#5f9a8a','#c9b38f','#c9c4ba',None,0)]
for i,(x,c,l,hr,ht,b) in enumerate(P2):tread(x,742,262,c,l,hr,SKIN[(i+1)%3],False,hat=ht,bun=b,arms=[('M-18 -106Q-42 -110 -68 -100',SKIN[(i+1)%3]),('M18 -106Q42 -110 68 -100',SKIN[(i+1)%3])])
L('M880 560L846 762','#c9a06a',9);R(824,752,44,14,'#a5703f','rx="3" transform="rotate(10 846 759)"')
must(748,800,46)
# near wall of the tank with crates, a jug and glasses
P('M0 792H900V900H0Z',GR_[0]);R(0,792,900,14,GR_[2]);R(0,806,900,5,GR_[1]);bricks(0,814,900,84,110,GR_[1],.6);[R(x,806,4,94,GR_[1]) for x in(210,470,700)]
crate(90,898,1.25);crate(196,898,1.15,'white');wine(300,896,.8,'#2b3a2a');glass(352,896,.95,'#7a1f3c');bread(440,896,.95);basket(556,896,1.1,'chestnuts');glass(626,896,.95,'#7a1f3c');E(722,894,44,8,'#000','opacity=".25"');P('M674 826H770L756 894H688Z','#2b2b30');P('M674 826H700L706 894H688Z','#17171b');E(722,826,48,9,'#3f3f46');E(722,827,40,6,'#6b2450');L('M676 826Q722 772 768 826','#8d939b',4);grapes(822,890,1.05);grapes(868,896,.95,('#8f9a3a','#a9b04a','#d3d67a'))
