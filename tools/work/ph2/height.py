"""خرائط ارتفاع (hSett hPave hConc hCoral) من خرائط الميل نفسها: تكامل فورييه دوري، فتطابق الخامة حبة بحبة.
  python3 tools/unpack.py ثم python3 tools/work/ph2/height.py ثم python3 tools/pack.py"""
import base64,functools,http.server,os,sys,threading,numpy as np,cv2
from playwright.sync_api import sync_playwright as PW
R=os.path.abspath(__file__).split('/tools/work/')[0];D=R+'/tools/work/b6/d/';dbg=sys.argv[1] if len(sys.argv)>1 else None
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
def dec(g,k):
    r=g.evaluate("""async k=>{const m=window.__m,f=new m.KTX2File(new Uint8Array(await (await fetch('/tools/work/b6/d/'+k+'.ktx2')).arrayBuffer()));f.startTranscoding();const F=13,b=new Uint8Array(f.getImageTranscodedSizeInBytes(0,0,0,F));f.transcodeImage(b,0,0,0,F,0,-1,-1);let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode(...b.subarray(i,i+32768));return [f.getWidth(),f.getHeight(),btoa(s)]}""",k)
    return np.frombuffer(base64.b64decode(r[2]),'u1').reshape(r[1],r[0],4).astype('f4')
def integ(nx,ny,hp):
    """ميل ← ارتفاع. hp: طول الموجة الأقصى المُبقى (نسبة من الخامة) حتى لا تظهر تموجات واسعة وهمية"""
    h,w=nx.shape;fx=np.fft.fftfreq(w)[None]*2*np.pi;fy=np.fft.fftfreq(h)[:,None]*2*np.pi;d=fx**2+fy**2;d[0,0]=1
    Z=(-1j*fx*np.fft.fft2(-nx)-1j*fy*np.fft.fft2(-ny))/d;r=np.hypot(fx*w,fy*h)/2/np.pi;Z*=1-np.exp(-(r*hp)**2);Z[0,0]=0;return np.real(np.fft.ifft2(Z))
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.goto(U+'README.md')
    g.add_script_tag(url=U+'basis.js');g.evaluate("""async()=>{const w=new Uint8Array(await new Response((await fetch('/tools/work/b6/d/basis.wasm')).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());window.__b=BASIS({wasmBinary:w}).then(m=>{m.initializeBasis();window.__m=m;return 0});await window.__b;return 0}""")
    for k,src,hp,q in(('hSett','sett_n',.14,72),('hPave','pave_n',.25,72),('hConc','conc_n',.25,72),('hCoral','dCoral',.16,78)):
        a=dec(g,src);nx,ny=((a[...,1],a[...,2]) if src=='dCoral' else (a[...,0],a[...,1]));nx=nx/127.5-1;ny=ny/127.5-1;nx-=nx.mean();ny-=ny.mean()
        z=integ(nx,ny,hp);z=cv2.resize(z.astype('f4'),(1024,1024),interpolation=cv2.INTER_AREA);lo,hi=np.percentile(z,[1.5,97]);z=np.clip((z-lo)/(hi-lo),0,1)
        if k in('hPave','hConc'):z=np.clip(cv2.GaussianBlur(cv2.medianBlur((z*255).astype('u1'),5).astype('f4')/255,(0,0),1.2)*2.6-.15,0,1)  # بلا حبيبات: الفواصل فقط
        if k=='hSett':z=np.clip(z*1.55,0,1)**.8
        # صفوف KTX2 تبدأ من الأسفل، وصورة webp يقلبها three.js عند الرفع
        z=(z[::-1]*255).astype('u1');cv2.imwrite(D+k+'.webp',cv2.merge([z]*3),[cv2.IMWRITE_WEBP_QUALITY,q]);print(k,a.shape,os.path.getsize(D+k+'.webp'))
        if dbg:cv2.imwrite(f'{dbg}/{k}.png',np.hstack([cv2.merge([z]*3),cv2.resize(a[::-1,:,2::-1],(1024,1024)).astype('u1')]))
    b.close()
