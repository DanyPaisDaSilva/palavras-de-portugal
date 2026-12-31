start('blue',191,560)
GR='floor';SK=2
sun(110,100,42);skyfill(0,150,skip=(0,2,3),seed=4);birds((230,190,1.1),(700,170,1.1),(740,194,.9))
S=('#b9ad9b','#8c8170','#d8cebd');D='#4a4038'
ridge(470,14,'#8fa9b5',3);town(lambda x:470,-10,120,480,540,20,wall=['#fff'],roof='#c9502f');town(lambda x:470,800,910,480,540,20,wall=['#fff'],roof='#c9502f')
def pin2(x,y,h,w=7):
    """a carved Gothic spike"""
    P(f'M{x-w} {y}V{y-h*.4}H{x+w}V{y}Z',S[0]);P(f'M{x-w} {y}V{y-h*.4}H{x-w*.2}V{y}Z',S[1]);P(f'M{x-w*1.3} {y-h*.4}L{x} {y-h}L{x+w*1.3} {y-h*.4}Z',S[2]);P(f'M{x-w*1.3} {y-h*.4}L{x} {y-h}V{y-h*.4}Z',S[0]);[C(x+a*w*(1-t),y-h*(.4+.6*t),2.2,S[1]) for t in(.25,.5,.75) for a in(-1,1)]
def blk(x0,x1,y0,y1,n):R(x0,y0,x1-x0,y1-y0,S[0]);bricks(x0+4,y0+4,x1-x0-8,y1-y0-8,n,'#9a8f7e')
def crest(x0,x1,y):
    n=int((x1-x0)/15);[P(f'M{x0+i*15+1.5} {y}v-9q5.5 -9 11 0v9Z',S[2]) for i in range(n)];R(x0-3,y-2,x1-x0+6,6,S[2])
# side view like in the photos: choir on the left, tall crossing with the Gothic door in the middle, nave with flying arches, eight-sided bell tower on the right
blk(110,330,300,600,70);crest(110,330,300);R(110,300,60,300,S[1],'opacity=".5"');[pin2(x,302,86) for x in(116,172,228,284)];blk(150,320,430,610,40);crest(150,320,430);[pin2(x,432,60,6) for x in(156,216,276)];[round_arch(x,340,24,60,D) for x in(130,190,250)];[round_arch(x,480,22,58,D) for x in(184,244)]
blk(516,730,330,600,70);crest(516,730,330)
for x in(560,614,668):
    P(f'M{x} 340Q{x+4} 420 {x+44} 452V436Q{x+16} 410 {x+14} 340Z',S[2]) if 0 else None;round_arch(x-10,356,24,54,D)
blk(520,730,450,610,44);crest(520,730,450);[(pin2(x,452,96,7),L(f'M{x-2} 392Q{x-26} 372 {x-30} 346',S[2],8)) for x in(556,610,664,716)];[round_arch(x,500,22,54,D) for x in(574,628,680)]
# crossing front
blk(330,516,190,620,110);R(330,190,40,430,S[1],'opacity=".45"');crest(330,516,190);[pin2(x,194,118,10) for x in(338,508)];[pin2(x,190,82,8) for x in(398,450)];[ (R(x-9,190,18,430,S[2]),R(x-9,190,6,430,S[1])) for x in(338,508)]
P('M390 340V262Q390 236 423 222Q456 236 456 262V340Z',S[2]);P('M398 340V264Q398 244 423 232Q448 244 448 264V340Z',D);L('M423 236V340M398 290H448',S[2],3.4)
P('M364 620V500L423 400L482 500V620Z',S[2]);P('M378 620V512Q380 466 423 436Q466 466 468 512V620Z',S[1]);P('M388 620V518Q390 478 423 452Q456 478 458 518V620Z',S[0]);P('M398 620V524Q400 490 423 468Q446 490 448 524V620Z','#5a3420');L('M423 470V620','#3a2114',3);pin2(423,404,44,5);[C(410+i*26,560,2.6,'#e8b53a') for i in(0,1)]
# bell tower with eight sides
P('M728 620V250L748 236H812L832 250V620Z',S[0]);P('M728 620V250L748 236V620Z',S[1]);P('M812 620V236L832 250V620Z',S[2]);bricks(752,244,56,370,44,'#9a8f7e');[P(f'M724 {y}L746 {y-12}H814L836 {y}V{y+9}L814 {y-3}H746L724 {y+9}Z',S[2]) for y in(256,340,470)];round_arch(762,264,36,62,D);P('M780 284q14 8 14 32h-28q0 -24 14 -32Z','#c9982c');P('M730 250V232L738 224L746 232V240ZM752 238V218L760 210L768 218V238ZM790 238V218L798 210L806 218V238ZM814 242V232L822 224L830 232V250Z',S[2]);[round_arch(772,y,14,36,D) for y in(390,520)]
# square: stairs, geraniums, statue, people
for i in range(5):R(330-i*16,616+i*12,186+i*32,12,('#e2dacb','#c5baa8')[i%2]);R(330-i*16,616+i*12,186+i*32,3,'#f0e9dc')
ground(674,'#ddd3c2','#b5a992');R(0,606,330,70,'#ddd3c2');R(516,606,384,70,'#ddd3c2');[L(f'M0 {y}H900','#c6baa6',3) for y in(690,716,752,800,860)];[L(f'M{450+i*90} 676L{450+i*240} 900','#c6baa6',2.4) for i in range(-6,7)]
G(680,770,1.05);R(-34,-60,68,60,S[0]);R(-40,-66,80,9,S[2]);R(-40,-6,80,8,S[1]);C0,C1='#5f7066','#46554c';P('M-22 -66L-15 -140H15L22 -66Z',C0);P('M-22 -66L-15 -140H-4L-8 -66Z',C1);C(0,-154,13,C0);P('M-13 -160L-15 -176L-6 -168L0 -178L6 -168L15 -176L13 -160Z','#8a9a90');L('M12 -132L30 -110V-150',C0,7);L('M30 -160V-68','#8a9a90',4);Z()
R(-10,850,920,50,'#b9ad9b');R(-10,844,920,10,'#e2dacb');[(C(x+rnd(-24,24),846+rnd(-22,14),rnd(6,11),pick(['#d9281c','#ff5a4a','#e2418a','#3a8a45','#2f7a3f']))) for x in range(20,900,50) for _ in range(16)]
person(180,800,150,'#d9362b','#5a4a40','#4a3426',SKIN[1],arms=[(UPR,None)],hat='cap');person(244,806,146,'#2c7fd0','#fff','#c98a4a',SKIN[0],skirt=True,arms=[(HOLD,None)],hat='straw');person(430,800,150,'#8a5ad0','#2b2b33','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(UPR,None)],bun=True);person(500,804,104,'#f4b41a','#5a4a40','#4a3426',SKIN[2],arms=[(UP,None)]);person(820,800,150,'#1b6a45','#5a4a40','#b9b4ad',SKIN[1],arms=[(HIP,None),(FWL,None)],hat='wide',vest='#4a3a30');lamp(60,790,1.2);pigeon(330,790,1.1);pigeon(570,806,1,-1);dog(110,810,.8)
