import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
import subprocess,time,sys
from playwright.sync_api import sync_playwright as PW
# in.py out "js|js" كل js يعيد شيئًا ثم تُلتقط صورة بكاميرا اللعبة
s=subprocess.Popen(['python3','-m','http.server','8173'],cwd=ROOT,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6);W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>3 else (960,540)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=W,height=H),has_touch=W<600);g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:700]));g.on('console',lambda m:print(m.type,m.text[:600]) if m.type in('error','warning') and not any(q in m.text for q in('ERR_FAILED','Canvas2D','GPU stall')) else None)
    g.route('**/three.min.js',lambda r:r.fulfill(path=ROOT+'/three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto('http://localhost:8173/index.html');g.wait_for_selector('#start:not([hidden])',timeout=60000);g.wait_for_function('window.__late',timeout=90000,polling=300);g.click('#go');g.evaluate("window.G=__g;G.DAY.auto=false;window.T=(n,t0=0)=>{for(let i=0;i<n;i++)__g.tick(.05,t0+i*.05)};window.zz=ms=>new Promise(r=>setTimeout(r,ms));T(10)")
    L=sys.argv[2].split('||')
    for i,j in enumerate(L):
        r=g.evaluate('(async()=>{'+j+'})()');print(i,r);g.evaluate("window.__nd=0;for(let i=0;i<15;i++)(__g.rend||__g.POST_.render)();window.__nd=1");g.screenshot(path=f'/tmp/i{i}.png')
finally:s.kill()
subprocess.run(['montage']+[f'/tmp/i{i}.png' for i in range(len(L))]+['-tile','2x' if W>600 else '4x','-geometry','+4+4','-quality','90',sys.argv[1]])
