/* مجمّع مثلثات: لكل خامة ومربع من المدينة */
const CH=200,bins=new Map();
// قطع ثابتة الحجم بدل مصفوفة تُنسخ كلما كبرت: النسخ القديمة كانت تملأ الذاكرة وتغلق الصفحة على الآيفون
class Buf{constructor(K,m){this.K=K;this.m=m;this.a=[];this.length=0}push(...v){const m=this.m,A=this.a;let n=this.length;for(let i=0;i<v.length;i++,n++){const x=v[i]*m,k=n&4095;if(!k)A.push(new this.K(4096));A[n>>12][k]=m===1?x:x>m?m:Math.round(x)}return this.length=n}cut(){const o=new this.K(this.length);this.a.forEach((q,i)=>{const s=i<<12;o.set(s+4096>this.length?q.subarray(0,this.length-s):q,s);this.a[i]=null});this.a=[];return o}scale(i,k){this.a[i>>12][i&4095]*=k}}
const mkBin=m=>({m,p:new Buf(Float32Array,1),n:new Buf(Int8Array,127),u:new Buf(Float32Array,1),c:new Buf(Uint8Array,255)}),freeUp=function(){if(!window.__keep)this.array=null};
let SINK=null;function bin(m,x,y){if(SINK)return SINK;const C=m.endsWith('~')?(m==='shop~'?36:130):LITE?100:/^m[A-Z]$|^ao$|^shop$/.test(m)?420:/^pl$|^g2$/.test(m)?360:CH,k=m+'_'+EL+'_'+Math.floor(x/C)+'_'+Math.floor(y/C);let b=bins.get(k);if(!b){bins.set(k,b=mkBin(m));b.el=EL}return b}
function quad(b,ax,ay,bx,by,z0,z1,nx,ny,u0,u1,v0,v1,c){const P=[ax,z0,-ay,bx,z0,-by,bx,z1,-by,ax,z0,-ay,bx,z1,-by,ax,z1,-ay],V=[u0,v0,u1,v0,u1,v1,u0,v0,u1,v1,u0,v1];b.p.push(...P);b.u.push(...V);for(let i=0;i<6;i++){b.n.push(nx,0,-ny);b.c.push(c.r,c.g,c.b)}}

