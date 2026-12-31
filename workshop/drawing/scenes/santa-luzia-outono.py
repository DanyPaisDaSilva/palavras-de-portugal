# from the photo: corner view from the forecourt, both great rose windows, the left face golden in the low sun, wide stairs, the monument at the left edge, the column at the right
skyf('fallgold',711,700);GR='floor';SK=4
GREEN=.1
lowsun(66,372,42)
def gc(x,y,s):pc(x,y,s,'#fff4e0','#f0c9a0')
gc(96,70,.66);gc(196,190,.42);gc(66,250,.5);gc(690,300,.6);gc(840,392,.5);gc(660,470,.42);vee(214,110,1.05,9);birds((36,150,1.4),(74,176,1.1),(120,330,1.2),(720,220,1.4),(764,240,1.1),(700,390,1.2),(740,404,1))
# far below: hills, the mouth of the Lima, the sea
P('M0 640V560Q60 540 130 566T260 580V640Z','#b9a08a');P('M560 700V604Q620 586 690 600T820 580T900 594V700Z','#a99fb4');P('M560 700V628Q660 612 740 624T900 616V700Z','#b99a6a')
R(560,632,340,30,'#8fc0d6');[L(f'M{x} {y}q9 -5 18 0t18 0','#eef7fa',2.4) for x,y in((640,642),(700,650),(860,644),(770,640))];P('M560 700V656Q700 648 900 660V700Z','#a59a55');sail(718,650,.16);sail(868,652,.14,'#d9362b')
[cot(x,664+(i%2)*4,18,14) for i,x in enumerate((664,690,718,744,866))]
# trees round the church, the hotel behind on the left
[ft(x,y,s,h) for x,y,s,h in((36,640,1.35,'red'),(140,642,.9,'gold'),(620,690,1.05,'orange'),(668,692,1.2,'gold'),(716,690,.95,'red'),(886,700,1.2,'gold'),(766,694,.8,'brown'))]
R(100,520,52,90,'#f3ead9');P('M94 522L104 506H152V522Z','#c9553a');[R(106+i*13,530+j*20,7,12,'#6a7484') for i in range(4) for j in range(4)]
with evergreen():[tree(x,y,w,h,'#2f5a45','#417457') for x,y,w,h in((92,650,44,120),(748,694,40,96))]
ft(128,652,.72,'orange')
# ---- the church, in the measures of the photo
Lt,Ls,Ld,Lh='#f7dca8','#e3b878','#b98648','#fff0cf';Rt,Rs,Rd,Rh='#dcd2c4','#bcb0a1','#8f8375','#f2ebdf';HO='#4a3c38'
G(128,18,.327)
def bee(x,y,w,h,L_=1,seed=1):
    """stepped stone dome like a beehive; x centre, y foot"""
    a=w/2;P(f'M{x-a} {y}C{x-a*1.06} {y-h*.42} {x-a*.86} {y-h*.8} {x-a*.2} {y-h*.9}V{y-h}H{x+a*.2}V{y-h*.9}C{x+a*.86} {y-h*.8} {x+a*1.06} {y-h*.42} {x+a} {y}Z',Rt)
    P(f'M{x-a} {y}C{x-a*1.06} {y-h*.42} {x-a*.86} {y-h*.8} {x-a*.2} {y-h*.9}V{y-h}H{x-a*.02}V{y-h*.9}Q{x-a*.24} {y-h*.6} {x-a*.16} {y}Z',Lt if L_ else Rs)
    P(f'M{x+a*.2} {y-h}V{y-h*.9}C{x+a*.86} {y-h*.8} {x+a*1.06} {y-h*.42} {x+a} {y}H{x+a*.68}Q{x+a*.7} {y-h*.6} {x+a*.08} {y-h*.9}V{y-h}Z',Rs)
    for k,q in((.26,1.0),(.52,.93),(.75,.68)):L(f'M{x-a*q} {y-h*k}Q{x} {y-h*k+h*.09} {x+a*q} {y-h*k}',Rd,7,'opacity=".55"');L(f'M{x-a*q} {y-h*k-9}Q{x} {y-h*k+h*.09-9} {x+a*q} {y-h*k-9}',Rh,6)
    [C(x+a*.88*math.sin(t),y-h*.42+h*.1*math.cos(t),6,Rd) for t in(-1.2,-.75,-.3,.15,.6,1.05)]
