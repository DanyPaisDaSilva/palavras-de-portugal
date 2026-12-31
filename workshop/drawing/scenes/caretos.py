start('grey',183,430)
GR='floor';SK=2
pc(130,70,.8,'#fff','#c9d9e2');pc(400,110,.6,'#fff','#c9d9e2');pc(620,60,.7,'#fff','#c9d9e2');pc(820,120,.6,'#fff','#c9d9e2');birds((260,130,1),(300,154,.9),(720,170,1))
ridge(330,20,'#8fa59a',3);ridge(370,12,'#7f9f6a',5)
# stone village: schist houses with wooden verandas
S=('#a5968a','#7a6c60','#c5b8aa')
def sh(x,y,w,h,rf='#a5502f',ver=True):
    R(x,y-h,w,h,S[0]);bricks(x+3,y-h+4,w-6,h-6,int(w*h/330),S[1]);P(f'M{x-10} {y-h+4}L{x+w*.16} {y-h-34}H{x+w*.84}L{x+w+10} {y-h+4}Z',rf);[L(f'M{x-6+i*16} {y-h+3}L{x+w*.18+i*16*.72:.0f} {y-h-32}','#000',2,'opacity=".18"') for i in range(int(w/16))]
    if ver:R(x+w*.1,y-h+22,w*.8,46,'#5a3a28');[R(x+w*.1+4+i*11,y-h+44,5,24,'#a5733a') for i in range(int(w*.8/11))];R(x+w*.08,y-h+66,w*.84,7,'#7a4a2c');R(x+w*.08,y-h+42,w*.84,5,'#7a4a2c')
    round_arch(x+w*.36,y-52,w*.26,52,'#4a2f22')
sh(-20,480,170,170);sh(150,460,130,130,'#8f4a30');sh(620,460,130,130,'#a5502f');sh(750,480,180,176,'#8f4a30');[cot(x,440,40,34,'#d5cabd') for x in(300,350,520,570)];bunting(130,300,460,280,34,14);bunting(460,280,770,300,34,14)
ground(476,'#b5aca0','#8a8175');[L(f'M0 {y}H900','#a59c90',3) for y in(496,524,562,612,676,760,850)]
# caretos: suits of fringes in red, yellow and green, red tin masks with long noses, belts with cow bells, sticks
FR=['#d9281c','#f4c52c','#1b8a4b','#d9281c','#f4c52c','#2b2b33']
def fri(x0,x1,y,h,c,s=1):
    n=max(3,int((x1-x0)/6));w=(x1-x0)/n;[P(f'M{x0+i*w:.1f} {y}h{w+.4:.1f}l{-w*.2:.1f} {h+(i%3)*2}h{-w*.6:.1f}Z',c) for i in range(n)]
def careto(x,y,s,f=1,r=0,up=1,k=0):
    G(x,y,s,f,r);E(0,2,58,9,'#000','opacity=".2"') if r==0 else None
    for a in(-24,6):
        [fri(a,a+20,-78+i*12,15,FR[(i+k)%6]) for i in range(6)];E(a+10,-3,15,6,'#4a3426')
    [fri(-34,34,-150+i*11.5,16,FR[(i+k+2)%6]) for i in range(7)]
    L('M-28 -140L-62 -%d'%(190 if up else 96),'#d9281c',20);[L(f'M{-30-i*7} {-142-i*(10.5 if up else -9)}l{-10} {-3 if up else 10}',FR[(i+1)%6],9) for i in range(5)];L('M28 -140L60 -108','#1b8a4b',20);[L(f'M{31+i*7} {-137+i*7}l10 9',FR[(i+k)%6],9) for i in range(5)]
    C(-64,-194 if up else -92,8,'#c9281c');C(62,-104,8,'#c9281c');L('M62 -190L64 0','#8d5a36',7)
    L('M-30 -140L30 -86M30 -140L-30 -86','#7a4a2c',7);R(-36,-84,72,9,'#5a3420')
    for i in range(5):P(f'M{-32+i*14} -76h12l3 18h-18Z','#d9a43a');C(-26+i*14,-56,3,'#7a5a1c')
    [L(f'M{26*math.cos(a):.0f} {-172+26*math.sin(a):.0f}L{44*math.cos(a+.1):.0f} {-172+44*math.sin(a+.1):.0f}',FR[i%5],9) for i,a in enumerate([math.pi*.86+j*.245 for j in range(19)])];C(0,-172,28,'#1b8a4b')
    P('M-20 -190Q0 -200 20 -190L16 -158Q8 -144 0 -142Q-8 -144 -16 -158Z','#d9281c');P('M-20 -190Q0 -200 0 -198V-142Q-8 -144 -16 -158Z','#b51c12');P('M-4 -184H4L8 -160H-8Z','#ff5a4a');P('M8 -160H-8L0 -156Z','#8a1410');[P(f'M{a-5} -180h10l-2 6h-6Z','#1b1b1b') for a in(-11,11)];R(-7,-152,14,4,'#1b1b1b');L('M-16 -188L-6 -186M16 -188L6 -186','#8a1410',3)
    [fri(-24,24,-206+i*6,12,FR[(i+3)%6]) for i in range(2)];Z()
careto(130,700,1.15,1,0,1,0);careto(770,700,1.15,-1,0,1,2);careto(330,650,.95,1,0,0,3);careto(580,650,.95,-1,0,1,1)
careto(450,800,1.35,1,0,1,4)
careto(200,880,1.1,-1,0,0,2);careto(700,884,1.1,1,0,0,5)
# children running, bagpiper, scarecrow; confetti-free
person(330,880,120,'#2c7fd0','#5a4a40','#4a3426',SKIN[1],arms=[(UP,None),(UPR,None)]);person(590,884,116,'#e2618a','#8a5ad0','#8a5a2c',SKIN[0],skirt=True,arms=[(UP,None),(UPR,None)]);person(850,880,150,'#1b6a45','#2b2b33','#b9b4ad',SKIN[1],arms=[(HOLD,None),(HOLDR,None)],hat='wide');G(850,820,.9);P('M-28 -6Q-34 -34 0 -34Q30 -32 26 -8Q6 10 -28 -6Z','#8a1f2c');L('M-14 -32L-44 -84M20 -14L36 40M4 -34L6 -62','#5a3420',7);Z();person(50,884,150,'#f4b41a','#5a4a40','#b9b4ad',SKIN[0],skirt=True,arms=[(UP,None)],scarf='#2b2b33');cat(440,886,.7)
