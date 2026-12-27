"""إصلاح اختفاء المباني عند تغيير الزاوية، ومسارات الدرون، وكنترول العم صالح"""
s=open('index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:raise SystemExit(f'p11 {c}!={n}: {a[:130]}')
    s=s.replace(a,b)
# مجال الرؤية على الأرض من زوايا الكاميرا الأربع، فيتسع عند النظر لأعلى أو لأسفل
r("const IGS=[];let igX=1e9,igY=0,igA=9;","const WG={up:false,h:0};function wedge(m){const tv=Math.tan(cam.fov*PI/360),p=Math.abs(cam.rotation.x)+Math.abs(cam.rotation.z)*.5,f=Math.cos(p)-tv*Math.sin(p);WG.up=f<.16||!playing||!!window.__all;WG.h=WG.up?1.5:Math.min(1.5,Math.atan(tv*cam.aspect/f)+m);if(window.__old&&!window.__all){WG.up=Math.abs(P.pitch)>.7;WG.h=Math.min(1.5,Math.atan(tv*cam.aspect)+m)}return WG}\nconst IGS=[];let igX=1e9,igY=0,igA=9,igH=9;")
r("function igStep(){const x=cam.position.x,y=-cam.position.z,yaw=P.yaw;if(","function igStep(){const x=cam.position.x,y=-cam.position.z,yaw=P.yaw,{up,h}=wedge(.20);if(Math.abs(h-igH)<.03&&")
r("igX=x;igY=y;igA=yaw;const A=-Math.sin(yaw),B=Math.cos(yaw),h=Math.min(1.5,Math.atan(Math.tan(cam.fov*PI/360)*cam.aspect)+.20),ch=Math.cos(h),sh=Math.sin(h),up=Math.abs(P.pitch)>.7||!playing;","igX=x;igY=y;igA=yaw;igH=h;const A=-Math.sin(yaw),B=Math.cos(yaw),ch=Math.cos(h),sh=Math.sin(h);")
r("a=-Math.sin(P.yaw),b=Math.cos(P.yaw),h=Math.min(1.5,Math.atan(Math.tan(cam.fov*PI/360)*cam.aspect)+.06),ch=Math.cos(h),sh=Math.sin(h),up=Math.abs(P.pitch)>.7;","a=-Math.sin(P.yaw),b=Math.cos(P.yaw),{up,h}=wedge(.08),ch=Math.cos(h),sh=Math.sin(h);")
r("f.m.visible=up?w>-r:w>-r&&","f.m.visible=up||w>-r&&")
r("if(!force&&Math.hypot(x-this.x,y-this.y)<2&&dw<.10)return;this.x=x;this.y=y;this.yaw=yaw;const h=Math.min(1.5,Math.atan(Math.tan(cam.fov*PI/360)*cam.aspect)+.20),ch=","const {up,h}=wedge(.20);if(!force&&Math.abs(h-(this.h||0))<.03&&Math.hypot(x-this.x,y-this.y)<2&&dw<.10)return;this.x=x;this.y=y;this.yaw=yaw;this.h=h;const ch=")
r("if(d>R+20&&(w<-R||","if(!up&&d>R+20&&(w<-R||");r("if(d>500){const w=dx*A+dy*B;if(w<-6","if(d>500&&!up){const w=dx*A+dy*B;if(w<-6")
r("window.__g={","window.__g={far,LODS,solids,droneStep,keys:I.keys,camHit,camVox,get CVX(){return CVX},flds:()=>[FM,FT],IGS,setLv,recull(){cull();FT.update(cam.position.x,-cam.position.z,P.yaw,true);FM.update(cam.position.x,-cam.position.z,P.yaw,true);cullV()},")
r("const camHit=(x,y)=>","""/* عوائق الكاميرا المجسمة: مظلات ولوحات وأسقف لا تظهر في مخطط الجدران */
let CVX=null;async function cvLoad(){try{const b=new Uint8Array(await (await fetch('g/cam.bin?v=@CV@')).arrayBuffer()),d=new DataView(b.buffer),pal=new Uint16Array(b.buffer.slice(24,536)),S=[];let o=536;for(let s=0;s<3;s++){const n=d.getUint32(s*8,true),e=o+d.getUint32(s*8+4,true),k=new Uint32Array(n),m=new Uint16Array(n);let v=0;for(let i=0;i<n;i++){let q=0,z=0,c;do{c=b[o++];q|=(c&127)<<z;z+=7}while(c>127);v+=q;k[i]=v}for(let i=0;i<n;i++)m[i]=pal[b[e+i]];o=e+n;S.push([k,m])}CVX=S}catch(e){}}
const cvGet=(S,k)=>{const K=S[0];let a=0,b=K.length-1;while(a<=b){const m=a+b>>1,v=K[m];if(v===k)return S[1][m];if(v<k)a=m+1;else b=m-1}return 0};
const camVox=(x,y,h)=>{if(!CVX||RF||INS)return false;const l=Math.floor((h-.25)*4);if(l<-1||l>16)return false;const k=(Math.floor(y*4)+8192)*16384+Math.floor(x*4)+8192,b=l<0?1:(7<<l)>>1;return !!((cvGet(CVX[0],k)|cvGet(CVX[ERL],k))&b)};
const camHit=(x,y)=>""")
r("for(const q of LEDQ)q.visible=true;window.__late=1;","for(const q of LEDQ)q.visible=true;window.__late=1;cvLoad();")
r("if(camHit(x,y)||camHit(x+c*.2,y+s*.2)||camHit(x-c*.2,y-s*.2)){","const zz=RZ+Math.max(.35,(car?1.75:1.62)-Math.sin(P.pitch)*q);if(camHit(x,y)||camHit(x+c*.2,y+s*.2)||camHit(x-c*.2,y-s*.2)||!car&&q>.5&&(camVox(x,y,zz)||camVox(x+c*.2,y+s*.2,zz)||camVox(x-c*.2,y-s*.2,zz))){")
r("freeUp=function(){this.array=null}","freeUp=function(){if(!window.__keep)this.array=null}")
r("HA.rd=(HA.rd||0)+((sc?1:0)-(HA.rd||0))*Math.min(1,dt*9);","HA.rd=DRN?.999:(HA.rd||0)+((sc?1:0)-(HA.rd||0))*Math.min(1,dt*9);")
r("if(saleh.on&&Math.hypot(saleh.x-P.x,saleh.y-P.y)<80){const c=CREW.old,","if(saleh.on&&(Math.hypot(saleh.x-P.x,saleh.y-P.y)<80||DRN&&Math.hypot(saleh.x-DRN.h.x,saleh.y-DRN.h.y)<60)){const c=CREW.old,")
r("||!car&&q>.5&&(camVox(","||!car&&q>.5&&(camCar(x,y,zz)||camVox(")
r("const camVox=","const camCar=(x,y,h)=>{if(h>1.75||ERA||RF||INS)return false;for(const L of[TR.cars,free_,PARK])for(const c of L)if(Math.abs(c.x-x)<3&&Math.abs(c.y-y)<3&&!c.gone&&inCar(c,x,y,.25))return true;return false};\nconst camVox=")
r("led(nm,p[0],p[1],2.93,2.9,a,{c:'#ffe2a6',d:.9});","led(nm,p[0],p[1],2.93,2.9,a,{c:'#ffe2a6',d:.9});{const q=W(0,-2.42);nmBoard(q[0],2.93,q[1],a)}")
r("function clearCafe(){","function nmBoard(x,z,y,a){const m=new T.Mesh(new T.BoxGeometry(2.7,.46,.05),new T.MeshStandardMaterial({color:new T.Color(0x3a1d10).convertSRGBToLinear(),roughness:.6})),f=new T.Mesh(new T.BoxGeometry(2.8,.56,.035),new T.MeshStandardMaterial({color:new T.Color(0xb98a45).convertSRGBToLinear(),roughness:.45,metalness:.4}));f.position.z=-.012;for(const o of[m,f]){o.castShadow=o.receiveShadow=true}const G=new T.Group();G.add(m,f);G.position.set(x,z,-y);G.rotation.y=a;scene.add(G)}\nfunction clearCafe(){")
import hashlib,os
s=s.replace('@CV@',hashlib.md5(open('cam.bin','rb').read()).hexdigest()[:6] if os.path.exists('cam.bin') else '0')
if os.path.exists('cam.bin'):import shutil;shutil.copy('cam.bin','g/cam.bin')
open('index.html','w').write(s)
