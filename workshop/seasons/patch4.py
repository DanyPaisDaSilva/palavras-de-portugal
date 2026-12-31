import re
F='/home/claude/palavras-de-portugal/game.js';t=open(F,encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# --- the record: when a puzzle was last played, old tails, hints of puzzles that were only opened
r("""   v: the format. tail: coloured feathers. opened, seen: seasons that have opened, and openings she has watched. told: new levels she has read about */""",
"""   v: the format. tail: coloured feathers. opened, seen: seasons that have opened, and openings she has watched. told: new levels she has read about
   turns: counts every word and piece. Each puzzle remembers in "at" when it was last played, so Continuar finds the last one */""")
r("opened:[],seen:[],told:[]});","opened:[],seen:[],told:[],turns:0});")
r("""/* format 2 and older counted 9 letters in the rooster's tail. Now two letters are one feather */
const newer=d=>{if((d.v||0)<3){d.tail=(d.tail|0)>>1;d.v=3}return d};""",
"""/* format 2 and older counted 9 letters in the rooster's tail: now two letters are one feather, and a full tail stays full.
   They also began a puzzle with 3 hints: one that was only opened begins with 2 now. This happens once, because the record says v: 3 afterwards */
const newer=d=>{if((d.v||0)<3){const k=d.tail|0;d.tail=k>8?SEASONS[0].feathers:k>>1;d.v=3;
  for(const q of Object.values(d.stops||{}))if(q&&!q.found?.length&&!q.bonus?.length&&!q.tips?.length&&!q.tip)q.hints=HINTS;
  const c=d.stops?.[d.cur];if(c&&playing(c)){d.turns=1;c.at=1}}
 return d};""")
r("return{v:3,tail:(o.tail|0)>>1,sound:o.sound","return newer({v:1,cur:'bucaco',tail:o.tail,sound:o.sound")
r("tip:o.tip,tips:[]}}}}catch{}","tip:o.tip,tips:[]}}})}catch{}")
# whole/playing have to be known before the first load: function declarations
r("const whole=q=>q.placed.length>0&&q.placed.length===q.found.length,playing=q=>!!q&&!whole(q)&&(q.found.length>0||q.bonus.length>0);",
"""/* half done: at least one word found, and the picture not finished */
function whole(q){return!!q.placed?.length&&q.placed.length===q.found.length}
function playing(q){return!!q&&!whole(q)&&(q.found?.length>0||q.bonus?.length>0)}
const touch=()=>{S.at=W.turns=(W.turns|0)+1};""")
r("W.tail=0;S.hints++;plan.push(['hint',S.hints])}}\n S.bonus.push(w);save();","W.tail=0;S.hints++;plan.push(['hint',S.hints])}}\n S.bonus.push(w);touch();save();")
r("p.word=w;S.found.push([p.i,w]);save();help();","p.word=w;S.found.push([p.i,w]);touch();save();help();")
r("S.placed.push(p.i);warm(1);","S.placed.push(p.i);touch();warm(1);")
# --- hints: the fewest letters first, then the shorter word
r("return S.tips.filter(more).sort((a,b)=>a[2]-b[2])[0]||null};","return S.tips.filter(more).sort((a,b)=>a[2]-b[2]||a[1].length-b[1].length||a[0]-b[0])[0]||null};")
r("/* every missing word has a hint: go on with the one that shows the fewest letters */","/* every missing word has a hint: go on with the one that shows the fewest letters, shorter words first */")
# --- where Continuar leads
a=t.index("/* where Continuar leads:");b=t.index("const play=i=>{")
t=t[:a]+"""/* where Continuar leads: the puzzle she played last if it is half done, the next level of the newest season, a new level in an earlier season, any other half-done puzzle (the latest first) */
const latest=()=>STOPS.map((_,i)=>i).filter(i=>place_(i)?.at).sort((a,b)=>place_(b).at-place_(a).at);
function lead(z){const pool=z?[z]:SEASONS.filter(isOpen).reverse(),inside=i=>pool.includes(of(STOPS[i].season)),l=latest();
 if(l.length&&playing(place_(l[0]))&&inside(l[0]))return l[0];
 for(const q of pool){const i=ahead(q);if(i>=0)return i}
 return l.find(i=>playing(place_(i))&&inside(i))??pool.flatMap(list).find(i=>playing(place_(i)))??-1}
"""+t[b:]
r("open_=i=>{const z=of(STOPS[i].season);return isOpen(z)&&(done(i)||i===ahead(z)||mark(i))};","open_=i=>{const z=of(STOPS[i].season);return isOpen(z)&&(done(i)||i===ahead(z)||mark(i)||playing(place_(i)))};")
# --- the map: the district that Continuar leads to glows
r("goal=()=>STOPS[ahead(M)]?.district,","goal=()=>STOPS[lead(M)]?.district,")
r("const state=(id,now=goal())=>id===now?'now':pics(id)>=size(id)?'full':pics(id)?'part':'shut';","const state=(id,now=goal())=>id===now?'now':pics(id)>=size(id)?'full':pics(id)?'part':'shut';\n/* a district opens when it glows, has a finished picture, or has a level that can be played */\nconst can=(id,now=goal())=>state(id,now)!=='shut'||here(id).some(open_);")
r("""${s==='shut'?'':`role="button" tabindex="0" aria-label="${dist(k).name}, ${n} de ${SIX}"`}""","""${can(k,now)?`role="button" tabindex="0" aria-label="${dist(k).name}, ${n} de ${SIX}"`:''}""")
r("const pick=id=>{if(!id)return;if(state(id)==='shut'){","const pick=id=>{if(!id)return;if(!can(id,over?null:goal())){")
r("$('cont').classList.toggle('off',i<0&&!over);$('cont').textContent=label_();tell(waiting_()||(d?`Estás ${d.at}`:'Percorreste Portugal inteiro!'));if(from)arrive(from,d)}",
  "$('cont').classList.toggle('off',i<0&&!over);$('cont').textContent=label_();tell(waiting_()||(i>=0&&!over?`Estás ${d.at}`:'Percorreste Portugal inteiro!'));if(from)arrive(from,over?null:d)}")
r("function openMap(z=M,from=null){stopDemo();M=z;theme(M);const i=lead(M),d=dist(goal());over=!!from&&ahead(M)<0;","function openMap(z=M,from=null){stopDemo();M=z;theme(M);const i=lead(M),d=dist(goal());over=!!from&&ahead(M)<0;")
# arrive: the district is complete, then the next stop, then how many new pictures wait
a=t.index("/* a district is finished: it fills with colour");b=t.index("let shown=null,look=0;")
t=t[:a]+"""/* a district is finished: it fills with colour, then the next one starts to glow. The line says so, names the next stop, and ends with the new pictures that wait */
async function arrive(from,next){const all=pics(from)>=size(from),v=MAP.districts[from],me=arrive.id=(arrive.id||0)+1,still=()=>me===arrive.id&&$('map').classList.contains('all'),stop=next?`Próxima paragem: ${next.name}`:'Percorreste Portugal inteiro!';
 tell(all?dist(from).done:stop);await wait(calm?200:650);if(!still())return;
 drawMap(null);const p=$('pt').querySelector(`[data-d="${from}"]`);[0,2,4,7,9].forEach((d,i)=>ping(n(d+2),i*.1,.13,.9));buzz(20);
 if(p){anim(p,[{fillOpacity:.15},{fillOpacity:1}],{duration:700});const r=$('pt').getScreenCTM(),a=app.getBoundingClientRect(),q=new DOMPoint(v.x,v.y).matrixTransform(r);for(let i=0;i<(all?3:1);i++)setTimeout(()=>still()&&sparks(q.x-a.left,q.y-a.top,14,90),i*240)}
 if(next){await wait(calm?200:1100);if(!still())return;drawMap();ping(n(9),0,.12,.6)}
 if(all){await wait(next?1500:1900);if(!still())return;tell(stop)}
 if(next&&waiting_()){await wait(2600);if(still())tell(waiting_())}}
"""+t[b:]
r("function drawMap(now=goal()){","function drawMap(now=over?null:goal()){")
# --- a district: Continuar on the level it leads to and on every half-done one
a=t.index("function openDistrict(id,z=M){");b=t.index("const pick=id=>")
t=t[:a]+"""function openDistrict(id,z=M){shown=id;M=z;theme(M);$('mh').textContent=dist(id).name;$('back').textContent='Voltar';const a=here(id),to=lead(M);$('grid').className='n'+Math.min(9,Math.max(6,a.length));
 $('grid').innerHTML=a.map(i=>{const s=STOPS[i],go=i===to||playing(place_(i)),b=go?'<b>Continuar</b>':'';
  return done(i)?`<button class="card${go?' now':''}" data-i="${i}"><span><img src="${s.picture}" alt="">${b}</span>${s.name}</button>`:open_(i)?`<button class="card${go?' now':''}" data-go="${i}"><span>${BLANK}${b}${mark(i)?signed(go?'small':''):''}</span>${s.name}</button>`:`<div class="card shut"><span>${BLANK}</span>Ainda por descobrir</div>`}).join('');view('dist')}
"""+t[b:]
r("signed=css=>`<svg class=\"sign\" viewBox=\"-22 -22 44 44\" aria-hidden=\"true\" style=\"${css}\">${SIGN}</svg>`;","signed=c=>`<svg class=\"sign ${c}\" viewBox=\"-22 -22 44 44\" aria-hidden=\"true\">${SIGN}</svg>`;")
# --- the rooster: feathers and outfit of any season
r("const angle=i=>-14+124*i/(TAIL-1),","const angle=(i,of=TAIL)=>-14+124*i/(of-1),")
r("const wide=()=>Math.min(1.5,(9/TAIL)**.75).toFixed(3);","const wide=k=>Math.min(1.5,(9/k)**.75).toFixed(3);")
r("const galo=(wear=Z.id)=>`<svg","const galo=(z=Z,wear=z.id)=>`<svg")
r("${Array.from({length:TAIL},(_,i)=>`<g class=\"fe\" style=\"transform:${at(214,160,angle(i))}\"><path transform=\"scale(${wide()} 1.020)\"","${Array.from({length:z.feathers},(_,i)=>`<g class=\"fe\" style=\"transform:${at(214,160,angle(i,z.feathers))}\"><path transform=\"scale(${wide(z.feathers)} 1.020)\"")
r('<circle cx="${4*wide()}" cy="-97"','<circle cx="${4*wide(z.feathers)}" cy="-97"')
r("$('hg').innerHTML=galo(z.id).replace(","$('hg').innerHTML=galo(z).replace(")
r("$('lg').innerHTML=galo('');","$('lg').innerHTML=galo(SEASONS[0],'');")
r("i<Math.floor(this.part*TAIL+.001)?","i<Math.floor(this.part*SEASONS[0].feathers+.001)?")
# --- home: the opening waits for the loading screen; nothing else is opened behind it
r(""" if(z)enter(list(z)[0]);                                  // a season that has just opened starts with its first level
""","")
r("if(z){W.seen.push(z.id);save();await wait(calm?100:700);","if(z){while(loader.on)await wait(100);if(me!==opening)return;W.seen.push(z.id);save();await wait(calm?100:700);")
# --- a quick double tap does its thing once
r("const play=i=>{","/* a quick double tap counts once, also when the first tap brings another button under the finger */\nlet quiet=0;const once=f=>function(e){const t=Date.now();if(t<quiet)return;quiet=t+400;return f.call(this,e)};\nconst play=i=>{")
for q in ("$('bMap').onclick=","$('cont').onclick=","$('back').onclick=","$('again').onclick=","$('next').onclick=","$('play').onclick=","$('cards').onclick=","$('grid').onclick="):
    i=t.index(q);j=t.index("=>{",i);k=j+3;d=1
    while d:
        c=t[k];d+=(c=='{')-(c=='}');k+=1
    t=t[:i]+q+"once("+t[i+len(q):k]+")"+t[k:]
r("$('hint').onclick=()=>{wake();","$('hint').onclick=()=>{if(Date.now()<quiet)return;quiet=Date.now()+350;wake();")
r("$('no').onclick=()=>$('ask').classList.remove('open');\n$('yes').onclick=()=>{$('ask').classList.remove('open');fresh()};","$('no').onclick=()=>{if($('ask').classList.contains('open')){quiet=Date.now()+400;$('ask').classList.remove('open')}};\n$('yes').onclick=()=>{if(!$('ask').classList.contains('open'))return;quiet=Date.now()+400;$('ask').classList.remove('open');fresh()};")
r("$('mix').onclick=()=>{wake();if(pid!==null||phase!=='words')return;","$('mix').onclick=()=>{wake();if(pid!==null||phase!=='words'||Date.now()<quiet)return;")
r("/* where Continuar leads","/* where Continuar leads")
# --- the loading texts, word for word
r("$('lt').textContent=off?'Sem internet':'A preparar o teu jogo';","$('lt').textContent=off?'Sem internet.':'A preparar o teu jogo.';")
open(F,'w',encoding='utf8').write(t)
F='/home/claude/palavras-de-portugal/index.html';t=open(F,encoding='utf8').read()
r('<p id="lt">A preparar o teu jogo</p>','<p id="lt">A preparar o teu jogo.</p>');r('<span id="num">3</span>','<span id="num">2</span>')
open(F,'w',encoding='utf8').write(t)
