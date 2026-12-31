# from the photo: the Roman bridge seen from the bank, arches getting smaller towards the town, a round column on the round pier
skyf('fall',202,520);GR='lake';SK=2
lowsun(330,112,44);fc(120,70,.8);fc(560,60,.62);fc(800,120,.7);birds((470,150,1.2),(510,176,1),(210,176,.9))
ridge(330,14,'#9fb0ae',3);ridge(352,10,'#a9a578',5)
S=('#b9a27a','#8a744f','#d6c39a')
woods(330,46,18,34,24,0,330);[ft(x,392,s,h) for x,s,h in((24,1.5,'gold'),(96,1.7,'orange'),(178,1.4,'gold'),(246,1.2,'red'))]
with evergreen():tree(318,392,70,130,'#2f5f4a','#3f7a5a')
# church lantern tower and the white houses of the Madalena quarter
house(452,392,120,64,'#fbf7ee','#cf5a3a',n=4,rows=1);G(640,392,1);R(-52,-104,104,110,'#fbf7ee');P('M-60 -102L-34 -140H34L60 -102Z','#d9703f');R(-18,-172,36,36,'#fbf7ee');[R(x,-172,5,36,'#a59880') for x in(-18,13)];round_arch(-8,-166,16,28,'#4a4038');P('M-22 -172Q-20 -198 0 -204Q20 -198 22 -172Z','#d9703f');cross(0,-202,.7);win(-34,-84,16,24);win(20,-84,16,24);Z()
R(690,262,150,134,'#fbf7ee');P('M676 264L706 214H822L854 264Z','#b5402f');[L(f'M{684+i*15} 262L{710+i*10.4:.0f} 216','#8f2f22',1.8) for i in range(12)];[win(706+i*34,286,18,26) for i in range(4)];R(690,330,150,6,'#a59880');[win(706+i*34,346,18,26) for i in range(4)];R(700,322,130,4,'#7a4a2c')
R(840,250,70,150,'#e8dccb');P('M834 252L852 222H910V252Z','#9a4a35');[win(850+i*28,280+j*46,16,26) for i in range(2) for j in range(2)]
# bridge
group('ponte')
T=lambda x:372+x*.034                      # road
B=lambda x:600-x*.075                      # water line
P(f'M0 {B(0)}V{T(0)}L900 {T(900):.0f}V{B(900)}Z',S[0]);pbricks([(0,B(0)),(0,T(0)),(900,T(900)),(900,B(900))],S,330,.55)
P(f'M0 {T(0)-9}L900 {T(900)-9:.0f}V{T(900)+3:.0f}L0 {T(0)+5}Z',S[2]);P(f'M0 {T(0)+5}L900 {T(900)+3:.0f}v4L0 {T(0)+12}Z',S[1])
xs=[(-70,190),(176,176),(424,118),(568,86),(676,64),(758,48),(822,36),(872,28)]
for i,(x,w) in enumerate(xs):
    b=B(x+w/2);r=w/2;y=b-r*1.18;P(f'M{x} {b}V{y+r*.85:.0f}A{r} {r*.95:.0f} 0 0 1 {x+w} {y+r*.85:.0f}V{b}Z','#5d5340');P(f'M{x+w*.3:.0f} {b}V{y+r*.9:.0f}A{r*.7:.0f} {r*.75:.0f} 0 0 1 {x+w} {y+r*.85:.0f}V{b}Z','#cfe0dd')
    for k in range(11):a=math.pi+k*math.pi/10;L(f'M{x+r+r*math.cos(a):.0f} {y+r*.85+r*.95*math.sin(a):.0f}L{x+r+(r+w*.1+3)*math.cos(a):.0f} {y+r*.85+(r*.95+w*.1+3)*math.sin(a):.0f}',S[1],2.6)
    L(f'M{x-w*.1-3:.0f} {y+r*.85:.0f}A{r+w*.1+3:.0f} {r*.95+w*.1+3:.0f} 0 0 1 {x+w*1.1+3:.0f} {y+r*.85:.0f}',S[2],3)
