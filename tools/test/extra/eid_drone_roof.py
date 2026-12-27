import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
import subprocess,time,sys
from playwright.sync_api import sync_playwright as PW
s=subprocess.Popen(['python3','-m','http.server','8174'],cwd=ROOT,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6)
J="""
window.G=__g;G.DAY.auto=false;window.T=(n,t0=0)=>{for(let i=0;i<n;i++)G.tick(.05,t0+i*.05)};window.zz=ms=>new Promise(r=>setTimeout(r,ms));T(10);
window.step=async(n,f)=>{try{return n+': '+JSON.stringify(await f())}catch(e){return n+' ERR '+e.stack.slice(0,400)}}
"""
S=[("eid","await G.goEid();await zz(900);T(20);const o=[G.DAY.eid];G.MS.start('eidm');for(let i=0;i<8&&G.MS.now;i++){const t=G.MS.target(G.P);G.P.x=t.x+.6;G.P.y=t.y;T(6)}o.push(!!G.MS.now,document.getElementById('tt').textContent);document.getElementById('ty').click();const kid=G.folk.find(f=>f.eid&&f.still&&(f.k==='boy'||f.k==='girl'));G.P.x=kid.x+1;G.P.y=kid.y;G.P.yaw=Math.atan2(-(kid.x-G.P.x),kid.y-G.P.y);T(8);G.chat(kid);const b=[...document.querySelectorAll('#tc button')];o.push(b.map(x=>x.textContent));const p0=G.MS.points;b.find(x=>x.textContent.includes('عيديتك')).click();o.push(G.MS.points-p0);G.endTalk();G.P.x=-372;G.P.y=-29;T(6);o.push(G.act);G.act_();T(30);o.push(!!G.SWG);G.act_();T(3);o.push(!!G.SWG,G.blocked(G.P.x,G.P.y));return o"),
("eid->era","await G.goEra(1);T(20);return [G.ERA,G.DAY.eid,G.GIC_.giF.value]"),
("era->eid","await G.goEid();await zz(1200);T(10);return [G.ERA,G.DAY.eid,G.cam_.layers.mask]"),
("eid off ram","await G.goEid();T(5);document.getElementById('bMis').click();[...document.querySelectorAll('#mo button')].find(b=>b.textContent==='موسم رمضان').click();await zz(700);T(5);return [G.DAY.eid,G.DAY.ram,G.lm.length]"),
("drone all","const o=[];G.jump(G.lm.find(l=>l.n==='بيت نصيف'));T(5);G.startDrone();T(30);const h={...G.DRN.h};G.I.run=true;let mx=0,bad=0;for(const y of [0,1.2,2.6,4,5.3]){G.P.yaw=y;G.I.my=1;for(let i=0;i<160;i++){T(1);if(G.dH(G.P.x,G.P.y)>G.DRN.z)bad++;mx=Math.max(mx,Math.hypot(G.P.x-h.x,G.P.y-h.y))}}G.I.my=0;G.I.run=false;o.push(bad,mx,G.DRN.z);document.getElementById('dUp').dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}));T(400);document.getElementById('dUp').dispatchEvent(new PointerEvent('pointerup',{pointerId:1}));o.push(G.DRN.z);G.I.dn=true;T(700);G.I.dn=false;o.push(G.DRN.z);document.getElementById('bCam').click();o.push(G.DRN.big);T(3);G.act_();T(5);o.push(!!G.DRN,Math.hypot(G.P.x-h.x,G.P.y-h.y),document.body.className);return o"),
("drone roof","G.enter('nasif');await zz(1800);G.goStep({k:'up',to:'roof'});await zz(1300);T(5);const o=[G.RF];document.getElementById('bMis').click();[...document.querySelectorAll('#mo button')].find(b=>b.textContent==='درون العم صالح').click();T(60);o.push(!!G.DRN,G.RF);G.endDrone();T(10);o.push(G.RF,G.act);G.goStep({k:'dn',to:'nasif2'});await zz(1300);G.goStep({k:'dn',to:'nasif1'});await zz(1300);G.goStep({k:'dn',to:'nasif'});await zz(1300);G.jumpIn(0,-7.4);T(6);o.push(G.act);G.act_();await zz(900);T(5);o.push(G.INS,G.P.x,G.P.y);return o"),
("save","G.TGOT.add(2);G.save();return JSON.parse(localStorage.getItem('balad3d-2')).life.tre"),
("map","document.getElementById('mini').click();const n=[...document.querySelectorAll('#mfav *')].length;document.getElementById('map').hidden=true;await G.goEra(1);document.getElementById('mini').click();T(3);const m=document.getElementById('map').hidden;document.getElementById('map').hidden=true;await G.goEra(0);return [n,m]"),
("car","const c=G.PARK.find(c=>!c.gone);G.P.x=c.x+Math.sin(c.a)*1.9;G.P.y=c.y-Math.cos(c.a)*1.9;T(6);const a=G.act;G.act_();T(10);const o=[a,!!G.car];await G.goEra(1);T(10);o.push(!!G.car,G.ERA,G.act);await G.goEra(0);T(20);o.push(G.TR.cars.length);return o")]
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=390,height=844),has_touch=True);g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:700]));g.on('console',lambda m:print(m.type,m.text[:600]) if m.type in('error','warning') and not any(q in m.text for q in('ERR_FAILED','Canvas2D','GPU stall')) else None)
    g.route('**/three.min.js',lambda r:r.fulfill(path=ROOT+'/three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto('http://localhost:8174/index.html');g.wait_for_selector('#start:not([hidden])',timeout=90000);g.wait_for_function('window.__late',timeout=120000,polling=300);g.click('#go');g.evaluate(J)
    for n,j in S:
        if len(sys.argv)>1 and sys.argv[1] not in n:continue
        print(g.evaluate("([n,j])=>step(n,new Function('return (async()=>{'+j+'})()'))",[n,j]),flush=True)
finally:s.kill()
