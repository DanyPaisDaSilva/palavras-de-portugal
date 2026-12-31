"""Autumn's drawing kit. Runs after kit.py. A scene starts with skyf(...), and calls autumn() before saving (render does that by itself).
   Everything deciduous that a scene draws in green turns gold, orange, red or brown; cypresses, pines, olive trees, evergreen oaks and palms stay green."""
import colorsys,re
SKY.update({'fall':((0,'#4f97cf'),(.55,'#b5d8ea'),(1,'#ffe6bd')),'fallgold':((0,'#6ba6d2'),(.45,'#f7dcae'),(1,'#f7b36a')),'mist':((0,'#8fb0c4'),(.55,'#cfdde0'),(1,'#f3ead6')),
 'rainy':((0,'#6d8ea8'),(.6,'#aec4cf'),(1,'#e2e2d6')),'falldusk':((0,'#5a5fae'),(.45,'#c98fb0'),(.75,'#f5a878'),(1,'#ffd79a'))})
KEEP=[]                                      # ranges of o that stay as they are
def keeps(fn):
    def g(*a,**k):
        i=len(o);r=fn(*a,**k);KEEP.append((i,len(o)));return r
    return g
for _n in('cyp','pine','olive','oak','palm','fish','duck','wine','bottle','azulejo','panel','sail','rowboat','balloon','fireworks','kite','rooster','pot'):globals()[_n]=keeps(globals()[_n])
_gr=grapes
def grapes(x,y,s,c=('#5a2a6a','#7a3f8c','#a36ab4'),leaf_=True):
    i=len(o);_gr(x,y,s,c,False);P(f'M{x-4*s} {y-62*s}l{-26*s} {-12*s} {6*s} {14*s} {-14*s} {6*s} {18*s} {8*s} {4*s} {14*s} {14*s} {-12*s} {16*s} {8*s} {2*s} {-16*s} {12*s} {-8*s} {-16*s} {-4*s} {-4*s} {-14*s}Z',pick(('#d9822b','#c9553a','#e0a83a'))) if leaf_ else None;KEEP.append((i,len(o)))
class evergreen:
    """with evergreen(): what is drawn inside keeps its colours"""
    def __enter__(s):s.i=len(o)
    def __exit__(s,*a):KEEP.append((s.i,len(o)))
GOLD=(36,44,28,20,48,12,40);_h=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5));_x=lambda t:'#'+''.join(f'{max(0,min(255,round(v*255))):02x}' for v in t)
def turn(c,hue,ground=False,k=1):
    r,g,b=_h(c);h,l,s=colorsys.rgb_to_hls(r,g,b)
    if not(58/360<h<172/360) or s<.12:return c
    if ground:                               # grass after the first rain: olive and straw, a little green left
        h2=(h*360*.28+56*.72)/360;return _x(colorsys.hls_to_rgb(h2,min(.8,l*1.03),s*.72))
    return _x(colorsys.hls_to_rgb(hue/360,min(.74,l*1.08+.03),min(.85,s*1.25+.12)))
def autumn(i0=0,i1=None,hues=GOLD,green=.0,seed=5):
    """recolours o[i0:i1]. green: share of the tree crowns that is still green"""
    i1=len(o) if i1 is None else i1;r=random.Random(seed);keep=set()
    for a,b in KEEP:keep.update(range(a,b))
    run=0;hue=r.choice(hues);stay=False;last=None
    for i in range(i0,i1):
        if i in keep:continue
        t=o[i];cs=re.findall(r'#[0-9a-fA-F]{6}',t)
        if not any(turn(c,40)!=c for c in cs):run=0;continue
        circle=t.startswith(('<circle','<ellipse'))
        if circle:
            m=re.search(r'cx="([-\d.]+)" cy="([-\d.]+)" r="([-\d.]+)"',t);p=(float(m[1]),float(m[2]),float(m[3])) if m else last
            if last is None or p is None or run==0 or math.hypot(p[0]-last[0],p[1]-last[1])>2.6*max(p[2],last[2]):hue=r.choice(hues);stay=r.random()<green
            last=p;run+=1
            if stay:continue
            w=hue+r.uniform(-5,5);o[i]=re.sub(r'#[0-9a-fA-F]{6}',lambda q:turn(q[0],w),t)
        else:o[i]=re.sub(r'#[0-9a-fA-F]{6}',lambda q:turn(q[0],0,True),t)
def skyf(sky='fall',seed=1,h=620,extra=()):
    KEEP.clear();start(sky,seed,h,extra)
