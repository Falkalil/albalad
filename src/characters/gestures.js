/* الحركة الحية: إشارات الحديث والاستماع والالتفات والهاتف، ورمش العين وحركة الفم، والرأس يلتفت لمن يقترب.
   مصفوفات العظام في خامة واحدة مشتركة (ges.bin من tools/work/hum/gest.py)، ولكل شخصية أوزان عظام فقط. الشيدر يضيفها فوق وضعية الوقوف */
let GES=null;const GST={value:null},GSB=[],GSN=23;
const gesAttr=(g,v,cap)=>{const z=n=>new T.BufferAttribute(new Uint8Array(v*4),4,n);g.setAttribute('bi',z(false));g.setAttribute('bw',z(true));const a=new T.InstancedBufferAttribute(new Float32Array(cap*4),4);a.setUsage(T.DynamicDrawUsage);g.setAttribute('gs',a);return a};
// gs: الإطار، وزن الحركة، دوران الرأس، حركة الفم
const GESV=`attribute vec4 bi;attribute vec4 bw;attribute vec4 gs;uniform highp sampler2D gT;uniform float gK,gt;uniform vec3 gP;float gHd;mat4 gMx;
mat4 gB(float b,float f){int i=int(f)*${GSN}+int(b+.5);ivec2 q=ivec2((i%340)*3,i/340);vec4 a=texelFetch(gT,q,0),c=texelFetch(gT,q+ivec2(1,0),0),d=texelFetch(gT,q+ivec2(2,0),0);return mat4(a.x,c.x,d.x,0.,a.y,c.y,d.y,0.,a.z,c.z,d.z,0.,a.w,c.w,d.w,1.);}
void gInit(){gMx=mat4(1.);gHd=0.;if(bw.x<.001)return;for(int j=0;j<3;j++){float w=bw[j],b=bi[j];if(b>4.5&&b<8.5)gHd+=w;else if(b>3.5&&b<4.5)gHd+=w*.45;}
if(gs.y>.003){float f0=floor(gs.x),u=gs.x-f0;mat4 m=mat4(0.);for(int j=0;j<3;j++){float w=bw[j];if(w<.02)continue;m+=(gB(bi[j],f0)*(1.-u)+gB(bi[j],f0+1.)*u)*w;}gMx=mat4(1.)*(1.-gs.y)+m*(gs.y/max(m[3][3],.01));}}
vec3 gRot(vec3 p){float a=gs.z*gHd,c=cos(a),s=sin(a);return vec3(p.x*c+p.z*s,p.y,-p.x*s+p.z*c);}
vec3 gPos(vec3 p,float id){if(bw.x<.001)return p;float jw=0.,bl=0.;for(int j=0;j<3;j++){float b=bi[j];if(b>5.5&&b<6.5)jw+=bw[j];else if(b>6.5&&b<8.5)bl+=bw[j];}
if(jw>.01)p+=vec3(0.,-.0085,-.003)*jw*gs.w*max(0.,.45+.55*sin(gt*13.1+id*3.)*sin(gt*7.7+id));
if(bl>.01&&gt>.01){float per=2.6+fract(id*.37)*2.8,x=fract(gt/per+id*.173)*per;p+=vec3(0.,-.0092,.0012)*bl*(1.-smoothstep(.05,.13,abs(x-.14)));}
p=(gMx*vec4(p*gK,1.)).xyz/gK;return gP+gRot(p-gP);}
`;
const gesUni=(sh,U)=>{sh.uniforms.gT=GST;sh.uniforms.gt=WIND;sh.uniforms.gK=U.k;sh.uniforms.gP=U.p};
function gesBind(o){const b=GES&&GES.b[o.k];if(!b||o.done)return;o.done=1;o.U.k.value=b.k;o.U.p.value.set(...b.pv);for(const n of['bi','bw']){const a=o.g.attributes[n],s=new Uint8Array(b64(b[n==='bi'?'i':'w']));a.array.set(s.subarray(0,a.array.length));a.needsUpdate=true}}
async function gesLoad(){if(GES||LITE)return;const D=await get_('ges.bin'),z=new Uint8Array(b64(D.d)),N=D.n,B=D.nb,L=N*B*7,q=new Int16Array(L);for(let s=0,j=0;s<B*7;s++){let p=0;for(let i=0;i<N;i++,j++){const v=z[j]|z[j+L]<<8;p+=(v>>>1)^-(v&1);q[i*B*7+s]=p}}
  const W=1020,H=Math.ceil(N*B/340),t=new Float32Array(W*H*4);for(let i=0;i<N*B;i++){const o=i*7;let x=q[o],y=q[o+1],w=q[o+2],r=q[o+3];const l=Math.hypot(x,y,w,r)||1;x/=l;y/=l;w/=l;r/=l;const a=(i/340|0)*W*4+(i%340)*12;
    t[a]=1-2*(y*y+w*w);t[a+1]=2*(x*y-w*r);t[a+2]=2*(x*w+y*r);t[a+3]=q[o+4]/8000;t[a+4]=2*(x*y+w*r);t[a+5]=1-2*(x*x+w*w);t[a+6]=2*(y*w-x*r);t[a+7]=q[o+5]/8000;t[a+8]=2*(x*w-y*r);t[a+9]=2*(y*w+x*r);t[a+10]=1-2*(x*x+y*y);t[a+11]=q[o+6]/8000}
  const T_=new T.DataTexture(t,W,H,T.RGBAFormat,T.FloatType);T_.minFilter=T_.magFilter=T.NearestFilter;T_.needsUpdate=true;GST.value=T_;GES=D;for(const o of GSB)gesBind(o)}
