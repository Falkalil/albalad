import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
import subprocess,time,sys
from playwright.sync_api import sync_playwright as PW
d=sys.argv[1];s=subprocess.Popen(['python3','-m','http.server','8175'],cwd=d,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True,device_scale_factor=2,user_agent='Mozilla/5.0 (Linux; Android 13; Pixel) AppleWebKit/537.36 Chrome/130 Mobile Safari/537.36');g=c.new_page()
    g.route('**/three.min.js',lambda r:r.fulfill(path=ROOT+'/three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=0")
    g.goto('http://localhost:8175/index.html');g.wait_for_selector('#start:not([hidden])',timeout=90000);g.wait_for_function('window.__late',timeout=200000,polling=300);g.click('#go')
    M="""window.B=(v,n=8)=>{const G=__g,gl=G.renderer.getContext(),px=new Uint8Array(4);G.setLv(2);if(v)G.jump({s:[v[0],v[1]],x:v[2],y:v[3],t:1});G.DAY.auto=false;window.__nd=1;for(let i=0;i<30;i++)G.tick(.05,i*.05);window.__nd=0;G.tick(.03,2);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const t=performance.now();for(let i=0;i<n;i++){G.tick(.03,2+i*.03);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)}return Math.round((performance.now()-t)/n)}"""
    g.evaluate(M);V="[[-13,-146,8,-172],[60,-104,90,-90],[-300,-160,-200,-150]]"
    print('today',g.evaluate(V+".map(v=>B(v))"),flush=True)
    if len(sys.argv)>2:
        g.evaluate("(async()=>{const t=performance.now();await __g.goEra(1);window.eT=performance.now()-t})()");print('era build ms',g.evaluate('eT'),'era',g.evaluate(V+".map(v=>B(v))"),flush=True);g.evaluate("__g.setHaj&&0")
        g.evaluate("(async()=>{await __g.goEra(0);await __g.goEid();await new Promise(r=>setTimeout(r,1500))})()");print('eid',g.evaluate("B(null)"),flush=True)
        g.evaluate("(async()=>{await __g.goEid();__g.setHour(9);__g.jump(__g.lm.find(l=>l.n==='بيت نصيف'));__g.startDrone();__g.DRN.z=30})()");print('drone',g.evaluate("B(null,14)"),flush=True);g.evaluate("__g.dBig()");print('drone big',g.evaluate("B(null)"))
finally:s.kill()
