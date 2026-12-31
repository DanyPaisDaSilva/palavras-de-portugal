import random,math,json
random.seed(7)
o=[];A=o.append
ST,SH,LT,GL='#f4e2bf','#d6b98a','#fff6df','#41608a'
def R(x,y,w,h,f,e=''):A(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>')
def C(x,y,r,f,e=''):A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>')
def E(x,y,a,b,f,e=''):A(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" {e}/>')
def P(d,f,e=''):A(f'<path d="{d}" fill="{f}" {e}/>')
def L(d,s,w,e=''):A(f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')
A('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900" width="900" height="900"><defs>
<linearGradient id="sky" x2="0" y2="1"><stop offset="0" stop-color="#3d9bdc"/><stop offset=".55" stop-color="#a9dcf0"/><stop offset="1" stop-color="#ffe9bf"/></linearGradient>
<linearGradient id="lawn" x2="0" y2="1"><stop offset="0" stop-color="#a5cc52"/><stop offset="1" stop-color="#5a9a3a"/></linearGradient>
<linearGradient id="water" x2="0" y2="1"><stop offset="0" stop-color="#8fd3e6"/><stop offset="1" stop-color="#2f86b5"/></linearGradient>
<linearGradient id="path" x2="0" y2="1"><stop offset="0" stop-color="#f7dfa8"/><stop offset="1" stop-color="#e6bd78"/></linearGradient></defs>''')
R(0,0,900,560,'url(#sky)')
for r,a in((130,.18),(95,.28),(68,.45)):C(610,118,r,'#fff3b0',f'opacity="{a}"')
C(610,118,48,'#fff6c9')
def cloud(x,y,s):
    b=[(-70,8,30),(-35,-12,40),(12,-24,48),(55,-4,36),(88,12,24)]
    A(f'<g transform="translate({x} {y}) scale({s})">')
    for dx,dy,r in b:C(dx,dy+9,r,'#cfe6f2')
    R(-72,14,164,34,'#cfe6f2','rx="17"')
    for dx,dy,r in b:C(dx+3,dy,r,'#fff')
    R(-70,6,160,32,'#fff','rx="16"');A('</g>')
def tree(x,y,w,h,c1,c2):
    n=4
    R(x-w*.05,y-h*.12,w*.1,h*.14,'#6b4a34')
    for i in range(n):
        t=i/n;ww=w*(1-.2*i)/2;yy=y-h*.08-h*.21*i
        P(f'M{x-ww} {yy}Q{x-ww*.35} {yy-h*.12} {x} {yy-h*.4}Q{x+ww*.35} {yy-h*.12} {x+ww} {yy}Q{x+ww*.5} {yy+h*.035} {x} {yy}Q{x-ww*.5} {yy+h*.035} {x-ww} {yy}Z',c1)
        P(f'M{x} {yy-h*.4}Q{x+ww*.35} {yy-h*.12} {x+ww} {yy}Q{x+ww*.5} {yy+h*.035} {x+ww*.1} {yy}Q{x+ww*.2} {yy-h*.2} {x} {yy-h*.4}Z',c2)
def bush(x,y,r,c1,c2,c3):
    for dx,dy,k in((-.6,.15,.62),(.6,.12,.65),(0,-.3,.8),(-.3,.3,.6),(.35,.35,.6)):C(x+dx*r,y+dy*r,k*r,c1)
    for dx,dy,k in((-.45,.0,.42),(.65,-.05,.5),(.12,-.45,.62)):C(x+dx*r,y+dy*r,k*r,c2)
    for dx,dy,k in((.75,-.2,.25),(.3,-.65,.3)):C(x+dx*r,y+dy*r,k*r,c3)
def pin(x,y,h=26,w=8):
    R(x-w/2,y-h*.45,w,h*.45,ST);R(x-w/2,y-h*.45,w*.4,h*.45,SH)
    P(f'M{x-w*.75} {y-h*.45}L{x} {y-h}L{x+w*.75} {y-h*.45}Z',ST);P(f'M{x-w*.75} {y-h*.45}L{x} {y-h}L{x} {y-h*.45}Z',SH);C(x,y-h,w*.3,LT)
def parapet(x,y,w,n):
    R(x-4,y-4,w+8,12,LT);R(x-4,y+6,w+8,4,SH)
    s=w/n
    for i in range(n):
        cx=x+s*(i+.5);P(f'M{cx-s*.36} {y-4}v-9q{s*.36} -14 {s*.72} 0v9Z',ST);C(cx,y-10,s*.12,SH)
    pin(x,y,34,10);pin(x+w,y,34,10)
def arch(x,y,w,h,f=GL,rope=True):
    d=f'M{x} {y+h}V{y+w*.55}Q{x+w*.02} {y+w*.1} {x+w/2} {y-w*.12}Q{x+w*.98} {y+w*.1} {x+w} {y+w*.55}V{y+h}Z'
    P(d,f)
    P(f'M{x} {y+h}V{y+w*.55}Q{x+w*.02} {y+w*.1} {x+w/2} {y-w*.12}V{y+w*.1}Q{x+w*.25} {y+w*.25} {x+w*.22} {y+w*.6}V{y+h}Z','#24395e','opacity=".55"')
    if rope:
        L(d[:-1],LT,max(3,w*.14));L(d[:-1],SH,max(1.4,w*.07),f'stroke-dasharray="2 {max(4,w*.18):.1f}"')
def window(x,y,w,h):
    arch(x,y,w,h);L(f'M{x+w/2} {y}V{y+h}M{x} {y+h*.6}H{x+w}',LT,2.4);R(x-5,y+h,w+10,5,LT);R(x-5,y+h+4,w+10,3,SH)
def block(x,y,w,h):
    R(x,y,w,h,ST);R(x,y,w*.1,h,SH,'opacity=".75"');R(x+w*.93,y,w*.07,h,LT)
def flowers(x,y,a,b,cols,n):
    for _ in range(n):
        t=random.random()*6.283;q=math.sqrt(random.random())*.92;px,py=x+a*q*math.cos(t),y+b*q*math.sin(t)
        c=random.choice(cols);C(px,py,4.6,c);C(px+1,py-1,1.7,'#fff7c8')
def swan(x,y,s,f=1):
    A(f'<g transform="translate({x} {y}) scale({s*f} {s})">')
    P('M-34 4Q-40 -20 -8 -16Q14 -14 24 0Q22 14 -6 14Q-30 14 -34 4Z','#fff');P('M-34 4Q-30 14 -6 14Q22 14 24 0Q6 10 -34 4Z','#cfe0ea')
    L('M20 0Q34 -8 26 -24Q18 -40 32 -44','#fff',8.5);C(33,-44,6.5,'#fff');P('M38 -47L51 -41L38 -39Z','#f08a24');C(35,-46,1.7,'#222');P('M-28 -6Q-10 -26 10 -8Q-6 0 -28 -6Z','#eaf3f8');A('</g>')

def round_arch(x,y,w,h,f=GL):
    P(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}Z',f)
    P(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w*.5} {y}V{y+w*.2}Q{x+w*.24} {y+w*.25} {x+w*.22} {y+w*.6}V{y+h}Z','#24395e','opacity=".55"')
    L(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}',LT2,max(2.6,w*.12))

SKIN=['#e8b48c','#d99a70','#c98f6b']
def grad(id,*st):return f'<linearGradient id="{id}" x2="0" y2="1">'+''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in st)+'</linearGradient>'
def finish(name):
    A('</svg>');open(name,'w').write('\n'.join(o))
def railing(x0,x1,y,h=44,c='#2f3a44'):
    R(x0,y-h,x1-x0,4,c);R(x0,y-8,x1-x0,3,c)
    for x in range(int(x0)+4,int(x1),13):R(x,y-h,2.6,h,c)
def bottle(x,y,s=1):
    R(x-9*s,y-34*s,18*s,34*s,'#a9dcf0',f'rx="{4*s}"');R(x-9*s,y-34*s,6*s,34*s,'#7cc0e0',f'rx="{3*s}"');P(f'M{x-9*s} {y-31*s}Q{x-8*s} {y-42*s} {x-4*s} {y-44*s}H{x+4*s}Q{x+8*s} {y-42*s} {x+9*s} {y-31*s}Z','#a9dcf0')
    R(x-4*s,y-50*s,8*s,7*s,'#2563b8','rx="1.5"');R(x-9*s,y-24*s,18*s,11*s,'#fff');R(x-9*s,y-20*s,18*s,3*s,'#d9362b')
ST2,SH2,LT2='#f0dcb4','#cfae7c','#fff4d8'
