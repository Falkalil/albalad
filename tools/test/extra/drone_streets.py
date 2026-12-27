import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
# يقارن الصورة بالإخفاء المعتاد مع صورة بلا أي إخفاء حسب الزاوية
import subprocess,sys,time,json
from playwright.sync_api import sync_playwright as PW
d=sys.argv[1];LVx=sys.argv[2] if len(sys.argv)>2 else '2';s=subprocess.Popen(['python3','-m','http.server','8181'],cwd=d,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6)
J=r"""window.G=__g;G.DAY.auto=false;G.setLv(+'LVX');window.RT=null;
window.__old=+"OLDX";
const VS='attribute float dummy_;varying float vz;void main(){vec4 p=vec4(position,1.);\n#ifdef USE_INSTANCING\np=instanceMatrix*p;\n#endif\np=modelViewMatrix*p;vz=-p.z;gl_Position=projectionMatrix*p;}';
const mk=(fs,side)=>new THREE.ShaderMaterial({vertexShader:VS.replace('attribute float dummy_;',''),fragmentShader:fs,side});
window.MF=mk('varying float vz;void main(){gl_FragColor=gl_FrontFacing?vec4(0.,1.,0.,1.):vec4(1.,0.,vz/200.,1.);}',2);window.MD=mk('void main(){gl_FragColor=vec4(0.,0.,1.,1.);}',2);
window.sw=[];G.scene.traverse(o=>{if(o.isMesh||o.isSprite){const m=Array.isArray(o.material)?o.material[0]:o.material;if(!m)return;sw.push([o,o.material,o.isSprite||m.transparent||o.isSkinnedMesh||m.alphaTest>0||!m.depthWrite||m.side===1?null:m.side===2?MD:MF])}});
window.back=()=>{const r=G.renderer,c=G.cam,w=90,h=Math.round(90/c.aspect);if(!RT)RT=new THREE.WebGLRenderTarget(w,h);const v=[];for(const [o,m,q] of sw){if(q)o.material=q;else{v.push([o,o.visible]);o.visible=false}}r.setRenderTarget(RT);r.clear();const u=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.render(G.scene,c);r.shadowMap.autoUpdate=u;const a=new Uint8Array(w*h*4);r.readRenderTargetPixels(RT,0,0,w,h,a);r.setRenderTarget(null);for(const [o,m,q] of sw)if(q)o.material=m;for(const [o,x] of v)o.visible=x;let n=0,z=0;for(let i=0;i<a.length;i+=4)if(a[i]>200&&a[i+1]<50){n++;z+=a[i+2]}return [+(n/(w*h)*100).toFixed(1),n?Math.round(z/n*200/255):0]};
"""
try:
  with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=390,height=844),has_touch=True);g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:500]))
    g.route('**/three.min.js',lambda r:r.fulfill(path=ROOT+'/three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1")
    g.goto('http://localhost:8181/index.html');g.wait_for_selector('#start:not([hidden])',timeout=90000);g.wait_for_function('window.__late',timeout=120000,polling=300);g.wait_for_timeout(1500);g.click('#go');g.evaluate(J.replace('LVX',LVx).replace('OLDX',sys.argv[3] if len(sys.argv)>3 else '0'))
    print('bad spheres',g.evaluate("(()=>{const o=[];G.scene.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&m.geometry.boundingSphere){const s=m.geometry.boundingSphere;if(!(s.radius>0))o.push([m.material.type,m.geometry.attributes.position&&m.geometry.attributes.position.count])}});return [o.length,JSON.stringify(o.slice(0,12))]})()"))
    print(g.evaluate("""()=>{G.jump(G.lm.find(l=>l.n==='بيت نصيف'));for(let i=0;i<5;i++)G.tick(.05,i);G.startDrone();const I=G.I||window.I;const rs=WORLD.r.filter(r=>{const q=r[3];let L=0;for(let i=0;i+3<q.length;i+=2)L+=Math.hypot(q[i+2]-q[i],q[i+3]-q[i+1]);r.L=L;return L>18});const out=[];const wr=(x)=>Math.atan2(Math.sin(x),Math.cos(x));
    for(const z of[2,4,7]){let n=0,ok=0,mv=0,tt=0,inb=0,nb=0;const fail=[];for(let k=z;k<rs.length;k+=1){const r=rs[k],q=r[3];n++;const D=G.DRN;G.P.x=q[0];G.P.y=q[1];D.h={...D.h,x:q[0],y:q[1]};D.z=Math.max(z,G.dH(q[0],q[1])+.9);D.v=[0,0,0];D.t=5;let w=2,t=0,T=r.L/5+8,moved=0,done=false;while(t<T){const tx=q[w],ty=q[w+1],d=Math.hypot(tx-G.P.x,ty-G.P.y);if(d<3){w+=2;if(w>=q.length){done=true;break}continue}G.P.yaw=Math.atan2(-(tx-G.P.x),ty-G.P.y);G.keys.KeyW=1;D.h.x=G.P.x;D.h.y=G.P.y;G.droneStep(1/30);t+=1/30;const x0=D.lx,y0=D.ly;D.lx=G.P.x;D.ly=G.P.y;if(x0!==undefined&&Math.hypot(D.lx-x0,D.ly-y0)<.02)moved++}
      ok+=done;tt+=t;mv+=moved/30;if(!done)fail.push([r[1]||r[0],Math.round(G.P.x),Math.round(G.P.y),+D.z.toFixed(1)])}out.push([z,n,ok,'stuck s',+mv.toFixed(0),'of',+tt.toFixed(0),JSON.stringify(fail.slice(0,12))])}return out.map(o=>o.join(' ')).join('\\n')}"""))
finally:s.kill()
