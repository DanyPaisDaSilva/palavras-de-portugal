# from the photo: crooked walkway of loose weathered planks seen from its beginning, uneven round posts, thin stakes in rows, the blue, white and red boat at the left, the stilted shelter with its flat roof at the right, mirror water, low hills. Autumn: fiery November sunset, coats, reddish salt-marsh plants, cormorant and heron
SKY['fire']=((0,'#3f4484'),(.38,'#a5527f'),(.7,'#ee6f45'),(1,'#ffcf6a'))
skyf('fire',441,300);GR='lake';SK=2;FALL=False
def cl(x,y,w,c='#f79a6a',c2='#7a4a86'):
    for dx,dy,k in((0,0,1),(-.32,13,.66),(.3,-12,.6),(.1,24,.42)):R(x+dx*w-w*k/2,y+dy,w*k,15,c2,'rx="7.5"');R(x+dx*w-w*k/2+3,y+dy+6,w*k-6,8,c,'rx="4"')
for x,y,w in((130,86,190),(330,112,150),(580,120,110),(60,196,150),(700,176,150),(850,234,110)):cl(x,y,w)
sun(590,262,46,'#fff2b8','#ffd070');[pc(x,y,s,'#ffd2a2','#a5527f') for x,y,s in((330,50,.56),(700,54,.62),(846,112,.44),(196,150,.5),(474,146,.4),(60,44,.44))];gull(462,58,.95,-1);gull(816,42,.7);birds((548,40,1.5),(590,72,1.3),(544,96,1.1),(612,30,1),c='#2b2447');gull(440,206,.8,1);starlings(838,176,46,46,36,8,'#4a2440');vee(236,46,1.15,9,'#2f2f55');birds((640,60,1.2),(676,84,.9),c='#2f2f55');birds((196,200,1),(236,216,.8),(760,226,1),(796,240,.8),c='#5a3048')
P('M0 292Q60 262 130 282T330 262Q420 244 520 272T700 280Q800 268 900 288V304H0Z','#7a4a70');P('M0 298Q200 288 420 292T900 294V306H0Z','#54365c')
i='wt';A(f'<defs>{grad(i,(0,"#ffc56a"),(.14,"#f0875a"),(.42,"#a55a78"),(1,"#2f3b6b"))}</defs>');R(0,302,900,600,f'url(#{i})')
[E(590+a,y,w,3.6,'#fff0b0','opacity=".85"') for a,y,w in((0,310,58),(-6,322,46),(8,334,60),(-4,348,40),(6,364,50),(-8,382,34),(4,402,42),(0,424,28))]
r=random.Random(12)
for k in range(80):y=316+580*r.random();q=.5+(y-300)/420;x=r.uniform(-10,890);w=r.uniform(24,52)*q;L(f'M{x:.0f} {y:.0f}q{w/4:.0f} {-4*q:.1f} {w/2:.0f} 0t{w/2:.0f} 0',r.choice(('#ffc58a','#f7a07a','#c98aa5')),1.3+1.2*q,f'opacity="{r.uniform(.35,.75):.2f}"')
WD=('#b8906e','#a57d5e','#c9a27c','#96705a','#d4b08c');DK,MD,LT_='#5a4038','#8a6650','#d9b590'
def post(x,y0,y1,w,rf=True,l=0):
    """round post: top y0, waterline y1; rf: reflection in the water"""
    if rf:P(f'M{x-w*.5} {y1}q{w*.3} {(y1-y0)*.3} {-l*.2} {(y1-y0)*.55}t{l*.1} {(y1-y0)*.3}h{w*.8}q{w*.3} {-(y1-y0)*.4} {w*.2} {-(y1-y0)*.85}Z','#3f2a44','opacity=".42"')
    poly([(x-w/2+l,y0),(x+w/2+l,y0),(x+w/2,y1),(x-w/2,y1)],'#a57f62');poly([(x-w/2+l,y0),(x-w*.14+l,y0),(x-w*.14,y1),(x-w/2,y1)],DK,'opacity=".75"');poly([(x+w*.22+l,y0),(x+w*.42+l,y0),(x+w*.42,y1),(x+w*.22,y1)],'#e8b98a','opacity=".8"')
    if w>9:L(f'M{x+w*.05+l} {y0+w*.6}V{y0+(y1-y0)*.55}',DK,1.6,'opacity=".6"');E(x+l,y0,w/2,w*.2,'#e6c8a0');E(x+l,y0,w*.26,w*.1,'#b8906e')
