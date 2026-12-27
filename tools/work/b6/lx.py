import subprocess,json
from playwright.sync_api import sync_playwright as PW
import time
s=subprocess.Popen(['python3','-m','http.server','8127'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.7)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page()
    g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0")
    g.goto('http://localhost:8127/index.html');g.wait_for_selector('#start:not([hidden])',timeout=200000)
    open('../gi/lx.json','w').write(g.evaluate("JSON.stringify({L:__g.LX,b:__g.WORLD_.b.map(b=>b.slice(0,5)),r:RING.b,lm:__g.WORLD_.lm})"));b.close()
finally:s.kill()
