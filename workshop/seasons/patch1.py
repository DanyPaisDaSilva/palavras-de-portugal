import re
p='/home/claude/palavras-de-portugal/game.js';g=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global g
    assert g.count(a)==n,(g.count(a),a[:120]);g=g.replace(a,b)
r("const $=i=>document.getElementById(i),app=$('app'),N=6;","const $=i=>document.getElementById(i),app=$('app');")
r(",TAIL=9,HINTS=3;",",HINTS=2;\n/* the seasons. Z: the season of the puzzle, M: the season of the map. N: tiles along the frame, TAIL: feathers for a hint */\nlet Z=SEASONS[0],M=SEASONS[0],N=Z.frame,TAIL=Z.feathers;\nconst of=id=>SEASONS.find(z=>z.id===id),list=z=>STOPS.flatMap((s,i)=>s.season===z.id?[i]:[]),the=(z,up)=>(up?z.article.toUpperCase():z.article)+' '+z.name.toLowerCase();")
r("/* W: the whole journey, kept on this phone. S: the puzzle on screen, one entry of W.stops */","/* W: the whole journey, kept on this phone. S: the puzzle on screen, one entry of W.stops.\n   v: the format. tail: coloured feathers. opened, seen: seasons that have opened, and openings she has watched. told: new levels she has read about */")
r("const START=()=>({cur:STOPS[0].id,stops:{},tail:0,sound:true,seenW:false,seenP:false});","const START=()=>({v:FORMAT,cur:STOPS[0].id,stops:{},tail:0,sound:true,seenW:false,seenP:false,opened:[],seen:[],told:[]});")
# FORMAT must exist before START runs
r("let W=START(),S=NEW()","const FORMAT=3;\nlet W=START(),S=NEW()")
r("const KEY='palavras-de-portugal',FORMAT=2;","const KEY='palavras-de-portugal';")
r("if(d?.stops)return{n:c.n,d}}","if(d?.stops)return{n:c.n,d:newer(d)}}")
r("const copy=i=>{","/* format 2 and older counted 9 letters in the rooster's tail. Now two letters are one feather */\nconst newer=d=>{if((d.v||0)<3){d.tail=(d.tail|0)>>1;d.v=3}return d};\nconst copy=i=>{")
r("if(d?.stops)return d}catch{}\n try{const o","if(d?.stops)return newer(d)}catch{}\n try{const o")
r("if(o?.found)return{tail:o.tail,","if(o?.found)return{v:3,tail:(o.tail|0)>>1,")
# rooster
r("const angle=i=>-14+i*15.5,at=","const angle=i=>-14+124*i/(TAIL-1),at=")
r("const galo=()=>`<svg","""const petals=(x,y,c,k)=>`<g transform="translate(${x} ${y}) scale(${k})"><g fill="${c}" stroke="#12357f">${[[0,-7],[6.700,-2],[4,6],[-4,6],[-6.700,-2]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="6"/>`).join('')}</g><circle r="4.200" fill="#f4b41a"/></g>`;
/* what he wears in each season */
const WEAR={verao:'<path d="M136 70L163 64" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M99 64h12v14q-10 2-12-8z" fill="#1f5fc4" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="M111 60h30q2 24-13 25q-15 0-17-25z" fill="#1f5fc4" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><path d="M119 67h8" stroke="#bcd8ff" stroke-width="4" stroke-linecap="round"/>',
 outono:'<path d="M110 102Q136 118 166 104L170 122Q138 138 114 121Z" fill="#f07a1f"/><path d="M120 122L112 164L134 168L138 126Z" fill="#f07a1f"/><path d="M118 134l19 3M115 148l20 3M128 111l-2 14M148 112l2 14" stroke="#fff3cf" stroke-width="5"/><path d="M100 60Q88 40 112 30Q140 14 160 26Q176 36 168 62Q134 48 100 60Z" fill="#8a5a34"/><path d="M112 30Q136 34 168 62M132 22Q152 30 168 50" stroke="#6b4224" stroke-width="3" fill="none"/><path d="M98 52Q80 56 76 68Q98 72 128 60Q112 50 98 52Z" fill="#6b4224"/><circle cx="142" cy="21" r="5" fill="#6b4224"/>',
 inverno:'<path d="M104 52Q108 2 150-6Q186-8 192 32Q176 14 166 22Q164 36 162 52Z" fill="#d9362b"/><path d="M150-6Q164 6 166 22" stroke="#a82219" stroke-width="3" fill="none"/><rect x="97" y="42" width="72" height="18" rx="9" fill="#fff" stroke="#c9d6ea" stroke-width="2"/><circle cx="192" cy="36" r="12" fill="#fff" stroke="#c9d6ea" stroke-width="2"/>',
 primavera:'<path d="M100 58Q130 38 162 54" stroke="#1f9a55" stroke-width="7" fill="none" stroke-linecap="round"/>'+petals(104,57,'#fff',1)+petals(120,49,'#f59ac0',1.1)+petals(138,46,'#fff',1.1)+petals(155,51,'#c79af0',1)};
const galo=(wear=Z.id)=>`<svg""")
r("""<g class="fe" style="transform:${at(214,160,angle(i))}"><path d="M-6 0Q-19-70-4-112Q4-122 12-110Q21-70 6 0Z" fill="#e4dcc6" stroke="#8d7f5e" stroke-width="2"/><circle cx="4" cy="-96" r="5.500" fill="#fff"/></g>""","""<g class="fe" style="transform:${at(214,160,angle(i))}"><path transform="scale(${wide()} 1.020)" d="M-6 0Q-19-70-4-112Q4-122 12-110Q21-70 6 0Z" fill="#e4dcc6" stroke="#8d7f5e" stroke-width="2"/><circle cx="${4*wide()}" cy="-97" r="6" fill="#fff"/></g>""")
r("const petals=","const wide=()=>Math.min(1.5,(9/TAIL)**.75).toFixed(3);      /* fewer feathers are wider */\nconst petals=")
r(""".join('')}</g></g></svg>`;
$('galo').innerHTML=galo();const FE=[...$('galo').querySelectorAll('.fe path')];""",""".join('')}${WEAR[wear]||''}</g></g></svg>`;
let FE=[];""")
# frame of the season
r("$('board').innerHTML=Array(N*N).fill('<i></i>').join('');const spots=[...$('board').children];","""let spots=[];
const theme=z=>{document.documentElement.dataset.season=z.id};
function season(z){Z=z;N=z.frame;TAIL=z.feathers;theme(z);app.style.setProperty('--n',N);$('board').innerHTML=Array(N*N).fill('<i></i>').join('');spots=[...$('board').children];$('galo').innerHTML=galo();FE=[...$('galo').querySelectorAll('.fe path')];tail(W.tail)}""")
r("const a=(i/k-.25)*2*Math.PI,q=k>6?109:105;","const a=(i/k-.25)*2*Math.PI,q=k>7?113:k>6?109:105;")
r("$('plate').style.setProperty('--ls',k>6?'20%':'21%');","")
# layout
r("const row=p=>p.i>>2,inRow=p=>row(p)?pcs.length-4:4;","""/* the pieces stand in 2 or 3 rows of up to 4, as even as possible: 4 and 3, 3 and 3 and 3, 4 and 3 and 3 */
const rows=()=>Math.ceil(pcs.length/4),inRow=q=>Math.floor(pcs.length/rows())+(q<pcs.length%rows()?1:0);
const row=p=>{let q=0,i=p.i;while(i>=inRow(q))i-=inRow(q++);return[q,i]};
const LS=[21,21,21,21,21,21,21,20,19,17.5];""")
r("""const t=Math.max(14,Math.floor(Math.min((W-68)/12,(H*(H<620?.31:.36)-60)/6,34)));
 const b=Math.max(24,Math.floor(Math.min((W-36)/N,(H-head-46-6*t-14-24)/N,72)));""","""const R=rows(),k=LETTERS.length;
 /* words: the plate keeps every letter at least 46 pixels wide, the pieces share the rest */
 const least=Math.max(R>2?H*.38:0,4600/LS[k]);
 const b=Math.max(24,Math.floor(Math.min((W-36)/N,(H-head-84-R*(R>2?55:85))/N,72)));
 const t=Math.max(12,Math.floor(Math.min((W-68)/12,34,!words?((H-head-N*b-54)/R-10)/3:R<3?(H*(H<620?.31:.36)-60)/6:((H-head+4-44-76-least)/R-32)/3)));""")
