function itex(k,srgb=true,wrap=true){const sh=k.startsWith('p_');if(sh&&TCACHE[k])return TCACHE[k];const t=itex0(k,srgb,wrap);if(sh)TCACHE[k]=t;return t}
function itex0(k,srgb=true,wrap=true){const q=IMG[k];if(q&&q.ktx){const c=k+srgb;if(TCACHE[c])return TCACHE[c];const t=TCACHE[c]=new T.CompressedTexture(null,q.width,q.height,q.fmt||T.RGBAFormat);if(!q.fmt){t.isCompressedTexture=false;t.isDataTexture=true;t.image={data:q.mips[0].data,width:q.width,height:q.height};t.generateMipmaps=true}else ktxTex_(t,q);if(LTX.includes(k.replace(/_[neo]$/,'')))(LTS[k]||(LTS[k]=[])).push(t);t.k_=k;t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;t.needsUpdate=true;return t}const t=new T.Texture(IMG[k]);if(LTX.includes(k.replace(/_[neo]$/,'')))(LTS[k]||(LTS[k]=[])).push(t);t.wrapS=t.wrapT=wrap?T.RepeatWrapping:T.ClampToEdgeWrapping;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;t.needsUpdate=true;return t}
// حبيبات الحجر الدقيقة وتفاوت اللون الواسع: تُضاف فوق كل خامة حسب موضعها في العالم
const DU={};function detail(m,amp=1,macro=1){if(!m.roughnessMap&&m.map&&m.map.k_&&IMG[m.map.k_+'_o'])m.roughnessMap=itex(m.map.k_+'_o',false);m.onBeforeCompile=sh=>{sh.uniforms.gr=DU.gr||(DU.gr={value:itex('grain',false)});for(const k of['dCoral','dPlas','dWood'])sh.uniforms[k]=DU[k]||(DU[k]={value:itex(k,false)});sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;').replace('#include <fog_vertex>',`#include <fog_vertex>
vec4 wq=vec4(transformed,1.);vec3 wn=objectNormal;
#ifdef USE_INSTANCING
wq=instanceMatrix*wq;wn=mat3(instanceMatrix)*wn;
#endif
vWP=(modelMatrix*wq).xyz;vWN=mat3(modelMatrix)*wn;`);
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
uniform sampler2D gr,dCoral,dPlas,dWood;varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF,mM,aoO=1.,wdG=0.;`).replace('#include <map_fragment>',`#include <map_fragment>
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
sn=smoothstep(.20,.36,st)*(1.-wd);
#ifndef USE_MAP
sn=0.;
#endif
float fd=1.-smoothstep(${MOB?"9.,20.":"16.,34."},dQ);
vec3 a=texture2D(dCoral,q*.42).xyz,b=texture2D(dPlas,q*.37+.31).xyz,w=texture2D(dWood,q*vec2(1.7,.55)).xyz;float pw=smoothstep(.025,.07,st);
#ifndef USE_MAP
pw*=.7;
#endif
vec3 e=(a*sn+b*(1.-sn-wd)+w*wd)-.5;e.x*=sn*1.25+(1.-sn-wd)*.55*pw+wd*1.05;e.yz*=mix(1.,pw,1.-sn-wd);e.yz*=sn*1.6+(1.-sn-wd)*1.15+wd*1.5;dG=dG*(1.-.55*fd)+e*fd*1.15;dF=max(dF,fd);wdG=wd*fd;aoO*=1.+min(0.,e.x)*(.9*sn+.7*wd)*fd;}
float M=texture2D(gr,(vWP.xz+vWP.y*.7)*.021,3.).x*.5+texture2D(gr,(vWP.xz-vWP.y*.4)*.0063+.3,4.).x*.5;float gu_=smoothstep(.55,.65,an.y);mM=M-.5;diffuseColor.rgb*=(1.+dG.x*1.5*dF*${amp.toFixed(2)})*(1.+mM*${(macro*1.5).toFixed(2)}*mix(1.,.40,gu_));mM=mM*(.5+gu_)+gu_*.10;}`}`).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
#ifdef USE_ROUGHNESSMAP
{vec4 o_=texture2D(roughnessMap,vUv);aoO*=o_.r;roughnessFactor=o_.a;}roughnessFactor=clamp(roughnessFactor-(mM*.45+dG.x*.40*dF)*step(.25,roughnessFactor)-wdG*.12,.07,1.);
#else
roughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF-wdG*.20,.30,1.);
#endif`).replace('#include <aomap_fragment>','#include <aomap_fragment>\nreflectedLight.indirectDiffuse*=mix(1.,aoO,.75);reflectedLight.directDiffuse*=mix(1.,aoO,.30);reflectedLight.indirectSpecular*=aoO*aoO;reflectedLight.directSpecular*=aoO;')
 .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
${LITE?'':`{vec3 wN=normalize(vWN);vec3 B=abs(wN.y)>.6?vec3(0.,0.,-1.):vec3(0.,1.,0.);vec3 Tn=normalize(cross(B,wN));normal=normalize(normal+(viewMatrix*vec4((Tn*dG.y+B*dG.z)*1.1*dF*${amp.toFixed(2)},0.)).xyz);}`}`)};m.customProgramCacheKey=()=>'dt'+amp+macro;return m}
function pbr(k,{dt=1,...o}={}){const m=detail(new T.MeshStandardMaterial(Object.assign({map:itex(k),normalMap:LITE?null:itex(k+'_n',false),roughness:.88,metalness:0,vertexColors:true,envMapIntensity:.5,shadowSide:T.DoubleSide},o)),dt);if(IMG[k+'_o'])m.roughnessMap=itex(k+'_o',false);if(IMG[k+'_e']){m.emissiveMap=itex(k+'_e');m.emissive=new T.Color(0,0,0);night.push(m)}return m}
function signed(k,off){const i=IMG[k],[c,g]=cv(i.width,i.height);g.drawImage(i,0,0);g.textAlign='center';g.textBaseline='middle';const px=i.width/32;g.font=`${px*.42|0}px Lalezar, Tahoma`;for(let b=0;b<8;b++){const x=(b+.5)*4*px,y=(4.2-3.35)/4.2*i.height,d=g.getImageData(x-px,y,1,1).data,l=d[0]+d[1]+d[2]>420;g.save();g.translate(x,y);g.scale(i.height/i.width*32/4.2<1?1:1,1);g.fillStyle=l?'#5a2018':'#f3e6c8';g.fillText(SIGN[(b+off)%16],0,0,px*2.9);g.restore()}const t=tex(c);return t}
function paving(k){return itex(k)}
