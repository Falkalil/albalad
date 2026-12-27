# سيارات واقعية بلا شعارات: نماذج CC0 بخامات مصورة، مستويان من التفصيل، ودهان يتلوّن
a=s.index("function buildTraffic(CARS,CK){");b=s.index("/* المرور والقيادة والمهمات")
s=s[:a]+r'''const CTY=['sedan','suv','pickup'],CDIM={sedan:[2.45,.98],suv:[2.5,1.02],pickup:[2.62,1.0]};
function buildTraffic(CARS){for(const k of CTY){const D=CARS[k],map=itex('car_'+k,true,false),orm=itex('car_'+k+'_m',false,false),nm=itex('car_'+k+'_n',false,false);for(const t of[map,orm,nm])t.flipY=false;
  const mat=new T.MeshPhysicalMaterial({map,roughnessMap:orm,metalnessMap:orm,normalMap:nm,roughness:1,metalness:1,clearcoat:.0,envMapIntensity:1.1});mat.normalScale.set(1,-1);const f=x=>x.toFixed(3),lb=D.lb;
  mat.onBeforeCompile=sh=>{sh.uniforms.hl=HLU;sh.vertexShader=sh.vertexShader.replace('#include <common>',`#include <common>
attribute float wheel;attribute vec2 spin;varying vec3 vO;`).replace('#include <beginnormal_vertex>',`float ax=wheel>1.5?${f(D.ax[1])}:${f(D.ax[0])},cs=cos(spin.x),sn=sin(spin.x),st=wheel>.5&&wheel<1.5?spin.y:0.;mat2 rw=mat2(cs,sn,-sn,cs),rs=mat2(cos(st),sin(st),-sin(st),cos(st));vec3 objectNormal=normal;if(wheel>.5){objectNormal.xy=rw*objectNormal.xy;objectNormal.xz=rs*objectNormal.xz;}`).replace('#include <begin_vertex>',`vec3 transformed=position;vO=position;if(wheel>.5){vec3 q=position-vec3(ax,${f(D.R)},0.);q.xy=rw*q.xy;float hz=position.z>0.?.78:-.78;q.z-=hz;q.xz=rs*q.xz;q.z+=hz;transformed=q+vec3(ax,${f(D.R)},0.);}`);
   sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform float hl;varying vec3 vO;float pm;').replace('#include <color_fragment>',`pm=texture2D(roughnessMap,vUv).r;
#ifdef USE_COLOR
diffuseColor.rgb=mix(diffuseColor.rgb,vColor*diffuseColor.r*2.25,pm);
#endif
// غبار الطريق أسفل الهيكل
float du=smoothstep(.62,.18,vO.y)*mix(.08,.24,pm);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.30,.25,.19),du*(vO.y>.02?1.:0.));`).replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(max(roughnessFactor*.75,.06),.30,pm)+du*.5;').replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor*=1.-pm*.8;').replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
{float az=abs(vO.z),L=dot(diffuseColor.rgb,vec3(.33));float hd=step(${f(D.lb.h[0])},vO.y)*step(vO.y,${f(D.lb.h[1])})*step(${f(D.lb.h[2])},az)*step(1.75,vO.x)*(1.-pm)*smoothstep(.10,.5,L),tl=step(${f(D.lb.t[0])},vO.y)*step(vO.y,${f(D.lb.t[1])})*step(${f(D.lb.t[2])},az)*step(vO.x,-1.7)*(1.-pm);totalEmissiveRadiance+=vec3(1.,.93,.78)*hd*hl*1.6+vec3(1.,.05,.03)*tl*(hl*.55+.03);}`).replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\nmaterial.clearcoat=pm*(1.-du*2.);material.clearcoatRoughness=.05;')};
  mat.defines.CLEARCOAT='';mat.clearcoat=.001;mat.customProgramCacheKey=()=>'car'+k;
  const S={k,m:{}};for(const[lod,cap]of[['hi',12],['lo',56]]){const d=D[lod],p=new Int16Array(b64(d.p)),n=new Int8Array(b64(d.n)),u=new Uint16Array(b64(d.u)),w=new Uint8Array(b64(d.w)),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(Float32Array.from(p,x=>x/8000),3));g.setAttribute('normal',new T.BufferAttribute(Float32Array.from(n,x=>x/127),3));g.setAttribute('uv',new T.BufferAttribute(u,2,true));g.setAttribute('wheel',new T.BufferAttribute(Float32Array.from(w),1));g.setIndex(new T.BufferAttribute(new Uint16Array(b64(d.i)),1));const sp=new T.InstancedBufferAttribute(new Float32Array(cap*2),2);sp.setUsage(T.DynamicDrawUsage);g.setAttribute('spin',sp);const x=new T.InstancedMesh(g,mat,cap);x.instanceMatrix.setUsage(T.DynamicDrawUsage);x.frustumCulled=false;x.castShadow=x.receiveShadow=true;for(let i=0;i<cap;i++)x.setColorAt(i,new T.Color(1,1,1));x.count=0;scene.add(x);S.m[lod]={x,sp,cap,n:0}}TM.push(S)}}
const PARK=[];
function drawCar(o){const dx=o.x-cam.position.x,dy=o.y+cam.position.z,d=Math.hypot(dx,dy);if(d>170*FK)return;if(d>14&&o!==car&&dx*-Math.sin(P.yaw)+dy*Math.cos(P.yaw)<-14)return;const S=TM[CTY.indexOf(o.type)],M=d<26&&S.m.hi.n<12?S.m.hi:S.m.lo;if(M.n>=M.cap)return;O.position.set(o.x,0,-o.y);O.rotation.set(o.roll||0,o.a,o.dip||0,'YXZ');O.scale.set(1,1,1);O.updateMatrix();O.rotation.order='XYZ';M.x.setMatrixAt(M.n,O.matrix);M.x.setColorAt(M.n,o.paint);M.sp.setXY(M.n,-(o.spin||0),o.steer?-o.steer*.45:0);M.n++}
function drawCars(L){for(const S of TM)for(const k in S.m)S.m[k].n=0;for(const o of L)drawCar(o);for(const o of PARK)drawCar(o);for(const S of TM)for(const k in S.m){const M=S.m[k];M.x.count=M.n;M.x.instanceMatrix.needsUpdate=M.x.instanceColor.needsUpdate=M.sp.needsUpdate=true}}
'''+s[b:]
# السيارات الواقفة: نفس النماذج
a=s.index("cars.forEach((c,i)=>{c[4]=rnd()<.38");b=s.index("buildTraffic(CARS,CK);for(const c of cars)rectSolid(")
s=s[:a]+"buildTraffic(CARS);for(const c of cars){PARK.push({x:c[0],y:c[2],a:c[3]+(rnd()<.5?PI:0),type:pickCar(),paint:carPaint(),spin:rnd()*6});rectSolid("+s[b+len("buildTraffic(CARS,CK);for(const c of cars)rectSolid("):].replace(";\n","}\n",1)
r("/* الناس: أجسام MakeHuman","""const CPN=['#eeeeea','#eeeeea','#f1f1ee','#dedcd5','#a9adb1','#7d8287','#2a2c30','#1c1d20','#6e1f22','#c2b8a2','#41506180'.slice(0,7),'#2f4a63','#8a7a62'],carPaint=()=>new T.Color(pick(CPN)).convertSRGBToLinear(),pickCar=()=>{const u=rnd();return u<.52?'sedan':u<.84?'suv':'pickup'};
/* الناس: أجسام MakeHuman""")
s=s.replace("type:rnd()<.5?'suv':'sedan',spin:0}","type:pickCar(),spin:0}").replace("make:()=>({type:rnd()<.45?'suv':'sedan',paint:pick(paints)})","make:()=>({type:pickCar(),paint:carPaint()})").replace("for(const c of FREE){c.paint=pick(paints);c.vf=0}","for(const c of FREE){c.paint=carPaint();c.vf=0}")
s=s.replace("Math.abs(dx*ca+dy*sa)<2.5&&Math.abs(-dx*sa+dy*ca)<1.0};","Math.abs(dx*ca+dy*sa)<(c.type?CDIM[c.type][0]:2.5)&&Math.abs(-dx*sa+dy*ca)<1.0};")
r("car=new OW.Drive({x:q.x","car=new OW.Drive({tune:q.type==='pickup'?{top:19,accel:4.6,L:5.2,W:1.95}:{},x:q.x")
r("ims.push('cat0.jpg'","for(const k of['sedan','suv','pickup'])ims.push('car_'+k+'.jpg','car_'+k+'_m.jpg','car_'+k+'_n.jpg');ims.push('cat0.jpg'")
r("والخامات المصوّرة من Poly Haven (CC0)","والسيارات من Mint (CC0) بعد إزالة العلامات، والخامات المصوّرة من Poly Haven (CC0)")
# الناس يفسحون الطريق للسيارة الواقفة أمامهم
r("if(u>1&&u<lim+1.2&&Math.abs(v)<1.5){","if(u>1&&u<lim+1.2&&Math.abs(v)<1.5){if((gas||C_.brake)&&car.vf<3){const q=(v>=0?1:-1)*dt*1.3,X=f.x-sa*q,Y=f.y+ca*q;if(!blocked(X,Y)){f.x=X;f.y=Y;f.ph=(f.ph+dt*.8)%1}}")
r("tune:q.type==='pickup'?{top:19,accel:4.6,L:5.2,W:1.95}:{},","")
r("function initPlay(){","OW.CARS.pickup={top:19,accel:4.6,brake:10,reverse:5,turn:1.5,grip:.17,slide:.05,L:5.2,W:1.95};\nfunction initPlay(){")
# التفاف حول العوائق الرفيعة أثناء المشي الآلي
r("wx=dx/(d||1)*v;wy=dy/(d||1)*v;","wx=dx/(d||1)*v;wy=dy/(d||1)*v;if(sideT>0){sideT-=dt;const q=.95*sideS;[wx,wy]=[wx*.35-wy*q,wy*.35+wx*q]}")
r("if(stuck>1.2){stuck=0;goTo(dest,true)}","if(stuck>.6){stuck=0;sideN=(sideN+1)%4;if(sideN===3&&dest){const q=path[0]||[P.x,P.y],d=Math.hypot(q[0]-P.x,q[1]-P.y)||1;for(const k of[.7,1.5]){const gx=Math.floor(P.x+(q[0]-P.x)/d*k-GX),gy=Math.floor(P.y+(q[1]-P.y)/d*k-GY);if(gx>0&&gy>0&&gx<GW-1&&gy<GHt-1)grid[gy*GW+gx]=1}goTo(dest,true)}sideS=sideN%2?1:-1;sideT=.55+sideN*.2}")
r("let stuck=0;","let stuck=0,sideT=0,sideS=1,sideN=0;")
# ذاكرة الجوال: لا تتكرر خامة الشخصية، وتُصغّر خامات الناس والسيارات على الشاشات الصغيرة
r("function itex(k,srgb=true,wrap=true){","const TCACHE={},MOB=matchMedia('(pointer:coarse)').matches&&Math.min(screen.width,screen.height)<560;function itex(k,srgb=true,wrap=true){const sh=k.startsWith('p_');if(sh&&TCACHE[k])return TCACHE[k];const t=itex0(k,srgb,wrap);if(sh)TCACHE[k]=t;return t}\nfunction itex0(k,srgb=true,wrap=true){if(MOB&&/^(p_|car_|cat)/.test(k)&&IMG[k].width>=1024&&!IMG[k].half){const i=IMG[k],[c,g]=cv(i.width/2,i.height/2);g.imageSmoothingQuality='high';g.drawImage(i,0,0,c.width,c.height);c.half=1;IMG[k]=c}")
# البسطات والمظلات بعيدًا عن شوارع السيارات
r("if(Math.hypot(x+6,y+150)<17||Math.hypot(x+137,y-412)<30)return;","if(Math.hypot(x+6,y+150)<17||Math.hypot(x+137,y-412)<30||onRoad(x,y,3.2))return;")
r("function buildProps(){","const onRoad=(x,y,m)=>WORLD.r.some(r=>{if(!['primary','secondary','tertiary'].includes(r[0]))return false;const q=r[3],w=r[2]/2+m;for(let i=0;i+3<q.length;i+=2){const dx=q[i+2]-q[i],dy=q[i+3]-q[i+1],t=clamp(((x-q[i])*dx+(y-q[i+1])*dy)/(dx*dx+dy*dy||1),0,1);if(Math.hypot(x-q[i]-dx*t,y-q[i+1]-dy*t)<w)return true}return false});\nfunction buildProps(){")
r("if(!blocked(X,Y))still(t,X,Y,","if(!blocked(X,Y)&&!onRoad(X,Y,.6))still(t,X,Y,")
r("if(!blocked(X,Y))still(kind(),X,Y,","if(!blocked(X,Y)&&!onRoad(X,Y,-.3))still(kind(),X,Y,")
