# قياس كل إطار أثناء التنقل: زمن الكود لكل جزء، وما يُرفع لكرت الشاشة، وتجميع الشيدرات
import subprocess,sys,time,json,shutil,os,re
from playwright.sync_api import sync_playwright as PW
d=sys.argv[1];mode=sys.argv[2] if len(sys.argv)>2 else 'scoot';N=int(sys.argv[3]) if len(sys.argv)>3 else 600;out=sys.argv[4] if len(sys.argv)>4 else '/tmp/sm.json'
T='/tmp/smd%d'%os.getpid();shutil.rmtree(T,ignore_errors=True);os.makedirs(T)
for f in os.listdir(d):
    if f not in('index.html','.git','src','tools'):os.symlink(os.path.join(d,f),T+'/'+f)
s=open(d+'/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
M="window.__m&&__m('%s');"
i=s.index('function tick(dt,t){');h,b=s[:i],s[i:]
for a,n in[("  lookStep(dt);","move0"),("  const b=playing?","move"),("  if(Math.hypot(P.x-sx,P.y-sy)>4)","cam"),("  if($('map').hidden)play(dt,t);","cull4m"),("  for(const {m,l} of tags)","play+people"),("  hud-=dt;","tags"),("  WIND.value=","hud")]:
    assert b.count(a)>=1,a;b=b.replace(a,'  '+M%n+a.strip()+(' ' if a.endswith(' ') else ''),1)
for a,n in[("FT.update(cam.position.x,-cam.position.z,yw);","boat"),("FM.update(cam.position.x,-cam.position.z,yw);","FT"),("stepBlades(P.x,P.y)}cullV();","FM"),("GI.giC.value.copy(cam.position);","blades+ig")]:
    assert b.count(a)>=1,a;k_=b.rindex(a) if "giC" in a else b.index(a);b=b[:k_]+M%n+b[k_:]
b=b.replace("else POST.render()}}","else POST.render()}"+M%'render'+"}",1);s=h+b
open(T+'/index.html','w').write(s)
v=subprocess.Popen(['python3','-m','http.server','8197'],cwd=T,stderr=-3,stdout=-3);time.sleep(.6)
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True,device_scale_factor=2,service_workers='block');g=c.new_page();g.set_default_timeout(600000)
    g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__nd=1")
    g.goto('http://localhost:8197/index.html');g.wait_for_selector('#start:not([hidden])');g.wait_for_function('window.__late',polling=300);g.wait_for_timeout(2500);g.evaluate('for(let i=0;i<150;i++)__g.tick(1/60,i/60)');g.click('#go')
    R=g.evaluate("""async([mode,N])=>{const G=__g,gl=G.renderer.getContext();G.DAY.auto=false;G.setLv(2);G.renderer.setPixelRatio(.12);G.POST_.size&&G.POST_.size(47,101);
     let F=null;const wr=(n,f)=>{const o=gl[n].bind(gl);gl[n]=(...a)=>{const t=performance.now(),q=o(...a);if(F){F.gl[n]=(F.gl[n]||0)+1;f&&f(a);F.glms+=performance.now()-t}return q}};
     const bl=x=>x&&x.byteLength||(typeof x==='number'?0:0);wr('bufferData',a=>F.up+=bl(a[1]));wr('bufferSubData',a=>{const l=a[4];F.up+=l&&a[2]?l*a[2].BYTES_PER_ELEMENT:bl(a[2])});for(const n of['texImage2D','texSubImage2D','compressedTexImage2D','texImage3D','generateMipmap'])wr(n);for(const n of['compileShader','linkProgram'])wr(n);
     let T0=0;window.__m=k=>{const t=performance.now();if(k!=='move0'&&F)F.p[k]=(F.p[k]||0)+t-T0;T0=t};
     // من بيت نصيف إلى المحمل ثم الشمال ثم الشرق
     const PT=[['بيت نصيف'],['سوق المحمل'],['البريد'],['باب جديد'],['باب مكة']].map(a=>G.lm.find(l=>l.n.includes(a[0]))).filter(Boolean);
     G.jump(PT[0]);window.__nd=1;for(let i=0;i<20;i++)G.tick(1/60,i/60);window.__nd=0;for(let i=0;i<3;i++)G.tick(1/60,i/60);
     // مسار حقيقي على الشبكة يُتبع بسرعة ثابتة
     let W=[];{let at=PT[0];for(const q of PT.slice(1)){G.jump(at);G.goTo(q);W.push(...G.path.map(a=>[a[0],a[1]]));at=q}G.jump(PT[0])}
     const sp=mode==='scoot'?11:mode==='run'?4.5:1.7;for(let i=0;i<10;i++)G.tick(1/60,i/60);const px=new Uint8Array(4),sync=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);let x=G.P.x,y=G.P.y,w=0;sync();
     const O=[];let dist=0;for(let i=0;i<N&&w<W.length;i++){let L=sp/60;while(w<W.length&&L>0){const d=Math.hypot(W[w][0]-x,W[w][1]-y);if(d<=L){[x,y]=W[w++];L-=d;dist+=d}else{x+=(W[w][0]-x)/d*L;y+=(W[w][1]-y)/d*L;dist+=L;L=0}}const q=W[Math.min(w+3,W.length-1)];let a=Math.atan2(-(q[0]-x),q[1]-y)-G.P.yaw;a=Math.atan2(Math.sin(a),Math.cos(a));G.P.yaw+=a*.05;G.P.x=x;G.P.y=y;
      F={gl:{},glms:0,up:0,p:{}};const t=performance.now();G.tick(1/60,1+i/60);F.ms=performance.now()-t;F.d=sp/60;F.x=x;F.y=y;const f=F;F=null;O.push(f);sync();if(i%30===0)await new Promise(r=>setTimeout(r,16))}
     return {dist,O}}""",[mode,N])
    json.dump(R,open(out,'w'));b.close()
finally:v.kill();shutil.rmtree(T,ignore_errors=True)
O=R['O'];import numpy as np
ms=np.array([o['ms'] for o in O]);up=np.array([o['up'] for o in O]);print(mode,'مسافة',round(R['dist']),'م | زمن الكود: وسيط %.1f  95%% %.1f  99%% %.1f  أقصى %.1f'%(np.median(ms),*np.percentile(ms,[95,99]),ms.max()),'| رفع: وسيط %dKB  95%% %dKB أقصى %.1fMB مجموع %dMB'%(np.median(up)/1e3,np.percentile(up,95)/1e3,up.max()/1e6,up.sum()/1e6))
K=sorted({k for o in O for k in o['p']});P={k:np.array([o['p'].get(k,0) for o in O]) for k in K};print(' '.join(f'{k}: {np.median(v):.2f}/{np.percentile(v,95):.1f}/{v.max():.0f}' for k,v in P.items()))
print('compile',sum(o['gl'].get('linkProgram',0) for o in O),'frames',[i for i,o in enumerate(O) if o['gl'].get('linkProgram')][:20],'tex',sum(o['gl'].get('texImage2D',0)+o['gl'].get('compressedTexImage2D',0)+o['gl'].get('texSubImage2D',0) for o in O))
for i in np.argsort(-ms)[:14]:o=O[i];print(i,round(o['ms'],1),'up',o['up']//1000,'KB',{k:round(v,1) for k,v in o['p'].items() if v>1.5},{k:v for k,v in o['gl'].items() if k not in('bufferSubData',)})
print('spaced frames >2x median',int((ms>2*np.median(ms)).sum()),'of',len(ms))
