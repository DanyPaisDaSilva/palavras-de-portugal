# from the photo: Talasnal across the valley: compact cluster of brown-ochre schist houses with dark roofs low on a steep slope, a few pale walls, small green meadow at its left,
# dense forest all round, ridge climbing to the right, bare brown clearing at the right, heavy grey sky. Autumn: chestnut trees gold and rust, smoke, mist; talasnicos (honey and chestnut cakes) on the wall
skyf('rainy',308,420);GR='grass';SK=1;GREEN=.1
A('<g opacity=".62">');[L(f'M-60 {470}A330 330 0 0 1 600 470',c,11,f'transform="translate(0 {i*11})"') for i,c in enumerate(('#e2503a','#f0923a','#f4d23f','#6fb35a','#4f9ad0','#7a68b8'))];Z()
for x,y,s,a,b in((90,60,.8,'#dfe4e4','#9fb0ba'),(330,44,.86,'#c9d2d6','#8fa3b0'),(560,70,.8,'#dfe4e4','#9fb0ba'),(770,40,.66,'#c9d2d6','#8fa3b0'),(446,150,.44,'#efeade','#aab7bd')):pc(x,y,s,a,b)
birds((226,130,1.1),(262,150,.9));vee(660,150,.0001) if 0 else None
RG=((0,350),(110,322),(220,290),(330,262),(440,232),(540,196),(650,172),(760,146),(900,118))
top=lambda x:next(b+(d-b)*(x-a)/(c-a) for (a,b),(c,d) in zip(RG,RG[1:]) if a<=x<=c)
r=random.Random(6);ky=len(o)
P('M0 350L'+'L'.join(f'{a} {b}' for a,b in RG)+'V760H0Z','#3f5a40')
GRN=(('#2a4f3c','#3a6a4c','#5c8f62'),('#33583f','#477650','#6f9c62'),('#24483a','#336048','#4f8060'));AUT=(('#a5622a','#cf8f3a','#f0c062'),('#8f4a2a','#c4602f','#e88a4a'),('#b5862f','#dcae3f','#f5d468'),('#8f7f35','#b5a548','#d9cf6e'),('#7a4a2a','#a5693a','#cf9558'))
def fir(x,y,s,c):P(f'M{x-13*s:.0f} {y}Q{x-5*s:.0f} {y-14*s:.0f} {x-8*s:.0f} {y-20*s:.0f}Q{x-3*s:.0f} {y-30*s:.0f} {x:.0f} {y-46*s:.0f}Q{x+3*s:.0f} {y-30*s:.0f} {x+8*s:.0f} {y-20*s:.0f}Q{x+5*s:.0f} {y-14*s:.0f} {x+13*s:.0f} {y}Z',c[0]);P(f'M{x:.0f} {y-46*s:.0f}Q{x+3*s:.0f} {y-30*s:.0f} {x+8*s:.0f} {y-20*s:.0f}Q{x+5*s:.0f} {y-14*s:.0f} {x+13*s:.0f} {y}H{x+2*s:.0f}Q{x+4*s:.0f} {y-20*s:.0f} {x:.0f} {y-46*s:.0f}Z',c[2])
# forest: pines on the upper slope, more and more chestnuts and oaks towards the village
TR=[]
for _ in range(620):
    x=r.uniform(-10,910);t0=top(min(900,max(0,x)));y=r.uniform(t0+8,690);d=(y-t0)/300
    if 640<x<846 and 318+(846-x)*.12<y<424:continue
    TR.append((y,x,d))
TR+=[(top(x)+r.uniform(6,14),x,0) for x in range(4,900,13)]
P('M640 344Q700 306 800 304Q850 320 846 376Q800 420 720 414Q650 396 640 344Z','#8a5a42')
for y,x,d in sorted(TR):
    if r.random()<.16+d*.62:bush(x,y,r.uniform(12,19)+d*4,*r.choice(AUT))
    elif r.random()<.3+d*.5:bush(x,y,r.uniform(11,17)+d*4,*r.choice(GRN))
    else:fir(x,y+16,r.uniform(.85,1.2)+d*.3,r.choice(GRN))