# big round pier with the column that carries the Roman writing
def pier(x,w,h):y=T(x);R(x-w/2,y+2,w,B(x)-y+8,S[0]);R(x-w/2,y+2,w*.24,B(x)-y+8,S[1],'opacity=".75"');R(x+w*.3,y+2,w*.2,B(x)-y+8,S[2],'opacity=".7"');bricks(x-w*.24,y+18,w*.5,B(x)-y-20,16,S[1],.6);E(x,B(x)+8,w/2,7,S[1]);R(x-w/2-6,y-8,w+12,14,S[2]);R(x-w/2-6,y+6,w+12,5,S[1])
def col(x,w,h):y=T(x)-8;R(x-w/2,y-h,w,h,S[2]);R(x-w/2,y-h,w*.3,h,S[0]);R(x-w*.5-4,y-10,w+8,10,S[0]);E(x,y-h,w/2,w*.14,'#e6d8b6');[L(f'M{x-w*.12:.0f} {y-h*.82+i*h*.12:.0f}h{w*.46:.0f}',S[1],2.4) for i in range(5)]
pier(388,62,0);[pier(x,w,0) for x,w in((556,20),(665,16),(748,13),(814,11))]
def rail(x0,x1):L(f'M{x0} {T(x0)-42:.0f}L{x1} {T(x1)-36:.0f}M{x0} {T(x0)-20:.0f}L{x1} {T(x1)-20:.0f}','#2f3a3a',3);[L(f'M{x} {T(x)-9:.0f}v-32','#2f3a3a',2.6) for x in range(x0,x1,17)]
for x,c,h,n in((60,'#b5452f','wool','#e8b23a'),(118,'#2f5f7a','flat','#c9452f'),(268,'#6f7f3a',None,'#e8b23a'),(478,'#c98a2f','wool','#2f6a8f'),(612,'#8a4a6f',None,'#e8b23a'),(724,'#2f5f7a','cap',None)):person(x,T(x)-8,92-x*.05,c,'#4a3f38',hat=h,neck=n,arms=[(UPR,None)] if x in(118,612) else None)
rail(0,900);col(388,34,118);col(186,24,92)
x=520;y=T(x)-8;L(f'M{x} {y}v-126M{x-24} {y-104}q0 -22 24 -22t24 22','#2f3a3a',5);[(P(f'M{a-9} {b-24}L{a-6} {b}h12L{a+9} {b-24}Z','#fff3c0'),P(f'M{a-11} {b-24}L{a} {b-36}L{a+11} {b-24}Z','#2f3a3a')) for a,b in((x-24,y-84),(x+24,y-84),(x,y-128))]
Z()
i='tm';A(f'<defs>{grad(i,(0,"#8fae9f"),(.5,"#6f979a"),(1,"#45707c"))}</defs>');P(f'M0 {B(0)}L900 {B(900)}V900H0Z',f'url(#{i})')
k=len(o);A(f'<clipPath id="u{k}"><path d="M0 {B(0)}L900 {B(900)}V900H0Z"/></clipPath><g clip-path="url(#u{k})" opacity=".42"><use href="#ponte" transform="matrix(1 -.15 0 -1 0 1200)"/></g>')
ripples(620,870,34,'#e4f0ec');mist(700,574,200,.4);duck(300,672,1.2);duck(372,694,1.2,-1);duck(238,700,.9)
litter(10,890,612,860,46,2.2)
rowboat(700,716,1.15,'#1b6a45','#f4d03a',-1);bust(680,704,132,'#b5452f',hat='cap',skin=SKIN[1],arms=[(FWL,None)]);fish(520,780,.85)
# bank: hot spring water in a mug, fishing, pastéis de Chaves for the walk
GP('M0 900V776Q160 750 320 800T640 856T900 830V900Z','#a89a4a','#75692f');litter(0,620,800,896,40,1.9);litter(600,900,850,896,16,1.8);[L(f'M{x} {y}v-{h}','#8a8a4a',4) or E(x,y-h-10,5,13,'#6b3f26') for x,y,h in((22,790,64),(40,792,84),(58,796,58))]
person(150,874,176,'#2f5f7a','#4a3a30','#b9b4ad',SKIN[1],arms=[(HOLD,None),(UPR,None)],hat='flat',neck='#c9452f',beard='#d8d4cc');person(248,882,166,'#8a3f5f','#3a3440','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(HOLDR,None)],neck='#e8b23a',bun=True);G(250,790,.95);P('M-9 -14H9L7 8H-7Z','#d5eef8');L('M-3 -20q-6 -10 0 -18M5 -20q-6 -10 0 -18','#fff',3);Z()
person(410,888,146,'#c9601f','#3f5f8f','#4a3426',SKIN[2],arms=[(FW,None)],hat='wool',hatc='#3f7a52');L('M456 792L576 706L582 770','#5a4a40',3);dog(504,892,.85);pile(640,894,.8);basket(738,892,1.05,'bread');cat(838,892,.95,'#8d8a90','#6a6870')
