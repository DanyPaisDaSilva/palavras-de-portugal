/* Palavras de Portugal: the game. The levels are in levels.js and the word meanings in meanings.js, both made by tools/build.py. The look is in style.css. */
{
const $=i=>document.getElementById(i),app=$('app');
const plain=w=>w.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toUpperCase();
const HOT=['#1f4fbf','#1c6fb8','#127f86','#1b8a4b','#6f8412','#b06a00','#cc4f14','#d0342c'],GALO=['#d9362b','#f4b41a','#1f5fc4','#1f9a55','#f07a1f'],HINTS=2;
/* the seasons. Z: the season of the puzzle, M: the season of the map. N: tiles along the frame, TAIL: feathers for a hint */
let Z=SEASONS[0],M=SEASONS[0],N=Z.frame,TAIL=Z.feathers;
const of=id=>SEASONS.find(z=>z.id===id),list=z=>STOPS.flatMap((s,i)=>s.season===z.id?[i]:[]),the=(z,up)=>(up?z.article.toUpperCase():z.article)+' '+z.name.toLowerCase();
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const anim=(e,k,o)=>{if(calm)return Promise.resolve();return e.animate(k,o).finished.catch(()=>{})};
/* W: the whole journey, kept on this phone. S: the puzzle on screen, one entry of W.stops.
   v: the format. In S, hints and tail (coloured feathers) belong to that puzzle alone: a new puzzle begins with 2 hints and a grey tail. opened, seen: seasons that have opened, and openings she has watched. told: new levels she has read about
   turns: counts every word and piece. Each puzzle remembers in "at" when it was last played, so Continuar finds the last one */
const NEW=(set=0,done=false)=>({set,done,found:[],placed:[],bonus:[],order:[],heat:0,hints:HINTS,tail:0,tips:[]});
const START=()=>({v:FORMAT,cur:STOPS[0].id,stops:{},sound:true,seenW:false,seenP:false,opened:[],seen:[],told:[],turns:0});
const FORMAT=3;
let W=START(),S=NEW(),STOP=STOPS[0],G={},phase='words',LETTERS='',DICT={},PLURAL={},TIPS=[],pcs=[],drag=null;
/* Saving: two copies take turns, so a damaged one never costs more than the last move. Each copy has the
   version of its format (v), a counter (n) and a checksum. Levels are saved under their id, so levels can be added or moved. */
const KEY='palavras-de-portugal';
const sum=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)};
let turn=0;
const save=()=>{try{const t=JSON.stringify(W);turn++;localStorage.setItem(KEY+'-'+turn%2,JSON.stringify({v:FORMAT,n:turn,sum:sum(t),data:t}))}catch{}};
/* format 2 and older counted 9 letters in one tail for the whole journey: now two letters are one feather, a full tail stays full,
   and the feathers go to the puzzle that is half done, if there is one.
   They also began a puzzle with 3 hints: one that was only opened begins with 2 now. This happens once, because the record says v: 3 afterwards */
const newer=d=>{if(typeof d.cur==='number')d.cur=['bucaco','luso','coimbra'][d.cur];
 if((d.v||0)<3){const k=d.tail|0;d.tail=k>8?SEASONS[0].feathers:k>>1;d.v=3;
  for(const q of Object.values(d.stops||{}))if(q&&!q.found?.length&&!q.bonus?.length&&!q.tips?.length&&!q.tip)q.hints=HINTS;
  const c=d.stops?.[d.cur];if(c&&playing(c)){d.turns=1;c.at=1}}
 if('tail' in d){const c=d.stops?.[d.cur];if(c&&playing(c))c.tail=d.tail|0;delete d.tail}
 return d};
const copy=i=>{try{const c=JSON.parse(localStorage.getItem(KEY+'-'+i));if(c&&sum(c.data)===c.sum){const d=JSON.parse(c.data);if(d?.stops)return{n:c.n,d:newer(d)}}}catch{}return null};
/* older formats: 1 kept one copy, with the level as a number */
const older=()=>{try{const d=JSON.parse(localStorage.getItem(KEY));if(d?.stops)return newer(d)}catch{}
 try{const o=JSON.parse(localStorage.getItem('palavras-portugal-2'));if(o?.found)return newer({v:1,cur:'bucaco',tail:o.tail,sound:o.sound,seenW:o.seenW,seenP:o.seenP,stops:{bucaco:{...NEW(o.set,o.done),found:o.found,placed:o.placed,bonus:o.bonus,order:o.order,heat:o.heat,hints:o.hints,tip:o.tip,tips:[]}}})}catch{}
 return null};
const load=()=>{const c=[copy(0),copy(1)].filter(Boolean).sort((a,b)=>b.n-a.n)[0];if(c)turn=c.n;return c?c.d:older()};
/* a word's letters as places on the plate; a letter that is there twice is used once each */
const idsOf=w=>{const u=[];for(const c of plain(w))u.push([...LETTERS].findIndex((l,i)=>l===c&&!u.includes(i)));return u};

/* sound */
let ac;const NOTE=[262,294,330,392,440,523,587,659,784,880,1047,1175,1319,1568];
const wake=()=>{try{ac??=new (window.AudioContext||window.webkitAudioContext)();if(ac.state!=='running')ac.resume().catch(()=>{})}catch{}};
const loud=()=>W.sound&&ac&&ac.state==='running';
const ping=(f,at=0,v=.16,d=.5)=>{if(!loud())return;const t=ac.currentTime+at;
 for(const [m,g,l] of [[1,v,d],[3.95,v*.28,d*.22]]){const o=ac.createOscillator(),a=ac.createGain();o.frequency.value=f*m;a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(g,t+.006);a.gain.exponentialRampToValueAtTime(.0004,t+l);o.connect(a).connect(ac.destination);o.start(t);o.stop(t+l+.02)}};
const crow=()=>{if(!loud())return;const t0=ac.currentTime;
 for(const [at,f1,f2,f3,d] of [[0,520,640,600,.13],[.19,560,700,640,.13],[.38,640,1040,980,.3],[.74,980,900,470,.62]]){const t=t0+at,o=ac.createOscillator(),q=ac.createBiquadFilter(),a=ac.createGain();
  o.type='sawtooth';o.frequency.setValueAtTime(f1,t);o.frequency.linearRampToValueAtTime(f2,t+d*.35);o.frequency.linearRampToValueAtTime(f3,t+d);q.type='bandpass';q.frequency.value=1500;q.Q.value=.9;
  a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(.11,t+.03);a.gain.setValueAtTime(.11,t+d*.7);a.gain.linearRampToValueAtTime(0,t+d);o.connect(q).connect(a).connect(ac.destination);o.start(t);o.stop(t+d+.02)}};
const n=i=>NOTE[Math.max(0,Math.min(NOTE.length-1,i))];
const buzz=ms=>{try{navigator.vibrate?.(ms)}catch{}};

