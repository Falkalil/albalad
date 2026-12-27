/* تجهيز مسبق: ما سيظهر قريبًا (شيدر أو مجسم أو خامة) يُرسل لكرت الشاشة قليلًا في كل إطار، بدل دفعة تقطّع الحركة عند دخول حي جديد */
const WU={q:[],x:1e9,y:0,t:0,f:0,geo:new WeakSet(),mat:new Set(),tex:new WeakSet(),sc:new T.Scene(),cam:new T.Camera(),m:null,rt:null,n:[0,0,0]},WMAPS=['map','normalMap','roughnessMap','metalnessMap','emissiveMap','bumpMap','alphaMap'];
const geoB=g=>{let n=0;for(const k in g.attributes){const a=g.attributes[k];if(!a.isInterleavedBufferAttribute&&!a.isInstancedBufferAttribute&&a.array)n+=a.array.byteLength}return n+(g.index&&g.index.array?g.index.array.byteLength:0)};
function warmScan(){WU.x=P.x;WU.y=P.y;WU.t=0;const a=-Math.sin(P.yaw),b=Math.cos(P.yaw),Q=[],v=new T.Vector3(),RNG=MOB?260:340;
  scene.traverse(o=>{if(!(o.isMesh||o.isPoints)||!o.layers.test(cam.layers))return;const g=o.geometry,p=g.attributes.position;if(!p||!p.count||o.parent&&o.parent!==scene&&!o.parent.visible)return;
    let d=0;if(!o.isInstancedMesh){const s=g.boundingSphere;if(!s||!(s.radius>0))return;v.copy(s.center).applyMatrix4(o.matrixWorld);const dx=v.x-P.x,dy=-v.z-P.y;d=Math.max(0,Math.hypot(dx,dy)-s.radius);if(dx*a+dy*b<0)d*=1.4;if(d>RNG)return}
    for(const m of[].concat(o.material)){const k=m.uuid+(o.isInstancedMesh?1:0)+(o.instanceColor?1:0)+(o.receiveShadow?1:0);if(!WU.mat.has(k)&&!m.isShaderMaterial)Q.push([d,0,o,k]);for(const x of WMAPS)if(m[x]&&m[x].image&&!WU.tex.has(m[x])&&m[x].version>0)Q.push([d+1,1,m[x]])}
    if(!WU.geo.has(g)&&p.array)Q.push([d+2,2,g])});
  Q.sort((p,q)=>p[0]-q[0]);WU.q=Q}
function warmOne(j){const [,k,o,key]=j;
  if(k===0){if(WU.mat.has(key))return 0;WU.mat.add(key);WU.n[0]++;const rt=renderer.getRenderTarget();renderer.setRenderTarget(POST.A||null);scene.traverse=f=>f(o);try{renderer.compile(scene,cam)}finally{delete scene.traverse;renderer.setRenderTarget(rt)}return 1e6}
  if(k===1){if(WU.tex.has(o))return 0;WU.tex.add(o);WU.n[1]++;renderer.initTexture(o);return 5e5}
  if(WU.geo.has(o)||!o.attributes.position||!o.attributes.position.array)return 0;WU.geo.add(o);WU.n[2]++;const n=geoB(o);if(!WU.m){WU.m=new T.Mesh(o,new T.MeshBasicMaterial({colorWrite:false,depthWrite:false}));WU.m.frustumCulled=false;WU.sc.add(WU.m);WU.rt=new T.WebGLRenderTarget(1,1)}
  const r=o.drawRange,s=r.start,c=r.count,rt=renderer.getRenderTarget();WU.m.geometry=o;r.start=0;r.count=3;renderer.setRenderTarget(WU.rt);try{renderer.render(WU.sc,WU.cam)}finally{r.start=s;r.count=c;renderer.setRenderTarget(rt)}return n}
function warmStep(){if(INS||POST.lost||window.__nw)return;WU.f++;WU.t++;if(!WU.q.length&&WU.t>90||Math.hypot(P.x-WU.x,P.y-WU.y)>45||WU.t>400)warmScan();if(!WU.q.length||playing&&WU.f%2)return;
  // قبل البدء نسرع، وأثناء اللعب جرعة صغيرة، والشيدر متباعد لأنه الأثقل
  let left=playing?6e5:3e6,sh=0;while(left>0&&WU.q.length){const j=WU.q[0];if(j[1]===0&&!WU.mat.has(j[3])&&(sh||playing&&WU.f-(WU.ls||-99)<8))break;WU.q.shift();const n=warmOne(j);if(n&&j[1]===0){sh=1;WU.ls=WU.f}left-=n}}