def stake(x,y0,y1,w=3,l=0,rf=True):
    if rf:L(f'M{x} {y1}q3 {(y1-y0)*.25:.0f} {-l*.3:.0f} {(y1-y0)*.5:.0f}t{-l*.4:.0f} {(y1-y0)*.35:.0f}','#3f2a44',w*.9,'opacity=".45"')
    L(f'M{x} {y1}L{x+l} {y0}','#6b4a42',w);L(f'M{x+w*.2} {y1}L{x+l+w*.2} {y0}','#c98f6a',w*.35)
# ---- the shelter on stilts at the right with its flat roof, mirrored; the rows of thin stakes that lead to it
group('hut')
for x in(690,712,738,762,790,816,842,866):L(f'M{x} 410V{348 if x%4 else 330}','#5f433c',5)
for x in(694,740,788,836,862):L(f'M{x} 352V306','#6b4a42',5)
L('M682 366H872','#7a5648',6);L('M684 384L760 398M790 384L866 400','#6b4a42',3);L('M690 344H868M690 330H868','#7a5648',3);R(684,358,190,8,'#a57d5e')
P('M670 306L684 290H868L884 306Z','#8a6048');P('M670 306H884V312H670Z','#5a4038');[L(f'M{676+j*13} 305L{687+j*12.2:.0f} 291','#5f433c',2) for j in range(16)];L('M686 290H866','#d9a27a',3)
Z();mirror('hut',412,.42)
for k in range(24):x=470+k*9.4+r.uniform(-3,3);stake(x,r.uniform(352,376)-(k%5==0)*16,418+r.uniform(-4,6),3.2,r.uniform(-7,7))
stake(486,262,432,5,2);stake(880,318,420,4,-3);stake(896,330,424,4,2)
# ---- far end of the walkway with its little pen of boards and the thicket of sticks
R(118,330,66,60,'#5f433c');[R(120+j*8,330,2.4,60,'#8a6650') for j in range(8)];R(114,326,74,6,'#a57d5e')
for x,y0,y1,w,l in((96,268,430,4,-4),(116,300,424,4,-3),(188,290,424,4,-10),(198,276,428,4,3),(214,310,428,4,4),(232,302,436,4,6),(256,316,436,4,-5),(282,326,444,4,8),(150,306,410,3,4),(168,316,410,3,-4)):stake(x,y0,y1,w,l)
for k in range(16):x=134+k*9;stake(x,r.uniform(344,366),424+k*1.4,5,r.uniform(-5,8))
def seg(ps,n,cross=False):
    """part of the deck: ps = near left, near right, far right, far left; n loose planks"""
    a,b,c,d=ps;f=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t);poly(ps,'#3f2a35')
    for j in range(n):
        t0,t1=j/n+.012,(j+1)/n-.012;s0,s1=r.uniform(-.03,.05),r.uniform(-.05,.03);co=r.choice(WD)
        if cross:q=[f(a,d,t0),f(b,c,t0+s1*.6),f(b,c,t1+s1*.6),f(a,d,t1)];o0=r.uniform(-9,5);o1=r.uniform(-5,11);q=[(q[0][0]+o0,q[0][1]),(q[1][0]+o1,q[1][1]),(q[2][0]+o1,q[2][1]),(q[3][0]+o0,q[3][1])]
        else:l0,l1=f(a,b,t0),f(a,b,t1);u0,u1=f(d,c,t0),f(d,c,t1);q=[f(l0,u0,s0),f(l1,u1,s0),f(l1,u1,1+s1),f(l0,u0,1+s1)]
        q=[(round(x,1),round(y,1)) for x,y in q];poly(q,co);m0,m1=((q[0][0]+q[3][0])/2,(q[0][1]+q[3][1])/2),((q[1][0]+q[2][0])/2,(q[1][1]+q[2][1])/2)
        if cross:L(f'M{q[0][0]} {q[0][1]}L{q[1][0]} {q[1][1]}',DK,2.4);L(f'M{f(m0,m1,.2)[0]:.0f} {f(m0,m1,.2)[1]:.0f}L{f(m0,m1,.7)[0]:.0f} {f(m0,m1,.7)[1]:.0f}',MD,1.5,'opacity=".6"')
        else:
            L(f'M{q[1][0]} {q[1][1]}L{q[2][0]} {q[2][1]}',DK,2.6)
            for g in(.3,.62):u,v=f(q[0],q[1],g),f(q[3],q[2],g);p0,p1=f(u,v,r.uniform(.08,.3)),f(u,v,r.uniform(.55,.9));L(f'M{p0[0]:.0f} {p0[1]:.0f}L{p1[0]:.0f} {p1[1]:.0f}',MD,2,'opacity=".6"')
            [C(f(q[0],q[1],g)[0]*.95+f(q[3],q[2],g)[0]*.05,f(q[0],q[1],g)[1]*.95+f(q[3],q[2],g)[1]*.05,2.4,DK) for g in(.25,.75)]