r("sx:p=>ox+12+cw*(p.i%4+.5+(4-inRow(p))/2),sy:p=>y0+row(p)*rh}","sx:p=>{const[q,i]=row(p);return ox+12+cw*(i+.5+(4-inRow(q))/2)},sy:p=>y0+row(p)[0]*rh}")
r("y0+2*rh-2","y0+R*rh-2")
r("`--ls:${lets.length>6?20:21}%;","`--ls:${LS[k]}%;")
r("$('lets').style.fontSize=z*.135+'px'","$('lets').style.fontSize=z*(k>8?.12:.135)+'px'")
# hints
r("/* a hint shows two more letters of a word, and a word can get another one while more than two of its letters are hidden; S.tips holds [piece, word, letters shown] */\nconst STEP=2,more=t=>t[1].length-t[2]>STEP,","/* the first hint for a word shows its first two letters, every other one more, while more than two are hidden; S.tips holds [piece, word, letters shown] */\nconst HIDDEN=2,more=t=>t[1].length-t[2]>HIDDEN,")
r("if(!from)S.tips.push(tip);tip[2]=from+STEP;S.hints--;","if(!from)S.tips.push(tip);tip[2]=from?from+1:2;S.hints--;")
r("t[2]||STEP]","t[2]||2]")
# bonus
r("""const plan=[];for(let k=0;k<w.length;k++){if(W.tail<TAIL){W.tail++;plan.push([k,W.tail])}if(W.tail===TAIL){W.tail=0;S.hints++;plan.push(['hint',S.hints])}}
 S.bonus.push(w);save();say(`Boa! Mais ${w.length} letras para o galo`""","""/* two letters colour one feather; an odd letter is lost */
 const plan=[],pairs=w.length>>1;for(let k=0;k<pairs;k++){W.tail++;plan.push([k,W.tail]);if(W.tail>=TAIL){W.tail=0;S.hints++;plan.push(['hint',S.hints])}}
 S.bonus.push(w);save();say(`Boa! Mais ${pairs} pena${pairs>1?'s':''} para o galo`""")