def scene(name,*subs,**k):
    """the source of an older scene, with changes: scene('chaves',("old text","new text"),...). exec() it"""
    t=open(f'/home/claude/drawing/scenes/{name}.py').read()
    for a,b in subs:
        assert a in t,('not in the old scene',a[:80]);t=t.replace(a,b)
    return t
# leaves
LEAF=('#d9822b','#c9553a','#e0a83a','#b5452f','#f0c14b','#a5622a')
def leaf(x,y,s=1,c=None,r=None,kind=None):
    c=c or pick(LEAF);r=rnd(0,360) if r is None else r;kind=kind or pick(['oval','maple','oak']);G(x,y,s,1,r)
    if kind=='oval':P('M0 -11Q8 -5 7 3Q5 10 0 12Q-5 10 -7 3Q-8 -5 0 -11Z',c);L('M0 -9V16','#5a3420',1.3,'opacity=".55"')
    elif kind=='maple':P('M0 -13L3 -6L9 -9L7 -2L14 0L8 4L10 10L2 7L0 9L-2 7L-10 10L-8 4L-14 0L-7 -2L-9 -9L-3 -6Z',c);L('M0 6V16','#5a3420',1.5,'opacity=".6"')
    else:P('M0 -12Q6 -11 4 -7Q9 -6 6 -2Q10 1 6 4Q7 9 0 11Q-7 9 -6 4Q-10 1 -6 -2Q-9 -6 -4 -7Q-6 -11 0 -12Z',c);L('M0 -8V16','#5a3420',1.3,'opacity=".55"')
    Z()
@keeps
def blowing(n,x0=0,x1=900,y0=0,y1=600,s=1,cs=LEAF):
    """leaves in the air"""
    for _ in range(n):leaf(rnd(x0,x1),rnd(y0,y1),rnd(.7,1.25)*s,pick(cs))
@keeps
def litter(x0,x1,y0,y1,n,s=1,cs=LEAF):
    """leaves on the ground: flat, smaller further away"""
    for y in sorted(rnd(y0,y1) for _ in range(n)):
        k=(.55+.6*(y-y0)/max(1,y1-y0))*s;x=rnd(x0,x1);A(f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f} {k*.55:.2f}) rotate({rnd(0,360):.0f})">');P('M0 -11Q8 -5 7 3Q5 10 0 12Q-5 10 -7 3Q-8 -5 0 -11Z',pick(cs));Z()
@keeps
def pile(x,y,s=1,cs=LEAF):
    E(x,y,60*s,9*s,'#000','opacity=".18"')
    for _ in range(int(70*min(1.3,s))):a=rnd(0,3.14);q=math.sqrt(random.random());leaf(x+58*s*q*math.cos(a),y-34*s*q*math.sin(a)-2*s,rnd(.7,1)*s,pick(cs))
def bare(x,y,s=1,c='#6d5648',leaves=14,cs=LEAF):
    """a tree that has lost most of its leaves"""
    G(x,y,s);P('M-7 0Q-3 -40 -5 -66L-30 -104L-26 -108L-2 -78L-1 -128H3L4 -84L30 -118L34 -113L8 -70Q5 -36 9 0Z',c);L('M-20 -92L-40 -98M-26 -102L-30 -128M1 -106L-14 -130M2 -112L18 -138M22 -108L44 -112M28 -112L32 -136',c,3.2);Z()
    i=len(o)
    for _ in range(leaves):a=rnd(0,6.28);q=math.sqrt(random.random())*48*s;leaf(x+q*math.cos(a),y-112*s+q*.75*math.sin(a),.55*s,pick(cs))
    KEEP.append((i,len(o)))
@keeps
def ft(x,y,s=1,hue=None):
    """a round tree in autumn colours: hue gold, orange, red, brown or lime"""
    cs={'gold':('#c98a1f','#e8b23a','#f7d66a'),'orange':('#b5552f','#dd7f35','#f5a955'),'red':('#8f2f28','#c4452f','#e8764a'),'brown':('#7a4a2c','#a5693a','#c98f55'),'lime':('#7f8f2f','#a9b03f','#d6cf5e')}[hue or pick(['gold','orange','gold','red','brown'])]
    P(f'M{x-7*s} {y}Q{x-4*s} {y-30*s} {x-5*s} {y-52*s}H{x+5*s}Q{x+4*s} {y-30*s} {x+8*s} {y}Z','#6d4c38');P(f'M{x-7*s} {y}Q{x-4*s} {y-30*s} {x-5*s} {y-52*s}H{x-1*s}Q{x-1*s} {y-30*s} {x-1*s} {y}Z','#000','opacity=".2"');bush(x,y-78*s,42*s,*cs)
    for _ in range(int(9*min(1.5,s))):a=rnd(0,6.28);q=math.sqrt(random.random())*44*s;C(x+q*math.cos(a),y-80*s+q*.85*math.sin(a),3*s,cs[2] if random.random()<.6 else cs[0])
