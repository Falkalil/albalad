function itex(k,srgb=true,wrap=true){const sh=k.startsWith('p_');if(sh&&TCACHE[k])return TCACHE[k];const t=itex0(k,srgb,wrap);if(sh)TCACHE[k]=t;return t}
function itex0(k,srgb=true,wrap=true){const q=IMG[k];if(q&&q.ktx){const c=k+srgb;if(TCACHE[c])return TCACHE[c];const t=TCACHE[c]=new T.CompressedTexture(null,q.width,q.height,q.fmt||T.RGBAFormat);if(!q.fmt){t.isCompressedTexture=false;t.isDataTexture=true;t.image={data:q.mips[0].data,width:q.width,height:q.height};t.generateMipmaps=true}else ktxTex_(t,q);if(LTX.includes(k.replace(/_[neo]$/,'')))(LTS[k]||(LTS[k]=[])).push(t);t.k_=k;t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;t.needsUpdate=true;return t}const t=new T.Texture(IMG[k]);if(LTX.includes(k.replace(/_[neo]$/,'')))(LTS[k]||(LTS[k]=[])).push(t);t.wrapS=t.wrapT=wrap?T.RepeatWrapping:T.ClampToEdgeWrapping;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;t.needsUpdate=true;return t}
// حبيبات الحجر الدقيقة وتفاوت اللون الواسع: تُضاف فوق كل خامة حسب موضعها في العالم
/* بروز حقيقي قرب الكاميرا (parallax occlusion): الشعاع يمشي داخل خريطة ارتفاع حتى يصطدم بالحجر، ثم شعاع ثانٍ نحو الشمس يعطي ظل الفواصل.
   الأرض: خريطة ارتفاع خامتها (pg = [الاسم، العمق بالمتر]). الجدران: خريطة الحجر المرجاني hCoral. يعمل في الوضوح العالي فقط (POMU، انظر pomSet) */
const POMU={value:0};function hTex(k){const t=itex(k,false);t.format=T.LuminanceFormat;return t}
const POMF=`uniform sampler2D pmH;uniform float pmK;float pmS=1.;
float pmR(inout vec2 p,vec2 dp,float lod,float j,vec2 ds,float k){float n=${MOB?'9.':'14.'},st=1./n,h=1.,a=0.,b=0.;vec2 q=p,o=p;float ph=1.;q+=dp*st*j;h=1.-st*j;for(int i=0;i<${MOB?9:14};i++){a=textureLod(pmH,q,lod).x;if(a>=h)break;o=q;ph=h;b=a;q+=dp*st;h-=st;}
float d1=a-h,d0=ph-b;float w=clamp(d1/max(d1+d0,1e-4),0.,1.);p=mix(q,o,w);h=mix(h,ph,w);float s=0.;if(k>0.)for(int i=1;i<=${MOB?4:6};i++){float t=(float(i)-.5*j)/${MOB?'4.':'6.'};s=max(s,textureLod(pmH,p+ds*t*(1.-h),lod).x-h-(1.-h)*t);}pmS=mix(1.,1.-smoothstep(.02,.22,s),k);return h;}
`;
/* أثر الزمن على الجدران: خطوط مطر من الأعلى، غبار عند الأساس، وتفاوت لون بين المساحات الكبيرة. wp موضع العالم وwn اتجاه السطح
   jn: فواصل بلاط كسوة على الأسطح المستوية المرتفعة، ولكل لوح درجة لون خاصة */
