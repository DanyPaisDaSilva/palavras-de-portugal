/* Made by tools/build.py: change tools/sw.template.js, not this file.
   Keeps the whole game on the phone, so it works without internet.

   Every file has a fingerprint made from its content, and is stored under that fingerprint. So a new version
   - downloads only the files that changed,
   - continues where it stopped when the connection drops,
   - starts only when every file is there and correct. Until then the old version keeps working.
   The page starts it: it shows the loading screen, says 'go' and loads again. Pages from before that existed can't, so they are loaded again from here. */
const FILES = __FILES__;
const CACHE = 'palavras-de-portugal-files';
const key = f => new URL(f + '?v=' + FILES[f], self.registration.scope).href;
const print = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].slice(0, 8).map(x => x.toString(16).padStart(2, '0')).join('');

async function get(c, f) {
  if (await c.match(key(f))) return;
  const r = await fetch(new Request(f, { cache: 'reload' }));
  if (!r.ok) throw new Error(f + ' ' + r.status);
  const b = await r.arrayBuffer();
  // a web server can hand out an old copy for a few minutes after an update
  if (await print(b) !== FILES[f]) throw new Error(f + ' is not the expected version yet');
  try { await c.put(key(f), new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') || '' } })); } catch (x) { throw Object.assign(new Error('the phone refuses to store files'), { refused: true }); }
}

// the loading screen shows how far the download is
const tell = async m => { for (const w of await self.clients.matchAll({ type: 'window', includeUncontrolled: true })) w.postMessage(m); };

self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE).catch(async () => { await tell({ full: true }); throw new Error('no offline storage'); }), missing = [];
  for (const f of Object.keys(FILES)) if (!(await c.match(key(f)))) missing.push(f);
  // the bar of an update counts only what is new, the bar of a first download goes on where it stopped
  let done = self.registration.active ? 0 : Object.keys(FILES).length - missing.length; const all = done + missing.length;
  // one after the other, the game first and then the pictures: what has arrived stays, even if the rest fails
  for (const f of missing) {
    try { await get(c, f); } catch (x) { if (x.refused) await tell({ full: true }); throw x; }
    await tell({ done: ++done, all });
  }
  // open pages that don't answer are older than the loading screen for updates
  if (!self.registration.active || !('navigate' in WindowClient.prototype)) return;
  const pages = await self.clients.matchAll({ type: 'window', includeUncontrolled: true }), knows = await Promise.all(pages.map(w => new Promise(ok => {
    const m = new MessageChannel(); m.port1.onmessage = () => ok(true); setTimeout(ok, 1500, false); w.postMessage({ who: 1 }, [m.port2]);
  })));
  if (pages.length && !knows.includes(true)) { older = pages; await self.skipWaiting(); }
})()));
let older = [];
self.addEventListener('message', e => { if (e.data === 'go') self.skipWaiting(); });

self.addEventListener('activate', e => e.waitUntil((async () => {
  const keep = new Set(Object.keys(FILES).map(key)), c = await caches.open(CACHE);
  for (const q of await c.keys()) if (!keep.has(q.url)) await c.delete(q);
  for (const k of await caches.keys()) if (k.startsWith('palavras-de-portugal-') && k !== CACHE) await caches.delete(k);
  await self.clients.claim();
  for (const w of older) w.navigate(w.url).catch(() => {});      // not awaited: a page can only load when this is over
})()));

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url), home = new URL(self.registration.scope);
  if (e.request.method !== 'GET' || u.origin !== home.origin || !u.pathname.startsWith(home.pathname)) return;
  let f = decodeURIComponent(u.pathname.slice(home.pathname.length));
  if (!f || (e.request.mode === 'navigate' && !FILES[f])) f = 'index.html';
  if (!FILES[f]) return;
  e.respondWith(caches.open(CACHE).then(c => c.match(key(f))).then(hit => hit || fetch(e.request)));
});
