F='/home/claude/palavras-de-portugal/game.js';t=open(F,encoding='utf8').read()
a=t.index("$('plate').addEventListener('pointermove',e=>{");b=t.index("$('plate').addEventListener('pointerup',up);")
t=t[:a]+"""/* With 8 letters or more, a straight swipe to a letter passes close to the one in between. So a letter counts when the finger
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
"""+t[b:]
open(F,'w',encoding='utf8').write(t)
