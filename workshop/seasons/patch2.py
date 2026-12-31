p='/home/claude/palavras-de-portugal/game.js';g=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global g
    assert g.count(a)==n,(g.count(a),a[:140]);g=g.replace(a,b)
def cut(a,b,new):
    global g
    i=g.index(a);j=g.index(b,i);g=g[:i]+new+g[j:]
r("/* the map: Portugal, then a district with its six levels, then one picture */","/* the map of a season: Portugal, then a district with its levels, then one picture */")
cut("const place_=i=>","const tint=","""const place_=i=>W.stops[STOPS[i].id],done=i=>!!place_(i)?.done,nowAt=()=>STOPS.indexOf(STOP);
const whole=q=>q.placed.length>0&&q.placed.length===q.found.length,playing=q=>!!q&&!whole(q)&&(q.found.length>0||q.bonus.length>0);
/* seasons: online when they have levels, open when every level of the one before is finished. Once open, always open */
const isOpen=z=>z===SEASONS[0]||W.opened.includes(z.id),ahead=z=>list(z).find(i=>!done(i))??-1;
function unlock(){for(let k=1;k<SEASONS.length;k++)if(list(SEASONS[k]).length&&!isOpen(SEASONS[k])&&isOpen(SEASONS[k-1])&&list(SEASONS[k-1]).every(done))W.opened.push(SEASONS[k].id)}
/* a new level to somebody who had finished the level it replaces, or had already passed the place of an extra one */
function mark(i){const s=STOPS[i];if(done(i))return false;if(s.replaces)return!!W.stops[s.replaces]?.done;if(!s.extra)return false;
 const a=list(of(s.season));return a.slice(a.indexOf(i)+1).some(done)||a.every(j=>done(j)||STOPS[j].extra)}
const marks=z=>list(z).filter(mark),open_=i=>{const z=of(STOPS[i].season);return isOpen(z)&&(done(i)||i===ahead(z)||mark(i))};
/* where Continuar leads: the puzzle she played last if it is half done, the next level of the newest season, a level in an earlier season, any other half-done puzzle */
function target(z){const pool=z?[z]:SEASONS.filter(isOpen).reverse();if(playing(S)&&pool.includes(Z))return nowAt();
 for(const q of pool){const i=ahead(q);if(i>=0)return i}
 return pool.flatMap(list).find(i=>playing(place_(i)))??-1}
const play=i=>{view();if(i!==nowAt()||phase==='end')enter(i);else{theme(Z);greet(500);first()}idle=Date.now()};
const PAINT=['#1f5fc4','#1f9a55','#d9562b','#8a4fb5'],dist=id=>DISTRICTS.find(d=>d.id===id),goal=()=>STOPS[ahead(M)]?.district,
 here=id=>list(M).filter(i=>STOPS[i].district===id),size=id=>here(id).length,pics=id=>here(id).filter(done).length;
""")
r("const view=v=>{$('map').className","const view=v=>{$('home').classList.remove('open');$('map').className")
r("const state=(id,now=goal())=>id===now?'now':pics(id)>=SIX?'full'","const state=(id,now=goal())=>id===now?'now':pics(id)>=size(id)?'full'")
r("""/* a district by its state""","""/* the sign of a new level: a small tile with an exclamation mark */
const SIGN='<g stroke-linejoin="round"><rect x="-19" y="-19" width="38" height="38" rx="6" fill="#fff" stroke="#12357f" stroke-width="4"/><path d="M-17-17h9a9 9 0 0 1-9 9zM17-17v9a9 9 0 0 1-9-9zM17 17h-9a9 9 0 0 1 9-9zM-17 17v-9a9 9 0 0 1 9 9z" fill="#9dbdf2"/><path d="M-3.600-12h7.200l-1.400 14h-4.400z" fill="#d0342c"/><circle cy="8" r="3.600" fill="#d0342c"/></g>',signed=css=>`<svg class="sign" viewBox="-22 -22 44 44" aria-hidden="true" style="${css}">${SIGN}</svg>`;
/* a district by its state""")
r("""const s=state(k,now),n=pics(k);
  land+=""","""const s=state(k,now),n=pics(k),SIX=size(k);
  land+=""")
