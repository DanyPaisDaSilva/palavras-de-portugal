# the summer picture of the Portas de Rodao, corrected from the photo (rodao-outono.png): pale grey quartzite instead of brown rock, rounded dome at the left and long flat-topped cliff with dark woods at the right, castle tower on the same bank as the railway
start('blue',63,520)
GR='lake';SK=3
def crag(d,box,base,cs,n,s0=20,s1=46,ang=-20,j=18,seed=1,crack="#3f3c3e",flat=(.5,.85)):
    """a rock wall: the outline d filled with tilted slabs that catch the light on their upper side"""
    r=random.Random(seed);k=len(o);P(d,base);A(f'<clipPath id="r{k}"><path d="{d}"/></clipPath><g clip-path="url(#r{k})">');x0,y0,x1,y1=box
    ps=sorted(((r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)),key=lambda p:p[1])
    for x,y in ps:
        w=r.uniform(s0,s1);h=w*r.uniform(*flat);c=r.choice(cs);q=[r.uniform(.8,1.2) for _ in range(6)];G(x,y,1,1,(ang(x,y) if callable(ang) else ang)+r.uniform(-j,j))
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}Z',c)
        P(f'M{-w*.55*q[0]:.0f} {h*.1:.0f}L{-w*.3*q[1]:.0f} {-h*.55:.0f}L{w*.25*q[2]:.0f} {-h*.62:.0f}L{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.2:.0f} {-h*.22:.0f}L{-w*.2:.0f} {-h*.14:.0f}Z','#fff','opacity=".26"')
        P(f'M{w*.58*q[3]:.0f} {-h*.05:.0f}L{w*.36*q[4]:.0f} {h*.5:.0f}L{-w*.36*q[5]:.0f} {h*.55:.0f}L{w*.1:.0f} {h*.3:.0f}Z',crack,'opacity=".32"');Z()
    Z()
def heron(x,y,s,f=1):
    G(x,y,s,f);L('M-6 -44V0M8 -44V0','#8a7a4a',3.4);L('M-6 0l9 0M8 0l9 0','#8a7a4a',3);P('M-44 -44Q-20 -80 14 -74L24 -58Q8 -38 -18 -42Z','#c3ccd3');P('M-50 -40Q-18 -78 6 -66Q-6 -46 -50 -40Z','#7f8f9e');P('M-50 -40Q-34 -56 -20 -58Q-26 -44 -50 -40Z','#3f4a57');L('M17 -68Q6 -88 20 -96T24 -116','#d5dce1',9);L('M20 -68Q12 -86 22 -94','#6a7886',1.8,'stroke-dasharray="4 4"');E(27,-118,10,7.5,'#eef1f3');P('M32 -123L68 -116L33 -113Z','#e0a02f');P('M20 -122Q28 -129 34 -122Q14 -122 2 -112Q8 -122 20 -122Z','#2b3340');C(30,-119,1.9,'#111');Z()
