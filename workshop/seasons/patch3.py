p='/home/claude/palavras-de-portugal/'
g=open(p+'game.js',encoding='utf8').read()
i=g.index("/* offline: sw.js keeps every file on the phone");g=g[:i]+'''/* the loading screen: only the first time, while sw.js stores the game on the phone. His feathers follow the bar */
const loader={on:false,part:0,again:0,
 show(){if(this.on)return;this.on=true;$('lg').innerHTML=galo('');$('load').classList.add('open');this.step(0);this.words();
  this.again=setInterval(()=>{this.words();sw_()},5000)},                                 // a download that stopped goes on by itself
 step(q){this.part=Math.max(this.part,q);$('lb').firstChild.style.transform=`scaleX(${this.part})`;$('lg').querySelectorAll('.fe path').forEach((f,i)=>f.setAttribute('fill',i<Math.floor(this.part*TAIL+.001)?GALO[i%5]:'#e4dcc6'))},
 words(){const off=navigator.onLine===false;$('lt').textContent=off?'Sem internet':'A preparar o teu jogo';$('ls').innerHTML=off?'Continua assim que houver ligação.':'Só demora da primeira vez.<br>Deixa o jogo aberto.'},
 async hide(full){clearInterval(this.again);if(!this.on)return;if(full){this.step(1);await wait(calm?100:500)}await anim($('load'),[{opacity:1},{opacity:0}],{duration:300});this.on=false;$('load').classList.remove('open')}};
/* offline: sw.js keeps every file on the phone (websites only, not inside Claude) */
let sw_=()=>{};
if('serviceWorker' in navigator&&location.protocol.startsWith('http')&&window.top===window){const sw=navigator.serviceWorker;let asked=0;
 /* asking again continues a download that stopped, and finds a new version */
 sw_=()=>sw.register('sw.js').then(r=>{if(!r.installing&&!r.waiting)return r.update()}).catch(e=>{if(e.name==='SecurityError'||e.name==='NotSupportedError')loader.hide()});
 const ask=()=>{if(Date.now()-asked<6e4)return;asked=Date.now();sw_()};
 if(!sw.controller){loader.show();sw.getRegistration().then(r=>{if(r?.active)loader.hide()}).catch(()=>loader.hide())}
 sw.addEventListener('message',e=>{const d=e.data||{};if(d.full)loader.hide();else if(d.all)loader.step(d.done/d.all)});
 ask();for(const e of ['online','offline'])addEventListener(e,()=>{loader.words();if(e==='online'){asked=0;ask()}});document.addEventListener('visibilitychange',()=>{if(!document.hidden)ask()});
 sw.ready.then(()=>{loader.hide(true);$('ready').textContent='Pronto para jogar sem internet';navigator.storage?.persist?.().catch(()=>{})})}
}
'''
open(p+'game.js','w',encoding='utf8').write(g)
s=open(p+'tools/sw.template.js',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
r("self.addEventListener('install', e => e.waitUntil((async () => {\n  const c = await caches.open(CACHE);","""// the loading screen shows how far the first download is
const tell = async m => { for (const w of await self.clients.matchAll({ type: 'window', includeUncontrolled: true })) w.postMessage(m); };

self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE), all = Object.keys(FILES).length; let done = 0;""")
r("  for (const f of Object.keys(FILES)) await get(c, f);","""  for (const f of Object.keys(FILES)) {
    try { await get(c, f); } catch (x) { if (x.name === 'QuotaExceededError') await tell({ full: true }); throw x; }
    await tell({ done: ++done, all });
  }""")
open(p+'tools/sw.template.js','w',encoding='utf8').write(s)
