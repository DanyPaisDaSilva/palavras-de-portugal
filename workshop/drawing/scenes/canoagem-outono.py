# from the photo: Livraria do Mondego from the opposite bank: upright grey slabs like books on a shelf in three big ridges, scrub between them, eucalyptus above,
# still dark green river that mirrors them, rock with lichen in front. Autumn: mist, gold and rust bushes, canoeists in warm clothes
skyf('mist',304,300);GR='lake';SK=1;GREEN=.0
R(0,0,900,300,'#ffe9c4','opacity=".35"');lowsun(770,64,34);pc(140,44,.6,'#fff','#c9d6dc');birds((250,70,1.1),(292,50,.9),(214,96,.9));
# hill behind with eucalyptus and pines
group('monte')
P('M0 170Q120 110 260 120Q400 70 520 86Q640 60 740 104Q840 120 900 96V620H0Z','#8f8a5a')
def euc(x,y,s,c=0):
    """eucalyptus: thin pale trunk, hanging grey-green leaves"""
    L(f'M{x} {y}Q{x+3*s} {y-50*s} {x-1*s} {y-118*s}M{x+1*s} {y-60*s}l{13*s} {-26*s}M{x} {y-76*s}l{-13*s} {-22*s}','#cdbfae',4*s);cs=(('#4f7f74','#6a9a88','#93b9a2'),('#466f66','#5f8c78','#86ad94'))[c]
    for dx,dy,r in((-14,-104,15),(15,-96,15),(0,-128,18),(-7,-84,10),(12,-118,12)):E(x+dx*s,y+dy*s,r*s*.85,r*s*1.15,cs[0]);E(x+dx*s+2*s,y+dy*s-3*s,r*s*.6,r*s*.85,cs[1]);E(x+dx*s+5*s,y+dy*s-6*s,r*s*.25,r*s*.42,cs[2])
with evergreen():
    r=random.Random(7)
    for x,y,s in sorted(((r.uniform(-10,910),r.uniform(150,215),r.uniform(.75,1.15)) for _ in range(44)),key=lambda q:q[1]):euc(x,y,s,r.randrange(2))
mist(300,150,340,.32);mist(700,126,300,.3)
P('M0 250Q160 190 300 210T620 190T900 230V620H0Z','#a5824a');r=random.Random(9)
with evergreen():[bush(r.uniform(0,900),r.uniform(214,520),r.uniform(12,24),*r.choice((('#a5622a','#c98a3f','#e5b55f'),('#7a7a35','#9a9a48','#c4bd62'),('#8f4a2a','#b5653a','#d98a52'),('#5a7a4a','#7a9a5a','#a5bd72')))) for _ in range(90)]
# the books: pillars of quartzite standing side by side
GY=(('#a9a69d','#7d7a72','#cbc8bd'),('#97938a','#6c6961','#bbb7ab'),('#b5afa2','#88827a','#d8d2c4'),('#8d8880','#625e58','#aeaa9f'),('#aa9c8a','#7d7060','#cdbfa9'))
def books(tops,base,seed,wmin=15,wmax=27,lean=0):
    """tops: outline (x,y) from left to right; every pillar gets its own height, colour, cracks and lichen"""
    r=random.Random(seed);top=lambda x:next((b+(d-b)*(x-a)/(c-a) for (a,b),(c,d) in zip(tops,tops[1:]) if a<=x<=c),tops[-1][1]);x=tops[0][0]
    while x<tops[-1][0]-6:
        w=r.uniform(wmin,wmax);y=top(min(x+w/2,tops[-1][0]))+r.uniform(-14,12);c=r.choice(GY);k=lean*(base-y);t=r.uniform(3,10)*(1 if r.random()<.5 else -1)
        P(f'M{x-k:.0f} {base}L{x:.0f} {y+max(0,t):.0f}L{x+w-1.5:.0f} {y+max(0,-t):.0f}L{x+w-1.5-k:.0f} {base}Z',c[0]);P(f'M{x+w*.66-k:.0f} {base}L{x+w*.66:.0f} {y+3:.0f}L{x+w-1.5:.0f} {y+max(0,-t):.0f}L{x+w-1.5-k:.0f} {base}Z',c[1]);L(f'M{x+2-k:.0f} {base}L{x+2:.0f} {y+max(0,t)+3:.0f}',c[2],3)
        q=y+r.uniform(24,50)
        while q<base-10:L(f'M{x-lean*(q-y)+1:.0f} {q:.0f}l{w-4:.0f} {r.uniform(-4,4):.0f}','#4f4b46',2,'opacity=".7"');(r.random()<.35) and E(x+w*.4-lean*(q-y),q+10,w*.24,r.uniform(4,8),r.choice(('#d9a03f','#c9b96a','#d8d3c2','#c97a3f')),'opacity=".85"');q+=r.uniform(26,62)
        x+=w
