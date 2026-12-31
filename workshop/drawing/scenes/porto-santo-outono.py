# from the photo: the same beach the other way, at its quiet end: sea at the left with dark patches of rock under clear water, the flat-topped islet on the horizon, the bare brown ridge at the right, low scrub, golden sand with a dark wet strip; October: low warm sun, big clouds, a few walkers in jumpers, a painter, a rider, small waders at the water's edge
import re
skyf('fallgold',612,280,[('sn',(0,'#f3cf8f'),(1,'#e9b461')),('se',(0,'#2a679f'),(.16,'#2b84ad'),(.5,'#2f9fa8'),(1,'#69c2ae'))])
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
GR='none';SK=2;FALL=False
pc(70,60,.66,'#fff4e4','#efc9a2');pc(262,42,.5,'#fff4e4','#efc9a2');pc(400,104,.42,'#fff4e4','#efc9a2')
# the big bank of cloud that rises over the ridge, as in the photo
for x,y,r in((900,40,64),(850,66,58),(800,92,50),(752,120,42),(706,146,34),(664,168,26),(626,178,26),(586,188,24),(552,196,17),(880,120,60),(824,140,48),(770,164,36),(900,170,50),(850,186,40)):C(x+6,y+12,r,'#eec39a')
for x,y,r in((900,30,62),(850,58,55),(800,86,47),(752,114,39),(706,142,31),(664,165,23),(626,176,23),(586,186,21),(552,195,14),(880,112,56),(824,134,44),(770,160,32),(900,160,46)):C(x,y,r,'#fff6e8')
lowsun(152,186,36);birds((324,176,1.2),(362,196,1),(548,226,1.1),(592,240,.9));gull(446,176,.92);gull(580,58,1.02,-1);pc(52,158,.4,'#fff4e4','#efc9a2');birds((30,214,1.2),(72,232,1))
# ridge at the right, eroded, brown
RB=('#9a7355','#7a5a45','#b98f6a','#8a664c','#a98060')
crag([(622,276),(650,258),(676,238),(716,226),(764,206),(806,196),(850,194),(910,188),(910,286),(622,286)],RB,4,240,9,24);[L(f'M{x} {y}q{a} {h*.5:.0f} {b} {h}','#6b4c3a',2.4,'opacity=".5"') for x,y,a,b,h in((690,238,-8,-16,34),(716,232,-6,-14,40),(742,222,-8,-12,48),(770,212,-6,-14,54),(796,206,-8,-10,58),(824,202,-4,-10,58),(852,202,-6,-6,58),(880,198,-4,-4,60))];L('M676 238L716 226L764 206L806 196L850 194L910 188','#c9a27a',4)
# sea
SH_=[(566,274),(562,292),(556,318),(544,352),(532,392),(520,440),(508,500),(500,566),(496,640),(490,720),(480,800),(470,905)]
S=lambda y:along(SH_,y)
wd='M-5 270H568L'+'L'.join(f'{x} {y}' for x,y in SH_[1:])+'H-5Z';P(wd,'url(#se)');clipd(wd)
P('M568 270Q500 330 440 420T330 640T250 905H560Z','#8fd6bd','opacity=".5"');P('M568 276Q530 340 496 440T440 660T410 905H560Z','#d9e6b0','opacity=".55"')
# glitter under the low sun
for i in range(9):w=52-i*3+i*i*1.3;y=284+i*13+i*i*1.6;L(f'M{152-w/2:.0f} {y:.0f}h{w:.0f}','#ffe2a8',3+i*.4,'opacity=".85"')
# dark rocks under the water
random.seed(7)
for x,y,w in((60,470,70),(150,452,60),(236,432,64),(318,408,56),(384,384,40),(30,540,60),(110,518,70),(200,500,60),(420,356,28),(286,486,30),(20,600,34)):
    for _ in range(6):E(x+rnd(-w*.7,w*.7),y+rnd(-9,9),w*rnd(.2,.42),rnd(4,9),pick(('#1f5f74','#2a6f7a','#235a63')),'opacity=".55"')
