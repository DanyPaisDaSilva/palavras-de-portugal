# from the photo: Santa Clara-a-Velha from the terrace above the excavated cloister. Gabled belfry with one open arch left of the middle, round rose window right of it,
# tall pointed double windows between buttresses, two bands of red tiles, pointed doorway at the foot of the tower, square basin and low mossy walls in front, houses on the hill at the left
skyf('rainy',303,420);GR='none';SK=2;GREEN=.12
W=('#d9b272','#a8803f','#efd29a','#c49a58');RO='#b5452f'
def dc(x,y,s,a='#c9d3d8',b='#8fa3b0'):pc(x,y,s,a,b)
dc(110,60,.86);dc(300,40,.7,'#dfe4e2','#9fb0ba');dc(620,56,.92,'#dfe4e2','#9fb0ba');dc(806,96,.78);dc(240,150,.5,'#e9e6d8','#aab7bd');dc(700,140,.56,'#e9e6d8','#aab7bd');dc(520,150,.36)
starlings(560,150,46,70,34,4);vee(196,92,1.05,7);blowing(4,470,560,40,120,1.1);blowing(3,840,890,170,230,1.1);birds((400,150,1.1),(352,124,.9))
A('<g transform="translate(-64 74) scale(1.07)">')
# hill with white houses and autumn trees
P('M40 270V120Q120 86 210 112T340 150L420 190V270Z','#8a8a52');woods(140,26,9,16,16,50,330)
house(60,150,140,34,'#f3ecdf',RO,n=7,rows=1);house(196,158,66,30,'#efe6d6','#a8432f',n=3,rows=1)
with evergreen():
    R(179,96,4,60,'#5a4034')
    for j in range(6):w=15-j*2.1;y=150-j*11;P(f'M{181-w} {y}Q181 {y-13} {181+w} {y}Q181 {y-5} {181-w} {y}Z','#2f5f45');P(f'M181 {y-7}Q{181+w*.6} {y-6} {181+w} {y}Q181 {y-4} 181 {y-7}Z','#4a8560')
ft(346,186,.62,'orange');ft(312,170,.5,'gold');ft(74,176,.5,'red');ft(250,178,.46,'brown')
P('M60 252V198H132V252Z','#e8ded0');P('M52 200L74 184H128L140 200Z','#a8432f')
def oldh(x,y,w,h,c,rf,cd,n,rows=2):
    R(x,y-h,w,h,c);R(x,y-h,w*.3,h,'#000','opacity=".08"');P(f'M{x-5} {y-h}L{x+w*.3} {y-h-w*.24}H{x+w*.86}L{x+w+5} {y-h}Z',rf);P(f'M{x-5} {y-h}L{x+w*.3} {y-h-w*.24}L{x+w*.42} {y-h}Z','#000','opacity=".2"');R(x+w*.6,y-h-w*.34,7,14,'#e8ded0')
    for i in range(n):
        for j in range(rows):win(x+w*(i+.5)/n-4,y-h+9+j*(h/rows),8,13,'#fff','#4a5a6a')
    [E(x+rnd(6,w-6),y-rnd(6,h-8),rnd(4,8),rnd(3,6),cd,'opacity=".3"') for _ in range(8)]
