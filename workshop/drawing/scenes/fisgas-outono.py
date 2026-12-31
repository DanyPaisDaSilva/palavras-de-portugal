# from the photo: a huge grey wall of rock with lichen, the water coming down at the right in two steps with a pool between, pines on top, mossy stones in front
skyf('rainy',204,420);GR='grass';SK=1
lowsun(120,84,36);fc(330,70,.8);fc(610,50,.62);fc(800,110,.6);vee(500,150,1.1,9)
ridge(236,20,'#8fa0a5',4,x1=420);ridge(280,14,'#7a8a80',6,x1=420)
RK=('#7f7a72','#6b665f','#98928a','#8b8570','#a59f8f','#75705f');LI=('#b5b04a','#a59a3a','#c9b85a')
def face(d,c,seed,n,x0,x1,y0,y1,sl):
    """rock wall: outline d, cracked into slabs leaning by sl"""
    r=random.Random(seed);k=len(o);A(f'<clipPath id="f{k}"><path d="{d}"/></clipPath>');P(d,c);A(f'<g clip-path="url(#f{k})">')
    for y in range(int(y0),int(y1),30):
        for x in range(int(x0),int(x1),52):
            a=x+r.uniform(-16,16);b=y+r.uniform(-9,9);w=r.uniform(44,84);h=r.uniform(22,46);q=r.choice(RK);P(f'M{a:.0f} {b:.0f}l{w*.5:.0f} {-h*.6*sl:.0f}l{w*.5:.0f} {h*.2:.0f}l{-w*.12:.0f} {h*.7:.0f}l{-w*.62:.0f} {h*.42*sl:.0f}Z',q);P(f'M{a:.0f} {b:.0f}l{w*.5:.0f} {-h*.6*sl:.0f}l{w*.5:.0f} {h*.2:.0f}l{-w*.5:.0f} {h*.24:.0f}Z','#fff','opacity=".16"');L(f'M{a:.0f} {b+h*.5:.0f}l{w*.3:.0f} {h*.42:.0f}l{w*.6:.0f} {-h*.36*sl:.0f}','#3f3a34',2.4,'opacity=".55"')
            if r.random()<.33:E(a+w*.4,b+h*.1,r.uniform(7,16),r.uniform(3,6),r.choice(LI),f'opacity=".85" transform="rotate({-20*sl:.0f} {a+w*.4:.0f} {b:.0f})"')
    Z()
# dark gorge at the left, far wall
P('M0 330Q120 300 230 330L330 900H0Z','#4f524c');face('M0 350Q110 318 210 344L330 700L300 900H0Z','#5a5a52',3,1,-40,340,350,900,1)
P('M0 330Q110 306 210 336L330 900H0Z','#2b2f2f','opacity=".42"')
# main wall, rising to the right with the pines on its edge
face('M150 900L210 520L250 400L330 330L450 262L560 224L700 206L900 180V900Z','#7a756c',8,1,140,960,190,920,1)
P('M150 900L210 520L250 400L330 330L400 292L372 420L330 560L300 740L290 900Z','#2f302e','opacity=".3"')
with evergreen():
    [pine(x,y,s) for x,y,s in((352,330,.5),(410,300,.56),(470,268,.6),(540,240,.62),(612,226,.7),(690,214,.66),(850,196,.8),(776,206,.6))]
# ferns and scrub: rust, yellow and brown
def scrub(x,y,r,c=None):
    c=c or pick([('#9a4f28','#c4702f','#e09a45'),('#a57a28','#cfa238','#ecc75a'),('#7a4a2c','#a5693a','#c98f55'),('#8f8a3a','#aba545','#cfc85f')]);bush(x,y,r,*c)
    [L(f'M{x+rnd(-r,r):.0f} {y-rnd(0,r):.0f}q{rnd(-8,8):.0f} -12 {rnd(-12,12):.0f} -18',c[2],2.4) for _ in range(6)]