GST.value=(()=>{const t=new T.DataTexture(new Float32Array(4),1,1,T.RGBAFormat,T.FloatType);t.needsUpdate=true;return t})();
/* اختيار الحركة. كل واقف له دور: يتحدث، يستمع، يلتفت، يفكر، أو يقف ساكنًا. وفي حلقة الحديث يتكلم واحد ويستمع الباقون */
const FEMK=new Set(['abaya','niqab','taupe','girl']),GPICK={talk:['talk1','talk2','talk3'],lis:['lis','acc','lis','think'],idle:['look1','look2','wait','think','look1'],ftalk:['ftalk1','ftalk2'],flis:['flis','facc','flis'],fidle:['flook1','fwait','flook1']};
function gesPlay(f,n){const c=GES.c[n];if(!c)return;f.gc=n;f.gf=0;f.gl=c[1]-1.02;f.g0=c[0];f.gx=0}
// يعيد [إطار، وزن، رأس، فم]
const GO4=[0,0,0,0];function gesStep(f,dt,t,dd,walk){const o=GO4;o[0]=o[1]=o[2]=o[3]=0;if(!GES||!GES.b[f.k])return o;
  // الرأس يلتفت إلى اللاعب إذا مر قريبًا، ثم يعود
  let hy=0;if(dd<5.5&&dd>.4&&playing&&!DRN){const a=wrap(Math.atan2(P.x-f.x,-(P.y-f.y))-f.a);if(Math.abs(a)<1.75&&((f.pid||1)%3||dd<2.6))hy=clamp(a,-.95,.95)}f.hr=(f.hr||0)+(hy-(f.hr||0))*Math.min(1,dt*3.2);o[2]=Math.abs(f.hr)<.004?0:f.hr;
  if(dd>(MOB?24:36)||f.sit||f.miz||f.still&&(f.shop!==undefined?false:f.haj)){f.gc=null;return o}
  const F=FEMK.has(f.k)?'f':'';let mode=null;
  if(f===TK)mode='talk';else if(f.gr)mode=((t/(6.5+f.gr[0]%4)|0)+f.gr[0])%f.gr[2]===f.gr[1]?'talk':'lis';else if(f.still)mode=f.shop!==undefined&&dd<4?'talk':'idle';else if(walk<.12)mode='idle';
  if(!mode){if(f.gc)f.gx=1}
  else if(!f.gc){f.gz=(f.gz===undefined?Math.random()*4:f.gz)-dt;if(f.gz<=0||mode==='talk'){f.gm=mode;const L=GPICK[F+mode];let n=L[Math.random()*L.length|0];if(mode==='lis'&&!F&&Math.random()<.10)n='laugh';gesPlay(f,n)}}
  else if(f.gm!==mode&&(mode==='talk'||f.gm==='talk'))f.gx=1;
  if(f.gc){f.gf+=dt*GES.fps*(f.k==='boy'||f.k==='girl'?1.15:1);f.gw=clamp((f.gw||0)+(f.gx?-dt*2.4:dt*2.6),0,1);const e=Math.min(1,(f.gl-f.gf)/4);if(f.gf>=f.gl||f.gx&&f.gw<=0){f.gc=null;f.gw=0;f.gz=mode==='idle'?R(1.5,7):R(.1,.8);return o}
    const w=Math.min(f.gw,Math.max(0,e))*(walk?1-walk:1);o[0]=f.g0+Math.min(f.gf,f.gl);o[1]=w*w*(3-2*w);if(f.gm==='talk')o[3]=o[1];if(/look/.test(f.gc)&&o[1]>.1)o[2]*=.4}
  return o}
/* الشخصية الرئيسية: حركة وقوف بعد ثوانٍ، ورأس يتجه حيث تنظر الكاميرا */
const HG={still:1,k:'hero',pid:1,a:0,x:0,y:0};
function heroGes(dt,t){const g=hero.gs;if(!g||!GES)return;HG.k=WK;if(!GES.b[HG.k]){g.array.fill(0);return}const st=V.sp<.1&&!sc&&!car&&!DRN&&playing;HG.st=st?(HG.st||0)+dt:0;if(!st&&HG.gc)HG.gx=1;
  let q=[0,0,0,0];if(st&&HG.st>4||HG.gc){HG.gr=TK?[1,1,2]:null;q=gesStep(HG,dt,t,9,clamp(V.sp/.5,0,1))}
  const a=wrap(P.yaw+PI-HA.yaw),k=!sc&&!DRN&&playing&&Math.abs(a)<2.0?clamp(a,-.75,.75):0;HG.hd=(HG.hd||0)+(k-(HG.hd||0))*Math.min(1,dt*3.5);g.setXYZW(0,q[0],q[1],HG.hd*(1-.6*q[1])*(1-HA.r*.6),0);g.needsUpdate=true}