oldh(88,244,134,64,'#e9e4da','#b5452f','#8f8a80',4);oldh(214,238,70,46,'#8f7358','#7a4a35','#5a4636',3);oldh(276,238,66,74,'#dfe3e6','#8a4a3a','#aab4bc',2,3)
L('M214 236h70M214 226h70','#4a3a30',2.4);[L(f'M{218+i*8} 226v10','#4a3a30',1.6) for i in range(8)]
# houses at the right of the church
house(862,250,40,34,'#efe6d6',RO,n=2,rows=1);house(884,254,86,60,'#f3efe6','#a8432f',n=4,rows=2);ft(864,206,.7,'gold')
R(180,300,150,46,'#d2c8b4');P('M40 246H330V306H40Z','#efe9de');R(40,244,290,7,'#d5ccbc');[E(rnd(60,310),rnd(262,300),rnd(8,20),rnd(3,7),'#b9b0a0','opacity=".35"') for _ in range(12)]
with evergreen():GP('M40 276Q120 280 204 308L190 332H40Z','#5f9a45','#3f7a38');[bush(x,250,8,'#3a6a45','#55905a','#8ab56a') for x in(152,170,232,250,300)]
L('M206 268l44 32M206 278l44 32','#8a8f94',2.4);[L(f'M{210+i*9} {271+i*6.5}v10','#8a8f94',1.6) for i in range(5)]
# ----- the church
P('M318 196L378 147L392 158V200Z',W[2]);P('M330 194L380 156L388 162V200H330Z',W[1],'opacity=".5"')
P('M356 186L372 168L505 160L833 149V170L505 180L340 194Z',RO);P('M356 186L372 168L505 160L833 149V152L505 163L374 171Z','#d9694a')
P('M330 196L345 187L505 177L833 171V188L505 191Z','#c4523a');P('M345 187L505 177L833 171V167L505 173L352 183Z',W[2])
[L(f'M{372+i*11.5:.0f} {168-i*.46:.1f}l-2 13M{360+i*12:.0f} {186-i*.36:.1f}l-2 {8+i*.18:.1f}','#8f3524',1.5,'opacity=".55"') for i in range(40)]
P('M318 196L505 191L850 187V350H318Z',W[0]);bricks(320,196,526,92,190,W[1],.38);bricks(320,196,526,92,70,W[2],.7)
P('M600 286Q700 300 850 280V358H596Z','#c9b591');bricks(600,296,250,56,60,'#93805f',.6);[E(rnd(600,846),rnd(286,304),rnd(7,16),rnd(4,8),'#ded0b2') for _ in range(26)];bricks(318,290,110,50,24,'#93703a',.5)
R(318,192,532,5,W[2]);[R(322+i*11,197,5,4,W[1]) for i in range(48)]
P('M833 187V137H849V190Z',W[2]);P('M833 187V137H838V190Z',W[1]);L('M843 137V112','#6d7378',2)
def lanc(x,y,w,h,double=True,light=False):
    d=f'M{x-4} {y+h+2}V{y+w*.7}Q{x-3} {y+w*.1} {x+w/2} {y-7}Q{x+w+3} {y+w*.1} {x+w+4} {y+w*.7}V{y+h+2}Z';P(d,W[2]);P(f'M{x} {y+h}V{y+w*.75}Q{x+1} {y+w*.2} {x+w/2} {y}Q{x+w-1} {y+w*.2} {x+w} {y+w*.75}V{y+h}Z','#a9bcc6' if light else '#3a332e')
    if double:R(x+w/2-1.5,y+w*.7,3,h-w*.7,W[2]);C(x+w/2,y+w*.48,2.6,W[2])