sun(450,140,46);pc(250,90,.7);pc(660,80,.75);pc(840,190,.6);pc(70,190,.6)
ridge(478,10,'#8fb8c9',2);ridge(505,8,'#7fae8a',5)
# left bank: slope with woods, then the rounded dome of pale quartzite with the railway tunnel
P('M0 214L40 200L110 206L180 222L240 250L300 330L360 470L400 560H0Z','#6f9a4a')
crag('M96 330L104 262L130 228L172 206L216 200L256 214L290 246L318 290L340 344L358 404L376 470L396 560H300L230 520L150 430Z',(96,200,396,560),'#b5b0a4',('#cfcabd','#bfb9ac','#ddd8ca','#a8a298','#d3b999','#c9a88a'),210,26,54,-74,14,5,'#55504c')
crag('M-4 250L26 236L52 262L62 320L40 372L-4 380Z',(-4,236,62,380),'#a39c90',('#b8b2a6','#958e84','#c9c3b5','#a8937a'),30,24,42,-64,14,4)
P('M0 380Q90 390 160 440Q250 510 320 560H0Z','#6f9a4a')
# right bank: long flat-topped cliff with dark woods at its foot
crag('M506 560L516 500L540 440L566 384L594 330L628 286L670 254L724 236L790 230L850 236L904 250V460L820 462L740 490L660 530L620 560Z',(506,230,904,560),'#aca79c',('#c6c1b4','#b5b0a4','#d6d1c3','#9e988e','#cdb090','#a5a096'),290,26,56,-70,14,6,'#4f4b48')
P('M566 384L540 440L516 500L506 560H530L548 500L576 420Z','#3f434c','opacity=".5"');P('M600 560Q680 510 760 484Q830 456 904 452V560Z','#5f8f45')
for x,y,r in((30,420,26),(84,440,28),(140,470,28),(196,506,26),(40,480,30),(100,506,30),(20,540,26),(160,540,28),(244,540,24),(84,230,14),(60,216,12),(130,226,12),(200,200,12),(236,204,11),(276,236,11),(306,276,10),(330,330,10),(150,300,11),(236,300,12),(270,400,12),(340,440,12)):bush(x,y,r,'#3f6f3c','#5d8f4a','#8db565')
for x,y,r in((640,540,24),(690,520,26),(744,504,26),(800,486,26),(856,474,28),(900,480,26),(720,548,24),(776,536,26),(836,524,28),(890,536,28),(584,352,11),(616,300,12),(660,262,13),(706,240,12),(752,232,13),(800,230,12),(850,236,13),(640,360,12),(700,320,12),(790,300,13),(860,330,13),(580,460,12),(650,450,12),(740,400,12),(830,400,12)):bush(x,y,r,'#2f5f3f','#467a48','#6a9a5a')
sea(560,900,'#7cc6dc','#1f6a8c',50);P('M370 562H540L600 900H300Z','#d8f1f7','opacity=".3"')
[R(x,570+i*16,130-i*14,8,'#b58a5e',f'opacity="{.45-i*.07:.2f}" rx="4"') for i in range(6) for x in(110+i*10,640+i*4)]
def vult(x,y,s,f=1,r=0):G(x,y,s,f,r);P('M0 0Q-34 -26 -84 -18L-104 -6L-86 -4L-100 8L-80 6L-88 18Q-50 10 -14 14Z','#7a5a3c');P('M0 0Q34 -26 84 -18L104 -6L86 -4L100 8L80 6L88 18Q50 10 14 14Z','#8d6a48');P('M-84 -18L-104 -6L-86 -4L-100 8L-80 6L-88 18Q-70 12 -60 0ZM84 -18L104 -6L86 -4L100 8L80 6L88 18Q70 12 60 0Z','#3a2a20');E(0,4,13,22,'#6b4a30');P('M-9 22L0 40L9 22Z','#3a2a20');C(0,-18,7,'#f0e4d0');P('M-3 -22L0 -32L3 -22Z','#5a5a60');E(0,-10,10,5,'#fff');Z()
vult(330,110,.8,1,-10);vult(560,230,1,1,12);vult(420,330,.6,1,-6);vult(150,100,.9,1,8);vult(760,90,.75,1,-14);birds((470,420,1),(440,440,.8))
# little castle and train line
CW=('#c9b48f','#97825f','#e2d2b0')
G(-770,-2);P('M768 212V194L780 188L798 196V214Z',CW[1]);P('M864 214V192L884 198L900 190V220Z',CW[1])
P('M804 214V136H862V214Z',CW[0]);P('M804 214V136H820V214Z',CW[1]);bricks(822,140,38,72,16,CW[1],.75);[R(802+i*17,126,11,12,CW[0]) for i in range(4)]
R(832,150,13,18,'#3a2a24');round_arch(829,182,15,32,'#3a2a24');Z()
P('M300 562V540a16 18 0 0 1 32 0V562Z','#2b2624');L('M298 562V540a18 20 0 0 1 36 0V562','#ddd8ca',5)
R(0,560,316,9,'#8a7a66');[R(20+i*52,542,44,18,('#d9362b','#fff6e2')[i%2],'rx="4"') for i in range(5)];[R(28+i*52,546,28,8,'#41608a') for i in range(5)]
# heron, tourist boat, olive tree and people in front
rowboat(560,720,1.6,'#fff','#1b8a4b',cabin=False);R(500,660,120,8,'#1b8a4b');[R(x,664,5,46,'#fff') for x in(504,556,610)];[bust(x,702,86,c,'#2d3340',hh,SKIN[i%3],hat=ht) for i,(x,c,hh,ht) in enumerate(((520,'#e2618a','#4a3426',None),(558,'#f4b41a','#c98a4a','straw'),(596,'#2c7fd0','#2b2b33',None)))]
GP('M0 900V760Q140 740 260 800T420 900Z','#8fae5a','#5f8f3f');olive(90,830,1.5);person(230,860,150,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[('M-18 -110Q-36 -120 -14 -133',None),('M18 -110Q36 -120 14 -133',None)],hat='straw');G(232,730,1);R(-16,-8,14,18,'#2b2b33','rx="3"');R(2,-8,14,18,'#2b2b33','rx="3"');Z();daisies(130,340,866,894,18)
heron(730,862,1.15,-1);duck(480,850,1.2);duck(812,706,1.05);duck(858,734,1.05,-1);[L(f'M{x} 900Q{x+4} 850 {x-10+i%3*8} {800+i%4*14}','#4a8a3a',4) for i,x in enumerate(range(800,900,9))];R(816,790,8,34,'#7a4a2c','rx="4"');R(860,784,8,34,'#7a4a2c','rx="4"')
