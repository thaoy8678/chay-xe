// Mở được khi mất sóng: có mạng thì lấy bản mới, mạng chậm quá 4 giây hoặc mất thì dùng bản trong máy
const C='chay-xe-v1',A=['./','font-latin.woff2','font-viet.woff2','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','events.json'];
addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('chay-xe')).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  const key=e.request.mode==='navigate'?'./':e.request,net=fetch(e.request).then(async r=>{if(r.ok){const c=await caches.open(C);await c.put(key,r.clone())}return r});
  e.respondWith((async()=>{const old=await caches.match(key);if(!old)return net;
    if(/\.(woff2|png)$/.test(u.pathname)){net.catch(()=>{});return old}
    return Promise.race([net.then(r=>r.ok?r:old).catch(()=>old),new Promise(f=>setTimeout(()=>f(old),4000))])})());e.waitUntil(net.catch(()=>{}))});