lanc(348,208,15,58,False);lanc(407,206,15,52);lanc(614,204,22,58);lanc(695,204,22,60);lanc(780,206,23,60,light=True)
def butt(x,w,y0,y1):R(x,y0,w,y1-y0,W[0]);R(x,y0,w*.3,y1-y0,W[1],'opacity=".7"');R(x+w*.86,y0,w*.14,y1-y0,W[2]);P(f'M{x-2} {y0}L{x+4} {y0-9}H{x+w-4}L{x+w+2} {y0}Z',W[2]);P(f'M{x-5} {y1}L{x} {y1-26}H{x+w}L{x+w+5} {y1}Z',W[3])
butt(368,22,204,334);butt(645,32,206,292);butt(729,32,204,294)
C(546,223,20,W[2]);C(546,223,16,'#3a332e');[C(546+10*math.cos(a*.785),223+10*math.sin(a*.785),3.9,W[2]) for a in range(8)];[C(546+10*math.cos(a*.785),223+10*math.sin(a*.785),2.4,'#5a6f7a') for a in range(8)];C(546,223,4,W[2])
for x,w,y in((598,40,314),(674,50,316),(758,74,320)):P(f'M{x} {y+40}V{y+16}Q{x+w/2} {y-16} {x+w} {y+16}V{y+40}Z','#7f6a4a');P(f'M{x+4} {y+40}V{y+18}Q{x+w/2} {y-8} {x+w-4} {y+18}V{y+40}Z','#5a4a36')
# the belfry
R(423,150,82,188,W[0]);R(423,150,20,188,W[1],'opacity=".55"');bricks(442,160,60,170,46,W[1],.42);bricks(442,160,60,170,16,W[2],.7);P('M423 152V118L459 52L503 116V152Z',W[0]);P('M423 152V118L459 52L463 58L434 120V152Z',W[1],'opacity=".5"');P('M417 120L459 47L509 118L503 121L459 58L423 124Z',W[2]);R(419,148,90,6,W[2])
P('M446 150V118Q446 104 459 98Q472 104 472 118V150Z','#dfe8ea');P('M446 150V118Q446 104 459 98Q452 110 452 124V150Z',W[1]);L('M446 150V118Q446 104 459 98Q472 104 472 118V150',W[2],3)
R(462,246,11,26,'#a5662f');R(464,212,7,13,'#3a332e');R(466,180,5,12,'#3a332e');R(405,300,14,8,'#3a332e');P('M505 150V338H510V152Z','#000','opacity=".18"')
# pointed doorway
for k,c in enumerate((W[2],W[1],W[2],W[1],'#241d19')):q=k*4.6;P(f'M{498+q} 340V{304+q*.4}Q{502+q} {284+q} 525 {274+q}Q{548-q} {284+q} {552-q} {304+q*.4}V340Z',c)
# wall with the tall arch at the right, grass bank behind it
with evergreen():GP('M846 262H906V372H846Z','#6f9a4a','#4f7a3a');[bush(x,268,8,'#3a6a45','#55905a','#8ab56a') for x in(874,890,904)]
R(846,284,60,80,'#c9b591');bricks(848,290,56,64,16,'#93805f',.6);P('M842 288L850 280H906V288Z','#efe4c8');P('M856 364V316Q858 298 876 296Q895 298 897 316V364Z','#efe0bd');P('M860 364V318Q862 303 876 301Q891 303 893 318V364Z','#6f5c42');P('M860 364V318Q862 303 876 301Q868 312 868 330V364Z','#3f342a')
# ----- cloister floor: old red tiles
P('M40 332L240 330Q420 344 600 344L906 356V640H40Z','#b98a68')
r=random.Random(6);k=len(o);A(f'<clipPath id="f{k}"><path d="M40 334L240 332Q420 346 600 346L820 356L700 470L300 440L40 410Z"/></clipPath><g clip-path="url(#f{k})">')
for _ in range(120):x,y=r.uniform(40,820),r.uniform(336,470);w=r.uniform(16,46);P(f'M{x:.0f} {y:.0f}l{w:.0f} {w*.08:.0f}l{-w*.25:.0f} {w*.2:.0f}l{-w:.0f} {-w*.06:.0f}Z',r.choice(('#d9a08a','#c47f64','#a86a4c','#e3bba2','#8f6a4a','#cfa98a')))
Z()
def stump(x,y,w,h,c='#d9d0bf'):R(x-w/2,y-h,w,h,c);R(x-w/2,y-h,w*.3,h,'#8f8674','opacity=".6"');P(f'M{x-w/2-2} {y-h}L{x-w/2+4} {y-h-6}H{x+w/2+2}L{x+w/2} {y-h}Z','#f0e9da');E(x+w*.1,y-h*.3,w*.22,h*.12,'#a09a86','opacity=".7"')
P('M40 340L310 316L312 330L40 358Z','#a59a7f');P('M40 336L310 312L312 318L40 344Z','#ddd3bd')
for x,y in((62,362),(100,358),(140,354),(200,350),(256,344),(300,340),(404,342),(456,346),(540,350)):stump(x,y,24,19)
# the square basin
P('M233 374L352 346L488 361L376 394Z','#a89c7c');P('M233 374L376 394V402L233 381ZM376 394L488 361V368L376 402Z','#6f6750');P('M254 374L354 352L464 363L372 387Z','#5f6a3f')
with evergreen():P('M266 375L356 357L450 365L370 384Z','#7aa04a');P('M290 374L352 362L420 368L364 379Z','#a9c4c9');L('M312 372q14 -4 28 0t28 0','#e4f1f5',2)
for x,y,w in((536,372,23),(519,402,27)):E(x,y+4,w,9,'#6f6750');E(x,y,w,9,'#c9bfa8');E(x,y,w*.72,6,'#5f5a4c');E(x,y,w*.3,3,'#b9ae98')
stump(302,452,48,44,'#b0a58e');E(494,424,24,12,'#a59a88')
# arcade stumps and the little fountain at the right
with evergreen():P('M546 428Q640 408 716 420L700 452L560 450Z','#7a9a4a')
P('M838 362L904 366L890 478L796 474Z','#d9c49a');[L(d,'#a88f60',1.8) for d in('M832 378l68 3M824 398l72 3M816 420l78 3M806 446l86 2M858 364l-26 110M880 365l-14 112',)]
for x,y,w,h in((632,412,54,50),(676,398,28,44),(640,362,20,26),(734,358,22,20),(776,452,38,50),(800,432,34,60),(822,404,26,50),(792,392,22,38)):stump(x,y,w,h,'#cfc6b2')
E(723,410,34,12,'#8f8468');E(723,406,34,12,'#cfc2a4');E(723,406,26,8,'#7f8f8a');R(718,384,10,20,'#b9ac90');E(723,384,24,6,'#d9cdb2');E(723,383,17,3.6,'#9fc0c8')
# low walls: light lichen on top, dark and mossy at the side
def low(ps,h,t=16,c=('#8d8168','#ddd4be','#6a604b'),seed=1,moss=True):
    """ps: points of the front edge of the top from left to right"""
    r=random.Random(seed);d='M'+'L'.join(f'{a} {b}' for a,b in ps);P(d+'L'+'L'.join(f'{a} {b+h}' for a,b in reversed(ps))+'Z',c[0])
    for (a,b),(e,f) in zip(ps,ps[1:]):
        n=int((e-a)*h/330)
        for _ in range(n):q=r.random();x=a+(e-a)*q;y=b+(f-b)*q+r.uniform(4,h-7);R(x-9,y,r.uniform(10,20),6,r.choice((c[2],'#a89c80','#7a6f58')),'rx="2"')
        if moss:
            i=len(o)
            for _ in range(max(2,n//4)):q=r.random();x=a+(e-a)*q;y=b+(f-b)*q+r.uniform(h*.2,h*.9);E(x,y,r.uniform(7,18),r.uniform(3,7),r.choice(('#5f7a3a','#7a9a45','#4a6535')),'opacity=".75"')
            KEEP.append((i,len(o)))
    P(d+'L'+'L'.join(f'{a+5} {b-t}' for a,b in reversed(ps))+'Z',c[1]);[(lambda q,i:E(ps[i][0]+(ps[i+1][0]-ps[i][0])*q,ps[i][1]+(ps[i+1][1]-ps[i][1])*q-t*.5,r.uniform(7,15),r.uniform(2,4.5),r.choice(('#f2ecdc','#b9ae94','#a8a290'))))(r.random(),r.randrange(len(ps)-1)) for _ in range(9*(len(ps)-1))]
low([(40,440),(118,424)],58,14,seed=2);P('M118 424V482L206 500V446Z','#7a6f58');low([(122,412),(252,440)],62,14,seed=3)
P('M180 500V470Q190 446 206 452V500Z','#3f362c');[R(x,466,9,38,'#cfc2a4') for x in(210,226)];P('M196 464Q202 436 230 440L240 450L236 468H206Z','#cfc2a4')
P('M240 474L316 462L330 520L232 512Z','#dcc9a0');[L(d,'#a88f60',1.6) for d in('M240 486l82 -8M238 498l88 -4M262 471l-4 42M290 467l4 48',)]
low([(386,446),(520,466),(576,484),(780,508),(906,520)],96,20,seed=5)
low([(318,440),(388,446)],78,18,seed=6);P('M576 484V600L540 566V474Z','#5f5642')
# floor of the small rooms: moss, grass and leaves
with evergreen():P('M40 520L230 520L330 560L560 560L620 590L906 604V680H40Z','#6f8f42');[E(rnd(60,890),rnd(566,664),rnd(16,40),rnd(4,9),pick(('#86a84e','#5a7a38','#9cb85c'))) for _ in range(26)]
P('M764 604V560Q768 524 834 520Q898 524 900 566V604Z','#d8ccb0');[P(f'M{834+66*math.cos(a):.0f} {566-46*math.sin(a):.0f}L{834+52*math.cos(a):.0f} {568-32*math.sin(a):.0f}','none','stroke="#8d8168" stroke-width="2"') for a in[k*.349 for k in range(1,9)]];P('M782 604V566Q786 540 834 536Q880 540 884 570V604Z','#c9ac7a')
r=random.Random(2);k=len(o);A(f'<clipPath id="ar{k}"><path d="M782 604V566Q786 540 834 536Q880 540 884 570V604Z"/></clipPath><g clip-path="url(#ar{k})">');[R(780+i*17+(j%2)*8,538+j*11,15,9,r.choice(('#e6d5ae','#d6bf90','#c2a874','#efe2c2')),'rx="2"') for i in range(-1,7) for j in range(7)];P('M782 604V566Q786 540 834 536Q800 552 796 604Z','#000','opacity=".22"');Z()
low([(40,528),(150,560),(312,612)],58,20,seed=7);low([(312,612),(430,560),(566,502)],50,20,seed=8)
for x,y,w,h in((106,496,44,46),(256,590,48,78),(546,584,42,40),(640,606,46,34)):stump(x,y,w,h,'#a89c84')
Z()
litter(20,880,420,470,14,.9);litter(130,560,470,560,16,1.2);litter(380,890,680,770,30,1.6);litter(10,270,560,610,12,1.2);litter(10,240,690,760,12,1.5)
# visitors in the ruins
person(394,534,58,'#2f6a8f','#3a3340','#4a3426',SKIN[1],neck='#e8b23a',arms=[(DN,None),(DNR,None)]);person(424,536,54,'#8a4a8f','#2d3340','#b06a2c',SKIN[0],arms=[(DN,None),(UPR,None)]);umbrella(439,487,.6,'#d9362b','#f4b41a')
person(700,574,62,'#3f7a52','#5a4636','#b9b4ad',SKIN[0],arms=[(FWL,None),(HOLD,None)],hat='flat',neck='#c9452f');cat(478,556,.44,'#e08a3a','#b9682a');robin(604,590,.8)
person(520,748,92,'#e0a83a','#3f4a5a','#6b3f22',SKIN[0],arms=[(UP,None),(HOLDR,None)],hat='wool',hatc='#c9452f',neck='#2f6a8f');leaf(498,654,1.3,'#c9553a',10,'maple');rabbit(440,742,.0001) if 0 else None
puddle(690,744,52);hedgehog(586,776,.9,-1)
# the terrace from which we look: wall, railing, visitors seen from behind with umbrellas
P('M0 806H900V900H0Z','#8f8577');R(0,800,900,16,'#d9d0bf');R(0,816,900,6,'#6f6658');[L(f'M{x} 822V900','#6f6658',2) for x in range(60,900,128)];[E(rnd(0,900),rnd(836,892),rnd(8,20),3,'#a59b8c') for _ in range(30)]
litter(430,890,836,892,16,1.6)
back(150,888,172,'#c9452f','#3a3340','#8a5a2c',SKIN[0],arms=[('M-18 -108Q-36 -92 -30 -70',None),('M18 -110Q34 -100 34 -122',None)],bun=True);umbrella(189,748,1,'#2c7fd0','#e8f1f8',4)
back(262,892,184,'#4f5f4a','#3a3340','#4a3426',SKIN[1],arms=[('M-18 -108Q-34 -92 -28 -70',None),('M18 -108Q34 -92 28 -70',None)],hat='flat')
back(364,890,122,'#f0b429','#2f6a8f','#b06a2c',SKIN[0],arms=[('M-18 -110Q-34 -124 -34 -146',None),('M18 -108Q32 -92 28 -70',None)])
back(764,890,172,'#6a4a7a','#2d3340','#b9b4ad',SKIN[0],arms=[('M-18 -110Q-34 -100 -34 -122',None),('M18 -108Q36 -92 30 -70',None)],bun=True);umbrella(725,750,1,'#3f7a52','#f4e2bf',-5)
dog(462,892,.92,'#fff','#8a5a36');pumpkin(862,802,.8);pumpkin(496,802,.0001) if 0 else None;basket(610,890,1,'chestnuts');burr(668,880,.9);nut(690,884,1,20)