const WTHR=(jn=0,k=1)=>LITE?'':`{vec3 an=abs(wn);if(an.y<.35){vec3 tg=normalize(vec3(wn.z,0.,-wn.x));float hu=dot(wp,tg),D=length(wp-cameraPosition),fl=fract((wp.y-4.2)/3.6);
float s1=texture2D(gr,vec2(hu*.31,wp.y*.013+.2)).x,s2=texture2D(gr,vec2(hu*.083+.4,wp.y*.006)).x,b1=texture2D(gr,vec2(hu*.021+.1,wp.y*.027),2.).x;
float st=smoothstep(.50,.72,s1*.55+s2*.55-.03)*(.35+.65*smoothstep(.15,.95,fl))*smoothstep(3.,6.,wp.y),ds=exp(-max(wp.y,0.)/.8)*(.6+.8*b1);
vec3 c0=diffuseColor.rgb;c0*=mix(vec3(1.),vec3(.70,.66,.60),st*.55*${k.toFixed(2)});c0=mix(c0,c0*vec3(.66,.58,.48),clamp(ds,0.,1.)*.55*${k.toFixed(2)});c0*=1.+(b1-.5)*.34*${k.toFixed(2)};
${jn?`float fj=step(5.6,wp.y)*(1.-smoothstep(45.,95.,D))*(1.-smoothstep(.0015,.006,length(fwidth(wn))));if(fj>.01){vec2 q=vec2(hu/1.30,wp.y/.72);q.x+=step(1.,mod(q.y,2.))*.5;vec2 id=floor(q),e=abs(fract(q)-.5)*vec2(1.30,.72),w=max(fwidth(q)*vec2(1.30,.72),vec2(.006));float ln=max(smoothstep(.65-w.x*1.4,.65-w.x*.4,e.x),smoothstep(.36-w.y*1.4,.36-w.y*.4,e.y));
float ti=fract(sin(dot(id,vec2(12.9,78.2)))*437.5)-.5;c0*=1.+ti*.075*fj;c0*=1.-ln*.26*fj*min(1.,.012/max(w.x,w.y)+.25);}`:''}
diffuseColor.rgb=c0;}}`;
const DU={};function detail(m,amp=1,macro=1){const pg=LITE?null:{sett:['hSett',.030],pave:['hPave',.011],conc:['hConc',.011]}[m.map&&m.map.k_]||null,wl=!pg&&!LITE&&amp>=.55;if(!m.roughnessMap&&m.map&&m.map.k_&&IMG[m.map.k_+'_o'])m.roughnessMap=itex(m.map.k_+'_o',false);m.onBeforeCompile=sh=>{sh.uniforms.gr=DU.gr||(DU.gr={value:itex('grain',false)});if(pg||wl){const k=pg?pg[0]:'hCoral';sh.uniforms.pmH=DU[k]||(DU[k]={value:hTex(k)});sh.uniforms.pmK=POMU}for(const k of['dCoral','dPlas','dWood'])sh.uniforms[k]=DU[k]||(DU[k]={value:itex(k,false)});sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;').replace('#include <fog_vertex>',`#include <fog_vertex>
vec4 wq=vec4(transformed,1.);vec3 wn=objectNormal;
#ifdef USE_INSTANCING
wq=instanceMatrix*wq;wn=mat3(instanceMatrix)*wn;
#endif
vWP=(modelMatrix*wq).xyz;vWN=mat3(modelMatrix)*wn;`);
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
uniform sampler2D gr,dCoral,dPlas,dWood;varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF,mM,aoO=1.,wdG=0.;${pg||wl?POMF:''}`).replace('#include <uv_pars_fragment>',pg?'#include <uv_pars_fragment>\nvec2 uv0_(){return vUv;}vec2 pUv;\n#define vUv pUv':'#include <uv_pars_fragment>').replace('#include <map_fragment>',`${pg?`pUv=uv0_();{vec3 px=dFdx(vWP),py=dFdy(vWP);vec2 ux=dFdx(pUv),uy=dFdy(pUv);vec3 Vw=cameraPosition-vWP;float D=length(Vw);Vw/=D;float fk=pmK*(1.-smoothstep(${MOB?'6.,11.':'9.,17.'},D))*step(.9,abs(vWN.y));
if(fk>.01){vec3 N=vec3(0.,1.,0.),ka=cross(py,N),kb=cross(N,px);float dt=dot(px,ka);if(abs(dt)>1e-9){vec3 L=(vec4(directionalLights[0].direction,0.)*viewMatrix).xyz;float H=${pg[1].toFixed(3)}*fk;vec3 A=-vec3(Vw.x,0.,Vw.z)/max(Vw.y,.30)*H,S=vec3(L.x,0.,L.z)/max(L.y,.22)*H;
vec2 dp=(ux*dot(A,ka)+uy*dot(A,kb))/dt,ds=(ux*dot(S,ka)+uy*dot(S,kb))/dt;float ld=max(0.,.5*log2(max(dot(ux,ux),dot(uy,uy))*1048576.)-.5),j=fract(52.9829189*fract(dot(gl_FragCoord.xy+shJ,vec2(.06711056,.00583715))));
float h=pmR(pUv,dp,ld,j,ds,fk);aoO*=mix(1.,.45+.55*smoothstep(0.,.75,h),fk);}}}
`:''}#include <map_fragment>
${LITE?'dG=vec3(0.);dF=0.;{float M=texture2D(gr,vWP.xz*.0063+.3,4.).x-.5;mM=M*.8;diffuseColor.rgb*=1.+M*'+(macro*1.2).toFixed(2)+';}':`{vec3 an=abs(vWN);vec2 q=an.y>.6?vWP.xz*vec2(1.,-1.):an.x>an.z?vec2(vWP.z*-sign(vWN.x),vWP.y):vec2(vWP.x*sign(vWN.z),vWP.y);dF=1.-smoothstep(5.,24.,length(vWP-cameraPosition));
dG=texture2D(gr,q*1.15).xyz-.502;vec3 d2=texture2D(gr,q*4.1+.37).xyz-.502;dG=dG*.75+d2*.6*(1.-smoothstep(2.,9.,length(vWP-cameraPosition)));
float dQ=length(vWP-cameraPosition)+(${amp.toFixed(2)}<.55?99.:0.);
if(an.y<.6&&dQ<${MOB?"20.":"34."}){vec3 dc=diffuseColor.rgb;
#ifdef USE_MAP
dc=mapTexelToLinear(texture2D(map,vUv,4.5)).rgb;
#endif
#ifdef USE_COLOR
dc*=vColor.rgb;
#endif
float mx=max(dc.r,max(dc.g,dc.b)),mn=min(dc.r,min(dc.g,dc.b)),st=(mx-mn)/max(mx,.02),wd=smoothstep(.46,.62,st)*(1.-smoothstep(.42,.78,mx)),sn;
#ifdef USE_MAP
wd*=1.-smoothstep(.17,.27,mx);
#endif
sn=smoothstep(.20,.36,st)*(1.-wd)*(1.-smoothstep(.58,.74,st));
#ifndef USE_MAP
sn=0.;
#endif
float fd=1.-smoothstep(${MOB?"9.,20.":"16.,34."},dQ);
${wl?`float pf=sn*pmK*(1.-smoothstep(${MOB?'5.,10.':'8.,15.'},dQ));if(pf>.03){vec3 wN=normalize(vWN),Tn=normalize(cross(vec3(0.,1.,0.),wN)),Vw=normalize(cameraPosition-vWP),L=(vec4(directionalLights[0].direction,0.)*viewMatrix).xyz;float H=.042*.42*pf,ln=dot(L,wN);
vec2 p2=q*.42,dp=-vec2(dot(Vw,Tn),Vw.y)/max(dot(Vw,wN),.34)*H,ds=vec2(dot(L,Tn),L.y)/max(ln,.25)*H;float j=fract(52.9829189*fract(dot(gl_FragCoord.xy+shJ,vec2(.06711056,.00583715)))),ld=max(0.,log2(max(dQ,.2)*.42*1024.*.0016));float h=pmR(p2,dp,ld,j,ds,ln>.02?pf:0.);q=p2/.42;aoO*=mix(1.,.50+.50*smoothstep(0.,.6,h),pf);}`:''}
vec3 a=texture2D(dCoral,q*.42).xyz,b=texture2D(dPlas,q*.37+.31).xyz,w=texture2D(dWood,q*vec2(1.7,.55)).xyz;float pw=smoothstep(.025,.07,st);
#ifndef USE_MAP
pw*=.7;
#endif
vec3 e=(a*sn+b*(1.-sn-wd)+w*wd)-.5;e.x*=sn*1.25+(1.-sn-wd)*.55*pw+wd*1.05;e.yz*=mix(1.,pw,1.-sn-wd);e.yz*=sn*1.6+(1.-sn-wd)*1.15+wd*1.5;dG=dG*(1.-.55*fd)+e*fd*1.15;dF=max(dF,fd);wdG=wd*fd;aoO*=1.+min(0.,e.x)*(.9*sn+.7*wd)*fd;}
float M=texture2D(gr,(vWP.xz+vWP.y*.7)*.021,3.).x*.5+texture2D(gr,(vWP.xz-vWP.y*.4)*.0063+.3,4.).x*.5;float gu_=smoothstep(.55,.65,an.y);mM=M-.5;diffuseColor.rgb*=(1.+dG.x*1.5*dF*${amp.toFixed(2)})*(1.+mM*${(macro*1.5).toFixed(2)}*mix(1.,.40,gu_));mM=mM*(.5+gu_)+gu_*.10;}`}${wl?`{vec3 wp=vWP,wn=normalize(vWN);${WTHR(0,.75)}}`:''}`).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
#ifdef USE_ROUGHNESSMAP
{vec4 o_=texture2D(roughnessMap,vUv);aoO*=o_.r;roughnessFactor=o_.a;}roughnessFactor=clamp(roughnessFactor-(mM*.45+dG.x*.40*dF)*step(.25,roughnessFactor)-wdG*.12,.07,1.);
#else
roughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF-wdG*.20,.30,1.);
#endif`).replace('#include <aomap_fragment>','#include <aomap_fragment>\nreflectedLight.indirectDiffuse*=mix(1.,aoO,.75);reflectedLight.directDiffuse*=mix(1.,aoO,.30);reflectedLight.indirectSpecular*=aoO*aoO;reflectedLight.directSpecular*=aoO;'+(pg||wl?'reflectedLight.directDiffuse*=pmS;reflectedLight.directSpecular*=pmS;':''))
 .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
