import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
import subprocess,time,sys
from playwright.sync_api import sync_playwright as PW
s=subprocess.Popen(['python3','-m','http.server','8172'],cwd=ROOT,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=390,height=844),has_touch=True);g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:700]));g.on('console',lambda m:print(m.type,m.text[:600]) if m.type in('error','warning') and not any(q in m.text for q in('ERR_FAILED','Canvas2D','GPU stall')) else None)
    g.route('**/three.min.js',lambda r:r.fulfill(path=ROOT+'/three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto('http://localhost:8172/index.html');g.wait_for_selector('#start:not([hidden])',timeout=60000);g.wait_for_function('window.__late',timeout=90000,polling=300);g.click('#go')
    ev=lambda j:g.evaluate(j)
    ev("__g.DAY.auto=false;window.T=(n,t0=0)=>{for(let i=0;i<n;i++)__g.tick(.05,t0+i*.05)};T(40)");m0=ev("[__g.lm.length,__g.folk.length,__g.TR.cars.length]")
    print('menu',ev("(()=>{document.getElementById('bMis').click();return [...document.querySelectorAll('#mo button')].map(b=>b.textContent)})()"))
    ev("[...document.querySelectorAll('#mo button')].find(b=>b.textContent==='جدة قديمًا').click()");g.wait_for_function("__g.ERA===1",timeout=60000,polling=200);ev("T(20)")
    print('era',ev("[__g.lm.length,__g.lm.map(l=>{__g.goTo(l);return l.n+':'+__g.path.length}).join(' '),document.getElementById('clk').textContent]"))
    print('walk',ev("""(()=>{let bad=0,n=0;const G=__g;for(const l of G.lm){G.jump(l);T(3);if(G.blocked(G.P.x,G.P.y))bad++;for(let k=0;k<6;k++){G.P.yaw=k;G.I.my=1;for(let i=0;i<30;i++){G.tick(.05,i*.05);n++;if(G.blocked(G.P.x,G.P.y))bad++}}G.I.my=0}return [bad,n,G.ACT.length]})()"""))
    print('auto',ev("(()=>{const G=__g;G.jump(G.lm.find(l=>l.n==='بيت نصيف'));const l=G.lm.find(l=>l.n==='مناخ الجمال');G.autoTo(l);let i=0;for(;i<9000&&G.auto;i++)G.tick(.05,i*.05);return [i,Math.hypot(G.P.x-l.s[0],G.P.y-l.s[1])]})()"))
    print('talk',ev("(()=>{const G=__g;G.P.x=G.saleh.x+1.5;G.P.y=G.saleh.y;T(10);G.act_();const t=document.getElementById('tt').textContent;document.getElementById('ty').click();return [G.act,t]})()"))
    exec(open(os.path.dirname(os.path.abspath(__file__))+'/extra_era.py').read()) if len(sys.argv)>1 else None
    ev("__g.goEra(0)");ev("T(60)");print('back',m0,ev("[__g.ERA,__g.lm.length,__g.TR.cars.length,__g.lm.map(l=>{__g.goTo(l);return __g.path.length}).filter(n=>!n).length]"));ev("__g.goEra(1)");ev("T(5)");ev("__g.goEra(0)");ev("T(5)");print('ok')
finally:s.kill()
