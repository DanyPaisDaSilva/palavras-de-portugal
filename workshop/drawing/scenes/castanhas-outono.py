# from the photos: branches full of spiny burrs, yellow-green and orange-brown, some split open with glossy chestnuts, long saw-toothed leaves against the blue sky; on the ground a thick layer of brown leaves and empty burrs. Below: the grove (souto) with old trunks, pickers with baskets, and the big roasting drum of the chestnut fair of Vinhais
skyf('fall',333,360);GR='grass';SK=1
GREEN=.05
fc(452,96,.5);fc(566,190,.52);fc(350,226,.44);birds((420,196,1),(470,230,.9),(640,240,1));vee(520,40,.9,7)
def cl(x,y,l,r,c,cd):
    """long chestnut leaf with teeth; x,y: the stalk"""
    G(x,y,l/100,1,r);n=8;a=['0 0'];w=lambda t:17*math.sin(math.pi*min(1,t*.96+.05))**.8
    for i in range(n):t=(i+.3)/n;a+=[f'{w(t):.1f} {-100*t:.1f}',f'{w(t+.09)+4.500:.1f} {-100*(t+.085):.1f}']
    a.append('0 -104')
    for i in reversed(range(n)):t=(i+.3)/n;a+=[f'{-w(t+.09)-4.500:.1f} {-100*(t+.085):.1f}',f'{-w(t):.1f} {-100*t:.1f}']
    P('M'+'L'.join(a)+'Z',c);P('M'+'L'.join(a[:2*n+2])+'Z',cd,'opacity=".45"');L('M0 6V-98','#f0e2a8',2,'opacity=".75"');L(''.join(f'M0 {-100*(i+.2)/n:.0f}L{w((i+.6)/n)*.86:.0f} {-100*(i+.75)/n:.0f}M0 {-100*(i+.2)/n:.0f}L{-w((i+.6)/n)*.86:.0f} {-100*(i+.75)/n:.0f}' for i in range(n)),'#f0e2a8',1.1,'opacity=".5"');Z()
YG=('#a9a62e','#cfca4a','#eae27a');OR=('#a85f2a','#d08440','#eeb068');BR=('#7f4a26','#a5673a','#c98d55')
def bur(x,y,r,c=YG,op=0,rot=0):
    """spiny burr: op 0 closed, 1 split with a chestnut, 2 split with two or three"""
    rr=random.Random(int(x*7+y*13));G(x,y,r/30,1,rot);d1=d2=d3=''
    for i in range(54):a=i*6.283/54+rr.uniform(-.05,.05);q=rr.uniform(35,43);s=f'M{22*math.cos(a):.1f} {22*math.sin(a):.1f}L{q*math.cos(a+.07):.1f} {q*math.sin(a+.07):.1f}';d1,d2=(d1+s,d2) if i%2 else (d1,d2+s)
    L(d1,c[0],2.200);L(d2,c[1],2.200);C(0,0,29,c[0]);C(-2,-3,25,c[1])
    for i in range(46):a=rr.uniform(0,6.283);q=math.sqrt(rr.random())*25;u,v=q*math.cos(a),q*math.sin(a);d3+=f'M{u:.1f} {v:.1f}l{u*.26+rr.uniform(-2,2):.1f} {v*.26-5+rr.uniform(-2,2):.1f}'
    L(d3,c[2],1.600)
    if op:
        P('M-21 6Q-22 -15 0 -18Q22 -15 21 6Q10 21 0 20Q-12 21 -21 6Z','#f4e6bd');P('M-21 6Q-22 -15 0 -18Q22 -15 21 6L16 4Q16 -12 0 -13Q-16 -12 -16 4Z','#d9bd80')
        for a,b,w in ((0,3,14),) if op==1 else ((-7,3,10),(8,2,10)):
            P(f'M{a-w} {b+4}Q{a-w-1} {b-w+1} {a} {b-w-3}Q{a+w+1} {b-w+1} {a+w} {b+4}Q{a} {b+w} {a-w} {b+4}Z','#7a2f1f');P(f'M{a-w*.6} {b+w*.45}Q{a} {b+w*.95} {a+w*.6} {b+w*.45}Q{a} {b+w*.1} {a-w*.6} {b+w*.45}Z','#d9b48a');P(f'M{a-w*.7} {b-1}Q{a-w*.5} {b-w*.8} {a} {b-w*.9}Q{a-w*.3} {b-w*.4} {a-w*.35} {b}Z','#c9745a')
    Z()
