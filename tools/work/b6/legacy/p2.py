"""المرحلة 2: الخامات والمباني وأوامر الرسم"""
import re
s=open('index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
# ---- خامة واحدة لكل مجسمات المعالم: نوع الخامة محفوظ في الرأس، فيُرسم المجسم بأمر واحد ----
r("function lmMat(k){if(LMAT[k])return LMAT[k];","""const UK={plas:0,conc:1,trav:2,stone:3,wood:4,metal:5,glass:6,emis:7,fabric:8},USC=[[.2,.2],[.16,.16],[.0833,.0833],[.3,.3],[1,.5],[1,1],[1,1],[1,1],[1,1]],LU=D=>[D.u||(D.u={m:'u',D})];
function ulGeo(D){const g=ulG0(D);if(D.g.some(G=>G.j)){const f=new T.BufferGeometry();for(const a in g.attributes)f.setAttribute(a,g.attributes[a]);let v=0;const L=[];for(const G of D.g){if(!G.p)continue;const n=b64(G.p).byteLength/6,f2=G.m==='fabric'?2:1,i=new (G.w?Uint32Array:Uint16Array)(b64(G.j||G.i));for(let q=0;q<f2;q++){for(let t=0;t<i.length;t+=3)L.push(v+i[t],v+i[t+(q?2:1)],v+i[t+(q?1:2)]);v+=n}}f.setIndex(new T.BufferAttribute(v>65535?new Uint32Array(L):new Uint16Array(L),1));f.boundingSphere=g.boundingSphere;g.far_=f}return g}
function ulG0(D){const gs=D.g.filter(G=>G.p),B=(s,A)=>new A(b64(s));let N=0,I=0;const Q=gs.map(G=>{const p=B(G.p,Uint16Array),i=B(G.i,G.w?Uint32Array:Uint16Array),f=G.m==='fabric'?2:1,o={G,p,i,f,n:p.length/3,N0:N};N+=o.n*f;I+=i.length*f;return o});
  const P=new Float32Array(N*3),R=new Int8Array(N*3),C=new Uint8Array(N*3),E=new Uint8Array(N*3),U=new Float32Array(N*2),K=new Uint8Array(N),X=N>65535?new Uint32Array(I):new Uint16Array(I);let v=0,x=0;
  for(const o of Q){const n=B(o.G.n,Int8Array),c=B(o.G.c,Uint8Array),e=o.G.e?B(o.G.e,Uint8Array):null,u=B(o.G.u,Int16Array),k=UK[o.G.m]||0,sc=USC[k];for(let f=0;f<o.f;f++){for(let i=0;i<o.n;i++){for(let a=0;a<3;a++){const j=i*3+a,t=(v+i)*3+a;P[t]=D.lo[a]+o.p[j]/65535*(D.hi[a]-D.lo[a]);R[t]=f?-n[j]:n[j];C[t]=Math.round(c[j]*c[j]/255);if(e)E[t]=e[j]}U[(v+i)*2]=u[i*2]/128*sc[0];U[(v+i)*2+1]=u[i*2+1]/128*sc[1];K[v+i]=k}for(let i=0;i<o.i.length;i+=3){X[x+i]=v+o.i[i];X[x+i+1]=v+o.i[i+(f?2:1)];X[x+i+2]=v+o.i[i+(f?1:2)]}x+=o.i.length;v+=o.n}}
  const g=new T.BufferGeometry(),S=(a,b,n,q)=>g.setAttribute(a,new T.BufferAttribute(b,n,q));S('position',P,3);S('normal',R,3,true);S('color',C,3,true);S('glow',E,3,true);S('uv',U,2);S('mk',K,1);g.setIndex(new T.BufferAttribute(X,1));g.computeBoundingSphere();for(const a in g.attributes)g.attributes[a].onUpload(freeUp);g.index.onUpload(freeUp);return g}
function uMat(){const m=new T.MeshStandardMaterial({vertexColors:true,map:LMAT._c||(LMAT._c=lmTex('conc')),roughness:.9,envMapIntensity:1});lmMat('wood');lmMat('trav');lmMat('stone');
  m.onBeforeCompile=sh=>{sh.uniforms.ngh=NGHT;sh.uniforms.tT={value:LMAT._trav};sh.uniforms.tS={value:mats.st.map};sh.uniforms.tW={value:LMAT._w};sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute vec3 glow;attribute float mk;varying vec3 vGl;varying float vMk;').replace('#include <uv_vertex>','vUv=uv;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvGl=glow*glow*4.;vMk=mk;');
   sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vGl;varying float vMk;uniform float ngh;uniform sampler2D tT,tS,tW;const float uR[9]=float[9](.92,.86,.62,.90,.60,.42,.07,.5,.85);const float uM[9]=float[9](0.,0.,0.,0.,0.,.62,.35,0.,0.);const float uE[9]=float[9](.42,.42,.5,.42,.5,.9,1.5,.5,.4);int kI;float uL;`).replace('#include <map_fragment>',`kI=int(vMk+.5);{vec2 gx=dFdx(vUv),gy=dFdy(vUv);vec4 t=vec4(1.);if(kI<2)t=texture2DGradEXT(map,vUv,gx,gy);else if(kI==2)t=texture2DGradEXT(tT,vUv,gx,gy);else if(kI==3)t=texture2DGradEXT(tS,vUv,gx,gy);else if(kI==4)t=texture2DGradEXT(tW,vUv,gx,gy);if(kI<5)t=sRGBToLinear(t);uL=dot(t.rgb,vec3(.333));diffuseColor*=t;}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=kI<5?clamp(uR[kI]+(.62-uL)*.35,.28,1.):uR[kI];').replace('#include <metalnessmap_fragment>','float metalnessFactor=uM[kI];').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\ntotalEmissiveRadiance+=vGl*ngh*(kI<3?diffuseColor.rgb:vec3(1.));').replace('#include <aomap_fragment>','#include <aomap_fragment>\\nreflectedLight.indirectSpecular*=uE[kI];')};m.customProgramCacheKey=()=>'lmU';return m}
function lmMat(k){if(k==='u')return LMAT.u||(LMAT.u=uMat());if(LMAT[k])return LMAT[k];""")
r("function lmGeo(D,G,inst){","function lmGeo(D,G,inst){if(G.m==='u'){if(D.g.every(q=>q.p))return ulGeo(D);const g=new T.BufferGeometry();g.far_=new T.BufferGeometry();(D.uw||(D.uw=[])).push(g);return g}")
r("if(G[k]!==undefined)s[k]=G[k];if(!w)return;","if(G[k]!==undefined)s[k]=G[k];if(S.uw&&S.g.every(q=>q.p)){const g=ulGeo({lo:D.lo,hi:D.hi,g:S.g});for(const x of S.uw)for(const [t,q] of[[x,g],[x.far_,g.far_||g]]){for(const a in q.attributes)t.setAttribute(a,q.attributes[a]);t.setIndex(q.index);t.boundingSphere=q.boundingSphere}S.uw=null}if(!w)return;")
s,n=re.subn(r"for\(const G of ([A-Za-z0-9_.\[\]]+)\.g\)instanced\(",r"for(const G of LU(\1))instanced(",s);print('instanced sites',n)
r("const D=LMD.props[k];for(const G of D.g){","const D=LMD.props[k];for(const G of LU(D)){")
r("const R=new T.Group();for(const G of D.g){const m=new T.Mesh(lmGeo(D,G),lmMat(G.m));","const R=new T.Group();for(const G of LU(D)){const m=new T.Mesh(lmGeo(D,G),lmMat(G.m));")
r("for(const g of LMD.mast.g)instanced(","for(const g of LU(LMD.mast))instanced(")
r("for(const g of D[b.k].g){","for(const g of LU(D[b.k])){")
# وحدات الواجهات: الزجاج والجسم بأمر واحد
r("FM.kind(n,D.g.map(G=>[lmGeo(D,G),G.m==='glass'?gm:bm]),","FM.kind(n,LU(D).map(G=>[lmGeo(D,G),bm]),")
r("const bm=detail(lmModMat(),1.,.9)","const bm=detail(lmModMat(),1.,.9);{const f=bm.onBeforeCompile;bm.onBeforeCompile=(sh,q)=>{f(sh,q);sh.uniforms.ngh=NGHT;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute float mk;attribute vec3 glow;varying float vGz;varying vec3 vGl;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvGz=step(abs(mk-6.),.5);vGl=vGz*glow*glow*4.;');sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying float vGz;varying vec3 vGl;uniform float ngh;').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\ntotalEmissiveRadiance+=vGl*ngh;').replace('#include <metalnessmap_fragment>','if(vGz>.5)roughnessFactor=.07;float metalnessFactor=vGz>.5?.35:metalness;').replace('#include <aomap_fragment>','#include <aomap_fragment>\\nreflectedLight.indirectSpecular*=1.+vGz*2.6;')};bm.customProgramCacheKey=()=>'fmU'}const _q=0")
# ---- قطع المدينة: خامات الواجهات الخفيفة في قطع أكبر، وبضاعة الدكاكين بلا ظل ومدى أقصر ----
r("const C=m.endsWith('~')?56:CH,","const C=m.endsWith('~')?(m==='shop~'?36:130):/^m[A-Z]$|^ao$|^shop$/.test(m)?420:/^pl$|^g2$/.test(m)?360:CH,")
r("m.castShadow=b.m!=='ao';","m.castShadow=b.m!=='ao'&&b.m!=='shop';")
r("r:62+c.radius","r:(b.m==='shop'?28:56)+c.radius")
# الناس البعيدون: مجموعة واحدة
r("const j=q<1500?0:1,l=L_[j]","const j=0,l=L_[0]")
# لا يُرسم ما عدده صفر
r("function cull(){for(const f of far)","function cull(){for(const f of far)")

r("for(const k of['p','n','c','e','u','i','w'])","for(const k of['p','n','c','e','u','i','w','j'])")
# ---- معالم بمستويي تفاصيل ----
r("m.castShadow=G.m!=='emis';m.receiveShadow=true;R.add(m)}R.position.set(x,0,-y);R.rotation.y=rot;scene.add(R);return R}","m.castShadow=G.m!=='emis';m.receiveShadow=true;R.add(m);if(m.geometry.far_){const f=new T.Mesh(m.geometry.far_,m.material);f.receiveShadow=true;f.visible=false;R.add(f);LODS.push({m,f,x,y,ry:rot})}}R.position.set(x,0,-y);R.rotation.y=rot;scene.add(R);return R}\nconst LODS=[];function lodStep(){for(const o of LODS){const b=o.m.geometry.boundingSphere;if(!b)continue;const c=Math.cos(o.ry),s=Math.sin(o.ry),X=o.x+b.center.x*c+b.center.z*s,Y=o.y+b.center.x*s-b.center.z*c,n=Math.hypot(X-cam.position.x,Y+cam.position.z)<b.radius+95*FK;o.m.visible=n;o.f.visible=!n}}")
# ---- كل قطعة مكررة أمر رسم واحد، ويُملأ بما هو قريب وأمام الكاميرا ----
r("function instanced(geo,mat,list,set,range,shadow=true,cell=70){const by=new Map();","""const IGS=[];let igX=1e9,igY=0,igA=9;
function igPush(geo,mat,list,set,range,shadow){const n=list.length,M=new Float32Array(n*16),o=new T.Object3D(),c=new T.Color();let C=null;list.forEach((it,i)=>{o.position.set(it[0],it[1],-it[2]);o.rotation.set(0,0,0);o.scale.set(1,1,1);const col=set(o,it,c);o.updateMatrix();M.set(o.matrix.elements,i*16);if(col){C=C||new Float32Array(n*3).fill(1);c.toArray(C,i*3)}});
  const mk=(g,sh)=>{const m=new T.InstancedMesh(g,mat,n);if(C)m.instanceColor=new T.InstancedBufferAttribute(new Float32Array(n*3),3);m.instanceMatrix.setUsage(T.DynamicDrawUsage);m.count=0;m.visible=false;m.frustumCulled=false;m.castShadow=sh;m.receiveShadow=true;scene.add(m);return m};IGS.push({n,M,C,range,a:mk(geo,shadow),b:geo.far_?mk(geo.far_,false):null})}
function igStep(){const x=cam.position.x,y=-cam.position.z,yaw=P.yaw;if(Math.abs(x-igX)+Math.abs(y-igY)<2.5&&Math.abs(Math.atan2(Math.sin(yaw-igA),Math.cos(yaw-igA)))<.09)return;igX=x;igY=y;igA=yaw;const A=-Math.sin(yaw),B=Math.cos(yaw),h=Math.min(1.5,Math.atan(Math.tan(cam.fov*PI/360)*cam.aspect)+.20),ch=Math.cos(h),sh=Math.sin(h),up=Math.abs(P.pitch)>.7||!playing;
  for(const g of IGS){const R=(g.range+16)*FK,R2=R*R,N2=(42*FK)**2,a=g.a,b=g.b;let p=0,q=0;for(let i=0;i<g.n;i++){const dx=g.M[i*16+12]-x,dy=-g.M[i*16+14]-y,d=dx*dx+dy*dy;if(d>R2)continue;if(d>484&&!up){const w=dx*A+dy*B;if(w<-9||Math.abs(dx*B-dy*A)*ch-w*sh>9)continue}const f=b&&d>N2,m=f?b:a,t=f?q++:p++;for(let e=0;e<16;e++)m.instanceMatrix.array[t*16+e]=g.M[i*16+e];if(g.C)for(let e=0;e<3;e++)m.instanceColor.array[t*3+e]=g.C[i*3+e]}
   for(const [m,t] of[[a,p],[b,q]])if(m){m.count=t;m.visible=t>0;if(t){m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}}}}
function instanced(geo,mat,list,set,range,shadow=true,cell=70){if(!list.some(it=>it.ref))return igPush(geo,mat,list,set,range,shadow);const by=new Map();""")
r("function cullV(){","function cullV(){igStep();")
r("function cull(){for(const f of far)","function cull(){igX=1e9;lodStep();for(const f of far)")
# ---- لافتات الشوارع: مجسم واحد بخامة واحدة ----
a=s.index("function post(x,y,a,txt,sub,bg,w=1.7){");b=s.index("far.push({m:G,x,y,r:110})}",a)
s=s[:a]+"""function post(x,y,a,txt,sub,bg,w=1.7){const h=w*(sub?170:128)/512,m=new T.MeshStandardMaterial({map:plate(txt,sub,bg),vertexColors:true}),B=new T.BoxGeometry(w,h,.06).toNonIndexed(),C=new T.CylinderGeometry(.045,.045,2.35-h/2,8).toNonIndexed(),P_=[],N_=[],U_=[],K_=[];m.emissive.set(0xffffff);m.emissiveMap=m.map;m.emissiveIntensity=.10;B.translate(0,2.35,0);C.translate(0,(2.35-h/2)/2,0);
  for(const g of[B,C]){const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const f=g===B&&i>=24;P_.push(p.getX(i),p.getY(i),p.getZ(i));N_.push(n.getX(i),n.getY(i),n.getZ(i));f?U_.push(u.getX(i),u.getY(i)):U_.push(.03,.5);const k=f?1:.32;K_.push(k,k,k)}}
  const g=new T.BufferGeometry(),S=(k,v,n)=>g.setAttribute(k,new T.Float32BufferAttribute(v,n));S('position',P_,3);S('normal',N_,3);S('uv',U_,2);S('color',K_,3);const G=new T.Mesh(g,m);G.castShadow=true;G.position.set(x,0,-y);G.rotation.y=a;scene.add(G);"""+s[b:]
# ---- ظل الناس يُرسم من النسخة المبسطة ----
r("const c=[0,0];for(let i=0;i<n;i++){const dx=M[i*16+12]-x,","const c=[0,0],pr=[];for(let i=0;i<n;i++){const dx=M[i*16+12]-x,")
r("if(q<R2){if(k!==i)","if(q<R2){pr.push(i);const l=L_[1],t=c[1]++;for(let e=0;e<16;e++)l.m.instanceMatrix.array[t*16+e]=M[i*16+e];for(let e=0;e<4;e++)l.A.array[t*4+e]=an.array[i*4+e];l.I.array[t]=pi.array[i];if(k!==i)")
r("M.castShadow=!q;","M.castShadow=true;if(q)M.onBeforeRender=()=>{M.count=0};")
r("if(!L_){m.count=n;return}","if(!L_){m.count=n;return}m.castShadow=false;")
# ---- خامات PBR كاملة: لون + نتوء + خشونة + انسداد، مضغوطة KTX2 ----
r("function itex0(k,srgb=true,wrap=true){const t=new T.Texture(IMG[k]);","function itex0(k,srgb=true,wrap=true){const q=IMG[k];if(q&&q.ktx){const c=k+srgb;if(TCACHE[c])return TCACHE[c];const t=TCACHE[c]=new T.CompressedTexture(null,q.width,q.height,q.fmt||T.RGBAFormat);if(!q.fmt){t.isCompressedTexture=false;t.isDataTexture=true;t.image={data:q.mips[0].data,width:q.width,height:q.height};t.generateMipmaps=true}else ktxTex_(t,q);if(LTX.includes(k.replace(/_[neo]$/,'')))(LTS[k]||(LTS[k]=[])).push(t);t.k_=k;t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;t.needsUpdate=true;return t}const t=new T.Texture(IMG[k]);")
r("if(LTX.includes(k.replace(/_[ne]$/,'')))","if(LTX.includes(k.replace(/_[neo]$/,'')))")
r("if(IMG[k+'_e']){m.emissiveMap","if(IMG[k+'_o'])m.roughnessMap=itex(k+'_o',false);if(IMG[k+'_e']){m.emissiveMap")
r("map:itex(k),normalMap:itex(k+'_n',false),roughness:.92,envMapIntensity:.32}","map:itex(k),normalMap:itex(k+'_n',false),roughnessMap:IMG[k+'_o']?itex(k+'_o',false):null,roughness:.92,envMapIntensity:.42}")
a=s.index("function cropTex(");b=s.index("\n",a);s=s[:a]+"function cropTex(){return itex('stc')}"+s[b:]
r("return SMP[q];const i=IMG[k],","return SMP[q];const i=IMG[k+'_t'],")
r("function detail(m,amp=1,macro=1){","function detail(m,amp=1,macro=1){if(!m.roughnessMap&&m.map&&m.map.k_&&IMG[m.map.k_+'_o'])m.roughnessMap=itex(m.map.k_+'_o',false);")
r("vec3 dG;float dF,mM;`","vec3 dG;float dF,mM,aoO=1.;`")
r("'#include <roughnessmap_fragment>\\nroughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF,.30,1.);')","""`#include <roughnessmap_fragment>
#ifdef USE_ROUGHNESSMAP
{vec4 o_=texture2D(roughnessMap,vUv);aoO=o_.r;roughnessFactor=o_.a;}roughnessFactor=clamp(roughnessFactor-(mM*.45+dG.x*.40*dF)*step(.25,roughnessFactor),.07,1.);
#else
roughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF,.30,1.);
#endif`).replace('#include <aomap_fragment>','#include <aomap_fragment>\\nreflectedLight.indirectDiffuse*=mix(1.,aoO,.75);reflectedLight.directDiffuse*=mix(1.,aoO,.30);reflectedLight.indirectSpecular*=aoO*aoO;reflectedLight.directSpecular*=aoO;')""")
r("M.shells.forEach((x,i)=>{x.count=M.n;x.visible=POST.q>1||i%2===0})","M.shells.forEach((x,i)=>{x.count=M.n;x.visible=M.dm<8&&M.n>0&&(POST.q>1||i%2===0)})")
r("for(const c of CATS)c.n=0;","for(const c of CATS)c.n=0,c.dm=1e9;")
r("if(M.n>=16||(dd>5&&dx*fx+dy*fy<-3))continue;","if(M.n>=16||(dd>5&&dx*fx+dy*fy<-3))continue;M.dm=Math.min(M.dm,dd);")
r("if(!sep&&cap>1&&d.lidx)","if(!sep&&cap>1&&d.lidx&&k!=='vend')")
r("const R=(g.range+16)*FK","const R=(g.range+(g.range<40?3:16))*FK")
# ---- تفاصيل 2048 للقريب، وخشب بعروق وقشور طلاء ولمعة ----
r("function shopMat(o={}){","function shopMat(o={},A=.5){")
r(",o)),.5,.2),p=m.onBeforeCompile;m.defines",",o)),A,.2),p=m.onBeforeCompile;m.defines")
r("customProgramCacheKey=()=>'shopm'","customProgramCacheKey=()=>'shopm'+A")
r("instanced(merge(P),sm,SHUT,","instanced(merge(P),shopMat({},1),SHUT,")
r("mM,aoO=1.;`","mM,aoO=1.,wdG=0.;`")
r("*(1.-smoothstep(.32,.60,mx)),sn;","*(1.-smoothstep(.42,.78,mx)),sn;")
r("dF=max(dF,fd);}","dF=max(dF,fd);wdG=wd*fd;aoO*=1.+min(0.,e.x)*(.9*sn+.7*wd)*fd;}")
r("aoO=o_.r;","aoO*=o_.r;")
r("roughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF,.30,1.);","roughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF-wdG*.20,.30,1.);")
r("*step(.25,roughnessFactor),.07,1.);","*step(.25,roughnessFactor)-wdG*.12,.07,1.);")
r("""dc=mapTexelToLinear(texture2D(map,vUv,4.5)).rgb;
#ifdef USE_COLOR
dc*=vColor.rgb;
#endif
#endif""","""dc=mapTexelToLinear(texture2D(map,vUv,4.5)).rgb;
#endif
#ifdef USE_COLOR
dc*=vColor.rgb;
#endif""")
r("sn=smoothstep(.20,.36,st)*(1.-wd);","sn=smoothstep(.20,.36,st)*(1.-wd);\n#ifndef USE_MAP\nsn=0.;\n#endif\n")
r("float pw=smoothstep(.025,.07,st);","float pw=smoothstep(.025,.07,st);\n#ifndef USE_MAP\npw*=.7;\n#endif\n")
open('index.html','w').write(s)
