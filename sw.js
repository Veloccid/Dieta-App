// Prima la rete, poi la copia salvata: così la spesa si apre anche senza campo al supermercato.
const C='velocci-food';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin||u.searchParams.has('check'))return;
  const chiave=u.origin+u.pathname;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const k=r.clone();caches.open(C).then(c=>c.put(chiave,k))}return r}).catch(()=>caches.match(chiave).then(r=>r||Response.error())));
});
