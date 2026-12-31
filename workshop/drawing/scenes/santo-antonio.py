start('night',46,560)
GR='night'
stars(40,200);fireworks(140,90,60,'#ffd23f');fireworks(760,80,66,'#ff6a9a');fireworks(470,60,44,'#7fe0ff')
def hs(x,w,h,c,n=2,sh=None):house(x,620,w,h,c,n=n,rows=3,door=1,sh=sh,g='#ffd76a')
hs(-20,170,370,'#f0d49a',2,'#2f7a52');hs(150,130,310,'#f0b9a0',2);hs(280,120,260,'#e8ecf4',2,'#2c5fb8');hs(620,140,300,'#f7e0b0',2);hs(760,170,380,'#e8b9a8',2,'#1b6a45')
P('M400 620V420Q510 330 620 420V620Z','#3a3f7a');town(lambda x:430,400,620,470,600,34,w0=36,w1=52,lit=.7)
for a,b,c_,d,g in((-10,200,460,210,40),(440,210,910,190,40),(-10,330,460,340,36),(440,340,910,320,36)):bunting(a,b,c_,d,g,15)
def lan(x0,y0,x1,y1,g,n):
    L(f'M{x0} {y0}Q{(x0+x1)/2} {(y0+y1)/2+g*2} {x1} {y1}','#c9b89a',2)
    for i in range(n):t=(i+.5)/n;x=(1-t)**2*x0+2*t*(1-t)*(x0+x1)/2+t*t*x1;y=(1-t)**2*y0+2*t*(1-t)*((y0+y1)/2+g*2)+t*t*y1;C(x,y+34,36,'#ffe9a0','opacity=".16"');lantern(x,y+36,1.05,['#ff6a5a','#f4b41a','#4fc36a','#4fb3e8','#f07ac4'][i%5])
lan(-10,250,910,250,44,8);lan(-10,400,910,390,30,6)
R(0,600,900,300,'#4a4260');calcada(610,900,'#8f88a0','#4a4260')
# grill with sardines
G(210,800,1);R(-130,-60,260,40,'#2b2b33','rx="6"');R(-120,-54,240,22,'#ff7a1c');[C(-110+i*17,-44+rnd(-5,5),9,pick(['#ff9a2c','#ffd23f','#e8481c'])) for i in range(14)];R(-136,-68,272,8,'#8a929a');[R(x,-20,10,90,'#2b2b33') for x in(-118,108)];[L(f'M{-130+i*13} -72H{-124+i*13}','#8a929a',3) for i in range(20)];Z()
for i in range(6):fish(118+i*37,718,.5,'#a9bcc8','#6f8a9a',1,-80)
for x in(150,210,270):L(f'M{x} 700q-16 -26 0 -50t0 -50','#fff',9,'opacity=".25"')
person(90,850,230,'#fff','#2d3340','#4a3426',SKIN[1],arms=[(HIP,None),('M18 -110Q40 -96 52 -84',None)],apron='#d9362b',hat='cap');L('M168 720L216 700','#8a929a',6)
# stall with manjericos and sangria
G(720,800,1);R(-130,-80,270,84,'#8d5a36');[R(-130+i*34,-80,3,84,'#6b3f28') for i in range(8)];R(-140,-92,290,14,'#a5703f');P('M-150 -270H160L140 -210H-130Z','#d9362b');[P(f'M{-150+i*52} -270h26l-3 60h-26Z','#fff') for i in range(6)];[P(f'M{-132+i*30.5} -211h30l-15 18Z','#fff' if i%2 else '#d9362b') for i in range(9)];[R(x,-210,8,130,'#a5703f') for x in(-126,126)];Z()
for x,c in((620,'#d9362b'),(690,'#f4b41a'),(760,'#2c7fd0')):
    P(f'M{x-24} 676H{x+24}L{x+17} 710H{x-17}Z','#c5684a');bush(x,660,25,'#3f8b3a','#6fb04a','#a5d060');L(f'M{x+4} 650V604','#8d5a36',3);P(f'M{x+4} 604h30l-8 9l8 9h-30Z',c);C(x-8,632,9,c);C(x-14,628,7,c);C(x-3,628,7,c)
wine(830,710,.62,'#2f4f33')
person(800,880,200,'#e2618a','#8a5ad0','#b9b4ad',SKIN[0],skirt=True,arms=[(UP,None)],apron='#fff',bun=True)
# dancing couple and child
person(430,840,200,'#2c7fd0','#e8dcc0','#4a3426',SKIN[1],arms=[(UP,None),('M18 -110Q38 -104 56 -110',None)],hat='straw');person(520,844,196,'#f4b41a','#d9362b','#6b3f22',SKIN[0],skirt=True,arms=[('M-18 -110Q-38 -104 -44 -108',None),(UPR,None)])
person(610,880,130,'#1b8a4b','#f4b41a','#4a3426',SKIN[2],arms=[(UPR,None)]);G(646,752,1);L('M0 0V-30','#c9b89a',3);lantern(0,-56,.9,'#ff6a5a');Z()
for x,y in((350,640),(560,630),(300,600)):L(f'M{x} {y}v-26l16 -6v26','#ffd76a',4);E(x-5,y,7,5,'#ffd76a');E(x+11,y-6,7,5,'#ffd76a')
dog(320,890,.9)