# clearing at the right with logs
P('M648 346Q704 312 796 312Q842 326 838 374Q796 412 722 406Q656 392 648 346Z','#95634a');P('M660 352Q720 322 800 324L836 352Q760 340 668 372Z','#a87358');[L(f'M{x} {y}q14 -5 30 0','#6f4634',2.4) for x,y in((680,360),(730,346),(780,340),(700,384),(752,372),(800,366),(770,394))];[(L(f'M{x} {y}h34','#7a4a2c',7),C(x+36,y,4,'#e0b57c')) for x,y in((706,366),(714,358),(790,384))];[P(f'M{x-5} {y}v-9h10v9Z','#c99a66') for x,y in((676,372),(750,392),(812,350))]
mistband(300,40,.3)
# meadow with goats, terraces
P('M70 596Q130 540 236 524Q300 520 330 548Q300 600 190 622Q100 630 70 596Z','#6f9a48');P('M84 590Q140 548 236 532Q290 530 316 548Q230 552 84 590Z','#8ab35a');[L(d,'#4f7a38',3) for d in('M96 604Q180 574 312 566','M150 618Q220 604 300 590')]
[goat(x,y,s,f,c) for x,y,s,f,c in((150,592,.5,1,'#a8794e'),(196,604,.5,-1,'#efe6d6'),(238,566,.44,1,'#7a5a40'))];person(118,590,48,'#8a4a2f','#3a3340','#b9b4ad',SKIN[1],hat='wide',arms=[(DN,None),(FW,None)])
# the village
XC=(('#a5805a','#86654a','#bf9a6c','#93704f'),('#b08a5f','#8f6c4c','#c9a578','#9f7a55'),('#8f6f54','#735740','#a8876a','#7f6249'),('#b5925f','#9a7648','#cfae7c','#a88554'))
RF=('#6a4a3c','#7d5644','#5a4138','#8f5f48','#a5694c')
def xh(x,y,w,h,kind=0,plain=None,smoke_=False,n=2):
    """schist house, x left, y foot. kind 0: gable to us, 1: long roof, 2: long roof and wooden veranda"""
    c=r.choice(XC);f=r.choice(RF);E(x+w/2,y+1,w*.6,5,'#000','opacity=".25"')
    if plain:R(x,y-h,w,h,plain);[E(x+r.uniform(5,w-5),y-r.uniform(4,h-4),r.uniform(3,6),r.uniform(2,4),'#8a7358','opacity=".3"') for _ in range(5)]
    else:schist(x,y-h,w,h,c=c,row=7,mortar='#5a4434',seed=int(x*3+y))
    R(x,y-h,w*.14,h,'#000','opacity=".2"')
    if kind==0:
        q=w*.3
        if not plain:
            k=len(o);A(f'<clipPath id="g{k}"><path d="M{x} {y-h+1}L{x+w/2} {y-h-q}L{x+w} {y-h+1}Z"/></clipPath><g clip-path="url(#g{k})">');schist(x,y-h-q,w,q+2,c=c,row=7,mortar='#5a4434',seed=int(x+y));Z()
        else:P(f'M{x} {y-h+1}L{x+w/2} {y-h-q}L{x+w} {y-h+1}Z',plain)
        L(f'M{x-5} {y-h+4}L{x+w/2} {y-h-q-1}L{x+w+5} {y-h+4}',f,7);L(f'M{x-5} {y-h+1}L{x+w/2} {y-h-q-4}L{x+w+5} {y-h+1}','#c98a66',1.8,'opacity=".7"')
    else:
        q=w*.24;P(f'M{x-6} {y-h+3}L{x+w*.08} {y-h-q}H{x+w*.92}L{x+w+6} {y-h+3}Z',f);[L(f'M{x-6+(w+12)*t:.0f} {y-h+2}L{x+w*(.08+.84*t):.0f} {y-h-q+1}','#000',1.3,'opacity=".22"') for t in[i/int(w/7) for i in range(1,int(w/7))]];L(f'M{x+w*.08} {y-h-q}H{x+w*.92}','#c98a66',2)
    lit=r.random()<.4
    for i in range(n):
        a=x+w*(i+.5)/n-5;b=y-h+h*.2
        if kind==2 and i==0:continue
        R(a-2,b-2,14,17,'#6b3f28');R(a,b,10,13,'#ffd98a' if lit and i==n-1 else '#4a5f78');L(f'M{a+5} {b}v13M{a} {b+6}h10','#f0e2c8',1.3)
    R(x+w*.36,y-h*.42,11,h*.42,r.choice(('#6b3f28','#8a3f2c','#3f6a55')))
    if kind==2:R(x+2,y-h*.52,w-4,4,'#6b4028');[R(x+4+i*6,y-h*.74,2.4,h*.24,'#8d5a36') for i in range(int((w-6)/6))];R(x+2,y-h*.76,w-4,3,'#6b4028')
    if smoke_:R(x+w*.68,y-h-w*.3-10,8,18,'#7a5f4a');smoke(x+w*.68+4,y-h-w*.3-16,88,16,.62,seed=int(x))
