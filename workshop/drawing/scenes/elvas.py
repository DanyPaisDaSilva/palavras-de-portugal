start('blue',72,560)
GR='grass';SK=1
sun(110,86,38);skyfill(0,150,skip=(0,),seed=4)
ridge(560,14,'#9fb57a',3);R(0,560,900,60,'#a9bf6a');[cot(x,586,rnd(30,42),rnd(24,34),'#fff') for x in range(-10,900,40)]
# the aqueduct: four rows of round arches, tall buttresses round and square (from photos)
W=('#cda574','#a07a4e','#e6c698')
BX=[(-70,96),(56,100),(186,106),(322,112),(466,120),(620,128),(784,136)]
def top(x):return 268-(x/900)*110
P(f'M0 660V{top(0):.0f}L900 {top(900):.0f}V690H0Z',W[0]);pbricks([(0,660),(0,top(0)),(900,top(900)),(900,690)],W,240)
P(f'M0 {top(0)-8:.0f}L900 {top(900)-10:.0f}V{top(900)+6:.0f}L0 {top(0)+6:.0f}Z',W[2])
SKYC='#8fccec'
for i,(x,w) in enumerate(BX):
    y0=top(x+w/2)+18;H=640+i*6-y0
    for j,h in enumerate((.19,.22,.24,.3)):
        yy=y0+H*sum((.19,.22,.24,.3)[:j])+j*7;aw=w*.62;ax=x+w*.2;ah=H*h-10
        c=[SKYC,'#a5d6ee','#bfe2f0','#cfe6d6'][j]
        P(f'M{ax:.0f} {yy+ah:.0f}V{yy+aw/2:.0f}A{aw/2:.0f} {aw/2:.0f} 0 0 1 {ax+aw:.0f} {yy+aw/2:.0f}V{yy+ah:.0f}Z',c)
        P(f'M{ax:.0f} {yy+ah:.0f}V{yy+aw/2:.0f}A{aw/2:.0f} {aw/2:.0f} 0 0 1 {ax+aw*.3:.0f} {yy+aw*.05:.0f}Q{ax+aw*.14:.0f} {yy+aw*.3:.0f} {ax+aw*.14:.0f} {yy+aw*.6:.0f}V{yy+ah:.0f}Z',W[1]);L(f'M{ax:.0f} {yy+aw/2:.0f}A{aw/2:.0f} {aw/2:.0f} 0 0 1 {ax+aw:.0f} {yy+aw/2:.0f}',W[2],4)
        if j==3:[cot(ax+aw*.2+q*26,yy+ah-6,22,18,'#fff') for q in range(2)]
        if j==1 and i%2:birds((ax+aw*.6,yy+aw*.6,.6))
for i,(x,w) in enumerate(BX[1:]):
    y=top(x)+34;b=30+i*3;k=i%2;foot=668+i*6
    R(x-b/2+4,y,b,foot-y,W[0]);R(x-b/2+4,y,b*.34,foot-y,W[1]);R(x+b*.22+4,y,b*.28,foot-y,W[2],'opacity=".8"')
    for q in range(4):yy=y+(foot-y)*(.0+q*.27);R(x-b/2-2+4-q*2,yy,b+4+q*4,9,W[2]);R(x-b/2-2+4-q*2,yy+9,b+4+q*4,4,W[1])
    if k:P(f'M{x-b/2} {y}Q{x+4} {y-22} {x+b/2+8} {y}Z',W[2])
    bricks(x-b/2+10,y,b*.6,foot-y,14,W[1])
# road, olive trees, flock and visitors
GP('M0 650Q300 640 900 690V900H0Z','#8fae5a','#5f8f3f');P('M0 760Q360 700 900 760V806Q360 744 0 812Z','#d9c9a6');P('M0 806Q360 740 900 800V806Q360 748 0 812Z','#b09a72')
for x,y,s in((70,720,1.2),(230,700,.9),(560,704,1),(720,716,1.1),(860,726,1.2)):olive(x,y,s)
for i,(x,y) in enumerate(((330,850),(400,872),(470,846),(540,876),(620,856))):sheep(x,y,1.15,1 if i%3 else -1)
person(250,870,170,'#e8dcc0','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(FW,None)],hat='wide',vest='#6b4a30');L('M304 756L312 872','#8d5a36',6);dog(180,884,.85,'#4a3f3a','#2b2320')
person(720,836,140,'#2c7fd0','#e8dcc0','#4a3426',SKIN[0],arms=[(UPR,None)],hat='cap');person(776,842,132,'#e2618a','#8a5ad0','#c98a4a',SKIN[1],skirt=True,arms=[(HOLD,None)],hat='straw')
daisies(20,160,820,892,20,('#d9362b','#ff6a4a'),7);daisies(660,890,864,894,18,('#d9362b','#fff','#ffd23f'),6);stand(860,850,1,-1,long=True)