r("const names=[];for(","const names=[],news=new Set(marks(M).map(i=>STOPS[i].district));for(")
r("names.push({box:[v.x-w/2,y-ws.length*7*u,v.x+w/2,y+ws.length*7*u],html:","names.push({k,x:v.x,y,w,h:ws.length*14*u,box:[v.x-w/2,y-ws.length*7*u,v.x+w/2,y+ws.length*7*u],html:")
r("const v=MAP.districts[now];if(v){const l=17*u,w=","const v=MAP.districts[now];let fb=null;if(v){const SIX=size(now),l=17*u,w=Math.max(SIX*l*.62+l*1.1,")
r("Math.max(SIX*l*.62+l*1.1,Math.max(dist(now).name.length*l*.56+l*1.3,l*5.2),h=l*2.35","Math.max(SIX*l*.62+l*1.1,dist(now).name.length*l*.56+l*1.3,l*5.2),h=l*2.35")
r("for(let i=names.length-1;i>=0;i--)if(hit(names[i].box,at.y))names.splice(i,1);","fb=[x-w/2,at.y,x+w/2,at.y+h];for(let i=names.length-1;i>=0;i--)if(hit(names[i].box,at.y))names[i].gone=true;")
r("(i-2.5)*l*.62","(i-(SIX-1)/2)*l*.62")
r("$('pt').innerHTML=`<path d=\"${MAP.spain}\" class=\"spain\"/>${WAVES}${BOAT}${ROSE}${land}${names.map(q=>q.html).join('')}${flag}`}","""/* the sign stands beside the name, where it covers least */
 let signs='';const a=13*u,taken=[];for(const q of names)if(news.has(q.k)&&q.k!==now){
  const cover=(b,c,w=1)=>Math.max(0,Math.min(b[2],c[2])-Math.max(b[0],c[0]))*Math.max(0,Math.min(b[3],c[3])-Math.max(b[1],c[1]))*w;
  const best=[[0,-q.h/2-a],[-q.w/2-a,0],[q.w/2+a,0],[0,q.h/2+a]].map(([dx,dy],i)=>{const x=Math.max(a,Math.min(MAP.w-a,q.x+dx)),y=q.y+dy,b=[x-a,y-a,x+a,y+a];
   return{x,y,b,c:names.reduce((s,m)=>s+(m.gone?0:cover(b,m.box)),0)+taken.reduce((s,m)=>s+cover(b,m,2),0)+(fb?cover(b,fb,3):0)+i*.001}}).sort((m,o)=>m.c-o.c)[0];
  taken.push(best.b);signs+=`<g class="new" transform="translate(${best.x} ${best.y}) scale(${a/21})">${SIGN}</g>`}
 $('pt').innerHTML=`<path d="${MAP.spain}" class="spain"/>${WAVES}${BOAT}${ROSE}${land}${names.map(q=>q.gone?'':q.html).join('')}${signs}${flag}`}""")