k0=len(o)
for x,y,r in((436,330,22),(500,300,20),(330,420,24),(410,470,26),(300,560,22),(480,560,28),(380,640,26),(556,420,22),(520,690,26),(440,770,30),(860,300,28),(880,430,26),(842,540,24),(884,640,28),(610,280,18),(300,820,26),(230,700,22),(90,430,20),(60,560,24),(140,620,20)):scrub(x,y,r)
KEEP.append((k0,len(o)))
# the Olo coming down in two steps
def fall(d,ls,w):P(d,'#e4f2f6');[L(l,('#fff','#a9d5e2','#cfe8ef')[i%3],w) for i,l in enumerate(ls)]
P('M640 256L786 250L812 470L628 480Z','#4a4640','opacity=".55"');P('M596 486L770 490L760 720L560 730Z','#4a4640','opacity=".55"')
fall('M668 258L756 254Q764 330 790 398Q800 430 792 470H652Q650 420 662 380Q678 320 668 258Z',[f'M{674+i*11} 258Q{676+i*13} 350 {660+i*18} 468' for i in range(8)],6)
[rock(x,y,r,c) for x,y,r,c in((648,272,24,'#6b665f'),(772,268,26,'#7f7a72'),(690,262,13,'#98928a'),(724,262,11,'#8b8570'))];E(716,482,104,20,'#5f97a5');E(716,478,92,14,'#7fb5c0');[C(716+rnd(-80,80),472+rnd(-7,9),rnd(6,14),'#fff') for _ in range(24)]
fall('M640 494H742Q746 560 716 620Q700 670 708 724H566Q570 660 602 610Q636 560 640 494Z',[f'M{646+i*13} 496Q{640+i*13} 580 {600+i*15} 630Q{578+i*17} 680 {574+i*18} 722' for i in range(8)],6.5)
i='po';A(f'<defs>{grad(i,(0,"#7fb5bd"),(1,"#2f6470"))}</defs>');P('M470 738Q600 704 760 726Q880 740 900 790V900H380Q400 780 470 738Z',f'url(#{i})');[C(640+rnd(-90,90),734+rnd(-10,14),rnd(7,16),'#fff') for _ in range(34)];ripples(764,890,12,'#d5eaee',x0=440,x1=890);mist(520,700,230,.45);mist(650,452,200,.35)
litter(470,880,770,880,18,2)
# buzzard, goats of the mountain
G(200,196,1,1,-8);P('M0 0Q-34 -26 -84 -18L-104 -6L-86 -4L-100 8L-80 6L-88 18Q-50 10 -14 14Z','#7a5230');P('M0 0Q34 -26 84 -18L104 -6L86 -4L100 8L80 6L88 18Q50 10 14 14Z','#94683e');E(0,4,12,20,'#5a3a22');P('M-9 20L0 38L9 20Z','#e0c8a5');C(0,-16,7,'#c9a070');P('M-3 -20L0 -30L3 -20Z','#f4b41a');Z()
goat(452,434,1.05,1,'#8a6a4a');goat(846,404,.95,-1,'#efe6d6');goat(556,560,1.1,-1,'#5a4636')
# mossy boulders where the walkers stand
def boulder(x,y,w,h,c='#7f7a70'):
    P(f'M{x-w*.5} {y}Q{x-w*.52} {y-h*.7} {x-w*.25} {y-h}Q{x+w*.1} {y-h*1.12} {x+w*.36} {y-h*.8}Q{x+w*.54} {y-h*.4} {x+w*.5} {y}Z',c);P(f'M{x-w*.5} {y}Q{x-w*.52} {y-h*.7} {x-w*.25} {y-h}Q{x-w*.3} {y-h*.4} {x-w*.12} {y}Z','#000','opacity=".2"');P(f'M{x-w*.36} {y-h*.86}Q{x-w*.1} {y-h*1.12} {x+w*.36} {y-h*.8}Q{x+w*.2} {y-h*.62} {x+w*.02} {y-h*.72}Q{x-w*.16} {y-h*.58} {x-w*.36} {y-h*.86}Z','#9aa03f');[E(x+rnd(-.3,.3)*w,y-h*rnd(.2,.6),rnd(6,13),rnd(3,6),pick(LI),'opacity=".8"') for _ in range(5)]
kb=len(o);boulder(60,900,260,190);boulder(240,900,240,130,'#8a857a');boulder(410,900,180,84,'#757067');boulder(830,900,200,90,'#86817a');KEEP.append((kb,len(o)))
person(60,712,176,'#c9452f','#3f3a44','#8a5a2c',SKIN[0],hat='wool',hatc='#2f6a8f',neck='#e8b23a',arms=[(HOLD,None),(UPR,None)]);person(140,742,180,'#2f5f7a','#4a3a30','#4a3426',SKIN[1],hat='cap',arms=[(HIP,None),(FW,None)],neck='#c9452f');L('M188 624L196 760','#8d5a36',6);R(118,648,0.1,.1,'#000')
person(262,776,120,'#e8b23a','#2f5f8f','#4a3426',SKIN[2],hat='wool',hatc='#b5452f',arms=[(UP,None)]);dog(338,800,.8,'#4a3f3a','#2b2320');shroom(430,834,1);shroom(454,838,.75,'#c9452f',True);squirrel(836,816,1.1,-1);robin(776,846,1);litter(20,340,770,890,16,1.7)
