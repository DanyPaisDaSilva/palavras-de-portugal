start('day',53,460)
GR='floor'
sun(450,90,38);skyfill(0,150,skip=(2,3),seed=1)
house(-30,480,190,360,'#fff',n=3,rows=4,door=2,band='#f4b41a',sh='#2f7a52');house(160,470,130,290,'#ffe7b5',n=2,rows=3,door=1,sh='#2c5fb8');house(740,480,190,350,'#fff6e2',n=3,rows=4,door=2,band='#2c6fd0');house(610,470,130,280,'#f9d0b4',n=2,rows=3,door=2,sh='#2f7a52')
W=('#e0bd84','#b58f56','#f2d9a8')
# church of Sao Joao Baptista: eight-sided stone tower with a tall spire, white front with a stepped top (from photos)
mas(318,470,92,150,W,.3);R(312,318,104,8,W[2]);P('M324 318L334 296V206H394L404 296V318Z',W[0]);P('M324 318L334 296V206H350V318Z',W[1]);P('M388 318V206H394L404 296V318Z',W[2]);bricks(350,226,38,90,8,W[1]);R(326,262,76,6,W[2]);[round_arch(x,272,14,34,'#4a3a34') for x in(340,358,376)];C(364,240,13,'#fff');L('M364 240v-8M364 240l5 3','#2b2b33',2.4);R(326,200,76,8,W[2])
P('M332 202L364 74L396 202Z','#8a6a4a');P('M332 202L364 74L354 202Z','#6b4f36');P('M376 202L364 74L396 202Z','#a5825c');[L(f'M{364-a} {202-(32-a)*4}H{364+a}','#5a4230',2) for a in(8,15,22,28)];L('M364 76v-22M357 62h14','#5a4a40',3)
P('M410 470V262L452 244V222H470V204H532V222H550V244L592 262V470Z','#fffaf0');P('M410 470V262L424 256V470Z','#ddd3c0');L('M410 262L452 244V222H470V204H532V222H550V244L592 262',W[0],7);[(R(x-3,y-14,6,12,W[2]),P(f'M{x-6} {y-13}L{x} {y-26}L{x+6} {y-13}Z',W[2])) for x,y in((452,232),(470,214),(486,202),(501,202),(516,202),(532,214),(550,232),(410,262),(592,262))]
C(501,252,24,W[0]);C(501,252,18,'#41608a');[L(f'M501 252l{17*math.cos(a):.0f} {17*math.sin(a):.0f}',W[2],2.6) for a in[i*.785 for i in range(8)]]
P('M462 470V380Q470 330 501 316Q532 330 540 380V470Z',W[0]);[P(f'M{470+i*6} 470V{388+i*3}Q{476+i*6} {346+i*6} 501 {334+i*6}Q{526-i*6} {346+i*6} {532-i*6} {388+i*3}V470Z',c) for i,c in enumerate((W[1],W[2],W[1]))];P('M486 470V404Q490 372 501 366Q512 372 516 404V470Z','#b5281c');R(500,372,2,98,'#7a1810');[(R(x-4,318,8,152,W[2]),P(f'M{x-7} 320L{x} 296L{x+7} 320Z',W[2])) for x in(462,540)];P('M494 318L501 286L508 318Z',W[2])
for x,y,c in((20,230,'#d9362b'),(100,300,'#f4b41a'),(196,260,'#8a5ad0'),(770,240,'#d9362b'),(850,310,'#1b8a4b'),(660,270,'#2c7fd0')):P(f'M{x-26} {y}H{x+44}V{y+56}Q{x+9} {y+72} {x-26} {y+56}Z',c);P(f'M{x-26} {y+10}H{x+44}v8H{x-26}Z','#fff');C(x+9,y+38,9,'#fff')
bunting(150,170,740,170,44,22);
checker(476);R(0,470,900,10,'#efe7d6')
for i in range(34):person(12+i*27,540+(i%2)*8,82,pick(['#d9362b','#2c7fd0','#f4b41a','#1b8a4b','#8a5ad0','#fff','#e2618a']),'#2d3340',pick(['#4a3426','#2b2b33','#c98a4a','#b9b4ad']),SKIN[i%3],arms=[(UP,None)] if i%4==0 else None,hat=pick([None,None,'straw','cap']))
R(0,556,900,8,'#b89c6e')
# girls carrying trays of bread and flowers as tall as themselves
def tab(x,y,h,rib,fl):
    person(x,y,h,'#fff','#fff','#4a3426',pick(SKIN[:2]),skirt=True,long=True,arms=[('M-18 -110Q-38 -124 -22 -158',None),(HIPR,None)]);G(x,y,h/150);P('M-20 -112L16 -66L24 -76L-10 -120Z',rib);R(-22,-78,44,9,rib);P('M14 -72q18 24 8 58l-12 -4q6 -24 -4 -50Z',rib)
    R(-24,-172,48,18,'#c98a4a','rx="4"');[L(f'M{-22+i*8} -172v18','#8d5a36',1.8) for i in range(6)]
    for i in(-16,-5,6,17):L(f'M{i} -172V-300','#a5703f',2)
    for j in range(6):
        for i in range(3):E(-14+i*14,-182-j*20,9.5,7,'#e0a050');E(-16+i*14,-185-j*20,4,2.4,'#f7d49a')
        for s in(-1,1):C(s*26,-180-j*20,7,fl[j%len(fl)]);C(s*26,-180-j*20,2.6,'#ffd23f');C(s*24,-190-j*20,5,'#4a9a4b')
    [C(-20+i*10,-302,7,fl[i%len(fl)]) for i in range(5)];P('M-16 -308Q0 -342 16 -308Z','#f4d03a');cross(0,-326,.7,'#c98a1c');Z()
FL=[('#d9362b','#ff6a5a'),('#f4b41a','#fff'),('#e2618a','#fff'),('#8a5ad0','#c3a5ee')]
for x,y,h,r,f in((250,690,150,'#1b8a4b',FL[1]),(650,690,150,'#8a5ad0',FL[3])):tab(x,y,h,r,f)
for x,y,h,r,f in((110,850,200,'#d9362b',FL[0]),(450,870,214,'#2c7fd0',FL[2]),(780,850,200,'#f4b41a',FL[0])):tab(x,y,h,r,f)
# boys who help
for x,y in((230,870),(590,880)):person(x,y,190,'#fff','#1b1b24','#2b2b33',SKIN[1],arms=[(HIP,None),(HIPR,None)]);G(x,y,190/150);R(-21,-80,42,9,'#d9362b');P('M-3 -118h6l3 24l-6 8l-6 -8Z','#d9362b');P('M-22 -148Q0 -166 22 -148L20 -140H-20Z','#1b1b24');Z()
for x,y in((330,800),(690,830),(360,880),(30,880),(870,880)):[P(f'M{x+rnd(-30,30):.0f} {y+rnd(-12,12):.0f}q6 -10 12 0q-6 8 -12 0Z',pick(['#d9362b','#f4b41a','#e2618a','#fff'])) for _ in range(9)]
