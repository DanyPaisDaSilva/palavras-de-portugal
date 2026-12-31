start('blue',156,340)
GR='lake';SK=2
sun(140,96,42);skyfill(0,150,skip=(0,),seed=1);birds((620,190,1.2),(660,214,1));pc(330,210,.6)
# from photos of the real place: rocky granite mountains above woods, two long bridges on many pillars with flat arches, the round wooded hill on the point between them
r=random.Random(7)
P('M0 380V236L60 206L120 222L210 168L270 196L330 176L420 214L490 160L560 190L640 206L720 176L800 196L900 150V380Z','#8fa9b8')
for ps,c in((((60,206),(120,222),(150,270),(70,262)),'#b5c5cc'),(((210,168),(270,196),(260,250),(200,232)),'#b9c8ce'),(((210,168),(200,232),(140,262),(150,206)),'#7d99aa'),(((330,176),(420,214),(400,262),(340,240)),'#7d99aa'),(((490,160),(560,190),(560,246),(486,226)),'#b9c8ce'),(((490,160),(486,226),(430,250),(440,196)),'#7d99aa'),(((720,176),(800,196),(790,250),(716,240)),'#b5c5cc'),(((640,206),(720,176),(716,240),(660,250)),'#7d99aa'),(((900,150),(900,236),(830,240),(830,184)),'#b9c8ce')):poly(ps,c)
P('M0 390V270Q130 236 260 280T440 352V390Z','#5f9560');P('M900 390V262Q770 236 660 288T470 352V390Z','#55884f')
P('M330 390Q380 338 452 330Q530 336 590 390Z','#6f9583')
def slope(top,x0,x1,n):
    q=sorted((r.uniform(top(x)+8,372),x) for x in (r.uniform(x0,x1) for _ in range(n)))
    for y,x in q:
        s_=r.uniform(9,16);C(x,y,s_,r.choice(('#2f6a45','#3f7a4a','#2a5f42','#4a8a4f','#5a9a4b')));C(x+s_*.25,y-s_*.35,s_*.5,'#8fc06a','opacity=".45"')
slope(lambda x:262+max(0,x-190)*.36,0,430,210);slope(lambda x:262+max(0,720-x)*.36,480,900,210)
slope(lambda x:334+abs(x-455)*.2,350,570,70)
random.seed(5);[cot(x,y,30,24,w,'#d5562f') for x,y,w in((56,340,'#fff'),(96,352,'#fffaf0'),(150,346,'#ffe7b5'),(700,336,'#fff'),(744,350,'#fff'),(790,334,'#f8d3c5'),(826,350,'#fff'),(862,338,'#fffaf0'))]
sea(374,900,'#5fc0dc','#1a6aa5',56)
P('M0 372H900V379Q700 384 450 380T0 381Z','#e8dcbb')
# the point with its round wooded hill at the left, the wooded shore at the right, pale edge of the reservoir
P('M0 474Q80 452 180 452Q290 452 352 474Q300 508 210 512Q90 520 0 528Z','#e8dcbb');P('M0 468Q80 446 180 446Q290 448 342 470Q290 498 206 502Q90 510 0 516Z','#6fa04a')
P('M900 440Q800 424 700 440T560 474Q700 496 800 492T900 506Z','#e8dcbb');P('M900 434Q800 418 700 434T572 468Q700 488 800 484T900 496Z','#6fa04a')
def hill(cx,by,a,h,n):
    q=sorted((r.uniform(by-h*math.sqrt(max(0,1-((x-cx)/a)**2)),by),x) for x in (r.uniform(cx-a,cx+a) for _ in range(n)))
    for y,x in q:s_=r.uniform(9,15);C(x,y,s_,r.choice(('#214d38','#2a5a42','#336a4b','#2f6a3f')));C(x+s_*.25,y-s_*.35,s_*.5,'#6fae6f','opacity=".55"')
hill(150,484,120,86,150);hill(760,470,130,72,150)
random.seed(9);[cot(x,y,30,22,'#fff','#d5562f') for x,y in((20,496),(254,488),(612,478),(866,486))]
def bridge(x0,y0,x1,y1,n,w0,w1,h0,h1):
    f=lambda t:(x0+(x1-x0)*t,y0+(y1-y0)*t)
    for i in range(1,n):
        t=i/n;x,y=f(t);w=w0+(w1-w0)*t;h=h0+(h1-h0)*t;R(x-w/2,y,w,h,'#e2dccd');R(x-w/2,y,w*.4,h,'#a59d8d');R(x-w*.8,y+h-4,w*1.6,6,'#c9c0ae');P(f'M{x-w/2} {y+h+4}h{w}l3 {h*.6}h{-w}Z','#e4f7fb','opacity=".35"')
    for i in range(n):
        (a,b),(c,d)=f(i/n),f((i+1)/n);q=(h0+(h1-h0)*(i+.5)/n)*.34;P(f'M{a} {b+2}L{c} {d+2}V{d+q+4}Q{(a+c)/2} {(b+d)/2+q*.25} {a} {b+q+4}Z','#cfc8b8')
    v=(w0+w1)*.28;P(f'M{x0} {y0-v}L{x1} {y1-v}V{y1+v*.7}L{x0} {y0+v*.7}Z','#f6f2e8');L(f'M{x0} {y0-v}L{x1} {y1-v}','#b9b09e',2.4)
