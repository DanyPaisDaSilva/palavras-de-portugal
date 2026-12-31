start('blue',81,520)
GR='floor'
sun(140,100,42);skyfill(0,150,skip=(0,),seed=2);birds((300,190,1.2),(336,214,1),(860,200,1));pc(560,196,.5)
# the cathedral of Evora behind: two different granite towers and the scaly lantern with its little turrets
W=('#d6bd92','#ab8f62','#ecd8b2')
def cone(x,y,w,h,t=0):
    P(f'M{x-w} {y}L{x} {y-h}L{x+w} {y}Z',W[1] if t==0 else '#8fa5b5');P(f'M{x-w*.1} {y}L{x} {y-h}L{x+w} {y}Z',W[0] if t==0 else '#b5c6d2');[L(f'M{x-w*(1-i/6):.0f} {y-h*i/6:.0f}q{w*(1-i/6):.0f} 6 {2*w*(1-i/6):.0f} 0',W[1],1.6) for i in range(1,5)]
# as in the photos: the scaly lantern of the cathedral over a long white house, and the white church of the Loios with its yellow edges
R(724,262,96,120,W[0]);R(724,262,26,120,W[1]);bricks(752,270,64,90,14,W[1]);R(718,256,108,9,W[2])
for x in(738,770,802):round_arch(x-9,276,18,44,'#4a3a34')
cone(772,258,40,112);[(cone(x,260,13,54),R(x-13,258,26,30,W[0]),R(x-13,258,8,30,W[1]),R(x-4,264,8,14,'#4a3a34')) for x in(724,750,794,820)];C(772,146,5,W[2])
house(600,440,330,96,'#fffdf6','#d0613c',n=8,rows=1,band='#e8b53a')
YE=('#e8b53a','#c9942a','#f6d47a')
R(0,236,172,204,'#fffdf6');R(0,236,20,204,'#e6ddcb');R(0,232,180,12,YE[0]);[R(x,240,12,200,YE[0]) for x in(0,160)]
P('M10 234Q12 204 36 196Q40 166 66 162Q72 130 86 118Q100 130 106 162Q132 166 136 196Q160 204 162 234Z',YE[0]);P('M24 232Q26 210 46 206Q50 176 74 172Q78 146 86 136Q94 146 98 172Q122 176 126 206Q146 210 148 232Z','#fffdf6');C(86,196,14,YE[0]);C(86,196,9,'#41608a');cross(86,120,1,YE[1])
[(P(f'M{x-7} 232L{x} 188L{x+7} 232Z',YE[0]),C(x,186,6,YE[2])) for x in(8,166)]
round_arch(56,332,60,108,YE[0]);round_arch(63,341,46,99,'#6b4630');R(84,341,4,99,'#4a2f22');[(R(x-12,276,24,38,YE[0]),R(x-8,280,16,30,'#41608a')) for x in(40,86,132)]
house(172,440,150,92,'#fffdf6','#d0613c',n=3,rows=1,band='#e8b53a');[rt(x,446,.62) for x in(352,404,470,546)]
R(0,430,900,30,'#d9cfba')
tilefloor(456,'#ead9b4','#cbb07a','#b59a66')
# podium of granite blocks
G0=('#b9b0a2','#8f8678','#d2cabc')
R(110,560,680,130,G0[0]);R(110,560,30,130,G0[1]);[R(112+i*68+(j%2)*34,564+j*32,64,29,pick(['#c2b9aa','#b0a798','#c9c1b2','#a89f90']),'rx="3"') for j in range(4) for i in range(10) if 112+i*68+(j%2)*34<750];R(100,548,700,16,G0[2]);R(96,686,708,14,G0[1])
MB=('#efe8d8','#c9bfa8','#fffaf0')
def col(x,y,h,cap=True):
    R(x-19,y-10,38,10,MB[0]);R(x-16,y-18,32,9,MB[2]);R(x-13,y-h,26,h-18,G0[0]);R(x-13,y-h,8,h-18,G0[1]);[L(f'M{x-6+i*6} {y-h+4}V{y-20}','#a0978a',1.8) for i in range(3)]
    if cap:P(f'M{x-13} {y-h}Q{x-15} {y-h-18} {x-23} {y-h-32}H{x+23}Q{x+15} {y-h-18} {x+13} {y-h}Z',MB[0]);[P(f'M{x-14+i*7} {y-h}q-4 -14 0 -22q6 8 4 22Z',MB[1]) for i in range(4)];[C(x+s*19,y-h-28,5,MB[1]) for s in(-1,1)];R(x-25,y-h-38,50,8,MB[2])
for x in(188,300,412,524,636):col(x,548,196)
col(738,548,96,False)
R(156,300,520,18,G0[2]);R(156,300,520,6,'#e2dbce');R(156,318,520,8,G0[1]);[L(f'M{x} 300V318',G0[1],2) for x in range(230,676,74)];tufts(170,660,296,301,9,('#7f9a45',));stand(420,300,.9,1);pigeon(560,296,.8)
for x,y in((746,452),(728,446)):pass
# visitors, guide, flower beds
person(170,840,170,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');person(250,850,160,'#e2618a','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(HOLDR,None)],hat='straw');person(320,846,112,'#f4b41a','#1b8a4b','#4a3426',SKIN[2],arms=[(UP,None)])
G(620,860,1);E(0,0,150,34,'#5a9a3a');daisies(-130,130,-22,14,40,('#d9362b','#ff8a7a','#fff','#f4b41a'),7);Z();olive(780,800,1.3)
person(470,820,150,'#fff','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(HIP,None),(UPR,None)]);cat(420,890,.8);pigeon(520,884,1.1);lamp(60,740,1.25)
