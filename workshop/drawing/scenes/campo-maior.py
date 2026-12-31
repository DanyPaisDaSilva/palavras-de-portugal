start('blue',76,900)
GR='floor';SK=2
# a street of white houses under a ceiling of paper flowers
PF=[('#d9362b','#ff7a6a'),('#f4b41a','#ffe08a'),('#e2418a','#ffa5cc'),('#8a5ad0','#c9a8f2'),('#2c7fd0','#9accf5'),('#1b8a4b','#7fd09a'),('#fff','#ffe6ef'),('#f07a1c','#ffc08a')]
def pfl(x,y,r,c=None):
    c=c or pick(PF)
    for i in range(7):a=i*.898+x;C(x+r*.55*math.cos(a),y+r*.55*math.sin(a),r*.5,c[0])
    for i in range(5):a=i*1.257+x;C(x+r*.26*math.cos(a),y+r*.26*math.sin(a),r*.34,c[1])
    C(x,y,r*.18,c[0])
VX,VY=450,440
def wl(s):
    x=lambda t:VX+s*(90+t*420)
    P(f'M{x(0)} 330L{x(1)} 60V900L{x(0)} 520Z','#fffdf6');P(f'M{x(0)} 496L{x(1)} 780V900L{x(0)} 520Z','#f4b41a' if s<0 else '#2c6fd0')
    for i,t in enumerate((.06,.24,.5)):
        w=.12+t*.16;a,b=x(t),x(t+w);h=lambda q,v:VY+(v-VY)*(90+q*420)/90
        for v0,v1,k in((452,514,'d'),(382,424,'w')):
            if k=='d' and i%2==0 or k=='w':
                P(f'M{a:.0f} {h(t,v0):.0f}L{b:.0f} {h(t+w,v0):.0f}V{h(t+w,v1):.0f}L{a:.0f} {h(t,v1):.0f}Z',ST);m=.12*w;a2,b2=x(t+m),x(t+w-m);P(f'M{a2:.0f} {h(t+m,v0+3):.0f}L{b2:.0f} {h(t+w-m,v0+3):.0f}V{h(t+w-m,v1-(0 if k=="d" else 3)):.0f}L{a2:.0f} {h(t+m,v1-(0 if k=="d" else 3)):.0f}Z','#7a3b2c' if k=='d' else '#41608a')
R(0,430,900,470,'#cfc4b0');wl(-1);wl(1)
# end of the street: arch and sky
R(360,300,180,222,'#a9dcf0');cot(372,520,70,90,'#fff');cot(440,520,60,110,'#ffe7b5');cot(498,520,50,84,'#fff')
R(0,520,900,380,'#cfc4b0');P('M360 520H540L880 900H20Z','#d9cfc0');[L(f'M{360+i*20} 520L{20+i*95.5:.0f} 900','#c2b59f',2) for i in range(10)];[L(f'M{360-(y-520)*.895:.0f} {y}H{540+(y-520)*.895:.0f}','#c2b59f',2) for y in(536,560,594,640,700,780)]
# flower arches one behind the other
for t in(0,.1,.24,.44,.72,1.1):
    k=(90+t*420)/90;w=86*k;ty=VY-96*k;by=VY+76*k;n=int(20+t*16);r=6*k**.72
    c1,c2=PF[int(t*20)%8],PF[(int(t*20)+3)%8]
    if t<1:
        for i in range(n):
            a=math.pi+math.pi*i/(n-1);pfl(VX+w*math.cos(a),ty+30*k+w*.6*math.sin(a),r,c1 if i%2 else c2)
        for i in range(int(n*.4)):
            y=ty+30*k+(by-ty-30*k)*i/(n*.4)
            for s in(-1,1):pfl(VX+s*w,y,r*.9,c1 if i%2 else c2)
# the ceiling: rows of flowers and hanging ribbons
for j in range(7):
    y=14+j*36;k=1.5-j*.14;n=int(11+j*2.2);sp=(900-j*46)/n
    for i in range(n):pfl(j*23+sp*(i+.5),y+8*math.sin(i*1.3+j),19*k,PF[(i+j*3)%8])
    for i in range(n):x=j*23+sp*(i+.5)+sp/2;L(f'M{x:.0f} {y+12}q6 10 0 20t0 18',PF[(i*3+j)%8][0],3.4)
# giant flowers and baskets along the walls, people
def big(x,y,s,c):G(x,y,s);L('M0 0V-120','#1b8a4b',9);P('M0 -40Q-40 -60 -50 -30Q-24 -16 0 -30Z','#4a9a4b');P('M0 -60Q40 -80 50 -50Q24 -36 0 -50Z','#4a9a4b');Z();pfl(x,y-140*s,44*s,c)
for x,y,s,c in((70,850,1.3,PF[2]),(150,740,.9,PF[1]),(208,660,.62,PF[4]),(832,850,1.3,PF[0]),(752,740,.9,PF[3]),(694,660,.62,PF[7])):pot(x,y+16*s,1.1*s,('#fff','#ffd23f'));big(x,y-20*s,s,c)
person(330,760,170,'#e2618a','#2c5fb8','#4a3426',SKIN[0],skirt=True,arms=[(UP,None),(HOLDR,None)],hat='straw');person(420,790,176,'#fff','#5a4a40','#2b2b33',SKIN[1],arms=[(HOLD,None),(UPR,None)],vest='#1b8a4b');person(540,770,160,'#f4b41a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],bun=True,apron='#fff');person(610,830,110,'#d9362b','#2c7fd0','#4a3426',SKIN[2],arms=[(UPR,None)]);pfl(646,716,24,PF[1]);pfl(536,676,22,PF[2])
G(460,880,1);R(-60,-30,120,30,'#c98a4a','rx="8"');[pfl(-46+i*18,-36+(i%2)*6,17,PF[i]) for i in range(6)];Z()
