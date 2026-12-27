"""خريطة العوائق للكاميرا: مظلات ولوحات وأسقف وبروزات بين 0.25 و4.25 م، تُستخرج من اللعبة نفسها"""
import subprocess,sys,time,base64,hashlib,numpy as np
from playwright.sync_api import sync_playwright as PW
J=r"""()=>{const G=__g,S=[new Map(),new Map(),new Map()],C=.25,Y0=.25,NL=16;G.scene.updateMatrixWorld();let nt=0;
const put=(s,x,h,z)=>{const l=Math.floor((h-Y0)/C);if(l<0||l>=NL)return;const X=Math.floor(x/C)+8192,Y=Math.floor(-z/C)+8192;if(X<0||Y<0||X>16383||Y>16383)return;const k=Y*16384+X;S[s].set(k,(S[s].get(k)||0)|(1<<l))};
const mesh=(g,E,s,amin)=>{const p=g.attributes.position;if(!p||!p.array||!p.array.length)return;const a=p.array,ix=g.index&&g.index.array,c=ix?ix.length:a.length/3,v=new Float64Array(9);
 for(let i=0;i<c;i+=3){let hi=-99,lo=99;for(let j=0;j<3;j++){const u=(ix?ix[i+j]:i+j)*3,X=a[u],Y=a[u+1],Z=a[u+2];const y=v[j*3+1]=E[1]*X+E[5]*Y+E[9]*Z+E[13];v[j*3]=E[0]*X+E[4]*Y+E[8]*Z+E[12];v[j*3+2]=E[2]*X+E[6]*Y+E[10]*Z+E[14];if(y>hi)hi=y;if(y<lo)lo=y}
  if(hi<Y0||lo>Y0+NL*C)continue;const ax=v[3]-v[0],ay=v[4]-v[1],az=v[5]-v[2],bx=v[6]-v[0],by=v[7]-v[1],bz=v[8]-v[2],A=.5*Math.hypot(ay*bz-az*by,az*bx-ax*bz,ax*by-ay*bx);if(A<amin||A>3000)continue;nt++;
  const L=Math.max(Math.hypot(ax,ay,az),Math.hypot(bx,by,bz),Math.hypot(ax-bx,ay-by,az-bz)),n=Math.max(1,Math.ceil(L/.17));if(2*A/L<.07)continue;for(let q=0;q<=n;q++)for(let w=0;w<=n-q;w++){const f=q/n,e=w/n;put(s,v[0]+ax*f+bx*e,v[1]+ay*f+by*e,v[2]+az*f+bz*e)}}};
G.scene.traverse(m=>{if(!m.isMesh||m.isInstancedMesh||m.isSkinnedMesh||m.userData.nv)return;const M=Array.isArray(m.material)?m.material[0]:m.material;if(M.transparent||M.alphaTest>0||M.side===1||!M.depthWrite)return;const k=m.layers.mask;mesh(m.geometry,m.matrixWorld.elements,k===2?1:k===4?2:0,.02)});
for(const g of G.IGS){const m=Array.isArray(g.a.material)?g.a.material[0]:g.a.material;if(m.transparent||!g.a.geometry.attributes.position)continue;for(let i=0;i<g.n;i++)mesh(g.a.geometry,g.M.subarray(i*16,i*16+16),g.e||0,.02)}
const F=G.flds()[0];for(const o of F.cells.values())if(o.m)for(let i=0;i<o.g.length;i++){const K=o.g[i];for(const m of K.N)mesh(m.geometry,o.m.subarray(i*16,i*16+16),o.e||0,.02)}
const hit=k=>{const x=(k%16384-8192+.5)*C,y=(Math.floor(k/16384)-8192+.5)*C;if(x<-1070||x>1276||y<-970||y>946)return true;for(let i=0;i<8;i++)if(G.camHit(x+Math.cos(i*.7854)*.34,y+Math.sin(i*.7854)*.34))return true;return G.camHit(x,y)};const out=S.map(s=>{const k=[...s.keys()].filter(q=>!hit(q)).sort((a,b)=>a-b),A=new Uint32Array(k.length*2);k.forEach((q,i)=>{A[i*2]=q;A[i*2+1]=s.get(q)});let t='';const B=new Uint8Array(A.buffer);for(let i=0;i<B.length;i+=30000)t+=String.fromCharCode(...B.subarray(i,i+30000));return btoa(t)});return [nt,out]}"""
def run(mob):
    s=subprocess.Popen(['python3','-m','http.server','8183'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.6)
    try:
        with PW() as p:
            b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=390 if mob else 1200,height=700),has_touch=mob);g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
            g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script("window.requestAnimationFrame=f=>0;window.__fast=1;window.__nd=1;window.__keep=1")
            g.goto('http://localhost:8183/index.html');g.wait_for_selector('#start:not([hidden])',timeout=150000);g.wait_for_function('window.__late',timeout=200000,polling=300);g.wait_for_timeout(1500);D=lambda x:np.frombuffer(base64.b64decode(x),'<u4').reshape(-1,2).astype(np.int64);n,o=g.evaluate(J);A=[D(x) for x in o]
            g.evaluate('__g.goEra(1)');g.wait_for_function('__g.ERA',timeout=60000,polling=300);g.wait_for_timeout(1500);n2,o=g.evaluate(J);A[2]=D(o[2]);return n,A
    finally:s.kill()
def save(A,fn):
    al=np.concatenate([a[:,1] for a in A]);u,c=np.unique(al,return_counts=True);o=np.argsort(-c);pal=u[o[:256]];pal=np.concatenate([pal,np.zeros(256-len(pal),np.int64)]);mp=np.zeros(65536,np.uint8)
    for m in u:
        k=np.where(pal==m)[0]
        if len(k):mp[m]=k[0];continue
        miss=np.bitwise_count((m&~pal).astype(np.uint32)).astype(int);ex=np.bitwise_count((pal&~m).astype(np.uint32)).astype(int);mp[m]=np.argmin(miss*3+ex)
    H=[];B=[pal.astype('<u2').tobytes()]
    for a in A:
        d=np.diff(a[:,0],prepend=0);v=bytearray()
        for q in d.tolist():
            while q>127:v.append(q&127|128);q>>=7
            v.append(q)
        H+=[len(a),len(v)];B+=[bytes(v),mp[a[:,1]].tobytes()]
    x=np.array(H,'<u4').tobytes()+b''.join(B);open(fn,'wb').write(x);return len(x)
if __name__=='__main__':
    n,A=run(True);print(n,[len(a) for a in A],save(A,'g/cam.bin'))