def pinn(x,y,s=1,l=1):
    R(x-14*s,y-52*s,28*s,52*s,Lt if l else Rt);R(x+2*s,y-52*s,12*s,52*s,Rs);R(x-20*s,y-60*s,40*s,12*s,Rh);P(f'M{x-15*s} {y-58*s}Q{x-14*s} {y-86*s} {x} {y-104*s}Q{x+14*s} {y-86*s} {x+15*s} {y-58*s}Z',Ls if l else Rs);C(x,y-104*s,5*s,Rh)
def stcross(x,y,s=1):P(f'M{x-13*s} {y}L{x-8*s} {y-30*s}H{x-26*s}V{y-54*s}H{x-9*s}V{y-80*s}H{x+11*s}V{y-54*s}H{x+27*s}V{y-30*s}H{x+9*s}L{x+14*s} {y}Z',Rt);P(f'M{x+2*s} {y-80*s}H{x+11*s}V{y-54*s}H{x+27*s}V{y-30*s}H{x+9*s}L{x+14*s} {y}H{x+2*s}Z',Rd)
def par(x0,x1,y0,h,m,c):P(f'M{x0} {y0}L{x1} {y0+m*(x1-x0):.0f}V{y0+m*(x1-x0)+h:.0f}L{x0} {y0+h}Z',c)
def aw(x,y,w,h,c=HO,fr=Rh,sl=False,grid=False,lean=0):
    """arched window: x left, y top"""
    k=w*.24;P(f'M{x-k} {y+h}V{y+w*.5+lean}A{w/2+k} {w/2+k} 0 0 1 {x+w+k} {y+w*.5-lean}V{y+h}Z',fr);P(f'M{x} {y+h}V{y+w*.5}A{w/2} {w/2} 0 0 1 {x+w} {y+w*.5}V{y+h}Z',c)
    if sl:[L(f'M{x+3} {q}h{w-6}','#cfc4b5',6) for q in range(int(y+h*.5),int(y+h-4),15)]
    if grid:[C(x+w*(i+.5)/3,q,w*.115,HO) for i in range(3) for q in range(int(y+w*.36),int(y+h-6),21)]
