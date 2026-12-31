# from the photo: church and the top flights seen from below left: two carved granite towers each with a clock, white panels, curved gable with statues and cross, zigzag stairs with balustrades and vases, big panel of blue tiles, tall conifers at the right, clipped bush at the left
skyf('fall',237,520);GR='floor';SK=2
lowsun(330,64,34);fc(90,70,.6);fc(716,66,.66);fc(584,196,.54);fc(40,190,.44);birds((420,60,1.1),(612,142,1.1),(560,148,.8),(120,140,1),(770,150,1));vee(604,58,1.5,7);[leaf(a,b,1.7,c,g,'maple') for a,b,c,g in((546,104,'#d9822b',20),(622,26,'#c9452f',-30),(606,110,'#f0c14b',60))];fc(846,56,.44);birds((800,112,1),(886,110,.9))
def pg(ps,f,e=''):P('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in ps)+'Z',f,e)
g=('#b79e78','#8b7452','#d8c49d');W='#fbf7ec';WL=('#c9b897','#a8957a','#dccdb0')
# conifers of the park stay green, broad-leaved trees between them turn
woods(470,24,18,30,24,560,900,('#c98a2f','#d9a53f','#b5653a','#5f7a45','#e0b84a'))
with evergreen():
    for x,y,w,h,c1,c2 in((640,510,130,250,'#1f4f3a','#2a6348'),(716,520,150,330,'#23573f','#2f6e4e'),(862,520,170,420,'#1c4a36','#28604a'),(790,524,140,360,'#285f45','#357a56')):tree(x,y,w,h,c1,c2)
    [L(f'M{x:.0f} {y:.0f}q9 -6 20 2','#5fa06f',3) for x,y in[(rnd(600,890),rnd(250,480)) for _ in range(34)]]
ft(596,512,.95,'gold');ft(690,520,.8,'red');ft(560,500,.7,'orange');ft(834,524,.85,'gold')
for x,y,s,h in((20,470,1.15,'brown'),(84,470,1,'gold'),(-10,490,1,'orange'),(128,480,.7,'red')):ft(x,y,s,h)
with evergreen():[C(x,y,r,c) for x,y,r,c in[(rnd(530,910),rnd(500,524),rnd(12,20),pick(('#2f6a3f','#3f7a45','#275838','#557f3f'))) for _ in range(60)]]
KE=len(o);A('<g transform="translate(-40 45) scale(1.25)">')
# ---- church, drawn straight and then leaning like in the photo
A('<g transform="matrix(1 .115 0 1 0 -15)">')
def pin_(x,y,h,w=5):P(f'M{x-w} {y}V{y-h*.18}H{x+w}V{y}Z',g[1]);P(f'M{x-w*.5} {y-h*.18}Q{x-w*1.2} {y-h*.42} {x-w*.3} {y-h*.6}H{x+w*.3}Q{x+w*1.2} {y-h*.42} {x+w*.5} {y-h*.18}Z',g[0]);P(f'M{x-w*.4} {y-h*.6}L{x} {y-h}L{x+w*.4} {y-h*.6}Z',g[2])
def saint(x,y,h):R(x-5,y-h*.2,10,h*.2,g[1]);P(f'M{x-4.500} {y-h*.2}Q{x-6} {y-h*.6} {x-2.5} {y-h*.8}H{x+2.5}Q{x+6} {y-h*.6} {x+4.5} {y-h*.2}Z','#7a6a55');C(x,y-h*.88,h*.1,'#7a6a55')
def cor(x0,x1,v,h=8):R(x0-3,v,x1-x0+6,h*.4,g[2]);R(x0,v+h*.4,x1-x0,h*.6,g[1])
def tower(cx,s):
    q=lambda a:cx+a*s
    R(q(-42),170,84*s,74,g[0]);R(q(-42),170,12*s,74,g[1]);R(q(-24),172,48*s,64,W);[R(q(a),168,9*s,74,g[2]) for a in(-34,26)]
    P(f'M{q(-19)} 176H{q(19)}V228Q{cx} 240 {q(-19)} 228Z','none',f'stroke="{g[2]}" stroke-width="3"');C(cx,206,15*s,g[1]);C(cx,206,12.5*s,g[2]);C(cx,206,10.5*s,'#3a332c');[C(cx+8.4*s*math.cos(a*.5236),206+8.4*s*math.sin(a*.5236),.9,'#f3e6c4') for a in range(12)];L(f'M{cx} 206v-7M{cx} 206l5 3','#f3e6c4',1.7)
    cor(q(-42),q(42),160,11);b=160;t=b-62*s
    R(q(-32),t,64*s,b-t,g[0]);R(q(-32),t,10*s,b-t,g[1]);[R(q(a),t,7*s,b-t,g[2]) for a in(-22,16)];round_arch(q(-11),t+12*s,22*s,46*s,'#2c2622');P(f'M{q(-7)} {t+50*s}Q{q(-5)} {t+30*s} {cx} {t+29*s}Q{q(5)} {t+30*s} {q(7)} {t+50*s}Z','#7d9a86');P(f'M{q(-15)} {t+12*s}Q{cx} {t-2*s} {q(15)} {t+12*s}Z',g[2]);cor(q(-34),q(34),t-8*s,9*s)
    [pin_(q(a),b,22*s,4) for a in(-38,38)];[pin_(q(a),t-8*s,24*s,4) for a in(-31,31,-19,19)]
    y=t-8*s;R(q(-15),y-24*s,30*s,24*s,g[0]);R(q(-15),y-24*s,8*s,24*s,g[1]);round_arch(q(-4.5),y-19*s,9*s,17*s,'#2c2622');cor(q(-17),q(17),y-28*s,5*s);y-=28*s
    P(f'M{q(-14)} {y}Q{q(-13)} {y-15*s} {q(-6)} {y-19*s}Q{q(-7)} {y-27*s} {cx} {y-33*s}Q{q(7)} {y-27*s} {q(6)} {y-19*s}Q{q(13)} {y-15*s} {q(14)} {y}Z',g[0]);P(f'M{q(-14)} {y}Q{q(-13)} {y-15*s} {q(-6)} {y-19*s}Q{q(-7)} {y-27*s} {cx} {y-33*s}Q{q(-5)} {y-18*s} {q(-5)} {y}Z',g[1]);[pin_(q(a),y+1,14*s,3) for a in(-14,14)];C(cx,y-34*s,3*s,g[2]);L(f'M{cx} {y-35*s}v{-15*s}M{cx-5*s} {y-44*s}h{10*s}','#4a4038',2)
# middle: curved gable
P('M228 246V192Q240 200 252 190Q262 178 278 186Q290 184 296 170Q302 158 315 155Q328 158 334 170Q340 184 352 186Q364 178 372 190L380 246Z',W);L('M228 194Q240 202 252 191Q262 179 278 187Q290 184 296 170Q302 158 315 155Q328 158 334 170Q340 184 352 187Q364 179 374 192',g[0],7);L('M228 191Q240 199 252 188Q262 176 278 184Q290 181 296 167Q302 155 315 152Q328 155 334 167Q340 181 352 184Q364 176 374 189',g[2],2.4)
[(R(x,186,9,58,g[0]),R(x,186,3,58,g[1])) for x in(280,340)];saint(238,192,30);saint(284,184,32);saint(346,184,32);R(310,148,10,6,g[1]);L('M315 149V126M308 134H322',g[1],3.6)
C(315,204,15,g[0]);[C(315+15*math.cos(a*.785),204+17*math.sin(a*.785),5,g[(a%2)*2]) for a in range(8)];P('M306 194h18v12q-1 9 -9 13q-8 -4 -9 -13Z','#6b7d9a');P('M309 197h12v8q-1 6 -6 9q-5 -3 -6 -9Z','#e8ddc0');P('M306 192l3 -8l3 5l3 -7l3 7l3 -5l3 8Z','#d9a53f')
for x in(258,364):L(f'M{x-9} 212q4 10 9 4q5 6 9 -4M{x-7} 222q7 8 14 0',g[0],3.4);C(x,216,4,g[1]);C(x-9,211,3,g[1]);C(x+9,211,3,g[1])
# lower storey: white fields between granite pilasters, rich window frames
R(140,250,316,92,W);[(R(x,252,w,90,g[0]),R(x,252,w*.35,90,g[1]),R(x-2,252,w+4,6,g[2]),R(x-2,334,w+4,8,g[1])) for x,w in((140,13),(204,13),(228,11),(280,12),(336,12),(382,11),(398,12),(444,13))]
def fr(x,y,w,h):
    P(f'M{x-w*.95} {y+h}V{y-2}Q{x-w*1.1} {y-10} {x-w*.6} {y-10}Q{x-w*.3} {y-22} {x} {y-23}Q{x+w*.3} {y-22} {x+w*.6} {y-10}Q{x+w*1.1} {y-10} {x+w*.95} {y-2}V{y+h}Z',g[0]);C(x,y-13,4.6,g[2]);[C(x+a*w*.8,y-4,3.2,g[1]) for a in(-1,1)];R(x-w*.62,y,w*1.24,h,g[1]);R(x-w/2,y,w,h,'#f6faff');[R(x-w/2+2+a*(w/2-1),y+2+b*(h/3),w/2-3,h/3-3,'#6fa0d0') for a in(0,1) for b in(0,1,2)]
fr(178,284,18,44);fr(259,284,18,44);fr(365,284,16,42);fr(424,284,17,42)
P('M290 342V282Q288 262 308 256Q316 250 322 256Q338 262 336 282V342Z',g[0]);P('M297 342V286Q298 268 313 266Q328 268 329 286V342Z',g[1]);round_arch(302,284,22,58,'#3a2f28');[C(x,y,3.4,g[2]) for x,y in((294,270),(332,270),(304,258),(322,258),(313,252))];P('M306 276V300H320V276Q313 270 306 276Z','#2f3f6a')
cor(138,458,240,13)
tower(190,1);tower(416,.92);Z()
# ---- terraces and stairs, from back to front
def wallp(ps,seed,c=WL,n=14):
    pg(ps,c[0]);r=random.Random(seed);k=len(o);A(f'<clipPath id="q{k}"><path d="'+'M'+'L'.join(f'{a} {b}' for a,b in ps)+f'Z"/></clipPath><g clip-path="url(#q{k})">');xs=[p[0] for p in ps];ys=[p[1] for p in ps]
    for _ in range(n):E(r.uniform(min(xs),max(xs)),r.uniform(min(ys),max(ys)),r.uniform(8,22),r.uniform(5,16),r.choice(c[1:]+('#b5a07c',)),'opacity=".4"')
    Z()
def bal(x0,y0,x1,y1,h=19,st=8.500):
    """stone balustrade along a line (its foot)"""
    n=max(2,int(math.hypot(x1-x0,y1-y0)/st));[(E(x0+(x1-x0)*(i+.5)/n,y0+(y1-y0)*(i+.5)/n-h*.46,2.7,h*.36,g[2]),E(x0+(x1-x0)*(i+.5)/n-1.2,y0+(y1-y0)*(i+.5)/n-h*.4,1,h*.26,g[1])) for i in range(n)]
    L(f'M{x0} {y0-h}L{x1} {y1-h}',g[0],6);L(f'M{x0} {y0-h-2}L{x1} {y1-h-2}',g[2],2.6);L(f'M{x0} {y0}L{x1} {y1}',g[1],5);L(f'M{x0} {y0-1.500}L{x1} {y1-1.5}',g[2],2)
def post(x,y,h=26,w=13):R(x-w/2,y-h,w,h+8,g[0]);R(x-w/2,y-h,w*.35,h+8,g[1]);R(x-w/2-2,y-h-4,w+4,5,g[2])
def vase(x,y,s=1):P(f'M{x-5*s} {y}L{x-3*s} {y-7*s}Q{x-9*s} {y-22*s} {x-7*s} {y-31*s}H{x+7*s}Q{x+9*s} {y-22*s} {x+3*s} {y-7*s}L{x+5*s} {y}Z',g[2]);P(f'M{x-5*s} {y}L{x-3*s} {y-7*s}Q{x-9*s} {y-22*s} {x-7*s} {y-31*s}H{x-2*s}Q{x-4*s} {y-20*s} {x-1*s} {y-7*s}V{y}Z',g[1],'opacity=".7"');R(x-9*s,y-34*s,18*s,4*s,g[0]);P(f'M{x-6*s} {y-34*s}Q{x-4*s} {y-42*s} {x} {y-50*s}Q{x+4*s} {y-42*s} {x+6*s} {y-34*s}Z',g[2])
def globe(x,y,s=1):P(f'M{x-6*s} {y}L{x-3*s} {y-8*s}H{x+3*s}L{x+6*s} {y}Z',g[1]);C(x,y-14*s,8*s,g[2]);C(x-2.5*s,y-13*s,5*s,g[1],'opacity=".45"')
def pyr(x,y,h=30):R(x-7,y-6,14,6,g[1]);P(f'M{x-5.5} {y-6}L{x} {y-h}L{x+5.5} {y-6}Z',g[2]);P(f'M{x-5.5} {y-6}L{x} {y-h}V{y-6}Z',g[1])
def lv(ps,n,s=.8):[leaf(x,y,s*rnd(.5,.8),pick(LEAF)) for x,y in[(lambda t:(ps[0]+(ps[2]-ps[0])*t+rnd(-4,4),ps[1]+(ps[3]-ps[1])*t+rnd(-2,3)))(random.random()) for _ in range(n)]]
# terrace in front of the church
wallp([(20,352),(160,352),(160,470),(20,470)],1,('#a5977f','#8c7d66','#bcae94'));wallp([(150,362),(470,392),(660,400),(810,394),(810,470),(150,470)],2,('#b3a285','#9a8869','#c9b997'));bal(20,352,150,354);bal(150,356,300,366);[person(x,y,40,c,'#3a3a44',h_,k) for x,y,c,h_,k in((66,350,'#c9452f','#4a3426',SKIN[0]),(116,352,'#2f6a8f','#b9b4ad',SKIN[1]),(208,356,'#e0a83a','#8a5a2c',SKIN[0]),(222,357,'#3f7a52','#4a3426',SKIN[2]))]
post(100,354);globe(100,324);post(38,352);pyr(38,322);wallp([(640,440),(810,440),(810,530),(640,530)],9,('#b3a285','#97866a','#c9b997'));bal(640,398,800,394);post(700,396);globe(700,366)
[C(x,y,r,c) for x,y,r,c in[(rnd(650,800),rnd(424,452),rnd(8,14),pick(('#3f6a35','#557f3f','#2f5a2f'))) for _ in range(34)]]
# landing with the dark arch and the tall column in the middle
wallp([(262,372),(352,346),(440,350),(540,402),(540,470),(262,470)],3,WL);P('M366 426V398Q368 376 400 374Q432 376 434 398V426Z',g[2]);P('M373 426V400Q375 382 400 380Q425 382 427 400V426Z','#3a322b');[L(f'M{x} 384V426','#6d6052',2) for x in(384,395,406,417)]
bal(262,372,352,346);bal(352,346,440,350);bal(440,350,540,402);post(352,348);vase(352,318,.8);post(440,352);vase(440,322,.75)
R(392,212,9,126,g[2]);R(392,212,3.4,126,g[1]);R(388,206,17,8,g[0]);R(386,322,21,28,g[0]);R(384,318,25,6,g[2]);saint(396,208,26)
# second pair of flights
wallp([(150,366),(236,366),(362,440),(362,500),(150,500)],4,('#b3a285','#97866a','#c9b997'));bal(160,366,236,366);bal(236,366,362,436);lv((240,372,356,436),7);post(156,368,30,15);globe(156,334,1.1);post(236,368,30,15);globe(236,334,1.1);post(362,440,28,14);vase(362,408,1)
wallp([(506,430),(588,384),(652,392),(668,520),(506,520)],5,('#c2b091','#a8957a','#d6c6a6'));bal(506,430,588,384);bal(588,384,650,392);post(588,388,30,15);pyr(588,354,38);post(650,396,30,15);globe(650,362,1.1);post(540,406,24,12);globe(540,378,.9)
# third flight with the big picture of blue tiles below it
wallp([(256,480),(396,424),(514,424),(652,508),(652,600),(256,600)],6,WL)
TP=[(316,482),(398,450),(512,450),(630,520),(600,548),(596,600),(436,600),(430,556)];k=len(o);d='M'+'L'.join(f'{a} {b}' for a,b in TP)+'Z';A(f'<clipPath id="tp"><path d="{d}"/></clipPath><g clip-path="url(#tp)">');P(d,'#eef4fb')
[L(f'M{x} 440V604','#cddcf0',1) for x in range(320,640,14)];[L(f'M300 {y}H640','#cddcf0',1) for y in range(444,604,14)]
E(478,520,52,60,'#a9c2e8');E(478,520,47,55,'#dfeaf8');P('M436 548Q452 530 470 540T510 534Q524 544 520 560L500 574H452Z','#8fb0e0');[C(x,y,r,'#f7fbff') for x,y,r in((452,552,9),(466,556,10),(484,554,10),(500,552,9))]
P('M464 550Q458 520 470 498Q478 490 488 498Q500 520 494 550Z',AZ);P('M470 550Q468 524 478 504Q486 524 484 550Z','#9dbbe8');C(479,488,8,'#f0e6d8');P('M470 490Q468 476 479 476Q490 476 488 490Q484 482 479 482T470 490Z',AZ);C(479,484,14,'none',f'stroke="{AZ2}" stroke-width="2.4"');C(492,508,5,'#f0e6d8');P('M487 526V514h10v12Z',AZ2)
[(C(x,y,5,'#f0e6d8'),P(f'M{x-5} {y+4}h10l3 14h-16Z',AZ2),P(f'M{x-5} {y+6}l-9 -7l3 11Z',AZ3),P(f'M{x+5} {y+6}l9 -7l-3 11Z',AZ3)) for x,y in((446,508),(512,506))]
for s,cx in((1,392),(-1,566)):[L(f'M{cx+s*a} {b}q{s*16} -18 {s*28} -2q{s*2} 14 {-s*10} 12q{-s*8} -4 {-s*2} -10',c,w) for a,b,c,w in((-34,496,AZ,5),(-4,476,AZ2,4.4),(4,520,AZ,5.4),(-22,528,AZ2,4.4),(16,556,AZ,5),(26,588,AZ2,4.6),(-50,482,AZ2,4))]
[C(rnd(330,620),rnd(456,598),rnd(1.8,3.2),pick((AZ,AZ2,AZ3))) for _ in range(46)];Z();L(d,g[2],5);L(d,g[1],1.6)
bal(262,478,396,426);bal(396,426,512,426);bal(512,426,648,506);lv((520,428,640,500),9);lv((268,470,390,426),8);post(396,428,30,15);vase(396,394,.95);post(512,428,30,15);vase(512,394,.95);post(480,428,20,10);vase(480,404,.9);post(650,510,32,16);globe(650,474,1.2)
# lowest flights at both sides
wallp([(150,488),(262,488),(442,562),(442,610),(150,610)],7,('#cfc0a2','#ab997c','#ddcfb3'));bal(150,488,262,488,21);bal(262,488,424,556,21);lv((266,492,418,556),12,1);post(256,490,34,18);globe(248,452,1.1);globe(264,452,1.1);post(160,490,32,16);globe(160,454,1.1)
wallp([(612,576),(706,498),(810,500),(810,610),(612,610)],8,('#cfc0a2','#ab997c','#ddcfb3'));bal(612,576,706,498,21);bal(706,498,806,500,21);lv((620,572,700,502),8,1);post(706,502,34,18);globe(698,464,1.1);globe(714,464,1.1)
[(R(524-i*3,592-i*7,78-i*4,8,WL[2]),R(524-i*3,598-i*7,78-i*4,2,WL[1])) for i in range(5)]
for x in(434,600):R(x-12,540,24,66,g[0]);R(x-12,540,8,66,g[1]);R(x-15,534,30,8,g[2]);vase(x,534,1.7)
lamp_=[L('M78 420L88 246','#33404a',5),R(66,250,46,5,'#33404a'),[R(x,y,13,15,'#33404a','rx="2"') for x,y in((60,254),(76,236),(98,252),(64,274),(94,232))],[R(x+2,y+3,9,8,'#ffe9a8') for x,y in((60,254),(76,236),(98,252),(64,274),(94,232))]]
Z();KEEP.append((KE,len(o)))
# clipped evergreen bush
with evergreen():
    P('M-30 800Q-40 640 20 584Q70 550 124 574Q190 612 190 700Q196 760 180 800Z','#23563a');P('M-10 790Q-20 650 34 600Q76 570 118 590Q168 622 166 700Q168 756 150 790Z','#2f6e48');[E(x,y,8,4.4,c,f'transform="rotate({a:.0f} {x:.0f} {y:.0f})"') for x,y,c,a in[(80+100*math.sqrt(random.random())*math.cos(t),688+106*math.sqrt(random.random())*math.sin(t),pick(('#4a9462','#6bb07a','#3f8456','#1d4a32')),rnd(0,180)) for t in[rnd(0,6.28) for _ in range(150)]]]
    [leaf(x,y,1.1,pick(LEAF)) for x,y in((60,590),(120,618),(30,650),(150,690),(88,700),(44,740))]
# paved terrace in front
ground(800,'#d3c5a8','#a3957c');[L(f'M0 {y}H900','#8f8168',2.4,'opacity=".55"') for y in(812,834,866)];[L(f'M{450+k*76} 800L{450+k*130} 900','#8f8168',2.2,'opacity=".55"') for k in range(-7,8)];R(0,796,900,7,'#8b7452');litter(0,900,808,896,64,1.6)
person(70,890,146,'#c9452f','#3a3a44','#b9b4ad',SKIN[0],skirt=True,arms=[(HOLD,None),(FW,None)],neck='#f3e6c4',bun=True);person(136,892,152,'#3f5f7a','#4a3a30','#b9b4ad',SKIN[1],arms=[(FWL,None),(UPR,None)],hat='flat',neck='#e0a83a')
pile(262,892,1.15);rake(330,890,128,16);person(364,890,140,'#6f7a3a','#4a3f38','#4a3426',SKIN[2],arms=[('M-18 -110Q-30 -98 -30 -84',None),(HIPR,None)],hat='cap',neck='#c9452f')
person(690,888,148,'#e0a83a','#4a3a5a','#8a5a2c',SKIN[0],arms=[('M-18 -110Q-32 -112 -10 -138',None),('M18 -110Q32 -112 16 -138',None)],hat='wool',hatc='#8a3a4a',neck='#2f6a8f');R(675,744,30,18,'#2b2b33','rx="3"');C(690,753,6.5,'#8fb8cf');person(770,890,106,'#c9452f','#2f5fa0','#4a3426',SKIN[1],arms=[(DN,None),(UPR,None)],hat='wool',hatc='#3f7a52');person(842,892,154,'#7a4a3a','#3a3a44','#4a3426',SKIN[2],arms=[(HIP,None),(DNR,None)],neck='#e8b23a',beard='#4a3426')
pigeon(470,872,1.1);pigeon(540,884,1.1,-1,'#e8ecf0');pigeon(590,862,.95);squirrel(210,884,.8,-1)
