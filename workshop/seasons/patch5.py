F='/home/claude/palavras-de-portugal/game.js';t=open(F,encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("let quiet=0;const once=f=>function(e){const t=Date.now();if(t<quiet)return;quiet=t+400;return f.call(this,e)};","let quiet=0,still_=0;const once=f=>function(e){const t=Date.now();if(t<quiet)return;quiet=still_=t+400;return f.call(this,e)};")
r("if(phase!=='words'||pid!==null||allFound()||e.target.closest('#ok'))return;","if(phase!=='words'||pid!==null||allFound()||Date.now()<still_||e.target.closest('#ok'))return;")
# the game starts after the loading screen is known
a=t.index("const go=d=>{start(d);ro.observe(app)}");b=t.index("\n",a)+1;line=t[a:b];t=t[:a]+t[b:]
assert t.rstrip().endswith("}");k=t.rstrip().rindex("}");t=t[:k]+line+"}\n"
# labels: a row with fewer pieces gives its words more room, so the longest one (last row) fits at 18 pixels
r("sx:p=>{const[q,i]=row(p);return ox+12+cw*(i+.5+(4-inRow(q))/2)}","sx:p=>{const[q,i]=row(p),c=room_(q);return ox+W/2+c*(i+.5-inRow(q)/2)}")
r("cw=(W-24)/4;\n","cw=(W-24)/4,room_=q=>Math.min((W-16)/inRow(q),cw*1.3);\n")
r("for(const p of pcs){p.l.style.cssText=`left:${G.sx(p)-cw/2}px;width:${cw}px;top:${G.sy(p)+3*t+2}px`;","for(const p of pcs){const c=room_(row(p)[0]);p.l.style.cssText=`left:${G.sx(p)-c/2}px;width:${c}px;top:${G.sy(p)+3*t+2}px`;")
open(F,'w',encoding='utf8').write(t)
F='/home/claude/palavras-de-portugal/tools/sw.template.js';t=open(F,encoding='utf8').read()
r("  await c.put(key(f), new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') || '' } }));","  try { await c.put(key(f), new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') || '' } })); } catch (x) { throw Object.assign(new Error('the phone refuses to store files'), { refused: true }); }")
r("""  const c = await caches.open(CACHE), all = Object.keys(FILES).length; let done = 0;""","""  const c = await caches.open(CACHE).catch(async () => { await tell({ full: true }); throw new Error('no offline storage'); }), all = Object.keys(FILES).length; let done = 0;""")
r("catch (x) { if (x.name === 'QuotaExceededError') await tell({ full: true }); throw x; }","catch (x) { if (x.refused) await tell({ full: true }); throw x; }")
open(F,'w',encoding='utf8').write(t)
F='/home/claude/palavras-de-portugal/style.css';t=open(F,encoding='utf8').read()
r(".new{pointer-events:none}",".card .sign.small{left:auto;right:2px;top:-4px;height:auto;width:34px;transform:none}.card img~b{top:auto;bottom:8px;transform:translate(-50%,0)}\n.new{pointer-events:none}")
open(F,'w',encoding='utf8').write(t)