# big dome behind with lantern and stone cross
P('M484 700Q540 420 700 330H868Q950 420 990 660L1000 720H484Z',Rt);P('M484 700Q540 420 700 330H760Q640 460 620 700Z',Lt);P('M868 330Q950 420 990 660L1000 720H880Q900 500 800 330Z',Rs)
for a,b,c,d in((604,470,944,480),(560,560,972,566),(664,390,908,396)):L(f'M{a} {b}Q{(a+c)/2} {b+44} {c} {d}',Rd,9,'opacity=".6"');L(f'M{a} {b-14}Q{(a+c)/2} {b+30} {c} {d-14}',Rh,8)
[C(830+i*20,506-i*1.5+(12 if i<3 else 6),7,Rd) for i in range(6)];[(R(x-8,y-34,18,44,Rs),P(f'M{x-12} {y-34}L{x} {y-60}L{x+14} {y-34}Z',Rh)) for x,y in((956,520),(906,430))]
P('M690 238H862L870 360H686Z',Rt);R(684,232,186,16,Rh);[R(698+i*21,254,9,26,Rd) for i in range(8)];R(684,284,186,12,Rh);[round_arch(692+i*25,300,18,56,HO) for i in range(7)];R(680,354,194,14,Rh)
R(724,176,106,60,HO);[R(x,176,14,60,c) for x,c in((722,Lt),(756,Lt),(786,Rt),(818,Rs))];P('M716 178L776 160L838 178V190H716Z',Rh);P('M738 172Q738 122 776 110Q816 122 816 172Z',Rt);P('M738 172Q738 122 776 110Q762 134 764 172Z',Lt);stcross(777,114,1)
# middle body with its cornice, left and right of the front tower
P('M700 500L460 686V900H700Z',Ls);P('M452 690L540 622V640L452 708Z',Lh);P('M700 500L1066 704V900H700Z',Rs);P('M860 580L1074 698V716L860 600Z',Rh);[R(880+i*22,614+i*12.4,8,18,Rd) for i in range(8)];[R(466+i*17,700-i*12.6,7,18,Ld) for i in range(5)]
aw(912,706,34,120);aw(958,732,30,100);aw(524,700,22,110,HO,Lh)
P('M890 850L1066 716V780L905 890Z','#8fc6dc','opacity=".85"');[L(f'M{898+i*28} {846-i*20}V{880-i*18}','#4d7f96',4) for i in range(6)];P('M392 742L452 694L546 706V830Z','#8fc6dc');[L(f'M{x} {700+max(0,(452-x)*.8)-6:.0f}V{744+(x-392)*.55:.0f}','#4d7f96',4) for x in(420,452,484,516)]
# front tower with two arches in each face and its own little dome
bee(706,476,236,214,1);[pinn(x,y,s,l) for x,y,s,l in((572,566,1,1),(874,590,1,0),(712,474,.9,1))]
P('M592 452L706 420L824 456V560H592Z',Ls);[round_arch(604+i*30,474-i*8,18,60,HO) for i in range(3)];[round_arch(722+i*32,452+i*10,20,60,HO) for i in range(3)]
P('M700 494L536 604V880L700 776Z',Lt);P('M700 494L894 612V882L700 776Z',Rt)
P('M702 482L528 600V622L702 506Z',Lh);P('M702 482L902 606V628L702 506Z',Rh);[R(546+i*20,604-i*13.4,8,17,Ld) for i in range(8)];[R(716+i*22,524+i*13.4,9,17,Rd) for i in range(8)]
aw(576,640,44,164,HO,Lh,True);aw(632,604,40,164,HO,Lh,True);aw(744,618,44,160,HO,Rh,True);aw(806,652,44,160,HO,Rh,True)
# the two corner towers further back
P('M126 906L230 838V1090H128Z',Lt);P('M230 838L300 870V1090H230Z','#c98f5c');P('M120 896L232 824L304 858V872L232 842L120 914Z',Lh);bee(266,806,140,176,1);[R(182+i*26,800-i*2,14,42,HO) for i in range(5)];R(176,790,160,14,Rh);R(174,836,126,10,Lh);aw(150,926,24,126,HO,Lh,True);aw(182,904,24,130,HO,Lh,True);pinn(152,894,.95)
P('M1186 870L1412 962V1120H1186Z',Rt);P('M1186 870L1280 912V1120H1186Z',Rs);bee(1268,856,146,176,0);[R(1200+i*30,862+i*7,16,42,HO) for i in range(5)];P('M1180 852L1416 948V966L1180 872Z',Rh);aw(1226,940,26,90,HO,Rh);aw(1312,964,28,134,HO,Rh,True);aw(1354,986,28,134,HO,Rh,True);pinn(1386,946,1,0)
# ---- the two great faces
P('M94 1106L225 1050L365 742L520 850L700 768V1900H620L440 1886L44 1866L50 1670L78 1560L82 1300L100 1200Z',Lt)
P('M700 768L940 886L1135 768L1288 1086L1416 1150L1440 1180L1446 1370L1476 1740L1482 1990L900 1930L690 1900Z',Rt)
pbricks([(700,900),(940,980),(1440,1200),(1480,1980),(700,1900)],Rs,110,.75);pbricks([(100,1200),(700,900),(690,1890),(50,1860)],Ls,70,.8)
# cornices, gables and hanging arches
for d,c,w in(('M88 1112L228 1050',Lh,16),('M500 868L700 780',Lh,16),('M700 780L936 896',Rh,16),('M1284 1090L1440 1176',Rh,16),('M220 1050L365 750L524 858',Lh,18),('M934 894L1135 776L1292 1096',Rh,18),('M92 1130L226 1072',Ld,7),('M506 886L700 798',Ld,7),('M700 798L930 914',Rd,7),('M1290 1112L1438 1194',Rd,7),('M236 1062L365 788L506 878',Ld,7),('M950 910L1134 806L1276 1090',Rd,7)):L(d,c,w)
for x,y in((262,1010),(296,940),(330,866),(368,820),(404,848),(440,880),(474,910)):L(f'M{x-13} {y+62}V{y+20}Q{x-13} {y} {x+2} {y}Q{x+16} {y} {x+16} {y+22}V{y+84}',Ld,8);R(x+6,y+80,20,13,Lh)
for x,y in((976,930),(1020,900),(1066,868),(1118,836),(1166,890),(1206,970)):L(f'M{x-15} {y+58}V{y+20}Q{x-15} {y} {x+2} {y}Q{x+18} {y} {x+18} {y+22}V{y+76}',Rd,8);R(x+6,y+72,22,13,Rh)
[L(f'M{x} {y+46}q0 -34 17 -34t17 30',c,7) for x,y,c in((548,880,Ld),(592,860,Ld),(636,840,Ld),(752,850,Rd),(800,874,Rd),(850,898,Rd),(1306,1120,Rd),(1352,1146,Rd),(1396,1168,Rd))]
stcross(368,746,1);stcross(1120,776,1);R(344,734,48,16,Lh);R(1096,764,52,16,Rh)
# left face: great arch and its rose window
def rose(cx,cy,rx,ry,pet,ring,dk,hub):
    A(f'<g transform="translate({cx} {cy}) scale({rx/100:.3f} {ry/100:.3f})">');C(0,0,160,ring);C(0,0,142,'none',f'stroke="{dk}" stroke-width="26" stroke-dasharray="7 6" opacity=".7"');C(0,0,160,'none',f'stroke="{hub}" stroke-width="7"');C(0,0,122,ring);C(0,0,120,'none',f'stroke="{hub}" stroke-width="7"')
    [L(f'M{44*math.cos(t):.1f} {44*math.sin(t):.1f}L{94*math.cos(t):.1f} {94*math.sin(t):.1f}',dk,30) for t in[k*math.pi/8+.2 for k in range(16)]];[L(f'M{54*math.cos(t):.1f} {54*math.sin(t):.1f}L{94*math.cos(t):.1f} {94*math.sin(t):.1f}',pet,21) for t in[k*math.pi/8+.2 for k in range(16)]]
    C(0,0,46,hub);C(0,0,36,dk);C(0,0,14,hub);[C(24*math.cos(t),24*math.sin(t),7,hub) for t in(.78,2.35,3.93,5.5)];L('M-34 0H34M0 -34V34',hub,6);Z()
