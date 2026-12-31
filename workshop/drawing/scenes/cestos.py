start('blue',123,360)
GR='floor';SK=2
sun(450,100,42);skyfill(0,150,skip=(2,3),seed=8);birds((330,180,1.1),(560,190,1),(600,214,.9))
# the bay of Funchal far below
R(200,250,500,80,'#4fa8d0');sail(400,300,.25);sail(520,310,.22,'#f4b41a');G(600,296,.5);P('M-90 0H90L74 24H-74Z','#fff');R(-60,-18,120,18,'#fff');R(-30,-34,70,18,'#fff');R(20,-50,14,18,'#d9362b');[C(-60+i*20,10,4,'#2c5fb8') for i in range(7)];Z()
P('M150 420V310Q300 290 450 316T760 310V420Z','#6f9f5a');town(lambda x:326+8*math.sin(x/30),220,690,340,400,18,wall=['#fff','#ffe7b5','#f8d3c5'],roof='#d5623f',w0=20,w1=32,h0=18,h1=28)
# street going down between walls with flowers
def sw(s):
    X=lambda t:450+s*(70+t*400)
    P(f'M{X(0)} 330L{X(1)} 120V640L{X(0)} 440Z','#f4ead4' if s<0 else '#ffe1c4');P(f'M{X(0)} 330L{X(1)} 120V160L{X(0)} 338Z','#d5623f')
    for t,w in((.12,.12),(.36,.18),(.68,.24)):
        h=lambda q,v:400+(v-400)*(70+q*400)/70*.72;P(f'M{X(t):.0f} {h(t,372):.0f}L{X(t+w):.0f} {h(t+w,372):.0f}V{h(t+w,410):.0f}L{X(t):.0f} {h(t,410):.0f}Z','#1b7a4a');P(f'M{X(t+w*.2):.0f} {h(t+w*.2,376):.0f}L{X(t+w*.8):.0f} {h(t+w*.8,376):.0f}V{h(t+w*.8,406):.0f}L{X(t+w*.2):.0f} {h(t+w*.2,406):.0f}Z','#8fd3f0')
sw(-1);sw(1)
R(330,400,240,60,'#cabb9f');P('M384 438H516L900 900H0Z','#8a8790');[L(f'M{384-(y-438)*.83:.0f} {y}H{516+(y-438)*.83:.0f}','#7a7780',3) for y in(452,470,494,526,570,630,710,810)];P('M446 438H454L500 900H400Z','#a5a2aa','opacity=".6"')
P('M384 438L0 900V610L372 420Z','#cabb9f');P('M516 438L900 900V610L528 420Z','#cabb9f');[rock(x,y,r,'#b0a48c') for x,y,r in((60,760,34),(130,690,28),(200,630,24),(270,570,20),(320,520,16),(840,760,34),(770,690,28),(700,630,24),(630,570,20),(580,520,16))]
for s in(-1,1):
    for t in(.1,.3,.5,.72,.95):
        x=450+s*(90+t*350);y=430+t*170
        for _ in range(26):C(x+rnd(-40,40)*(.5+t),y+rnd(-30,30)*(.5+t),rnd(7,13)*(.5+t),pick([('#d9187a','#f04a9c','#ff8ac0','#3a8a45'),('#f08a1c','#ffb84a','#d9281c','#3a8a45'),('#8a5ad0','#b08af0','#3a8a45','#5a9a4b')][int(t*10)%3]))
# the wicker sledge on wooden runners with two "carreiros" in white with straw hats
def sled(x,y,s,ps):
    G(x,y,s);E(0,14,150,16,'#000','opacity=".2"');P('M-138 -10H124Q150 -10 150 8H-140Z','#8d5a36');P('M-138 -10H124Q150 -10 150 -2H-140Z','#b97a48');P('M-112 -100Q-116 -20 -96 -14H104Q120 -20 118 -84Q60 -72 0 -72T-112 -100Z','#d9a85a')
    for i in range(16):L(f'M{-106+i*14} {-88+min(i,8)*2}V-16','#b07f38',2.4)
    [L(f'M-112 {-74+i*16}Q0 {-58+i*14} 116 {-68+i*16}','#b07f38',2.4) for i in range(4)];Z()
    for a,c,h,k in ps:bust(x+a*s,y-60*s,170*s,c,hat=h,skin=SKIN[abs(a)%3],hair=k,arms=[(UP if a<0 else UPR,None)])
    G(x,y,s);P('M-112 -100Q-60 -70 0 -66T118 -84L118 -70Q60 -54 0 -52T-112 -86Z','#c9903f');P('M-90 -60Q0 -40 96 -54V-30Q0 -18 -90 -36Z','#d9281c');[C(-76+i*19,-42+abs(i-4)*-1,4,'#fff') for i in range(9)];Z()
def car(x,y,h,f=1):person(x,y,h,'#fff','#fff','#4a3426',SKIN[1],arms=[('M18 -110Q40 -100 62 -80',None),('M-18 -110Q10 -96 54 -74',None)],hat='straw',f=f);G(x,y,h/165,f);L('M56 -78Q90 -70 120 -90','#c9a878',4);Z()
car(256,790,230);car(652,790,230,-1)
sled(450,840,1.25,((-44,'#2c7fd0','straw','#4a3426'),(44,'#e2618a',None,'#8a5a2c')))
def mini(x,y,s):sled(x,y,s,((-40,'#f4b41a','cap','#4a3426'),(40,'#1b8a4b','straw','#4a3426')))
mini(450,540,.42);person(396,548,72,'#fff','#fff',hat='straw',arms=[(FWL,None)]);person(506,548,72,'#fff','#fff',hat='straw',arms=[(UPR,None)])
person(70,880,150,'#e2618a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');person(830,884,150,'#1b8a4b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');dog(760,890,.8);cat(150,890,.8)