Z()
# the islet: long, flat, steep cliffs, a lower hump at its right end
crag([(190,274),(196,264),(222,256),(250,246),(300,242),(352,240),(392,236),(420,230),(444,218),(462,214),(478,222),(488,238),(504,250),(520,258),(544,250),(558,254),(568,268),(570,274)],('#7d7164','#5a5250','#9a8c78','#6b6058','#8f7a62'),9,120,8,20);P('M222 256L250 246L300 242L352 240L392 236L420 230L444 218L462 214L470 218L440 234L400 246L340 250L260 254Z','#a99a72','opacity=".8"')
L('M190 274H566','#eaf6f0',2,'opacity=".6"')
random.seed(12)
for x,y,w,s in((20,320,110,.35),(250,302,100,.3),(380,330,90,.4),(210,360,120,.45),(20,400,120,.55),(290,452,110,.6),(20,650,130,.9),(170,592,120,.8),(330,610,100,.8),(30,770,140,1.05),(330,770,110,1),(210,860,140,1.15)):crest(x,y,w,s,'#f3f6e6','#a9dccb')
def lace(off,w,c,seed,op=1):
    q=random.Random(seed);y=276;pl=[];pr=[]
    while y<=925:k=(y-262)/640;pl.append((S(min(y,905))+off*k+q.uniform(-6,6)*k*2,y));pr.append((S(min(y,905))+(off+w)*k+q.uniform(-8,8)*k*2,y));y+=8+16*k
    P('M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in pl)+'L'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in reversed(pr))+'Z',c,f'opacity="{op}" stroke="{c}" stroke-width="3" stroke-linejoin="round"')
# sand
sand='M566 272L'+'L'.join(f'{x} {y}' for x,y in SH_[1:])+'H905V300Q800 286 700 280T566 272Z';P(sand,'url(#sn)');clipd(sand);lace(-10,128,'#d9a868',3,.9);lace(-10,60,'#b98458',5,.6);q=random.Random(4)
for _ in range(120):y=q.uniform(330,890);k=(y-262)/640;x=q.uniform(S(y)+130*k,900);L(f'M{x:.0f} {y:.0f}q{10+20*k:.0f} {-2-5*k:.0f} {20+40*k:.0f} 0',q.choice(('#cf963f','#fbe3b0')),1.2+2*k,'opacity=".6"')
Z()
lace(-34,58,'#fff',2,.96)
for _ in range(90):y=300+590*q.random()**.8;k=(y-262)/640;E(S(y)+q.uniform(-26,18)*k,y,q.uniform(4,9)*k,q.uniform(3,6)*k,q.choice(('#a5dccb','#d5e6c4')))
lace(-96,14,'#fff',9,.8)
# plain, scrub and dunes under the ridge
GP('M610 278Q720 274 905 284V330Q800 306 700 296T610 278Z','#a89a58','#8f8a4a');random.seed(3)
with evergreen():
    for _ in range(46):x=rnd(650,900);bush(x,rnd(288,300)+(x-650)*.10,rnd(5,10),*pick((('#5f6b35','#7f8a45','#a5a95f'),('#7a6a3a','#9a8748','#bda868'))))
P('M640 300Q740 300 905 344V392Q820 352 740 330T640 300Z','#f7dfa9');P('M700 322Q800 340 905 392V404Q800 360 700 322Z','#cf9a52','opacity=".6"')
for x,y,r in((742,318,9),(790,330,11),(850,346,12),(884,366,14),(826,352,8)):bush(x,y,r,'#5f6b35','#7f8a45','#a5a95f')
tufts(720,900,320,350,30,('#7a7a3f','#9a9148','#c9b45f'));[cot(x,y,20,14,c,'#c9553a') for x,y,c in((724,288,'#fff'),(756,290,'#fbf0dc'),(792,292,'#fff'),(832,296,'#fffaf0'))]
# ---- on the sea: a ferry far away, a sail, a fishing boat with two men, a turtle in the clear water, a school of fish
G(70,300,.42);P('M-90 0H94L80 22H-78Z','#fff');P('M-90 8H90L86 14H-86Z','#2f6a8f');R(-66,-20,120,20,'#fff');[R(-60+i*14,-14,8,7,'#41608a') for i in range(8)];R(-40,-38,70,18,'#fff');R(0,-58,20,20,'#e0a83a');Z()
sail(330,336,.42,'#fff6e2');sail(452,304,.2,'#c9452f')
def boatmen(x,y,s):
    E(x,y+10*s,96*s,11*s,'#1f6a74','opacity=".4"');bust(x-34*s,y-20*s,92*s,'#c9452f','#4a3426',hair='#b9b4ad',skin=SKIN[1],hat='flat',arms=[(HOLD,None),(FW,None)]);bust(x+30*s,y-22*s,92*s,'#2f5f7a','#4a3426',hair='#4a3426',skin=SKIN[2],hat='wool',hatc='#e0a83a',arms=[(FW,None),(HOLD,None)])
    rowboat(x,y,1.35*s,'#2c7fd0','#f4b41a');L(f'M{x+76*s} {y-62*s}L{x+128*s} {y-128*s}',  '#8d5a36',3*s);L(f'M{x+128*s} {y-128*s}Q{x+134*s} {y-60*s} {x+132*s} {y+4*s}','#fff',1.3)
boatmen(150,424,.86)
def turtle(x,y,s,f=1,r=0):
    G(x,y,s,f,r);E(6,30,52,12,'#1f7a74','opacity=".35"');[P(d,'#6f7a4a') for d in('M26 -14Q50 -42 74 -46Q66 -20 34 -4Z','M26 14Q48 40 70 48Q66 22 36 6Z','M-34 -14Q-52 -26 -64 -24Q-56 -8 -36 -4Z','M-34 14Q-50 26 -62 26Q-56 10 -36 4Z')];E(0,0,46,32,'#7a4f2f');E(0,-1,41,28,'#a06a3c');[P(f'M{a} {b-9}l9 5v9l-9 5l-9 -5v-9Z','#c4864e') for a,b in((-24,0),(-2,0),(20,0),(-13,-15),(9,-15),(-13,15),(9,15))];E(58,0,15,11,'#8f8a55');C(64,-4,2,'#1b1513');[C(a,b,2.4,'#a9a86a') for a,b in((54,3),(50,-4),(60,5))];Z()
turtle(116,690,1.12,1,-14);turtle(400,560,.62,1,16)
random.seed(21);[fish(x,y,.42,c,'#5d7f98',1,rnd(-10,6)) for x,y,c in((236,716,'#c9d8d9'),(272,700,'#a9c4cc'),(282,730,'#c9d8d9'),(318,712,'#a9c4cc'),(246,744,'#a9c4cc'),(316,744,'#c9d8d9'),(352,726,'#c9d8d9'))]
[(C(x,y,16*k,'#4a4038'),[L(f'M{x} {y}L{x+20*k*math.cos(a*.7):.0f} {y+20*k*math.sin(a*.7):.0f}','#4a4038',2.4) for a in range(9)]) for x,y,k in((34,860,.9),(70,874,.7))];
with evergreen():[L(f'M{x} 900Q{x-14+i*3} {870-i*6} {x+6-i*4} {838-i*5}',c,5) for x in(130,176,20) for i,c in enumerate(('#5f7a3f','#7f8f45','#4f6a3a'))]
gull(250,560,1.1,-1);gull(60,560,.8);duck(1000,1000,.1)
def starf(x,y,s,c):P('M'+'L'.join(f'{x+s*(1 if i%2==0 else .42)*math.sin(i*.6283):.1f} {y-s*(1 if i%2==0 else .42)*math.cos(i*.6283):.1f}' for i in range(10))+'Z',c)
starf(300,876,19,'#d9623a');starf(358,884,12,'#e8a23c')
# ---- few people on the wide sand
# couple walking away along the water, barefoot, jumpers, shoes in the hand
back(640,560,128,'#b5452f','#d9c08a','#b9b4ad',SKIN[1],arms=[('M-19 -110Q-28 -90 -25 -72',None),('M19 -110Q30 -92 33 -78',None)],shorts=True,hat='flat');back(690,556,120,'#e8dcc0','#4f6f9a','#d9d5cc',SKIN[0],arms=[('M-19 -110Q-28 -92 -29 -76',None),('M19 -110Q27 -90 25 -72',None)],shorts=True,bun=True);G(709,500,.8);P('M-8 -4H6L8 12H-6Z','#8a4a2c');P('M2 -2H14L14 14H4Z','#a55a35');Z()
for i in range(9):x=628+i%2*16-i*1.5+(0);y=584+i*34;E(x,y,5+i*.5,8+i*.7,'#b0803f','opacity=".6"');E(x+56+i*2,y+8,5+i*.4,7.5+i*.6,'#b0803f','opacity=".6"')
# rider on a brown horse further on
horse(706,424,.62,'#7a4a2c','#2f2018',-1,rider=lambda:bust(0,-84,112,'#2f6a8f','#e8dcc0','#4a3426',SKIN[0],neck='#e0a83a',hat='cap',arms=[('M18 -110Q30 -90 44 -88',None),('M-18 -110Q6 -84 40 -84',None)]));person(612,372,44,'#e0a83a','#3f4f6a','#8a5a2c');dog(640,376,.26)
# painter at her easel: the islet on the canvas
person(832,640,156,'#3f7a7a','#6a4a7a','#8a5a2c',SKIN[0],skirt=True,hat='straw',neck='#c9452f',arms=[(FWL,None),('M18 -110Q30 -88 12 -82',None)]);G(752,664,1);L('M-34 0L-6 -138M38 0L8 -138M2 -132V-20','#8d5a36',5);R(-46,-124,92,66,'#fff');R(-46,-124,92,30,'#f3cf9a');R(-46,-94,92,18,'#2f8fa8');P('M46 -58H-10Q4 -80 24 -94H46Z','#efc27a');P('M-30 -94Q-6 -104 10 -108L20 -94Z','#7d7164');C(-30,-112,6,'#fff6d6');R(-46,-124,92,66,'none','stroke="#a5703a" stroke-width="4"');R(-46,-56,92,6,'#8d5a36');Z();L('M786 538l-18 12','#a5703a',3.4)
# sanderlings running from the wave
def wader(x,y,s,f=1):G(x,y,s,f);L('M-3 -10L-8 4M4 -10L10 3','#2b2b2b',2.4);P('M-24 -18Q-10 -32 10 -26L16 -18Q8 -6 -8 -8Z','#fff');P('M-28 -18Q-12 -32 8 -26Q0 -16 -28 -18Z','#a9a49a');C(15,-27,7.5,'#fff');P('M9 -30Q14 -37 21 -31Q16 -28 9 -30Z','#a9a49a');L('M22 -26L34 -24','#2b2b2b',2.6);C(17,-28,1.4,'#111');Z()
for x,y,s,f in((548,690,1,1),(590,712,1.05,1),(552,744,1.1,1),(546,610,.8,1),(580,628,.8,-1)):wader(x,y,s,f)
# driftwood with a sleeping cat's place taken by a basket, shells, dog with a stick
def drift(x,y,s):G(x,y,s);E(0,4,92,9,'#000','opacity=".16"');P('M-92 -6Q-40 -30 10 -22L44 -48L52 -44L30 -20Q70 -22 94 -10L90 2Q30 8 -30 4Q-70 6 -92 -6Z','#a58f78');P('M-92 -6Q-40 -30 10 -22L16 -14Q-40 -18 -92 -6Z','#c9b59c');L('M-60 -8Q-20 -14 20 -8M-20 0Q20 -4 66 -4','#7d6956',2.4);Z()
drift(806,776,1.05);bust(796,758,146,'#8a4a8f','#4a3426','#d9d5cc',SKIN[0],neck='#e8dcc0',hat='straw',arms=[('M-18 -110Q-30 -88 -6 -82',None),('M18 -110Q28 -88 8 -82',None)]);G(786,752,1);P('M-18 -14L2 -10V12L-18 8ZM22 -14L2 -10V12L22 8Z','#fff6e2');P('M-18 -14L2 -10V12L-18 8Z','#e0d2b4');Z();P('M756 760Q796 744 840 760L852 800Q800 812 748 800Z','#4f6f9a');P('M748 800Q800 812 852 800L850 808Q800 820 750 808Z','#3a5579');[L(f'M{760+i*18} {756+abs(2-i)}l{-6+i*3} 44','#e8dcc0',3,'opacity=".7"') for i in range(5)];E(772,812,11,6,SKIN[0]);E(824,812,11,6,SKIN[0])
dog(596,872,.92,'#f3ead8','#8a5a36');L('M610 818L656 826','#8d5a36',6)
def shell(x,y,s,c='#f3cdb8',r=0):G(x,y,s,1,r);P('M0 0Q-22 -8 -20 -24Q-10 -36 0 -34Q10 -36 20 -24Q22 -8 0 0Z',c);[L(f'M0 -2L{a} {b}','#c98f78',2) for a,b in((-14,-24),(-7,-30),(0,-32),(7,-30),(14,-24))];Z()
shell(706,884,1.0,'#f3cdb8',-14);shell(744,866,.7,'#fff0dc',20);starf(690,832,14,'#d9623a');G(866,886,1);P('M-26 0Q-30 -26 -4 -32Q22 -30 26 -8Q18 4 -26 0Z','#e8c9a0');P('M-4 -32Q22 -30 26 -8Q8 -14 -4 -32Z','#fbe6c9');L('M-20 -8Q-14 -24 0 -26M-12 -4Q-4 -18 8 -20','#b5855a',2.4);P('M26 -8L44 0L22 2Z','#e8c9a0');Z()
stand(890,560,.8,-1) if 0 else gull(862,452,1.0,-1)