r("""wave.push((async()=>{if(!calm){const z=26,f=flyer(w[k],z),g=""","""wave.push((async()=>{if(!calm)await Promise.all([2*k,2*k+1].map(async c=>{const z=26,f=flyer(w[c],z),g=""")
r("[x,y]=from[k],an=","[x,y]=from[c],an=")
r("{duration:560,delay:k*90,easing:'ease-in-out',fill:'both'});f.remove()}\n    tail(v)","{duration:560,delay:c*70,easing:'ease-in-out',fill:'both'});f.remove()}));\n    tail(v)")
r("  await Promise.all(wave);if(!calm)anim($('galo')","  if(w.length%2&&!calm){const c=w.length-1,z=26,f=flyer(w[c],z),[x,y]=from[c];wave.push(anim(f,[{transform:`translate(${x-z/2}px,${y-z/2}px) scale(1.700)`,opacity:1},{transform:`translate(${x-z/2}px,${y-z/2-34}px) scale(1.100)`,opacity:0}],{duration:620,delay:c*70,fill:'both'}).then(()=>f.remove()))}\n  await Promise.all(wave);if(!calm)anim($('galo')")
r("fe[i].firstChild.setAttribute","fe[i].querySelector('path').setAttribute")
r("at(214,160,angle(8)+6-i*1.5)","at(214,160,angle(TAIL-1)+6-i*1.5)")
r("const b=$('num').getBoundingClientRect(),q=add(","const b=($('num').offsetWidth?$('num'):$('hint')).getBoundingClientRect(),q=add(")
r("tx=b.left-a.left,ty","tx=b.left-a.left+b.width/2-13,ty")
r("while(pid!==null||drag||open('map')||open('ask')||open('copy'))","while(pid!==null||drag||covers())")
r("const free=async()","const covers=()=>['home','map','ask','copy'].some(open);\nconst free=async()")
r("const covered=()=>showing||open('map')||open('ask')||open('copy');","const covered=()=>showing||covers();")
r("if(phase==='pic'&&!open('map')&&!drag","if(phase==='pic'&&!covers()&&!drag")
# colour when a piece lands
r("S.placed.push(p.i);warm(1);if(S.placed.length===pcs.length)S.done=true;save();p.e.classList.add('placed','snap');","S.placed.push(p.i);warm(1);if(S.placed.length===pcs.length){S.done=true;unlock()}save();reveal(p);p.e.classList.add('placed','snap');")
r("function place(p){","/* the colours spread from the middle of the piece, in about half a second */\nconst reveal=p=>{const my=(p.h-1)/2,mx=(p.w-1)/2;p.u.forEach((u,k)=>u.lastChild.style.transitionDelay=`0s,${Math.round(90+110*Math.hypot(p.cells[k][0]-my,p.cells[k][1]-mx))}ms`)};\nfunction place(p){")
open(p,'w',encoding='utf8').write(g);print(len(g))
