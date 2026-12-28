"""اختيار الشخصية: يبدّل بين العم صالح وعصام في كل الأوضاع، ويصوّر.  python3 tools/test/extra/who.py المجلد_الناتج [--desk]"""
import os,sys,threading,http.server,functools,base64
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/test/')[0];O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True);D='--desk' in sys.argv;E=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport=dict(width=1100,height=620) if D else dict(width=390,height=780),has_touch=not D,service_workers='block').new_page();g.set_default_timeout(300000)
    g.on('pageerror',lambda e:E.append((e.stack or str(e))[:400]));g.on('console',lambda m:E.append(m.text[:900]) if (m.type=='error' or 'who' in m.text) and 'ERR_FAILED' not in m.text else None)
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort())
    g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    J=lambda s:g.evaluate("async()=>{const G=__g,T=(n,d=.05)=>{for(let i=0;i<n;i++)G.tick(d,i*d)},R=()=>{G.POST_.cut();for(let i=0;i<8;i++)G.rend()},z=ms=>new Promise(r=>setTimeout(r,ms)),btn=t=>[...document.querySelectorAll('button')].find(b=>b.textContent.includes(t)&&b.offsetParent);"+s+"}")
    def shot(k):g.screenshot(path=O+k+'.png')
    g.goto(U+'index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300)
    g.click('#who button[data-who=essam]');g.wait_for_function("__g.WK==='essam'",polling=200);J("T(3);R()");shot('0start');g.click('#go')
    J("G.DAY.auto=false;G.setHour(9);G.jump(G.lm.find(l=>l.n==='بيت نصيف'));T(20);R()");shot('1back')
    # من الأمام وعن قرب
    J("G.P.pitch=0;T(5);const c=G.cam;G.HA.yaw=G.P.yaw+.35;G.tick(.0001,1);c.position.set(G.P.x+Math.sin(G.P.yaw)*1.7,1.3,-G.P.y+Math.cos(G.P.yaw)*1.7);c.rotation.set(-.13,G.P.yaw,0);R()");shot('2front')
    J("const c=G.cam;c.position.set(G.P.x+Math.sin(G.P.yaw)*.85,1.38,-G.P.y+Math.cos(G.P.yaw)*.85);c.rotation.set(-.02,G.P.yaw,0);R()");shot('3face')
    J("G.I.my=1;T(26);R()");shot('4walk');J("G.I.run=true;G.P.yaw+=.9;T(3);R()");shot('5run')
    J("G.I.my=0;G.I.run=false;T(10);G.scoot();T(12);G.P.yaw+=.8;T(2);R()");shot('6scoot')
    J("G.scoot(true);T(20);G.startDrone();T(20);R();R()");shot('7drone');J("G.endDrone();T(5)")
    J("document.getElementById('bMis').click()");shot('8menu')
    # التبديل من القائمة ذهابًا وإيابًا، والحفظ
    g.click('#who2 button[data-who=hero]');g.wait_for_function("__g.WK==='hero'",polling=200);J("document.getElementById('mq').click();T(5);R()");shot('9hero')
    print(J("await G.setWho('essam');T(5);return {who:G.WK,h:G.hero.h,save:Object.entries(localStorage).filter(e=>e[0].endsWith('-who'))}"))
    J("G.setHour(20.5);T(10);R()");shot('a_night')
    J("await G.goEid();await z(1500);T(20);R()");shot('b_eid');J("G.setEid(0);await G.goEra(1);await z(1500);T(20);R()");shot('c_era')
    g.reload();g.wait_for_selector('#start:not([hidden])');g.wait_for_function("__g.WK==='essam'",polling=200);print('بقي الاختيار بعد إعادة الفتح')
    b.close()
print('أخطاء:',E or 'لا شيء');sys.exit(bool(E))
