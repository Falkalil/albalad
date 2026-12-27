# الحياة في الشوارع: زحام بمستويين من التفصيل، باعة وزبائن، محادثات، قطط، مرور
KN="red white old bare youth sheikh afri boy abaya niqab taupe mama afriw work casual clerk kid".split()
r("const pp=['hero','red','white','old','bare','boy','abaya','niqab','taupe','work','casual'];for(const p of pp)ims.push('p_'+p+'.jpg');",
  "const kn='%s'.split(' '),pp=['hero',...kn.map(k=>k+'_l'),'cat'];for(const p of['hero',...kn])ims.push('p_'+p+'.jpg');ims.push('cat0.jpg','cat1.jpg','cat2.jpg','cat3.jpg');"%' '.join(KN))
r("fetch('t/p_'+p+'.json')","fetch('t/'+(p==='cat'?'':'p_')+p+'.json')")
# الخامة تتبع الاسم الأصلي للشخصية
r("function person(k,cap,sep=false){const d=PPL[k]","function person(k,cap,sep=false,skin=null){const pet=!!skin,d=PPL[k]")
r("const map=itex('p_'+k,true,false)","const map=itex(skin||'p_'+k.replace('_l',''),true,false)")
r("mat.customProgramCacheKey=()=>'p'+k;","mat.customProgramCacheKey=()=>'p'+k;if(pet){const ob=mat.onBeforeCompile;mat.roughness=.95;mat.envMapIntensity=.35;mat.onBeforeCompile=sh=>{ob(sh);sh.fragmentShader=sh.fragmentShader.replace('step(.484,vUv.x)','0.').replace('step(vUv.x,.469)*step(vUv.y,.79)','0.')}}")
r("dm.customProgramCacheKey=()=>'d'+k;","dm.customProgramCacheKey=()=>'d'+k;const shells=[];")
r("const hm=(o,n,p,out)=>",r"""if(pet){const rs=new Uint16Array(b64(d.rest)),ra=new Float32Array(rs.length);for(let i=0;i<rs.length;i++)ra[i]=rs[i]/60000-.5;const bf=new Float32Array(v);for(let i=0;i<v;i++)bf[i]=i<d.nb?1:0;g.setAttribute('rest',new T.BufferAttribute(ra,3));g.setAttribute('body',new T.BufferAttribute(bf,1));
    // فراء: طبقات شفافة فوق الجسم
    for(let q=1;q<=7;q++){const f=q/7,s=mat.clone(),b0=mat.onBeforeCompile;s.side=T.FrontSide;s.onBeforeCompile=sh=>{b0(sh);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 rest;attribute float body;varying vec3 vR;varying float vB;').replace('#include <project_vertex>',`vR=rest;vB=body;transformed+=normalize(objectNormal)*${(f*.0085).toFixed(5)}*body;transformed.y-=${(f*f*.0022).toFixed(5)}*body;\n#include <project_vertex>`);sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>\nvarying vec3 vR;varying float vB;float hs(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}`).replace('#include <map_fragment>',`#include <map_fragment>\n{vec3 z=vR*vec3(620.,620.,210.)+vec3(0.,0.,${(f*2.2).toFixed(2)});float h=hs(floor(z));vec2 c=fract(z.xy)-.5;if(vB<.5||h<${(f*.92).toFixed(3)}||dot(c,c)>${(.30*(1-f*.75)).toFixed(3)})discard;diffuseColor.rgb*=${(.72+.42*f).toFixed(3)}*(.86+.28*h);}`)};s.customProgramCacheKey=()=>'fur'+q;const x=new T.InstancedMesh(g,s,cap);x.instanceMatrix=m.instanceMatrix;x.frustumCulled=false;x.receiveShadow=true;x.count=0;scene.add(x);shells.push(x)}}
  const hm=(o,n,p,out)=>""")
r("return {m,an,rg,head,","return {m,an,rg,head,shells,Tt:CI[2]?CI[2][1]:5,")
# السكان
a=s.index("const folk=[],KINDS=");b=s.index("  const roads=WORLD.r.filter(r=>'prs'.includes(r[0])&&r[3][0]>-560")
s=s[:a]+"""const folk=[],KINDS=[['red',.15],['white',.13],['old',.06],['bare',.07],['youth',.07],['sheikh',.06],['afri',.04],['boy',.04],['abaya',.09],['niqab',.08],['taupe',.04],['mama',.04],['afriw',.02],['work',.03],['casual',.04],['clerk',.03],['kid',.03]],CREW={},FEM=new Set(['abaya','niqab','taupe','mama','afriw']);let hero;
const kind=()=>{let u=rnd();for(const [n,w] of KINDS){if(u<w)return n;u-=w}return 'red'};
// التفاصيل الكاملة تُحمّل بعد بدء اللعب، شخصية بعد أخرى
async function loadHi(){for(const [k] of KINDS){try{const d=await(await fetch('t/p_'+k+'.json')).json();await new Promise(r=>setTimeout(r,window.__fast?0:420));PPL[k]=d;const c=person(k,9);giWrap(c.m.material);c.kind=k;HI[k]=c;PPL[k]=null}catch(e){}}}
const HI={};
function buildPeople(){hero=person('hero',1,true);for(const [k] of KINDS){CREW[k]=person(k+'_l',46);PPL[k+'_l']=null}
"""+s[b:]
a=s.index("  for(let i=0;i<230;i++){let u=rnd()");b=s.index("  for(const f of folk){let L=0;")
s=s[:a]+"""  for(let i=0;i<520;i++){const k=kind(),r=rnd()<.74?pick(souq):pick(roads);folk.push({k,q:r[3],d:0,dir:rnd()<.5?1:-1,o:R(-.38,.38)*r[2],v:k==='old'||k==='mama'?R(.6,.8):R(.9,1.35),x:0,y:0,a:0,ph:rnd(),w:1,s:R(.95,1.06),stop:0,t:rnd()*30})}
"""+s[b:]
r("for(const f of folk)f.d=0;","") if "for(const f of folk)f.d=0;" in s else None
r("f.L=L;f.d=rnd()*L}","""f.L=L;f.d=rnd()*L}
  const still=(k,x,y,a,tk,s=R(.96,1.05))=>folk.push({k,still:1,x,y,a,a0:a,ph:rnd(),id:rnd(),w:0,s,tk,tz:0,tt:rnd()*8});
  // باعة وزبائن
  SHOPS.forEach((L,i)=>L.forEach(q=>{const [x,,y,ry,ks]=q,nx=Math.sin(ry),ny=-Math.cos(ry),tx=-ny,ty=nx,inn=[1,4,5,6].includes(i);if(rnd()<.72){const o=inn?-1.05:.42,l=inn?R(-.8,.8):(rnd()<.5?-1.35:1.35)*ks;const X=x+nx*o+tx*l,Y=y+ny*o+ty*l;if(inn||!blocked(X,Y))still(pick(['bare','youth','afri','clerk','casual','old','work']),X,Y,Math.atan2(nx,-ny),.3)}
    if(rnd()<.42)for(let j=0,n=rnd()<.4?2:1;j<n;j++){const l=(j?-.55:.45)*ks+R(-.2,.2),X=x+nx*R(.62,.95)+tx*l,Y=y+ny*.8+ty*l;if(!blocked(X,Y))still(kind(),X,Y,Math.atan2(-nx,ny)+R(-.35,.35),.35)}}));
  // حلقات حديث
  for(let i=0;i<70;i++){const r=pick(rnd()<.8?souq:roads),q=r[3],j=2*(rnd()*(q.length/2-1)|0),u=rnd(),dx=q[j+2]-q[j],dy=q[j+3]-q[j+1],l=Math.hypot(dx,dy)||1,o=R(.18,.38)*r[2]*(rnd()<.5?1:-1),cx=q[j]+dx*u-dy/l*o,cy=q[j+1]+dy*u+dx/l*o,n=rnd()<.6?2:3,f=rnd()<.25,b=rnd()*6.3;for(let k=0;k<n;k++){const a=b+k*2*PI/n,X=cx+Math.cos(a)*.62,Y=cy+Math.sin(a)*.62;let t=kind();for(let g=0;g<9&&FEM.has(t)!==f;g++)t=kind();if(!blocked(X,Y))still(t,X,Y,Math.atan2(cx-X,-(cy-Y)),.95)}}
  buildCats(roads,souq);""")
