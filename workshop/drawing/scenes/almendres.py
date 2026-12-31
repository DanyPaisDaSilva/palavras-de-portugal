start('gold',82,480)
GR='grass';SK=2
sun(450,250,56,'#fff8d8','#ffe9a0');pc(150,90,.8,'#fff5e6','#f7cfa8');pc(420,70,.6,'#fff5e6','#f7cfa8');pc(760,100,.75,'#fff5e6','#f7cfa8');birds((230,200,1.2),(270,226,1),(660,210,1.2),(700,190,.9))
ridge(380,16,'#c9b08a',3);[oak(x,430,rnd(.6,.85),i%3==0) for i,x in enumerate(range(20,900,74))]
ground(424,'#c9c25a','#8fa045')
for y in(450,500,560,640,740,840):tufts(0,900,y,y+40,30,('#a5982c','#dcd07a','#7f9a3a'))
GC=['#b9ada0','#a89c8f','#c9beb0','#ada295','#beb2a2']
def men(x,y,w,h,lean=0,cup=False):
    c=pick(GC);G(x,y,1,1,lean);E(w*.3,2,w*.75,w*.18,'#000','opacity=".18"');P(f'M{-w*.5} 0Q{-w*.62} {-h*.55} {-w*.36} {-h*.88}Q0 {-h*1.1} {w*.38} {-h*.86}Q{w*.6} {-h*.5} {w*.48} 0Q0 {w*.12} {-w*.5} 0Z',c);P(f'M{-w*.5} 0Q{-w*.62} {-h*.55} {-w*.36} {-h*.88}Q{-w*.12} {-h*.6} {-w*.16} {w*.05}Z','#000','opacity=".2"');P(f'M0 {-h*.96}Q{w*.3} {-h*.95} {w*.4} {-h*.7}Q{w*.2} {-h*.84} 0 {-h*.96}Z','#fff','opacity=".3"')
    for _ in range(4):E(rnd(-w*.2,w*.3),-rnd(h*.15,h*.8),rnd(3,7),rnd(2,4),pick(['#8fa05a','#e0b84a']),'opacity=".8"')
    if cup:[C(a*w,b*h,w*.07,'#7f7468') for a,b in((.05,-.7),(.2,-.55),(-.02,-.45))];L(f'M{-w*.05} {-h*.3}q{w*.15} {-h*.06} {w*.3} 0','#7f7468',3)
    Z()
# ovals of standing stones, small ones far away
rows=[(470,20,30,14,210,690),(505,26,40,12,150,750),(560,34,56,9,90,800),(630,44,76,7,70,830)]
for y,w,h,n,x0,x1 in rows:
    for i in range(n):
        t=(i+.5)/n
        if abs(t-.5)<.14 and y>480:continue
        men(x0+(x1-x0)*t+rnd(-10,10),y+34*math.sin(t*3.14)*(-1 if y<540 else 1)*.5+rnd(-6,6),w*rnd(.85,1.2),h*rnd(.8,1.3),rnd(-8,8),i%4==0)
# big one in front with cup marks, archaeologist family, sheep
men(130,850,120,220,-4,True);men(790,860,130,200,5,True);men(300,820,84,130,3)
person(480,800,170,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-46 -108 -58 -120',None)],hat='straw',beard='#d8d4cc');person(550,806,120,'#d9362b','#f4b41a','#4a3426',SKIN[0],arms=[(FWL,None)]);person(620,802,156,'#1b8a4b','#fff','#6b3f22',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],hat='straw');G(622,714,1);P('M-24 -14L0 -8L24 -14V14L0 20L-24 14Z','#fff');L('M0 -8V20M-18 -4l12 3M6 -1l12 -3','#8a929a',2);Z()
sheep(400,880,1.2);sheep(520,890,1.1,-1);sheep(680,880,1.15,-1);daisies(180,280,870,896,12,('#d9362b','#ff6a4a'));daisies(560,640,860,890,8)
