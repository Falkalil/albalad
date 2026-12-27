# تشغيل اللعبة في محرك WebKit: wk.py dir W H secs
import subprocess,time,json,sys,base64,urllib.request,os,threading,http.server,functools
D=sys.argv[1];W,H=int(sys.argv[2]),int(sys.argv[3]);out=sys.argv[4]
class Hh(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=D,**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8180),Hh);threading.Thread(target=srv.serve_forever,daemon=True).start()
env=dict(os.environ,DISPLAY=':77',LIBGL_ALWAYS_SOFTWARE='1',WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',no_proxy='*',GALLIUM_DRIVER='llvmpipe');env.pop('HTTPS_PROXY',None);env.pop('https_proxy',None)
xv=subprocess.Popen(['Xvfb',':77','-screen','0','1400x1400x24','+extension','GLX'],stderr=subprocess.DEVNULL);time.sleep(1)
dr=subprocess.Popen(['WebKitWebDriver','--port=4477'],env=env,stdout=subprocess.DEVNULL,stderr=open('/tmp/wkd.log','w'));time.sleep(1)
def R(m,p,d=None,t=300):
    q=urllib.request.Request('http://127.0.0.1:4477'+p,method=m,data=None if d is None else json.dumps(d).encode(),headers={'Content-Type':'application/json'});op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:return json.loads(op.open(q,timeout=t).read())['value']
    except urllib.error.HTTPError as e:return {'ERR':e.read().decode()[:700]}
try:
    r=R('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']}}}});print(str(r)[:300])
    S='/session/'+r['sessionId'];E=lambda s,t=300:R('POST',S+'/execute/sync',{'script':s,'args':[]},t);A=lambda s,t=400:R('POST',S+'/execute/async',{'script':s,'args':[]},t)
    R('POST',S+'/timeouts',{'script':390000,'pageLoad':120000});R('POST',S+'/window/rect',{'width':W,'height':H})
    R('POST',S+'/url',{'url':'http://127.0.0.1:8180/wk.html'})
    print(E("return navigator.userAgent+' | '+innerWidth+'x'+innerHeight+' gl2='+!!document.createElement('canvas').getContext('webgl2')"))
    exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/webkit_steps.py').read())
    
finally:
    dr.kill();xv.kill();subprocess.run(['pkill','-f','MiniBrowser'])
