// Netz zuerst, gespeicherte Kopie nur ohne Internet
const C='kueche';self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
e.respondWith(fetch(r).then(x=>{if(x.ok){const k=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r,k)))}return x}).catch(async()=>await caches.match(r)||Response.error()))});