@keeps
def woods(y,n,r0=16,r1=30,j=26,x0=0,x1=900,cs=('#c98a2f','#d9a53f','#b5653a','#a5552f','#8f8a3a','#e0b84a','#6f8a4a')):
    for _ in range(n):C(rnd(x0,x1),y+rnd(-j,j),rnd(r0,r1),pick(cs))
# weather
def mistband(y,h=40,op=.5,c='#fff'):
    i=f'm{len(o)}';A(f'<defs><linearGradient id="{i}" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset=".5" stop-color="{c}" stop-opacity="{op}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>');R(0,y-h,900,2*h,f'url(#{i})')
def mist(x,y,w,op=.55,c='#fff'):
    for dx,dy,k in((0,0,1),(-.3,9,.7),(.32,-8,.6)):R(x+dx*w-w*k/2,y+dy,w*k,13,c,f'rx="6.5" opacity="{op}"')
def lowsun(x,y,r=46):sun(x,y,r,'#fff3cf','#ffd98a')
def fc(x,y,s):pc(x,y,s,'#fff','#d9d3dc')
def vee(x,y,s=1,n=9,c='#3a4a5e',f=1):
    """geese or cranes flying south in a V"""
    for i in range(n):k=(i+1)//2;d=1 if i%2 else -1;a=x-f*k*17*s;b=y+d*k*10*s;L(f'M{a-8*s} {b-4*s}q{5*s} {-4*s} {8*s} {3*s}q{4*s} {-7*s} {9*s} {-3*s}',c,2.8*s)
