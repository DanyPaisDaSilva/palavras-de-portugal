# from the photo: the ridge path of the Pico do Arieiro: narrow way of rough stone slabs between thin rusty posts with steel cables, red-brown earth, dark jagged peaks left and right, sea of cloud at the left and wisps in the right valley; October: low sun, straw-coloured grass, jackets and woollen hats; far out over the clouds the island of Porto Santo
import re
skyf('fall',617,330,[('dp',(0,'#1f5fae'),(.6,'#6fb0dc'),(1,'#ffe2b8'))]);GR='none';SK=2;GREEN=.3
def crag(pts,cs,seed=1,dens=900,k0=16,k1=46,bed=0,bc='#7a5232',lean=0,e=''):
    """rock face of broken stone inside the outline pts; bed: number of layers, lean: how much the layers sink to the right"""
    q=random.Random(seed);d=pts if isinstance(pts,str) else 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'Z';P(d,cs[0],e);ns=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)] if isinstance(pts,str) else [v for p in pts for v in p];xs=ns[0::2];ys=ns[1::2];k=len(o);A(f'<clipPath id="k{k}"><path d="{d}"/></clipPath><g clip-path="url(#k{k})">')
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/dens)):
        x,y=q.uniform(min(xs)-20,max(xs)),q.uniform(min(ys),max(ys));w=q.uniform(k0,k1);P(f'M{x:.0f} {y:.0f}l{w*.4:.0f} {-w*.5:.0f}l{w*.4:.0f} {w*.4:.0f}l{-w*.1:.0f} {w*1.1:.0f}l{-w*.5:.0f} {w*.2:.0f}Z',q.choice(cs[1:]),f'opacity="{q.uniform(.35,.7):.2f}"')
    for i in range(bed):
        y=min(ys)+(i+.6)*(max(ys)-min(ys))/bed+q.uniform(-4,4);x=min(xs)
        while x<max(xs):w=q.uniform(40,120);L(f'M{x:.0f} {y+(x-min(xs))*lean:.0f}q{w*.5:.0f} {q.uniform(-6,6):.0f} {w*.85:.0f} {w*.85*lean+q.uniform(-4,4):.0f}',bc,q.uniform(1.6,3.2),f'opacity="{q.uniform(.3,.6):.2f}"');x+=w
    Z()
def clipd(d):k=len(o);A(f'<clipPath id="z{k}"><path d="{d}"/></clipPath><g clip-path="url(#z{k})">')
def foam(x,y,w,s=1,seed=1,slope=0):
    q=random.Random(seed);n=max(2,int(w/(9*s)))
    for i in range(n):t=i/n;C(x+w*t,y+w*t*slope+q.uniform(-4,5)*s,q.uniform(4,9)*s,q.choice(('#fff','#e4f3f4','#fff')))
def crest(x,y,w,s=1,c='#eef9f8',c2='#a9dbd8'):
    L(f'M{x} {y}q{w*.12} {-13*s} {w*.25} {-3*s}t{w*.25} 0t{w*.25} 0t{w*.25} 0',c,5*s);L(f'M{x+w*.06} {y+7*s}q{w*.12} {-9*s} {w*.24} {-2*s}t{w*.24} 0t{w*.24} 0',c2,3*s,'opacity=".8"')
def para(x,y,s,c,c2='#fff'):G(x,y,s);E(6,0,34,6,'#000','opacity=".14"');L('M0 0L-6 -70','#8d5a36',4);P('M-52 -62Q-40 -104 -8 -108Q30 -106 42 -70Q-4 -84 -52 -62Z',c);P('M-24 -71Q-20 -100 -8 -108Q8 -100 14 -75Q-6 -80 -24 -71Z',c2);Z()
def towel(x,y,w,c,c2):P(f'M{x} {y}h{w}l{w*.22} {w*.34}h{-w}Z',c);[P(f'M{x+w*(.1+i*.24)} {y}h{w*.1}l{w*.22} {w*.34}h{-w*.1}Z',c2) for i in range(4)]
def along(pts,t):
    """point at the height y=t on the line pts (sorted by y)"""
    for a,b in zip(pts,pts[1:]):
        if a[1]<=t<=b[1]:return a[0]+(b[0]-a[0])*(t-a[1])/max(1e-6,b[1]-a[1])
    return pts[-1][0]