# dark water under the deck, then posts of the left side, the deck, posts of the right side
P('M170 432L300 462L430 520L520 620L470 660L350 600L240 520L150 450Z','#33284a','opacity=".5"')
for x,y0,y1,w in((214,420,474,8),(240,424,486,9),(270,430,498,10),(300,440,520,11),(330,446,540,12),(366,466,570,13),(398,480,596,14),(430,500,622,15),(452,536,650,16),(462,560,690,17)):post(x,y0,y1,w)
[L(d,'#7a5848',w) for d,w in(('M196 448L270 430',5),('M262 470L352 452',6),('M318 508L440 486',8),('M410 566L560 540',9),('M452 630L668 612',11))]
seg([(200,450),(262,438),(186,412),(146,417)],7,True);seg([(330,500),(412,484),(268,438),(202,448)],10,True);seg([(424,560),(546,538),(420,484),(326,498)],10,True);seg([(476,622),(646,602),(556,536),(424,556)],9,True)
L('M470 716L740 700','#6b4a42',14);seg([(500,724),(716,710),(650,598),(494,610)],4)
L('M400 830L830 800','#6b4a42',18);P('M380 905L500 716L716 706L830 905Z','#33284a','opacity=".8"');seg([(376,906),(822,906),(716,700),(496,712)],5)
for x,y0,y1,w in((452,430,496,9),(486,446,510,10),(560,470,552,13),(600,486,570,14),(646,520,606,16),(700,560,650,18)):post(x,y0,y1,w)
for x,y0,y1,l in((520,360,520,6),(536,390,530,-6),(610,372,548,8),(676,400,600,-6)):stake(x,y0,y1,5,l)
L('M700 640L770 628','#7a5848',12);L('M716 742L826 726','#7a5848',15)
# ---- the boat with the red bow, blue stern and outboard motor; the enlarged photo's measures
A('<g transform="translate(-26 254) scale(.56)">');group('bt')
P('M70 384Q74 470 128 492L292 512L440 500L456 430L394 424L330 428L275 436L210 424Q120 410 70 384Z','#2f74b5');P('M70 384Q74 440 96 470L290 494L278 440L210 440Q120 430 70 384Z','#f3ede2');P('M72 408Q90 446 128 454L282 466L280 452L210 450Q120 440 72 396Z','#c9402f');P('M84 456Q96 480 128 492L292 512L288 488L128 474Z','#4f95cc')
P('M70 384Q120 410 210 424L275 436L210 444Q120 436 86 414Z','#a5352f');P('M130 414Q180 424 270 434L212 440Q160 434 130 414Z','#4a2a30');P('M275 436L394 424L456 430L440 500L292 512Z','#2f74b5');P('M275 436L394 424L456 430L452 440L396 434L280 446Z','#5fa5da')
P('M330 398Q350 384 372 396L378 420L350 436L332 426Z','#e4e8ea');P('M350 434L378 422L382 470L368 486Z','#9aa8b4');L('M330 408L286 398','#5a6a78',7);L('M140 420L164 380L150 372','#4a3a3a',5);C(196,416,15,'#f08a24');C(230,424,12,'#f0b83a')
Z();mirror('bt',506,.5,(0,506,520,200));Z()
# ---- fishermen and visitors in autumn clothes
def oil(x,y,h,**k):person(x,y,h,'#e8b52a','#d99a1f','#cfcac2',SKIN[1],**k)
oil(372,526,96,hat='cap',beard='#d8d4cc',arms=[(HOLD,None),(HOLDR,None)]);R(396,496,34,22,'#2c7fb0');R(396,496,34,5,'#5fa5da');[C(400+j*7,494,4.4,'#e07a5a') for j in range(5)]
back(560,704,176,'#a5402f','#33405f','#5a3a26',arms=[(DN,None),(DNR,None)],hat='flat');back(638,700,164,'#2f6a7a','#6a3f5a','#8a5a2c',arms=[(DN,None),(DNR,None)],bun=True);P('M612 566Q638 580 664 566L668 586Q638 598 608 586Z','#e8b23a');P('M532 552Q560 566 588 552L592 572Q560 584 528 572Z','#f3e2c0')
cat(462,884,.94,'#e08a3a','#b9682a');G(700,850,1.05);R(-46,-40,84,40,'#2c7fb0','rx="4"');R(-46,-40,84,9,'#5fa5da','rx="4"');[fish(-34+j*24,-44,.42,r_='') if 0 else E(-30+j*17,-44,14,6,('#c9d4dc','#9ab0c0')[j%2],f'transform="rotate({-20+j*8} {-30+j*17} -44)"') for j in range(5)];[R(-38+j*16,-26,9,16,'#1f6490','rx="2"') for j in range(5)];Z()
# big posts in front, as in the photo
post(420,706,905,40,False);post(836,612,905,38,False);C(836,640,0.1,'#000');L('M818 740q18 8 36 0M818 750q18 8 36 0','#e8d8b0',4);L('M440 780Q470 850 520 836','#e8d8b0',4)
# cormorant drying its wings on the tall post, grey heron and egret at the marsh
G(836,610,1.02);L('M-6 -6V2M6 -6V2','#2b2530',4);P('M-12 -8Q-18 -50 -4 -66Q12 -62 14 -30L10 -6L22 14L0 4Z','#2f2a3a');P('M-6 -58Q-26 -78 -52 -70Q-66 -46 -60 -8L-52 -18L-48 0L-40 -14L-33 2L-26 -14L-18 -4L-8 -26Z','#3f3850');P('M8 -58Q28 -78 52 -70Q64 -46 58 -10L50 -20L46 -2L38 -16L31 0L25 -14L18 -4L10 -26Z','#4a4260');L('M-2 -60Q-10 -84 4 -92','#2f2a3a',9);P('M6 -98L30 -94L8 -87Z','#e8b83a');C(5,-93,7,'#2f2a3a');C(7,-95,1.8,'#fff');[L(d,'#241f2e',2) for d in('M-50 -62L-52 -24','M-38 -62L-40 -20','M-26 -58L-26 -20','M48 -62L50 -26','M36 -62L38 -22','M26 -58L26 -20')];Z()
def marsh(d,x0,x1,y0,y1,n,seed):
    q=random.Random(seed);P(d,'#6b4038')
    for _ in range(n):
        x=q.uniform(x0,x1);y=q.uniform(y0,y1);c=q.choice(('#c9452f','#a5352f','#dd7040','#8f9a4a','#e0a050','#b5502f'));h=q.uniform(12,26);L(f'M{x:.0f} {y:.0f}q-3 {-h*.6:.0f} -8 {-h:.0f}M{x:.0f} {y:.0f}v{-h*1.15:.0f}M{x:.0f} {y:.0f}q3 {-h*.6:.0f} 9 {-h*.95:.0f}',c,3.4)
