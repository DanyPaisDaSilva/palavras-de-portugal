start('gold',82,480)
GR='grass';SK=2
sun(450,250,56,'#fff8d8','#ffe9a0');pc(150,90,.8,'#fff5e6','#f7cfa8');pc(420,70,.6,'#fff5e6','#f7cfa8');pc(760,100,.75,'#fff5e6','#f7cfa8');birds((230,200,1.2),(270,226,1),(660,210,1.2),(700,190,.9))
ridge(380,16,'#c9b08a',3);[oak(x,430,rnd(.6,.85),i%3==0) for i,x in enumerate(range(20,900,74))]
ground(424,'#dcc58c','#b9935f')
for y in(450,500,560,640,740,840):tufts(0,900,y,y+40,30,('#b59a4a','#ecd98f','#a58f45'))
GC=['#b9ada0','#a89c8f','#c9beb0','#ada295','#beb2a2']
def men(x,y,w,h,lean=0,cup=False):
    """standing stone as in the photo: rounded like an egg, grey granite with pale and yellow lichen"""
    c=pick(('#a3a19f','#9a999b','#b0aca4','#a8a49d'));G(x,y,1,1,lean);E(w*.3,2,w*.75,w*.18,'#000','opacity=".18"')
    d=pick((f'M{-w*.44:.1f} 0Q{-w*.62:.1f} {-h*.42:.1f} {-w*.42:.1f} {-h*.76:.1f}Q{-w*.24:.1f} {-h:.1f} {w*.04:.1f} {-h:.1f}Q{w*.36:.1f} {-h*.98:.1f} {w*.46:.1f} {-h*.66:.1f}Q{w*.58:.1f} {-h*.3:.1f} {w*.42:.1f} 0Q0 {w*.12:.1f} {-w*.44:.1f} 0Z',f'M{-w*.42:.1f} 0Q{-w*.56:.1f} {-h*.3:.1f} {-w*.48:.1f} {-h*.6:.1f}Q{-w*.4:.1f} {-h*.96:.1f} {-w*.04:.1f} {-h:.1f}Q{w*.42:.1f} {-h*.96:.1f} {w*.5:.1f} {-h*.52:.1f}Q{w*.54:.1f} {-h*.2:.1f} {w*.4:.1f} 0Q0 {w*.12:.1f} {-w*.42:.1f} 0Z'))
    i=f'm{len(o)}';A(f'<clipPath id="{i}"><path d="{d}"/></clipPath>');P(d,c);A(f'<g clip-path="url(#{i})">');P(f'M{-w*.7:.1f} {w*.2:.1f}V{-h*1.1:.1f}H{-w*.14:.1f}Q{-w*.36:.1f} {-h*.5:.1f} {-w*.1:.1f} {w*.2:.1f}Z','#4a4c58','opacity=".28"');P(f'M{w*.1:.1f} {-h*1.1:.1f}Q{w*.42:.1f} {-h*.8:.1f} {w*.4:.1f} {-h*.4:.1f}L{w*.7:.1f} {-h*.4:.1f}V{-h*1.1:.1f}Z','#fff','opacity=".22"')
    for _ in range(int(7+w*h/700)):q=rnd(.035,.09)*min(w,90);E(rnd(-w*.5,w*.5),-rnd(0,h),q*1.3,q,pick(('#dcdeda','#c9cdc8','#e6e4d6','#d9bd62','#7f8086','#8a8b8f')),f'opacity="{rnd(.5,.9):.2f}"')
    Z()
    if cup and h>90:[C(a*w,b*h,w*.05,'#6f7076') for a,b in((-.14,-.74),(.06,-.68),(-.06,-.58))];L(f'M{-w*.1:.1f} {-h*.2:.1f}V{-h*.38:.1f}q0 {-h*.08:.1f} {w*.1:.1f} {-h*.08:.1f}t{w*.1:.1f} {h*.07:.1f}','#6f7076',w*.045)
    Z()
# ovals of standing stones, small ones far away
rows=[(470,20,30,14,210,690),(505,26,40,12,150,750),(560,34,56,9,90,800),(630,44,76,7,70,830)]
for y,w,h,n,x0,x1 in rows:
    for i in range(n):
        t=(i+.5)/n
        if abs(t-.5)<.14 and y>480:continue
        men(x0+(x1-x0)*t+rnd(-10,10),y+34*math.sin(t*3.14)*(-1 if y<540 else 1)*.5+rnd(-6,6),w*rnd(.85,1.2),h*rnd(.8,1.3),rnd(-8,8),i%4==0)
for a_ in [[1, 5, 1], [0, 2, 0], [0, 4, 1], [0, 3, 0], [0, 5, 0], [1, 2, 0], [1, 3, 0], [1, 4, 0], [1, 1, 0]]:deco(*a_)
pc(72,214,.62,'#fff5e6','#f7cfa8');birds((40,262,1.2),(84,280,1),(120,168,1))
men(496,548,46,66,3);rabbit(420,566,.8)
# big one in front with cup marks, archaeologist family, sheep
men(130,850,120,220,-4,True);men(790,860,130,200,5,True);men(300,820,84,130,3)
person(480,800,170,'#2c7fd0','#5a4a40','#b9b4ad',SKIN[1],arms=[('M-18 -110Q-46 -108 -58 -120',None)],hat='straw',beard='#d8d4cc');person(550,806,120,'#d9362b','#f4b41a','#4a3426',SKIN[0],arms=[(FWL,None)]);person(620,802,156,'#1b8a4b','#fff','#6b3f22',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],hat='straw');G(622,714,1);P('M-24 -14L0 -8L24 -14V14L0 20L-24 14Z','#fff');L('M0 -8V20M-18 -4l12 3M6 -1l12 -3','#8a929a',2);Z()
sheep(400,880,1.2);sheep(520,890,1.1,-1);sheep(680,880,1.15,-1);daisies(180,280,870,896,12,('#d9362b','#ff6a4a'));daisies(560,640,860,890,8)
