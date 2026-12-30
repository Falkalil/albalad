"""يشغل اللعبة في محرك WebKit (سفاري) ويطبع أخطاءها: safari.py مجلد_اللعبة مجلد_الصور [--ios] [--fast]
  يحتاج: apt-get install webkit2gtk-driver xvfb gstreamer1.0-libav"""
import sys,os,json,time,base64,threading,functools,http.server,subprocess,urllib.request
D=os.path.abspath(sys.argv[1]);O=sys.argv[2];os.makedirs(O,exist_ok=True);IOS='--ios' in sys.argv
Q=next((a[4:] for a in sys.argv if a.startswith('--q=')),'')
PRE='''<script>window.__E=[];addEventListener('error',e=>__E.push('ERR '+(e.message||'')+' '+(e.filename||(e.target&&(e.target.src||e.target.href))||'')+':'+e.lineno+':'+e.colno+' '+(e.error&&e.error.stack||'').slice(0,900)),true);addEventListener('unhandledrejection',e=>__E.push('REJ '+(e.reason&&e.reason.message)+' '+(e.reason&&e.reason.stack||'').slice(0,900)));for(const k of['warn','error']){const o=console[k];console[k]=(...a)=>{__E.push(k+' '+a.map(String).join(' ').slice(0,900));o.apply(console,a)}}'''
if IOS:PRE+='''Object.defineProperty(navigator,'userAgent',{get:()=>'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'});Object.defineProperty(navigator,'platform',{get:()=>'iPhone'});Object.defineProperty(navigator,'maxTouchPoints',{get:()=>5});window.ontouchstart=null;{const m=matchMedia.bind(window);window.matchMedia=q=>/coarse/.test(q)?{matches:true,addEventListener(){},addListener(){}}:/fine|hover: *hover/.test(q)?{matches:false,addEventListener(){},addListener(){}}:m(q)}'''
if '--fast' in sys.argv:PRE+='window.__raf=requestAnimationFrame;window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1;'
PRE+='</script>'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.split('?')[0]=='/index.html':
            t=open(D+'/index.html',encoding='utf-8').read().replace('<head>','<head>'+PRE,1).replace('<link rel="stylesheet" href="https://fonts','<link rel="x" href="https://fonts').encode()
            s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.send_header('Content-Length',str(len(t)));s.end_headers();s.wfile.write(t)
        else:super().do_GET()
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=D));threading.Thread(target=S.serve_forever,daemon=True).start()
env=dict(os.environ,LIBGL_ALWAYS_SOFTWARE='1',WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',GDK_BACKEND='x11',no_proxy='127.0.0.1')
X=subprocess.Popen(['Xvfb',':77','-screen','0','1280x900x24','+extension','GLX'],stderr=subprocess.DEVNULL);env['DISPLAY']=':77';time.sleep(1.5)
W=subprocess.Popen(['WebKitWebDriver','--port=4477'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def rq(m,p,b=None,t=600):
    r=urllib.request.Request('http://127.0.0.1:4477'+p,method=m,data=None if b is None else json.dumps(b).encode(),headers={'Content-Type':'application/json'})
    try:return json.loads(op.open(r,timeout=t).read())['value']
    except urllib.error.HTTPError as e:raise Exception(e.read().decode()[:1500])
v=rq('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']},'timeouts':{'script':500000,'pageLoad':500000}}}})
s='/session/'+v['sessionId']
js=lambda c,*a:rq('POST',s+'/execute/sync',{'script':c,'args':list(a)})
def shot(n):open(f'{O}/{n}.png','wb').write(base64.b64decode(rq('GET',s+'/screenshot')))
def close():
    try:rq('DELETE',s,t=10)
    except Exception:pass
    W.terminate();X.terminate();S.shutdown()
def errs():
    e=js('return __E.splice(0)')
    for x in dict.fromkeys(e):print('  !',x[:1100],flush=True)
    return e
def start(wait=400):
    rq('POST',s+'/window/rect',{'width':430,'height':860} if IOS else {'width':1100,'height':700})
    rq('POST',s+'/url',{'url':f'http://127.0.0.1:{S.server_port}/index.html{Q}'})
    t0=time.time()
    while time.time()-t0<wait:
        time.sleep(3);r=js("return [document.getElementById('start').hidden,document.getElementById('hs').textContent,document.getElementById('hold').hidden,document.getElementById('pb').innerHTML]")
        if not r[0] or 'تعذر' in r[1]:break
    print('start',round(time.time()-t0),r,flush=True);errs();return not r[0]
if __name__=='__main__':
    try:
        if start():
            js("document.getElementById('go').click()")
            for i in range(4):time.sleep(12);print(js("return {late:!!window.__late,x:__g.P.x,level:__g.LV}"));errs()
            shot('play')
        else:shot('fail')
    finally:close()
