start('blue',141,420)
GR='floor';SK=2
sun(120,100,42);skyfill(0,150,skip=(0,2,3),seed=3);birds((200,210,1.1),(240,234,.9),(760,200,1.1))
# city, river mouth with the iron bridge, beaches and the sea far below
R(0,330,900,120,'#4fa8d0');ripples(340,390,14);P('M0 430V390Q140 376 300 400L380 470H0Z','#f4e2b5');P('M900 430V384Q760 380 640 410L560 470H900Z','#8fb87a');town(lambda x:416,640,900,434,470,16,wall=['#fff','#ffe7b5'],roof='#d5623f',w0=22,w1=34,h0=20,h1=28);town(lambda x:424,0,250,440,470,16,wall=['#fff','#f8d3c5'],roof='#d5623f',w0=22,w1=34,h0=20,h1=28);sail(720,372,.25);sail(180,366,.22,'#f4b41a')
R(0,466,900,200,'#5f9a4f');forest(500,60,20,38,('#2f6a3a','#4a8f45','#3f7f40','#6fae4f'),34)
W=('#d3ccbd','#aaa190','#ebe6da');WD='#7d7567'
def dome(x,y,r,tiers=1):P(f'M{x-r} {y}Q{x-r} {y-r*1.15} {x} {y-r*1.25}Q{x+r} {y-r*1.15} {x+r} {y}Z',W[0]);P(f'M{x-r} {y}Q{x-r} {y-r*1.15} {x} {y-r*1.25}Q{x-r*.4} {y-r*1.05} {x-r*.36} {y}Z',W[1]);[L(f'M{x-r*.97+i*r*.02} {y-r*.22*(i+1)}Q{x} {y-r*.12*(i+1)} {x+r*.97-i*r*.02} {y-r*.22*(i+1)}',W[1],2) for i in range(3)]
def lan(x,y,w,h,n):
    """a ring of little columns"""
    R(x-w,y-h,2*w,h,W[0]);R(x-w,y-h,w*.6,h,W[1]);[round_arch(x-w+(i+.24)*2*w/n,y-h*.82,2*w/n*.52,h*.8,WD) for i in range(n)];R(x-w-5,y-h-6,2*w+10,8,W[2]);R(x-w-4,y-3,2*w+8,6,W[2])
# big stepped dome in the middle, four corner towers with small domes, giant arch with the rose window (from photos)
lan(450,300,104,52,9);dome(450,244,92);lan(450,142,34,38,5);dome(450,100,32);lan(450,64,10,16,2);P('M438 46L450 24L462 46Z',W[0]);cross(450,26,.7,'#6b6458')
R(300,300,300,330,W[0])
def tor(x):
    R(x-52,330,104,310,W[0]);R(x-52,330,34,310,W[1]);[L(f'M{x-52} {y}H{x+52}',W[1],3) for y in(420,510)];[L(f'M{x-52} {y+3}H{x+52}',W[2],2) for y in(420,510)];round_arch(x-14,440,32,60,WD);round_arch(x-14,540,32,70,WD)
    lan(x,330,46,50,4);dome(x,276,40);lan(x,228,11,16,2);P(f'M{x-13} 208L{x} 188L{x+13} 208Z',W[0]);[P(f'M{a-9} 332V316L{a} 296L{a+9} 316V332Z',W[2]) for a in(x-52,x+52)]
tor(276);tor(624)
R(330,336,240,300,W[0]);P('M332 640V460A118 118 0 0 1 568 460V640Z',W[1]);P('M346 640V462A104 104 0 0 1 554 462V640Z',W[2]);P('M360 640V464A90 90 0 0 1 540 464V640Z',W[0])
C(450,452,72,W[1]);C(450,452,66,'#3f5f8a');[(L(f'M450 452L{450+64*math.cos(a):.0f} {452+64*math.sin(a):.0f}',W[2],4),C(450+48*math.cos(a+.2),452+48*math.sin(a+.2),9,pick(['#d9281c','#f4b41a','#2c7fd0','#8a5ad0','#1b8a4b']))) for a in[i*.3927 for i in range(16)]];C(450,452,66,'none',f'stroke="{W[2]}" stroke-width="5"');C(450,452,32,W[2]);C(450,452,27,'#f4b41a');C(450,452,12,'#d9281c')
R(352,534,196,8,W[2]);[(R(x-w/2-8,640-h-10,w+16,h+10,W[2]),round_arch(x-w/2,640-h,w,h,'#5a3d2c')) for x,w,h in((390,26,62),(450,40,82),(510,26,62))]
P('M330 340L450 306L570 340Z',W[0]);L('M326 342L450 306L574 342',W[2],7);[P(f'M{a-7} 336V318L{a} 300L{a+7} 318V336Z',W[2]) for a in(338,562)]
# wide stairs, cypress, people with a kite
ground(636,'#e8dcc4','#c9b996');[ (P(f'M{250-i*24} {640+i*24}H{650+i*24}L{656+i*24} {664+i*24}H{244-i*24}Z',('#e4dcca','#cfc6b2')[i%2]),L(f'M{250-i*24} {641+i*24}H{650+i*24}',W[2],3)) for i in range(8)]
[cyp(x,y,h) for x,y,h in((70,690,170),(140,680,140),(830,690,170),(760,680,140))];[bush(x,y,24,'#2f6a3a','#4a8f45','#7dbb52') for x,y in((30,720),(180,700),(720,700),(880,720))]
[pot(x,y,1.2,c) for x,y,c in((130,770,('#d9362b','#ff8a7a')),(780,770,('#d9362b','#ff8a7a')))]
person(380,800,150,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');person(440,806,146,'#2c7fd0','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(HOLD,None)],hat='straw');person(560,850,170,'#1b8a4b','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(UP,None),(HIP,None)]);person(630,856,112,'#f4b41a','#5a4a40','#4a3426',SKIN[2],arms=[(UPR,None)]);dog(250,870,1);pigeon(320,882,1.1);pigeon(470,884,1.1,-1);pigeon(730,880,1.1)
