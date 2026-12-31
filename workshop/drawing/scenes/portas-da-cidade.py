start('day',132,560)
GR='floor';SK=2
sun(130,110,42);skyfill(0,150,skip=(0,),seed=7);birds((330,60,1.1),(520,200,.01),(760,220,1.1));pc(150,250,.6)
BA=('#4a4744','#2f2d2b','#6b6764');WH='#fffdf6'
# church of Sao Sebastiao behind: tall white tower with black basalt corners and clock, white church front with golden stone (from photos)
house(-60,560,230,180,WH,'#c9603a',n=4,rows=3,fr=BA[0]);house(760,560,200,190,WH,'#c9603a',n=3,rows=3,fr=BA[0])
G(560,560,1)
P('M-210 0V-200Q-190 -204 -180 -230Q-150 -236 -120 -268Q-90 -236 -60 -230Q-50 -204 -30 -200V0Z',WH);L('M-210 -200Q-190 -204 -180 -230Q-150 -236 -120 -268Q-90 -236 -60 -230Q-50 -204 -30 -200','#c9a05a',7);R(-214,-200,12,200,BA[0]);R(-214,-120,186,7,'#c9a05a');[(R(x-17,-184,34,48,'#c9a05a'),R(x-11,-178,22,38,'#41608a')) for x in(-180,-120,-60)];[(R(x-20,-96,40,96,'#d9b06a'),round_arch(x-13,-84,26,84,'#8a2f26')) for x in(-180,-120,-60)];cross(-120,-268,.7,'#4a4744')
R(-30,-380,88,380,WH);R(-30,-380,24,380,'#d9d2c4');[R(x,-380,11,380,BA[0]) for x in(-30,47)];[R(-34,y,96,8,BA[0]) for y in(-60,-150,-240,-320)];round_arch(0,-210,28,48,BA[1]);round_arch(0,-128,28,48,'#41608a');R(-38,-388,104,12,BA[0]);round_arch(-2,-312,32,58,BA[1]);P('M14 -300q14 8 13 34h-26q-1 -26 13 -34Z','#c9982c')
R(-26,-470,80,84,WH);R(-26,-470,20,84,'#d9d2c4');[R(x,-470,9,84,BA[0]) for x in(-26,45)];C(14,-430,27,'#fff');C(14,-430,27,'none',f'stroke="{BA[0]}" stroke-width="6"');[L(f'M{14+20*math.cos(i*.5236):.0f} {-430+20*math.sin(i*.5236):.0f}L{14+23*math.cos(i*.5236):.0f} {-430+23*math.sin(i*.5236):.0f}',BA[0],2.4) for i in range(12)];L('M14 -430V-448M14 -430L26 -424','#2b2b33',3.4);R(-34,-478,96,10,BA[0]);P('M-28 -478L-10 -510H38L56 -478Z','#c9603a');[pin(x,-480,24,8,BA[0]) if 0 else R(x-4,-500,8,24,BA[0]) for x in(-30,58)];cross(14,-508,.7,'#4a4744');Z()
R(0,552,900,20,'#d9cfc0')
# pavement of black and white stones in big waves and stars
P('M0 566H900V900H0Z','#f1ede4')
for k,y in enumerate((590,622,664,716,780,858)):
    h=10+k*5;w=70+k*34;x=-w;d=f'M{x} {y}'
    while x<960:d+=f'q{w/4} {-h} {w/2} 0t{w/2} 0';x+=w
    L(d,'#3a3a40',6+k*3.4)
for x,y,r in((450,830,54),(120,820,46),(790,826,46)):E(x,y,r*1.5,r*.6,'#f1ede4');[P(f'M{x} {y}L{x+r*1.3*math.cos(a):.0f} {y+r*.5*math.sin(a):.0f}L{x+r*.6*math.cos(a+.39):.0f} {y+r*.24*math.sin(a+.39):.0f}Z','#3a3a40') for a in[i*.785 for i in range(8)]]
# the three gates: white arches with thick edges of black stone, crowns on top
def gate(x,w,h,big=False):
    y=700;t=22;a=w/2
    P(f'M{x-a-t-14} {y}V{y-h-a-34}H{x+a+t+14}V{y}H{x+a}V{y-h}A{a} {a} 0 0 0 {x-a} {y-h}V{y}Z',WH)
    P(f'M{x-a} {y}V{y-h}A{a} {a} 0 0 1 {x+a} {y-h}V{y}H{x+a+t} V{y-h}A{a+t} {a+t} 0 0 0 {x-a-t} {y-h}V{y}Z',BA[0])
    for i in range(9):b=math.pi+math.pi*i/8;L(f'M{x+a*math.cos(b):.0f} {y-h+a*math.sin(b):.0f}L{x+(a+t)*math.cos(b):.0f} {y-h+(a+t)*math.sin(b):.0f}',BA[2],2)
    for s in(-1,1):[L(f'M{x+s*a} {y-20-j*26}H{x+s*(a+t)}',BA[2],2) for j in range(int(h/26))];R(x+s*(a+t+7)-(11),y-h-a-34,22,h+a+34,BA[0]);[R(x+s*(a+t+7)-11,y-20-j*30,22,2,BA[2]) for j in range(int((h+a)/30))];R(x+s*(a+t+7)-15,y-12,30,14,BA[1])
    R(x-a-t-24,y-h-a-46,w+2*t+48,14,BA[0]);P(f'M{x-a-t-10} {y-h-a-46}Q{x-a*.7} {y-h-a-52} {x-a*.5} {y-h-a-76}Q{x-10} {y-h-a-80} {x} {y-h-a-(118 if big else 98)}Q{x+10} {y-h-a-80} {x+a*.5} {y-h-a-76}Q{x+a*.7} {y-h-a-52} {x+a+t+10} {y-h-a-46}Z',BA[0]);C(x,y-h-a-66,14 if big else 11,WH);P(f'M{x-8} {y-h-a-72}h16v8q0 8 -8 11q-8 -3 -8 -11Z','#2c5fb8')
    for s in(-1,1):R(x+s*(a+t+7)-6,y-h-a-72,12,28,BA[0]);C(x+s*(a+t+7),y-h-a-76,8,BA[0])
gate(172,104,170);gate(728,104,170);gate(450,148,196,True)
# plane trees, bench, carriage, people and pigeons
def tr(x,y,s):L(f'M{x} {y}V{y-90*s}M{x} {y-60*s}l{-24*s} {-36*s}M{x} {y-60*s}l{24*s} {-36*s}','#7a6a55',11*s);[C(x+a*s,y+b*s,r*s,c) for a,b,r,c in((-34,-110,34,'#3a7a3f'),(30,-116,36,'#4c9c45'),(0,-140,38,'#5faa50'),(-14,-120,20,'#8fc95a'))]
tr(318,690,.8);tr(586,690,.8)
person(300,800,140,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');person(360,806,136,'#f4b41a','#8a5ad0','#c98a4a',SKIN[0],skirt=True,arms=[(HOLD,None)],hat='straw');person(600,800,140,'#2c7fd0','#e8dcc0','#b9b4ad',SKIN[1],arms=[(HIP,None)],hat='wide');person(650,804,96,'#1b8a4b','#d9362b','#4a3426',SKIN[2],arms=[(UP,None)])
for x,y,f in((250,870,1),(330,884,-1),(560,880,1),(620,866,-1),(500,888,1)):pigeon(x,y,1.1,f)
[pot(x,884,1.2,c) for x,c in((50,('#5a7fe0','#a5b8f5')),(850,('#e27ab0','#f5b0d0')))]