r("for(const k in CREW)CREW[k].n=0;const fx","for(const k in CREW)CREW[k].n=0;for(const k in HI)HI[k].n=0;const fx")
r("const dd=Math.hypot(f.x-P.x,f.y-P.y),near=dd<1.25;","const dd=Math.hypot(f.x-P.x,f.y-P.y),near=dd<1.25;if(f.still){if(dd>62||(dd>7&&(f.x-P.x)*fx+(f.y-P.y)*fy<-4))continue;f.tt-=dt;if(f.tt<0){f.on=rnd()<f.tk;f.tt=f.on?R(3,9):R(2,7)}const tg=near&&playing?Math.atan2(P.x-f.x,-(P.y-f.y)):f.a0;f.a+=Math.atan2(Math.sin(tg-f.a),Math.cos(tg-f.a))*Math.min(1,dt*3);f.tz+=((f.on?1:0)-f.tz)*Math.min(1,dt*2.2);const c=(dd<13&&HI[f.k]&&HI[f.k].n<9)?HI[f.k]:CREW[f.k];if(c.n>=c.cap)continue;f.ph=(f.ph+dt/c.Tt)%1;f.id=(f.id+dt/c.Ti)%1;O.position.set(f.x,0,-f.y);O.rotation.set(0,f.a,0);O.scale.setScalar(f.s);O.updateMatrix();c.m.setMatrixAt(c.n,O.matrix);c.an.setXYZW(c.n,f.ph,0,f.tz,f.id);c.n++;continue}")
a=s.index("const c=CREW[f.k];f.ph=(f.ph+adv/(c.stride*f.s))%1;")
s=s.replace("const c=CREW[f.k];f.ph=(f.ph+adv/(c.stride*f.s))%1;","const c=(dd<15&&HI[f.k]&&HI[f.k].n<9)?HI[f.k]:CREW[f.k];f.ph=(f.ph+adv/(c.stride*f.s))%1;f.id=((f.id||0)+dt/c.Ti)%1;",1)
r("if(dd>70||c.n>=22","if(dd>72||c.n>=c.cap")
r("c.an.setXYZW(c.n,f.ph,f.w,0,0);c.n++}","c.an.setXYZW(c.n,f.ph,f.w,0,f.id);c.n++}")
r("for(const k in CREW){const c=CREW[k];c.m.count=c.n;","stepCats(dt,t);for(const G of[CREW,HI])for(const k in G){const c=G[k];c.m.count=c.n;")
r("return {m,an,rg,head,","return {cap,m,an,rg,head,")
# التفاف الإضاءة للمواد المتأخرة
r("const seen=new Set();scene.traverse(o=>{for(const m of [].concat(o.material||[])){","const seen=new Set(),wr=m=>{if(!m.isMeshStandardMaterial||seen.has(m))return;")if 0 else None
r("scene.traverse(o=>{for(const m of [].concat(o.material||[])){if(!m.isMeshStandardMaterial||seen.has(m))continue;","giWrap=m=>{if(!m.isMeshStandardMaterial||seen.has(m))return;")
r("m.customProgramCacheKey=()=>'gi'+key}})}","m.customProgramCacheKey=()=>'gi'+key};scene.traverse(o=>{for(const m of [].concat(o.material||[]))giWrap(m)})}\nlet giWrap;")
r("function begin(){audio();","let hiOn=false;function begin(){if(!hiOn){hiOn=true;loadHi()}audio();")
JS=r'''
/* قطط الحي */
const cats=[],CATS=[];
function buildCats(roads,souq){for(let i=0;i<4;i++)CATS.push(person('cat',16,false,'cat'+i));PPL.cat=null;for(let i=0;i<64;i++){const r=pick(rnd()<.6?souq:roads),q=r[3],j=2*(rnd()*(q.length/2-1)|0),u=rnd(),dx=q[j+2]-q[j],dy=q[j+3]-q[j+1],l=Math.hypot(dx,dy)||1,o=R(.30,.46)*r[2]*(rnd()<.5?1:-1),x=q[j]+dx*u-dy/l*o,y=q[j+1]+dy*u+dx/l*o;if(blocked(x,y))continue;const n=rnd()<.3?2:1;for(let k=0;k<n;k++)cats.push({c:rnd()*4|0,hx:x,hy:y,x:x+k*.5,y:y+k*.3,a:rnd()*6.3,st:rnd()<.5?1:rnd()<.5?2:0,t:R(2,12),tx:x,ty:y,ph:rnd(),id:rnd(),w:0,z:0,v:0,s:R(.92,1.12)})}}
function stepCats(dt){for(const c of CATS)c.n=0;const fx=-Math.sin(P.yaw),fy=Math.cos(P.yaw);
  for(const c of cats){const dx=c.x-P.x,dy=c.y-P.y,dd=Math.hypot(dx,dy);if(dd>48)continue;c.t-=dt;
    // تهرب من اللاعب إذا جرى نحوها
    if(!c.calm&&dd<(car?6:V.sp>2.8?3.6:1.0)&&(V.sp>.4||car)&&c.st!==3){c.st=3;c.t=R(1.2,2.2);const a=Math.atan2(dy,dx)+R(-.6,.6);c.tx=c.x+Math.cos(a)*5;c.ty=c.y+Math.sin(a)*5}
    if(c.t<0){const u=rnd();c.st=c.st===0||c.st===3?(u<.62?1:2):(u<.6?0:c.st);c.t=c.st?R(6,18):R(4,9);if(c.st===0){const a=rnd()*6.3,r=R(1.5,4.5);c.tx=c.hx+Math.cos(a)*r;c.ty=c.hy+Math.sin(a)*r}}
    const mv=c.st===0||c.st===3,gx=c.tx-c.x,gy=c.ty-c.y,gd=Math.hypot(gx,gy);let sp=mv?(c.st===3?3.4:.55):0;if(mv&&gd<.25){c.t=Math.min(c.t,.01);sp=0}
    c.v+=(sp-c.v)*Math.min(1,dt*5);if(c.v>.03&&gd>.05){const ta=Math.atan2(gx,-gy);c.a+=Math.atan2(Math.sin(ta-c.a),Math.cos(ta-c.a))*Math.min(1,dt*6);const nx=c.x+Math.sin(c.a)*c.v*dt,ny=c.y-Math.cos(c.a)*c.v*dt;if(blocked(nx,ny)){c.tx=c.hx;c.ty=c.hy;c.t=Math.min(c.t,1.5);if(c.st===3){c.st=1;c.t=4}}else{c.x=nx;c.y=ny}}
    const k=Math.min(1,dt*3.2);c.w+=((mv?1:0)-c.w)*k;c.z+=((c.st===2?1:0)-c.z)*k;const M=CATS[c.c];c.ph=(c.ph+(c.w>.3?c.v*dt/(M.stride*c.s*(c.v>1.5?1.9:1)):dt/5))%1;c.id=(c.id+dt/M.Ti)%1;
    if(M.n>=16||(dd>5&&dx*fx+dy*fy<-3))continue;O.position.set(c.x,.012,-c.y);O.rotation.set(0,c.a,0);O.scale.setScalar(c.s);O.updateMatrix();M.m.setMatrixAt(M.n,O.matrix);M.an.setXYZW(M.n,c.ph,c.w,c.z,c.id);M.n++}
  for(const M of CATS){M.m.count=M.n;M.m.instanceMatrix.needsUpdate=M.an.needsUpdate=true;M.shells.forEach((x,i)=>{x.count=M.n;x.visible=POST.q>1||i%2===0})}}
/* حركة المرور: كل سيارة تتبع الشارع في مسارها الأيمن وتقف للمشاة */
const TM=[],HLU={value:0},MAXC=22;
function buildTraffic(CARS,CK){  const mk=o=>new T.MeshStandardMaterial(Object.assign({side:T.DoubleSide,vertexColors:true},o)),paint=()=>new T.MeshPhysicalMaterial({side:T.DoubleSide,vertexColors:true,roughness:.42,metalness:.18,clearcoat:1,clearcoatRoughness:.06,envMapIntensity:1.15});
  for(const k of['sedan','suv']){const D=CARS[k],p=new Int16Array(b64(D.p)),n=new Int8Array(b64(D.n)),cc=new Uint8Array(b64(D.c)),ix=new Uint16Array(b64(D.i)),set={k,ms:[]};[[0],[1],[2,6],[3],[7],[4,5,8]].forEach((G,gi)=>{const P_=[],N=[],C=[];for(let t=0;t<ix.length;t+=3)if(G.includes(cc[ix[t]]))for(const i of[ix[t],ix[t+1],ix[t+2]]){const q=new T.Color(CK[cc[i]]).convertSRGBToLinear();P_.push(p[i*3]/8000,p[i*3+1]/8000,p[i*3+2]/8000);N.push(n[i*3]/127,n[i*3+1]/127,n[i*3+2]/127);C.push(q.r,q.g,q.b)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P_,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));
      const m=[paint(),mk({roughness:.05,metalness:.2,envMapIntensity:1.7}),mk({roughness:.8,envMapIntensity:.4}),mk({roughness:.25,metalness:.75,envMapIntensity:1.2}),mk({roughness:.3,metalness:.7,envMapIntensity:1.1}),mk({roughness:.12,envMapIntensity:1.2})][gi];
      if(gi===4){const w=k==='sedan'?[1.44,-1.34,.345]:[1.58,-1.27,.40],sp=new T.InstancedBufferAttribute(new Float32Array(MAXC),1);sp.setUsage(T.DynamicDrawUsage);g.setAttribute('spin',sp);set.sp=sp;m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute float spin;').replace('#include <beginnormal_vertex>',`float ax=position.x>0.?${w[0].toFixed(2)}:${w[1].toFixed(2)},cs=cos(spin),sn=sin(spin);mat2 rw=mat2(cs,sn,-sn,cs);vec3 objectNormal=vec3(rw*normal.xy,normal.z);`).replace('#include <begin_vertex>',`vec2 q0=position.xy-vec2(ax,${w[2].toFixed(3)});vec3 transformed=vec3(rw*q0+vec2(ax,${w[2].toFixed(3)}),position.z);`)};m.customProgramCacheKey=()=>'rim'+k}
      if(gi===5){m.onBeforeCompile=sh=>{sh.uniforms.hl=HLU;sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform float hl;').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vColor*hl;')};m.customProgramCacheKey=()=>'hl'}
      const x=new T.InstancedMesh(g,m,MAXC);if(!gi)for(let i=0;i<MAXC;i++)x.setColorAt(i,new T.Color(1,1,1));x.instanceMatrix.setUsage(T.DynamicDrawUsage);x.frustumCulled=false;x.castShadow=gi<3;x.receiveShadow=true;x.count=0;scene.add(x);set.ms.push(x)});TM.push(set)}}
function drawCars(list){for(const S of TM){let n=0;for(const o of list){if(o.type!==S.k||n>=MAXC)continue;O.position.set(o.x,o.lift||0,-o.y);O.rotation.set(o.roll||0,o.a,o.dip||0,'YXZ');O.scale.set(1,1,1);O.updateMatrix();O.rotation.order='XYZ';for(const m of S.ms)m.setMatrixAt(n,O.matrix);S.ms[0].setColorAt(n,o.paint);S.sp.setX(n,-(o.spin||0));n++}
  for(const m of S.ms){m.count=n;m.instanceMatrix.needsUpdate=true}S.ms[0].instanceColor.needsUpdate=true;S.sp.needsUpdate=true}}
/* المرور والقيادة والمهمات: أنظمة OW من مهارة العالم المفتوح */
let car=null,traffic,roadsG,near=[],hornT=0,lookT=0,trauma=0,missions,mTalk=null,ctxM={};const FREE=[],fixedS=new OW.FixedStep(),INTER={};
const inCar=(c,x,y)=>{const dx=x-c.x,dy=y-c.y;if(dx*dx+dy*dy>9)return false;const ca=Math.cos(c.a),sa=Math.sin(c.a);return Math.abs(dx*ca+dy*sa)<2.5&&Math.abs(-dx*sa+dy*ca)<1.0};
const carBlocked=(x,y)=>blocked(x,y)||traffic.cars.some(c=>inCar(c,x,y))||FREE.some(c=>c!==car&&inCar(c,x,y));
function initPlay(){const paints=['#f2f2ef','#f2f2ef','#e4e3de','#8f9498','#25282c','#5d2320','#b9b2a2','#3d4a58'].map(c=>new T.Color(c).convertSRGBToLinear());
  roadsG=OW.buildRoads(WORLD.r,{blocked,bounds:LIM});const fw=(x,y)=>(x-P.x)*-Math.sin(P.yaw)+(y-P.y)*Math.cos(P.yaw);
  traffic=new OW.Traffic(roadsG,{count:18,rnd,near:80,seen:(x,y)=>fw(x,y)>0,make:()=>({type:rnd()<.45?'suv':'sedan',paint:pick(paints)})});
  for(const c of FREE){c.paint=pick(paints);c.vf=0}
  const L=n=>WORLD.lm.find(l=>l.n.includes(n)),go=(n,text,o={})=>{const l=L(n);return Object.assign({do:'go',x:l.s[0],y:l.s[1],r:6,by:'foot',text},o)},dr=(n,text,o={})=>{const l=L(n),q=OW.nearestLane(roadsG,l.s[0],l.s[1]),p=q.lane.path.at(q.s);return Object.assign({do:'go',x:p.x,y:p.y,r:11,by:'car',text},o)},pts=a=>a.map(n=>{const l=L(n);return {id:n,x:l.s[0],y:l.s[1]}});
  const LIST=[{id:'spice',title:'توصيلة العم صالح',about:'اشترِ البهارات من سوق العلوي ثم أوصلها بالسيارة إلى باب مكة',steps:[go('سوق العلوي','اذهب إلى سوق العلوي واشترِ البهارات'),{do:'wait',seconds:3,text:'البائع يزن لك البهارات'},{do:'enter',text:'اركب سيارة من الشارع'},dr('باب مكة','أوصل البهارات إلى باب مكة، بصدمتين على الأكثر',{maxHits:2})]},
   {id:'photo',title:'مصوّر الرواشين',about:'زر خمسة من بيوت البلد القديمة',steps:[{do:'visit',r:9,text:'زر البيوت القديمة',points:pts(['بيت نصيف','بيت باعشن','بيت المتبولي','بيت الشربتلي','بيت باخش'])}]},
   {id:'gates',title:'أبواب جدة',about:'مرّ على أبواب المدينة الثلاثة',steps:[{do:'visit',r:14,text:'زر أبواب المدينة',points:pts(['باب جديد','باب مكة','باب شريف'])}]},
   {id:'post',title:'بريد عاجل',about:'سباق مع الوقت من مبنى البريد إلى باب جديد',steps:[{do:'enter',text:'اركب سيارة من الشارع'},dr('مبنى البريد','استلم الطرد من مبنى البريد'),dr('باب جديد','أوصل الطرد إلى باب جديد قبل انتهاء الوقت',{time:260})]},
   {id:'cat',title:'القط الضائع',about:'قط برتقالي خرج من بيته قرب مسجد الشافعي',steps:[go('مسجد الشافعي','ابحث قرب مسجد الشافعي'),{do:'visit',r:2.6,text:'اقترب من القط البرتقالي بهدوء',points:[{id:'c',x:0,y:0}]}]}];
  {const l=L('مسجد الشافعي');let b=null;for(let r=9;r<24&&!b;r+=2)for(let k=0;k<16;k++){const a=k*PI/8,x=l.s[0]+Math.cos(a)*r,y=l.s[1]+Math.sin(a)*r;if(!blocked(x,y)&&!blocked(x+.6,y)&&!blocked(x-.6,y)){b=[x,y];break}}b=b||l.s;Object.assign(LIST[4].steps[1].points[0],{x:b[0],y:b[1]});cats.push({c:1,hx:b[0],hy:b[1],x:b[0],y:b[1],a:1,st:1,t:1e9,tx:b[0],ty:b[1],ph:0,id:0,w:0,z:0,v:0,s:1.08,calm:1})}
  missions=new OW.Missions(LIST,(e,m,why)=>{if(e==='step')aim();if(e==='visit'){toast('أحسنت، تابع إلى التالي');aim()}if(e==='pass'){toast('أكملت المهمة: '+m.title);path=[];dest=null;drawDots();ding()}if(e==='fail')toast(why==='time'?'انتهى الوقت، حاول من جديد':'صدمات كثيرة، حاول من جديد')});
  const mt=new T.MeshBasicMaterial({color:0xffc861,transparent:true,opacity:.34,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending,fog:false}),cg=new T.CylinderGeometry(1.3,1.3,42,28,1,true);cg.translate(0,21,0);const m=new T.Mesh(cg,mt);m.visible=false;m.frustumCulled=false;scene.add(m);INTER.beam=m}
function aim(){const t=missions.target({x:P.x,y:P.y});if(!t){path=[];dest=null;drawDots();return}if(!car){auto=false;goTo({n:'هدف المهمة',x:t.x,y:t.y,s:[t.x,t.y]});$('bAuto').hidden=true}else{path=[];dest=null;drawDots()}}
function nearCar(){let b=null,d=3.6;for(const c of FREE){const e=Math.hypot(c.x-P.x,c.y-P.y);if(e<d){d=e;b=c}}const q=traffic.nearest(P.x,P.y,d);return q&&q.v<1.2?q:b}
function useCar(){if(car){if(Math.abs(car.speed)>1.2){toast('أوقف السيارة أولًا');return}const e=car.exit();if(!e){toast('لا يوجد مكان للنزول هنا');return}FREE.push(car);car.vf=car.vl=0;car=null;P.x=e.x;P.y=e.y;V.x=V.y=0;camD=2;drvUI();aim();return}
  const c=nearCar();if(!c)return;const i=FREE.indexOf(c);let q=c;if(i>=0)FREE.splice(i,1);else q=traffic.take(c);car=new OW.Drive({x:q.x,y:q.y,a:q.a,type:q.type,paint:q.paint,blocked:carBlocked,bounds:LIM});auto=false;path=[];dest=null;drawDots();autoUI();$('bAuto').hidden=true;P.pitch=-.05;camD=4;drvUI();if(!INTER.told){INTER.told=1;toast('العصا للتوجيه، والأزرار للبنزين والفرامل')}}
function drvUI(){$('drv').hidden=!car;$('bRun').hidden=$('bView').hidden=!!car;$('bCar').textContent=car?'انزل':'اركب';I.gas=I.brk=0}
function driveStep(dt){const K=I.keys,gas=Math.max(I.gas||0,K.KeyW||K.ArrowUp?1:0,I.my>.45?I.my:0),br=Math.max(I.brk||0,K.KeyS||K.ArrowDown?1:0,I.my<-.45?-I.my:0),st=clamp(I.mx*1.15+(K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0),-1,1),C_={gas,brake:br,steer:st,hand:!!K.Space};
  // الفرملة التلقائية: لا يُدهس أحد
  if(car.vf>.3){const ca=Math.cos(car.a),sa=Math.sin(car.a),lim=2.6+car.vf*.35+car.vf*car.vf/20;for(const f of folk){const dx=f.x-car.x,dy=f.y-car.y;if(Math.abs(dx)>30||Math.abs(dy)>30)continue;const u=dx*ca+dy*sa,v=-dx*sa+dy*ca;if(u>1&&u<lim+1.2&&Math.abs(v)<1.5){C_.gas=0;C_.brake=car.vf>.5?1:0;hornT-=dt;if(hornT<0&&car.vf>2){hornT=3;horn(.12)}break}}}
  let hit=0;const v0=car.vf;fixedS.run(dt,h=>{car.step(C_,h);hit=Math.max(hit,car.hit)});car.maxHit=hit;const ac_=(car.vf-v0)/(dt||1);car.dip=(car.dip||0)+(clamp(ac_*.004,-.03,.02)-(car.dip||0))*Math.min(1,dt*6);car.roll=(car.roll||0)+(clamp(-car.w*car.vf*.0035,-.045,.045)-(car.roll||0))*Math.min(1,dt*5);
  if(hit>2.5){trauma=Math.min(1,trauma+(hit>8?.42:.18));bang(hit)}
  walked+=car.speed*dt;P.x=car.x;P.y=car.y;V.x=V.y=0;V.sp=0;lookT-=dt;if(lookT<0){const w=car.a-PI/2;P.yaw+=Math.atan2(Math.sin(w-P.yaw),Math.cos(w-P.yaw))*Math.min(1,dt*3);P.pitch+=(-.05-P.pitch)*Math.min(1,dt*2)}
  if(car.stuck){const n=OW.nearestLane(roadsG,car.x,car.y),q=n.lane.path.at(n.s);if(!traffic.cars.some(c=>Math.hypot(c.x-q.x,c.y-q.y)<7)){car.place(q.x,q.y,q.a);toast('أعدنا السيارة إلى الطريق')}}}
function stepPlay(dt,t){if(!traffic)return;near.length=0;near.push({x:P.x,y:P.y,r:car?1.7:.45});for(const f of folk)if(!f.still&&Math.abs(f.x-P.x)<90&&Math.abs(f.y-P.y)<90)near.push(f);for(const c of FREE)if(Math.abs(c.x-P.x)<90&&Math.abs(c.y-P.y)<90)near.push({x:c.x,y:c.y,r:1});
  traffic.step(dt,P.x,P.y,near);for(const c of traffic.cars)if(c.horn&&Math.hypot(c.x-P.x,c.y-P.y)<40)horn(.08);
  // السيارات أجسام صلبة للماشي
  if(!car)for(const L of[traffic.cars,FREE])for(const c of L){const ex=P.x-c.x,ey=P.y-c.y;if(ex*ex+ey*ey>12)continue;const ca=Math.cos(c.a),sa=Math.sin(c.a),u=ex*ca+ey*sa,v=-ex*sa+ey*ca;if(Math.abs(u)<2.75&&Math.abs(v)<1.28){const pu=2.75-Math.abs(u),pv=1.28-Math.abs(v);let nx,ny;if(pv<pu){const q=pv*(v<0?-1:1);nx=-sa*q;ny=ca*q}else{const q=pu*(u<0?-1:1);nx=ca*q;ny=sa*q}[P.x,P.y]=collide(P.x+nx,P.y+ny)}}
  const L=car?[...traffic.cars,...FREE,car]:[...traffic.cars,...FREE];drawCars(L);engine(car);
  if(playing){Object.assign(ctxM,{x:P.x,y:P.y,driving:!!car,speed:car?car.speed:V.sp,hit:car?car.maxHit||0:0});missions.step(dt,ctxM);const g=missions.target(ctxM),b=INTER.beam;b.visible=!!g;if(g){b.position.set(g.x,0,-g.y);b.material.opacity=.20+.08*Math.sin(t*3)}
    const can=!!car||!!nearCar();if($('bCar').hidden===can)$('bCar').hidden=!can}}
/* أصوات */
let eng=null;function horn(g){if(!ac)return;for(const f of[392,494]){const o=ac.createOscillator(),q=ac.createGain();o.type='square';o.frequency.value=f*(1+.06*(Math.random()-.5));q.gain.setValueAtTime(g*.5,ac.currentTime);q.gain.linearRampToValueAtTime(0,ac.currentTime+.32);o.connect(q).connect(ac.destination);o.start();o.stop(ac.currentTime+.34)}}
function ding(){if(!ac)return;[523,659,784].forEach((f,i)=>{const o=ac.createOscillator(),q=ac.createGain(),t=ac.currentTime+i*.13;o.frequency.value=f;q.gain.setValueAtTime(.0001,t);q.gain.linearRampToValueAtTime(.16,t+.02);q.gain.exponentialRampToValueAtTime(.001,t+.5);o.connect(q).connect(ac.destination);o.start(t);o.stop(t+.55)})}
function bang(h){if(!ac)return;const n=5000,b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/900);const s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();s.buffer=b;f.type='lowpass';f.frequency.value=420;g.gain.value=clamp(h/12,.15,.6);s.connect(f).connect(g).connect(ac.destination);s.start()}
function engine(c){if(!ac)return;if(!c){if(eng)eng.g.gain.setTargetAtTime(0,ac.currentTime,.12);return}if(!eng){const a=ac.createOscillator(),b=ac.createOscillator(),f=ac.createBiquadFilter(),g=ac.createGain();a.type='sawtooth';b.type='triangle';f.type='lowpass';f.frequency.value=340;g.gain.value=0;a.connect(f);b.connect(f);f.connect(g).connect(ac.destination);a.start();b.start();eng={a,b,f,g}}
  const v=Math.abs(c.vf),G=v/5,k=G<1?G:.45+.55*(G%1),h=38+k*52,t=ac.currentTime;eng.a.frequency.setTargetAtTime(h,t,.06);eng.b.frequency.setTargetAtTime(h*1.51,t,.06);eng.f.frequency.setTargetAtTime(240+v*28,t,.1);eng.g.gain.setTargetAtTime(.05+Math.min(.05,v*.004),t,.1)}
'''
r("const folk=[],KINDS=",JS+"\nconst folk=[],KINDS=")
r("cars.forEach((c,i)=>{c[4]=","{const S=cars.slice().sort(()=>rnd()-.5);for(const c of S){if(FREE.length>=16)break;if(FREE.every(f=>Math.hypot(f.x-c[0],f.y-c[2])>55)){FREE.push({x:c[0],y:c[2],a:c[3],type:rnd()<.5?'suv':'sedan',spin:0});cars.splice(cars.indexOf(c),1)}}}cars.forEach((c,i)=>{c[4]=")
r("for(const c of cars)rectSolid(c[0],c[2],4.95,1.95,c[3]);","buildTraffic(CARS,CK);for(const c of cars)rectSolid(c[0],c[2],4.95,1.95,c[3]);")
s=s.replace("MT=[new T.MeshStandardMaterial({side:T.DoubleSide,vertexColors:true,roughness:.24,metalness:.12,envMapIntensity:1.25})","MT=[new T.MeshPhysicalMaterial({side:T.DoubleSide,vertexColors:true,roughness:.42,metalness:.18,clearcoat:1,clearcoatRoughness:.06,envMapIntensity:1.15})",1)
r("if(rnd()<.45)cars.push([x,0,y,a])","if(rnd()<.6)cars.push([x,0,y,a])")
r("SHL.value.setRGB(","HLU.value=[0,2.2,2.6][n];SHL.value.setRGB(")
# كاميرا أنعم: تلحق باللاعب بتأخر خفيف وتتسع عند الجري
r("const s=Math.sin(P.yaw),c=Math.cos(P.yaw),cp=Math.cos(P.pitch),sR=playing?.42:.75,px=P.x+c*sR,py=P.y+s*sR","if(Math.hypot(SM.x-P.x,SM.y-P.y)>3){SM.x=P.x;SM.y=P.y}SM.x+=(P.x-SM.x)*Math.min(1,dt*9);SM.y+=(P.y-SM.y)*Math.min(1,dt*9);const s=Math.sin(P.yaw),c=Math.cos(P.yaw),cp=Math.cos(P.pitch),sR=playing?.42:.75,px=SM.x+c*sR,py=SM.y+s*sR")
r("!camHit(P.x+c*(sR+.25),P.y+s*(sR+.25)),X=ok?px:P.x,Y=ok?py:P.y,want=playing?camR:2.6","!camHit(SM.x+c*(sR+.25),SM.y+s*(sR+.25)),X=ok?px:SM.x,Y=ok?py:SM.y,want=playing?camR+HA.r*.5:2.6")
r("let third=true,camD=3,camR=3.1;","let third=true,camD=3,camR=3.1;const SM={x:0,y:0};")
s=s.replace("__g={folk,","__g={folk,cats,HI,loadHi,",1)
r("الشخصيات من MakeHuman ووجوههم من مسح ضوئي حقيقي (Lee Perry-Smith، برخصة CC BY 3.0) مع تعديل","الشخصيات من MakeHuman، وملامحهم مولّدة من نموذج ICT-FaceKit (رخصة MIT) ومسح Lee Perry-Smith (رخصة CC BY 3.0) مع تعديل")

