start('blue',126,900)
GR='floor';SK=2
sun(450,110,42);skyfill(0,150,skip=(2,3),seed=2);birds((330,180,1.1),(560,190,1))
P('M200 420V270Q330 220 450 260T700 280V420Z','#7fae90');town(lambda x:320,220,690,340,420,20,wall=['#fff','#ffe7b5'],roof='#d5623f',w0=24,w1=36,h0=22,h1=32)
house(-60,440,200,260,'#ffe7b5','#d5623f',n=3,rows=3,band='#e8b53a',sh='#1b7a4a');house(140,430,130,190,'#fff','#d5623f',n=2,rows=3,band='#2c6fd0',sh='#2c6fd0');house(760,440,200,260,'#f8d3c5','#d5623f',n=3,rows=3,band='#d94f7a',sh='#1b7a4a');house(630,430,130,190,'#fff','#d5623f',n=2,rows=3,band='#e8b53a',sh='#1b7a4a')
for x in(300,600):palm(x,470,.9,1 if x<450 else -1)
FC=[('#d9281c','#ff7a6a'),('#f4b41a','#ffe08a'),('#e2418a','#ffa5cc'),('#8a5ad0','#c9a8f2'),('#fff','#ffe6ef'),('#f07a1c','#ffc08a'),('#2c7fd0','#9accf5')]
def fl(x,y,r,c=None):
    c=c or pick(FC);[C(x+r*.6*math.cos(a),y+r*.6*math.sin(a),r*.5,c[0]) for a in(0,1.05,2.1,3.14,4.2,5.24)];[C(x+r*.24*math.cos(a),y+r*.24*math.sin(a),r*.3,c[1]) for a in(0,1.57,3.14,4.7)];C(x,y,r*.18,'#f4b41a')
ground(440,'#8f8c96','#75727c');P('M0 520L260 440H640L900 520V540L640 452H260L0 540Z','#e8dcc4')
# the crowd on both sides
random.seed(5)
for s in(-1,1):
    for i in range(14):t=i/13;x=450+s*(210+t*250);y=478+t*90;person(x,y,60+t*56,pick(['#d9362b','#2c7fd0','#f4b41a','#1b8a4b','#e2618a','#fff']),pick(['#5a4a40','#2c5fb8']),pick(['#4a3426','#b9b4ad','#8a5a2c']),SKIN[i%3],hat=pick([None,'straw','cap',None]),arms=[(UP,None)] if i%3==0 else None)
# float: a giant swan-like peacock made of flowers
E(450,650,230,26,'#000','opacity=".2"');R(250,590,400,56,'#fff','rx="20"');[fl(262+i*22,618+(i%2)*10,16,FC[i%7]) for i in range(18)]
for j,(r,c) in enumerate(((210,FC[2]),(176,FC[1]),(142,FC[3]),(108,FC[5]))):
    n=13-j*2
    for i in range(n):a=math.pi+math.pi*(i+.5)/n;fl(450+r*math.cos(a),590+r*.96*math.sin(a),25-j*2.4,c);[fl(450+r*math.cos(a),590+r*.96*math.sin(a),11,FC[0]) for _ in range(1) if j==0]
P('M404 594Q396 500 432 470Q424 420 456 414Q492 418 482 470Q508 500 498 594Z','#2c9a6a');[C(rnd(414,490),rnd(490,584),9,pick(['#3fbf88','#1f7a52','#5fd0a0'])) for _ in range(50)];C(456,436,24,'#2c9a6a');P('M476 432L506 440L476 448Z','#f4b41a');C(464,430,4,'#111');[L(f'M456 414L{440+i*16} 386','#1f7a52',3) or C(440+i*16,384,6,'#f4b41a') for i in range(3)]
# girls in flower dresses walking in front
def girl(x,y,h,c,c2,hr):
    s=h/165;person(x,y,h,c[1],c[0],hr,pick(SKIN),skirt=True,arms=[(UP,None),(UPR,None)]);G(x,y,s);P('M-15 -78Q-54 -40 -62 -22Q0 -4 62 -22Q54 -40 15 -78Z',c[0]);Z()
    for r,q,n in((-26,58,8),(-44,42,6),(-62,24,4)):[fl(x+(-q+2*q*i/(n-1))*s,y+r*s,10*s,c2 if i%2 else c) for i in range(n)]
    [fl(x+(-24+i*12)*s,y+(-160-(6 if i in(1,2,3) else 0))*s,9*s,FC[(i*2)%7]) for i in range(5)];[fl(x+a*s,y-150*s,13*s,c2) for a in(-44,44)]
girl(130,800,200,FC[2],FC[4],'#4a3426');girl(320,860,220,FC[1],FC[0],'#8a5a2c');girl(560,860,220,FC[3],FC[4],'#2b2b33');girl(770,800,200,FC[5],FC[1],'#4a3426')
# flower carpet on the street
[fl(20+i*36,884+(i%2)*8,17,FC[i%7]) for i in range(26)];[C(rnd(0,900),rnd(560,870),rnd(3,6),pick(['#ffa5cc','#fff','#f4b41a','#d9281c'])) for _ in range(60)]
