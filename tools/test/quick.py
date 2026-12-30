#!/usr/bin/env python3
"""اختبار سريع: 4 مواقع ثابتة، صورة لكل موقع، وتقرير بالأخطاء. يخرج بالرمز 1 عند أي خطأ.
  python3 tools/test/quick.py [--desk] [--ios]     الصور في tools/out/"""
import functools,http.server,io,os,subprocess,sys,threading,time
from playwright.sync_api import sync_playwright as PW
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));O=R+'/tools/out/';os.makedirs(O,exist_ok=True);E=[];t0=time.time()
# الاسم، المعلم (المفتاح في الخريطة)، الدوران، الساعة
SPOTS=[('nasif','بيت نصيف',0,9),('qazzaz','برحة قزاز',.6,9),('baik','البيك',0,17.8),('makkah','باب مكة',0,20.5)]
# أخطاء قديمة معروفة: {'الموقع': رمز الخطأ}
KNOWN={};NOTE=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
if subprocess.run([sys.executable,R+'/tools/build.py','--check'],capture_output=True).returncode:E.append('index.html لا يطابق src/ : شغّل tools/build.py')
CH=next((p for p in('/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser') if os.path.exists(p)),None);D='--desk' in sys.argv
with PW() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport=dict(width=1100,height=620) if D else dict(width=390,height=700),has_touch=not D,service_workers='block').new_page();g.set_default_timeout(150000)
    g.on('pageerror',lambda e:E.append('خطأ في الصفحة: '+(e.stack or str(e))[:400]))
    g.on('console',lambda m:E.append(m.type+': '+m.text[:400]) if (m.type=='error' or 'late' in m.text) and 'ERR_FAILED' not in m.text else None)
    g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort())
    # حلقة الرسم موقوفة: نتقدم بالخطوات يدويًا فتكون النتيجة سريعة وثابتة
    g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    try:
        g.goto(U+'index.html'+('?ios' if '--ios' in sys.argv else ''));g.wait_for_selector('#start:not([hidden])');
        # اللعب قبل وصول بقية الشخصيات: أي خطأ هنا يجمّد الشاشة عند من اتصاله بطيء (عطل 29.12-6)
        if g.evaluate("()=>{const G=__g,L=!!window.__late;for(let i=0;i<5;i++)G.tick(.05,i*.05);return L}"):NOTE.append('اكتمل التحميل قبل فحص البداية، أعد التشغيل للتأكد')
        g.wait_for_function('window.__late',polling=300);g.click('#go')
        for k,n,a,h in SPOTS:
            r=g.evaluate("""([n,a,h])=>{const G=__g,gl=G.renderer.getContext(),l=G.lm.find(l=>l.n===n)||G.lm.find(l=>l.n.includes(n));if(!l)return{e:'المعلم غير موجود: '+n};
              G.DAY.auto=false;G.setHour(h);G.jump(l);G.P.yaw+=a;for(let i=0;i<20;i++)G.tick(.05,i*.05);while(gl.getError());for(let i=0;i<3;i++)G.rend();
              return{gl:gl.getError(),lost:gl.isContextLost(),calls:G.info.render.calls,tri:G.info.render.triangles,x:Math.round(G.P.x),y:Math.round(G.P.y)}}""",[n,a,h])
            f=O+k+'.png';g.screenshot(path=f)
            if k in KNOWN and r.get('gl') in(0,KNOWN[k]):NOTE.append(f'{k}: '+('خطأ معروف سابق، انظر KNOWN' if r['gl'] else 'زال الخطأ المعروف، احذفه من KNOWN'));r['gl']=0
            if r.get('e') or r.get('gl') or r.get('lost'):E.append(f'{k}: {r}')
            # صورة شبه فارغة تعني شاشة سوداء
            if os.path.getsize(f)<120000:E.append(f'{k}: الصورة شبه فارغة ({os.path.getsize(f)} بايت)')
            print(k,r,flush=True)
    except Exception as e:E.append('توقف: '+str(e)[:600])
    b.close()
S.shutdown()
try:
    from PIL import Image
    I=[Image.open(O+k+'.png').convert('RGB') for k,*_ in SPOTS];W=Image.new('RGB',(sum(i.width for i in I)+15,I[0].height));x=0
    for i in I:W.paste(i,(x,0));x+=i.width+5
    W.save(O+'quick.jpg',quality=85)
except Exception as e:print('بلا صورة مجمعة:',e)
print(f'{"سليم" if not E else "أخطاء: "+str(len(E))} — {time.time()-t0:.0f} ث، الصور في tools/out/');[print(' -',e) for e in dict.fromkeys(E)];[print(' ·',n) for n in NOTE];sys.exit(bool(E))