marsh('M0 760Q70 748 130 772Q230 800 330 860L352 900H0Z',4,316,776,898,120,3);marsh('M900 800Q872 812 862 850L856 900H900Z',870,898,820,898,16,5)
G(222,846,1.3);L('M-4 -34V8M6 -34V8','#4a3f3a',3.4);P('M-34 -34Q-10 -62 20 -56L26 -46Q14 -26 -8 -28Z','#fffaf0');L('M20 -52Q36 -66 24 -84Q22 -96 34 -100','#fffaf0',7);C(35,-101,6,'#fffaf0');P('M39 -105L64 -99L39 -97Z','#2f2a30');C(36,-102,1.6,'#111');Z()
G(62,812,1.2);L('M-4 -44V6M8 -44V6','#8a6a4a',3.6);P('M-40 -40Q-16 -80 22 -70L30 -58Q14 -34 -12 -36Z','#8f9fb5');P('M-42 -38Q-20 -66 6 -58Q-6 -42 -42 -38Z','#5f6f88');L('M24 -64Q42 -82 26 -102Q22 -116 36 -122','#e6e8ee',8);C(37,-123,7,'#f3f3f6');P('M42 -128L74 -120L42 -118Z','#e8a53a');P('M34 -129L12 -126L32 -122Z','#2f3348');C(39,-125,1.7,'#111');Z()
# small boat with a fisherman coming home, ducks, floats of a net
E(118,622,74,8,'#2f2a50','opacity=".4"');bust(96,606,72,'#2f5f7a',SKIN[1] if 0 else '#2d3340',neck='#c9452f',hat='wool',hatc='#e0a83a');rowboat(118,616,.98,'#1f7a5f','#f4d03a',1);L('M58 606L30 640','#d9b590',5)
[(E(x,y,8,6,'#f08a24'),E(x-2,y-2,3,2,'#ffe0b0')) for x,y in((250,650),(276,660),(304,668),(334,672),(362,672))];duck(330,744,.95);duck(372,780,.9,-1)
E(812,492,74,7,'#2f2a50','opacity=".4"');rowboat(812,484,1.02,'#c9402f','#fff6e2',-1,True)
