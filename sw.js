/* Made by tools/build.py: change tools/sw.template.js, not this file.
   Keeps the whole game on the phone, so it works without internet.

   Every file has a fingerprint made from its content, and is stored under that fingerprint. So a new version
   - downloads only the files that changed,
   - continues where it stopped when the connection drops,
   - starts only when every file is there and correct. Until then the old version keeps working. */
const FILES = {
  "index.html": "9ecc35b0156ba06b",
  "style.css": "9564bb91ae966ab9",
  "map.js": "02ea30b6dd62c373",
  "levels.js": "fc0b3cd9d6572b24",
  "meanings.js": "9fe03cee2885baf1",
  "game.js": "e5960590ffb89b6f",
  "manifest.webmanifest": "d542d233be1d80b2",
  "fonts/baloo-2-latin-600-normal.woff2": "ffc22b431dcb0137",
  "fonts/baloo-2-latin-700-normal.woff2": "8e7ffc9b993aa8ca",
  "fonts/baloo-2-latin-800-normal.woff2": "3e36c57e37bda5b5",
  "icons/icon-180.png": "145cae992b4d467a",
  "icons/icon-192.png": "c402333c47997fee",
  "icons/icon-512.png": "f008ed25049e6610",
  "pictures/bucaco.jpg": "8b58dd9a0884a3ad",
  "pictures/luso.jpg": "f89d28af7529e35e",
  "pictures/leitao.jpg": "6561f69df7247d5a",
  "pictures/ria.jpg": "913dd0f1bb7b658a",
  "pictures/costa-nova.jpg": "9719e5b1e9c1dfa0",
  "pictures/carnaval.jpg": "49d0784f8120ab4f",
  "pictures/figueira.jpg": "fe8bc8f52a42050f",
  "pictures/santa-clara.jpg": "7ae7fce91550f748",
  "pictures/lousa.jpg": "a3e02da848a9e58a",
  "pictures/fado-coimbra.jpg": "5a50de0d6eecb38d",
  "pictures/queima.jpg": "34f1573b31aed4bb",
  "pictures/coimbra.jpg": "9d4f4db10f549d3e",
  "pictures/batalha.jpg": "b6642732d5daa611",
  "pictures/nazare.jpg": "716ac3998ff49131",
  "pictures/vidro.jpg": "8b4ad011d7f24543",
  "pictures/obidos.jpg": "3b17e45572b2d8c0",
  "pictures/berlengas.jpg": "e4d2a08cb70c9243",
  "pictures/caldas.jpg": "0da15987d6a509dc",
  "pictures/belem.jpg": "dab1998552c8360e",
  "pictures/roca.jpg": "1007d1bba4d5ff57",
  "pictures/nata.jpg": "598ff9379656227c",
  "pictures/pena.jpg": "1ce3a4e21b2f1c5c",
  "pictures/alfama.jpg": "72f23b5eab4bbcc2",
  "pictures/santo-antonio.jpg": "b423cf147a7beac0",
  "pictures/tomar.jpg": "59822a79abb75134",
  "pictures/almourol.jpg": "8a86c7e88f87d407",
  "pictures/tabuleiros.jpg": "4a021ea23f5f8823",
  "pictures/castelo-do-bode.jpg": "4731bd44ef75fd0f",
  "pictures/portas-do-sol.jpg": "e9fc928e593df20f",
  "pictures/campinos.jpg": "712268bdab029ed4",
  "pictures/monsanto.jpg": "a7c5050a87207175",
  "pictures/paco.jpg": "4ee8f7c6e241d34c",
  "pictures/rodao.jpg": "e84f8641e98c34b5",
  "pictures/colchas.jpg": "06b70145f8ec874b",
  "pictures/cerejeiras.jpg": "6bddca1855eca3ec",
  "pictures/adufe.jpg": "8fa457bf5455f918",
  "pictures/marvao.jpg": "237593aa9ba1f526",
  "pictures/elvas.jpg": "5d6c77c9e893766b",
  "pictures/montado.jpg": "80f5c996fcc0e9c8",
  "pictures/alter.jpg": "8d257c55047b4bbe",
  "pictures/sao-mamede.jpg": "dfdc9d14e79a1b24",
  "pictures/campo-maior.jpg": "143b1cb0f7428422",
  "pictures/templo.jpg": "1b3f424105c793c8",
  "pictures/almendres.jpg": "062c3ce8981bf927",
  "pictures/arraiolos.jpg": "69ba909beae4e029",
  "pictures/planicie.jpg": "60fa7e0fd85b43fb",
  "pictures/monsaraz.jpg": "a4114c3813d8322b",
  "pictures/estremoz.jpg": "5e68d9fd6aa47bd9",
  "pictures/palmela.jpg": "e765f96dff3e00b8",
  "pictures/arrabida.jpg": "6a9b200067fa9284",
  "pictures/azeitao.jpg": "b4edfa2495013174",
  "pictures/espichel.jpg": "cf0eb0b09a8ffec2",
  "pictures/sado.jpg": "77f9fde2c4c16ecc",
  "pictures/carrasqueira.jpg": "6da673f66a06b01c",
  "pictures/beja.jpg": "443f324a0666d2c4",
  "pictures/mertola.jpg": "374b3e23f933a28a",
  "pictures/cante.jpg": "d1f8c834b22705f7",
  "pictures/sardao.jpg": "2a45a82684442e20",
  "pictures/pulo-do-lobo.jpg": "160d2faf2d0b4a67",
  "pictures/talha.jpg": "7cad844ad255ac33",
  "pictures/piedade.jpg": "c892a5a5bb9b492f",
  "pictures/silves.jpg": "3a6bf4bc9e58acb9",
  "pictures/chamines.jpg": "317900ae8729fce3",
  "pictures/ria-formosa.jpg": "419464c7b05791ca",
  "pictures/sao-vicente.jpg": "2d966cc5105ce634",
  "pictures/cataplana.jpg": "38d8aecd14ce31b7",
  "pictures/santana.jpg": "cf1c5ab4f8d75ddb",
  "pictures/levada.jpg": "cbb78ad1ae4cfd0e",
  "pictures/cestos.jpg": "f93e3efe26cb3ff4",
  "pictures/sao-tiago.jpg": "132ceb3f798d8310",
  "pictures/arieiro.jpg": "032e2af7e050664d",
  "pictures/flor.jpg": "e5326aa16a7cb5b4",
  "pictures/sete-cidades.jpg": "97f522b7e5da8227",
  "pictures/portas-da-cidade.jpg": "dadb5d51d4c7f652",
  "pictures/furnas.jpg": "ed8d2ca27edf9434",
  "pictures/pico.jpg": "45f496b6f07a94e3",
  "pictures/angra.jpg": "ec5114fc46e60e48",
  "pictures/imperios.jpg": "fddda2ac268085fc",
  "pictures/santa-luzia.jpg": "8a55e5e7e1e9b5f7",
  "pictures/ponte-de-lima.jpg": "19c9091b5f61b521",
  "pictures/agonia.jpg": "9e527624c21d06e1",
  "pictures/garranos.jpg": "f72002d4e986eee7",
  "pictures/soajo.jpg": "26af8d7834add595",
  "pictures/moledo.jpg": "0fed9867bc8ce2c6",
  "pictures/bom-jesus.jpg": "1ad2f7e8f35ae2d9",
  "pictures/guimaraes.jpg": "1ab1578170e23d9e",
  "pictures/galo.jpg": "b56ab552628563f2",
  "pictures/lencos.jpg": "6909c28d70d27479",
  "pictures/arado.jpg": "7d2de6350f5aff73",
  "pictures/canicada.jpg": "7c446478cc240f6f",
  "pictures/ribeira.jpg": "6dbebc7cb06aa7ab",
  "pictures/clerigos.jpg": "ecc55643cd2f832e",
  "pictures/sao-joao.jpg": "cb4fbfed856d57a2",
  "pictures/foz.jpg": "45077e94c14a100f",
  "pictures/rabelos.jpg": "e1eb864b8f4bb198",
  "pictures/senhor-da-pedra.jpg": "43a4360392395de6",
  "pictures/mateus.jpg": "0ba4a5675adfe55f",
  "pictures/chaves.jpg": "a3d33d091a4e48e8",
  "pictures/vindima.jpg": "bd5e93be5c432196",
  "pictures/fisgas.jpg": "a88735e4359b7d9e",
  "pictures/douro.jpg": "9b4a921f0ded3553",
  "pictures/bisalhaes.jpg": "1a0eebde66575e5b",
  "pictures/braganca.jpg": "704aba7d28c1356c",
  "pictures/mirandela.jpg": "f2c54eda690673fe",
  "pictures/caretos.jpg": "e9dcf9800db336da",
  "pictures/douro-internacional.jpg": "249cdf48d02b6586",
  "pictures/rio-de-onor.jpg": "214c39b757fff408",
  "pictures/pauliteiros.jpg": "abbe2d3cca9633a3",
  "pictures/guarda.jpg": "f3643adfdabd7e94",
  "pictures/almeida.jpg": "409802a3d41e741a",
  "pictures/cao.jpg": "418eb947fcad4702",
  "pictures/estrela.jpg": "7f965cbe451f58a7",
  "pictures/zezere.jpg": "453d391aae6509ed",
  "pictures/queijo.jpg": "fea26697356d0a50",
  "pictures/viseu.jpg": "520334736f92adc7",
  "pictures/remedios.jpg": "be6c3ddb0bfaf2c9",
  "pictures/sao-mateus.jpg": "fea71e8086913c66",
  "pictures/dao.jpg": "dec00ceeed2d95b6",
  "pictures/pena-aldeia.jpg": "210e4d59b1f9eebc",
  "pictures/lazarim.jpg": "6e75976a8536d55f"
};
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
  await c.put(key(f), new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') || '' } }));
}

self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE);
  // one after the other, the game first and then the pictures: what has arrived stays, even if the rest fails
  for (const f of Object.keys(FILES)) await get(c, f);
})()));

self.addEventListener('activate', e => e.waitUntil((async () => {
  const keep = new Set(Object.keys(FILES).map(key)), c = await caches.open(CACHE);
  for (const q of await c.keys()) if (!keep.has(q.url)) await c.delete(q);
  for (const k of await caches.keys()) if (k.startsWith('palavras-de-portugal-') && k !== CACHE) await caches.delete(k);
  await self.clients.claim();
})()));

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url), home = new URL(self.registration.scope);
  if (e.request.method !== 'GET' || u.origin !== home.origin || !u.pathname.startsWith(home.pathname)) return;
  let f = decodeURIComponent(u.pathname.slice(home.pathname.length));
  if (!f || (e.request.mode === 'navigate' && !FILES[f])) f = 'index.html';
  if (!FILES[f]) return;
  e.respondWith(caches.open(CACHE).then(c => c.match(key(f))).then(hit => hit || fetch(e.request)));
});