P('M176 560Q250 470 360 402Q470 372 600 396Q690 440 700 520Q640 590 500 612Q300 620 176 560Z','#8f7a48')
for a in((338,410,58,34,1),(406,404,50,38,0,None,1),(468,406,60,34,1),(540,414,52,38,0),
 (262,452,56,36,1),(330,450,54,42,0),(394,446,64,38,2,None,1),(470,450,50,44,0,'#efe0c4'),(532,456,62,36,1),(604,458,50,38,0,None,1),
 (206,498,58,38,0),(274,500,64,40,1,None,1),(348,496,52,46,0,'#e2a45f'),(410,494,62,42,1),(482,500,54,46,0),(546,504,66,42,2),(622,508,54,40,0),
 (250,546,56,40,1),(322,548,62,48,2),(394,544,54,46,0,None,1),(458,550,64,42,1,'#efe6d3'),(534,554,56,46,0),(602,556,60,40,1),
 (352,598,60,44,1),(424,600,58,48,0),(494,602,68,46,2,None,1)):xh(*a)
P('M560 610Q600 590 660 600Q640 660 560 700Q520 720 470 712Q560 670 560 610Z','#cdb58c','opacity=".9"')
for x,y,q,c in((184,520,16,0),(238,470,15,2),(320,414,14,1),(452,398,12,3),(600,424,16,0),(662,470,18,1),(676,520,20,2),(588,604,17,0),(236,566,15,1),(330,612,18,2),(476,622,14,3),(412,612,12,1),(520,470,9,1),(460,512,9,2)):bush(x,y,q,*AUT[c])
ft(302,622,.7,'gold');ft(646,614,.82,'orange');ft(196,552,.0001) if 0 else None
# valley in front: chestnuts in full colour and a veil of mist
for y,n in((640,30),(676,28),(712,26)):
    for i in range(n):x=(i+r.uniform(.1,.9))*900/n;(bush(x,y+r.uniform(-10,10),r.uniform(20,28),*(r.choice(AUT) if r.random()<.72 else r.choice(GRN))) if r.random()<.8 else fir(x,y+20,r.uniform(1.4,1.9),r.choice(GRN))) if not(430<x<640 and y<670) else None
