start('grey',206,10)
GR='floor';IN=1
# granite wall of the village with wooden masks hanging on it
R(0,0,900,520,'#a59b8c');random.seed(1);[R(-20+x*88+(y%2)*44+rnd(-3,3),y*52+2,84,48,pick(['#b5aa9a','#9c9182','#c2b7a6','#8f8576','#aca190']),'rx="6"') for y in range(10) for x in range(12)]
WD=[('#c98f55','#96622f','#e5b57a'),('#b5763c','#824e22','#d99c60'),('#d9a56a','#a87540','#f0c890'),('#a5673a','#744320','#c98a55')]
def mask(x,y,s,k=0,t=0,r=0):
    c,d,l=WD[k%4];G(x,y,s,1,r)
    if t==0:   # devil with two long horns
        P('M-34 -56Q-58 -110 -40 -156Q-28 -110 -14 -72Z',d);P('M34 -56Q58 -110 40 -156Q28 -110 14 -72Z',l)
    elif t==1: # goat horns curling outwards
        P('M-30 -56Q-70 -90 -92 -60Q-84 -112 -44 -104Q-20 -96 -12 -70Z',d);P('M30 -56Q70 -90 92 -60Q84 -112 44 -104Q20 -96 12 -70Z',l)
    elif t==2: # crown of points
        P('M-42 -54L-48 -112L-26 -84L0 -124L26 -84L48 -112L42 -54Z',l);P('M-42 -54L-48 -112L-26 -84L-20 -92V-54Z',d)
    elif t==3: # tall hat
        R(-32,-122,64,66,d);R(-48,-66,96,12,l)
    elif t==4: # three horns
        for a in(-30,0,30):P(f'M{a-12} -58Q{a*1.5-6} -100 {a*1.5} -142Q{a*1.5+8} -100 {a+12} -58Z',l if a>0 else d)
    P('M-46 -56Q-52 10 -26 48Q0 78 26 48Q52 10 46 -56Q0 -78 -46 -56Z',c);P('M-46 -56Q-52 10 -26 48Q-14 62 0 64Q-20 10 -14 -66Q-32 -64 -46 -56Z',d,'opacity=".6"')
    P('M-40 -40Q-22 -52 -6 -34L-8 -26Q-24 -38 -40 -30Z',d);P('M40 -40Q22 -52 6 -34L8 -26Q24 -38 40 -30Z',d)
    for a in(-20,20):P(f'M{a-13} -18Q{a} -32 {a+13} -18Q{a} -8 {a-13} -18Z','#2b1a10')
    P('M-7 -28L-14 14Q0 26 14 14L7 -28Z',l);P('M-7 -28L-14 14Q-6 20 0 21V-28Z',c)
    if t in(0,2,4):P('M-26 32Q0 50 26 32Q20 54 0 54Q-20 54 -26 32Z','#2b1a10');[P(f'M{-18+i*9} {38+abs(i-2)*-1}h7l-3 8Z','#fff6df') for i in range(5)]
    else:P('M-22 36Q0 28 22 36Q0 50 -22 36Z','#2b1a10');P('M-30 26Q-14 16 0 24Q14 16 30 26Q14 34 0 30Q-14 34 -30 26Z',d)
    L('M-34 4Q-28 16 -32 26M34 4Q28 16 32 26',d,3);Z()
for i,(x,y,s,k,t) in enumerate(((80,130,.72,0,0),(230,120,.72,1,2),(380,130,.72,2,1),(520,120,.72,3,3),(670,130,.72,0,4),(820,120,.72,2,0),(90,330,.74,3,3),(250,340,.74,2,4),(650,340,.74,1,1),(810,330,.74,0,2))):L(f'M{x} {y-92}v14','#4a4038',4);mask(x,y,s,k,t)
ground(516,'#b5ab9c','#857b6c');[L(f'M0 {y}H900','#9c9182',3) for y in(536,566,612,680,776)]
# carnival figures dressed in straw and wool pompoms
def fig(x,y,s,k,t,suit):
    G(x,y,s);E(0,2,66,10,'#000','opacity=".22"');[R(a,-40,20,40,'#5a4a3a') for a in(-26,6)]
    if suit=='straw':
        for j in range(4):
            w=40+j*12;yy=-190+j*42;P(f'M{-w*.7} {yy}H{w*.7}L{w} {yy+58}H{-w}Z',('#e0bb68','#cfa650')[j%2]);[L(f'M{-w*.66+i*w*1.32/11:.0f} {yy+2}L{-w*.95+i*w*1.9/11:.0f} {yy+58+rnd(-3,8):.0f}',pick(['#b08a3a','#f0d48a','#c99c48']),3) for i in range(12)]
        L('M-30 -178L-78 -110M30 -178L78 -110','#d9b45f',22);[L(f'M{q*(30+i*10)} {-176+i*14}l{q*3} 20',pick(['#b08a3a','#f0d48a']),4) for q in(-1,1) for i in range(5)]
    else:
        P('M-44 -196H44L60 -34H-60Z','#2c4f8a');L('M-36 -180L-80 -112M36 -180L80 -112','#2c4f8a',22);[C(a+rnd(-4,4),b+rnd(-4,4),11,pick(['#d9281c','#f4c52c','#1b8a4b','#e2418a','#2c9ad0','#fff','#f07a1c'])) for b in range(-184,-34,20) for a in range(-46,54,19)];[C(q*(40+i*9),-174+i*15,11,pick(['#d9281c','#f4c52c','#1b8a4b','#e2418a'])) for q in(-1,1) for i in range(5)]
    C(-80,-106,9,SKIN[1]);C(80,-106,9,SKIN[1]);Z();mask(x,y-236*s,.94*s,k,t)
fig(170,790,1.12,0,1,'straw');fig(730,790,1.12,2,0,'straw');fig(450,740,1.05,1,4,'wool');L('M260 676V880','#7a4a2c',8);L('M822 676L842 880','#7a4a2c',8)
# the craftsman carving alder wood at his bench, chips on the floor, children with small masks
R(320,832,270,16,'#a5673a');R(320,832,270,6,'#c98a55');[R(x,846,14,60,'#7a4a2c') for x in(334,562)];bust(452,836,170,'#1b6a45',hat='cap',skin=SKIN[1],hair='#b9b4ad',beard='#d8d4cc',arms=[(HOLD,None),(HOLDR,None)]);mask(396,806,.42,2,0);mask(520,806,.4,0,2);R(424,820,58,10,'#e5b57a');L('M470 806L496 826','#5a3420',6);[P(f'M{x} {y}q8 -10 16 0q-8 -2 -16 0Z','#e5b57a') for x,y in[(rnd(300,610),rnd(860,896)) for _ in range(26)]]
person(80,890,150,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None),(HIP,None)]);person(270,892,110,'#f4b41a','#2c7fd0','#4a3426',SKIN[0],arms=[(HOLD,None),(HOLDR,None)]);person(640,892,116,'#8a5ad0','#d9362b','#8a5a2c',SKIN[0],skirt=True,arms=[(UP,None)]);person(850,892,150,'#2c7fd0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],scarf='#2b2b33');cat(180,892,.8)