# hills, white village, church; rows of golden chestnut trees
ridge(330,16,'#8fa3b5',3);ridge(356,12,'#a99a72',7);random.seed(12)
P('M250 420V372Q380 330 520 340T900 352V430Z','#b9a55a');G(0,0,.66);town(lambda x:540-abs(x-760)*.02,520,1080,560,606,22,wall=['#fffdf6','#fbf0da','#fff'],roof='#cf5a3a',w0=36,w1=52,h0=30,h1=42);Z();house(566,372,70,30,'#fffdf6','#cf5a3a',n=4,rows=1);woods(410,40,12,22,12,200,900)
GP('M0 430Q300 404 520 414T900 404V900H0Z','#c9a552','#8f6a34')
for x,y,s,h in((214,470,.82,'gold'),(300,452,.7,'orange'),(372,470,.8,'gold'),(452,450,.66,'red'),(530,466,.78,'gold'),(612,450,.66,'orange'),(842,474,.95,'gold')):ft(x,y,s,h)
[rnd(0,1) for _ in range(3)];litter(150,900,470,640,150,1.200,('#c9652f','#a5522a','#d9973a','#8f4a28','#e0b24a'))
# the old chestnut tree at the left: twisted trunk
def trunk():
    P('M-10 760Q30 700 24 620Q10 520 -10 440V200L40 180Q52 250 92 300Q110 240 160 196L186 214Q138 268 134 340Q124 430 146 540Q156 650 214 752Q170 742 150 760Q120 744 96 768Q60 748 30 772Z','#7d6350');P('M-10 760Q30 700 24 620Q10 520 -10 440V300Q40 420 56 540Q66 660 30 772Z','#5a4536')
    [L(d,'#5a4536',5,'opacity=".7"') for d in('M70 330Q92 440 84 540T104 740','M108 380Q104 470 118 560T150 730','M58 420Q76 520 66 610','M96 310Q100 280 120 250')];[L(d,'#a58a72',4,'opacity=".7"') for d in('M90 350Q104 450 100 560','M126 430Q128 520 140 600T176 712','M62 260Q76 300 84 316')]
    E(100,470,15,24,'#4a3628');E(100,474,10,17,'#2f2219');E(100,470,18,28,'none','stroke="#9c8068" stroke-width="5"')
trunk();squirrel(172,560,.9)
with evergreen():[P(f'M{x} {y}q{a} -14 {a*2} 0q{-a} 9 {-a*2} 0Z','#7f9a45') for x,y,a in((28,690,14),(52,716,12),(120,700,12),(12,640,10))]
# branches across the top with leaves and burrs
i0=len(o)
[L(d,'#6d5340',w) for d,w in(('M0 214Q120 150 250 150T430 84',15),('M150 156Q210 60 300 22',11),('M900 60Q790 70 700 120T560 128',14),('M770 78Q730 20 640 -4',10),('M900 200Q830 190 770 232',11))]
LG=(('#4f7a35','#365826'),('#6b8f3a','#4a6a28'),('#8fa03a','#6b7a28'),('#c9b03f','#a5872a'),('#d99a35','#b5732a'),('#5f8a3a','#42662a'))
def spray(x,y,n,l,a0,sp,seed):
    r=random.Random(seed)
    for i in range(n):c=r.choice(LG);cl(x+r.uniform(-14,14),y+r.uniform(-10,10),l*r.uniform(.8,1.15),a0-sp/2+sp*(i+.5)/n+r.uniform(-8,8),*c)