R(0,0,900,330,'url(#dp)');lowsun(150,120,38);pc(420,52,.5,'#fff6e8','#d5dbe8');pc(742,66,.62,'#fff6e8','#d5dbe8')
# Porto Santo far away above the clouds
P('M18 262L34 250L50 236L62 246L80 252L104 238L116 226L128 240L150 252L186 258L200 264Z','#7f92bd');P('M116 226L128 240L150 252L186 258L200 264H120Z','#6b7fae')
R(0,262,330,60,'#8fb4d0')
def cl(x,y,s,n=9,sd=1,c=('#fff','#f3e6e0','#dfd8e6')):
    q=random.Random(sd)
    for k in(2,1,0):
        for i in range(n):a=x+(i-(n-1)/2)*34*s+q.uniform(-10,10)*s;C(a,y+k*13*s+q.uniform(-8,8)*s,q.uniform(18,34)*s,c[k])
def fogsea(y0,y1,x0,x1,sd):
    q=random.Random(sd);y=y0
    while y<y1:
        k=.6+.7*(y-y0)/(y1-y0);x=x0
        while x<x1:r=q.uniform(20,38)*k;C(x,y+8*k,r,'#d9d3e4');C(x+3,y,r*.95,q.choice(('#fff','#fff','#fdf3e8')));x+=r*1.25
        y+=22*k
fogsea(284,560,-10,360,4);[L(f'M{x} {y}q{w*.25} -8 {w*.5} 0t{w*.5} 0','#c9c3da',3,'opacity=".7"') for x,y,w in((10,300,70),(120,310,80),(20,350,90),(150,356,60),(30,410,90))]
P('M380 318H905V640H380Z','#4f403e');cl(716,236,1.05,5,14,('#fff6ea','#f3dccb','#e3cbd0'))
# ---- mountains at the right, dark, with green ledges
DK=('#5d4a45','#3f3232','#7a6055','#4c3c3a','#8d7060');DK2=('#6d5a58','#51434a','#8a7570','#5d4d50','#9a857d')
crag([(560,330),(590,306),(620,292),(652,296),(676,284),(702,262),(740,258),(760,284),(790,280),(812,250),(848,240),(870,226),(905,220),(905,420),(560,420)],DK2,3,260,12,34)
crag([(600,420),(628,380),(650,360),(664,330),(690,316),(716,304),(752,300),(768,330),(792,336),(802,300),(812,298),(820,330),(842,322),(866,300),(905,286),(905,905),(640,905)],DK,8,330,14,44)
for d,c in(('M700 330Q740 326 772 352Q800 372 830 380Q800 396 760 380T700 330Z','#8a9a45'),('M820 350Q860 344 905 366V404Q850 396 820 350Z','#7f8f42'),('M770 470Q820 462 870 500T905 560V590Q850 570 820 540T770 470Z','#8f9a48'),('M690 440Q730 440 750 470T760 520Q720 500 690 440Z','#7a8a40')):P(d,c,'opacity=".85"')
[L(f'M{x} {y}l{a} {b}','#2f2626',3,'opacity=".5"') for x,y,a,b in((716,310,-14,70),(752,306,14,80),(806,300,-4,60),(866,306,-12,90),(700,420,10,90),(800,420,18,100),(860,440,-8,90),(740,560,20,90),(830,620,14,100))]
# ---- big dark peak at the left
crag([(70,430),(92,396),(130,366),(150,340),(188,304),(214,276),(240,262),(286,252),(330,250),(356,266),(384,282),(404,312),(416,340),(400,905),(-5,905),(-5,600),(30,560),(76,540),(96,500)],DK,12,330,14,46);P('M240 262L286 252L330 250L356 266L384 282L404 312L416 340L408 420Q360 350 300 330T214 276Z','#2f2626','opacity=".28"')
for d,c in(('M96 470Q160 430 210 380T300 330Q270 400 200 440T96 500Z','#8f8a45'),('M-5 610Q60 560 130 540T230 470Q200 550 120 590T-5 660Z','#7f8a42')):P(d,c,'opacity=".7"')
[L(f'M{x} {y}l{a} {b}','#2f2626',3,'opacity=".5"') for x,y,a,b in((210,284,-60,90),(260,262,-50,80),(320,256,-40,90),(372,284,-30,90),(130,372,-40,80),(60,560,-40,90),(180,480,-50,90))]
cl(40,560,.95,8,3);cl(70,700,1.0,7,6)
# ---- our ridge: red-brown earth with the rocky head, straw-coloured grass
ED=('#b8703f','#95522b','#d08a52','#a5623a','#c97c45')
crag([(356,420),(388,372),(408,330),(430,304),(456,296),(490,292),(516,296),(540,290),(566,310),(578,340),(574,400),(560,440),(620,560),(700,700),(780,905),(120,905),(170,820),(230,700),(290,560)],ED,5,420,12,40)
P('M516 296L540 290L566 310L578 340L574 400L562 440Q544 400 536 360T516 296Z','#5f3524','opacity=".6"');P('M408 330L430 304L456 296L470 296Q440 320 420 360T372 420H356L388 372Z','#7a4028','opacity=".5"')
cl(870,560,.62,6,9);cl(724,400,.34,6,2)
# boulder of coarse earth at the right
crag('M606 560Q640 510 700 486Q750 470 790 510Q850 580 880 700L905 905H700Q640 700 606 560Z',('#9a6038','#7a4526','#b87a4c','#8a5230','#a56a40'),9,170,8,20)
# ---- the path of slabs, broad near us, thin at the top
PL=[(488,310),(482,350),(480,390),(492,430),(520,474),(548,520),(560,570),(552,640),(540,720),(520,810),(500,905)];PR=[(500,310),(502,350),(510,390),(532,430),(570,474),(612,520),(640,570),(660,640),(690,720),(722,810),(752,905)]
def lp(p,y):
    for a,b in zip(p,p[1:]):
        if a[1]<=y<=b[1]:return a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1])
    return p[-1][0]