def smoke(x,y,h=120,w=20,op=.4,c='#fff',seed=1):
    r=random.Random(seed);a=x;b=y
    for i in range(int(h//16)):t=i*16/h;C(a+math.sin(i*.9+seed)*w*t,b-i*16,(7+t*w*.9),c,f'opacity="{op*(1-t*.75):.2f}"')
def puddle(x,y,w,sky='#bcd8e6'):E(x,y,w,w*.2,'#8d8a78');E(x,y,w*.92,w*.165,sky);E(x-w*.2,y-w*.03,w*.36,w*.045,'#fff','opacity=".55"')
def umbrella(x,y,s=1,c='#d9362b',c2='#fff',r=0):
    """x,y: the hand that holds it"""
    G(x,y,s,1,r);L('M0 0V-86','#4a3a30',3.6);P('M-52 -84Q-46 -128 0 -132Q46 -128 52 -84Q43 -93 34 -84Q26 -94 17 -84Q8 -94 0 -84Q-8 -94 -17 -84Q-26 -94 -34 -84Q-43 -93 -52 -84Z',c);P('M-17 -84Q-14 -122 0 -132Q14 -122 17 -84Q8 -94 0 -84Q-8 -94 -17 -84Z',c2);L('M0 -132v-7','#4a3a30',3.4);Z()
def rain(n,y1=560,seed=3):
    r=random.Random(seed)
    for _ in range(n):x,y=r.uniform(0,900),r.uniform(0,y1);L(f'M{x:.0f} {y:.0f}l-5 17','#e4f1f8',2.2,'opacity=".75"')
# clothes: a warm scarf round the neck, a woollen hat, a flat cap
_person=person
WARM=('#c9452f','#e0a83a','#2f6a8f','#8a4a8f','#3f7a52','#d9762f')
def person(x,y,h,top='#3f8fd0',leg='#2d3340',hair='#4a3426',skin=None,neck=None,hat=None,**k):
    f=k.get('f',1);wool=None
    if hat in('wool','beanie'):wool=k.pop('hatc',pick(WARM));hat=None
    k.pop('hatc',None);flat=hat=='flat';_person(x,y,h,top,leg,hair,skin,hat=None if flat else hat,**k)
    i=len(o)
    if neck:
        c=neck if isinstance(neck,str) else pick(WARM);G(x,y,h/150,f);P('M-14 -125Q0 -115 14 -125L15 -115Q0 -105 -15 -115Z',c);P('M5 -114L3 -86L14 -84L15 -115Z',c);L('M4 -92l10 2M-9 -118l3 7M1 -115v7','#fff',2,'opacity=".55"');Z()
    if wool:G(x,y,h/150,f);P('M-16 -142Q-17 -165 0 -166Q17 -165 16 -142Z',wool);R(-17,-147,34,8,'#fff6e2','rx="4"');C(0,-168,5.5,'#fff6e2');Z()
    if flat:G(x,y,h/150,f);P('M-17 -143Q-20 -160 0 -161Q18 -161 18 -146L25 -141Q14 -140 6 -143Z','#6d5a48');P('M-17 -143Q-20 -160 0 -161Q-12 -152 -8 -143Z','#000','opacity=".18"');Z()
    KEEP.append((i,len(o)))
# things of the season (x,y bottom centre)
@keeps
def basket(x,y,s=1,what='chestnuts',handle=True):
    G(x,y,s);E(2,2,36,7,'#000','opacity=".2"')
    if handle:L('M-24 -28Q0 -78 24 -28','#8d5a30',5)
    cs={'chestnuts':('#5f2f1a','#7a3f22','#8f5230'),'apples':('#c9301f','#d9452b','#e8b23a'),'grapes':('#5a2a6a','#7a3f8c','#4a2058'),'mushrooms':('#c98f4a','#e0b45a','#a5622a'),'olives':('#3f4a2a','#5a6a35','#2f2538'),'corn':('#f0b92e','#f7cf55','#e0a020'),'bread':('#d9954a','#c47f38','#e8b36a')}[what]
    for a in range(30):C(rnd(-26,26),-30-rnd(0,12)*(1-abs(a%7-3)/5),{'apples':8.5,'grapes':5,'olives':4.6}.get(what,6.5),pick(cs))
    P('M-32 -30H32L24 0H-24Z','#c08a4a');[L(f'M{-30+i*2.2} {-22+i*7}H{30-i*2.2}','#8d5a30',2.2) for i in range(4)];[L(f'M{-24+i*12} -30L{-19+i*9.5} 0','#e0b06a',2) for i in range(5)];R(-34,-33,68,6,'#a5703a','rx="3"');Z()
@keeps
def burr(x,y,s=1,open_=True):
    """a chestnut in its spiny shell"""
    G(x,y,s);C(0,0,15,'#b5a03a');[L(f'M{12*math.cos(a):.1f} {12*math.sin(a):.1f}L{22*math.cos(a+.1):.1f} {22*math.sin(a+.1):.1f}','#cdb94a' if i%2 else '#8f8030',2) for i,a in enumerate([k*.33 for k in range(19)])]
    if open_:E(0,1,11,9,'#f3e6c4');P('M-9 3Q-8 -8 0 -7Q8 -8 9 3Q0 9 -9 3Z','#6b3219');P('M-4 -5Q0 -9 4 -5Q0 -3 -4 -5Z','#e8d2ac');L('M-5 1Q-3 -3 0 -4','#c08a62',1.8)
    Z()
def nut(x,y,s=1,r=0):G(x,y,s,1,r);P('M-9 4Q-10 -7 0 -11Q10 -7 9 4Q0 9 -9 4Z','#6b3219');P('M-9 4Q0 9 9 4Q0 1 -9 4Z','#c9a274');L('M-5 -1Q-3 -6 1 -7','#c08a62',1.8);Z()
@keeps
def shroom(x,y,s=1,c='#b5652f',spots=False):
    G(x,y,s);E(1,1,15,4,'#000','opacity=".18"');P('M-6 0Q-5 -14 -4 -22H5Q6 -12 8 0Z','#f3e6cd');P('M-6 0Q-5 -14 -4 -22H-1Q-2 -10 -1 1Z','#000','opacity=".1"');P('M-20 -19Q-17 -40 0 -41Q18 -40 21 -19Q0 -13 -20 -19Z',c);P('M-20 -19Q0 -13 21 -19Q0 -23 -20 -19Z','#f0d9b5');E(-6,-32,5,3,'#fff','opacity=".35"')
    if spots:[C(a,b,2.6,'#fff') for a,b in((-9,-25),(2,-33),(11,-25))]
    Z()
@keeps
def pumpkin(x,y,s=1,c=('#c9601f','#e8812b','#f5a24a')):
    G(x,y,s);E(3,1,34,6,'#000','opacity=".2"');E(-18,-18,15,18,c[0]);E(18,-18,15,18,c[0]);E(-9,-19,14,20,c[1]);E(9,-19,14,20,c[1]);E(0,-19,11,21,c[2]);P('M-3 -38Q-4 -48 4 -52L8 -49Q3 -45 4 -38Z','#5a7a35');Z()
@keeps
def corncob(x,y,s=1,r=0,c='#f0b92e'):
    G(x,y,s,1,r);P('M-7 0Q-10 -26 0 -38Q10 -26 7 0Z',c);[C(-4+(i%3)*4,-5-(i//3)*6,1.6,'#c98a1a') for i in range(15)];P('M-8 2Q-16 -14 -9 -24Q-6 -10 0 3Q6 -10 10 -24Q16 -12 8 2Z','#c9b66a');Z()
def woodpile(x,y,s=1,n=5):
    for j in range(n):
        for i in range(n-j):a=x+(i-(n-j-1)/2)*26*s;b=y-12*s-j*22*s;C(a,b,12.5*s,'#7a4a2c');C(a,b,10*s,'#d9ab74');C(a,b,6*s,'none','stroke="#a5703f" stroke-width="1.6"');C(a,b,2*s,'#a5703f')
def bonfire(x,y,s=1,logs=True):
    G(x,y,s);E(0,2,46,8,'#000','opacity=".25"')
    if logs:[L(d,'#6b3f26',10) for d in('M-36 -2L20 -14','M36 -2L-20 -14','M-22 2H24')]
    P('M-28 -8Q-36 -40 -14 -58Q-14 -40 -4 -44Q-10 -74 10 -92Q8 -66 22 -56Q34 -44 26 -8Z','#e8622a');P('M-16 -8Q-22 -32 -6 -44Q-4 -30 4 -36Q4 -54 12 -60Q12 -40 18 -30Q20 -16 14 -8Z','#f7a93a');P('M-6 -8Q-10 -24 2 -32Q10 -20 7 -8Z','#fff0b0');Z()
@keeps
def robin(x,y,s=1,f=1):
    G(x,y,s,f);L('M-3 -4V6M4 -4V6','#6b4a34',2);P('M-26 -16Q-16 -34 4 -34Q20 -34 18 -18Q14 -4 -4 -4Q-16 -6 -26 -16Z','#8a7358');P('M2 -34Q20 -36 18 -18Q14 -8 4 -8Q-4 -20 2 -34Z','#e0652b');P('M4 -8Q-4 -4 -10 -6Q-2 -14 2 -18Z','#f3ead8');P('M17 -28L26 -25L17 -22Z','#4a3a30');C(12,-28,1.9,'#1b1513');L('M-24 -16L-40 -12','#8a7358',6);Z()
@keeps
def hedgehog(x,y,s=1,f=1):
    G(x,y,s,f);E(0,1,30,5,'#000','opacity=".2"');P('M-28 0Q-32 -30 -4 -32Q18 -32 22 -12L22 0Z','#6b5140');[L(f'M{a} {b}l{-5+i%3} -8','#3f2f26' if i%2 else '#a58a6e',2.2) for i,(a,b) in enumerate([(-24+q*7,-8-9*r-(q%2)*2) for r in range(3) for q in range(6-r)])];P('M14 -16Q30 -14 36 -4Q30 1 16 0Z','#d9b48c');C(36,-4,3,'#2b2018');C(24,-9,2,'#1b1513');[E(a,0,4,2.6,'#8a6a52') for a in(-14,12)];Z()
@keeps
def squirrel(x,y,s=1,f=1):
    G(x,y,s,f);E(0,1,20,4,'#000','opacity=".2"');P('M-10 -2Q-44 -6 -38 -40Q-30 -62 -12 -50Q-26 -44 -22 -28Q-18 -14 -4 -8Z','#b5542a');P('M-12 0Q-16 -30 4 -34Q18 -30 14 0Z','#c4632f');E(6,-12,6,11,'#f5dcc0');C(10,-42,11,'#c4632f');P('M3 -50L4 -62L11 -52Z','#c4632f');C(13,-44,1.9,'#1b1513');E(18,-38,5,4,'#f5dcc0');nut(20,-22,.7);Z()
def barrow(x,y,s=1,f=1,what=None):
    G(x,y,s,f);L('M-70 -44L20 -20','#8d5a36',6);P('M-34 -44H40L24 -12H-20Z','#4f7f5f' if what!='grapes' else '#a5622a');P('M-34 -44H-20L-10 -12H-20Z','#000','opacity=".18"');C(34,-8,13,'#3a3a40');C(34,-8,5,'#b9b4a8');R(-24,-12,5,14,'#5a3d2c');Z()
    if what:i=len(o);[leaf(x+s*f*rnd(-28,34),y-s*(44+rnd(0,14)),.8*s) for _ in range(34)] if what=='leaves' else None;KEEP.append((i,len(o)))
def rake(x,y,h=120,r=12):G(x,y,h/120,1,r);L('M0 0V-120','#a5703a',4.5);L('M-16 0H16','#6b4a34',5);[L(f'M{-15+i*6} 0v9','#6b4a34',2.6) for i in range(6)];Z()
def starlings(x,y,n=50,w=130,h=50,seed=2,c='#3a4456'):
    r=random.Random(seed)
    for _ in range(n):a=r.uniform(0,6.283);q=math.sqrt(r.random());px,py=x+w*q*math.cos(a),y+h*q*math.sin(a)+18*math.sin(px*.03) if 0 else y+h*q*math.sin(a);L(f'M{px-4:.0f} {py-2:.0f}q3 -2 4 1q2 -4 5 -1',c,2)
def group(id):A(f'<g id="{id}">')          # end with Z()
def mirror(id,y,op=.4,clip=None):
    """the group id again, upside down in the water below the line y. clip=(x,y,w,h)"""
    k=len(o);x0,y0,w,h=clip or(0,y,900,900-y);A(f'<clipPath id="u{k}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#u{k})" opacity="{op}"><use href="#{id}" transform="translate(0 {2*y}) scale(1 -1)"/></g>')
def crate(x,y,s=1,what='grapes',c=('#7d8288','#5d6268','#9aa0a6'),r=0):
    """the grey plastic crates that carry the grapes, olives, apples or chestnuts today"""
    k=len(o);G(x,y,s,1,r);cs={'grapes':('#3a2350','#4f2f6a','#2b1a3f'),'white':('#a9b04a','#c4c95f','#8f9a3a'),'olives':('#3f4a2a','#5a6a35','#2f2538'),'apples':('#c9301f','#d9452b','#e8b23a'),'chestnuts':('#5f2f1a','#7a3f22','#8f5230'),'oranges':('#e8812b','#f0a03a','#d9702b'),'persimmons':('#e8622a','#f07f35','#d9502b')}.get(what)
    if cs:[C(rnd(-33,33),-34-rnd(0,9),7 if what in('apples','oranges','persimmons') else 5,pick(cs)) for _ in range(46)]
    P('M-40 -34H40L34 0H-34Z',c[0]);P('M-40 -34H-26L-22 0H-34Z',c[1]);R(-42,-37,84,6,c[2],'rx="2"');[R(-28+i*10,-26+j*9,6,4,c[1]) for i in range(6) for j in range(3)];Z();KEEP.append((k,len(o)))
def back(x,y,h,top='#3f8fd0',leg='#2d3340',hair='#4a3426',skin=None,arms=None,shorts=False,f=1,hat=None,bun=False):
    """a person seen from behind"""
    skin=skin or SKIN[0];G(x,y,h/150,f)
    if shorts:P('M-17 -48L-15 -2H-4L-1 -40L4 -2H15L17 -48Z',skin);P('M-20 -74L-19 -40H-2L0 -50L2 -40H19L20 -74Z',leg)
    else:P('M-19 -74L-17 -4H-3L0 -52L4 -4H18L20 -74Z',leg);E(-9,-3,10,5,'#3a2a20');E(12,-3,10,5,'#3a2a20')
    P('M-22 -66Q-26 -112 -12 -120H12Q26 -112 22 -66Z',top);P('M22 -66Q26 -112 12 -120H5Q12 -100 11 -66Z','#000','opacity=".13"');L('M0 -112V-72','#000',1.6,'opacity=".12"')
    for d,c in arms or():
        L(d,c or top,10);t=d.replace('Q',' ').replace('M',' ').split();C(float(t[-2]),float(t[-1]),6,skin)
    R(-5,-126,10,10,skin);C(0,-137,14.5,hair);P('M-9 -126Q0 -121 9 -126L7 -132H-7Z',hair)
    if bun:C(0,-150,7.5,hair)
    if hat=='straw':E(0,-146,27,6,'#e8c667');P('M-14 -147Q-13 -164 0 -164Q13 -164 14 -147Z','#f0d584');R(-14,-151,28,4,'#c0392b')
    elif hat=='cap':P('M-15 -140Q-16 -157 0 -157Q16 -157 15 -140Z','#4a5a6a')
    elif hat=='flat':P('M-17 -143Q-19 -160 0 -161Q19 -160 17 -143Z','#6d5a48')
    elif hat=='wide':E(0,-146,27,6,'#2b2b33');P('M-14 -147Q-13 -164 0 -164Q13 -164 14 -147Z','#2b2b33')
    Z()
def schist(x,y,w,h,c=('#6f655c','#574e47','#8a7f74','#7d6f5f'),row=13,mortar='#4a423c',seed=3):
    """wall of flat dark stones; x left, y top"""
    r=random.Random(seed);k=len(o);A(f'<clipPath id="s{k}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#s{k})">');R(x,y,w,h,mortar);b=y
    while b<y+h:
        q=row*r.uniform(.75,1.3);a=x-r.uniform(0,30)
        while a<x+w:l=r.uniform(20,62);R(a,b,l-2.5,q-2.5,r.choice(c),'rx="2"');a+=l
        b+=q
    Z()
VL=('#d9822b','#c9553a','#e8b23a','#b5452f','#c98a1f','#a9b03f')
@keeps
def vrow(x0,y0,x1,y1,h0,h1,n,cs=VL,gr=True):
    """a row of autumn vines from (x0,y0) to (x1,y1), h0 and h1 high at its ends"""
    L(f'M{x0} {y0-h0*.75}L{x1} {y1-h1*.75}','#8a7a66',max(1,h0*.02+h1*.02))
    for i in range(n):
        t=(i+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;h=h0+(h1-h0)*t;w=math.hypot(x1-x0,y1-y0)/n;R(x-h*.025,y-h*.8,h*.05,h*.8,'#6d4c38')
        for _ in range(9):C(x+rnd(-.55,.55)*w,y-h*rnd(.42,.95),h*rnd(.1,.17),pick(cs))
        if gr and i%2==0 and h>30:
            for _ in range(8):C(x+rnd(-.1,.1)*h,y-h*rnd(.22,.44),h*.045,pick(('#3a2350','#4f2f6a')))
# what fills a plain tile (tile size z), different each time
def decof(r,c,k,z,sk=3,gr='grass'):
    x,y=c*z+z/2+[-9,11,0,15][k%4],r*z+z/2+[8,-9,14,-3][k%4];n=r*5+c*3+k;q=z/150
    if globals().get('IN') and r<sk:deco_in(x,y,n,q);return
    if r<sk:
        if gr=='night':
            for i in range(3):a,b,s=x+rnd(-42,42),y+rnd(-42,42),rnd(6,13);P(f'M{a} {b-s}L{a+s*.25} {b-s*.25}L{a+s} {b}L{a+s*.25} {b+s*.25}L{a} {b+s}L{a-s*.25} {b+s*.25}L{a-s} {b}L{a-s*.25} {b-s*.25}Z','#ffe9a8')
            if n%2:pc(x,y,.36,'#4a5aa0','#38488c')
        else:[lambda:fc(x,y,.62),lambda:vee(x+20,y,1.25,7),lambda:blowing(5,x-46,x+46,y-44,y+44,1.5),lambda:(fc(x-20,y-28,.38),birds((x-30,y+30,1.2),(x+24,y+20,1.3),(x+36,y-34,1.1))),lambda:(blowing(3,x-46,x+46,y-44,y+10,1.4),fc(x+4,y+34,.42)),lambda:starlings(x,y,26,46,34,n),lambda:birds((x-32,y-22,1.6),(x+18,y-2,1.5),(x-10,y+32,1.4),(x+38,y+40,1.2))][n%7]()
        return
    y+=z*.24
    if gr=='lake':[lambda:(duck(x-20,y-24,1.05),duck(x+24,y+6,1.05,-1)),lambda:(litter(x-46,x+46,y-50,y+6,9,1.7),L(f'M{x-40} {y-20}q12 -7 24 0t24 0t24 0','#e4f7fb',3)),lambda:(rock(x-16,y,26,'#a89f90'),rock(x+22,y+5,17,'#c2b8a8'),L(f'M{x-46} {y+8}q12 -6 24 0t24 0t24 0','#e4f7fb',3)),lambda:rowboat(x,y-6,.8,pick(['#d9362b','#2c7fd0','#1b8a4b']))][n%4]()
    elif gr=='sea':[lambda:sail(x,y+14,.5,pick(['#fff','#f4b41a','#d9362b'])),lambda:(duck(x-20,y-24,1.05),duck(x+24,y+6,1.05,-1)),lambda:rowboat(x,y-6,.8,pick(['#d9362b','#2c7fd0','#1b8a4b'])),lambda:gull(x,y-26,1),lambda:(litter(x-46,x+46,y-50,y+6,9,1.7),L(f'M{x-40} {y-20}q12 -7 24 0t24 0t24 0','#e4f7fb',3))][n%5]()
    elif gr in('floor','night'):[lambda:pumpkin(x,y,1.25),lambda:(pigeon(x-26,y-8,.95),pigeon(x+26,y+6,.95,-1,'#e8ecf0'),litter(x-50,x+50,y-40,y+10,7,1.5)),lambda:cat(x,y,.92,*pick([('#e08a3a','#b9682a'),('#8d8a90','#6a6870'),('#4a4a55','#2f2f38')])),lambda:dog(x,y,.82),lambda:basket(x,y,1.25,pick(['chestnuts','apples','corn'])),lambda:pile(x,y,.85)][n%6]()
    elif gr=='table':[lambda:basket(x,y,1.1,'chestnuts',False),lambda:bread(x,y-6,.9),lambda:(C(x-14,y-22,19,'#d9362b'),C(x+18,y-16,18,'#c9a52a'),L(f'M{x-14} {y-38}v-10M{x+18} {y-32}v-9','#6b4a34',3)),lambda:grapes(x,y,.85),lambda:(burr(x-20,y-24,1.15),nut(x+18,y-14,1.3,10),nut(x+34,y-30,1.1,-20)),lambda:pumpkin(x,y,1.1)][n%6]()
    elif gr=='none':return
    else:[lambda:(shroom(x-16,y,1.25),shroom(x+18,y+4,.95,'#c9452f',True),tufts(x-46,x+46,y-2,y+12,4)),lambda:(rock(x-14,y,25,'#a89f90'),rock(x+22,y+4,17,'#c2b8a8'),litter(x-48,x+48,y-30,y+10,8,1.4)),lambda:hedgehog(x,y,1.25,1 if c%2 else -1),lambda:pumpkin(x,y,1.2),lambda:robin(x,y-14,1.35,1 if c%2 else -1),lambda:(burr(x-22,y-14,1.1),burr(x+18,y-26,.9),nut(x+8,y,1.1,20),litter(x-48,x+48,y-40,y+8,6,1.4)),lambda:squirrel(x,y,1.15,1 if c%2 else -1)][n%7]()
def deco_in(x,y,n,q):
    def pl():C(x+3,y+4,36*q,'#000','opacity=".15"');C(x,y,36*q,'#fffaf0');C(x,y,33*q,pick(['#1f4fbf','#b5452f','#3f7a52']));C(x,y,25*q,'#fffaf0');[C(x+12*q*math.cos(i*1.047),y+12*q*math.sin(i*1.047),7.5*q,'#e0a83a') for i in range(6)];C(x,y,6*q,'#b5452f')
    def al():L(f'M{x} {y-54*q}V{y+36*q}','#d9c08a',5);[(C(x+a,y-30*q+i*16*q,11*q,'#fffaf0'),C(x+a-3,y-32*q+i*16*q,5*q,'#e2c9d9')) for i in range(5) for a in(-12*q,12*q)]
    def co():L(f'M{x} {y-56*q}v14','#8d5a36',4);[corncob(x+a*q,y+b*q,1*q,r_) for a,b,r_ in((-18,14,14),(18,14,-14),(0,24,0))]
    def ch():L(f'M{x} {y-58*q}v16','#5a3a2a',4);[P(f'M{x+a*q-7*q} {y-40*q}Q{x+a*q-12*q} {y} {x+a*q} {y+34*q}Q{x+a*q+12*q} {y} {x+a*q+7*q} {y-40*q}Z',c_) for a,c_ in((-20,'#8f3a28'),(0,'#a5452f'),(20,'#7a3020'))]
    def le():[leaf(x+a*q,y+b*q,1.5*q) for a,b in((-26,-20),(20,-28),(-4,8),(30,16),(-30,30))]
    [pl,al,co,ch,le][n%5]()
def finish_autumn(id,n=7):
    import os
    if globals().get('FALL',True):autumn(green=globals().get('GREEN',.12))
    for a in json.loads(os.environ.get('EXTRA','[]')):decof(*a,900/n,globals().get('SK',3),globals().get('GR','grass'))
    p=f'/home/claude/drawing/scenes/{id}.svg';finish(p);return p