for q in((20,200,6,104,190,190,1),(90,160,7,100,170,220,2),(180,150,7,104,180,230,3),(262,146,7,96,170,220,4),(340,116,7,92,170,240,5),(424,86,6,88,130,190,6),(30,60,7,100,60,300,7),(120,50,7,96,40,320,8),(220,70,7,92,20,320,9),(300,26,6,84,60,220,10),(870,70,7,104,190,260,11),(800,84,7,100,180,250,12),(716,116,7,100,190,240,13),(636,130,7,92,190,230,14),(568,128,6,86,240,190,15),(760,24,7,92,200,320,16),(660,14,6,86,210,240,17),(880,196,6,96,200,200,18),(800,214,6,92,200,220,19)):spray(*q)
for x,y,r,c,k,a in((60,70,30,YG,0,0),(118,96,27,YG,0,0),(28,150,32,OR,1,-10),(100,212,33,OR,2,8),(176,196,29,YG,0,0),(196,64,30,OR,1,12),(256,44,25,YG,0,0),(276,190,33,OR,1,-6),(338,150,28,YG,0,0),(396,150,25,OR,0,0),(420,64,26,YG,0,0),(596,150,29,OR,1,10),(652,184,31,YG,0,0),(640,60,25,YG,0,0),(700,60,29,OR,2,-6),(722,196,29,OR,0,0),(776,142,33,YG,0,0),(830,46,30,OR,0,0),(858,138,33,OR,2,6),(796,262,30,OR,1,-8),(872,262,28,YG,0,0),(20,14,24,OR,0,0),(560,96,22,YG,0,0)):bur(x,y,r,c,k,a)
KEEP.append((i0,len(o)))
# the big roasting drum over its fire, smoke, helpers in aprons
smoke(560,470,170,40,.42,'#fff',4);smoke(706,452,150,40,.38,'#fff',7)
G(640,668);E(0,6,170,14,'#000','opacity=".25"');bonfire(-50,0,1.05);bonfire(44,0,1.15);bonfire(0,2,.9)
[P(f'M{x-22} 6L{x-7} -146H{x+7}L{x+22} 6H{x+10}L{x} -118L{x-10} 6Z','#4a4a52') for x in(-128,128)];L('M-150 -146H-108M108 -146H176','#3a3a42',8)
P('M-112 -204H112Q126 -146 112 -88H-112Q-126 -146 -112 -204Z','#9aa0a6');P('M-112 -204H112Q117 -186 119 -170H-119Q-117 -186 -112 -204Z','#c5cace');P('M-117 -112H117L112 -88H-112Z','#666c74');E(114,-146,14,58,'#7d838a');E(114,-146,8,40,'#5a6068')
[[C(-100+i*17,-192+j*16,3,'#3a3f46') for i in range(13)] for j in(0,1,5,6)];[R(x,-206,7,120,'#6d737a') for x in(-108,-40,34,100)]
P('M-66 -176H62V-116H-66Z','#2f2a28');[C(rnd(-58,54),-122-rnd(0,24),8,pick(('#5f2f1a','#7a3f22','#8f5230','#6b3219'))) for _ in range(64)];[L(f'M{a} {b}q3 -4 6 0','#e8c9a0',2) for a,b in((-40,-134),(-10,-142),(20,-130),(44,-138),(-26,-124))];R(-70,-180,136,7,'#c5cace');R(-70,-118,136,7,'#c5cace')
L('M128 -146H172V-104H150','#3a3a42',7);Z()
person(846,684,178,'#c9452f','#3a3f4a','#b9b4ad',SKIN[1],f=-1,arms=[(FW,None),(HIP,None)],hat='flat',apron='#f3ead8',neck='#e0a83a',beard='#d8d4cc')
person(452,690,168,'#2f6a8f','#4a3a34','#4a3426',SKIN[0],skirt=True,long=True,arms=[(FWL,None),(HOLDR,None)],apron='#f3ead8',scarf='#c9452f')
P('M388 566L394 540L406 568Z','#f6eedc');[C(390+i*5,538-(i%2)*4,4,'#7a3f22') for i in range(3)]
person(340,694,122,'#e0a83a','#3f5f8f','#8a5a2c',SKIN[1],arms=[(FW,None),(HOLD,None)],hat='wool',hatc='#3f7a52',neck='#c9452f');person(278,690,160,'#6f5a9a','#3f3a44','#2b2320',SKIN[2],arms=[(HIP,None),(HOLDR,None)],neck='#f0e2b8',hat='cap')
# thick carpet of leaves, pickers in the foreground
GP('M0 900V772Q160 736 330 744T640 716Q800 706 900 726V900Z','#9c5a2c','#6b3a22')
i1=len(o)
for y in sorted(rnd(748,900) for _ in range(150)):x=rnd(-10,910);k=.5+.5*(y-740)/160;A(f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f} {k*.62:.2f})">');cl(0,0,74,rnd(0,360),*pick((('#b5642f','#8a4522'),('#c9803a','#a5602a'),('#d9a24a','#b57a32'),('#8f4a28','#6b341c'),('#e0b46a','#b98840'),('#a5452a','#7a2f1e'))));Z()
for x,y,r,c,k,a in((300,874,27,BR,1,10),(338,822,22,BR,0,0),(388,880,27,OR,2,-8),(590,870,26,OR,1,6),(640,826,21,BR,0,0),(700,876,27,BR,2,8),(874,850,25,OR,1,-8),(18,836,24,OR,1,6),(486,842,20,BR,0,0)):bur(x,y,r,c,k,a)
KEEP.append((i1,len(o)));[nut(x,y,s,a) for x,y,s,a in((254,888,1.3,10),(428,858,1.2,-14),(546,888,1.35,20),(668,892,1.2,-10),(742,860,1.2,16),(456,892,1.2,24),(230,896,1.2,-10))]
person(126,892,178,'#8a4a8f','#4a3f3a','#b9b4ad',SKIN[0],skirt=True,long=True,arms=[(HOLD,None),(FW,None)],scarf='#2f5f7a',apron='#e8d9b8');E(222,856,58,12,'#4a2716','opacity=".5"');basket(222,856,1.45,'chestnuts')
person(796,892,126,'#c9452f','#4f6a8f','#c98a4a',SKIN[0],arms=[(FWL,None),(HOLDR,None)],neck='#e8f0f2',hat='wool',hatc='#e0a83a');nut(752,804,1.3,-10);hedgehog(522,820,1.05,-1)
G(852,800,1);P('M-34 0Q-42 -50 -26 -70H26Q42 -50 34 0Q0 8 -34 0Z','#d9bd8a');P('M-34 0Q-42 -50 -26 -70H-10Q-24 -40 -16 3Z','#b5945f');E(0,-70,27,9,'#5f2f1a');[C(rnd(-20,20),-72-rnd(0,8),6.500,pick(('#5f2f1a','#7a3f22','#8f5230'))) for _ in range(22)];L('M-28 -62Q0 -52 28 -62','#b5945f',4);Z()