const mats={},night=[];
// واجهة بعيدة: خريطة بروز تعطي المشربية والشرفة والمكيف عمقها وظلها بلا مضلعات إضافية
const HMI={A:0,B:1,C:2,P:3,Q:4,K:5,S:6,G:7,H:8,J:9};function relf(m,k){const L=k[1],b={A:.28,B:.28,C:.28,G:.28}[L]||MOD0[L]||.42,[c,g]=cv(512,256);g.drawImage(IMG.mh,0,HMI[L]*256,512,256,0,0,512,256);const t=cvUp(new T.CanvasTexture(c),c);t.wrapS=t.wrapT=T.RepeatWrapping;const sy=/[GHJ]/.test(L)?1/4.2:1/7.2,old=m.onBeforeCompile,K=m.customProgramCacheKey();
  m.onBeforeCompile=(sh,r)=>{old(sh,r);sh.uniforms.hT={value:t};sh.uniforms.hB={value:b};sh.uniforms.hS={value:new T.Vector2(1/16,sy)};let f=sh.fragmentShader;for(const x of['map_fragment','emissivemap_fragment','aomap_fragment'])if(!f.includes('#include <'+x+'>'))throw new Error('relief '+x);
   f=f.replace('#include <common>',`#include <common>
uniform sampler2D hT;uniform float hB;uniform vec2 hS;float hsh=1.;vec2 uvP;float hz_(vec2 u){return min(texture2D(hT,u,-1.).r*1.67-.42,.06);}`).replace('#include <map_fragment>',`uvP=vUv;vec2 gx_=dFdx(vUv),gy_=dFdy(vUv);{float ds=length(vViewPosition),kf=smoothstep(46.,60.,ds)*(1.-smoothstep(330.,430.,ds));if(kf>.01){vec3 N=normalize(vNormal),U=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),G=cross(U,N),V=normalize(vViewPosition);vec2 sl=vec2(dot(V,G),dot(V,U))/max(dot(V,N),.16);sl*=min(1.,.9/max(length(sl),.01));sl*=hS;
float z=.07,dz=(.07+.42)/10.,pz=z,ph=0.;vec2 u=vUv+sl*(z+hB);for(int i=0;i<10;i++){float h=hz_(u);if(h>=z)break;ph=z-h;pz=z;z-=dz;u=vUv+sl*(z+hB);}
{float h=hz_(u),a=max(h-z,0.);z=mix(z,pz,clamp(a/(a+ph+1e-4),0.,1.));u=vUv+sl*(z+hB);}uvP=mix(vUv,u,kf);
#if NUM_DIR_LIGHTS > 0
vec3 S=directionalLights[0].direction;float sz=dot(N,S);if(sz>.03){vec2 q=vec2(dot(S,G),dot(S,U))/max(sz,.14)*hS;float o=0.,st=(.07-z)/6.;for(int i=1;i<=6;i++){float w=st*(float(i)-.35);o=max(o,(hz_(u+q*w)-(z+w))*7.);}hsh=1.-kf*smoothstep(.12,.75,o);}
#endif
{float a0=hz_(u);float av=texture2D(hT,u,3.4).r*1.67-.42;hsh*=1.;diffuseColor.rgb*=mix(1.,clamp(1.-(av-a0)*1.15,.45,1.08),kf);}}}
#ifdef USE_MAP
{vec4 tc=texture2DGradEXT(map,uvP,gx_,gy_);diffuseColor*=mapTexelToLinear(tc);}
#endif`).replace('#include <emissivemap_fragment>',T.ShaderChunk.emissivemap_fragment.replace('texture2D( emissiveMap, vUv )','texture2DGradEXT(emissiveMap,uvP,gx_,gy_)')).replace('#include <aomap_fragment>','#include <aomap_fragment>\nreflectedLight.directDiffuse*=hsh;reflectedLight.directSpecular*=hsh;');sh.fragmentShader=f};m.customProgramCacheKey=()=>K+'rel';return m}
const WALL={0:'w0',1:'w1',2:'w0',3:'w3',4:'mA',5:'mC',9:'mQ',10:'mQ',11:'mK',12:'mP',13:'mS'};
function init(){
  for(const k of['w0','w1','w3','mA','mB','mC','mG','mP','mQ','mK','mS','mO','mH','mJ'])mats[k]=pbr(k);for(const k of['mA','mB','mC','mG','mP','mQ','mK','mS','mH','mJ'])relf(mats[k],k);mats.queen=pbr('queen',{dt:.25,roughness:.5,envMapIntensity:1});
  mats.g0=pbr('g0');mats.g1=pbr('g1');mats.g2=pbr('g2');mats.g1.map=signed('g1',0);mats.g2.map=signed('g2',8);
  {const [c,g]=cv(512,512);g.fillStyle='#e4dccb';g.fillRect(0,0,512,512);noise(g,512,512,900,.16);stains(g,512,512,40);mats.shop=shopMat();mats.pl=detail(new T.MeshStandardMaterial({map:tex(c),vertexColors:true,roughness:.92,envMapIntensity:.5}))}
  {const [c,g]=cv(1,1);const m=itex('w1'),n=itex('w1_n',false);mats.st=detail(new T.MeshStandardMaterial({map:cropTex('g0'),vertexColors:true,roughness:.9,envMapIntensity:.5}))}
  {const [c,g]=cv(8,64),q=g.createLinearGradient(0,0,0,64);q.addColorStop(0,'rgba(30,20,12,0)');q.addColorStop(1,'rgba(30,20,12,.62)');g.fillStyle=q;g.fillRect(0,0,8,64);const t=tex(c);t.wrapT=T.ClampToEdgeWrapping;mats.ao=new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-60})}
  PPL.vend=PPL.bare;IMG.p_vend_n=IMG.p_bare_n;return ['نرصف الشوارع…',()=>{nasifMat();initFields();clearSites();clearNaghi();clearBalad();clearBarha();clearCafe();EL=1;buildGround();buildRingGround();EL=0},'نبني البيوت…',buildHouses,()=>{EL=1;buildRing();EL=0},()=>{buildLandmarks();EL=1;findPlaces();EL=0},'نفتح الدكاكين…',()=>{EL=1;buildShops();EL=0},()=>{buildGates();buildSites()},()=>{EL=1;buildMahmal();buildNaghi();buildBalad();buildQueen();buildBarha();buildBugshan();EL=0;buildMinarets()},()=>{EL=1;LOW=true;buildProps();buildStreetLife();placeKiosks();LOW=false;EL=0},()=>{EL=1;buildMuseum();buildBay();buildCafes();buildBoats();lampPools();buildScooter();EL=0},'ينزل الناس إلى السوق…',()=>{hero=person('hero',1,true);PPL.hero=null},...['red','white','old','bare','abaya'].map(k=>()=>{CREW[k]=person(k,CAP)}),()=>{CREW.vend=person('vend',12);CREW.ihram=STUB;for(const k of LP_)CREW[k]=CREW[ALT_[k]];for(const k of SITK)CREW[k]=STUB;buildPeople();EL=1;buildLabels();EL=0;for(const {m,l} of tags)if(EOLD.has(l.n))m.layers.set(0)},'نضيء المكان…',()=>{FT.pack();farDetail();FM.pack();initBlades()},flush,()=>{giInit();POST.init()}];
}
// قصّ جزء من خامة وتكراره (حجر الواجهات بلا نوافذ)
function cropTex(){return itex('stc')}