r("giInit();POST.init()","initPlay();giInit();POST.init()")
r("function move(dt){\n","function move(dt){if(car)return driveStep(dt);\n")
r("  stepPeople(dt,t);","  stepPeople(dt,t);if($('map').hidden)stepPlay(dt,t);")
r("const vis=third&&camD>.75;","const vis=(third&&camD>.75||!playing)&&!car;")
r("if(third&&playing||!playing){","if((third||car)&&playing||!playing){")
r("sR=playing?.42:.75,px=SM.x","sR=car?0:playing?.42:.75,px=SM.x")
r("want=playing?camR+HA.r*.5:2.6","want=car?6.6+Math.min(1.6,car.speed*.09):playing?camR+HA.r*.5:2.6")
r("Math.max(.35,1.62-Math.sin(P.pitch)*camD)","Math.max(.35,(car?2.15:1.62)-Math.sin(P.pitch)*camD)")
r("cam.rotation.set(P.pitch,P.yaw,0)}\n","cam.rotation.set(P.pitch-(car?.06:0),P.yaw,0)}\n")
r("sky.position.copy(cam.position);","{const F=(innerWidth<innerHeight?78:66)+(REDUCED?0:car?Math.min(6,car.speed*.3):HA.r*5);if(Math.abs(cam.fov-F)>.05&&!window.__fov){cam.fov+=(F-cam.fov)*Math.min(1,dt*4);cam.updateProjectionMatrix()}if(trauma>0){trauma=Math.max(0,trauma-dt*1.4);if(!REDUCED){const q=trauma*trauma;cam.rotation.z+=q*.05*Math.sin(t*41);cam.position.y+=q*.12*Math.sin(t*53)}}}sky.position.copy(cam.position);")
r("const SM={x:0,y:0};","const SM={x:0,y:0},REDUCED=matchMedia('(prefers-reduced-motion:reduce)').matches;")
r("else s=`مشيت","else if(missions&&missions.now){const L=missions.left();s=missions.text()+(L!=null?'، باقٍ '+num(L)+' ثانية':'')}else s=`مشيت")
r("else if(dest&&path.length){","else if(dest&&path.length&&!(missions&&missions.now)){")
r("night:isNight});","night:isNight,missions:missions&&missions.save()});")
r("walked=s.walked||0;","walked=s.walked||0;if(s.missions)missions.load(s.missions);")
r("if(e.code==='KeyM')","if(e.code==='KeyF'){useCar();return}if(e.code==='KeyM')")
r("/^(Arrow|Key[WASD]|Shift)/","/^(Arrow|Key[WASD]|Shift|Space)/")
r("if(e.code.startsWith('Arrow'))e.preventDefault()","if(/^(Arrow|Space)/.test(e.code))e.preventDefault()")
r("function look(dx,dy){","function look(dx,dy){lookT=1.6;")
r('  <button id="bRun" aria-pressed="false">جري</button>\n</div>','  <button id="bRun" aria-pressed="false">جري</button>\n  <button id="bMis">مهمات</button>\n  <button id="bCar" hidden>اركب</button>\n</div>\n<div class="ui" id="drv" hidden><button id="dB">فرامل</button><button id="dG">بنزين</button></div>\n<div class="ui" id="mis" hidden role="dialog" aria-label="المهمات"><h2>المهمات</h2><div id="ml"></div><button id="mq">إغلاق</button></div>')
r("#stick{left:26px;","#bCar{background:var(--door)!important;font-size:19px;min-height:54px}\n#drv{right:12px;bottom:calc(18px + env(safe-area-inset-bottom));display:flex;gap:12px}\n#drv button{width:84px;height:84px;border-radius:50%;padding:0;touch-action:none}#dG{background:var(--door)}\n#drv:not([hidden])~#mis{z-index:9}#acts.dv{bottom:calc(118px + env(safe-area-inset-bottom))}\n#mis{left:12px;right:12px;top:calc(140px + env(safe-area-inset-top));max-width:440px;max-height:60vh;overflow:auto;margin-inline:auto;background:var(--stone);color:var(--ink);border-radius:14px;padding:16px;z-index:9;box-shadow:0 8px 30px #0007;touch-action:pan-y}\n#mis h2{font-size:28px;margin-bottom:8px}#ml{display:grid;gap:10px;margin-bottom:12px}#ml button{display:block;width:100%;text-align:start;padding:10px 14px;background:var(--wood)}#ml b{display:block;font:400 20px Lalezar,Tahoma,sans-serif}#ml span{font-weight:400;font-size:14px}#ml button[disabled]{background:#cbb994;color:var(--ink)}#mq{background:#dccbad;color:var(--ink)}\n#stick{left:26px;")
r("function drvUI(){","""function openMis(){const l=$('ml');l.textContent='';const N=missions.now;for(const m of missions.list){const b=document.createElement('button'),h=document.createElement('b'),p=document.createElement('span'),on=N&&N.m===m,dn=missions.done.has(m.id);h.textContent=m.title;p.textContent=on?'جارية الآن، المس لإلغائها':dn?'أكملتها':m.about;b.append(h,p);b.disabled=dn||!!N&&!on;b.onclick=()=>{$('mis').hidden=true;if(on){missions.now=null;aim2();toast('ألغيت المهمة')}else{missions.start(m.id)}};l.append(b)}$('mis').hidden=false}
const aim2=()=>{path=[];dest=null;drawDots()};
function drvUI(){$('acts').classList.toggle('dv',!!car);""")
r("$('go').onclick=begin;","$('go').onclick=begin;$('bCar').onclick=useCar;$('bMis').onclick=()=>$('mis').hidden?openMis():$('mis').hidden=true;$('mq').onclick=()=>$('mis').hidden=true;{const hold=(id,k)=>{const b=$(id),on=e=>{e.preventDefault();audio();try{b.setPointerCapture(e.pointerId)}catch(_){}I[k]=1},off=()=>{I[k]=0};b.addEventListener('pointerdown',on);for(const n of['pointerup','pointercancel','lostpointercapture'])b.addEventListener(n,off)};hold('dG','gas');hold('dB','brk');const rel=()=>{I.gas=I.brk=0;I.keys={}};addEventListener('blur',rel);document.addEventListener('visibilitychange',rel)}")
r("وShift للجري، وM للخريطة","وShift للجري، وF لركوب سيارة، وM للخريطة")
r("امشِ بحرية في جدة التاريخية","امشِ وقُد بحرية في جدة التاريخية")
s=s.replace("__g={folk,","__g={useCar,OW,FREE,get car(){return car},get traffic(){return traffic},get missions(){return missions},folk,",1)
kit=''.join('<script>\n'+open('kit/'+f).read().replace('</script','<\\/script')+'</script>\n' for f in('ow-roads.js','ow-drive.js','ow-traffic.js','ow-missions.js'))
k=s.index('<script src="world.js"');s=s[:k]+kit+s[k:]
# ---------- بسطات السوق: ثلاثة أنواع مجسمة ----------
r("  const K=[];let P,SC=[","  GK={P_,sack,mound,jar,box,cyl,L,hv};const K=[];let P,SC=[")
r("function buildShops(){","let GK;function buildShops(){")
a=s.index("  // أكياس خيش وبهارات وصناديق خشب");b=s.index("  // نخيل على الشوارع الكبرى")
s=s[:a]+r'''  // بسطات: بهارات، وخضار وفواكه على مدرج خشبي، وطواقٍ وسلال
  {const {P_,sack,mound,jar,box,cyl:cy,L:lt,hv}=GK,SC=['#a5431c','#c78f22','#77702f','#6b3018','#b9a06c','#43281a','#8c2f1f','#d2ab4c'],S=[P_(),P_(),P_()];
   {const P=S[0];for(let i=0;i<5;i++){sack(P,-.98+i*.50,0,.34,.235,.42,SC[i]);sack(P,-.98+i*.50+.05,0,-.16,.24,.70,SC[(i+3)%8])}for(let i=0;i<4;i++)jar(P,-2.3+i*.28,.76,-.25,.10,.24,SC[(i*2+1)%8]);P.add(bx(1.3,.05,.75,-1.95,.73,-.1),'#7a5a3c',0,.7);for(const x of[-2.52,-1.38])for(const z of[-.42,.2])P.add(bx(.05,.72,.05,x,.36,z),'#5f4630',0,.75);for(let i=0;i<3;i++)mound(P,-2.35+i*.42,.755,.12,.17,.13,SC[(i*3+2)%8])}
   {const P=S[1],FR=[['#c4682a',.042,1],['#a8352a',.040,1],['#d9b13c',.045,1.25],['#5d7a35',.038,1],['#7a4a6a',.040,1.3],['#c9a24a',.036,1.5],['#8f3a2a',.034,1.2],['#6c8a3e',.05,1]];for(let r=0;r<2;r++)for(let c=0;c<4;c++){const x=-2.35+c*.66,z=.32-r*.46,y=.46+r*.24,[col,rd,el]=FR[(c+r*4)%8];for(const s of[-1,1]){P.add(bx(.62,.15,.02,x,y+.075,z+s*.20),'#8a6a48',0,.8);P.add(bx(.02,.15,.40,x+s*.30,y+.075,z),'#7a5c3e',0,.8)}P.add(bx(.6,.02,.4,x,y+.01,z),'#5f4630',0,.85);for(let k=0;k<30;k++){const lay=k<18?0:k<27?1:2,m=lay?3:6,g=new T.SphereGeometry(rd*(.92+.16*hv(k,c)),8,6);g.scale(1,1,el);g.rotateY(hv(k,c+r)*3);g.translate(x+((k%m)-(m-1)/2)*.094*(lay?1.1:1)+(hv(k,3)-.5)*.02,y+.05+rd+lay*.055,z+((k/m|0)%3-1)*.105+(hv(k,4)-.5)*.02);P.add(g,col,0,.45,.85+.3*hv(k,r))}}
    for(const x of[-2.6,-.12])for(const z of[.5,-.4])P.add(bx(.05,z>0?.46:.72,.05,x,z>0?.23:.36,z),'#5f4630',0,.8);P.add(bx(2.6,.05,.06,-1.36,.44,.52),'#6d523a',0,.75);for(let i=0;i<2;i++){sack(P,.30+i*.52,0,.05,.24,.52,['#b9a06c','#7d5a34'][i])}}
   {const P=S[2];P.add(bx(2.5,.05,.95,-1.35,.74,0),'#3b5a52',0,.95);P.add(bx(2.52,.5,.02,-1.35,.50,.48),'#3b5a52',0,.95);for(const x of[-2.5,-.2])for(const z of[-.4,.4])P.add(bx(.05,.72,.05,x,.36,z),'#5f4630',0,.8);for(let i=0;i<16;i++)for(let k=0;k<3+(hv(i)*3|0);k++)P.add(lt([[.082,0],[.086,.03],[.08,.058],[.05,.068],[0,.07]],-2.4+(i%8)*.30,.765+k*.028,-.24+(i/8|0)*.34,16),['#ece7da','#ddd3bd','#2a2826','#7a2f33'][(i*3)%4],0,.92);for(let i=0;i<4;i++){const h=.22+.14*hv(i);P.add(lt([[0,0],[.16,0],[.21,h*.6],[.20,h],[.185,h],[.19,h*.6],[.15,.02],[0,.02]],.25+i*.42-(i>1?.63:0),i>1?.0:0,i>1?.42:-.1,18),['#b08d5a','#9a7544','#c2a06c','#8a6238'][i],0,.95)}}
   for(const q of st){q[4]=rnd()*3|0;rectSolid(q[0],q[2],2.6,1.1,q[3]);const a=q[3];rectSolid(q[0]-1.5*Math.cos(a),q[2]-1.5*Math.sin(a),2.2,1.1,a)}
   S.forEach((P,i)=>instanced(merge(P),mats.shop,st.filter(q=>q[4]===i),(o,it,c)=>{o.rotation.y=it[3];c.setRGB(1,1,1);return true},50,true,40))}
'''+s[b:]