${LITE?'':`{vec3 wN=normalize(vWN);vec3 B=abs(wN.y)>.6?vec3(0.,0.,-1.):vec3(0.,1.,0.);vec3 Tn=normalize(cross(B,wN));normal=normalize(normal+(viewMatrix*vec4((Tn*dG.y+B*dG.z)*1.1*dF*${amp.toFixed(2)},0.)).xyz);}`}`)};m.customProgramCacheKey=()=>'dw'+amp+macro+(pg?pg[0]:wl?'w':'');return m}
function pbr(k,{dt=1,...o}={}){const m=detail(new T.MeshStandardMaterial(Object.assign({map:itex(k),normalMap:LITE?null:itex(k+'_n',false),roughness:.88,metalness:0,vertexColors:true,envMapIntensity:.5,shadowSide:T.DoubleSide},o)),dt);if(IMG[k+'_o'])m.roughnessMap=itex(k+'_o',false);if(IMG[k+'_e']){m.emissiveMap=itex(k+'_e');m.emissive=new T.Color(0,0,0);night.push(m)}return m}
function signed(k,off){const i=IMG[k],[c,g]=cv(i.width,i.height);g.drawImage(i,0,0);g.textAlign='center';g.textBaseline='middle';const px=i.width/32;g.font=`${px*.42|0}px Lalezar, Tahoma`;for(let b=0;b<8;b++){const x=(b+.5)*4*px,y=(4.2-3.35)/4.2*i.height,d=g.getImageData(x-px,y,1,1).data,l=d[0]+d[1]+d[2]>420;g.save();g.translate(x,y);g.scale(i.height/i.width*32/4.2<1?1:1,1);g.fillStyle=l?'#5a2018':'#f3e6c8';g.fillText(SIGN[(b+off)%16],0,0,px*2.9);g.restore()}const t=tex(c);return t}
function paving(k){return itex(k)}
