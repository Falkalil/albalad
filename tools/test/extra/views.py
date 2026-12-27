import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
import subprocess,sys,time,json,base64
from playwright.sync_api import sync_playwright as PW
from PIL import Image
import io
d=sys.argv[1];V=[list(map(float,v.split(','))) for v in sys.argv[2].split('|')];out=sys.argv[3]
s=subprocess.Popen(['python3','-m','http.server','8182'],cwd=d,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=390,height=844),has_touch=True)
    g.route('**/three.min.js',lambda r:r.fulfill(path=ROOT+'/three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto('http://localhost:8182/index.html');g.wait_for_selector('#start:not([hidden])',timeout=90000);g.wait_for_function('window.__late',timeout=120000,polling=300);g.click('#go')
    I=[]
    for v in V:
      e=v[5] if len(v)>5 else 0
      g.evaluate("""([x,y,a,p,h])=>{const G=__g;G.DAY.auto=false;if(h)G.setHour&&G.setHour(h);G.P.x=x;G.P.y=y;G.P.yaw=a;G.P.pitch=p;for(let i=0;i<8;i++)G.tick(.05,i*.05);G.P.x=x;G.P.y=y;G.tick(.02,1);G.rend()}""",[v[0],v[1],v[2],v[3],v[4] if len(v)>4 else 0])
      I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    W=Image.new('RGB',(395*len(I),844));[W.paste(i,(395*k,0)) for k,i in enumerate(I)];W.save(out,quality=85)
finally:s.kill()