J=lambda s:'L'.join(f'{x:.0f} {y:.0f}' for x,y in s);pd='M'+J(PL)+'L'+J(list(reversed(PR)))+'Z';P(pd,'#7a5a42');clipd(pd);q=random.Random(6);y=308;h=7
while y<905:
    a,b=lp(PL,min(904,y+h/2)),lp(PR,min(904,y+h/2));n=1 if h<12 else q.choice((2,3,2));cs=[a]+sorted(a+(b-a)*((i+1)/n+q.uniform(-.10,.10)) for i in range(n-1))+[b]
    for i in range(n):
        x0,x1=cs[i]+1.5,cs[i+1]-1.5;j=h*.16;P(f'M{x0+q.uniform(0,6):.0f} {y+q.uniform(0,j):.0f}L{(x0+x1)/2:.0f} {y-q.uniform(0,j*.6):.0f}L{x1-q.uniform(0,6):.0f} {y+q.uniform(0,j):.0f}L{x1:.0f} {y+h-2.5-q.uniform(0,j):.0f}L{(x0+x1)/2:.0f} {y+h-2:.0f}L{x0:.0f} {y+h-2.5-q.uniform(0,j):.0f}Z',q.choice(('#e3cda5','#d5bb90','#efdcb8','#c9ad82','#dbc49b')))
        if h>16:L(f'M{x0+8:.0f} {y+h*.35:.0f}l{(x1-x0)*.4:.0f} {q.uniform(-3,3):.0f}','#fff3d9',2,'opacity=".6"');L(f'M{(x0+x1)/2:.0f} {y+h*.2:.0f}l{q.uniform(-14,14):.0f} {h*.5:.0f}','#a58a63',2,'opacity=".6"')
    y+=h;h*=1.105
Z()
# grass and shrubs on the slope: straw, olive, a few green heathers
def tuft(x,y,s,cs=('#c9a04a','#e3c06a','#a5903f','#f0d58a'),n=8,rr=random):
    for i in range(n):d=(i-(n-1)/2)*5+rr.uniform(-2,2);h=rr.uniform(26,46);L(f'M{x+d*.35*s:.0f} {y}Q{x+d*.5*s:.0f} {y-h*.6*s:.0f} {x+d*1.5*s:.0f} {y-h*s:.0f}',cs[i%len(cs)],3*s)
with evergreen():
    for x,y,r in((452,338,8),(440,360,10),(426,388,12),(410,420,15),(384,452,18),(360,486,20),(396,470,15),(330,530,22),(368,524,17),(300,580,24),(344,572,18),(262,640,26),(312,628,20),(232,712,26),(280,700,20),(214,780,26)):bush(x,y,r,*q.choice((('#5f6b35','#86903f','#b5b555'),('#4a6a3a','#6f8f45','#a5b55a'),('#7a6a35','#a58f42','#d0b85a'))))
    r=random.Random(3);[tuft(r.uniform(190,470)+ (0),yy,.55+(yy-400)/800,rr=r) for yy in range(430,830,26) for _ in range(2) if True];[tuft(x,y,s,rr=r) for x,y,s in((584,420,.5),(604,470,.6),(660,560,.7),(690,650,.8),(480,470,.5),(500,560,.7),(486,640,.8),(720,740,.95),(440,640,.8),(450,740,.95),(380,700,.9))]
# posts with their cables on both sides
def cable(ps,sag=.10):
    for (a,b,c),(d,e,f) in zip(ps,ps[1:]):
        w=1.6+2.2*(c-b)/150
        for v in(.02,.42):y0=b+(c-b)*v;y1=e+(f-e)*v;L(f'M{a} {y0:.0f}Q{(a+d)/2:.0f} {(y0+y1)/2+abs(c-b)*sag:.0f} {d} {y1:.0f}','#eef1f2',w)
    for a,b,c in ps:k=(c-b)/150;L(f'M{a} {c}V{b}','#6b3f2f',3+6*k);L(f'M{a-1.500*k} {c}V{b}','#a5674a',1.2+1.8*k);C(a,b,2+3.4*k,'#dfe4e6')
