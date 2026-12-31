start('gold',175,330)
GR='lake';SK=2
sun(450,190,50,'#fff8d8','#ffe9a0');pc(140,80,.8,'#fff5e6','#f7cfa8');pc(740,80,.8,'#fff5e6','#f7cfa8');pc(420,60,.5,'#fff5e6','#f7cfa8');birds((240,150,1.1),(280,174,.9),(640,180,1.1),(680,200,.9))
P('M0 420V220Q120 180 240 230T470 280T700 220T900 230V420Z','#b5a58a');P('M250 420Q360 300 480 300T760 420Z','#a5a070');R(0,400,900,500,'#8fa550');GP('M400 460Q440 520 420 600Q440 700 640 800L900 860V900H0V880Q120 700 240 600Q330 520 400 460Z','#9fd0dc','#3f86a8');P('M560 460Q520 520 540 600Q640 640 900 650V560Z','#a5a54e')
# river making a wide bend between the hills
sea(640,900,'#8fc6d6','#3f86a8',20);GP('M330 360Q470 340 560 372Q640 410 560 470Q440 540 460 620Q490 730 700 800L900 850V900H100Q140 760 240 640Q340 520 400 460Q430 410 330 384Z','#9fd0dc','#3f86a8')
ripples(480,880,30,x0=300,x1=760);[E(x,y,w,4,'#fff3c9','opacity=".6"') for x,y,w in((470,400,40),(480,430,34),(430,500,30),(380,570,34),(360,640,40),(380,720,46))]
# terraces with vines following the shape of the hill
def hill(d,top,cx,cy,rx,ry,n,cs):
    i=f'h{len(o)}';P(d,cs[0]);A(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">')
    for k in range(n):
        t=(k+1)/n;a,b=rx*t,ry*t;L(f'M{cx-a:.0f} {cy}A{a:.0f} {b:.0f} 0 0 1 {cx+a:.0f} {cy}',cs[1],5+t*4)
        m=int(10+t*46)
        for j in range(m):
            q=math.pi*(1+(j+.5)/m);C(cx+a*math.cos(q),cy+b*math.sin(q)-6-t*4,4+t*6.5,pick(cs[2]))
    Z()
G1=['#6f9a3f','#8fb54a','#5a8a3a','#c9b04a'];G2=['#8fa544','#b5b04a','#6f8f3f','#d9a04a'];G3=['#5f9040','#7fa848','#a5b54a','#4f8038']
hill('M900 330V640Q760 620 640 560T560 470Q620 420 720 360T900 330Z',0,960,700,440,390,13,('#cdb072','#a5854e',G2))
hill('M0 300Q140 300 260 380T380 470Q330 540 240 620T90 800L0 880Z',0,-80,860,500,580,17,('#c9b070','#a08050',G1))
hill('M900 640V852Q740 800 620 740T500 600Q640 640 760 640T900 640Z',0,860,980,430,390,12,('#bfa564','#98794a',G3))
# white farm houses, chapel-less, train along the river with a bridge, station with tiles
def quinta(x,y,s):G(x,y,s);R(-60,-40,120,40,'#fffdf6');P('M-68 -38L-46 -64H46L68 -38Z','#d5623f');[win(-48+i*26,-30,12,18) for i in range(4)];R(60,-30,40,30,'#fffdf6');P('M56 -28L70 -46H94L106 -28Z','#d5623f');Z();cyp(x-76*s,y,76*s);cyp(x+118*s,y,66*s);A(f'<text x="{x}" y="{y+16*s}" font-family="Georgia,serif" font-weight="700" font-size="{15*s}" fill="#8a1f2c" text-anchor="middle"></text>')
quinta(150,430,1);quinta(780,470,.95);quinta(730,700,1)
L('M0 700Q90 660 190 600T330 480','#7a6a55',7);L('M0 700Q90 660 190 600T330 480','#c9b896',3,'stroke-dasharray="3 8"')
G(120,644,1,1,-31);R(-86,-34,60,30,'#d9281c','rx="4"');R(-20,-34,60,30,'#f4b41a','rx="4"');R(46,-34,52,30,'#d9281c','rx="4"');[R(-80+i*19,-29,12,12,'#d5eef8') for i in range(9)];[C(-74+i*28,-2,6,'#2b2b33') for i in range(6)];Z()
# cruise boat and small rabelo, kayak, people drinking on a terrace in front
G(420,690,1.05,1,8);P('M-110 -10H120L96 22H-92Z','#fff');P('M-104 4H108L96 22H-92Z','#2c5fb8');R(-80,-34,150,26,'#fff');[R(-74+i*21,-30,14,14,'#41608a') for i in range(7)];R(-60,-50,110,16,'#fff');[R(-54+i*21,-47,14,9,'#41608a') for i in range(5)];L('M-70 -58H60','#d9281c',4);E(0,26,120,6,'#e4f7fb');Z()
G(330,800,.85);P('M-130 -24Q-110 24 -60 26H60Q120 20 146 -46Q100 -8 40 -6T-130 -24Z','#6b3a22');P('M-130 -24Q-60 -4 40 -6T146 -46L142 -34Q100 2 40 4T-126 -14Z','#f4b41a');R(-6,-150,7,146,'#8d5a36');P('M-62 -146H60L52 -38H-56Z','#fff6df');P('M-62 -146H-30L-28 -38H-56Z','#000','opacity=".08"');[ (C(-76+i*30,-20,15,'#b97a48'),C(-76+i*30,-20,15,'none','stroke="#5a3420" stroke-width="3"')) for i in range(4)];Z()
P('M0 900V850Q100 820 210 860T300 900Z','#b9a07a');R(0,860,260,40,'#c9b08a');[R(x,820,7,44,'#8d5a36') for x in range(10,260,48)];L('M0 822H256','#8d5a36',7);person(70,880,150,'#d9362b','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(UPR,None)],hat='straw');glass(110,752,.5,'#8a1f3c');person(160,882,146,'#2c7fd0','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(UPR,None),(HOLD,None)],hat='straw');glass(198,756,.5,'#8a1f3c')
grapes(860,880,1.3);grapes(790,890,1.2,('#8fb03a','#a9c64a','#d3e47a'));duck(560,850,1);duck(620,870,1,-1);fish(480,870,.7)
