"""زخارف بيت نصيف على جميع المباني، وأنوار السيارات وانعكاس المدينة عليها، ووقوفها مع اتجاه الشارع"""
s=open('index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:raise SystemExit(f'p6 {c}!={n}: {a[:130]}')
    s=s.replace(a,b)
# ==== المباني ====
r("FM.kind(n,LU(D).map(G=>[lmGeo(D,G),bm]),null,58,0,MODR[n[0]]||420,0,true)}","{const T_=n[0]==='T'?(MOB?{T0:[34,200],T1:[36,200],T2:[80,160],T3:[80,160],T4:[40,200],T5:[40,70]}:{T0:[48,260],T1:[52,300],T2:[95,200],T3:[95,200],T4:[62,300],T5:[50,90]})[n]:[58,MODR[n[0]]||420];FM.kind(n,LU(D).map(G=>[lmGeo(D,G),bm]),null,T_[0],0,T_[1],0,true);if(/T[0145]/.test(n))FM.k[n].sh=false}}")
r("const old=st<4,W1=WALL[st],h=GH+(fl-1)*FH,","const HB=(CURB*7919+13)%101,AR=st<4&&HB%5!==0&&HB%5!==3,old=st<4,W1=WALL[st],h=GH+(fl-1)*FH,")
r("if(!nas){const rw=(f+Math.round(vo*2))%2,cl=(Math.round(uo*4)+b)%4;FM.add('V'+(f*5+b*3+i)%3,","if(!nas){const rw=(f+Math.round(vo*2))%2,cl=(Math.round(uo*4)+b)%4;FM.add('V'+(AR?[3,4,5,4,3][(f*3+b*2+i+HB)%5]:(f*5+b*3+i)%3),")
r("smp(W0,(cl+.5)/4,1-(rw+.36)/2,.06,.05))}relief(W0,cx,cy,ax,ay,ux,uy,nx,ny,c0-.60*ks,","AR?[Math.min(1,col.r*1.02),col.g,col.b*.97]:smp(W0,(cl+.5)/4,1-(rw+.36)/2,.06,.05))}if(AR&&!nas)continue;relief(W0,cx,cy,ax,ay,ux,uy,nx,ny,c0-.60*ks,")
r("      if(e){const b=bin('ao',cx,cy),w=1.15,","""      if(!nas&&!mosque&&!sp&&fl>1&&L>2.2){const ux=(bx-ax)/L,uy=(by-ay)/L,bw=L/bays,ks=bw/BAY,a=Math.atan2(nx,-ny),c=[Math.min(1,col.r),Math.min(1,col.g),Math.min(1,col.b)],at=(n,s,z,k=ks)=>FM.add(n,ax+ux*s,ay+uy*s,a,1,k,z,c),ac=MODW[W1]==='A'||MODW[W1]==='C';
       for(let b=0;b<bays;b++){const c0=(b+.5)*bw;at(old?'T2':'T3',c0,old?h+par+.04:h+par-.42);if(plain)continue;if(old&&HB%4||ac&&HB%3)for(let f=0;f<fl-1;f++)at(old&&HB%2?'T0':'T1',c0,GH+f*FH+3.13)}
       if(!plain&&ac)for(let b=0;b<=bays;b++)for(let f=0;f<fl-1;f++)at('T4',Math.max(.17,Math.min(L-.17,b*bw)),GH+f*FH,1);
       if(!plain&&old&&e!==2)for(let b=0;b<bays;b++)if((b+i+HB)%2===0){const s=Math.min(L-.3,(b+.5)*bw+1.12*ks);at('T5',s,2.72,1);LX.push([ax+ux*s+nx*.5,ay+uy*s+ny*.5,2.6,1.1])}}
      if(e){const b=bin('ao',cx,cy),w=1.15,""")
r("      const a=Math.atan2(uy,ux);boxTo('pl',(ax+bx)/2+nx*.06,","      if(MO&&!qs&&!jf){const H_=(p[0]*7|0)+70000,a=Math.atan2(nx,-ny),c=[Math.min(1,col.r),Math.min(1,col.g),Math.min(1,col.b)],ac=MO==='A'||MO==='C';for(let b=0;b<bays;b++){const s=(b+.5)*bw;FM.add('T3',ax+ux*s,ay+uy*s,a,1,ks,h+.44,c);if(ac&&H_%3)for(let f=0;f<fl-1;f++)FM.add('T1',ax+ux*s,ay+uy*s,a,1,ks,GH+f*FH+3.13,c)}if(ac)for(let b=0;b<=bays;b++){const s=Math.max(.17,Math.min(L-.17,b*bw));for(let f=0;f<fl-1;f++)FM.add('T4',ax+ux*s,ay+uy*s,a,1,1,GH+f*FH,c)}}\n      const a=Math.atan2(uy,ux);boxTo('pl',(ax+bx)/2+nx*.06,")
# ==== وقوف السيارات: موازية للرصيف وباتجاه سير مسارها ====
r("(x,y,a,r)=>{if(rnd()<.6&&!nearTurn(x,y,r))cars.push([x,0,y,a])}","(x,y,a,r,cx,cy,side)=>{if(rnd()<.6&&!nearTurn(x,y,r)){const q=r[3],D=(X,Y)=>{let m=1e9;for(let i=0;i+3<q.length;i+=2){const dx=q[i+2]-q[i],dy=q[i+3]-q[i+1],t=clamp(((X-q[i])*dx+(Y-q[i+1])*dy)/(dx*dx+dy*dy||1),0,1);m=Math.min(m,Math.hypot(X-q[i]-dx*t,Y-q[i+1]-dy*t))}return m},h=side>0?a+PI:a,c=Math.cos(h),s=Math.sin(h),o=r[2]/2-1.08,X=x+(cx-x)*(1-o/(r[2]/2-.95)),Y=y+(cy-y)*(1-o/(r[2]/2-.95)),e=[2.3,-2.3].map(k=>D(X+c*k,Y+s*k)-o);if(Math.max(...e)<.32&&Math.min(...e)>-.32)cars.push([X,0,Y,h])}}")
r("a:c[3]+(rnd()<.5?PI:0),type:pickCar(),paint:carPaint()","a:(rnd(),c[3]),pk:PARK.length%4===1?1:0,type:pickCar(),paint:carPaint()")
# ==== الأنوار ====
r("const TM=[],HLU={value:0};","const TM=[],HLU={value:0},CBU={t:{value:null},p:{value:new T.Vector3()},k:{value:0}};")
r("drawFleet(L);{const on=car&&isNight>0?1:0;GI.cH.value.w=on*(isNight===1?.55:1);if(on){const D=TM[CTY.indexOf(car.type)].D,c=Math.cos(car.a),q=Math.sin(car.a);GI.cH.value.set(car.x+c*(D.L/2+.05),.72,-(car.y+q*(D.L/2+.05)),GI.cH.value.w);GI.cD.value.set(c,-.035-(car.dive||0),-q,D.W*.68)}}",
"""drawFleet(L);{let k=car;if(!k&&isNight>0){let m=1e9;for(const o of TR.cars){const d=Math.hypot(o.x-P.x,o.y-P.y);if(d<55){const w=d-(o===NHC?6:0);if(w<m){m=w;k=o}}}NHC=k}const on=k&&isNight>0?1:0,near=k?Math.hypot(k.x-P.x,k.y-P.y):0;GI.cH.value.w=on*(isNight===1?.55:1)*(k===car?1:.30*(1-smo(38,55,near)));if(on){const D=TM[CTY.indexOf(k.type)].D,c=Math.cos(k.a),q=Math.sin(k.a);GI.cH.value.set(k.x+c*(D.L/2+.05),.72,-(k.y+q*(D.L/2+.05)),GI.cH.value.w);GI.cD.value.set(c,-.035-(k.dive||0),-q,D.W*.68)}}cubeStep();""")
r("function drawCars(){","""let NHC=null,FLR=null,FN=0;
// وهج الكشافات والأنوار الخلفية: يشتد كلما واجهت السيارة العين
function flare(x,y,z,s,rr,gg,bb){if(!FLR){const g=new T.PlaneGeometry(1,1),[c,q]=cv(64,64),R_=q.createRadialGradient(32,32,0,32,32,32);R_.addColorStop(0,'rgba(255,255,255,1)');R_.addColorStop(.10,'rgba(255,255,255,.75)');R_.addColorStop(.30,'rgba(255,255,255,.16)');R_.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle='#000';q.fillRect(0,0,64,64);q.fillStyle=R_;q.fillRect(0,0,64,64);
  FLR=new T.InstancedMesh(g,new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false}),220);FLR.instanceMatrix.setUsage(T.DynamicDrawUsage);for(let i=0;i<220;i++)FLR.setColorAt(i,new T.Color(1,1,1));FLR.frustumCulled=false;FLR.renderOrder=18;scene.add(FLR)}
 if(FN>=220)return;O.position.set(x,y+(cam.position.y-y)/Math.max(.6,Math.hypot(cam.position.x-x,cam.position.z+z))*.34,-z);O.quaternion.copy(cam.quaternion);O.scale.set(s,s,s);O.updateMatrix();FLR.setMatrixAt(FN,O.matrix);const a=FLR.instanceColor.array;a[FN*3]=rr;a[FN*3+1]=gg;a[FN*3+2]=bb;FN++}
function carFlares(o,D,lit,br,tn){const c=Math.cos(o.a),s=Math.sin(o.a),dx=cam.position.x-o.x,dy=-cam.position.z-o.y,d=Math.hypot(dx,dy)||1,f=(dx*c+dy*s)/d,n=isNight,A_=D.lh||[D.L/2,.72,D.W*.72],B_=D.lt||[-D.L/2,.85,D.W*.72],h=A_[1],pk=lit?1:.22,
  at=(u,v)=>[o.x+c*u-s*v+dx/d*.34,o.y+s*u+c*v+dy/d*.34],nearK=smo(1.5,6,d);
  if(f>.08&&(n||lit)){const k=Math.pow(f,3)*pk*nearK*(n===0?.14:n===1?.6:.85),z=(n?.42:.26)+Math.min(1.4,d*.026);for(const v of[-A_[2],A_[2]]){const p=at(A_[0]+.10,v);flare(p[0],h,p[1],z*(.5+f*.8),k*1.8,k*1.52,k*1.08)}}
  if(f<-.08){const k=Math.pow(-f,1.5)*nearK*((n?.45:0)*pk+br*(n?.7:.5)),z=.30+Math.min(.8,d*.016)+br*.12;if(k>.02)for(const v of[-B_[2],B_[2]]){const p=at(B_[0]-.10,v);flare(p[0],B_[1],p[1],z,k*1.35,k*.07,k*.04)}}
  if(tn&&(performance.now()/380|0)%2){for(const u of[1,-1])if(u*f>-.25){const p=at(u*(D.L/2+.02),tn*(D.W-.10));flare(p[0],u>0?h:B_[1],p[1],.42+Math.min(.5,d*.01),1.5,.62,.06)}}}
// انعكاس المدينة: مكعب يُصوَّر حول أقرب سيارة، وجهًا في كل إطار
const CB={a:null,b:null,cc:null,i:-1,x:1e9,y:0,n:-1,hr:-9,t:0,skip:0};
function cubeStep(){if(LV<1)CBU.k.value=0;if(LV<1||INS||POST.lost)return;const now=performance.now();let tx=car;if(!tx){let m=45;for(const o of TR.cars){const d=Math.hypot(o.x-P.x,o.y-P.y);if(d<m){m=d;tx=o}}for(const o of PARK)if(!o.gone){const d=Math.hypot(o.x-P.x,o.y-P.y);if(d<m-4){m=d;tx=o}}}
 if(CB.i<0){if(!tx)return;const mv=Math.hypot(tx.x-CB.x,tx.y-CB.y);if(!(CB.n!==isNight||Math.abs(DAY.h-CB.hr)>.6||mv>(car?(MOB?16:8):(MOB?26:16)))||now-CB.t<(MOB?700:260)&&CB.n===isNight)return;CB.i=0;CB.x=tx.x;CB.y=tx.y;CB.n=isNight;CB.hr=DAY.h;CB.t=now}
 if(MOB&&(CB.skip^=1))return;
 if(!CB.a){const N=MOB?96:192,mk=()=>new T.WebGLCubeRenderTarget(N,{format:T.RGBAFormat,type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter});CB.a=mk();CB.b=mk();CB.cc=new T.CubeCamera(.25,420,CB.a);scene.add(CB.cc)}
 const hid=[],off=m=>{if(m&&m.visible){m.visible=false;hid.push(m)}};for(const S of TM)for(const k in S.m){off(S.m[k].x);off(S.m[k].gx)}off(CSH);off(CPL);off(FLR);off(glow);if(hero)for(const m of[hero.m,hero.rg,hero.head])if(m&&m.isObject3D)off(m);for(const l of(LEDS.q||[]))off(l);
 const sh=[];for(const f of far)if(f.on&&!f.m.visible&&!f.st){f.m.visible=true;sh.push(f.m)}
 const C=CB.cc,cx=CB.x,cy=CB.y,am=renderer.shadowMap.autoUpdate,sk=sky.position.clone();C.position.set(cx,1.15,-cy);C.updateMatrixWorld();sky.position.copy(C.position);sky.updateMatrixWorld();renderer.shadowMap.autoUpdate=false;const tg=CB.b;tg.texture.generateMipmaps=CB.i===5;renderer.setRenderTarget(tg,CB.i);renderer.render(scene,C.children[CB.i]);renderer.setRenderTarget(null);renderer.shadowMap.autoUpdate=am;sky.position.copy(sk);sky.updateMatrixWorld();
 for(const m of hid)m.visible=true;for(const m of sh)m.visible=false;if(++CB.i>5){CB.i=-1;CB.b=CB.a;CB.a=tg;CBU.t.value=tg.texture;CBU.p.value.set(cx,1.15,-cy);CBU.k.value=1}}
function drawCars(){""")
r("CSH.count=CPL.count=0;for(const o of L)drawCar(o,1);","CSH.count=CPL.count=0;FN=0;for(const o of L)drawCar(o,1);")
r("if(!o.gone)drawCar(o,0);CSH.instanceMatrix","if(!o.gone)drawCar(o,0);if(FLR){FLR.count=FN;FLR.visible=FN>0;FLR.instanceMatrix.needsUpdate=FLR.instanceColor.needsUpdate=true}if(CPL.instanceColor)CPL.instanceColor.needsUpdate=true;CSH.instanceMatrix")
r("M.sp.setXYZW(M.n,-(o.spin||0),o.steer?-o.steer*.45:0,lit?1:0,br);M.n++;","M.sp.setXYZW(M.n,-(o.spin||0),o.steer?-o.steer*.45:0,lit?1:o.pk?.30:0,br);M.n++;if(d<150&&(lit||o.pk&&isNight)){let tn=0;if(lit){const ra=o._a===undefined?0:Math.atan2(Math.sin(o.a-o._a),Math.cos(o.a-o._a));o._a=o.a;o.tr=(o.tr||0)*.94+ra*.06*60;tn=o===car?(Math.abs(o.steer||0)>.45&&Math.abs(o.vf||0)<9?(o.steer>0?1:-1):0):Math.abs(o.tr)>.12?Math.sign(o.tr):0}carFlares(o,S.D,lit,br,tn)}")
i=s.index("if(lit&&o!==car&&HLU.value>0&&d<85&&CPL.count<26){");j=s.index("\n",i);print('CPL:',s[i:j][:700])
r("color:new T.Color(.15,.135,.105)}),26);","color:new T.Color(1,1,1)}),64);for(let i=0;i<64;i++)CPL.setColorAt(i,new T.Color(1,1,1));")
s=s[:s.index("if(lit&&o!==car&&HLU.value>0&&d<85&&CPL.count<26){")]+"""if(lit&&HLU.value>0&&d<95&&CPL.count<62){const n=isNight===1?.62:1,c=Math.cos(o.a),q=Math.sin(o.a),a=CPL.instanceColor.array,put=(f,L_,W_,r_,g_,b_)=>{O.rotation.set(0,o.a+(f<0?PI:0),0);O.position.set(o.x+c*S.D.L*.47*f,.105,-(o.y+q*S.D.L*.47*f));O.scale.set(L_,1,W_);O.updateMatrix();const i=CPL.count++;CPL.setMatrixAt(i,O.matrix);a[i*3]=r_*n;a[i*3+1]=g_*n;a[i*3+2]=b_*n};
   if(o!==car)put(1,15,6.0,...(o===NHC?[.10,.088,.066]:[.27,.235,.17]));const k=.045+br*.11;put(-1,4.4+br*1.2,3.4,k,k*.05,k*.03)}O.rotation.set(0,0,0,'XYZ');O.scale.set(1,1,1)}"""+s[s.index("\nfunction drawFleet"):]
r("g.setIndex(new T.BufferAttribute(I,1));return g};\n  for(const k of CTY)","g.setIndex(new T.BufferAttribute(I,1));if(!d.q_){for(const [m,nm] of[[6,'lh'],[7,'lt']]){let x=0,y=0,z=0,n_=0;for(let i=0;i<N;i++)if(W[i*2]===m&&P[i*3+1]>.56&&P[i*3]*(m===6?1:-1)>1){x+=P[i*3];y+=P[i*3+1];z+=Math.abs(P[i*3+2]);n_++}if(n_)LMP[nm]=[x/n_,y/n_,z/n_]}}return g};\n  const LMP={};for(const k of CTY)")
r("sp=new T.InstancedBufferAttribute(new Float32Array(cap*4),4);","sp=new T.InstancedBufferAttribute(new Float32Array(cap*4),4);if(lod==='hi'){D.lh=LMP.lh;D.lt=LMP.lt;delete LMP.lh;delete LMP.lt}")
# ==== خامة السيارة: مكعب المدينة، وعدسات أوضح ====
r("sh.uniforms.hl=HLU;sh.uniforms.skT=SKU.tx;","sh.uniforms.hl=HLU;sh.uniforms.cbT=CBU.t;sh.uniforms.cbP=CBU.p;sh.uniforms.cbK=CBU.k;sh.uniforms.skT=SKU.tx;")
r("uniform float hl;uniform sampler2D skT;uniform vec2 skO;varying vec4 vC_;","uniform float hl,cbK;uniform samplerCube cbT;uniform vec3 cbP;uniform sampler2D skT;uniform vec2 skO;varying vec4 vC_;")
r("k=mix(gr,k,smoothstep(-.03,.015,d.y));float f=.045+.955*pow(1.-clamp(dot(vd,normal),0.,1.),5.);gl_FragColor.rgb+=k*min(f*1.15,.75)*rf","""k=mix(gr,k,smoothstep(-.03,.015,d.y));vec3 dd=d;if(cbK>.5){vec3 wp=cameraPosition-(vec4(vViewPosition,0.)*viewMatrix).xyz,rp=wp-cbP,bx=vec3(13.,d.y>0.?16.:1.05,13.),tt=(sign(d)*bx-rp)/(abs(d)+1e-4)*sign(d+1e-6);tt=abs((sign(d)*bx-rp)/(d+sign(d)*1e-4+1e-6));float tm=min(tt.x,min(tt.y,tt.z));dd=rp+d*tm;vec3 kc=min(textureCube(cbT,dd).rgb,vec3(7.));k=kc;}
float f=.065+.935*pow(1.-clamp(dot(vd,normal),0.,1.),4.6);gl_FragColor.rgb+=k*min(f*1.2,.82)*rf""")
r("kb*=kb*skO.y;kb=mix(gr*1.6+bl*.35,kb,smoothstep(-.12,.30,d.y));","kb*=kb*skO.y;kb=mix(gr*1.6+bl*.35,kb,smoothstep(-.12,.30,d.y));if(cbK>.5)kb=min(textureCube(cbT,dd,3.2).rgb,vec3(5.))*.85;")
r("if(kP(7.)>.5)diffuseColor.rgb=vec3(.065,.003,.004)*(.65+.35*smoothstep(.2,.5,abs(fract((vO.z+vO.x)*42.)-.5)));","float tl_=0.;if(kP(7.)>.5){vec2 g=vec2(vO.z*34.,vO.y*30.);g.x+=step(1.,mod(g.y,2.))*.5;vec2 e=abs(fract(g)-.5);float hx=smoothstep(.30,.48,max(e.x,e.y));tl_=smoothstep(.30,.42,abs(fract(vO.y*9.)-.5));diffuseColor.rgb=mix(vec3(.050,.0022,.0028),vec3(.012,.0012,.0014),hx)*(.55+.75*tl_);}")
r("kP(11.)*vec3(1.,.96,.88)*(on*11.+.10)+(kP(7.)*(on*.10+vL_.y*.75+.012)","kP(11.)*vec3(1.,.96,.88)*(on*12.+.10+vL_.x*(1.-step(.5,hl))*2.6)+(kP(7.)*(on*(.10+tl_*.75)+vL_.y*(.45+tl_*.9)+.002)")
r("kP(6.)*vec3(1.,.95,.85)*on*.045","kP(6.)*vec3(1.,.95,.85)*on*(.05+1.6*smoothstep(.55,.95,cos(vO.z*46.)*.5+.5)*smoothstep(.4,.9,cos(vO.y*40.)*.5+.5))")
r("customProgramCacheKey=()=>'car3'","customProgramCacheKey=()=>'car4'")
open('index.html','w').write(s)