cable([(484,292,320),(474,322,362),(470,360,412),(486,404,470),(520,470,560),(530,560,690),(486,700,905)]);cable([(506,290,316),(514,318,360),(530,352,412),(560,392,470),(612,436,540),(690,500,640),(822,640,905)])
# ---- walkers
person(496,352,40,'#c9301f','#3f4a5a','#4a3426');back(492,400,54,'#2c7fd0','#4a4a55','#8a5a2c')
person(552,556,112,'#e0a83a','#4a3f3a','#4a3426',SKIN[1],hat='wool',hatc='#c9452f',neck='#2f6a8f',arms=[(HOLD,None),(UPR,None)]);person(602,560,104,'#8a4a8f','#2f4a5f','#8a5a2c',SKIN[0],hat='wool',hatc='#e8dcc0',arms=[(DN,None),(HOLDR,None)])
# two in front: one points out to the island, with rucksack and stick
person(600,872,236,'#c9452f','#4a4f5a','#4a3426',SKIN[1],hat='wool',hatc='#2f6a8f',neck='#e8b23a',arms=[('M-18 -110Q-42 -118 -66 -132',None),(HOLDR,None)]);G(600,872,1.573);R(20,-116,16,46,'#3f7a52','rx="6"');R(22,-94,16,22,'#2f5f40','rx="4"');L('M13 -116Q2 -94 14 -72','#2f5f40',4);Z()
person(690,884,214,'#2f8f8f','#6a4a5a','#d9b35f',SKIN[0],neck='#f3e6cd',hat='wool',hatc='#c9452f',arms=[(HOLD,None),('M18 -110Q34 -98 40 -84',None)]);L('M748 764L764 890','#c9d2d8',5);L('M748 764l2 14','#2b2b33',8)
# birds: kestrel over the clouds, a chaffinch and a partridge on the slope
def kes(x,y,s,f=1):G(x,y,s,f);P('M-4 -4Q-30 -40 -70 -34L-58 -24L-66 -20L-48 -14Q-24 -8 -8 8Z','#a5623a');P('M4 -4Q26 -44 64 -44L56 -32L64 -28L46 -20Q24 -10 8 8Z','#c07a48');P('M-70 -34L-58 -24L-66 -20L-54 -16L-46 -28ZM64 -44L56 -32L64 -28L52 -22L44 -36Z','#4a3a34');P('M-10 -6Q0 -16 12 -8L20 -10L18 -2Q6 10 -10 10L-40 26L-44 14Z','#d9a573');P('M-30 14L-40 26L-44 14L-32 8Z','#4a3a34');C(15,-9,6.5,'#8f9aa5');P('M20 -10l7 3l-8 2Z','#e8a52a');C(16,-10,1.5,'#111');Z()
kes(580,190,1.05);pc(446,198,.6,'#fff6e8','#d5dbe8');pc(582,74,.7,'#fff6e8','#d5dbe8');birds((548,20,1.3),(612,16,1.1));vee(300,170,.9,7);birds((852,140,1.1),(820,168,.9));pc(60,200,.0001);gull(256,60,.0001);pc(268,62,.0001)
def red(x,y,s,f=1):G(x,y,s,f);E(0,2,34,6,'#000','opacity=".2"');L('M-4 -6V2M8 -6V2','#d9442b',3);P('M-34 -14Q-28 -36 0 -36Q28 -36 26 -16Q14 -2 -8 -4Q-26 -4 -34 -14Z','#a58a6e');[L(f'M{-6+i*8} -30q8 10 2 22',('#5f3f2f','#f3e6cd')[i%2],3) for i in range(4)];C(24,-40,10,'#b59a7c');P('M16 -36Q24 -26 32 -36L30 -30Q24 -24 18 -30Z','#2b2320');E(26,-34,7,4.6,'#fff6e8');P('M33 -42L43 -39L33 -36Z','#d9442b');C(27,-42,2,'#111');C(27,-42,3.4,'none','stroke="#d9442b" stroke-width="1.6"');P('M-34 -14L-50 -8L-32 -6Z','#8a5a3a');Z()
red(352,820,1.25);red(286,866,.95,-1);[rock(x,y,r_,'#8d7060') for x,y,r_ in((420,884,34),(462,890,22),(160,890,30),(846,880,30))]
litter(200,460,840,896,8,1.2,('#c9a04a','#a5622a'))
