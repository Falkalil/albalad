import subprocess,time,json
from playwright.sync_api import sync_playwright as PW
s=subprocess.Popen(['python3','-m','http.server','8127'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.7)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    x=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True);g=x.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    def op():g.goto('http://localhost:8127/index.html');g.wait_for_selector('#start:not([hidden])',timeout=200000);g.click('#go')
    op()
    print(g.evaluate("""()=>{const G=__g,o=[],T=(n,dt=1/30)=>{for(let i=0;i<n;i++)G.tick(dt,i*dt)},I=G.I,W=G.lm,M=G.MS,ok=()=>{const t=document.querySelector('#talk');if(!t.hidden)document.querySelector('#tx').hidden?document.querySelector('#ty').click():document.querySelector('#tx').click()},D=id=>M.done.has(id);
     T(10);const go=(x,y)=>{G.jump({s:[x,y]});T(12)};
     const drv=()=>{const q=G.PARK.find(c=>!c.gone&&Math.hypot(c.x+118,c.y+200)<160);go(q.x+Math.sin(q.a)*1.8,q.y-Math.cos(q.a)*1.8);G.board();T(3)};
     const step=()=>{const t=M.target(G.P);if(t){if(G.car)G.car.place(t.x,t.y,G.car.a);else G.jump({s:[t.x,t.y]})}T(12)};
     for(const id of['gates','photo','cat']){M.start(id);for(let i=0;i<8&&M.now;i++)step();o.push(id+'='+D(id)+' pts='+M.points);ok()}
     // العم صالح: الحوار ثم الأكياس ثم السيارة ثم التسليم
     go(G.saleh.x+1.5,G.saleh.y+1);T(10);o.push('btn='+document.querySelector('#bAct').textContent);G.act_();document.querySelector('#tc button').click();document.querySelector('#ty').click();o.push('started='+(M.now&&M.now.m.id));for(let i=0;i<3;i++)step();o.push('text='+M.text());drv();o.push('after board='+!!G.car+' '+M.text()+' route='+G.path.length);step();o.push('saleh='+D('saleh1')+' pts='+M.points);ok();
     // نزول وركوب
     T(20);G.leave();o.push('out='+!G.car+' blocked='+G.blocked(G.P.x,G.P.y)+' free='+G.free_.length);T(10);o.push('btn='+document.querySelector('#bAct').textContent);G.act_();o.push('back in='+!!G.car);
     let run=0,wall=0,s=5;const rn=()=>(s=s*16807%2147483647)/2147483647;let far=0,lx=G.car.x,ly=G.car.y,fast=0;for(let i=0;i<9000;i++){if(i%45==0){I.mx=rn()*1.4-.7;I.gas=rn()<.85;I.brk=rn()<.12;if(G.car.stuck){G.rescue()}}G.tick(1/30,i/30);const C=G.car;far+=Math.hypot(C.x-lx,C.y-ly);lx=C.x;ly=C.y;if(C.speed>8)fast++;if(G.blocked(C.x,C.y))wall++;for(const q of G.folk)if(q.x&&Math.abs(q.x-C.x)<4&&Math.abs(q.y-C.y)<4){const u=(q.x-C.x)*Math.cos(C.a)+(q.y-C.y)*Math.sin(C.a),v=-(q.x-C.x)*Math.sin(C.a)+(q.y-C.y)*Math.cos(C.a);if(Math.abs(u)<2.4&&Math.abs(v)<.9&&C.speed>1)run++}}
     I.mx=0;I.gas=I.brk=false;o.push('drive 300s wall='+wall+' peopleHit='+run+' dist='+far.toFixed(0)+' fastFrames='+fast+' traffic='+G.TR.cars.length);
     M.start('post');T(5);step();o.push('post: '+M.text()+' left='+Math.round(M.left()));T(30*305);o.push('timed out='+!M.now);o.push('dlg='+document.querySelector('#talk').innerText.replace(/\\n/g,' / '));ok();
     M.start('post');T(3);step();step();o.push('post='+D('post')+' pts='+M.points);ok();for(let i=0;i<40;i++)T(5);G.save();return o.join('\\n')}"""))
    g.screenshot(path='m0.png')
    op();print('after reload',g.evaluate("[...__g.MS.done].join()"))
    g.evaluate("localStorage.setItem(Object.keys(localStorage)[0],JSON.stringify({x:-60,y:-138,yaw:0}))");op();print('old save ok',g.evaluate("[__g.P.x,__g.P.y].join()"))
    b.close()
finally:s.kill()
