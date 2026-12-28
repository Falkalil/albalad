"""صور مستقرة (بعد تجمّع التنعيم الزمني) لمواقع كثيرة، للمقارنة قبل وبعد.
  python3 tools/test/extra/shots.py المجلد_الناتج "الاسم;المعلم أو x,y;دوران;ميل;ساعة|..." [--phone] [--n=10] [--eye]"""
import os,sys,time,threading,http.server,functools,base64
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/test/')[0];R=os.environ.get('GAME',R);O=sys.argv[1]+'/';os.makedirs(O,exist_ok=True)
N=next((int(a[4:]) for a in sys.argv if a.startswith('--n=')),10);PH='--phone' in sys.argv
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport=dict(width=390,height=780) if PH else dict(width=1100,height=620),has_touch=PH,service_workers='block').new_page();g.set_default_timeout(300000)
    g.on('pageerror',lambda e:print('خطأ',(e.stack or str(e))[:600]));g.on('console',lambda m:print(m.type,'\n'.join(l for t in [m.text.split('\n')] for i,l in enumerate(t) if 'ERROR' in l or any(l.startswith(str(int(n)+d)+':') for n in __import__('re').findall(r'ERROR: 0:(\d+)',m.text) for d in range(-2,3)))[:2500]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
    g.route('**/*',lambda r:r.continue_() if r.request.url.startswith((U,'data:','blob:')) else r.abort())
    g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1"+(';window.__ram=true' if '--ram' in sys.argv else ''))
    g.goto(U+'index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300);g.click('#go')
    if '--eye' in sys.argv:g.evaluate("document.getElementById('bCam')&&document.getElementById('bCam').click()")
    for v in sys.argv[2].split('|'):
        k,w,a,pt,h=v.split(';');t=time.time()
        r=g.evaluate("""([w,a,p,h,N])=>{const G=__g;G.DAY.auto=false;if(window.__ram!==undefined)G.DAY.ram=window.__ram;G.setHour(h);if(/^-?[\\d.]+,/.test(w)){const [x,y]=w.split(',').map(Number);G.P.x=x;G.P.y=y;G.P.yaw=a}else{const l=G.lm.find(l=>l.n===w)||G.lm.find(l=>l.n.includes(w));if(!l)return {e:w};G.jump(l);G.P.yaw+=a}G.P.pitch=p;
          for(let i=0;i<20;i++)G.tick(.05,i*.05);G.POST_.cut();const gl=G.renderer.getContext();for(let i=0;i<N;i++)G.rend();const t=performance.now();G.rend();const px=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return {ms:Math.round(performance.now()-t),err:gl.getError(),x:+G.P.x.toFixed(1),y:+G.P.y.toFixed(1),yaw:+G.P.yaw.toFixed(2),u:(G.rend(),G.renderer.domElement.toDataURL('image/jpeg',.92))}}""",[w,float(a),float(pt),float(h),N])
        if 'u' in r:open(O+k+'.jpg','wb').write(base64.b64decode(r.pop('u').split(',')[1]))
        print(k,r,round(time.time()-t,1),flush=True)
    b.close()