books([(-14,330),(60,240),(150,226),(196,300)],560,1,lean=.03)
books([(196,330),(236,240),(300,196),(350,260)],560,2)
books([(372,130),(392,70),(440,58),(486,64),(520,84),(546,160)],470,3,14,24)
books([(332,300),(364,210),(420,170),(520,176),(560,240),(584,330)],560,4,17,30)
books([(596,190),(614,132),(650,126),(690,200),(714,300)],480,5,14,24)
books([(604,330),(640,262),(700,276),(752,360),(772,440)],560,6,17,29)
books([(812,400),(836,340),(884,350),(912,400)],560,7)
# lower tier, broken blocks and dry grass
books([(30,470),(90,430),(170,450)],570,8,20,32);books([(230,430),(280,380),(340,420)],570,9,20,32);books([(390,440),(450,400),(540,430)],570,10,20,32);books([(640,470),(700,430),(760,470)],570,11,20,32)
with evergreen():
    for x,y,s,cs in((206,420,24,1),(196,360,17,0),(212,500,30,2),(356,380,18,0),(360,480,24,3),(588,300,20,1),(590,400,26,2),(594,490,30,0),(560,140,18,3),(576,220,16,2),(738,300,26,0),(790,390,30,1),(780,300,22,2),(846,300,28,3),(20,300,22,2),(100,216,14,0),(330,200,18,2),(470,250,12,3),(510,330,13,0),(120,340,13,3),(664,380,13,2),(430,350,12,1),(884,440,24,0),(196,300,22,3),(214,340,26,0),(200,462,32,1),(222,392,18,2),(584,170,22,0),(594,250,24,3),(580,352,26,1),(600,440,30,0),(582,528,26,2),(778,452,34,3),(800,500,30,0),(772,378,22,2)):bush(x,y,s,*(('#a5622a','#c98a3f','#ecbd62'),('#8f4a2a','#c4602f','#e88a4a'),('#5a7a4a','#7a9a5a','#a5bd72'),('#9a8a35','#c4b04a','#e5d572'))[cs])
    [L(f'M{x} {y}q{d*.4:.0f} -10 {d} -20',pick(('#d9b85f','#b98f45','#e8cd7a')),2.4) for x,y in((250,330),(300,300),(420,300),(470,360),(530,300),(650,320),(690,350),(100,300),(60,360),(140,400)) for d in(-10,-3,5,12)]
# bank: riverside trees in full autumn colour, dead branches
P('M0 545Q200 520 420 540T900 530V580H0Z','#6f5a3a');[ft(x,y,s,h) for x,y,s,h in((36,560,1.15,'gold'),(110,562,.85,'orange'),(182,564,.7,'red'),(300,562,.8,'gold'),(404,560,.62,'brown'),(560,564,.72,'orange'),(620,562,.9,'gold'),(790,562,1.05,'red'),(862,560,1.2,'gold'))]
[bush(x,560,rnd(12,20),*pick((('#a5622a','#c98a3f','#ecbd62'),('#7a7a35','#a5a048','#d0c868'),('#8f4a2a','#c4602f','#e88a4a')))) for x in range(0,900,38)];[L(f'M{x} 568q14 -16 34 -14M{x+8} 570q18 -8 40 -2','#c9b8a0',2.4) for x in(240,460,690)]
Z()
i='rv';A(f'<defs>{grad(i,(0,"#5f7f63"),(.35,"#2f5f4f"),(1,"#173f3a"))}</defs>');R(0,570,900,330,f'url(#{i})');mirror('monte',572,.42);R(0,570,900,330,'#1f4f42','opacity=".25"')
ripples(590,860,34,'#a9c9b4',op=.7);mist(170,590,260,.5);mist(560,604,330,.42);mist(820,584,200,.45);mist(330,640,200,.24)
litter(0,900,600,830,34,1.6)
# canoes from the side: warm clothes under the life jackets
def canoe(x,y,s,c,cd,cl,ppl,f=1):
    """ppl: (dx, clothes, hat colour or None, hair, skin)"""
    G(x,y,s,f);E(0,16,176,14,'#0f332e','opacity=".45"')
    for dx,top,hat,hair,sk in ppl:
        P(f'M{dx-26} 2Q{dx-30} -52 {dx-14} -62H{dx+12}Q{dx+28} -52 {dx+24} 2Z',top);P(f'M{dx-20} -8Q{dx-22} -50 {dx-12} -60H{dx+10}Q{dx+20} -50 {dx+18} -8Z','#d9362b');P(f'M{dx-20} -8Q{dx-22} -50 {dx-12} -60H{dx-4}Q{dx-10} -40 {dx-8} -8Z','#a8241c');L(f'M{dx-19} -30H{dx+18}','#2b2b33',5);R(dx-4,-35,9,10,'#f4c23b','rx="2"')
        R(dx-6,-70,12,12,sk);P(f'M{dx-15} -66Q{dx} -56 {dx+15} -66L{dx+16} -56Q{dx} -46 {dx-16} -56Z','#f0d9a5');C(dx,-84,17,sk);P(f'M{dx-18} -82Q{dx-20} -104 {dx} -104Q{dx+20} -104 {dx+17} -84Q{dx+8} -95 {dx-2} -94T{dx-18} -82Z',hair);C(dx+4,-85,2,'#2b2320');C(dx+13,-85,2,'#2b2320');L(f'M{dx+4} -76q5 4 9 0','#9c4a3a',2)
        if hat:P(f'M{dx-19} -90Q{dx-19} -114 {dx} -115Q{dx+19} -114 {dx+18} -90Z',hat);R(dx-20,-95,40,9,'#fff6e2','rx="4"');C(dx,-117,6,'#fff6e2')
    P('M-176 -26Q-160 2 -120 14H120Q160 4 178 -28Q100 -6 0 -6T-176 -26Z',c);P('M-168 -12Q-150 6 -120 14H120Q150 8 168 -12Q90 4 0 4T-168 -12Z',cd);L('M-174 -25Q-100 -6 0 -6T176 -27',cl,4)
    for dx,top,hat,hair,sk in ppl:
        L(f'M{dx-46} 26L{dx+66} -78','#e9edf0',6);G(dx-46,26,1,1,-43);P('M-34 -10Q-44 0 -34 10L4 6V-6Z','#2c6fc0');Z();G(dx+66,-78,1,1,-43);P('M34 -10Q44 0 34 10L-4 6V-6Z','#2c6fc0');Z();L(f'M{dx-16} -48Q{dx-30} -22 {dx-14} -4',top,13);L(f'M{dx+16} -48Q{dx+34} -44 {dx+34} -48',top,13);C(dx-13,-4,7,sk);C(dx+36,-50,7,sk)
    Z()