P('M212 1890V1380Q212 1120 300 1016Q390 920 462 1010Q496 1060 496 1140V1890Z',Lh);P('M232 1890V1384Q232 1140 312 1036Q392 950 452 1030Q480 1080 482 1150V1890Z',Ld);P('M282 1890V1390Q286 1170 356 1062Q420 990 456 1050Q480 1100 482 1160V1890Z',Ls)
k=len(o);A(f'<clipPath id="ka"><path d="M282 1890V1390Q286 1170 356 1062Q420 990 456 1050Q480 1100 482 1160V1890Z"/></clipPath><g clip-path="url(#ka)">');rose(418,1312,78,172,'#8fc0d2','#f3cf93','#a8703a','#fff0cf');Z()
R(206,1364,76,26,Lh);R(288,1626,160,12,Lh);[R(292+i*20,1640,8,20,Ld) for i in range(8)];P('M306 1890V1760Q306 1706 330 1706Q354 1706 354 1760V1890Z',Lh);P('M314 1890V1776H346V1890Z',HO)
P('M482 1160L540 1120V1500L560 1640V1890H470V1600Z',Lt);P('M482 1160L500 1150V1500L486 1640V1890H470V1600Z',Ls)
aw(568,1040,54,420,'#d9a968',Lh,False,True);P('M560 1470H640L596 1560H560Z',Ls);R(560,1560,70,12,Lh);R(560,1720,28,166,HO);aw(138,1246,26,300,'#d9a968',Lh,False,False);[C(151,q,6,HO) for q in range(1270,1540,20)]
P('M205 1100L186 1330V1600L128 1650V1868H206Z',Ls);P('M205 1100L186 1330V1600L128 1650V1664L200 1616Z',Lh)
# front corner with its sloping foot
P('M690 940V1480L596 1550V1900H690Z',Lh);P('M690 940H720V1500L748 1566V1880L792 1906H690Z',Rh);P('M690 1480L596 1550V1562L690 1496Z',Ld);P('M720 1500L748 1566H700V1500Z',Rs)
# right face
aw(768,1040,60,400,'#c5b9a9',Rh,False,True);P('M750 1560H890V1576H750Z',Rh);[R(760+i*22,1578,9,24,Rd) for i in range(6)];R(776,1724,56,182,HO);R(816,1724,16,186,Rd)
P('M890 900H944V1490L974 1620V1900L992 1926H884V1600L900 1500Z',Rh);P('M944 1100V1490L974 1620V1900L992 1926H966V1640L926 1500V1100Z',Rs)
P('M946 1900V1230Q960 1060 1080 1002Q1200 990 1262 1160Q1300 1270 1302 1420V1940H946Z',Rh);P('M958 1900V1236Q974 1080 1084 1024Q1192 1014 1246 1170Q1282 1290 1284 1420V1940H958Z',Rd);P('M958 1900V1236Q970 1110 1058 1050Q1160 1030 1212 1190Q1240 1290 1240 1420V1934H958Z',Rs)
A('<clipPath id="kb"><path d="M958 1900V1236Q970 1110 1058 1050Q1160 1030 1212 1190Q1240 1290 1240 1420V1934H958Z"/></clipPath><g clip-path="url(#kb)">');rose(1058,1336,106,176,'#6fb2d2',Rt,'#7d7164',Rh);Z()
P('M1240 1410H1306V1436H1240Z',Rh);P('M1246 1436H1300V1700L1366 1790V1960H1246Z',Rt);P('M1300 1660L1366 1790V1960H1340V1800L1300 1720Z',Rs)
P('M976 1650H1240V1664H976Z',Rh);[R(1112+i*22,1668,9,24,Rd) for i in range(6)]
P('M1000 1920V1690L1095 1606L1162 1700V1930Z',Rh);P('M990 1692L1095 1600L1168 1700',"none",f'stroke="{Rd}" stroke-width="12"');P('M1046 1920V1760Q1048 1700 1084 1700Q1120 1706 1120 1766V1924Z',Rd);[R(x,1770,12,150,Rh) for x in(1008,1028,1126,1142)];R(1150,1796,38,130,HO);P('M1150 1796Q1152 1760 1170 1758Q1188 1764 1188 1800Z',Rd)
k=len(o);P('M1052 1900Q1046 1830 1062 1790L1056 1772Q1062 1758 1074 1760L1100 1752L1092 1786Q1102 1850 1092 1900Z','#2f9f8a');P('M1080 1780Q1102 1850 1092 1900H1074Z','#1f7a6a');C(1078,1758,11,'#2f9f8a');KEEP.append((k,len(o)))
aw(1340,1304,44,296,'#c5b9a9',Rh,False,True);R(1330,1690,100,12,Rh);[R(1336+i*22,1704,9,22,Rd) for i in range(4)];R(1364,1832,20,130,HO);P('M1416 1400L1446 1370L1476 1740L1482 1990L1430 1984V1740Z',Rh)
Z()
# ---- stairs, handrails, ramp
P('M0 640H150L260 636L620 664L900 690V760H0Z','#d6c7ae');P('M600 676L900 690V740H640Z','#a59a55')
Y0=lambda x:639+(x-259)*.083
P('M250 640L612 669L652 690L782 738L324 754L176 744L196 706Z','#e6dccb');P('M250 640L196 706L176 744L324 754Z','#f3e3c4')
for i in range(12):t=i/11;a=254-t*76;b=616+t*166;y0=641+t*103;y1=670+t*68;L(f'M{a:.0f} {y0:.0f}Q{a+110+t*40:.0f} {y0+10+t*2:.0f} {b:.0f} {y1:.0f}','#b3a48f',2.4);L(f'M{a:.0f} {y0+2.6:.0f}Q{a+110+t*40:.0f} {y0+12.6+t*2:.0f} {b:.0f} {y1+2.6:.0f}','#fbf4e6',2.2)
for a,b,c,d in((472,652,540,700),(556,672,614,706),(566,704,622,740)):L(f'M{a} {b-15}L{c} {d-15}','#5a4f48',3.4);[L(f'M{a+(c-a)*t:.0f} {b+(d-b)*t-15:.0f}v14','#5a4f48',2.6) for t in(0,.33,.66,1)]
L('M96 684L216 634H284M96 700L216 650H284','#c98f3f',4);[L(f'M{x} {684-(x-96)*.417:.0f}v{26}','#a56f2f',3.4) for x in(98,126,154,182,212)];[L(f'M{x} 634v18','#a56f2f',3) for x in(236,260,282)]
# ---- forecourt: pale slabs
i='fc';A(f'<defs>{grad(i,(0,"#f3e2c6"),(1,"#cdb594"))}</defs>');P('M0 736L176 742L324 754L782 738L900 732V900H0Z',f'url(#{i})');P('M560 700H900V740L782 738Z','#d9cbb2');[L(f'M0 {y}Q450 {y+6} 900 {y-4}','#b59c78',2.2,'opacity=".7"') for y in(772,802,842,886)];[L(f'M{x} 752L{450+(x-450)*2.2:.0f} 900','#b59c78',2.2,'opacity=".7"') for x in range(60,900,92)]
# wall at the left with short pillars, round copper-red bush
P('M60 694H170V738H60Z','#e6d8c0');R(56,690,118,8,'#fbf1de');bush(136,716,24,'#9a3a26','#c4552f','#e0784a')
R(64,744,260,8,'#fbf1de');R(64,772,260,7,'#cbb594');[R(70+i*15.6,752,8,20,'#d9c5a4') for i in range(17)]
# foot of the monument
P('M0 408H34L44 420V566H0Z','#cfc4b6');R(0,432,28,96,'#b3a798');R(5,438,18,84,'#c5baac');P('M0 566H56L74 586H0Z','#efe4d2');R(0,586,72,14,'#b3a798');P('M0 600H60V730L78 786H0Z','#d9cebf');bricks(0,610,58,120,12,'#b0a393',.7);P('M0 730H60L78 786H0Z','#e6dccd');R(0,784,84,12,'#b3a798')
# column on its base at the right, long parapet
P('M811 712L816 528H834L839 712Z','#d3c9ba');P('M826 528H834L839 712H826Z','#a59a8a');[R(811,y,28,7,'#efe6d8') for y in(560,604,650,694)];R(809,520,32,10,'#efe6d8');P('M786 740L796 706H850L860 740Z','#d9cfc0');R(790,700,66,9,'#efe6d8');bricks(796,710,52,28,6,'#a59a8a',.8)
P('M640 772L900 734V772L640 818Z','#d6c9b4');P('M640 764L900 726V738L640 778Z','#fbf3e4');P('M632 760H656V822H632Z','#efe0c2');P('M700 772L790 758V778L700 794Z','#5a5048');[L(f'M{706+i*12} {771-i*1.8:.0f}v20','#d6c9b4',3) for i in range(8)]
# people on the stairs
for x,y,h,c,l,hr,kw in((330,700,58,'#c9452f','#2d3340','#4a3426',dict(neck='#fff6e2')),(352,704,54,'#2f6a8f','#4a3a30','#8a5a2c',dict(neck='#e8b23a',hat='wool',hatc='#c9452f')),(446,714,60,'#3f7a52','#3a3440','#b9b4ad',dict(hat='flat')),(250,716,56,'#8a4a8f','#2d3340','#2b2320',dict(neck='#fff6e2',hat='wool',hatc='#8a4a8f'))):person(x,y,h,c,l,hr,arms=[(DN,None),(DNR,None)],**kw)
litter(10,640,790,896,40,1.6);pile(36,886,.8)
# roasted chestnuts: the little cart with its smoking pot
smoke(764,722,130,26,.65,'#fffaf0',1)
G(766,868,1.05);E(6,2,74,8,'#000','opacity=".2"');P('M-62 -62H66L56 -18H-52Z','#b5452f');P('M-62 -62H-34L-28 -18H-52Z','#8f2f28');R(-68,-70,140,11,'#e8c98a');[C(a,-8,15,'#4a3a34') for a in(-38,40)];[C(a,-8,6,'#d9b98a') for a in(-38,40)];P('M-30 -70Q-36 -112 -14 -120H18Q40 -112 34 -70Z','#4a4a52');P('M-30 -70Q-36 -112 -14 -120H-4Q-16 -100 -12 -70Z','#33333a');E(2,-120,24,7,'#6a6a74');[nut(a,b,.8,q) for a,b,q in((-10,-122,10),(4,-126,-20),(16,-121,30))];R(-6,-134,14,10,'#33333a');P('M46 -70L58 -100L72 -70Z','#f3ead2');[nut(a,-102+b,.7,b*9) for a,b in((52,2),(60,-3),(66,3))];[R(-20+i*22,-52,12,24,'#e8c98a','opacity=".55"') for i in range(3)];Z()
person(866,874,156,'#3f5a7a','#3a3440','#b9b4ad',SKIN[1],arms=[(HOLD,None),(DNR,None)],hat='flat',neck='#c9452f',apron='#efe4d2')
person(630,880,150,'#2f6a5a','#5a3a4a','#8a5a2c',skirt=True,long=True,arms=[(HIP,None),(FW,None)],neck='#e8b23a',hat='wool',hatc='#c9452f');person(562,886,104,'#e0a83a','#2f5f8a','#4a3426',arms=[(HOLD,None),(UPR,None)],neck='#2f6a8f',hat='wool',hatc='#2f6a8f')
# a couple admires the church, dog, pigeons, leaves
back(220,872,172,'#7a3f52','#3a3440','#c9c4bd',arms=[(DN,None),('M18 -110Q34 -122 40 -150',None)],bun=True);back(152,876,184,'#5a6a4a','#4a3f38','#6a5548',arms=[(DN,None),(DNR,None)],hat='flat');dog(330,872,.9);pigeon(430,846,1.05);pigeon(478,868,1,-1,'#e8ecf0');pigeon(404,884,.9)
puddle(462,798,62,'#f3d3a8')
# plane tree branch hanging in from the right
L('M910 34Q820 40 742 96M860 40Q800 90 792 158M880 36Q868 110 846 178','#6d4c38',9);[leaf(x,y,s,c,q,'maple') for x,y,s,c,q in((742,100,1.9,'#e0a83a',20),(776,72,1.8,'#c9553a',-30),(806,36,2,'#d9822b',60),(792,120,1.9,'#e8b23a',10),(790,166,1.8,'#c9553a',-12),(836,70,2,'#f0c14b',40),(822,120,1.7,'#a5622a',80),(846,146,1.9,'#e0a83a',-40),(846,190,1.7,'#d9822b',5),(880,96,2.1,'#c9553a',30),(884,146,1.8,'#f0c14b',-20),(862,22,2,'#e0a83a',15),(896,24,1.9,'#b5452f',70),(708,60,1.6,'#d9822b',35))];KEEP.append((len(o)-60,len(o)))
[leaf(x,y,q,c,r_,k_) for x,y,q,c,r_,k_ in((440,54,1.7,'#c9553a',20,'maple'),(476,92,1.6,'#e0a83a',-30,'oak'),(430,110,1.3,'#d9822b',50,'oval'),(494,34,1.4,'#b5452f',10,'oval'))];gc(570,64,.4);birds((556,20,1.1),(604,108,1.3),(540,118,1.1));blowing(7,650,880,210,300,1.3);blowing(3,20,120,190,300,1.2);blowing(4,640,890,500,570,1.2)