# ---------- قائمة قريبة من الناس بدل فحص الجميع كل إطار ----------
r("for(const f of folk){const dd=","refreshFolk();for(const f of ACT){const dd=")
s=s.replace("for(const f of folk){const dx=f.x-car.x","for(const f of ACT){const dx=f.x-car.x").replace("for(const f of folk)if(!f.still&&Math.abs(f.x-P.x)<90","for(const f of ACT)if(!f.still&&Math.abs(f.x-P.x)<90")
r("const HI={};","const HI={},ACT=[];let acX=1e9,acY=0;function refreshFolk(){if(Math.hypot(P.x-acX,P.y-acY)<9)return;acX=P.x;acY=P.y;ACT.length=0;for(const f of folk)if(!f.still||Math.abs(f.x-acX)<76&&Math.abs(f.y-acY)<76)ACT.push(f)}")
# نخيل أدق
r("for(let k=0;k<20;k++){const g=new T.PlaneGeometry(1,3.3,1,6)","for(let k=0;k<38;k++){const g=new T.PlaneGeometry(.78,3.3,2,8)")
r("up=k%2?.2:1.0;","up=[.1,.75,1.35,1.7][k%4];")
r("7+t*(1.2+up)-t*t*(2.7-up*.8),.08+t*(3.0-up*.5))","7+t*(1.0+up)-t*t*(2.9-up*.75)-Math.abs(q.getX(i))*.35,.08+t*(3.0-up*.75))")
r("g.rotateY(k*PI*2/20+(k%3)*.12)","g.rotateY(k*2.399+(k%3)*.12)")
r("F.push([g,k%2?'#e8f0d8':'#ffffff'])","F.push([g,['#8d9a78','#a9b48f','#7c8b69'][k%3]])")
r("'#8a6b48']];for(let k=0;k<8;k++)P.push([cyl(.27,.2,.16,0,.5+k*.85,0),'#7a5f42'])","'#6b5946']];for(let k=0;k<17;k++)P.push([cyl(.265-k*.004,.205-k*.003,.30,0,.35+k*.41,0),k%2?'#5f4f3e':'#73614c'])")
r("cullV();GI.giC.value.copy(cam.position);POST.render()","cullV();GI.giC.value.copy(cam.position);if(!window.__nd)POST.render()")
s=s.replace("__g={useCar,","__g={PARK,useCar,near:()=>!!nearCar(),driveInput:I,goMission:id=>missions.start(id),saveNow:()=>{sv=24;save()},",1)