/* the rooster, drawn once small and once for the show */
const heart=(x,y,k,c)=>`<path transform="translate(${x} ${y}) scale(${k})" d="M0 8C-14-3-9-13-3-11Q0-10 0-6Q0-10 3-11C9-13 14-3 0 8z" fill="${c}"/>`;
const angle=(i,of=TAIL)=>-14+124*i/(of-1),at=(x,y,a)=>`translate(${x}px,${y}px) rotate(${a}deg)`;
const wide=k=>Math.min(1.5,(9/k)**.75).toFixed(3);      /* fewer feathers are wider */
const petals=(x,y,c,k)=>`<g transform="translate(${x} ${y}) scale(${k})"><g fill="${c}" stroke="#12357f">${[[0,-7],[6.700,-2],[4,6],[-4,6],[-6.700,-2]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="6"/>`).join('')}</g><circle r="4.200" fill="#f4b41a"/></g>`;
/* what he wears in each season */
const WEAR={verao:'<path d="M136 70L163 64" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M99 64h12v14q-10 2-12-8z" fill="#1f5fc4" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="M111 60h30q2 24-13 25q-15 0-17-25z" fill="#1f5fc4" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><path d="M119 67h8" stroke="#bcd8ff" stroke-width="4" stroke-linecap="round"/>',
 outono:'<path d="M110 102Q136 118 166 104L170 122Q138 138 114 121Z" fill="#f07a1f"/><path d="M120 122L112 164L134 168L138 126Z" fill="#f07a1f"/><path d="M118 134l19 3M115 148l20 3M128 111l-2 14M148 112l2 14" stroke="#fff3cf" stroke-width="5"/><path d="M100 60Q88 40 112 30Q140 14 160 26Q176 36 168 62Q134 48 100 60Z" fill="#8a5a34"/><path d="M112 30Q136 34 168 62M132 22Q152 30 168 50" stroke="#6b4224" stroke-width="3" fill="none"/><path d="M98 52Q80 56 76 68Q98 72 128 60Q112 50 98 52Z" fill="#6b4224"/><circle cx="142" cy="21" r="5" fill="#6b4224"/>',
 inverno:'<path d="M104 52Q108 2 150-6Q186-8 192 32Q176 14 166 22Q164 36 162 52Z" fill="#d9362b"/><path d="M150-6Q164 6 166 22" stroke="#a82219" stroke-width="3" fill="none"/><rect x="97" y="42" width="72" height="18" rx="9" fill="#fff" stroke="#c9d6ea" stroke-width="2"/><circle cx="192" cy="36" r="12" fill="#fff" stroke="#c9d6ea" stroke-width="2"/>',
 primavera:'<path d="M100 58Q130 38 162 54" stroke="#1f9a55" stroke-width="7" fill="none" stroke-linecap="round"/>'+petals(104,57,'#fff',1)+petals(120,49,'#f59ac0',1.1)+petals(138,46,'#fff',1.1)+petals(155,51,'#c79af0',1)};
const galo=(z=Z,wear=z.id)=>`<svg class="g" viewBox="0 0 256 228" aria-hidden="true"><g transform="translate(-78 -28)">
<rect x="118" y="238" width="140" height="16" rx="4" fill="#1f5fc4"/><rect x="132" y="224" width="112" height="16" rx="4" fill="#f4b41a"/>${[140,164,188,212,236].map(x=>`<circle cx="${x}" cy="246" r="3.500" fill="#fff"/>`).join('')}<path d="M172 190V226M200 190V226" stroke="#f4b41a" stroke-width="9"/>
${Array.from({length:z.feathers},(_,i)=>`<g class="fe" style="transform:${at(214,160,angle(i,z.feathers))}"><path transform="scale(${wide(z.feathers)} 1.020)" d="M-6 0Q-19-70-4-112Q4-122 12-110Q21-70 6 0Z" fill="#e4dcc6" stroke="#8d7f5e" stroke-width="2"/><circle cx="${4*wide(z.feathers)}" cy="-97" r="6" fill="#fff"/></g>`).join('')}
<g class="bd"><path d="M112 62Q104 34 118 40Q120 20 132 36Q142 18 148 38Q162 32 154 62Z" fill="#d9362b"/><path class="lb" d="M108 79L87 88L110 90Z" fill="#d98e10"/><path d="M106 72Q110 48 134 50Q160 54 160 88Q164 122 202 128Q240 134 236 168Q230 206 184 206Q132 206 118 160Q108 122 112 96Z" fill="#1d1b22"/><path d="M108 70L82 80L110 86Z" fill="#f4b41a"/><path d="M110 90Q98 112 110 118Q124 114 120 92Z" fill="#d9362b"/><circle cx="126" cy="72" r="7" fill="#fff"/><circle cx="125" cy="72" r="3.500" fill="#1d1b22"/>
${heart(152,150,1.7,'#d9362b')}${heart(152,149,.8,'#f4b41a')}<path d="M176 146Q210 140 222 164Q208 188 180 178Q168 162 176 146Z" fill="#1f5fc4"/><path d="M184 152Q206 150 212 164Q202 178 186 172Q178 162 184 152Z" fill="#f4b41a"/>${heart(196,163,.8,'#d9362b')}
${[[134,104],[142,118],[134,130],[146,96],[132,178],[150,188],[172,194],[196,194]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="3.600" fill="${['#fff','#f4b41a','#1f9a55'][i%3]}"/>`).join('')}${WEAR[wear]||''}</g></g></svg>`;
let FE=[];
const tail=k=>FE.forEach((f,i)=>f.setAttribute('fill',i<k?GALO[i%5]:'#e4dcc6'));

/* build one set of letters */
let spots=[];
const theme=z=>{document.documentElement.dataset.season=z.id};
function season(z){Z=z;N=z.frame;TAIL=z.feathers;theme(z);app.style.setProperty('--n',N);$('board').innerHTML=Array(N*N).fill('<i></i>').join('');spots=[...$('board').children];$('galo').innerHTML=galo();FE=[...$('galo').querySelectorAll('.fe path')]}
$('rim').innerHTML='<circle cx="200" cy="208" r="197" fill="#0a1c4d" opacity=".28"/><circle cx="200" cy="200" r="197" fill="#fff"/><circle class="rim" cx="200" cy="200" r="189" fill="none" stroke-width="10"/>'+
 Array.from({length:28},(_,i)=>`<g transform="rotate(${i*360/28} 200 200)"><path d="M200 21q9 10 0 21q-9-11 0-21z" fill="#1f4fbf"/><circle cx="220" cy="28" r="3.200" fill="#e8a200"/></g>`).join('')+
 '<circle cx="200" cy="200" r="151" fill="none" stroke="#1f4fbf" stroke-width="2.500"/>'+
 Array.from({length:8},(_,i)=>`<g transform="rotate(${i*45} 200 200)"><path d="M200 158q13 20 0 36q-13-16 0-36z" fill="${i%2?'#8fb6ef':'#1f4fbf'}"/></g>`).join('')+'<circle cx="200" cy="200" r="8" fill="#e8a200"/>';
let SLOT=[],lets=[];
const pos=i=>SLOT[S.order[i]];
/* the letters never read as a word of 5 letters or more around the plate, in either direction: that would give the hardest words away */
const tells=o=>{const c=[];o.forEach((s,i)=>c[s]=LETTERS[i]);const a=c.join(''),b=[...c].reverse().join('');return Object.keys(DICT).some(w=>w.length>4&&((a+a).includes(w)||(b+b).includes(w)))};
const shuffled=o=>{const old=o.join();let q,k=0;do{q=[...o];for(let i=q.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[q[i],q[j]]=[q[j],q[i]]}}while(q.join()===old||k++<500&&tells(q));return q};
const seat=()=>lets.forEach((l,i)=>{l.style.left=pos(i)[0]/4+'%';l.style.top=pos(i)[1]/4+'%'});
function build(){
 const R=STOP.sets[S.set],k=R.letters.length;LETTERS=R.letters;DICT=Object.fromEntries(R.words.split(' ').map(w=>[plain(w),w]));TIPS=R.hints.split(' ');
 PLURAL=Object.fromEntries((R.plurals||'').split(' ').filter(Boolean).map(p=>p.split('=').map(plain)));
 SLOT=Array.from({length:k},(_,i)=>{const a=(i/k-.25)*2*Math.PI,q=k>7?113:k>6?109:105;return[200+q*Math.cos(a),200+q*Math.sin(a)]});
 if([...S.order].sort().join()!==[...LETTERS].map((_,i)=>i).join()||tells(S.order))S.order=shuffled([...LETTERS].map((_,i)=>i));
 $('lets').innerHTML=[...LETTERS].map(c=>`<button class="let">${c}</button>`).join('');lets=[...$('lets').children];
 $('pieces').innerHTML=$('labels').innerHTML='';
 const by={};R.grid.split(' ').forEach((row,y)=>[...row].forEach((k,x)=>(by[k]??=[]).push([y,x])));
 pcs=Object.values(by).sort((a,b)=>a.length-b.length).map((abs,i)=>{
  const r=Math.min(...abs.map(v=>v[0])),c=Math.min(...abs.map(v=>v[1])),cells=abs.map(v=>[v[0]-r,v[1]-c]),e=document.createElement('div');e.className='piece';
  const xy=([y,x])=>`left:calc(var(--b)*${x});top:calc(var(--b)*${y})`;
  e.innerHTML=cells.map(v=>`<s style="${xy(v)}"></s>`).join('')+cells.map(v=>`<u style="${xy(v)}"><i></i><b style="background-position:calc(var(--b)*${-(c+v[1])}) calc(var(--b)*${-(r+v[0])})"></b></u>`).join('');
  $('pieces').append(e);const l=document.createElement('span');$('labels').append(l);
  return{i,r,c,cells,e,l,u:[...e.querySelectorAll('u')],w:Math.max(...cells.map(v=>v[1]))+1,h:Math.max(...cells.map(v=>v[0]))+1,word:null,placed:false}});
}

/* layout */
const put=(p,x,y,s)=>{p.x=x;p.y=y;p.e.style.transform=`translate(${x}px,${y}px) scale(${s})`};
/* the pieces stand in 2 or 3 rows of up to 4, as even as possible: 4 and 3, 3 and 3 and 3, 4 and 3 and 3 */
const rows=()=>Math.ceil(pcs.length/4),inRow=q=>Math.floor(pcs.length/rows())+(q<pcs.length%rows()?1:0);
const row=p=>{let q=0,i=p.i;while(i>=inRow(q))i-=inRow(q++);return[q,i]};
const LS=[21,21,21,21,21,21,21,20,19,17.5];
const home=p=>put(p,G.sx(p)-p.w*G.t/2,G.sy(p)+(3-p.h)*G.t/2,G.t/G.b);
const target=p=>[G.bx+p.c*G.b,G.by+p.r*G.b];
/* the name of the place sits between the two buttons at the top: a long one moves over, shrinks, or takes two lines */
function title(){const e=$('name'),s=e.style,W=app.clientWidth,a=$('bMap').offsetLeft+$('bMap').offsetWidth+8,b=$('bSound').offsetLeft-8,r=document.createRange();s.cssText='white-space:nowrap';r.selectNodeContents(e);
 const w=r.getBoundingClientRect().width;if(w<=2*Math.min(W/2-a,b-W/2))return;s.left=a+'px';s.right=W-b+'px';const z=Math.min(30,Math.floor(30*(b-a)/w*10)/10);if(z>=20)s.fontSize=z+'px';else s.cssText+=';white-space:normal;font-size:19px;line-height:20px;text-wrap:balance'}
function layout(){title();
 const AW=app.clientWidth,H=app.clientHeight,W=Math.min(AW,480),ox=(AW-W)/2,head=60,words=phase==='words';
 const R=rows(),k=LETTERS.length;
 /* words: the plate keeps every letter at least 46 pixels wide, the pieces share the rest */
 const least=Math.max(R>2?H*.38:0,4600/LS[k]);
 const b=Math.max(24,Math.floor(Math.min((W-36)/N,(H-head-84-R*(R>2?55:85))/N,72)));
 const t=Math.max(12,Math.floor(Math.min((W-68)/12,34,!words?((H-head-N*b-54)/R-10)/3:R<3?(H*(H<620?.31:.36)-60)/6:((H-head+4-44-76-least)/R-32)/3)));
 const rh=3*t+(words?32:10),y0=words?head-4:head+N*b+54,cw=(W-24)/4,room_=q=>Math.min((W-16)/inRow(q),cw*1.3);
 G={t,b,H,bx:Math.round((AW-N*b)/2),by:head+4,sx:p=>{const[q,i]=row(p),c=room_(q);return ox+W/2+c*(i+.5-inRow(q)/2)},sy:p=>y0+row(p)[0]*rh};
 app.style.setProperty('--b',b+'px');
 const B=$('board').style;B.left=G.bx+'px';B.top=G.by+'px';B.width=B.height=N*b+'px';
 spots.forEach((s,i)=>s.style.cssText=`left:${i%N*b}px;top:${(i/N|0)*b}px;width:${b}px;height:${b}px`);
 for(const p of pcs){const c=room_(row(p)[0]);p.l.style.cssText=`left:${G.sx(p)-c/2}px;width:${c}px;top:${G.sy(p)+3*t+2}px`;if(p.placed)put(p,...target(p),1);else if(drag?.p!==p)home(p)}
 const my=words?y0+R*rh-2:head+N*b+13;$('msg').style.top=my+'px';
 const room=H-my-44-76,z=Math.max(120,Math.min(W-24,room));G.z=z;G.px=(AW-z)/2;G.py=my+44+(room-z)/2;
 $('plate').style.cssText=`--ls:${LS[k]}%;left:${G.px}px;top:${G.py}px;width:${z}px;height:${z}px`;$('lets').style.fontSize=z*(k>8?.12:.135)+'px';
 $('galo').style.left=ox+6+'px';$('acts').style.left=ox+108+'px';$('acts').style.right=ox+10+'px';
 $('end').style.top=head+N*b+18+'px';
}
const letXY=i=>[G.px+pos(i)[0]*G.z/400,G.py+pos(i)[1]*G.z/400];

/* messages, labels, warmth */
let mt;const say=(t,cls='',ms=2600,then=()=>say('','',0))=>{clearTimeout(mt);$('msg').className=cls;$('msg').textContent=t;if(ms&&t)mt=setTimeout(then,ms)};
/* the meaning of a word stays until something else is said */
const mean=w=>{const d=DICT[w],m=MEANINGS[d];if(!m){say('','',0);return}say('','mean',0);const a=document.createElement('b'),b=document.createElement('span');a.textContent=d;b.textContent=m;$('msg').append(a,b)};
const warm=d=>{S.heat=Math.max(0,Math.min(HOT.length-1,S.heat+d));app.style.setProperty('--hot',HOT[S.heat])};
/* the first hint for a word shows its first two letters, every other one more, while more than two are hidden; S.tips holds [piece, word, letters shown] */
const HIDDEN=2,more=t=>t[1].length-t[2]>HIDDEN,tipOf=p=>S.tips.find(t=>t[0]===p.i);
const label=p=>{const tip=!p.word&&tipOf(p);p.l.className=p.word?'word':!tip?'todo':tip[1].length>6?'far':'';p.l.textContent=p.word?DICT[p.word]:tip?[...tip[1]].map((c,i)=>i<tip[2]?c:'_').join('\u2009'):p.cells.length+' letras'};
const nextTip=()=>{const used=[...pcs.map(q=>q.word).filter(Boolean),...S.tips.map(t=>plain(t[1]))];for(const p of pcs)if(!p.word&&!tipOf(p)){const w=TIPS.find(w=>w.length===p.cells.length&&!used.includes(plain(w)));if(w)return[p.i,w,0]}
 /* every missing word has a hint: go on with the one that shows the fewest letters, shorter words first */
 return S.tips.filter(more).sort((a,b)=>a[2]-b[2]||a[1].length-b[1].length||a[0]-b[0])[0]||null};
/* no hints left, or no missing word hides more than two letters: the button offers new letters */
const spent=()=>S.hints<1||!nextTip();
const help=()=>{const none=!allFound()&&spent();$('hint').classList.toggle('none',none);$('hl').textContent=none?'Recomeçar':'Dica';$('num').textContent=S.hints};

/* the moving hand */
let demo=0;const stopDemo=()=>{demo++;$('hand').style.display='none';lets.forEach(l=>l.classList.remove('tip'));document.querySelectorAll('.ghost').forEach(g=>g.remove())};
const handTo=(x,y,ms)=>{const h=$('hand'),to=`translate(${x-20}px,${y-6}px)`,from=h.style.transform||to;h.style.transform=to;return calm?wait(ms):anim(h,[{transform:from},{transform:to}],{duration:ms,easing:'ease-in-out'})};
async function demoWord(w,times=99){stopDemo();const id=demo;
 while(times--&&id===demo&&phase==='words'){
  const ids=idsOf(w);$('hand').style.transform='';$('hand').style.display='block';
  for(const i of ids){await handTo(...letXY(i),480);if(id!==demo)return;lets[i].classList.add('tip')}
  await wait(500);if(id!==demo)return;lets.forEach(l=>l.classList.remove('tip'));$('hand').style.display='none';await wait(1500)}
}
async function demoPiece(){stopDemo();const id=demo;
 while(id===demo&&phase==='pic'){
  const p=pcs.find(q=>!q.placed);if(!p)return;const g=p.e.cloneNode(true),h=$('hand');g.classList.add('ghost');g.style.opacity=.75;g.style.transition='none';$('pieces').append(g);
  const cx=p.w*G.b/2,cy=p.h*G.b/2,x=G.bx+N*G.b/2-cx,y=G.by+N*G.b/2-cy;h.style.transform='';h.style.display='block';await handTo(G.sx(p),G.sy(p)+1.5*G.t,500);if(id!==demo)return;
  await Promise.all([handTo(x+cx,y+cy,1300),anim(g,[{transform:p.e.style.transform},{transform:`translate(${x}px,${y}px) scale(1)`}],{duration:1300,easing:'ease-in-out',fill:'forwards'})]);
  if(id!==demo)return;await anim(g,[{opacity:.75},{opacity:0}],{duration:500,fill:'forwards'});if(id!==demo)return;g.remove();h.style.display='none';await wait(1600)}
}

/* effects */
function sparks(x,y,k,far=70){if(calm)return;for(let i=0;i<k;i++){const d=document.createElement('div'),z=8+Math.random()*9,a=Math.random()*6.283,r=far*(.4+Math.random()*.8);
 d.style.cssText=`width:${z}px;height:${z}px;border-radius:${i%2?'50%':'3px'};background:${['#fff','#1f4fbf','#d0342c','#ff9d2e','#1b8a4b'][i%5]}`;$('fx').append(d);
 anim(d,[{transform:`translate(${x}px,${y}px) scale(1)`,opacity:1},{transform:`translate(${x+Math.cos(a)*r}px,${y+Math.sin(a)*r+far*.35}px) scale(.3) rotate(260deg)`,opacity:0}],{duration:700+Math.random()*600,easing:'cubic-bezier(.1,.7,.4,1)'}).then(()=>d.remove())}}
function flash(cells){if(calm)return;cells.forEach(([r,c],i)=>{const d=document.createElement('div');d.style.cssText=`width:${G.b}px;height:${G.b}px;left:${G.bx+c*G.b}px;top:${G.by+r*G.b}px;background:#fff;opacity:0`;$('fx').append(d);
 anim(d,[{opacity:0,scale:.7},{opacity:.85,scale:1.06},{opacity:0,scale:1}],{duration:420,delay:i*50}).then(()=>d.remove())})}
const flyer=(txt,z)=>{const f=document.createElement('div');f.className='fly';f.textContent=txt;f.style.cssText=`width:${z}px;height:${z}px;font-size:${z*.7}px`;$('fx').append(f);return f};

/* bonus letters and the rooster's show */
let line=Promise.resolve(),showing=null;const queue=f=>line=line.then(f).catch(()=>{});
const open=i=>$(i).classList.contains('open');
const covers=()=>['home','map','ask','copy'].some(open);
const free=async()=>{while(pid!==null||drag||covers())await wait(60)};
function bonus(w,ids){
 const mine=S;      // she may be in another level before the letters land
 /* two letters colour one feather; an odd letter is lost */
 const plan=[],pairs=w.length>>1;for(let k=0;k<pairs;k++){S.tail++;plan.push([k,S.tail]);if(S.tail>=TAIL){S.tail=0;S.hints++;plan.push(['hint',S.hints])}}
 S.bonus.push(w);touch();save();say(`Boa! Mais ${pairs} pena${pairs>1?'s':''} para o galo`,'',1900,()=>mean(w));
 const from=ids.map(letXY);
 queue(async()=>{let wave=[];
  for(const [k,v] of plan){if(k==='hint'){await Promise.all(wave);wave=[];await wait(250);await free();if(S!==mine)return;await show(v);if(S===mine)tail(0);continue}
   wave.push((async()=>{if(!calm)await Promise.all([2*k,2*k+1].map(async c=>{const z=26,f=flyer(w[c],z),g=$('galo').getBoundingClientRect(),a=app.getBoundingClientRect(),[x,y]=from[c],an=(angle(v-1)-90)*Math.PI/180,s=g.width/256,X=g.left-a.left+(136+92*Math.cos(an))*s,Y=g.top-a.top+(132+92*Math.sin(an))*s;
    await anim(f,[{transform:`translate(${x-z/2}px,${y-z/2}px) scale(1.700)`},{transform:`translate(${(x+X)/2-z/2-20}px,${(y+Y)/2-z/2-30}px) scale(1.300)`,offset:.5},{transform:`translate(${X-z/2}px,${Y-z/2}px) scale(.500)`}],{duration:560,delay:c*70,easing:'ease-in-out',fill:'both'});f.remove()}));
    if(S===mine){tail(v);ping(n(v+2),0,.12)}})())}
  if(w.length%2&&!calm){const c=w.length-1,z=26,f=flyer(w[c],z),[x,y]=from[c];wave.push(anim(f,[{transform:`translate(${x-z/2}px,${y-z/2}px) scale(1.700)`,opacity:1},{transform:`translate(${x-z/2}px,${y-z/2-34}px) scale(1.100)`,opacity:0}],{duration:620,delay:c*70,fill:'both'}).then(()=>f.remove()))}
  await Promise.all(wave);if(!calm)anim($('galo'),[{transform:'none'},{transform:'translateY(-9px) rotate(-3deg)'},{transform:'none'}],{duration:330});
 });
}
const FLOWER='<svg viewBox="-12 -12 24 24" width="30" height="30"><g fill="#d9362b">'+[0,51,103,154,206,257,309].map(a=>`<path transform="rotate(${a})" d="M0 0L-4.500-9L-2-8L0-11L2-8L4.500-9Z"/>`).join('')+'</g><circle r="3.400" fill="#8f1d1a"/></svg>',
 TILE='<svg viewBox="0 0 24 24" width="24" height="24"><rect width="24" height="24" rx="3" fill="#fff"/><path d="M0 0H8A8 8 0 0 1 0 8ZM24 0V8A8 8 0 0 1 16 0ZM24 24H16A8 8 0 0 1 24 16ZM0 24V16A8 8 0 0 1 8 24ZM12 6Q15 12 12 18Q9 12 12 6ZM6 12Q12 9 18 12Q12 15 6 12Z" fill="#1f5fc4"/></svg>',
 PLUME='<svg viewBox="-14 -122 28 124" width="26" height="92"><path d="M-6 0Q-19-70-4-112Q4-122 12-110Q21-70 6 0Z" fill="#ffc93c" stroke="#c98a08" stroke-width="2"/><path d="M0 0Q-3-60 3-104" fill="none" stroke="#fff3c4" stroke-width="2.500"/></svg>';
async function show(count){
 stopDemo();const box=$('show'),a=app.getBoundingClientRect(),h=$('galo').getBoundingClientRect(),AW=a.width,AH=a.height;
 let skip=false,stop;const bits=[];const skipped=new Promise(r=>stop=r),runs=[];
 const nap=ms=>skip?0:Promise.race([wait(ms),skipped]);
 const go=(e,k,o)=>{if(calm||skip)return Promise.resolve();const x=e.animate(k,{fill:'forwards',...o});runs.push(x);return Promise.race([x.finished.catch(()=>{}),skipped])};
 const add=(html,css='')=>{const d=document.createElement('div');d.innerHTML=html;d.style.cssText=css;box.append(d);return d};
 box.replaceChildren($('dim')||Object.assign(document.createElement('div'),{id:'dim'}));box.style.display='block';$('galo').style.opacity=0;
 showing=()=>{if(skip)return;skip=true;stop();runs.forEach(x=>{try{x.cancel()}catch{}})};
 const W=Math.min(AW*.62,290),H=W*228/256,cx=(AW-W)/2,cy=AH*.5-H*.42,k=h.width/W,hx=h.left-a.left,hy=h.top-a.top;
 go($('dim'),[{opacity:0},{opacity:.9}],{duration:300});
 const rays=add(`<svg viewBox="-100 -100 200 200" width="100%" height="100%">${Array.from({length:16},(_,i)=>`<path transform="rotate(${i*22.5})" d="M0 0L-9-100H9Z" fill="${i%2?'#f4b41a':'#2f63c9'}"/>`).join('')}</svg>`,`width:${W*2.6}px;height:${W*2.6}px;left:${AW/2-W*1.3}px;top:${cy+H*.55-W*1.3}px;opacity:${calm?.25:0}`);
 const g=add(galo(),`width:${W}px;height:${H}px;z-index:2;transform-origin:0 0;transform:translate(${cx}px,${cy}px)`),fe=[...g.querySelectorAll('.fe')],bd=g.querySelector('.bd'),lb=g.querySelector('.lb');
 const paint=i=>fe[i].querySelector('path').setAttribute('fill',GALO[i%5]);if(calm)fe.forEach((_,i)=>paint(i));
 const mid=(q,up)=>`translate(${hx+(cx-hx)*q}px,${hy+(cy-hy)*q-up}px) scale(${k+(1-k)*q})`;
 if(!calm)fe.forEach((f,i)=>{f.style.transform=at(214,160,angle(TAIL-1)+6-i*1.5);paint(i)});
 [0,3,5].forEach((d,i)=>ping(n(d),i*.21,.12,.2));
 await go(g,[{transform:mid(0,0),easing:'cubic-bezier(.2,.8,.6,1)'},{transform:mid(.18,70),easing:'cubic-bezier(.4,0,.8,.3)'},{transform:mid(.33,0),easing:'cubic-bezier(.2,.8,.6,1)'},{transform:mid(.52,90),easing:'cubic-bezier(.4,0,.8,.3)'},{transform:mid(.68,0),easing:'cubic-bezier(.2,.8,.6,1)'},{transform:mid(.87,70),easing:'cubic-bezier(.4,0,.8,.3)'},{transform:mid(1,0)}],{duration:560});
 go(rays,[{opacity:0,transform:'rotate(0deg) scale(.3)'},{opacity:.5,transform:'rotate(14deg) scale(1)',offset:.12},{opacity:.5,transform:'rotate(62deg) scale(1)'}],{duration:4200});
 fe.forEach((f,i)=>{const to=at(214,160,angle(i));if(!skip)ping(n(i+3),i*.05,.11,.4);
  go(f,[{transform:f.style.transform},{transform:at(214,160,angle(i)-9),offset:.7},{transform:to}],{duration:290,delay:i*50,easing:'ease-out',fill:'both'})});
 await nap(620);
 if(!skip){crow();buzz([30,60,30,60,120])}
 const tilt=d=>`translate(186px,206px) rotate(${d}deg) translate(-186px,-206px)`;
 go(bd,[{transform:tilt(0)},{transform:tilt(-6),offset:.1},{transform:tilt(3),offset:.2},{transform:tilt(-6),offset:.3},{transform:tilt(15),offset:.48},{transform:tilt(17),offset:.82},{transform:tilt(0)}],{duration:1450,easing:'ease-in-out'});
 go(lb,[{transform:'none'},{transform:'translate(108px,84px) rotate(-26deg) translate(-108px,-84px)',offset:.08},{transform:'none',offset:.15},{transform:'translate(108px,84px) rotate(-26deg) translate(-108px,-84px)',offset:.24},{transform:'none',offset:.3},{transform:'translate(108px,84px) rotate(-32deg) translate(-108px,-84px)',offset:.42},{transform:'translate(108px,84px) rotate(-32deg) translate(-108px,-84px)',offset:.85},{transform:'none'}],{duration:1450});
 const cry=document.createElement('p'),won=document.createElement('p');cry.id='cry';won.id='won';cry.textContent='Có-có-ró-có!';won.textContent='Ganhaste uma dica';cry.style.top=Math.max(20,cy-74)+'px';won.style.top=cy+H+18+'px';box.append(cry,won);
 go(cry,[{transform:'scale(.3)',opacity:0},{transform:'scale(1.150)',opacity:1,offset:.6},{transform:'scale(1)',opacity:1}],{duration:420,fill:'both'});
 go(won,[{transform:'translateY(24px)',opacity:0},{transform:'none',opacity:1}],{duration:350,delay:260,fill:'both'});
 if(!calm&&!skip)for(let i=0;i<34;i++){const d=bits[i]=add(i%3?FLOWER:TILE,`left:${AW/2-14}px;top:${cy+H*.45}px;opacity:0`),q=-Math.PI*(.04+.92*Math.random()),v=AW*(.28+Math.random()*.42),dx=Math.cos(q)*v*1.15,dy=Math.sin(q)*v,z=.7+Math.random()*.8,sp=(Math.random()-.5)*720;
  go(d,[{transform:'scale(.2)',opacity:1,easing:'cubic-bezier(.1,.7,.5,1)'},{transform:`translate(${dx*.75}px,${dy}px) scale(${z}) rotate(${sp*.5}deg)`,opacity:1,offset:.42,easing:'cubic-bezier(.5,0,.9,.6)'},{transform:`translate(${dx*1.15}px,${AH*.62}px) scale(${z}) rotate(${sp}deg)`,opacity:1}],{duration:1500+Math.random()*600,delay:Math.random()*260})}
 await (calm?nap(2200):nap(1000));
 const b=($('num').offsetWidth?$('num'):$('hint')).getBoundingClientRect(),q=add(PLUME,`left:0;top:0;opacity:0;z-index:4`),tx=b.left-a.left+b.width/2-13,ty=b.top-a.top-46,sx=cx+W*.8,sy=cy+H*.12;
 [10,8,7,5].forEach((d,i)=>{if(!skip)ping(n(d),i*.16,.07,.4)});
 await go(q,[{transform:`translate(${sx}px,${sy}px) rotate(30deg) scale(.6)`,opacity:0},{transform:`translate(${sx+18}px,${sy-26}px) rotate(48deg) scale(1.100)`,opacity:1,offset:.2},{transform:`translate(${(sx+tx)/2+34}px,${sy+(ty-sy)*.4}px) rotate(-34deg) scale(1)`,opacity:1,offset:.5},{transform:`translate(${(sx+tx)/2-14}px,${sy+(ty-sy)*.72}px) rotate(26deg) scale(.8)`,opacity:1,offset:.76},{transform:`translate(${tx}px,${ty}px) rotate(180deg) scale(.25)`,opacity:.9}],{duration:720,easing:'ease-in-out'});
 help();$('num').textContent=Math.min(count,S.hints);ping(n(9),0,.16,.6);ping(n(11),.08,.14,.8);
 anim($('hint'),[{scale:1},{scale:1.22},{scale:.95},{scale:1}],{duration:450});
 [cry,won,rays,$('dim'),...bits].forEach(e=>go(e,[{opacity:getComputedStyle(e).opacity},{opacity:0}],{duration:260}));
 await go(g,[{transform:mid(1,0),easing:'cubic-bezier(.2,.8,.6,1)'},{transform:mid(.55,80),easing:'cubic-bezier(.4,0,.8,.3)'},{transform:mid(0,0)}],{duration:380});
 runs.forEach(x=>{try{x.cancel()}catch{}});box.style.display='none';[...box.children].forEach(c=>c.id!=='dim'&&c.remove());$('galo').style.opacity='';showing=null;help();idle=Date.now();
}
$('show').addEventListener('pointerdown',e=>{e.stopPropagation();showing?.()});

/* phase 1: words */
let sel=[],tap=false,pid=null,moved=false,last=null,busy=0,idle=Date.now();
const word=()=>sel.map(i=>LETTERS[i]).join(''),allFound=()=>S.found.length===pcs.length;
function draw(end){lets.forEach((l,i)=>l.classList.toggle('on',sel.includes(i)));
 const pts=sel.map(i=>pos(i).join());if(end&&sel.length)pts.push(end.join());$('line').setAttribute('points',pts.length>1?pts.join(' '):'');
 $('ok').classList.toggle('show',tap&&sel.length>1);if(sel.length)say(word(),'cur',0)}
const local=e=>{const r=$('plate').getBoundingClientRect();return[(e.clientX-r.left)*400/r.width,(e.clientY-r.top)*400/r.height]};
const hit=([x,y],R)=>lets.findIndex((_,i)=>Math.hypot(pos(i)[0]-x,pos(i)[1]-y)<R);
$('plate').addEventListener('pointerdown',e=>{
 if(phase!=='words'||pid!==null||allFound()||Date.now()<still_||e.target.closest('#ok'))return;const q=local(e),i=hit(q,52);if(i<0)return;
 e.preventDefault();stopDemo();pid=e.pointerId;$('plate').setPointerCapture(pid);moved=false;last=q;
 if(!tap)sel=[i];else if(sel.at(-1)===i)sel.pop();else if(!sel.includes(i))sel.push(i);
 last.start=i;ping(n(sel.length+1),0,.07,.18);draw()});
/* With 8 letters or more, a straight swipe to a letter passes close to the one in between. So a letter counts when the finger
   comes close to its middle, or when it turns or stops beside it, and not when it only passes by */
let near=null;const reach=()=>LETTERS.length>7?.9*Math.hypot(SLOT[0][0]-200,SLOT[0][1]-200)*(1-Math.cos(2*Math.PI/LETTERS.length)):40;
function choose(i,start){if(i===sel.at(-1))return;if(!moved&&i!==start){moved=true;if(!tap||sel.length<=2)sel=[start];tap=false}if(!moved)return;
 if(i===sel.at(-2)){sel.pop();ping(n(sel.length+1),0,.05,.15)}else if(!sel.includes(i)){sel.push(i);ping(n(sel.length+1),0,.07,.18);buzz(8)}}
$('plate').addEventListener('pointermove',e=>{
 if(e.pointerId!==pid)return;const q=local(e),start=last.start,k=Math.ceil(Math.hypot(q[0]-last[0],q[1]-last[1])/12)||1,R=reach();
 for(let s=1;s<=k;s++){const p=[last[0]+(q[0]-last[0])*s/k,last[1]+(q[1]-last[1])*s/k],i=hit(p,R);
  if(i>=0){near=null;choose(i,start);continue}
  if(R>=40)continue;
  const j=hit(p,42),d=j<0?0:Math.hypot(pos(j)[0]-p[0],pos(j)[1]-p[1]);
  if(near&&j!==near.i){const[a,b,c,f]=[near.m[0]-near.a[0],near.m[1]-near.a[1],p[0]-near.m[0],p[1]-near.m[1]],u=Math.hypot(a,b),v=Math.hypot(c,f);if(u>5&&v>5&&(a*c+b*f)/(u*v)<.6)choose(near.i,start);near=null}
  if(j>=0&&!sel.includes(j)){if(!near)near={i:j,a:p,m:p,d};else if(d<near.d){near.m=p;near.d=d}}}
 last=q;last.start=start;draw(moved||!tap?q:null)});
const up=e=>{if(e.pointerId!==pid)return;pid=null;if(near&&moved&&e.type==='pointerup')choose(near.i,last.start);near=null;if(e.type==='pointercancel'){clear();say('','',0);return}if(moved)submit();else{tap=sel.length>0;draw();if(!tap)say('','',0)}};
$('plate').addEventListener('pointerup',up);$('plate').addEventListener('pointercancel',up);
$('ok').onclick=()=>submit();
$('lets').addEventListener('click',e=>{const l=e.target.closest('.let');if(l&&e.detail===0&&phase==='words')key(l.textContent)});
const covered=()=>showing||covers();
function key(c){stopDemo();const i=[...LETTERS].findIndex((l,k)=>l===c&&!sel.includes(k));if(i<0)return;tap=true;sel.push(i);ping(n(sel.length+1),0,.07,.18);draw()}
addEventListener('keydown',e=>{if(e.key==='Escape'){$('ask').classList.remove('open');$('copy').classList.remove('open');if(open('map')&&!$('map').classList.contains('all'))$('back').click()}
 if(phase!=='words'||covered()||allFound()||e.metaKey||e.ctrlKey||e.altKey)return;
 if(e.key==='Enter'&&sel.length&&!e.target.closest('button')){submit()}else if(e.key==='Backspace'){sel.pop();draw();if(!sel.length){tap=false;say('','',0)}}else if(e.key.length===1)key(plain(e.key))});
const clear=()=>{sel=[];tap=false;draw()};
function submit(){
 let w=word(),ids=[...sel];clear();idle=Date.now();if(PLURAL[w]){w=PLURAL[w];ids=idsOf(w)}
 if(w.length<3){say('','',0);return}
 if(!DICT[w]){warm(-1);save();ping(196,0,.09,.25);say(w,'cur',700);anim($('msg'),[{transform:'none'},{transform:'translateX(-9px)'},{transform:'translateX(9px)'},{transform:'translateX(-5px)'},{transform:'none'}],{duration:320});return}
 const had=pcs.find(p=>p.word===w);if(had||S.bonus.includes(w)){say('Já encontraste essa','',1400,()=>mean(w));ping(n(4),0,.08);if(had)anim(had.e,[{scale:1},{scale:1.12},{scale:1}],{duration:350});return}
 warm(1);W.seenW=true;const fit=pcs.filter(p=>!p.word&&p.cells.length===w.length),tipped=q=>tipOf(q);
 const p=fit.find(q=>tipped(q)&&plain(tipOf(q)[1])===w)||fit.find(q=>!tipped(q))||fit[0];
 if(!p){ping(n(S.heat+3));ping(n(S.heat+5),.09);bonus(w,ids);return}
 S.tips=S.tips.filter(t=>t[0]!==p.i);p.word=w;S.found.push([p.i,w]);touch();save();help();const base=S.heat,t0=Date.now();busy++;
 say(allFound()?'Encontraste todas as palavras!':['Boa!','Muito bem!','Que bonito!','Excelente!','Maravilha!'][S.found.length%5],'',allFound()?1600:1200,()=>mean(w));
 const a=app.getBoundingClientRect(),round=pcs;
 Promise.all(p.u.map(async(u,k)=>{const land=()=>{u.classList.add('got');u.firstChild.textContent=w[k];ping(n(base+k),0,.13)};
  if(calm){land();return}
  const [x,y]=letXY(ids[k]),r=u.getBoundingClientRect(),z=r.width,f=flyer(w[k],z);
  const X=r.left-a.left,Y=r.top-a.top;
  await anim(f,[{transform:`translate(${x-z/2}px,${y-z/2}px) scale(1.900)`},{transform:`translate(${(x+X)/2-z/2}px,${Math.min(y,Y)+(Math.abs(y-Y))*.3}px) scale(1.700)`,offset:.45},{transform:`translate(${X}px,${Y}px) scale(1)`}],{duration:460,delay:k*75,easing:'ease-in-out',fill:'both'});
  f.remove();land()})).then(()=>{busy--;if(round!==pcs)return;label(p);sparks(G.sx(p),G.sy(p)+1.5*G.t,6+S.heat*2,46+S.heat*5);buzz(15);if(allFound()&&!busy)queue(async()=>{
   await wait(Math.max(0,1600-(Date.now()-t0)));await free();if(round!==pcs)return;mean(w);await linger(3000);await free();if(round===pcs)await toPicture()})});
}
/* the last meaning can be read in peace; a tap moves on */
let goOn=null;const linger=ms=>new Promise(r=>{const end=()=>{goOn=null;r()};goOn=end;setTimeout(()=>{if(goOn===end)end()},ms)});
/* touching a filled piece shows its meaning again */
function peek(e){if(pid!==null||covered()||e.target.closest('button,#plate'))return;const a=app.getBoundingClientRect(),x=e.clientX-a.left,y=e.clientY-a.top;
 const p=pcs.find(q=>q.word&&Math.abs(x-G.sx(q))<1.5*G.t+6&&y>G.sy(q)-4&&y<G.sy(q)+3*G.t+28);if(!p)return;stopDemo();clear();mean(p.word);ping(n(5),0,.1);idle=Date.now();anim(p.e,[{scale:1},{scale:1.08},{scale:1}],{duration:260})}
$('mix').onclick=()=>{wake();if(pid!==null||phase!=='words'||Date.now()<quiet)return;stopDemo();if(sel.length){clear();say('','',0)}idle=Date.now();
 S.order=shuffled(S.order);
 save();seat();for(let i=0;i<S.order.length;i++)ping(n(2+(i*3)%7),i*.05,.07,.15)};

/* phase 2: jigsaw */
async function toPicture(){
 if(phase!=='words'||S.found.length<pcs.length)return;stopDemo();phase='pic';app.dataset.phase=phase;S.heat=0;warm(0);save();say('','',0);layout();const round=pcs;await wait(800);
 await Promise.all(round.map(async(p,k)=>{await wait(k*110);await Promise.all(p.u.map(u=>anim(u,[{transform:'none'},{transform:'scaleX(0)'}],{duration:150})));p.e.classList.add('img');ping(n(k+2),0,.1);await Promise.all(p.u.map(u=>anim(u,[{transform:'scaleX(0)'},{transform:'none'}],{duration:170})))}));
 idle=Date.now();first()}
const first=()=>{if(phase==='pic'&&!covers()&&!drag&&!S.placed.length){say('Arrasta as peças para a imagem','',0);if(!W.seenP)demoPiece()}};
app.addEventListener('pointerdown',e=>{
 wake();if(goOn&&!e.target.closest('button')){goOn();return}if(phase==='words'){peek(e);return}if(phase!=='pic'||drag||covered()||e.target.closest('button'))return;const a=app.getBoundingClientRect(),x=e.clientX-a.left,y=e.clientY-a.top;
 let best=null,d=22;for(const p of pcs){if(p.placed||!p.e.classList.contains('img'))continue;const q=Math.hypot(Math.max(0,Math.abs(x-G.sx(p))-1.5*G.t),Math.max(0,Math.abs(y-G.sy(p)-1.5*G.t)-1.5*G.t));if(q<d){d=q;best=p}}
 if(!best)return;e.preventDefault();stopDemo();say('','',0);W.seenP=true;drag={p:best,id:e.pointerId,lift:e.pointerType!=='mouse'};app.setPointerCapture(e.pointerId);best.e.classList.remove('snap');best.e.classList.add('fast');ping(n(3),0,.06,.15);buzz(8);move(x,y)});
function move(x,y){const p=drag.p,w=p.w*G.b,h=p.h*G.b;put(p,Math.max(-w*.3,Math.min(app.clientWidth-w*.7,x-w/2)),y-(drag.lift?h+26:h/2),1)}
app.addEventListener('pointermove',e=>{if(drag?.id!==e.pointerId)return;const a=app.getBoundingClientRect();move(e.clientX-a.left,e.clientY-a.top)});
const drop=e=>{if(drag?.id!==e.pointerId)return;const p=drag.p,[tx,ty]=target(p),ok=e.type==='pointerup'&&Math.hypot(p.x-tx,p.y-ty)<G.b*.85;idle=Date.now();drag=null;p.e.classList.remove('fast');
 if(ok){place(p);return}
 const tried=e.type==='pointerup'&&p.y+p.h*G.b/2<G.by+N*G.b;home(p);ping(196,0,.07,.2);if(tried){warm(-1);save()}};
app.addEventListener('pointerup',e=>{wake();drop(e)});app.addEventListener('pointercancel',drop);
/* the colours spread from the middle of the piece, in about half a second */
const reveal=p=>{const my=(p.h-1)/2,mx=(p.w-1)/2;p.u.forEach((u,k)=>u.lastChild.style.transitionDelay=`0s,${Math.round(90+110*Math.hypot(p.cells[k][0]-my,p.cells[k][1]-mx))}ms`)};
function place(p){
 const on=()=>new Set(pcs.filter(q=>q.placed).flatMap(q=>q.cells.map(([y,x])=>(q.r+y)*N+q.c+x)));
 const before=on();p.placed=true;const now=on();S.placed.push(p.i);touch();warm(1);if(S.placed.length===pcs.length){S.done=true;unlock()}save();reveal(p);p.e.classList.add('placed','snap');put(p,...target(p),1);
 ping(130,0,.2,.12);ping(n(S.heat+2),.05,.15);ping(n(S.heat+4),.12,.12);buzz(20);
 const [x,y]=target(p);sparks(x+p.w*G.b/2,y+p.h*G.b/2,8+S.heat,80);
 let k=0;for(let i=0;i<N;i++)for(const line of [Array.from({length:N},(_,j)=>[i,j]),Array.from({length:N},(_,j)=>[j,i])]){const f=s=>line.every(([r,c])=>s.has(r*N+c));if(f(now)&&!f(before)){flash(line);if(!k++)[0,2,4].forEach((d,j)=>ping(n(5+d),.2+j*.07,.12,.7))}}
 if(S.placed.length===pcs.length)setTimeout(finish,750);
}
function finish(){phase='end';app.dataset.phase=phase;
 const all=[];for(let d=0;d<2*N-1;d++)for(let r=0;r<N;r++)if(d-r>=0&&d-r<N)all.push([r,d-r]);flash(all);
 [0,2,3,5,7,8,10].forEach((d,i)=>ping(n(d),i*.11,.15,1.1));[5,7,8,10].forEach(d=>ping(n(d),.95,.1,1.8));
 for(let i=0;i<4;i++)setTimeout(()=>sparks(G.bx+N*G.b*(.15+Math.random()*.7),G.by+N*G.b*(.2+Math.random()*.5),16,150),i*260)}

/* hints and starting again */
$('hint').onclick=()=>{if(Date.now()<quiet)return;quiet=Date.now()+350;wake();idle=Date.now();$('hint').classList.remove('nudge');if(phase!=='words'||pid!==null||allFound())return;stopDemo();
 if(spent()){$('ask').classList.add('open');$('no').focus({preventScroll:true});return}
 const tip=nextTip(),from=tip[2];clear();say('','',0);if(!from)S.tips.push(tip);tip[2]=from?from+1:2;S.hints--;
 save();help();label(pcs[tip[0]]);ping(n(6),0,.1);
 idsOf(tip[1]).slice(from,tip[2]).forEach((q,i)=>setTimeout(()=>{const l=lets[q];if(!l)return;l.classList.add('tip');ping(n(4+i),0,.08);setTimeout(()=>l.classList.remove('tip'),1500)},i*400))};
$('no').onclick=()=>{if($('ask').classList.contains('open')){quiet=Date.now()+400;$('ask').classList.remove('open')}};
$('yes').onclick=()=>{if(!$('ask').classList.contains('open'))return;quiet=Date.now()+400;$('ask').classList.remove('open');fresh()};
function fresh(){wake();W.stops[STOP.id]=NEW(1-S.set,S.done);enter(nowAt())}
setInterval(()=>{if(phase==='words'&&!covered()&&Date.now()-idle>35000&&pid===null&&!allFound()&&!spent()){$('hint').classList.remove('nudge');void $('hint').offsetWidth;$('hint').classList.add('nudge');idle=Date.now()}},4000);

/* the map of a season: Portugal, then a district with its levels, then one picture */
const BLANK='<svg viewBox="0 0 96 96" aria-hidden="true"><rect width="96" height="96" fill="#eef4ff"/>'+[0,1,2,3].flatMap(y=>[0,1,2,3].map(x=>`<g transform="translate(${x*24} ${y*24})"><path d="M0 0H8A8 8 0 0 1 0 8ZM24 0V8A8 8 0 0 1 16 0ZM24 24H16A8 8 0 0 1 24 16ZM0 24V16A8 8 0 0 1 8 24ZM12 6Q15 12 12 18Q9 12 12 6ZM6 12Q12 9 18 12Q12 15 6 12Z" fill="#9dbdf2"/><path d="M0 0H24V24H0Z" fill="none" stroke="#c9dbf8"/></g>`)).join('')+'</svg>';
const place_=i=>W.stops[STOPS[i].id],done=i=>!!place_(i)?.done,nowAt=()=>STOPS.indexOf(STOP);
/* half done: at least one word found, and the picture not finished */
function whole(q){return!!q.placed?.length&&q.placed.length===q.found.length}
function playing(q){return!!q&&!whole(q)&&(q.found?.length>0||q.bonus?.length>0)}
const touch=()=>{S.at=W.turns=(W.turns|0)+1};
/* seasons: online when they have levels, open when every level of the one before is finished. Once open, always open */
const isOpen=z=>z===SEASONS[0]||W.opened.includes(z.id),ahead=z=>list(z).find(i=>!done(i))??-1;
function unlock(){for(let k=1;k<SEASONS.length;k++)if(list(SEASONS[k]).length&&!isOpen(SEASONS[k])&&isOpen(SEASONS[k-1])&&list(SEASONS[k-1]).every(done))W.opened.push(SEASONS[k].id)}
/* a new level to somebody who had finished the level it replaces, or had already passed the place of an extra one */
function mark(i){const s=STOPS[i];if(done(i))return false;if(s.replaces)return!!W.stops[s.replaces]?.done;if(!s.extra)return false;
 const a=list(of(s.season));return a.slice(a.indexOf(i)+1).some(done)||a.every(j=>done(j)||STOPS[j].extra)}
const marks=z=>list(z).filter(mark),open_=i=>{const z=of(STOPS[i].season);return isOpen(z)&&(done(i)||i===ahead(z)||mark(i)||playing(place_(i)))};
/* where Continuar leads: the puzzle she played last if it is half done, the next level of the newest season, a new level in an earlier season, any other half-done puzzle (the latest first) */
const latest=()=>STOPS.map((_,i)=>i).filter(i=>place_(i)?.at).sort((a,b)=>place_(b).at-place_(a).at);
function lead(z){const pool=z?[z]:SEASONS.filter(isOpen).reverse(),inside=i=>pool.includes(of(STOPS[i].season)),l=latest();
 if(l.length&&playing(place_(l[0]))&&inside(l[0]))return l[0];
 for(const q of pool){const i=ahead(q);if(i>=0)return i}
 return l.find(i=>playing(place_(i))&&inside(i))??pool.flatMap(list).find(i=>playing(place_(i)))??-1}
/* a quick double tap counts once, also when the first tap brings another button under the finger */
let quiet=0,still_=0;const once=f=>function(e){const t=Date.now();if(t<quiet)return;quiet=still_=t+400;return f.call(this,e)};
const play=i=>{view();if(i!==nowAt()||phase==='end')enter(i);else{theme(Z);greet(500);first()}idle=Date.now()};
const PAINT=['#1f5fc4','#1f9a55','#d9562b','#8a4fb5'],dist=id=>DISTRICTS.find(d=>d.id===id),goal=()=>STOPS[lead(M)]?.district,
 here=id=>list(M).filter(i=>STOPS[i].district===id),size=id=>here(id).length,pics=id=>here(id).filter(done).length;
const tint=(c,q)=>`rgb(${[1,3,5].map(i=>Math.round(255+(parseInt(c.slice(i,i+2),16)-255)*q)).join()})`;
const view=v=>{$('home').classList.remove('open');$('map').className=v?'open '+v:'';if(!v)$('map').style.animation='';if(v)$('map').scrollTop=0};
const tell=t=>{$('tell').textContent=t};
/* the shapes as points, to find the district nearest to a finger */
const SHAPE=Object.fromEntries(Object.entries(MAP.districts).map(([k,v])=>[k,v.d.split('M').slice(1).map(r=>r.replace('Z','').split('L').map(p=>p.split(' ').map(Number)))]));
for(const k of ['acores','madeira']){const p=SHAPE[k].flat(),x=p.map(q=>q[0]),y=p.map(q=>q[1]),[a,b,c,d]=[Math.min(...x)-14,Math.min(...y)-14,Math.max(...x)+14,Math.max(...y)+14];SHAPE[k]=[[[a,b],[c,b],[c,d],[a,d]]]}
function nearest(x,y){let best=null,far=70;for(const[k,rs]of Object.entries(SHAPE)){let inside=false,d=1e9;
  for(const r of rs)for(let i=0,j=r.length-1;i<r.length;j=i++){const[a,b]=r[j],[c,e]=r[i];if(b>y!==e>y&&x<(c-a)*(y-b)/(e-b)+a)inside=!inside;
   const u=Math.max(0,Math.min(1,((x-a)*(c-a)+(y-b)*(e-b))/((c-a)**2+(e-b)**2||1)));d=Math.min(d,Math.hypot(x-a-u*(c-a),y-b-u*(e-b)))}
  if(inside)return k;if(d<far){far=d;best=k}}return best}
const BOAT='<g transform="translate(118 520)"><path d="M-62 18Q0 44 62 18L74-6Q60 4 44 6H-44Q-60 4-74-6Z" fill="#12357f"/><path d="M-60 14Q0 38 60 14" fill="none" stroke="#ffc22e" stroke-width="5"/><path d="M-2 4V-78" stroke="#7a4a1e" stroke-width="5"/><path d="M4-76Q50-46 44-8H4Z" fill="#fff" stroke="#12357f" stroke-width="3"/><path d="M-8-66Q-38-40-36-8H-8Z" fill="#fff" stroke="#12357f" stroke-width="3"/><path d="M22-44v22M11-33h22" stroke="#d0342c" stroke-width="6"/></g>',
 ROSE='<g transform="translate(118 720)"><circle r="46" fill="#fff" fill-opacity=".55" stroke="#12357f" stroke-width="3"/><path d="M0-40L9-9L40 0L9 9L0 40L-9 9L-40 0L-9-9Z" fill="#12357f"/><path d="M0-40L9-9L0 0L-9-9Z" fill="#d0342c"/><text y="-54" text-anchor="middle" class="n">N</text></g>',
 WAVES=[[60,320],[200,390],[40,620],[190,800],[300,1010],[90,1010],[250,20],[60,-60],[240,-150],[80,-260],[200,1120],[60,1210],[330,1260]].map(([x,y])=>`<path d="M${x-26} ${y}q13-12 26 0t26 0" class="wave"/>`).join('');
/* the sign of a new level: a small tile with an exclamation mark */
const SIGN='<g stroke-linejoin="round"><rect x="-19" y="-19" width="38" height="38" rx="6" fill="#fff" stroke="#12357f" stroke-width="4"/><path d="M-17-17h9a9 9 0 0 1-9 9zM17-17v9a9 9 0 0 1-9-9zM17 17h-9a9 9 0 0 1 9-9zM-17 17v-9a9 9 0 0 1 9 9z" fill="#9dbdf2"/><path d="M-3.600-12h7.200l-1.400 14h-4.400z" fill="#d0342c"/><circle cy="8" r="3.600" fill="#d0342c"/></g>',signed=c=>`<svg class="sign ${c}" viewBox="-22 -22 44 44" aria-hidden="true">${SIGN}</svg>`;
/* a district by its state: full, part (some pictures), now (the next level is there) or shut */
const PEN=document.createElement('canvas').getContext('2d');
const state=(id,now=goal())=>id===now?'now':pics(id)>=size(id)?'full':pics(id)?'part':'shut';
/* a district opens when it glows, has a finished picture, or has a level that can be played */
const can=(id,now=goal())=>state(id,now)!=='shut'||here(id).some(open_);
function drawMap(now=over?null:goal()){
 const box=$('sea').getBoundingClientRect(),u=1/Math.max(.05,Math.min(box.width/MAP.w,box.height/MAP.h)),t=(k,v,x,y,size,cls)=>{const ws=dist(k).name.split(/ (?!do)/),l=size*u;return`<text x="${x}" y="${y-(ws.length-1)*l*.5}" class="${cls}" style="font-size:${l}px">${ws.map((w,i)=>`<tspan x="${x}" dy="${i?l:l*.33}">${w}</tspan>`).join('')}</text>`};
 let land='',flag='';const names=[],news=new Set(marks(M).map(i=>STOPS[i].district));for(const[k,v]of Object.entries(MAP.districts)){const s=state(k,now),n=pics(k),SIX=size(k);
  land+=`<path d="${v.d}" class="land ${s}" data-d="${k}" ${can(k,now)?`role="button" tabindex="0" aria-label="${dist(k).name}, ${n} de ${SIX}"`:''} style="--c:${tint(PAINT[v.c],s==='part'?.45+.45*n/SIX:1)}"/>`;
  const far=k==='acores'?90:k==='madeira'?72:0;if(s==='full'||s==='part'||s==='shut'&&far){const ws=dist(k).name.split(/ (?!do)/),y=v.y+(s==='shut'?far:0),w=Math.max(...ws.map(q=>q.length))*7.2*u;names.push({k,x:v.x,y,w,h:ws.length*14*u,box:[v.x-w/2,y-ws.length*7*u,v.x+w/2,y+ws.length*7*u],html:t(k,v,v.x,y,12.5,s==='shut'?'far':'name')})}}
 /* the flag of the district she is in: above or below, wherever it covers fewer names; a name it would still cover is left out */
 const v=MAP.districts[now];let fb=null;if(v){const SIX=size(now),l=17*u,w=Math.max(SIX*l*.62+l*1.1,dist(now).name.length*l*.56+l*1.3,l*5.2),h=l*2.35,x=Math.max(w/2-20,Math.min(MAP.w-w/2+10,v.x)),n=pics(now);
  const hit=(b,y)=>b[0]<x+w/2&&b[2]>x-w/2&&b[1]<y+h&&b[3]>y,[up,down]=[v.y-h-l,v.y+l].map(y=>({y,c:names.filter(q=>hit(q.box,y)).length})),at=down.c<up.c||up.y<-10?down:up,low=at===down;
  fb=[x-w/2,at.y,x+w/2,at.y+h];for(let i=names.length-1;i>=0;i--)if(hit(names[i].box,at.y))names[i].gone=true;
  flag=`<g class="flag" transform="translate(${x} ${at.y})"><path d="${low?`M${-l*.45} ${l*.1}L0 ${-l*.6}L${l*.45} ${l*.1}Z`:`M${-l*.45} ${h-l*.1}L0 ${h+l*.6}L${l*.45} ${h-l*.1}Z`}" transform="translate(${v.x-x} 0)"/><rect x="${-w/2}" width="${w}" height="${h}" rx="${l*.6}"/><text y="${l*1.12}" style="font-size:${l}px">${dist(now).name}</text>${Array.from({length:SIX},(_,i)=>`<circle cx="${(i-(SIX-1)/2)*l*.62}" cy="${h-l*.55}" r="${l*.2}" class="${i<n?'got':''}"/>`).join('')}</g>`}
 /* the sign stands beside the name, where it covers least and rather inside its own district */
 let signs='';const a=13*u,taken=[];for(const q of names)if(news.has(q.k)&&q.k!==now){const area=new Path2D(MAP.districts[q.k].d);
  const cover=(b,c,w=1)=>Math.max(0,Math.min(b[2],c[2])-Math.max(b[0],c[0]))*Math.max(0,Math.min(b[3],c[3])-Math.max(b[1],c[1]))*w;
  const best=[[0,-q.h/2-a],[-q.w/2-a,0],[q.w/2+a,0],[0,q.h/2+a]].map(([dx,dy],i)=>{const x=Math.max(a,Math.min(MAP.w-a,q.x+dx)),y=q.y+dy,b=[x-a,y-a,x+a,y+a];
   return{x,y,b,c:names.reduce((s,m)=>s+(m.gone?0:cover(b,m.box)),0)+taken.reduce((s,m)=>s+cover(b,m,2),0)+(fb?cover(b,fb,3):0)+(PEN.isPointInPath(area,x,y)?0:.1)+i*.001}}).sort((m,o)=>m.c-o.c)[0];
  taken.push(best.b);signs+=`<g class="new" transform="translate(${best.x} ${best.y}) scale(${a/21})">${SIGN}</g>`}
 $('pt').innerHTML=`<path d="${MAP.spain}" class="spain"/>${WAVES}${BOAT}${ROSE}${land}${names.map(q=>q.gone?'':q.html).join('')}${signs}${flag}`}
const waiting_=()=>{const k=marks(M).length;return k?`Tens ${k} ${k>1?'imagens novas':'imagem nova'} para descobrir`:''};
/* from: the district she has just finished a level in. over: that was the last level of the season */
let over=false;
function openMap(z=M,from=null){stopDemo();M=z;theme(M);const i=lead(M),d=dist(goal());over=!!from&&ahead(M)<0;view('all');$('mh').textContent=M.name;$('back').textContent='Início';drawMap(from||undefined);
 $('cont').classList.toggle('off',i<0&&!over);$('cont').textContent=label_();tell(waiting_()||(i>=0&&!over?`Estás ${d.at}`:'Percorreste Portugal inteiro!'));if(from)arrive(from,over?null:d)}
const label_=()=>!Object.values(W.stops).some(q=>q.done||q.found?.length||q.bonus?.length)?'Começar':'Continuar';
/* a district is finished: it fills with colour, then the next one starts to glow. The line says so, names the next stop, and ends with the new pictures that wait */
async function arrive(from,next){const all=pics(from)>=size(from),v=MAP.districts[from],me=arrive.id=(arrive.id||0)+1,still=()=>me===arrive.id&&$('map').classList.contains('all'),stop=next?`Próxima paragem: ${next.name}`:'Percorreste Portugal inteiro!';
 tell(all?dist(from).done:stop);await wait(calm?200:650);if(!still())return;
 drawMap(null);const p=$('pt').querySelector(`[data-d="${from}"]`);[0,2,4,7,9].forEach((d,i)=>ping(n(d+2),i*.1,.13,.9));buzz(20);
 if(p){anim(p,[{fillOpacity:.15},{fillOpacity:1}],{duration:700});const r=$('pt').getScreenCTM(),a=app.getBoundingClientRect(),q=new DOMPoint(v.x,v.y).matrixTransform(r);for(let i=0;i<(all?3:1);i++)setTimeout(()=>still()&&sparks(q.x-a.left,q.y-a.top,14,90),i*240)}
 if(next){await wait(calm?200:1100);if(!still())return;drawMap();ping(n(9),0,.12,.6)}
 if(all){await wait(next?1500:1900);if(!still())return;tell(stop)}
 if(next&&waiting_()){await wait(2600);if(still())tell(waiting_())}}
let shown=null,look=0;
function openDistrict(id,z=M){shown=id;M=z;theme(M);$('mh').textContent=dist(id).name;$('back').textContent='Voltar';const a=here(id),to=lead(M);$('grid').className='n'+Math.min(9,Math.max(6,a.length));
 $('grid').innerHTML=a.map(i=>{const s=STOPS[i],go=i===to||playing(place_(i)),b=go?'<b>Continuar</b>':'';
  return done(i)?`<button class="card${go?' now':''}" data-i="${i}"><span><img src="${s.picture}" alt="">${b}</span>${s.name}</button>`:open_(i)?`<button class="card${go?' now':''}" data-go="${i}"><span>${BLANK}${b}${mark(i)?signed(go?'small':''):''}</span>${s.name}</button>`:`<div class="card shut"><span>${BLANK}</span>Ainda por descobrir</div>`}).join('');view('dist')}
const pick=id=>{if(!id)return;if(!can(id,over?null:goal())){ping(196,0,.06,.2);tell(`${dist(id).name}: ainda por descobrir`);return}ping(n(5),0,.1);openDistrict(id)};
$('sea').onclick=e=>{const p=new DOMPoint(e.clientX,e.clientY).matrixTransform($('pt').getScreenCTM().inverse());pick(nearest(p.x,p.y))};
$('sea').onkeydown=e=>{const d=e.target.dataset?.d;if(d&&(e.key==='Enter'||e.key===' ')){e.preventDefault();pick(d)}};
$('grid').onclick=once(e=>{const c=e.target.closest('button');if(!c)return;ping(n(5),0,.1);
 if(c.dataset.go){play(+c.dataset.go);return}
 look=+c.dataset.i;const s=STOPS[look],q=place_(look);$('bp').src=s.picture;$('bp').alt=$('bt').textContent=s.title;$('bf').textContent=s.fact;$('bf').style.minHeight='';wordsOf(s,q);$('again').textContent=playing(q)?'Continuar':'Jogar outra vez';view('one')});
/* the words of a finished picture: a tap shows the meaning in place of the fact, a second tap brings the fact back */
function wordsOf(s,q){const box=$('bw'),D=Object.fromEntries(s.sets.flatMap(r=>r.words.split(' ')).map(w=>[plain(w),w])),ws=[...new Set([...(q?.found||[]).map(f=>f[1]),...(q?.bonus||[])])].filter(w=>D[w]&&MEANINGS[D[w]]);box.replaceChildren();$('bh').classList.toggle('off',!ws.length);
 for(const w of ws){const b=document.createElement('button');b.textContent=D[w];b.setAttribute('aria-pressed','false');b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true',p=$('bf');p.style.minHeight=Math.max(p.offsetHeight,parseFloat(p.style.minHeight)||0)+'px';for(const c of box.children)c.setAttribute('aria-pressed',c===b&&on);
  if(on){const t=document.createElement('b');t.textContent=D[w];p.replaceChildren(t,document.createElement('br'),MEANINGS[D[w]])}else p.textContent=s.fact;ping(n(5),0,.1)};box.append(b)}}
$('bMap').onclick=once(()=>{wake();ping(n(4),0,.1);openMap(Z)});
$('cont').onclick=once(()=>{wake();ping(n(7),0,.12);const i=lead(M);if(over||i<0){openHome();return}play(i)});
$('back').onclick=once(()=>{ping(n(3),0,.08);const m=$('map').classList;if(m.contains('one'))openDistrict(shown);else if(m.contains('dist'))openMap();else openHome()});
$('again').onclick=once(()=>{const q=place_(look);if(!playing(q)){W.stops[STOPS[look].id]=NEW(1-q.set,true);view();enter(look);idle=Date.now()}else play(look)});
/* onwards: after a replay back to the pictures of that district. Else straight to the next level, or by way of the map when it is in another district */
$('next').onclick=once(()=>{wake();ping(n(7),0,.12);if(S.re){openDistrict(STOP.district,Z);return}
 const i=ahead(Z),from=STOP.district;if(i>=0&&STOPS[i].district===from)enter(i);else openMap(Z,from)});

/* the home screen: one big button and the four seasons */
const LOCK='<i class="lk"><svg viewBox="0 0 60 66" aria-hidden="true"><path class="bow" d="M16 30V20a14 14 0 0 1 28 0v10" fill="none" stroke="#12357f" stroke-width="7" stroke-linecap="round"/><rect x="7" y="29" width="46" height="34" rx="9" fill="#f4b41a" stroke="#12357f" stroke-width="4"/><circle cx="30" cy="43" r="5" fill="#12357f"/><path d="M30 45v9" stroke="#12357f" stroke-width="5" stroke-linecap="round"/></svg></i>',
 ICON={verao:'<g stroke-linecap="round"><circle cx="40" cy="40" r="15" fill="#fff"/><path d="M40 8v8M40 64v8M8 40h8M64 40h8M17 17l6 6M57 57l6 6M63 17l-6 6M23 57l-6 6"/></g>',outono:'<path d="M40 72V40M40 60C16 60 12 38 16 16C38 18 46 34 40 60ZM40 52C58 54 68 42 68 26C50 26 40 36 40 52Z" fill="#fff" stroke-linejoin="round" stroke-linecap="round"/>',
  inverno:'<path d="M12 44a28 28 0 0 1 56 0z" fill="#fff"/><path d="M40 16v-6M40 44v20a7 7 0 0 1-14 0" fill="none" stroke-linecap="round"/>',primavera:'<g fill="#fff"><circle cx="40" cy="22" r="13"/><circle cx="57" cy="35" r="13"/><circle cx="51" cy="55" r="13"/><circle cx="29" cy="55" r="13"/><circle cx="23" cy="35" r="13"/></g><circle cx="40" cy="41" r="10" fill="#f4b41a"/>'};
let opening=0;const note=t=>{$('line_').textContent=t};
/* the picture of a season: the finished one furthest along its route, or a covered tile, so nothing is given away */
const face=z=>{const i=list(z).filter(done).pop();return i===undefined?`<span>${BLANK}</span>`:`<span><img src="${STOPS[i].picture}" alt=""></span>`};
const lockText=(z,k)=>list(z).length?`Depois d${SEASONS[k-1].article} ${SEASONS[k-1].name.toLowerCase()}`:'Em breve';
function drawHome(shut=null){const i=lead(),z=i>=0?of(STOPS[i].season):SEASONS.filter(isOpen).pop();theme(z);$('hg').innerHTML=galo(z).replace(/#e4dcc6/g,()=>GALO[drawHome.k++%5],drawHome.k=0);
 $('play').classList.toggle('off',i<0);if(i>=0)$('play').innerHTML=`${label_()}<small>${z.name}, ${STOPS[i].name}</small>`;
 $('cards').innerHTML=SEASONS.map((q,k)=>{const a=list(q);
  if(a.length&&isOpen(q)&&q!==shut)return`<button class="season${q===z&&i>=0?' now':''}" data-z="${k}">${face(q)}<p>${q.name}<small>${a.filter(done).length} de ${a.length}</small></p>${marks(q).length?signed(''):''}</button>`;
  return`<button class="season shut ${q.id}" data-z="${k}"><span><svg class="ic" viewBox="0 0 80 80" fill="none" stroke="#12357f" stroke-width="5" aria-hidden="true">${ICON[q.id]}</svg>${LOCK}</span><p>${q.name}<small>${lockText(q,k)}</small></p></button>`}).join('')}
async function openHome(){stopDemo();over=false;const z=SEASONS.find(q=>W.opened.includes(q.id)&&!W.seen.includes(q.id)),me=++opening;view();
 const news=SEASONS.filter(isOpen).map(q=>[q,marks(q)]).find(([,a])=>a.some(i=>!W.told.includes(STOPS[i].id)));
 note('');drawHome(z);$('home').classList.add('open');
 if(z){while(loader.on)await wait(100);if(me!==opening)return;W.seen.push(z.id);save();await wait(calm?100:700);if(me!==opening||!open('home'))return;const c=$('cards').children[SEASONS.indexOf(z)],l=c.querySelector('.lk');
  [0,4,7].forEach((d,i)=>ping(n(d+2),i*.12,.13,.7));buzz(20);await Promise.all([anim(l.querySelector('.bow'),[{transform:'none'},{transform:'translate(44px,30px) rotate(38deg) translate(-44px,-30px)'}],{duration:380,easing:'ease-out',fill:'forwards'}),anim(l,[{scale:1},{scale:1.150,offset:.5},{scale:1.150,opacity:1,offset:.7},{scale:1.300,opacity:0}],{duration:900,fill:'forwards'})]);
  if(me!==opening||!open('home'))return;drawHome();note(`${the(z,1)} chegou!`)}
 else if(news){const[q,a]=news;note(`${the(q,1)} tem ${a.length} ${a.length>1?'imagens novas':'imagem nova'}!`);W.told.push(...a.map(i=>STOPS[i].id).filter(i=>!W.told.includes(i)));save()}}
$('play').onclick=once(()=>{wake();ping(n(7),0,.12);const i=lead();if(i>=0)play(i)});
$('cards').onclick=once(e=>{const c=e.target.closest('button');if(!c)return;wake();const k=+c.dataset.z,z=SEASONS[k];
 if(list(z).length&&isOpen(z)){ping(n(5),0,.1);openMap(z);return}ping(196,0,.06,.2);note(list(z).length?`Termina ${the(SEASONS[k-1])} primeiro`:'Em breve')});

/* a copy of the progress, for the family: hold the title of the map for 3 seconds */
let hold;const unhold=()=>clearTimeout(hold),ask=(t,step)=>{$('cp').textContent=t;$('copy').dataset.step=step;$('keep').textContent=step?'Sim, repor':'Guardar cópia';$('leave').textContent=step?'Não':'Fechar';$('copy').classList.add('open')};let waiting=null;
$('mh').addEventListener('pointerdown',()=>{unhold();if($('map').classList.contains('all'))hold=setTimeout(()=>{buzz(30);waiting=null;ask('Guarda o progresso num ficheiro, ou repõe um ficheiro guardado.','')},3000)});
for(const e of ['pointerup','pointercancel','pointerleave'])$('mh').addEventListener(e,unhold);$('mh').addEventListener('contextmenu',e=>e.preventDefault());
$('keep').onclick=async()=>{if(waiting){const d=waiting;waiting=null;$('copy').classList.remove('open');start(d);save();return}
 save();const t=JSON.stringify(W),f=new File([JSON.stringify({game:KEY,v:FORMAT,sum:sum(t),data:t})],`palavras-copia-${new Date().toISOString().slice(0,10)}.json`,{type:'application/json'});
 try{if(matchMedia('(pointer:coarse)').matches&&navigator.canShare?.({files:[f]})){await navigator.share({files:[f]});return}}catch(e){if(e.name==='AbortError')return}
 const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=f.name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9e3)};
$('load').onclick=()=>$('file').click();
$('file').onchange=async()=>{const f=$('file').files[0];$('file').value='';if(!f)return;let d=null;try{const c=JSON.parse(await f.text());if(c.game===KEY&&sum(c.data)===c.sum)d=JSON.parse(c.data)}catch{}
 if(!d?.stops){ask('Este ficheiro não é uma cópia deste jogo.','');return}waiting=d;ask('Queres repor esta cópia? O progresso atual é substituído.','sure')};
$('leave').onclick=()=>{waiting=null;$('copy').classList.remove('open')};

/* sound */
const mute=()=>{app.classList.toggle('mute',!W.sound);for(const b of ['bSound','hSound'])$(b).setAttribute('aria-label',W.sound?'Desligar o som':'Ligar o som')};
$('bSound').onclick=$('hSound').onclick=()=>{wake();W.sound=!W.sound;save();mute();if(W.sound)setTimeout(()=>ping(n(6)),60)};

/* show one stop: new, or exactly as it was left */
function enter(i){
 STOP=STOPS[i];W.cur=STOP.id;season(of(STOP.season));M=Z;for(const q of [STOP,STOPS[i+1]])if(q)new Image().src=q.picture;S={...NEW(),...W.stops[STOP.id]};W.stops[STOP.id]=S;S.set=S.set===1?1:0;S.hints=Math.max(0,S.hints|0);S.tail=Math.max(0,S.tail|0);tail(S.tail);delete S.miss;if(S.done&&!whole(S))S.re=true;      // a finished level that is played again
 
 $('name').textContent=STOP.name;$('et').textContent=STOP.title;$('ef').textContent=STOP.fact;app.style.setProperty('--pic',`url("${STOP.picture}")`);
 stopDemo();sel=[];tap=false;build();clear();const found=S.found,placed=S.placed;S.found=[];S.placed=[];
 for(const[k,w]of found){const p=pcs[k];if(p&&!p.word&&DICT[w]&&w.length===p.cells.length){p.word=w;S.found.push([k,w]);p.u.forEach((u,q)=>{u.classList.add('got');u.firstChild.textContent=w[q]})}}
 const full=S.found.length===pcs.length;phase=full?'pic':'words';
 if(full){pcs.forEach(p=>p.e.classList.add('img'));for(const k of placed)if(pcs[k]&&!pcs[k].placed){pcs[k].placed=true;pcs[k].e.classList.add('placed');S.placed.push(k)}if(S.placed.length===pcs.length)phase='end';}
 if(S.tip)S.tips=[S.tip.slice(0,2)];delete S.tip;S.tips=S.tips.filter(t=>pcs[t[0]]&&!pcs[t[0]].word&&t[1].length===pcs[t[0]].cells.length).map(t=>[t[0],t[1],t[2]||2]);
 save();warm(0);app.dataset.phase=phase;seat();pcs.forEach(label);help();layout();idle=Date.now();const here=pcs;
 if(!S.found.length&&!S.bonus.length){say('Desliza o dedo pelas letras','',0);greet(900)}
 else say('','',0);
 if(phase==='pic')setTimeout(()=>here===pcs&&first(),700);
 /* a tail that was already full in the oldest version */
 if(phase==='words'&&S.tail>=TAIL){S.tail-=TAIL;S.hints++;save();$('num').textContent=S.hints-1;queue(async()=>{await wait(700);await free();if(here!==pcs)return;await show(S.hints);if(here===pcs)tail(S.tail);help()})}
}
/* the hand shows her once how to join letters */
function greet(ms){const here=pcs;if(!W.seenW&&phase==='words'&&!S.found.length&&!S.bonus.length)setTimeout(()=>{if(!W.seenW&&here===pcs&&pid===null&&!sel.length&&phase==='words'&&!covered())demoWord(TIPS[0])},ms)}
function start(d){
 const w=d?.stops?newer(d):load();
 W={...START(),...(w||{})};W.stops=W.stops||{};S=NEW();unlock();
 let i=STOPS.findIndex(q=>q.id===W.cur);if(i<0||!open_(i))i=Math.max(0,lead());
 mute();enter(i);openHome();                                                             // the game opens on the home screen
}
const ro=new ResizeObserver(()=>{layout();if($('map').classList.contains('all'))drawMap()});
const hot=window.claude?.hot;hot?.snapshot?.(()=>W);

/* the loading screen, every time the game opens. first: sw.js stores the whole game on the phone. check: is there a new version?
   new: there is, and the game starts again with it as soon as it is stored. His feathers follow the bar */
const loader={on:false,why:'',part:0,again:0,moved:0,
 show(why){this.why=why;this.moved=Date.now();if(!this.on){this.on=true;this.part=0;$('lg').innerHTML=galo(SEASONS[0],'');$('loading').classList.add('open');this.step(0)}this.words();
  clearInterval(this.again);let k=0;this.again=setInterval(()=>{this.words();if(this.why==='check')return;
   if(this.why==='new'&&(navigator.onLine===false||Date.now()-this.moved>1e4)){this.hide();return}                       // no connection: she plays the version she has
   if(++k%5===0)sw_()},1000)},                                                             // a download that stopped goes on by itself
 step(q){if(q>this.part){this.part=q;this.moved=Date.now()}$('lb').firstChild.style.transform=`scaleX(${this.part})`;$('lg').querySelectorAll('.fe path').forEach((f,i)=>f.setAttribute('fill',i<Math.floor(this.part*SEASONS[0].feathers+.001)?GALO[i%5]:'#e4dcc6'))},
 words(){const off=this.why==='first'&&navigator.onLine===false;$('lt').textContent=off?'Sem internet.':this.why==='new'?'Há novidades no teu jogo!':'A preparar o teu jogo.';
  $('ls').innerHTML=off?'Continua assim que houver ligação.':this.why==='new'?'Deixa o jogo aberto<br>só um momento.':this.why==='check'?'<br><br>':'Só demora da primeira vez.<br>Deixa o jogo aberto.'},
 async hide(full){clearInterval(this.again);if(!this.on)return;if(full){this.step(1);await wait(calm?100:500)}await anim($('loading'),[{opacity:1},{opacity:0}],{duration:300});this.on=false;$('loading').classList.remove('open')}};
/* offline: sw.js keeps every file on the phone (websites only, not inside Claude) */
let sw_=()=>{};
if('serviceWorker' in navigator&&location.protocol.startsWith('http')&&window.top===window){const sw=navigator.serviceWorker;let asked=0,first=!sw.controller,left=0,again=false;
 try{again=sessionStorage.getItem('novo')==='1';sessionStorage.removeItem('novo')}catch{}
 /* asking again continues a download that stopped, and finds a new version */
 sw_=()=>sw.register('sw.js').then(r=>{if(!r.installing&&!r.waiting)return r.update()}).catch(e=>{if(e.name==='SecurityError'||e.name==='NotSupportedError')loader.hide()});
 const ask=()=>{if(Date.now()-asked<6e4)return;asked=Date.now();sw_()};
 /* a new version that is stored takes over, and the page starts again. Progress is saved after every move */
 const take=w=>{loader.step(1);try{sessionStorage.setItem('novo','1')}catch{}w.postMessage('go')};
 const follow=r=>{const w=r.waiting||r.installing;if(!w)return false;loader.show('new');if(r.waiting)take(w);else w.addEventListener('statechange',()=>{if(w.state==='installed'&&loader.on)take(w)});return true};
 const look=async()=>{const r=await sw.getRegistration();if(!r)return false;if(!r.waiting&&!r.installing&&navigator.onLine!==false)await Promise.race([r.update().catch(()=>{}),wait(3000)]);
  while(pid!==null||drag)await wait(60);
  if(!r.follows){r.follows=true;r.addEventListener('updatefound',()=>{if(loader.on&&loader.why==='new')follow(r)})}
  return follow(r)};
 sw.addEventListener('controllerchange',()=>{if(first)first=false;else location.reload()});
 sw.addEventListener('message',e=>{const d=e.data||{};if(d.who)e.ports[0]?.postMessage('new');else if(d.full)loader.hide();else if(d.all)loader.step(d.done/d.all)});
 if(first){loader.show('first');sw.getRegistration().then(r=>{if(r?.active)loader.hide()}).catch(()=>loader.hide());ask()}
 else if(again)ask();
 else{loader.show('check');look().catch(()=>false).then(found=>{if(!found)loader.hide(true)})}
 for(const e of ['online','offline'])addEventListener(e,()=>{loader.words();if(e==='online'){asked=0;ask()}});
 /* back after five minutes or more counts as opening the game again */
 document.addEventListener('visibilitychange',()=>{if(document.hidden){left=Date.now();return}if(sw.controller&&left&&Date.now()-left>3e5&&!loader.on)look().catch(()=>{});else ask()});
 sw.ready.then(()=>{if(loader.why==='first')loader.hide(true);$('ready').textContent='Pronto para jogar sem internet';navigator.storage?.persist?.().catch(()=>{})})}
const go=d=>{start(d);ro.observe(app)};hot?.ready?hot.ready(go):go(hot?.data);
}