cut("function openMap(from=null){","/* a district is finished: it fills","""const waiting_=()=>{const k=marks(M).length;return k?`Tens ${k} ${k>1?'imagens novas':'imagem nova'} para descobrir`:''};
/* from: the district she has just finished a level in. over: that was the last level of the season */
let over=false;
function openMap(z=M,from=null){stopDemo();M=z;theme(M);const i=target(M),d=dist(goal());over=!!from&&ahead(M)<0;view('all');$('mh').textContent=M.name;$('back').textContent='Início';drawMap(from||undefined);
 $('cont').classList.toggle('off',i<0&&!over);$('cont').textContent=label_();tell(waiting_()||(d?`Estás ${d.at}`:'Percorreste Portugal inteiro!'));if(from)arrive(from,d)}
const label_=()=>!Object.values(W.stops).some(q=>q.done||q.found?.length||q.bonus?.length)?'Começar':'Continuar';
""")
r("const all=pics(from)>=SIX,v=MAP","const all=pics(from)>=size(from),v=MAP")
r("if(all)setTimeout(()=>still()&&tell(`Próxima paragem: ${next.name}`),1500)}","if(all)setTimeout(()=>still()&&tell(waiting_()||`Próxima paragem: ${next.name}`),1500)}")
r("tell(all?dist(from).done:next?`Próxima paragem: ${next.name}`:'Percorreste Portugal inteiro!');","tell(all?dist(from).done:next?waiting_()||`Próxima paragem: ${next.name}`:'Percorreste Portugal inteiro!');")
cut("function openDistrict(id){","const pick=id","""function openDistrict(id,z=M){shown=id;M=z;theme(M);$('mh').textContent=dist(id).name;$('back').textContent='Voltar';const a=here(id),next=ahead(M);$('grid').className='n'+Math.min(9,Math.max(6,a.length));
 $('grid').innerHTML=a.map(i=>{const s=STOPS[i];
  return done(i)?`<button class="card" data-i="${i}"><span><img src="${s.picture}" alt=""></span>${s.name}</button>`:i===next?`<button class="card now" data-go="${i}"><span>${BLANK}<b>Continuar</b></span>${s.name}</button>`:mark(i)?`<button class="card" data-go="${i}"><span>${BLANK}${signed('')}</span>${s.name}</button>`:`<div class="card shut"><span>${BLANK}</span>Ainda por descobrir</div>`}).join('');view('dist')}
""")
r("if(c.dataset.go){view();if(+c.dataset.go!==nowAt()||phase==='end')enter(+c.dataset.go);idle=Date.now();return}","if(c.dataset.go){play(+c.dataset.go);return}")
cut("$('cont').onclick=","$('back').onclick","$('cont').onclick=()=>{wake();ping(n(7),0,.12);const i=target(M);if(over||i<0){openHome();return}play(i)};\n")
r("$('bMap').onclick=()=>{wake();ping(n(4),0,.1);openMap()};","$('bMap').onclick=()=>{wake();ping(n(4),0,.1);openMap(Z)};")
r("if($('map').classList.contains('one'))openDistrict(shown);else openMap()};","const m=$('map').classList;if(m.contains('one'))openDistrict(shown);else if(m.contains('dist'))openMap();else openHome()};")
r("$('again').onclick=()=>{view();const q=place_(look);if(!playing(q))W.stops[STOPS[look].id]=NEW(1-q.set,true);if(look!==nowAt()||!playing(q))enter(look);idle=Date.now()};","$('again').onclick=()=>{const q=place_(look);if(!playing(q)){W.stops[STOPS[look].id]=NEW(1-q.set,true);view();enter(look);idle=Date.now()}else play(look)};")
cut("/* onwards: straight to the next level","/* a copy of the progress","""/* onwards: after a replay back to the pictures of that district. Else straight to the next level, or by way of the map when it is in another district */
$('next').onclick=()=>{wake();ping(n(7),0,.12);if(S.re){openDistrict(STOP.district,Z);return}
 const i=ahead(Z),from=STOP.district;if(i>=0&&STOPS[i].district===from)enter(i);else openMap(Z,from)};

/* the home screen: one big button and the four seasons */
const LOCK='<i class="lk"><svg viewBox="0 0 60 66" aria-hidden="true"><path class="bow" d="M16 30V20a14 14 0 0 1 28 0v10" fill="none" stroke="#12357f" stroke-width="7" stroke-linecap="round"/><rect x="7" y="29" width="46" height="34" rx="9" fill="#f4b41a" stroke="#12357f" stroke-width="4"/><circle cx="30" cy="43" r="5" fill="#12357f"/><path d="M30 45v9" stroke="#12357f" stroke-width="5" stroke-linecap="round"/></svg></i>',
 ICON={verao:'<g stroke-linecap="round"><circle cx="40" cy="40" r="15" fill="#fff"/><path d="M40 8v8M40 64v8M8 40h8M64 40h8M17 17l6 6M57 57l6 6M63 17l-6 6M23 57l-6 6"/></g>',outono:'<path d="M40 72V40M40 60C16 60 12 38 16 16C38 18 46 34 40 60ZM40 52C58 54 68 42 68 26C50 26 40 36 40 52Z" fill="#fff" stroke-linejoin="round" stroke-linecap="round"/>',
  inverno:'<path d="M12 44a28 28 0 0 1 56 0z" fill="#fff"/><path d="M40 16v-6M40 44v20a7 7 0 0 1-14 0" fill="none" stroke-linecap="round"/>',primavera:'<g fill="#fff"><circle cx="40" cy="22" r="13"/><circle cx="57" cy="35" r="13"/><circle cx="51" cy="55" r="13"/><circle cx="29" cy="55" r="13"/><circle cx="23" cy="35" r="13"/></g><circle cx="40" cy="41" r="10" fill="#f4b41a"/>'};
let opening=0;const note=t=>{$('line_').textContent=t};
/* the picture of a season: the finished one furthest along its route, or a covered tile, so nothing is given away */
const face=z=>{const i=list(z).filter(done).pop();return i===undefined?`<span>${BLANK}</span>`:`<span><img src="${STOPS[i].picture}" alt=""></span>`};
const lockText=(z,k)=>list(z).length?`Depois d${SEASONS[k-1].article} ${SEASONS[k-1].name.toLowerCase()}`:'Em breve';
function drawHome(shut=null){const i=target(),z=i>=0?of(STOPS[i].season):SEASONS.filter(isOpen).pop();theme(z);$('hg').innerHTML=galo(z.id).replace(/#e4dcc6/g,()=>GALO[drawHome.k++%5],drawHome.k=0);
 $('play').classList.toggle('off',i<0);if(i>=0)$('play').innerHTML=`${label_()}<small>${z.name}, ${STOPS[i].name}</small>`;
 $('cards').innerHTML=SEASONS.map((q,k)=>{const a=list(q);
  if(a.length&&isOpen(q)&&q!==shut)return`<button class="season${q===z&&i>=0?' now':''}" data-z="${k}">${face(q)}<p>${q.name}<small>${a.filter(done).length} de ${a.length}</small></p>${marks(q).length?signed(''):''}</button>`;
  return`<button class="season shut ${q.id}" data-z="${k}"><span><svg class="ic" viewBox="0 0 80 80" fill="none" stroke="#12357f" stroke-width="5" aria-hidden="true">${ICON[q.id]}</svg>${LOCK}</span><p>${q.name}<small>${lockText(q,k)}</small></p></button>`}).join('')}
async function openHome(){stopDemo();over=false;const z=SEASONS.find(q=>W.opened.includes(q.id)&&!W.seen.includes(q.id)),me=++opening;view();
 if(z)enter(list(z)[0]);                                  // a season that has just opened starts with its first level
 const news=SEASONS.filter(isOpen).map(q=>[q,marks(q)]).find(([,a])=>a.some(i=>!W.told.includes(STOPS[i].id)));
 note('');drawHome(z);$('home').classList.add('open');
 if(z){W.seen.push(z.id);save();await wait(calm?100:700);if(me!==opening||!open('home'))return;const c=$('cards').children[SEASONS.indexOf(z)],l=c.querySelector('.lk');
  [0,4,7].forEach((d,i)=>ping(n(d+2),i*.12,.13,.7));buzz(20);await Promise.all([anim(l.querySelector('.bow'),[{transform:'none'},{transform:'translate(44px,30px) rotate(38deg) translate(-44px,-30px)'}],{duration:380,easing:'ease-out',fill:'forwards'}),anim(l,[{scale:1},{scale:1.150,offset:.5},{scale:1.150,opacity:1,offset:.7},{scale:1.300,opacity:0}],{duration:900,fill:'forwards'})]);
  if(me!==opening||!open('home'))return;drawHome();note(`${the(z,1)} chegou!`)}
 else if(news){const[q,a]=news;note(`${the(q,1)} tem ${a.length} ${a.length>1?'imagens novas':'imagem nova'}!`);W.told.push(...a.map(i=>STOPS[i].id).filter(i=>!W.told.includes(i)));save()}}
$('play').onclick=()=>{wake();ping(n(7),0,.12);const i=target();if(i>=0)play(i)};
$('cards').onclick=e=>{const c=e.target.closest('button');if(!c)return;wake();const k=+c.dataset.z,z=SEASONS[k];
 if(list(z).length&&isOpen(z)){ping(n(5),0,.1);openMap(z);return}ping(196,0,.06,.2);note(list(z).length?`Termina ${the(SEASONS[k-1])} primeiro`:'Em breve')};

""")
r("$('bSound').setAttribute('aria-label',W.sound?'Desligar o som':'Ligar o som')}","for(const b of ['bSound','hSound'])$(b).setAttribute('aria-label',W.sound?'Desligar o som':'Ligar o som')}")
r("$('bSound').onclick=()=>{","$('bSound').onclick=$('hSound').onclick=()=>{")
r("STOP=STOPS[i];W.cur=STOP.id;if(!W.here||i===ahead())W.here=goal()||W.here||null;for(","STOP=STOPS[i];W.cur=STOP.id;season(of(STOP.season));M=Z;for(")
r("S.hints=Math.max(0,S.hints|0);delete S.miss;","S.hints=Math.max(0,S.hints|0);delete S.miss;if(S.done&&!whole(S))S.re=true;      // a finished level that is played again\n ")
r("if(phase==='words'&&W.tail>=TAIL){W.tail=0;S.hints++;","if(phase==='words'&&W.tail>=TAIL){W.tail-=TAIL;S.hints++;")
r("/* a tail left full by an older version of the game */","/* a tail that is already full, because this season needs fewer feathers */")
cut("function start(d){","const ro=","""function start(d){
 const w=d?.stops?newer(d):load();
 W={...START(),...(w||{})};if(typeof W.cur==='number')W.cur=['bucaco','luso','coimbra'][W.cur];W.stops=W.stops||{};W.tail=Math.max(0,W.tail|0);S=NEW();unlock();
 let i=STOPS.findIndex(q=>q.id===W.cur);if(i<0||!open_(i))i=Math.max(0,target());
 mute();enter(i);openHome();                                                             // the game opens on the home screen
}
""")
r("if(c.game===KEY&&sum(c.data)===c.sum)d=JSON.parse(c.data)}catch{}","if(c.game===KEY&&sum(c.data)===c.sum)d=JSON.parse(c.data)}catch{}")
r("view();start(d);save();return}","start(d);save();return}")
open(p,'w',encoding='utf8').write(g);print(len(g))
