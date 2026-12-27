"""المرحلة 1: الإضاءة والمعالجة اللاحقة"""
import json,re
s=open('index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:160]);s=s.replace(a,b)
SH=json.load(open('sh.json'))
r("ims.push('mh','sky0'","ims.push('skh','mh','sky0'")
# ---- ظلال ناعمة تتسع كلما ابتعد الجسم عن سطح الظل ----
r("{const C=T.ShaderChunk;C.lights_pars_begin=","""{const C=T.ShaderChunk,a=C.shadowmap_pars_fragment.indexOf('float getShadow('),b=(()=>{const t=C.shadowmap_pars_fragment;let i=t.indexOf('{',a),n=0;for(;i<t.length;i++){if(t[i]==='{')n++;else if(t[i]==='}'&&!--n)return i+1}return -1})();if(a<0||b<0)throw new Error('shadow chunk');
C.shadowmap_pars_fragment=C.shadowmap_pars_fragment.slice(0,a)+`float getShadow(sampler2D m,vec2 ms,float bias,float rad,vec4 c){c.xyz/=c.w;c.z+=bias;if(c.x<.002||c.x>.998||c.y<.002||c.y>.998||c.z>1.)return 1.;
float g=fract(52.9829189*fract(dot(gl_FragCoord.xy+shJ,vec2(.06711056,.00583715))))*6.2831853,bl=0.,nb=0.;vec2 px=1./ms,mxs=px*rad*(ms.x/2048.);
for(int i=0;i<5;i++){float t=sqrt((float(i)+.5)/5.),h=g+float(i)*2.39996;float z=unpackRGBAToDepth(texture2D(m,c.xy+vec2(cos(h),sin(h))*t*mxs*13.));if(z<c.z-.0004){bl+=z;nb+=1.;}}
if(nb<.5)return 1.;bl/=nb;float pn=clamp((c.z-bl)*250.*rad*.62,.9,13.*rad)*(ms.x/2048.)+.35,s=0.;
for(int i=0;i<10;i++){float t=sqrt((float(i)+.5)/10.),h=g+float(i)*2.39996;s+=step(c.z,unpackRGBAToDepth(texture2D(m,c.xy+vec2(cos(h),sin(h))*t*px*pn)));}s*=.1;
vec2 e=smoothstep(vec2(.5),vec2(.46),abs(c.xy-.5));return mix(1.,s,e.x*e.y);}
`+C.shadowmap_pars_fragment.slice(b);
C.lights_pars_begin='uniform vec2 shJ;uniform vec3 giSH[9];uniform vec2 giRo;uniform float giD;vec3 shE(vec3 n){n=vec3(n.x*giRo.x-n.z*giRo.y,n.y,n.x*giRo.y+n.z*giRo.x);return max(vec3(.02),giSH[0]*.282095+giSH[1]*(.488603*n.y)+giSH[2]*(.488603*n.z)+giSH[3]*(.488603*n.x)+giSH[4]*(1.092548*n.x*n.y)+giSH[5]*(1.092548*n.y*n.z)+giSH[6]*(.315392*(3.*n.z*n.z-1.))+giSH[7]*(1.092548*n.x*n.z)+giSH[8]*(.546274*(n.x*n.x-n.y*n.y)));}\\n'+C.lights_pars_begin;
C.lights_pars_begin=""")
r("const GI={giA:","const GI={shJ:{value:new T.Vector2()},giRo:{value:new T.Vector2(1,0)},giD:{value:0},giSH:{value:Array.from({length:9},()=>new T.Vector3())},giA:")
# إضاءة محيطة من صورة السماء نفسها حسب اتجاه السطح
r("irradiance=PI*((giSky*gE.x*.95+","vec3 gSk=mix(giSky,dot(giSky,vec3(.21,.72,.07))*shE(gN),.85);irradiance=PI*((gSk*gE.x*.95+")
r("mix(1.,smoothstep(.15,.85,gA.a),smoothstep(32.,43.,distance(gW.xz,giC.xz)));","mix(1.,mix(smoothstep(.15,.85,gA.a),smoothstep(5.,15.,gW.y+3.*sin(gW.x*.05+gW.z*.04)),giD),smoothstep(32.,43.,distance(gW.xz,giC.xz)));")
# لمعة المصابيح القريبة الحقيقية على الأسطح
r("radiance=radiance*smoothstep(.0,.42,gE.x)*giH+giLamp*gE.z*.35;","""radiance=radiance*smoothstep(.0,.42,gE.x)*giH+giLamp*gE.z*.30;if(giLamp.r>.01){vec3 gR=normalize((vec4(reflect(-geometry.viewDir,geometry.normal),0.)*viewMatrix).xyz);float a4=max(material.specularRoughness*material.specularRoughness,.02),pw=min(2./(a4*a4)-1.,600.);for(int i=0;i<4;i++){vec3 gd=giL[i].xyz-gW;float g2=dot(gd,gd);if(g2<400.){float q=max(0.,dot(gR,gd/sqrt(g2+.001)));radiance+=giLamp*giL[i].w*min(pow(q,pw)*(pw+2.),40.)*.05/(g2*.35+2.5)*(1.-g2/400.);}}}""")
r("if(!LXO)LXO=LX.filter(l=>l[0]<-634||l[0]>574||l[1]>484||l[1]<-534);","if(!LXO)LXO=LX;")
# ---- سماء HDR للانعكاسات ----
r("uniform sampler2D tx;uniform vec2 of_;\nvoid main(){","uniform sampler2D tx,hd;uniform vec2 of_;uniform float hi_;uniform vec3 ld;\nvoid main(){")
r("vec3 lo=normalize(vec3(-.93,.055,-.30));float az=dot(","vec3 lo=ld;float az=dot(")
r("c=max(c,0.);c*=c*of_.y;\n","c=max(c,0.);c*=c*of_.y;if(lin>.5){c=texture2D(hd,vec2(uv.x,(hi_+clamp(asin(clamp(d.y,0.,1.))*.63661977,.008,.992))/3.)).rgb;c=(exp2(c*8.00562455)-1.)/16.;}\n")
r("lin:{value:0},tx:","lin:{value:0},hd:{value:null},hi_:{value:0},ld:{value:new T.Vector3(-.93,.055,-.30).normalize()},tx:")
a=s.index("function skyTex(n){");b=s.index("function light(n){",a)
s=s[:a]+"""const SHC=%s;let DAWN=false;
function skyTex(n){if(!SKT[n]){const t=SKT[n]=new T.Texture(IMG['sky'+n]);t.wrapS=T.RepeatWrapping;t.generateMipmaps=false;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true}const u=skyM.uniforms;if(!u.hd.value){const t=u.hd.value=new T.Texture(IMG.skh);t.wrapS=T.RepeatWrapping;t.generateMipmaps=false;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true}u.hi_.value=2-n;u.ld.value.set(DAWN?.93:-.93,.055,DAWN?.30:-.30).normalize();const d=n===1?u.ld.value:u.sd.value,of=SKV[n][0]-Math.atan2(d.z,d.x)/(2*PI);SKU.tx.value=SKT[n];SKU.of_.value.set(of,SKV[n][1]);SKU.kr.value=[1,1,.8][n];GI.giRo.value.set(Math.cos(of*2*PI),Math.sin(of*2*PI));for(let i=0;i<9;i++)GI.giSH.value[i].fromArray(SHC[n],i*3)}
// شمس الغروب والشروق: تنخفض ويحمر لونها مع الوقت
const SD=new T.Vector3(.46,.72,.5).normalize(),SDd=SD.clone();let sunH=-9;
function sunStep(f){if(isNight!==1){if(f){SD.copy(SDd);sx=1e9;GI.giD.value=0;sun.shadow.radius=.62}return}const h=DAY.h;if(!f&&Math.abs(h-sunH)<.03)return;sunH=h;const k=DAWN?clamp((h-5.35)/.75,0,1):clamp((18.35-h)/1.05,0,1),el=(4+k*17)*PI/180,l=skyM.uniforms.ld.value,m=Math.hypot(l.x,l.z);SD.set(l.x/m*Math.cos(el),Math.sin(el),l.z/m*Math.cos(el));sun.color.setRGB(1,.36+.20*k,.09+.19*k);sun.intensity=(DAWN?h<5.35:h>18.35)?0:.25+3.6*Math.pow(k,.7);{const K=SKYC[1],q=1-.72*Math.pow(k,1.3);GI.giLamp.value.setRGB(1,.61,.32).multiplyScalar(K.lamp*q);for(const m of night)m.emissive.setRGB(1,.72,.40).multiplyScalar((m.userData.k||1)*K.em*q);POST.th=K.th+.8*k}GI.giSun.value.copy(sun.color).multiplyScalar(sun.intensity*.16);GI.giD.value=1;sun.shadow.radius=1;sx=1e9}
""" % json.dumps([SH[k] for k in '012'],separators=(',',':'))+s[b:]
r("function light(n){isNight=n;skyTex(n);","function light(n){isNight=n;DAWN=n===1&&DAY.h<12;skyTex(n);")
r("scene.environment=ENV[n]=ENV[n]||envMap();","{const e=n+(DAWN?3:0);scene.environment=ENV[e]=ENV[e]||envMap()}")
r("hemi.intensity=0;sun.castShadow=K.si>.01&&!NOSH;","hemi.intensity=0;sun.castShadow=(n===1||K.si>.01)&&!NOSH;")
r("const SD=new T.Vector3(.46,.72,.5).normalize();\n","\n")
r("function setHour(h){DAY.h=h;const p=phase(h);if(p!==isNight)light(p)}","function setHour(h){DAY.h=h;const p=phase(h);if(p!==isNight||p===1&&DAWN!==h<12)light(p);else sunStep()}")
# قيم كل وقت
r("sky:[.42,.47,.68],sk:.80,sun:0xff9a5c,si:.0,lamp:2.1,ex:1.05,bs:.13,th:1.0,em:1.9","sky:[.50,.47,.56],sk:.74,sun:0xff9a5c,si:3.,lamp:1.5,ex:.98,bs:.12,th:1.7,em:1.7")
r("ex:.74,bs:.05,th:2.2","ex:.66,bs:.06,th:3.2");r("ex:1.15,bs:.16,th:.9","ex:1.15,bs:.17,th:1.35")
# دقة الظل حسب الجهاز، وحد دقة العرض
r("sun.shadow.mapSize.set(2048,2048)","sun.shadow.mapSize.set(MOB?1024:2048,MOB?1024:2048)")
r("sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;","sun.shadow.bias=-.0005;sun.shadow.normalBias=MOB?.09:.06;")
r("{q:2,pr:1.6,fk:1,sh:1}]","{q:2,pr:MOB||TBL?1.75:2,fk:1,sh:1}]")
# ---- منحنى ACES الكامل ومعايرة sRGB وضباب جوي ----
a=s.index("vec3 tm(vec3 x){const float a=2.43");b=s.index("void main(){",a)
s=s[:a]+"""uniform highp sampler2D d;uniform highp mat4 iv;uniform vec3 cp,sD,sC,fC;uniform vec3 fk;
vec3 tm(vec3 c){c=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*c;vec3 a=c*(c+.0245786)-.000090537,b=c*(.983729*c+.4329510)+.238081;c=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*(a/b);return clamp(c,0.,1.);}
vec3 sr(vec3 c){return mix(1.055*pow(max(c,vec3(1e-5)),vec3(.4166667))-.055,c*12.92,step(c,vec3(.0031308)));}
"""+s[b:]
r("c*=mix(vec3(1.),mix(vec3(.20,.17,.155),vec3(1.),a),as);","""c*=mix(vec3(1.),mix(vec3(.20,.17,.155),vec3(1.),a),as);{highp float z=texture2D(d,u).x;if(z<.999995&&fk.x>0.){highp vec4 w=iv*vec4(vec3(u,z)*2.-1.,1.);vec3 v=w.xyz/w.w-cp;float D=length(v);v/=D;float t=v.y*fk.y*D,o=fk.x*D*exp(-max(cp.y,0.)*fk.y)*(abs(t)<1e-3?1.:(1.-exp(-t))/t),f=min(1.-exp(-o),.92),m=max(dot(v,sD),0.);c=mix(c,fC+sC*(pow(m,6.)*.55+pow(m,40.)*.6)*fk.z,f);}}""")
r("max(0.,l0-.62)*.42)","max(0.,l0-.50)*.85)")
r("c=tm(c*.90);c=pow(c,vec3(1./2.2));","c=tm(c*1.62);c=sr(c);")
r("lu:U(null),am:U(2.3),t:U(null),ao:U(null),","lu:U(null),am:U(2.3),d:U(A.depthTexture),iv:U(new T.Matrix4()),cp:U(new T.Vector3()),sD:U(new T.Vector3()),sC:U(new T.Color()),fC:U(new T.Color()),fk:U(new T.Vector3(0,.03,1)),t:U(null),ao:U(null),")
# الضباب الخطي القديم يبقى للأفق فقط
r("f:[90,1750]","f:[420,2300],af:[.00034,.022,.05]");r("f:[40,1300]","f:[320,2100],af:[.00105,.028,1.]");r("f:[20,1100]","f:[200,1700],af:[.00065,.030,.0]")
r("POST.th=K.th;","POST.th=K.th;C.fk.value.set(...K.af);C.fC.value.copy(scene.fog.color);")
# ---- عمق الميدان في التصوير فقط ----
r("mL=mk(`uniform sampler2D t;uniform float k;","""mD=mk(`uniform sampler2D t;uniform highp sampler2D d;uniform vec2 r;uniform float n,f,fo;float z(vec2 p){float x=texture2D(d,p).x*2.-1.;return 2.*n*f/(f+n-x*(f-n));}float co(float z){return clamp((z-fo*1.25)/max(z,.1)*1.15,0.,1.)+clamp((fo*.55-z)/max(z,.1),0.,.8);}
void main(){float c=co(z(u));vec3 s=texture2D(t,u).rgb;float w=1.;for(int i=0;i<40;i++){float a=float(i)*2.39996,q=sqrt((float(i)+.5)/40.);vec2 p=u+vec2(cos(a),sin(a))*q*r*13.;float k=co(z(p));float g=smoothstep(q-.12,q+.05,min(k,max(c,k*.35)));s+=min(texture2D(t,p).rgb,vec3(9.))*g;w+=g;}gl_FragColor=vec4(s/w,1.);}`,{t:U(null),d:U(A.depthTexture),r:U(new T.Vector2()),n:U(.14),f:U(1900),fo:U(3)}),DF=rt(),
  mL=mk(`uniform sampler2D t;uniform float k;""")
r("const c=mC.uniforms;c.t.value=A.texture;","const c=mC.uniforms;c.t.value=A.texture;c.iv.value.copy(CV).invert();c.cp.value.copy(cam.position);c.sD.value.copy(SD);c.sC.value.copy(sun.color).multiplyScalar(Math.min(1.4,sun.intensity*.36));GI.shJ.value.set((fr*5.588)%64,(fr*3.17)%64);if(POST.dof){DF.setSize(w,h);const m=mD.uniforms;m.t.value=A.texture;m.r.value.set(h/900/w,h/900/h);m.fo.value=POST.dof;go(mD,DF);c.t.value=DF.texture}")
r("$('bNight').textContent=['مغرب','ليل','نهار'][n]}","$('bNight').textContent=['مغرب','ليل','نهار'][n];sunStep(true)}")
r("sun:0xffe6c8,si:4.9","sun:0xffe2c0,si:3.7");r("li:[.014,.011,.018],ga:[1.01,.99,1.0]","li:[.016,.010,.012],ga:[1.03,.995,.955]")
s=s.replace("n:U(.12),f:U(900)","n:U(.14),f:U(1900)")
r("if(SNAP&&playing){tick(0.0001,ms/1000);snapNow()}","if(SNAP&&playing){POST.dof=DAY.dof===false?0:Math.max(1.6,third?camD+.4:7);for(let i=0;i<4;i++)tick(0.0001,ms/1000);snapNow();POST.dof=0}")
r("},DAY.snd);","},DAY.snd);B('عزل خلفية الصور',()=>DAY.dof=DAY.dof===false,DAY.dof!==false);")
r("snd:DAY.snd,bag:BAG","snd:DAY.snd,dof:DAY.dof,bag:BAG");r("DAY.snd=d.snd!==false;","DAY.snd=d.snd!==false;DAY.dof=d.dof!==false;")
# ---- مستوى تفاصيل ثان للناس البعيدين (نفس الرؤوس والحركة، سدس المثلثات) ----
r("return {hand:d.hand,m,an,pi,rg,head,","""let L_=null;if(!sep&&cap>1&&d.lidx){const li=new T.BufferAttribute(new Uint16Array(b64(d.lidx)),1);L_=[0,1].map(q=>{const G=new T.BufferGeometry();for(const a of['position','normal','uv'])G.setAttribute(a,g.attributes[a]);G.setIndex(li);const A=new T.InstancedBufferAttribute(new Float32Array(cap*4),4),I_=new T.InstancedBufferAttribute(new Float32Array(cap),1);A.setUsage(T.DynamicDrawUsage);I_.setUsage(T.DynamicDrawUsage);G.setAttribute('anim',A);G.setAttribute('pid',I_);const M=new T.InstancedMesh(G,mat,cap);M.customDepthMaterial=dm;M.castShadow=!q;M.receiveShadow=true;M.frustumCulled=false;M.count=0;scene.add(M);return {m:M,A,I:I_}})}
  // القريب يبقى كاملًا، والبعيد ينتقل إلى النسخة المبسطة
  const split=n=>{if(!L_){m.count=n;return}const M=m.instanceMatrix.array,R=(MOB?6.5:11)*(FK<1?.8:1),R2=R*R,x=cam.position.x,z=cam.position.z;let k=0;const c=[0,0];for(let i=0;i<n;i++){const dx=M[i*16+12]-x,dz=M[i*16+14]-z,q=dx*dx+dz*dz;if(q<R2){if(k!==i){M.copyWithin(k*16,i*16,i*16+16);an.array.copyWithin(k*4,i*4,i*4+4);pi.array[k]=pi.array[i]}k++}else{const j=q<1500?0:1,l=L_[j],t=c[j]++;for(let e=0;e<16;e++)l.m.instanceMatrix.array[t*16+e]=M[i*16+e];for(let e=0;e<4;e++)l.A.array[t*4+e]=an.array[i*4+e];l.I.array[t]=pi.array[i]}}m.count=k;for(let j=0;j<2;j++){const l=L_[j];l.m.count=c[j];l.m.visible=c[j]>0;if(c[j]){l.m.instanceMatrix.needsUpdate=l.A.needsUpdate=l.I.needsUpdate=true}}};
  return {split,hand:d.hand,m,an,pi,rg,head,""")
r("c.m.count=c.n;","c.split?c.split(c.n):c.m.count=c.n;")
r("scene.traverse(o=>{for(const m of [].concat(o.material||[])){","scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.isMeshStandardMaterial)o.receiveShadow=true;for(const m of [].concat(o.material||[])){")
r('window.__g={','window.__g={get FM_(){return FM},get FT_(){return FT},get TM_(){return TM},get CREW_(){return CREW},')
open('index.html','w').write(s)
