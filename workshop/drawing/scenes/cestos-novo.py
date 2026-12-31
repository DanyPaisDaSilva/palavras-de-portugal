# summer picture of the Monte sledges, corrected after the photo: shape of the basket (wicker sofa on two runners), carreiros behind it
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
# the wicker sledge: a two-seat wicker sofa with a cushion on two wooden runners; the two "carreiros" in white with straw boaters and thick-soled boots stand behind it and hold its back (from the photo)
def wick(d,x0,y0,x1,y1,c=('#d9a85a','#c28e42','#e8c07a','#b07f38')):
    P(d,c[0]);k=len(o);A(f'<clipPath id="v{k}"><path d="{d}"/></clipPath><g clip-path="url(#v{k})">');y=y0;j=0
    while y<y1:[L(f'M{x0+i*15+(j%2)*7.5:.0f} {y:.0f}q7.500 {-4 if (i+j)%2 else 4} 14 0',c[(i*3+j)%4],4.4) for i in range(int((x1-x0)//15)+1)];y+=7;j+=1
    [L(f'M{x0+i*24} {y0}V{y1}','#9a6a2c',2,'opacity=".55"') for i in range(1,int((x1-x0)//24)+1)];Z()
def car(x,y,h,f=1):
    person(x,y,h,'#fff','#f3f4f6','#4a3426',SKIN[1],arms=[('M18 -110Q34 -96 46 -84',None),('M-18 -110Q-30 -92 -14 -80',None)],hat='straw',f=f);G(x,y,h/150,f)
    for a in(-9,12):P(f'M{a-9} -16H{a+7}V-4L{a+13} -2V1H{a-10}Z','#8a4a26');R(a-11,-1,25,5,'#d9c39a','rx="2"')
    Z()
def sled(x,y,s,ps):
    G(x,y,s);E(0,16,150,15,'#000','opacity=".2"')
    for a in(-92,62):P(f'M{a} -20H{a+30}V10Q{a+15} 20 {a} 10Z','#7a4a2c');P(f'M{a} -20H{a+30}V-10H{a}Z','#a5703a')
    wick('M-124 -30V-118Q-124 -146 -96 -148Q0 -160 96 -148Q124 -146 124 -118V-30Z',-124,-152,124,-28);L('M-122 -118Q-122 -144 -96 -146Q0 -158 96 -146Q122 -144 122 -118','#a5703a',8);R(-100,-104,200,60,'#d9281c','rx="10"');[C(-84+i*24,-92+(i%2)*14,3.4,'#ffd9a8') for i in range(8)];Z()
    for a,c,h,k,l in ps:
        bust(x+a*s,y-44*s,150*s,c,hat=h,skin=SKIN[abs(a)%3],hair=k,arms=[(UP if a<0 else HOLD,None),(HOLDR if a<0 else UPR,None)])
        G(x+a*s,y,s);P('M-24 -56Q0 -66 24 -56L26 -28H-26Z',l);P('M-20 -34H-3L-4 -2H-18ZM3 -34H20L18 -2H4Z',l);P('M-24 -56Q0 -66 24 -56L25 -46Q0 -54 -25 -46Z','#fff','opacity=".18"');E(-11,-2,11,5.5,'#4a3426');E(11,-2,11,5.5,'#4a3426');Z()
    G(x,y,s);R(-104,-2,208,12,'#a5703a','rx="3"');R(-104,-2,208,4,'#c9924f','rx="2"')
    for f in(-1,1):
        A(f'<g transform="scale({f} 1)">');wick('M88 4V-74Q88 -96 108 -98Q130 -98 130 -74V4Z',86,-98,132,6);L('M90 -72Q90 -94 108 -96Q128 -96 128 -72','#a5703a',7);Z()
    Z()
car(352,772,236);car(548,772,236,-1)
sled(450,842,1.22,((-44,'#2c7fd0','straw','#4a3426','#f3e6cd'),(44,'#e2618a',None,'#8a5a2c','#5a8ad0')))
def mini(x,y,s):
    car(x-34,y-26,84);car(x+34,y-26,84,-1);sled(x,y,s,((-40,'#f4b41a','cap','#4a3426','#5a4a40'),(40,'#1b8a4b','straw','#4a3426','#f3e6cd')))
mini(450,556,.42)
person(70,880,150,'#e2618a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');person(830,884,150,'#1b8a4b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');dog(760,890,.8);cat(150,890,.8)
