/* المباني البعيدة: رواشين وبلكونات وشرفات سطح مبسطة تظهر حين يختفي المجسم القريب، فلا تصير الواجهة مسطحة.
   مصفوفات ثابتة لكل مربع: لا يُرفع شيء لكرت الشاشة أثناء الحركة. النسخة القريبة من المجسم تُطوى في الشيدر */
const FARU={m:{value:0},r:{value:0}};
const farHide=(m,u)=>{const f=m.onBeforeCompile,K=m.customProgramCacheKey();m.onBeforeCompile=(sh,r)=>{f(sh,r);sh.uniforms.fHide=u;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float fHide;').replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\n{vec2 q=(modelMatrix*instanceMatrix[3]).xz-cameraPosition.xz;if(dot(q,q)<fHide*fHide)transformed=vec3(0.);}\n#endif')};m.customProgramCacheKey=()=>K+'far';return m};
let FARG=null;function farGeo(){if(FARG)return FARG;
  // وجوه صندوق بلا الخلف: f أمام، s جانبان، t أعلى، b أسفل
  const box=(x0,x1,z0,z1,dep,c,k='fst',y0=0)=>{const P=[],N=[],U=[],Q=(a,b,d,e,n,u)=>{for(const i of[0,1,2,0,2,3]){P.push(...[a,b,d,e][i]);N.push(...n);U.push(...(u?u[i]:[.02,.02]))}},A=y0;
    if(k.includes('f'))Q([x0,z0,dep],[x1,z0,dep],[x1,z1,dep],[x0,z1,dep],[0,0,1],k.includes('u')&&[[0,.0278],[.722,.0278],[.722,.95],[0,.95]]);
    if(k.includes('s')){const u=k.includes('u')&&[[.778,.0278],[1,.0278],[1,.95],[.778,.95]];Q([x1,z0,dep],[x1,z0,A],[x1,z1,A],[x1,z1,dep],[1,0,0],u);Q([x0,z0,A],[x0,z0,dep],[x0,z1,dep],[x0,z1,A],[-1,0,0],u)}
    if(k.includes('t'))Q([x0,z1,dep],[x1,z1,dep],[x1,z1,A],[x0,z1,A],[0,1,0]);if(k.includes('b'))Q([x0,z0,A],[x1,z0,A],[x1,z0,dep],[x0,z0,dep],[0,-1,0]);
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));return [g,c]};
  const rail=(x,dep,c,f)=>[box(-x,x,-.16,.04,dep,f,'fstb'),box(-x,x,.88,1.0,dep,c,'ftb',dep-.12),box(-x,-x+.1,.04,1,dep,c,'s'),box(x-.1,x,.04,1,dep,c,'s')],
    solid=(x,dep,w,f)=>[box(-x,x,-.16,1.04,dep,w,'fsb'),box(-x,x,1.04,1.05,dep,f,'t',dep-.12),box(-x,x,.04,.05,dep-.1,'#8d8474','t')],
    A={w:'#e9ddc6',f:'#f5eee0'},B={f:'#f4f3f0'};
  const crest=()=>{const P=[],N=[];for(let i=0;i<8;i++){const x=-1.75+i*.5;for(const [z,s] of[[.02,1],[-.09,-1]]){P.push(x-.19*s,.05,z,x+.19*s,.05,z,x,.46,z);for(let k=0;k<3;k++)N.push(0,0,s)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));return [[g,'#f3ecdf']]};
  const M={A1:solid(1.75,1.05,A.w,A.f),A6:rail(1.75,1.05,A.f,A.f),
    B1:[...rail(1.72,1.25,'#a9b4b4',B.f),box(-1.72,1.72,3.38,3.46,1.25,B.f,'fsb')],B4:[...rail(1.72,1.25,'#3a3c3e',B.f),box(-1.72,1.72,3.38,3.46,1.25,B.f,'fsb')],
    B0:[box(-1.62,1.62,2.78,2.88,.42,B.f,'fstb'),box(-1.62,1.62,.45,.55,.42,B.f,'fstb')],C6:rail(1.3,.85,'#3a3c3e','#fbf7ee'),T2:crest()};
  const G={};for(const k in M)G[k]=merge(M[k]);
  G.ros=merge([box(-1.28,1.28,.2,3.2,.78,'#ffffff','fsbu'),box(-1.46,1.46,3.18,3.36,1.05,'#ffffff','fstb')]);
  const m=farHide(detail(new T.MeshStandardMaterial({vertexColors:true,roughness:.88,envMapIntensity:.42}),.5,.9),FARU.m),r=farHide(pbr('ros',{roughness:.66,envMapIntensity:.6}),FARU.r);
  return FARG={G,m,r}}
function farDetail(){const {G,m,r}=farGeo(),C=LITE?1e5:230,AL={B6:'B1',B3:'B0',B5:'B0'},L=new Map(),q_=EL,O=new T.Object3D(),col=new T.Color(),
    put=(e,k,x,y,a,sx,s,z,c)=>{const K=e+'|'+k+'|'+Math.floor(x/C)+'|'+Math.floor(y/C);(L.get(K)||L.set(K,[]).get(K)).push([x,y,a,sx,s,z,c])};
  for(const o of FM.cells.values())if(o.l)for(const [n_,x,y,a,s,sx,z,c] of o.l){const n=AL[n_]||n_;
    if(n==='R0')put(o.e,'ros',x-Math.sin(a)*.803,y+Math.cos(a)*.803,a,sx,1,z,[c[0]/.245,c[1]/.125,c[2]/.070]);
    else if(n==='C1'||n==='C4')put(o.e,'mrs',x,y,a,sx*.97,.84,z+.28,[c[0]*.85,c[1]*.75,c[2]*.70]);else if(G[n])put(o.e,n,x,y,a,sx,s,z,c||[1,1,1])}
  for(const [K,l] of L){const [e,k]=K.split('|'),R=k==='ros'||k==='mrs',gE_=G[R?'ros':k],mE_=k==='ros'?r:k==='mrs'?(farDetail.r2=farDetail.r2||farHide(pbr('ros',{roughness:.66,envMapIntensity:.6}),FARU.m)):m;
    // الوضع الخفيف: نداء رسم واحد لكل نوع، ولا يدخله إلا ما هو قريب وأمام الكاميرا (180 مترًا للرواشين، و110 للبلكونات، و80 لشرفات السطح)
    if(LITE){EL=+e;igPush(gE_,mE_,l.map(q=>[q[0],q[5],q[1],q[2],q[3],q[4],q[6]]),(o,q,c)=>{o.rotation.y=q[3];o.scale.set(q[4],q[5],1);c.setRGB(...q[6]);return 1},(R?180:k==='T2'?80:110)/.36-16,false);continue}
    const M=new T.InstancedMesh(gE_,mE_,l.length);let X=0,Y=0;
    l.forEach(([x,y,a,sx,s,z,c],i)=>{O.position.set(x,z,-y);O.rotation.set(0,a,0);O.scale.set(sx,s,1);O.updateMatrix();M.setMatrixAt(i,O.matrix);M.setColorAt(i,col.setRGB(...c));X+=x/l.length;Y+=y/l.length});
    let rad=0;for(const q of l)rad=Math.max(rad,Math.hypot(q[0]-X,q[1]-Y));M.castShadow=false;M.receiveShadow=true;M.frustumCulled=false;M.visible=false;EL=+e;scene.add(M);far.push({m:M,x:X,y:Y,r:(R?430:k==='T2'?260:330)+rad,R:rad+3,e:+e})}
  EL=q_}