[mist(x,y,w,.5) for x,y,w in((180,650,320),(620,664,360),(860,640,200),(40,690,200))];mistband(690,40,.3)
KEEP.append((ky,len(o)))
# our side of the valley: path, wall of schist, walkers looking across, table with talasnicos
GP('M0 900V738Q200 716 420 744T900 730V900Z','#a58a4a','#7a6234')
schist(0,802,900,60,c=('#8a7864','#756552','#a8947a','#6b5c4c','#b5a288'),row=15,mortar='#4a3f36',seed=9);[rock(x,806,rnd(16,26),pick(('#9a8770','#b5a288','#7d6d5b'))) for x in range(10,900,36)];R(0,860,900,40,'#8f7a4a');litter(0,900,866,896,30,1.5)
kf=len(o)
with evergreen():[bush(x,858,rnd(9,14),*pick((('#4a6535','#6a8a45','#94ad62'),('#8f4a2a','#c4602f','#e88a4a')))) for x in(20,300,880)]
back(92,884,196,'#c9452f','#3f4a5a','#4a3426',SKIN[1],arms=[('M-18 -108Q-34 -92 -28 -70',None),('M18 -110Q42 -122 62 -136',None)],hat='flat');G(92,884,196/150);P('M-17 -112H17Q21 -90 17 -66H-17Q-21 -90 -17 -112Z','#3f7a52');P('M17 -112Q21 -90 17 -66H6Q12 -90 8 -112Z','#000','opacity=".18"');R(-11,-88,22,16,'#5a9a6a','rx="3"');R(-19,-122,38,11,'#e0a83a','rx="5"');Z()
back(204,888,182,'#2f6a8f','#5a4636','#b06a2c',SKIN[0],arms=[('M-18 -108Q-34 -92 -28 -70',None),('M18 -108Q34 -92 28 -70',None)],bun=True);G(204,888,182/150);P('M-16 -110H16Q20 -90 16 -68H-16Q-20 -90 -16 -110Z','#e0a83a');P('M16 -110Q20 -90 16 -68H6Q11 -90 7 -110Z','#000','opacity=".16"');R(-10,-88,20,15,'#f4c96a','rx="3"');Z();L('M240 806L252 890','#8d5a36',5)
# cloth on the wall with the little cakes, honey, chestnuts
[P(f'M{x} 856h13l{d} 40h-10Z','#6b4028') for x,d in((388,-3),(740,3))];E(576,896,200,5,'#000','opacity=".18"');P('M388 796H760L784 852H366Z','#fff6e2');[P(f'M{388+i*62} 796h31l{(i-2.5)*2.2:.0f} 56h-34Z','#c9452f','opacity=".5"') for i in range(6)];R(376,814,398,11,'#c9452f','opacity=".32"');P('M364 852H786V864H364Z','#8d5a36');R(364,852,422,3.5,'#c08a5a')
def tal(x,y,s):G(x,y,s);E(1,2,27,7,'#000','opacity=".16"');P('M-25 -14L-19 2Q0 8 19 2L25 -14Z','#f3e2bd');[L(f'M{a} -12L{a*.76:.0f} 3','#c9a86a',1.8) for a in(-18,-9,0,9,18)];P('M-27 -13Q-30 -33 0 -36Q30 -33 27 -13Q0 -4 -27 -13Z','#c47a35');P('M-22 -20Q-18 -33 0 -34Q18 -33 22 -24Q6 -30 -22 -20Z','#e8a95a');P('M-9 -32Q-9 -44 0 -46Q9 -44 9 -32Q0 -27 -9 -32Z','#6b3219');L('M-4 -36Q-2 -42 1 -43','#c08a62',2);Z()
E(556,836,124,22,'#7a4a2c');E(556,831,124,21,'#a5703f');E(556,830,112,17,'#b9834d')
for x,y,s in((492,824,1),(540,818,1),(590,818,1),(634,826,1),(516,842,1.1),(566,844,1.12),(614,842,1.08)):tal(x,y,s)
G(416,846,1.05);E(2,0,30,7,'#000','opacity=".2"');P('M-26 0V-46Q-26 -54 -18 -56H18Q26 -54 26 -46V0Q0 6 -26 0Z','#e8a21f');P('M-26 0V-46Q-26 -54 -18 -56H-10V2Z','#c47f14');P('M8 -50V0','none','stroke="#ffe08a" stroke-width="5"');R(-22,-66,44,12,'#c9452f','rx="3"');R(-18,-36,36,20,'#fff6e2','rx="3"');P('M0 -33l7 4v8l-7 4l-7 -4v-8Z','#e8a21f');Z()
basket(722,850,1,'chestnuts');burr(818,880,1.05);burr(862,886,.9);nut(840,892,1.1,16);robin(838,790,1.15,-1);squirrel(330,888,1,1);shroom(560,896,1);shroom(588,896,.75,'#c9452f',True);cat(300,796,.0001) if 0 else None
KEEP.append((kf,len(o)));blowing(3,20,120,190,300,1.1);blowing(3,800,890,540,640,1.1)
