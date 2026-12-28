"""الداخل: يمر بأبواب بيت نصيف ودرجه وسلالم المحمل كلها، ويمشي عشوائيًا في كل غرفة، ويصوّر.  python3 tools/test/extra/inside.py المجلد_الناتج"""
import os,sys,threading,http.server,functools,base64
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/test/')[0];O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True);E=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_context(viewport=dict(width=390,height=760),has_touch=True,service_workers='block').new_page();g.set_default_timeout(120000)
    g.on('pageerror',lambda e:(E.append(1),print('خطأ',(e.stack or str(e))[:700])));g.on('console',lambda m:(E.append(1),print(m.type,m.text[:600])) if m.type in('error','warning') and not any(q in m.text for q in('ERR_FAILED','Canvas2D','GPU stall')) else None)
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1");g.goto(U+'index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300);g.click('#go');ev=g.evaluate
    ev("__g.DAY.auto=false;__g.setHour(10);window.T=(n)=>{for(let i=0;i<n;i++)__g.tick(.05,(window.tq=(window.tq||0)+.05))};T(10)")
    walk="""()=>{const G=__g,x0=G.P.x,y0=G.P.y;let bad=0,far=0;for(let k=0;k<14;k++){G.P.yaw=k*2.4;G.I.my=1;for(let i=0;i<40;i++){T(1);if(G.blocked(G.P.x,G.P.y))bad++;far=Math.max(far,Math.hypot(G.P.x-x0,G.P.y-y0))}}G.I.my=0;const t=performance.now();T(60);const ms=(performance.now()-t)/60;G.P.x=x0;G.P.y=y0;T(4);return {bad,far:+far.toFixed(1),ms:+ms.toFixed(2)}}"""
    def shot(n):open(O+n+'.jpg','wb').write(base64.b64decode(ev("()=>{const G=__g;T(12);G.POST_.cut();for(let i=0;i<4;i++)G.rend();return G.renderer.domElement.toDataURL('image/jpeg',.9)}").split(',')[1]))
    def door(n,to):
        ev("n=>{const G=__g,l=G.lm.find(l=>l.n===n);G.jump(l);const d=G.ROOMS[{'بيت نصيف':'nasif','سوق المحمل':'mall'}[n]||'corn'].d;G.P.x=d[0];G.P.y=d[1];T(8)}",n);print(n,'الزر:',ev("document.getElementById('bAct').textContent"));ev("__g.act_()");g.wait_for_function(f"__g.INS&&__g.INS.k==='{to}'",polling=100);g.wait_for_timeout(700);ev("T(5)")
    # ينتقل إلى المحفّز الذي يفضي إلى الغرفة، ويضغط الزر
    def go(to):
        r=ev("""to=>{const G=__g,o=G.ROOMS[G.INS.k].o,f=G.FLR_[G.INS.k];for(const k in f)if(f[k][2]===to){for(let r=0;r<1.4;r+=.2)for(let a=0;a<6.3;a+=.5){const x=o[0]+f[k][0]+Math.cos(a)*r,y=o[1]+f[k][1]+Math.sin(a)*r;if(!G.blocked(x,y)){G.P.x=x;G.P.y=y;T(6);const l=document.getElementById('bAct').textContent;const s=G.nearStep();if(s&&s.to===to){G.act_();return l}}}}return null}""",to);g.wait_for_function(f"__g.INS&&__g.INS.k==='{to}'",polling=100);g.wait_for_timeout(700);ev("T(5)");return r
    door('بيت نصيف','nasif');print('nasif',ev(walk));shot('nasif')
    for to in('nasif4','nasif','nasif5','nasif','nasif1','nasif3','nasif1','nasif2','nasif1','nasif'):
        l=go(to);r=ev(walk);print(to,l,r,'محجوز!' if ev("__g.blocked(__g.P.x,__g.P.y)") else '');shot(to)
    ev("()=>{const G=__g,o=G.ROOMS.nasif.o;G.P.x=o[0];G.P.y=o[1]-7.4;T(8)}");print('خروج:',ev("document.getElementById('bAct').textContent"));ev("__g.act_()");g.wait_for_function("!__g.INS",polling=100);g.wait_for_timeout(600)
    for nm,rm,seq in(('سوق المحمل','mall',((1,1),(1,2),(1,3),(0,2),(0,1),(0,0))),('مركز الكورنيش التجاري','corn',((1,1),(0,0),(1,1),(0,0),(1,1),(0,0)))):
        door(nm,rm);print(rm,0,ev(walk));shot(rm+'0')
        for j_,(up,L) in enumerate(seq):
            r=ev("""([up,j,rm])=>{const G=__g,l=G.RF?G.RF-2:0,o=G.ROOMS[rm].o,E=G.MES.filter(e=>e.rm===rm&&(up?e.k===1&&e.L===l:e.k===-1&&e.L+1===l)),e=E[(j>>1)%E.length],t=up?-e.te:e.te;G.P.x=o[0]+e.O[0]+e.D[0]*e.d+e.T[0]*t;G.P.y=o[1]+e.O[1]+e.D[1]*e.d+e.T[1]*t;T(6);const b=document.getElementById('bAct').textContent,ok=!G.blocked(G.P.x,G.P.y);G.act_();let n=0;while(G.MRD&&n++<400)T(1);T(6);return {b,ok,n,L:G.RF?G.RF-2:0,at:!G.blocked(G.P.x,G.P.y)}}""",[up,j_,rm]);print(L,'صحيح' if r['L']==L and r['ok'] and r['at'] else 'خطأ في الانتقال',r,ev(walk));shot(f'{rm}{j_+1}')
        ev("rm=>{const G=__g,o=G.ROOMS[rm].o;G.P.x=o[0];G.P.y=o[1]-G.ROOMS[rm].h+1.2;T(8)}",rm);print('خروج:',ev("document.getElementById('bAct').textContent"));ev("__g.act_()");g.wait_for_function("!__g.INS",polling=100);g.wait_for_timeout(600);print('RF',ev("[__g.RF,__g.blocked(__g.P.x,__g.P.y)]"))
    b.close()
print('أخطاء:',len(E) or 'لا شيء')