k=len(o)
canoe(676,664,.62,'#d9362b','#a5221c','#ff9a7a',[(-60,'#3f7a52','#e0a83a','#4a3426',SKIN[1]),(50,'#e0a83a',None,'#b9b4ad',SKIN[0])])
canoe(276,760,1.12,'#f4c22b','#c98f12','#ffe88a',[(-74,'#2f6a8f','#c9452f','#6b3f22',SKIN[0]),(54,'#6a4a8a','#3f7a52','#2b2320',SKIN[1])])
KEEP.append((k,len(o)))
for x,y,w in((70,790,60),(460,770,60),(560,690,36),(800,690,36)):L(f'M{x-w} {y}q{w*.5} -8 {w} 0t{w} 0','#d5e8dc',3.4)
duck(740,762,1);duck(836,790,.95,-1);duck(520,612,.6)
# the bank where we stand: big rock with grey and orange lichen, dry grass, heather, mushrooms
P('M420 900Q430 830 520 806L600 800Q700 806 760 850L800 900Z','#8a857a');P('M446 900Q452 846 530 822Q600 812 650 826L590 900Z','#a9a498');P('M530 822Q600 812 650 826Q700 836 740 862L700 852Q610 830 530 822Z','#c9c5b8')
[E(x,y,a,b,c) for x,y,a,b,c in((500,858,20,11,'#d9803a'),(552,844,16,9,'#e0a04a'),(590,872,24,10,'#d8d5c6'),(640,850,17,8,'#c9c06a'),(690,876,22,9,'#6f6a60'),(528,884,20,7,'#d8d5c6'),(724,888,15,6,'#d9803a'))]
GP('M0 900V850Q120 830 250 862T440 900Z','#8f7f42','#6a5a30');GP('M760 900Q800 850 900 838V900Z','#8f7f42','#6a5a30')
for x,y in((20,870),(70,866),(130,870),(210,884),(800,880),(860,868),(890,872),(770,892),(400,896)):[L(f'M{x} {y}q{d*.3:.0f} {-h*.7:.0f} {d} {-h}',c,3) for d,h,c in((-16,36,'#c9a552'),(-6,50,'#e0c272'),(6,54,'#a98a40'),(16,38,'#d6b65f'))]
with evergreen():[(L(f'M{x} 900q{d*.4} -18 {d} -36','#6a5a3a',3),[C(x+d*t+rnd(-3,3),900-36*t-rnd(0,6),4.2,pick(('#b56a9a','#d08ab8','#9a4f82'))) for t in(.45,.65,.85,1,1.15)]) for x in(300,352) for d in(-18,-4,10,22)]
shroom(170,892,1.25,'#b5652f');shroom(200,896,.9,'#c9452f',True);robin(610,800,1.15,-1);frog=None
hedgehog(836,892,1,-1);litter(20,430,866,896,14,1.5)
