/* Palavras de Portugal: the game. The levels are in levels.js and the word meanings in meanings.js, both made by tools/build.py. The look is in style.css. */
{
const $=i=>document.getElementById(i),app=$('app'),N=6;
const plain=w=>w.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toUpperCase();
const HOT=['#1f4fbf','#1c6fb8','#127f86','#1b8a4b','#6f8412','#b06a00','#cc4f14','#d0342c'],GALO=['#d9362b','#f4b41a','#1f5fc4','#1f9a55','#f07a1f'],TAIL=9,HINTS=3;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const anim=(e,k,o)=>{if(calm)return Promise.resolve();return e.animate(k,o).finished.catch(()=>{})};
/* W: the whole journey, kept on this phone. S: the puzzle on screen, one entry of W.stops */
const NEW=(set=0,done=false)=>({set,done,found:[],placed:[],bonus:[],order:[],heat:0,hints:HINTS,tips:[]});
const START=()=>({cur:STOPS[0].id,stops:{},tail:0,sound:true,seenW:false,seenP:false});
let W=START(),S=NEW(),STOP=STOPS[0],G={},phase='words',LETTERS='',DICT={},PLURAL={},TIPS=[],pcs=[],drag=null;
/* Saving: two copies take turns, so a damaged one never costs more than the last move. Each copy has the
   version of its format (v), a counter (n) and a checksum. Levels are saved under their id, so levels can be added or moved. */
const KEY='palavras-de-portugal',FORMAT=2;
const sum=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33^t.charCodeAt(i))>>>0;return h.toString(36)};
let turn=0;
const save=()=>{try{const t=JSON.stringify(W);turn++;localStorage.setItem(KEY+'-'+turn%2,JSON.stringify({v:FORMAT,n:turn,sum:sum(t),data:t}))}catch{}};
const copy=i=>{try{const c=JSON.parse(localStorage.getItem(KEY+'-'+i));if(c&&sum(c.data)===c.sum){const d=JSON.parse(c.data);if(d?.stops)return{n:c.n,d}}}catch{}return null};
/* older formats: 1 kept one copy, with the level as a number */
const older=()=>{try{const d=JSON.parse(localStorage.getItem(KEY));if(d?.stops)return d}catch{}
 try{const o=JSON.parse(localStorage.getItem('palavras-portugal-2'));if(o?.found)return{tail:o.tail,sound:o.sound,seenW:o.seenW,seenP:o.seenP,stops:{bucaco:{...NEW(o.set,o.done),found:o.found,placed:o.placed,bonus:o.bonus,order:o.order,heat:o.heat,hints:o.hints,tip:o.tip,tips:[]}}}}catch{}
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
const angle=i=>-14+i*15.5,at=(x,y,a)=>`translate(${x}px,${y}px) rotate(${a}deg)`;
const galo=()=>`<svg class="g" viewBox="0 0 256 228" aria-hidden="true"><g transform="translate(-78 -28)">
<rect x="118" y="238" width="140" height="16" rx="4" fill="#1f5fc4"/><rect x="132" y="224" width="112" height="16" rx="4" fill="#f4b41a"/>${[140,164,188,212,236].map(x=>`<circle cx="${x}" cy="246" r="3.500" fill="#fff"/>`).join('')}<path d="M172 190V226M200 190V226" stroke="#f4b41a" stroke-width="9"/>
${Array.from({length:TAIL},(_,i)=>`<g class="fe" style="transform:${at(214,160,angle(i))}"><path d="M-6 0Q-19-70-4-112Q4-122 12-110Q21-70 6 0Z" fill="#e4dcc6" stroke="#8d7f5e" stroke-width="2"/><circle cx="4" cy="-96" r="5.500" fill="#fff"/></g>`).join('')}
<g class="bd"><path d="M112 62Q104 34 118 40Q120 20 132 36Q142 18 148 38Q162 32 154 62Z" fill="#d9362b"/><path class="lb" d="M108 79L87 88L110 90Z" fill="#d98e10"/><path d="M106 72Q110 48 134 50Q160 54 160 88Q164 122 202 128Q240 134 236 168Q230 206 184 206Q132 206 118 160Q108 122 112 96Z" fill="#1d1b22"/><path d="M108 70L82 80L110 86Z" fill="#f4b41a"/><path d="M110 90Q98 112 110 118Q124 114 120 92Z" fill="#d9362b"/><circle cx="126" cy="72" r="7" fill="#fff"/><circle cx="125" cy="72" r="3.500" fill="#1d1b22"/>
${heart(152,150,1.7,'#d9362b')}${heart(152,149,.8,'#f4b41a')}<path d="M176 146Q210 140 222 164Q208 188 180 178Q168 162 176 146Z" fill="#1f5fc4"/><path d="M184 152Q206 150 212 164Q202 178 186 172Q178 162 184 152Z" fill="#f4b41a"/>${heart(196,163,.8,'#d9362b')}
${[[134,104],[142,118],[134,130],[146,96],[132,178],[150,188],[172,194],[196,194]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="3.600" fill="${['#fff','#f4b41a','#1f9a55'][i%3]}"/>`).join('')}</g></g></svg>`;
$('galo').innerHTML=galo();const FE=[...$('galo').querySelectorAll('.fe path')];
const tail=k=>FE.forEach((f,i)=>f.setAttribute('fill',i<k?GALO[i%5]:'#e4dcc6'));

/* build one set of letters */
$('board').innerHTML=Array(N*N).fill('<i></i>').join('');const spots=[...$('board').children];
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
 SLOT=Array.from({length:k},(_,i)=>{const a=(i/k-.25)*2*Math.PI,q=k>6?109:105;return[200+q*Math.cos(a),200+q*Math.sin(a)]});
 if([...S.order].sort().join()!==[...LETTERS].map((_,i)=>i).join()||tells(S.order))S.order=shuffled([...LETTERS].map((_,i)=>i));
 $('lets').innerHTML=[...LETTERS].map(c=>`<button class="let">${c}</button>`).join('');lets=[...$('lets').children];$('plate').style.setProperty('--ls',k>6?'20%':'21%');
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
const row=p=>p.i>>2,inRow=p=>row(p)?pcs.length-4:4;
const home=p=>put(p,G.sx(p)-p.w*G.t/2,G.sy(p)+(3-p.h)*G.t/2,G.t/G.b);
const target=p=>[G.bx+p.c*G.b,G.by+p.r*G.b];
/* the name of the place sits between the two buttons at the top: a long one moves over, shrinks, or takes two lines */
function title(){const e=$('name'),s=e.style,W=app.clientWidth,a=$('bMap').offsetLeft+$('bMap').offsetWidth+8,b=$('bSound').offsetLeft-8,r=document.createRange();s.cssText='white-space:nowrap';r.selectNodeContents(e);
 const w=r.getBoundingClientRect().width;if(w<=2*Math.min(W/2-a,b-W/2))return;s.left=a+'px';s.right=W-b+'px';const z=Math.min(30,Math.floor(30*(b-a)/w*10)/10);if(z>=20)s.fontSize=z+'px';else s.cssText+=';white-space:normal;font-size:19px;line-height:20px;text-wrap:balance'}
function layout(){title();
 const AW=app.clientWidth,H=app.clientHeight,W=Math.min(AW,480),ox=(AW-W)/2,head=60,words=phase==='words';
 const t=Math.max(14,Math.floor(Math.min((W-68)/12,(H*(H<620?.31:.36)-60)/6,34)));
 const b=Math.max(24,Math.floor(Math.min((W-36)/N,(H-head-46-6*t-14-24)/N,72)));
 const rh=3*t+(words?32:10),y0=words?head-4:head+N*b+54,cw=(W-24)/4;
 G={t,b,H,bx:Math.round((AW-N*b)/2),by:head+4,sx:p=>ox+12+cw*(p.i%4+.5+(4-inRow(p))/2),sy:p=>y0+row(p)*rh};
 app.style.setProperty('--b',b+'px');
 const B=$('board').style;B.left=G.bx+'px';B.top=G.by+'px';B.width=B.height=N*b+'px';
 spots.forEach((s,i)=>s.style.cssText=`left:${i%N*b}px;top:${(i/N|0)*b}px;width:${b}px;height:${b}px`);
 for(const p of pcs){p.l.style.cssText=`left:${G.sx(p)-cw/2}px;width:${cw}px;top:${G.sy(p)+3*t+2}px`;if(p.placed)put(p,...target(p),1);else if(drag?.p!==p)home(p)}
 const my=words?y0+2*rh-2:head+N*b+13;$('msg').style.top=my+'px';
 const room=H-my-44-76,z=Math.max(120,Math.min(W-24,room));G.z=z;G.px=(AW-z)/2;G.py=my+44+(room-z)/2;
 $('plate').style.cssText=`--ls:${lets.length>6?20:21}%;left:${G.px}px;top:${G.py}px;width:${z}px;height:${z}px`;$('lets').style.fontSize=z*.135+'px';
 $('galo').style.left=ox+6+'px';$('acts').style.left=ox+108+'px';$('acts').style.right=ox+10+'px';
 $('end').style.top=head+N*b+18+'px';
}
const letXY=i=>[G.px+pos(i)[0]*G.z/400,G.py+pos(i)[1]*G.z/400];

/* messages, labels, warmth */
let mt;const say=(t,cls='',ms=2600,then=()=>say('','',0))=>{clearTimeout(mt);$('msg').className=cls;$('msg').textContent=t;if(ms&&t)mt=setTimeout(then,ms)};
/* the meaning of a word stays until something else is said */
const mean=w=>{const d=DICT[w],m=MEANINGS[d];if(!m){say('','',0);return}say('','mean',0);const a=document.createElement('b'),b=document.createElement('span');a.textContent=d;b.textContent=m;$('msg').append(a,b)};
const warm=d=>{S.heat=Math.max(0,Math.min(HOT.length-1,S.heat+d));app.style.setProperty('--hot',HOT[S.heat])};
/* a hint shows two more letters of a word, and a word can get another one while more than two of its letters are hidden; S.tips holds [piece, word, letters shown] */
const STEP=2,more=t=>t[1].length-t[2]>STEP,tipOf=p=>S.tips.find(t=>t[0]===p.i);
const label=p=>{const tip=!p.word&&tipOf(p);p.l.className=p.word?'word':!tip?'todo':tip[1].length>6?'far':'';p.l.textContent=p.word?DICT[p.word]:tip?[...tip[1]].map((c,i)=>i<tip[2]?c:'_').join('\u2009'):p.cells.length+' letras'};
const nextTip=()=>{const used=[...pcs.map(q=>q.word).filter(Boolean),...S.tips.map(t=>plain(t[1]))];for(const p of pcs)if(!p.word&&!tipOf(p)){const w=TIPS.find(w=>w.length===p.cells.length&&!used.includes(plain(w)));if(w)return[p.i,w,0]}
 /* every missing word has a hint: go on with the one that shows the fewest letters */
 return S.tips.filter(more).sort((a,b)=>a[2]-b[2])[0]||null};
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
const free=async()=>{while(pid!==null||drag||open('map')||open('ask')||open('copy'))await wait(60)};
function bonus(w,ids){
 const plan=[];for(let k=0;k<w.length;k++){if(W.tail<TAIL){W.tail++;plan.push([k,W.tail])}if(W.tail===TAIL){W.tail=0;S.hints++;plan.push(['hint',S.hints])}}
 S.bonus.push(w);save();say(`Boa! Mais ${w.length} letras para o galo`,'',1900,()=>mean(w));
 const from=ids.map(letXY);
 queue(async()=>{let wave=[];
  for(const [k,v] of plan){if(k==='hint'){await Promise.all(wave);wave=[];await wait(250);await free();await show(v);tail(0);continue}
   wave.push((async()=>{if(!calm){const z=26,f=flyer(w[k],z),g=$('galo').getBoundingClientRect(),a=app.getBoundingClientRect(),[x,y]=from[k],an=(angle(v-1)-90)*Math.PI/180,s=g.width/256,X=g.left-a.left+(136+92*Math.cos(an))*s,Y=g.top-a.top+(132+92*Math.sin(an))*s;
    await anim(f,[{transform:`translate(${x-z/2}px,${y-z/2}px) scale(1.700)`},{transform:`translate(${(x+X)/2-z/2-20}px,${(y+Y)/2-z/2-30}px) scale(1.300)`,offset:.5},{transform:`translate(${X-z/2}px,${Y-z/2}px) scale(.500)`}],{duration:560,delay:k*90,easing:'ease-in-out',fill:'both'});f.remove()}
    tail(v);ping(n(v+2),0,.12)})())}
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
 const paint=i=>fe[i].firstChild.setAttribute('fill',GALO[i%5]);if(calm)fe.forEach((_,i)=>paint(i));
 const mid=(q,up)=>`translate(${hx+(cx-hx)*q}px,${hy+(cy-hy)*q-up}px) scale(${k+(1-k)*q})`;
 if(!calm)fe.forEach((f,i)=>{f.style.transform=at(214,160,angle(8)+6-i*1.5);paint(i)});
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
 const b=$('num').getBoundingClientRect(),q=add(PLUME,`left:0;top:0;opacity:0;z-index:4`),tx=b.left-a.left,ty=b.top-a.top-46,sx=cx+W*.8,sy=cy+H*.12;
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
 if(phase!=='words'||pid!==null||allFound()||e.target.closest('#ok'))return;const q=local(e),i=hit(q,52);if(i<0)return;
 e.preventDefault();stopDemo();pid=e.pointerId;$('plate').setPointerCapture(pid);moved=false;last=q;
 if(!tap)sel=[i];else if(sel.at(-1)===i)sel.pop();else if(!sel.includes(i))sel.push(i);
 last.start=i;ping(n(sel.length+1),0,.07,.18);draw()});
$('plate').addEventListener('pointermove',e=>{
 if(e.pointerId!==pid)return;const q=local(e),start=last.start,k=Math.ceil(Math.hypot(q[0]-last[0],q[1]-last[1])/12)||1;
 for(let s=1;s<=k;s++){const i=hit([last[0]+(q[0]-last[0])*s/k,last[1]+(q[1]-last[1])*s/k],40);
  if(i<0||i===sel.at(-1))continue;
  if(!moved&&i!==start){moved=true;if(!tap||sel.length<=2)sel=[start];tap=false}
  if(!moved)continue;
  if(i===sel.at(-2)){sel.pop();ping(n(sel.length+1),0,.05,.15)}else if(!sel.includes(i)){sel.push(i);ping(n(sel.length+1),0,.07,.18);buzz(8)}}
 last=q;last.start=start;draw(moved||!tap?q:null)});
const up=e=>{if(e.pointerId!==pid)return;pid=null;if(e.type==='pointercancel'){clear();say('','',0);return}if(moved)submit();else{tap=sel.length>0;draw();if(!tap)say('','',0)}};
$('plate').addEventListener('pointerup',up);$('plate').addEventListener('pointercancel',up);
$('ok').onclick=()=>submit();
$('lets').addEventListener('click',e=>{const l=e.target.closest('.let');if(l&&e.detail===0&&phase==='words')key(l.textContent)});
const covered=()=>showing||open('map')||open('ask')||open('copy');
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
 S.tips=S.tips.filter(t=>t[0]!==p.i);p.word=w;S.found.push([p.i,w]);save();help();const base=S.heat,t0=Date.now();busy++;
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
$('mix').onclick=()=>{wake();if(pid!==null||phase!=='words')return;stopDemo();if(sel.length){clear();say('','',0)}idle=Date.now();
 S.order=shuffled(S.order);
 save();seat();for(let i=0;i<S.order.length;i++)ping(n(2+(i*3)%7),i*.05,.07,.15)};

/* phase 2: jigsaw */
async function toPicture(){
 if(phase!=='words'||S.found.length<pcs.length)return;stopDemo();phase='pic';app.dataset.phase=phase;S.heat=0;warm(0);save();say('','',0);layout();const round=pcs;await wait(800);
 await Promise.all(round.map(async(p,k)=>{await wait(k*110);await Promise.all(p.u.map(u=>anim(u,[{transform:'none'},{transform:'scaleX(0)'}],{duration:150})));p.e.classList.add('img');ping(n(k+2),0,.1);await Promise.all(p.u.map(u=>anim(u,[{transform:'scaleX(0)'},{transform:'none'}],{duration:170})))}));
 idle=Date.now();first()}
const first=()=>{if(phase==='pic'&&!open('map')&&!drag&&!S.placed.length){say('Arrasta as peças para a imagem','',0);if(!W.seenP)demoPiece()}};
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
function place(p){
 const on=()=>new Set(pcs.filter(q=>q.placed).flatMap(q=>q.cells.map(([y,x])=>(q.r+y)*N+q.c+x)));
 const before=on();p.placed=true;const now=on();S.placed.push(p.i);warm(1);if(S.placed.length===pcs.length)S.done=true;save();p.e.classList.add('placed','snap');put(p,...target(p),1);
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
$('hint').onclick=()=>{wake();idle=Date.now();$('hint').classList.remove('nudge');if(phase!=='words'||pid!==null||allFound())return;stopDemo();
 if(spent()){$('ask').classList.add('open');$('no').focus({preventScroll:true});return}
 const tip=nextTip(),from=tip[2];clear();say('','',0);if(!from)S.tips.push(tip);tip[2]=from+STEP;S.hints--;
 save();help();label(pcs[tip[0]]);ping(n(6),0,.1);
 idsOf(tip[1]).slice(from,tip[2]).forEach((q,i)=>setTimeout(()=>{const l=lets[q];if(!l)return;l.classList.add('tip');ping(n(4+i),0,.08);setTimeout(()=>l.classList.remove('tip'),1500)},i*400))};
$('no').onclick=()=>$('ask').classList.remove('open');
$('yes').onclick=()=>{$('ask').classList.remove('open');fresh()};
function fresh(){wake();W.stops[STOP.id]=NEW(1-S.set,S.done);enter(nowAt())}
setInterval(()=>{if(phase==='words'&&!covered()&&Date.now()-idle>35000&&pid===null&&!allFound()&&!spent()){$('hint').classList.remove('nudge');void $('hint').offsetWidth;$('hint').classList.add('nudge');idle=Date.now()}},4000);

/* the map: Portugal, then a district with its six levels, then one picture */
const BLANK='<svg viewBox="0 0 96 96" aria-hidden="true"><rect width="96" height="96" fill="#eef4ff"/>'+[0,1,2,3].flatMap(y=>[0,1,2,3].map(x=>`<g transform="translate(${x*24} ${y*24})"><path d="M0 0H8A8 8 0 0 1 0 8ZM24 0V8A8 8 0 0 1 16 0ZM24 24H16A8 8 0 0 1 24 16ZM0 24V16A8 8 0 0 1 8 24ZM12 6Q15 12 12 18Q9 12 12 6ZM6 12Q12 9 18 12Q12 15 6 12Z" fill="#9dbdf2"/><path d="M0 0H24V24H0Z" fill="none" stroke="#c9dbf8"/></g>`)).join('')+'</svg>';
const place_=i=>W.stops[STOPS[i].id],done=i=>!!place_(i)?.done,nowAt=()=>STOPS.indexOf(STOP),ahead=()=>STOPS.findIndex((_,i)=>!done(i)),open_=i=>done(i)||i===ahead();
const whole=q=>q.placed.length>0&&q.placed.length===q.found.length,playing=q=>!whole(q)&&(q.found.length>0||q.bonus.length>0);
const SIX=6,PAINT=['#1f5fc4','#1f9a55','#d9562b','#8a4fb5'],dist=id=>DISTRICTS.find(d=>d.id===id),goal=()=>STOPS[ahead()]?.district,pics=id=>STOPS.filter((s,i)=>s.district===id&&done(i)).length;
const tint=(c,q)=>`rgb(${[1,3,5].map(i=>Math.round(255+(parseInt(c.slice(i,i+2),16)-255)*q)).join()})`;
const view=v=>{$('map').className=v?'open '+v:'';if(!v)$('map').style.animation='';if(v)$('map').scrollTop=0};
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
/* a district by its state: full, part (some pictures), now (the next level is there) or shut */
const state=(id,now=goal())=>id===now?'now':pics(id)>=SIX?'full':pics(id)?'part':'shut';
function drawMap(now=goal()){
 const box=$('sea').getBoundingClientRect(),u=1/Math.max(.05,Math.min(box.width/MAP.w,box.height/MAP.h)),t=(k,v,x,y,size,cls)=>{const ws=dist(k).name.split(/ (?!do)/),l=size*u;return`<text x="${x}" y="${y-(ws.length-1)*l*.5}" class="${cls}" style="font-size:${l}px">${ws.map((w,i)=>`<tspan x="${x}" dy="${i?l:l*.33}">${w}</tspan>`).join('')}</text>`};
 let land='',flag='';const names=[];for(const[k,v]of Object.entries(MAP.districts)){const s=state(k,now),n=pics(k);
  land+=`<path d="${v.d}" class="land ${s}" data-d="${k}" ${s==='shut'?'':`role="button" tabindex="0" aria-label="${dist(k).name}, ${n} de ${SIX}"`} style="--c:${tint(PAINT[v.c],s==='part'?.45+.45*n/SIX:1)}"/>`;
  const far=k==='acores'?90:k==='madeira'?72:0;if(s==='full'||s==='part'||s==='shut'&&far){const ws=dist(k).name.split(/ (?!do)/),y=v.y+(s==='shut'?far:0),w=Math.max(...ws.map(q=>q.length))*7.2*u;names.push({box:[v.x-w/2,y-ws.length*7*u,v.x+w/2,y+ws.length*7*u],html:t(k,v,v.x,y,12.5,s==='shut'?'far':'name')})}}
 /* the flag of the district she is in: above or below, wherever it covers fewer names; a name it would still cover is left out */
 const v=MAP.districts[now];if(v){const l=17*u,w=Math.max(dist(now).name.length*l*.56+l*1.3,l*5.2),h=l*2.35,x=Math.max(w/2-20,Math.min(MAP.w-w/2+10,v.x)),n=pics(now);
  const hit=(b,y)=>b[0]<x+w/2&&b[2]>x-w/2&&b[1]<y+h&&b[3]>y,[up,down]=[v.y-h-l,v.y+l].map(y=>({y,c:names.filter(q=>hit(q.box,y)).length})),at=down.c<up.c||up.y<-10?down:up,low=at===down;
  for(let i=names.length-1;i>=0;i--)if(hit(names[i].box,at.y))names.splice(i,1);
  flag=`<g class="flag" transform="translate(${x} ${at.y})"><path d="${low?`M${-l*.45} ${l*.1}L0 ${-l*.6}L${l*.45} ${l*.1}Z`:`M${-l*.45} ${h-l*.1}L0 ${h+l*.6}L${l*.45} ${h-l*.1}Z`}" transform="translate(${v.x-x} 0)"/><rect x="${-w/2}" width="${w}" height="${h}" rx="${l*.6}"/><text y="${l*1.12}" style="font-size:${l}px">${dist(now).name}</text>${Array.from({length:SIX},(_,i)=>`<circle cx="${(i-2.5)*l*.62}" cy="${h-l*.55}" r="${l*.2}" class="${i<n?'got':''}"/>`).join('')}</g>`}
 $('pt').innerHTML=`<path d="${MAP.spain}" class="spain"/>${WAVES}${BOAT}${ROSE}${land}${names.map(q=>q.html).join('')}${flag}`}
function openMap(from=null){stopDemo();const i=ahead(),d=dist(goal());view('all');$('mh').textContent='Portugal';drawMap(from||undefined);
 $('cont').classList.toggle('off',phase==='end'&&i<0);$('cont').textContent=!S.done&&!S.found.length&&!Object.values(W.stops).some(q=>q.done||q.found?.length)?'Começar':'Continuar';tell(d?`Estás ${d.at}`:'Percorreste Portugal inteiro!');if(from)arrive(from,d)}
/* a district is finished: it fills with colour, then the next one starts to glow */
async function arrive(from,next){const all=pics(from)>=SIX,v=MAP.districts[from],me=arrive.id=(arrive.id||0)+1,still=()=>me===arrive.id&&$('map').classList.contains('all');
 tell(all?dist(from).done:next?`Próxima paragem: ${next.name}`:'Percorreste Portugal inteiro!');await wait(calm?200:650);if(!still())return;
 drawMap(next?'-':undefined);const p=$('pt').querySelector(`[data-d="${from}"]`);[0,2,4,7,9].forEach((d,i)=>ping(n(d+2),i*.1,.13,.9));buzz(20);
 if(p){anim(p,[{fillOpacity:.15},{fillOpacity:1}],{duration:700});const r=$('pt').getScreenCTM(),a=app.getBoundingClientRect(),q=new DOMPoint(v.x,v.y).matrixTransform(r);for(let i=0;i<(all?3:1);i++)setTimeout(()=>still()&&sparks(q.x-a.left,q.y-a.top,14,90),i*240)}
 if(!next){if(all)setTimeout(()=>still()&&tell('Percorreste Portugal inteiro!'),2600);return}await wait(calm?200:1100);if(!still())return;drawMap();ping(n(9),0,.12,.6);if(all)setTimeout(()=>still()&&tell(`Próxima paragem: ${next.name}`),1500)}
let shown=null,look=0;
function openDistrict(id){shown=id;$('mh').textContent=dist(id).name;
 $('grid').innerHTML=Array.from({length:SIX},(_,k)=>{const i=STOPS.findIndex(s=>s.district===id&&s.place===k+1),s=STOPS[i];
  return i>=0&&done(i)?`<button class="card" data-i="${i}"><span><img src="${s.picture}" alt=""></span>${s.name}</button>`:i>=0&&i===ahead()?`<button class="card now" data-go="${i}"><span>${BLANK}<b>Continuar</b></span>${s.name}</button>`:`<div class="card shut"><span>${BLANK}</span>Ainda por descobrir</div>`}).join('');view('dist')}
const pick=id=>{if(!id)return;if(state(id)==='shut'){ping(196,0,.06,.2);tell(`${dist(id).name}: ainda por descobrir`);return}ping(n(5),0,.1);openDistrict(id)};
$('sea').onclick=e=>{const p=new DOMPoint(e.clientX,e.clientY).matrixTransform($('pt').getScreenCTM().inverse());pick(nearest(p.x,p.y))};
$('sea').onkeydown=e=>{const d=e.target.dataset?.d;if(d&&(e.key==='Enter'||e.key===' ')){e.preventDefault();pick(d)}};
$('grid').onclick=e=>{const c=e.target.closest('button');if(!c)return;ping(n(5),0,.1);
 if(c.dataset.go){view();if(+c.dataset.go!==nowAt()||phase==='end')enter(+c.dataset.go);idle=Date.now();return}
 look=+c.dataset.i;const s=STOPS[look],q=place_(look);$('bp').src=s.picture;$('bp').alt=$('bt').textContent=s.title;$('bf').textContent=s.fact;$('bf').style.minHeight='';wordsOf(s,q);$('again').textContent=playing(q)?'Continuar':'Jogar outra vez';view('one')};
/* the words of a finished picture: a tap shows the meaning in place of the fact, a second tap brings the fact back */
function wordsOf(s,q){const box=$('bw'),ws=[...new Set([...(q?.found||[]).map(f=>f[1]),...(q?.bonus||[])])].filter(w=>DICT[w]&&MEANINGS[DICT[w]]);box.replaceChildren();$('bh').classList.toggle('off',!ws.length);
 for(const w of ws){const b=document.createElement('button');b.textContent=DICT[w];b.setAttribute('aria-pressed','false');b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true',p=$('bf');p.style.minHeight=Math.max(p.offsetHeight,parseFloat(p.style.minHeight)||0)+'px';for(const c of box.children)c.setAttribute('aria-pressed',c===b&&on);
  if(on){const t=document.createElement('b');t.textContent=DICT[w];p.replaceChildren(t,document.createElement('br'),MEANINGS[DICT[w]])}else p.textContent=s.fact;ping(n(5),0,.1)};box.append(b)}}
$('bMap').onclick=()=>{wake();ping(n(4),0,.1);openMap()};
$('cont').onclick=()=>{wake();ping(n(7),0,.12);view();idle=Date.now();if(phase==='end'){const i=ahead();if(i>=0)enter(i)}else{greet(500);first()}};
$('back').onclick=()=>{ping(n(3),0,.08);if($('map').classList.contains('one'))openDistrict(shown);else openMap()};
$('again').onclick=()=>{view();const q=place_(look);if(!playing(q))W.stops[STOPS[look].id]=NEW(1-q.set,true);if(look!==nowAt()||!playing(q))enter(look);idle=Date.now()};
/* onwards: straight to the next level, or by way of the map when it is in another district */
$('next').onclick=()=>{wake();ping(n(7),0,.12);const i=ahead(),from=W.here;if(i>=0&&STOPS[i].district===from){enter(i);return}if(from){W.here=goal()||null;save();openMap(from)}else if(i>=0)enter(i);else openMap()};

/* a copy of the progress, for the family: hold the title of the map for 3 seconds */
let hold;const unhold=()=>clearTimeout(hold),ask=(t,step)=>{$('cp').textContent=t;$('copy').dataset.step=step;$('keep').textContent=step?'Sim, repor':'Guardar cópia';$('leave').textContent=step?'Não':'Fechar';$('copy').classList.add('open')};let waiting=null;
$('mh').addEventListener('pointerdown',()=>{unhold();if($('map').classList.contains('all'))hold=setTimeout(()=>{buzz(30);waiting=null;ask('Guarda o progresso num ficheiro, ou repõe um ficheiro guardado.','')},3000)});
for(const e of ['pointerup','pointercancel','pointerleave'])$('mh').addEventListener(e,unhold);$('mh').addEventListener('contextmenu',e=>e.preventDefault());
$('keep').onclick=async()=>{if(waiting){const d=waiting;waiting=null;$('copy').classList.remove('open');view();start(d);save();return}
 save();const t=JSON.stringify(W),f=new File([JSON.stringify({game:KEY,v:FORMAT,sum:sum(t),data:t})],`palavras-copia-${new Date().toISOString().slice(0,10)}.json`,{type:'application/json'});
 try{if(matchMedia('(pointer:coarse)').matches&&navigator.canShare?.({files:[f]})){await navigator.share({files:[f]});return}}catch(e){if(e.name==='AbortError')return}
 const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=f.name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9e3)};
$('load').onclick=()=>$('file').click();
$('file').onchange=async()=>{const f=$('file').files[0];$('file').value='';if(!f)return;let d=null;try{const c=JSON.parse(await f.text());if(c.game===KEY&&sum(c.data)===c.sum)d=JSON.parse(c.data)}catch{}
 if(!d?.stops){ask('Este ficheiro não é uma cópia deste jogo.','');return}waiting=d;ask('Queres repor esta cópia? O progresso atual é substituído.','sure')};
$('leave').onclick=()=>{waiting=null;$('copy').classList.remove('open')};

/* sound */
const mute=()=>{app.classList.toggle('mute',!W.sound);$('bSound').setAttribute('aria-label',W.sound?'Desligar o som':'Ligar o som')};
$('bSound').onclick=()=>{wake();W.sound=!W.sound;save();mute();if(W.sound)setTimeout(()=>ping(n(6)),60)};

/* show one stop: new, or exactly as it was left */
function enter(i){
 STOP=STOPS[i];W.cur=STOP.id;if(!W.here||i===ahead())W.here=goal()||W.here||null;for(const q of [STOP,STOPS[i+1]])if(q)new Image().src=q.picture;S={...NEW(),...W.stops[STOP.id]};W.stops[STOP.id]=S;S.set=S.set===1?1:0;S.hints=Math.max(0,S.hints|0);delete S.miss;
 $('name').textContent=STOP.name;$('et').textContent=STOP.title;$('ef').textContent=STOP.fact;app.style.setProperty('--pic',`url("${STOP.picture}")`);
 stopDemo();sel=[];tap=false;build();clear();const found=S.found,placed=S.placed;S.found=[];S.placed=[];
 for(const[k,w]of found){const p=pcs[k];if(p&&!p.word&&DICT[w]&&w.length===p.cells.length){p.word=w;S.found.push([k,w]);p.u.forEach((u,q)=>{u.classList.add('got');u.firstChild.textContent=w[q]})}}
 const full=S.found.length===pcs.length;phase=full?'pic':'words';
 if(full){pcs.forEach(p=>p.e.classList.add('img'));for(const k of placed)if(pcs[k]&&!pcs[k].placed){pcs[k].placed=true;pcs[k].e.classList.add('placed');S.placed.push(k)}if(S.placed.length===pcs.length)phase='end';}
 if(S.tip)S.tips=[S.tip.slice(0,2)];delete S.tip;S.tips=S.tips.filter(t=>pcs[t[0]]&&!pcs[t[0]].word&&t[1].length===pcs[t[0]].cells.length).map(t=>[t[0],t[1],t[2]||STEP]);
 save();warm(0);app.dataset.phase=phase;seat();pcs.forEach(label);help();layout();idle=Date.now();const here=pcs;
 if(!S.found.length&&!S.bonus.length){say('Desliza o dedo pelas letras','',0);greet(900)}
 else say('','',0);
 if(phase==='pic')setTimeout(()=>here===pcs&&first(),700);
 /* a tail left full by an older version of the game */
 if(phase==='words'&&W.tail>=TAIL){W.tail=0;S.hints++;save();$('num').textContent=S.hints-1;queue(async()=>{await wait(700);await free();if(here!==pcs)return;await show(S.hints);tail(W.tail);help()})}
}
/* the hand shows her once how to join letters */
function greet(ms){const here=pcs;if(!W.seenW&&phase==='words'&&!S.found.length&&!S.bonus.length)setTimeout(()=>{if(!W.seenW&&here===pcs&&pid===null&&!sel.length&&phase==='words'&&!covered())demoWord(TIPS[0])},ms)}
function start(d){
 const w=d?.stops?d:load();
 W={...START(),...(w||{})};if(typeof W.cur==='number')W.cur=['bucaco','luso','coimbra'][W.cur];W.stops=W.stops||{};W.tail=Math.max(0,Math.min(TAIL,W.tail|0));let i=STOPS.findIndex(q=>q.id===W.cur);if(i<0||!open_(i))i=Math.max(0,ahead());
 tail(W.tail);mute();enter(i);openMap();$('map').style.animation='none';                 // the game opens on the map
}
const ro=new ResizeObserver(()=>{layout();if($('map').classList.contains('all'))drawMap()});
const hot=window.claude?.hot;hot?.snapshot?.(()=>W);
const go=d=>{start(d);ro.observe(app)};hot?.ready?hot.ready(go):go(hot?.data);

/* offline: sw.js keeps every file on the phone (websites only, not inside Claude) */
if('serviceWorker' in navigator&&location.protocol.startsWith('http')&&window.top===window){const sw=navigator.serviceWorker;let asked=0;
 /* asking again continues a download that stopped, and finds a new version */
 const ask=()=>{if(Date.now()-asked<6e4)return;asked=Date.now();sw.register('sw.js').then(r=>r.update()).catch(()=>{})};
 ask();addEventListener('online',()=>{asked=0;ask()});document.addEventListener('visibilitychange',()=>{if(!document.hidden)ask()});
 sw.ready.then(()=>{$('ready').textContent='Pronto para jogar sem internet';navigator.storage?.persist?.().catch(()=>{})})}
}
