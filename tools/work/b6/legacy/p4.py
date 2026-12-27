"""المرحلة الرابعة وساحة بيت نصيف: بشرة وأقمشة أدق، عائلات، أرض عاكسة، خشب وجص، وتصوير سينمائي"""
s=open('index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:raise SystemExit(f'p4 {c}!={n}: {a[:120]}')
    s=s.replace(a,b)
# ---- البشرة: لون أدفأ وأفتح، ضوء يتخللها، لمعة خفيفة، وتجويف أقل سوادًا ----
r("diffuseColor.rgb*=mix(.46,1.08,vAO);`)","diffuseColor.rgb=mix(diffuseColor.rgb,pow(diffuseColor.rgb,vec3(.88,.90,.93))*vec3(.86,.86,.87),skM);{float sl=dot(diffuseColor.rgb,vec3(.3,.59,.11));diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(sl),diffuseColor.rgb,.84),skM);}diffuseColor.rgb*=mix(mix(.46,1.08,vAO),mix(.74,1.06,vAO),skM);`)")
r("float roughnessFactor=texture2D(normalMap,vUv).z;","float roughnessFactor=mix(texture2D(normalMap,vUv).z,.50,skM*.85);")
r("diffuseColor.rgb*directionalLights[0].color*vec3(.62,.20,.10)*max(0.,wr)*skM*.34*gA.a;","diffuseColor.rgb*directionalLights[0].color*vec3(.72,.38,.26)*max(0.,wr)*skM*.42*gA.a;reflectedLight.indirectDiffuse+=diffuseColor.rgb*irradiance*vec3(.30,.22,.18)*skM;")
r('step(c.b,c.g*1.02)*smoothstep(1.08','(1.-smoothstep(.87,.97,c.b/max(c.g,.01)))*smoothstep(1.08')
r('color:new T.Color(.84,.83,.81),roughness:1','color:new T.Color(.95,.94,.92),roughness:1')
# ---- عائلات: أب وأم وطفلان جنبًا إلى جنب ----
r("f.o=p.o+(p.o>0?-.62:.62)","f.o=p.o+(p.o>0?-.62:.62)*(f.fo||1)")
r("k:rnd()<.5?'girl':'boy',s:R(.70,.9),ph:rnd(),pid:0})}","k:rnd()<.5?'girl':'boy',s:R(.70,.9),ph:rnd(),pid:0})}\n   {let n=0;for(const p of folk.slice()){if(n>=26)break;if(!p.kid||!/^(red|white)$/.test(p.k)||p.par)continue;const c=folk.find(f=>f.par===p);if(!c)continue;n++;c.fo=2.15;const w=k=>({...p,kid:0,par:p,ph:Math.random(),pid:0,...k});folk.push(w({k:Math.random()<.6?'abaya':'niqab',s:.98,fo:1.12}));if(n%2)folk.push(w({k:'boy',s:.72+.12*Math.random(),fo:2.95}))}}")
# ---- بيت نصيف: خشب داكن، جص عاجي، ونقش وردي أوضح ----
r("h,sx,z,[.20,.085,.052])","h,sx,z,[.088,.040,.026])")
r("1,1,z0,[.20,.085,.052])","1,1,z0,[.088,.040,.026])")
r("color:new T.Color(.80,.74,.69),vertexColors:true","color:new T.Color(.52,.43,.37),vertexColors:true")
r("PL=C3(1.02,.985,.93),WH=C3(1,1,1)","PL=C3(.93,.885,.815),WH=C3(1,1,1),BN=C3(1.62,1.72,1.82)")
r("pan(F,'band',L*k/n,L*(k+1)/n,z0+.02,z1-.02,.035,WH,","pan(F,'band',L*k/n,L*(k+1)/n,z0+.02,z1-.02,.035,BN,")
r("g.fillStyle='#c09c90';g.fillRect(x,y+20,w,h-40);","g.fillStyle='#b07c70';g.fillRect(x,y+20,w,h-40);")
# ---- انعكاس حقيقي على الأرض المصقولة (فضاء الشاشة) ----
r("  const HT=[rt({type:T.UnsignedByteType})","""  const SR=rt(),mS=mk(`uniform sampler2D t;uniform highp sampler2D d;uniform highp mat4 iv,vp;uniform highp vec3 cp;uniform float n,f,glo,j;uniform vec2 r;
float Z(float x){x=x*2.-1.;return 2.*n*f/(f+n-x*(f-n));}
highp vec3 W(vec2 p){highp vec4 w=iv*vec4(vec3(p,texture2D(d,p).x)*2.-1.,1.);return w.xyz/w.w;}
void main(){vec4 c=texture2D(t,u);gl_FragColor=c;highp float z=texture2D(d,u).x;if(z>.99999)return;highp vec3 p=W(u);if(p.y>.42||p.y<-.4)return;highp vec3 v=p-cp;float D=length(v);if(D>70.)return;v/=D;
highp vec3 a=W(u+vec2(r.x,0.))-p,b=W(u+vec2(0.,r.y))-p;vec3 N=normalize(cross(a,b));if(abs(N.y)<.93)return;
float h=fract(52.9829189*fract(dot(gl_FragCoord.xy+j,vec2(.06711056,.00583715)))),h2=fract(h*7.31+.37);float lum=dot(c.rgb,vec3(.3,.6,.1));
vec3 R=normalize(vec3(v.x+(h-.5)*.022,-v.y+(h2-.5)*.075,v.z+(fract(h*3.7)-.5)*.022));R.y=max(R.y,.012);
float F=.045+.955*pow(1.-clamp(-v.y,0.,1.),5.);float k=min(F*1.45,.40)*(.35+.65*smoothstep(.25,.95,lum/(dot(texture2D(t,u+r*vec2(9.,0.)).rgb+texture2D(t,u-r*vec2(9.,0.)).rgb+texture2D(t,u+r*vec2(0.,7.)).rgb+texture2D(t,u-r*vec2(0.,7.)).rgb,vec3(.075,.15,.025))+.002)))*glo*(1.-smoothstep(40.,70.,D));if(k<.01)return;
float s=.25+.25*h,ps=0.;vec3 o=vec3(0.);float hit=0.;for(int i=0;i<26;i++){highp vec3 q=p+R*s;highp vec4 e=vp*vec4(q,1.);if(e.w<=0.)break;vec2 g=e.xy/e.w*.5+.5;if(g.x<0.||g.y<0.||g.x>1.||g.y>1.)break;float zs=Z(texture2D(d,g).x),zr=e.w;if(zs<zr&&zr-zs<.5+s*.16&&zs<900.){float lo=ps,hi=s;for(int q2=0;q2<4;q2++){float m=(lo+hi)*.5;highp vec4 e2=vp*vec4(p+R*m,1.);vec2 g2=e2.xy/e2.w*.5+.5;if(Z(texture2D(d,g2).x)<e2.w){hi=m;g=g2;}else lo=m;}vec2 ed=smoothstep(vec2(0.),vec2(.07),g)*smoothstep(vec2(0.),vec2(.07),1.-g);o=min(texture2D(t,g).rgb,vec3(6.));hit=ed.x*ed.y;break;}ps=s;s=s*1.19+.10;}
gl_FragColor=vec4(mix(c.rgb,o,k*hit),1.);}`,{t:U(null),d:U(A.depthTexture),iv:U(new T.Matrix4()),vp:U(new T.Matrix4()),cp:U(new T.Vector3()),n:U(.14),f:U(1900),glo:U(1),j:U(0),r:U(new T.Vector2())});
  const HT=[rt({type:T.UnsignedByteType})""")
r("A.setSize(W,H);L.setSize(W,H);","A.setSize(W,H);SR.setSize(W,H);L.setSize(W,H);")
r("let s=A.texture,sw=w,shh=h;","let s=A.texture,sw=w,shh=h;if((POST.q>1||LV>2)&&!INS){const m=mS.uniforms;m.t.value=A.texture;m.iv.value.copy(CV).invert();m.vp.value.copy(CV);m.cp.value.copy(cam.position);m.r.value.set(1/w,1/h);m.glo.value=[.42,1,.95][isNight];m.j.value=(fr*5.588)%64;go(mS,SR);s=SR.texture}const SC=s;")
r("c.t.value=A.texture;c.iv.value.copy(CV)","c.t.value=SC;c.iv.value.copy(CV)")
r("const m=mD.uniforms;m.t.value=A.texture;","const m=mD.uniforms;m.t.value=SC;")
# ---- تصوير سينمائي: لقطة مجمعة من عشرات العينات بظلال وعزل حقيقيين ----
r("function snapNow(){SNAP=false;const C_=renderer.domElement,","""let CINE=false,FULL=null;
async function cine(){SNAP=false;if(CINE)return;CINE=true;const el=document.body;el.classList.add('cine');toast('ثبّت الجهاز… تُجهّز صورة سينمائية');await nap(60);
 const pr0=pr,q0=POST.q,W0=innerWidth,H0=innerHeight,mx=window.__cmx||(MOB?1900:2560);let N=window.__cn||(MOB?28:44);const sd=SD.clone(),sp=sun.position.clone(),cp=cam.position.clone(),cq=cam.quaternion.clone(),f=DAY.dof===false?0:Math.max(1.6,third?camD+.4:7),ex=new T.Vector3(),up=new T.Vector3(),rt=new T.Vector3(),a=new T.Vector3(),ha=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
 try{pr=Math.min(3,Math.max(pr0,mx/Math.max(W0,H0)));POST.q=2;const fov=cam.fov;size();cam.fov=fov;cam.updateProjectionMatrix();const C_=renderer.domElement,[c,g]=cv(C_.width,C_.height),n=C_.width*C_.height,S=new Float32Array(n*3),t0=performance.now();let k=0;cam.updateMatrixWorld();cam.matrixWorld.extractBasis(rt,up,ex);
  for(let i=0;i<N;i++){const u=ha(i+1,2),v=ha(i+1,3),R_=Math.sqrt(u)*(f?.007:0),A_=v*2*PI;cam.position.copy(cp).addScaledVector(rt,Math.cos(A_)*R_).addScaledVector(up,Math.sin(A_)*R_);cam.quaternion.copy(cq);
   if(f){a.copy(cp).addScaledVector(ex,-f);const d=a.sub(cam.position);cam.up.copy(up);cam.lookAt(cam.position.clone().add(d));cam.up.set(0,1,0)}
   const s1=(ha(i+1,5)-.5)*.018,s2=(ha(i+1,7)-.5)*.018;sun.position.copy(sun.target.position).addScaledVector(a.set(sd.x+s1*sd.z,sd.y+s2,sd.z-s1*sd.x).normalize(),130);
   POST.cut();POST.render();g.drawImage(C_,0,0);const D=g.getImageData(0,0,c.width,c.height).data;for(let p=0,q=0;p<D.length;p+=4,q+=3){S[q]+=D[p];S[q+1]+=D[p+1];S[q+2]+=D[p+2]}k++;if(i%2)await nap(0);if(performance.now()-t0>6000&&k>=6&&!window.__fast)break}
  const I=g.createImageData(c.width,c.height),D=I.data;for(let p=0,q=0;p<D.length;p+=4,q+=3){const e=Math.random()-.5;D[p]=S[q]/k+e+.5;D[p+1]=S[q+1]/k+e+.5;D[p+2]=S[q+2]/k+e+.5;D[p+3]=255}g.putImageData(I,0,0);FULL=c;window.__cine=k}
 catch(e){FULL=null;console.warn('cine',e&&e.message)}
 cam.position.copy(cp);cam.quaternion.copy(cq);sun.position.copy(sp);pr=pr0;POST.q=q0;{const f_=cam.fov;size();cam.fov=f_;cam.updateProjectionMatrix()}POST.cut();el.classList.remove('cine');snapNow();CINE=false}
let DLN=null;if(window.claude&&window.claude.use)Promise.resolve(window.claude.use('downloads')).then(d=>DLN=d,()=>0);
async function saveFull(b){if(DLN){try{await DLN.save({filename:'mishwar-albalad.jpg',data:b});toast('حُفظت الصورة')}catch(e){toast('لم تُحفظ الصورة')}return}try{const F=new File([b],'mishwar-albalad.jpg',{type:'image/jpeg'});if(navigator.canShare&&navigator.canShare({files:[F]})){await navigator.share({files:[F]});return}}catch(e){if(e&&e.name==='AbortError')return}const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='mishwar-albalad.jpg';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),9000)}
function snapNow(){SNAP=false;const C_=FULL||renderer.domElement,""")
r("ALB.unshift({u:c.toDataURL('image/jpeg',.72),w});","const E_={u:c.toDataURL('image/jpeg',.72),w};if(FULL){const F_=FULL;FULL=null;F_.toBlob(b=>{if(b)BIGP.set(E_.u,b)},'image/jpeg',.93)}ALB.unshift(E_);")
r("let CINE=false,FULL=null;","let CINE=false,FULL=null;const BIGP=new Map();")
r("i.src=p.u;i.alt=c.textContent=p.w;f.append(i,c);g.append(f)}","i.src=p.u;i.alt=c.textContent=p.w;f.append(i,c);const bg=BIGP.get(p.u);if(bg){const b=document.createElement('button');b.textContent='احفظ الصورة كاملة';b.onclick=()=>saveFull(bg);f.append(b)}g.append(f)}")
r("#alb figcaption{font-size:13px}","#alb figcaption{font-size:13px}#alb figure button{width:100%;margin-top:4px;font-size:14px;padding:8px 6px}.cine .ui:not(#toast){pointer-events:none}")
r("function frame(ms){requestAnimationFrame(frame);if(SNAP&&playing){POST.dof=DAY.dof===false?0:Math.max(1.6,third?camD+.4:7);for(let i=0;i<4;i++)tick(0.0001,ms/1000);snapNow();POST.dof=0}","function frame(ms){requestAnimationFrame(frame);if(CINE){last=ms;return}if(SNAP&&playing){tick(.0001,ms/1000);cine();return}")
r('quiz,shoot,','quiz,shoot,cine,fullShot:()=>[...BIGP.values()][0],')
# القطط: كانت تُجمّع خامتها قبل ربط الإضاءة فلا تُرسم على الأجهزة الفعلية
r("m.customProgramCacheKey=()=>'gi'+key}","m.customProgramCacheKey=()=>'gi'+key;m.needsUpdate=true}")
r("L.push(petBody('cat',16,false,'cat'+i));await","L.push(petBody('cat',16,false,'cat'+i));giHook();await")
open('index.html','w').write(s)
