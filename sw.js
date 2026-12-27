/* مشوار في البلد: ملفات اللعبة تُحفظ على الجهاز، والصفحة تُطلب من الشبكة أولًا */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  const net=()=>(e.request.mode==='navigate'?fetch(u.href,{cache:'no-cache'}):fetch(e.request)).then(r=>{if(r.status===200){const c=r.clone();e.waitUntil(caches.open('balad').then(b=>b.put(e.request,c)).catch(()=>0))}return r});
  e.respondWith(u.pathname.includes('/g/')?caches.match(e.request).then(r=>r||net()):net().catch(()=>caches.match(e.request).then(r=>r||Response.error())))});