bridge(338,466,584,460,8,8,8,34,34);bridge(-8,574,212,498,5,17,9,52,34)
for x,y,c in((400,456,'#d9281c'),(470,454,'#f4b41a'),(536,453,'#2c7fd0')):R(x,y-5,19,9,c,'rx="3"');R(x+4,y-9,10,6,'#41608a','rx="2"')
# speed boat with a skier, canoes, pedal boat, jet
G(470,600,1.25);P('M-96 -20H60Q92 -20 108 -34Q100 12 70 16H-80Q-94 8 -96 -20Z','#fff');P('M-96 -8H100Q92 12 70 16H-80Q-94 8 -96 -8Z','#d9281c');P('M-10 -20L6 -48H40L58 -20Z','#8fd3f0');R(-90,-30,14,16,'#2b2b33');Z();bust(440,580,120,'#2c7fd0',hat='cap',skin=SKIN[1],arms=[(FW,None)]);bust(396,580,116,'#f4b41a',hat='straw',skin=SKIN[0],arms=[(UP,None)]);G(470,600,1.25);P('M-96 -20H60Q92 -20 108 -34L104 -14H-94Z','#fff');P('M-110 18Q0 6 120 18Q160 30 190 40Q60 26 -110 30Z','#fff','opacity=".85"');Z()
L('M352 582L262 574','#5a4a40',2.4);G(236,632,.95);P('M-34 0Q0 10 40 -8L44 0Q4 20 -36 8Z','#f08a1c');L('M-2 -4L8 -36L-10 -62','#d9281c',10);L('M8 -36L18 -4','#d9281c',10);L('M-10 -62L20 -66','%s'%SKIN[0],7);C(-14,-78,11,SKIN[0]);P('M-26 -78Q-24 -94 -8 -90Q-14 -82 -26 -78Z','#4a3426');P('M-60 8Q-20 -4 -36 10Q-60 20 -90 14Z','#fff');Z()
def can(x,y,s,c,ps,f=1):
    P(f'M{x-90*s} {y-12*s}Q{x} {y+22*s} {x+90*s} {y-12*s}Q{x+60*s} {y+20*s} {x} {y+20*s}T{x-90*s} {y-12*s}Z',c)
    for a,t,h in ps:bust(x+a*s,y+2*s,100*s,t,hat=h,skin=SKIN[abs(a)%3],arms=[(FW,None)]);L(f'M{x+(a-26)*s} {y-52*s}L{x+(a+42)*s} {y+16*s}','#c98a4a',5*s);E(x+(a+44)*s,y+18*s,7*s,13*s,'#c98a4a')
    P(f'M{x-90*s} {y-12*s}Q{x} {y+6*s} {x+90*s} {y-12*s}Q{x+60*s} {y+20*s} {x} {y+20*s}T{x-90*s} {y-12*s}Z',c);E(x,y+20*s,84*s,6*s,'#e4f7fb','opacity=".8"')
can(740,560,.95,'#1b8a4b',((-36,'#d9281c','cap'),(30,'#f4b41a','straw')));can(720,730,1.2,'#f4b41a',((-36,'#8a5ad0','straw'),(30,'#2c7fd0',None)))
# marina jetty in front with boats, pilot in a cap, people, ducks
R(0,800,420,20,'#c98a55');R(0,820,420,8,'#8a5230');[R(x,824,12,60,'#7a4a2c') for x in range(20,420,90)];[L(f'M{x} 800v20','#8a5230',2) for x in range(26,420,28)]
person(90,808,160,'#fff','#2c4f8a','#b9b4ad',SKIN[1],arms=[(UPR,None),(HIP,None)],hat='cap',beard='#d8d4cc');person(180,810,150,'#e2618a','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(UP,None)],hat='straw');person(260,812,104,'#1b8a4b','#d9281c','#4a3426',SKIN[2],arms=[(UPR,None)]);dog(340,804,.8)
rowboat(560,850,1.3,'#d9281c','#fff');rowboat(330,880,1,'#2c7fd0','#f4d03a',-1);duck(760,850,1.2);duck(840,870,1.2,-1);duck(820,800,.9);fish(690,872,.7);sail(332,570,.5,'#f4b41a');sail(470,540,.36);sail(850,640,.01)
