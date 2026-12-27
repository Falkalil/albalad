"""المرحلة الثالثة: سيارات بمقصورة وزجاج شفاف ودهان معدني وكشافات حقيقية وغبار"""
s=open('index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:raise SystemExit(f'p3 {c}!={n}: {a[:110]}')
    s=s.replace(a,b)
r("const CTY=['sedan','suv','pickup','van','hatch'],","const CTY=['sedan','suv','pickup','van','hatch','classic'],")
r("hatch:[2.0,.92]};","hatch:[2.0,.92],classic:[2.4,.93]};")
r("u<.40?'sedan':u<.66?'suv':u<.79?'pickup':u<.90?'hatch':'van'","u<.33?'sedan':u<.58?'suv':u<.70?'pickup':u<.81?'hatch':u<.90?'van':'classic'")
r("'#2f4a63','#8a7a62']","'#2f4a63','#8a7a62','#e4e0d2','#c9ccd0','#7b2320','#1f3b30','#b8a888','#3b5f86']")
r("const float cRG[12]=float[12](.30,.045,.10,.46,.86,.24,.07,.09,.12,.42,.9,.12);const float cMT[12]=float[12](.22,0.,1.,0.,0.,.92,.1,0.,0.,0.,0.,.2);","const float cRG[15]=float[15](.32,.045,.10,.46,.86,.24,.07,.07,.12,.42,.9,.12,.78,.86,.2);const float cMT[15]=float[15](.9,0.,1.,0.,0.,.92,.1,0.,0.,0.,0.,.2,0.,0.,0.);float pMt(vec3 c){return mix(.90,.12,smoothstep(.38,.70,dot(c,vec3(.33))));}")
# السائق لا يظهر في السيارات الواقفة
r("transformed=q+vec3(ax,${f(D.R)},0.);}`);","transformed=q+vec3(ax,${f(D.R)},0.);}if(abs(mw_.x-13.)<.5&&spin.z<.5)transformed=vec3(0.,.4,0.);`);")
# المصباح الخلفي: عدسة داكنة وشريط مضيء
r("if(kP(7.)>.5){float b_=smoothstep(.02,.16,abs(fract(vO.y*17.)-.5));diffuseColor.rgb=mix(vec3(.05,.003,.003),vec3(.30,.012,.010),b_);}","if(kP(7.)>.5)diffuseColor.rgb=vec3(.065,.003,.004)*(.65+.35*smoothstep(.2,.5,abs(fract((vO.z+vO.x)*42.)-.5)));")
r("kP(7.)*vec3(1.,.035,.02)*(on*.45+vL_.y*1.9)*(.35+.65*smoothstep(.02,.16,abs(fract(vO.y*17.)-.5)))","(kP(7.)*(on*.10+vL_.y*.75+.012)+kP(14.)*(on*1.5+vL_.y*3.2+.05))*vec3(1.,.035,.02)")
# الدهان: معدن ملون + طبقة لامعة، وانعكاس السماء والمباني الخشن ملون بلون الدهان
r("mix(diffuseColor.rgb,vColor*.68,pm);\n#endif","mix(diffuseColor.rgb,vColor*mix(.66,.55,smoothstep(.45,.8,vColor.g))*(1.+pm*.10*(fract(sin(dot(floor(vO*420.),vec3(12.9,78.2,37.7)))*43758.5)-.5)*step(length(vViewPosition),7.)),pm);vPt=vColor;\n#endif")
r("float metalnessFactor=cMT[kI]*(1.-du);","float metalnessFactor=(kI==0?pMt(vPt):cMT[kI])*(1.-du);")
r("float kP(float a){return step(abs(vK_-a),.5);}'","float kP(float a){return step(abs(vK_-a),.5);}vec3 vPt=vec3(.6);'")
r("{float rf=pm*(1.-du*3.)+gz+kP(6.)+kP(7.)*.6+kP(2.)*.5;","{float rf=pm*(1.-du*3.)+gz+kP(6.)+kP(7.)*.8+kP(2.)*.5+kP(5.)*.25;float gA_=diffuseColor.a;")
r("*rf*mix(vC_.a,1.,.3);}}","""*rf*mix(vC_.a,1.,.3);
float mt_=pm*pMt(vPt)*(1.-du*2.)+kP(5.)*.8+kP(2.)*.3;if(mt_>.02){vec3 kb=texture2D(skT,vec2(az+skO.x,clamp(asin(clamp(d.y,-1.,1.))*.63661977,.02,.98)),4.5).rgb;kb*=kb*skO.y;kb=mix(gr*1.6+bl*.35,kb,smoothstep(-.12,.30,d.y));gl_FragColor.rgb+=kb*mix(vC_.rgb,vPt*1.25,pm)*mt_*.55*mix(vC_.a,1.,.2);}
#ifdef GLS
gA_=clamp(mix(.34,.55,step(vO.x,-.25))+f*1.2,0.,.97);gl_FragColor.rgb*=1.;
#endif
}gl_FragColor.a=gA_;}""")
r("sh.fragmentShader=sh.fragmentShader.replace('#include <tonemapping_fragment>',`{float rf=","if(m.defines.GLS)sh.fragmentShader=sh.fragmentShader.replace('#include <premultiplied_alpha_fragment>','');sh.fragmentShader=sh.fragmentShader.replace('#include <tonemapping_fragment>',`{float rf=")
r("customProgramCacheKey=()=>'car2'+k;return m}","customProgramCacheKey=()=>'car3'+k+(m.defines.GLS||'');return m}")
r("const D=CARS[k],m=mk(k,D),S={k,D,m:{}};","const D=CARS[k],m=mk(k,D),mg=mk(k,D),S={k,D,m:{}};mg.defines.GLS='1';mg.transparent=true;mg.depthWrite=false;mg.premultipliedAlpha=true;")
r("x.count=0;scene.add(x);S.m[lod]={x,sp,cap,n:0}}TM.push(S)}","""x.count=0;scene.add(x);let gx=null;
   if(lod==='hi'){const I=g.index.array,W=g.attributes.mw_,A=[],B=[];for(let i=0;i<I.length;i+=3)(W.getX(I[i])===1?B:A).push(I[i],I[i+1],I[i+2]);g.setIndex(new T.BufferAttribute(new Uint16Array(A),1));const q=new T.BufferGeometry();for(const a in g.attributes)q.setAttribute(a,g.attributes[a]);q.setIndex(new T.BufferAttribute(new Uint16Array(B),1));gx=new T.InstancedMesh(q,mg,cap);gx.instanceMatrix=x.instanceMatrix;gx.instanceColor=x.instanceColor;gx.frustumCulled=false;gx.castShadow=false;gx.receiveShadow=true;gx.count=0;gx.renderOrder=6;scene.add(gx)}
   S.m[lod]={x,sp,cap,n:0,gx}}TM.push(S)}""")
r("M.x.count=M.n;M.x.instanceMatrix","M.x.count=M.n;M.x.visible=M.n>0;if(M.gx){M.gx.count=M.n;M.gx.visible=M.n>0}M.x.instanceMatrix")
# كشافات سيارة اللاعب: ضوء حقيقي على كل الخامات
r("const GI={shJ:","const GI={cH:{value:new T.Vector4(0,-99,0,0)},cD:{value:new T.Vector4(1,0,0,0)},shJ:")
r("uniform vec4 giL[12];\n","uniform vec4 giL[12];uniform vec4 cH,cD;\n")
r("+giLamp*gE.z*(1.-.25*gN.y));","+giLamp*gE.z*(1.-.25*gN.y));if(cH.w>0.){for(int i=0;i<2;i++){vec3 q=cH.xyz+vec3(-cD.z,0.,cD.x)*(i==0?cD.w:-cD.w)-gW;float l=length(q);if(l<60.){q/=l;vec3 a=-q;float az=dot(a.xz,cD.xz),sd=abs(a.x*cD.z-a.z*cD.x),el=a.y-cD.y;float c=(1.-smoothstep(.05,.50,sd))*step(0.,az)*(1.-smoothstep(-.045,.030,el))*smoothstep(-.62,-.10,el)*(.45+1.5*smoothstep(-.20,-.02,el));irradiance+=vec3(1.,.90,.74)*cH.w*c*mix(.05+.95*max(dot(gN,q),0.),3.6,smoothstep(.55,.9,gN.y)*(1.-smoothstep(.4,1.2,gW.y)))*230./(14.+l*l*.42)*(1.-l/60.)*step(.35,l);}}}")
r("glow.visible=!!car&&isNight>0;if(car){","{const on=car&&isNight>0?1:0;GI.cH.value.w=on*(isNight===1?.55:1);if(on){const D=TM[CTY.indexOf(car.type)].D,c=Math.cos(car.a),q=Math.sin(car.a);GI.cH.value.set(car.x+c*(D.L/2+.05),.72,-(car.y+q*(D.L/2+.05)),GI.cH.value.w);GI.cD.value.set(c,-.035-(car.dive||0),-q,D.W*.68)}}dustStep();glow.visible=false;if(car){")
r("function drawCars(){","""let DST=null,dA=0,dT=0,dN=0;function dustStep(){if(!DST){if(!car)return;const N=MOB?36:70,g=new T.BufferGeometry(),p=new Float32Array(N*3),l=new Float32Array(N*2);for(let i=0;i<N;i++)l[i*2]=9;g.setAttribute('position',new T.BufferAttribute(p,3).setUsage(T.DynamicDrawUsage));g.setAttribute('lf',new T.BufferAttribute(l,2).setUsage(T.DynamicDrawUsage));
  const m=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{c:{value:new T.Color()},h:{value:innerHeight}},vertexShader:'attribute vec2 lf;varying float a;varying float s_;uniform float h;void main(){vec4 q=modelViewMatrix*vec4(position,1.);float t=clamp(lf.x,0.,1.);a=(1.-t)*(1.-t)*smoothstep(0.,.10,t)*lf.y*step(lf.x,1.);s_=lf.y;gl_Position=projectionMatrix*q;{vec4 n=projectionMatrix*vec4(0.,0.,min(q.z+2.2,-.3),1.);gl_Position.z=n.z/n.w*gl_Position.w;}gl_PointSize=min(260.,(.5+2.3*t)*h*.9/max(1.2,-q.z));}',fragmentShader:'uniform vec3 c;varying float a;varying float s_;void main(){vec2 p=gl_PointCoord-.5;float r=length(p);float n=sin(p.x*17.+s_*40.)*sin(p.y*15.+s_*23.)*.06;gl_FragColor=vec4(c,a*smoothstep(.5,.05,r+n));}'});
  DST=new T.Points(g,m);DST.frustumCulled=false;DST.renderOrder=7;DST.N=N;DST.v=new Float32Array(N*3);scene.add(DST)}
 const now=performance.now()/1000,dt=Math.min(.06,Math.max(.001,now-dT));dT=now;const P_=DST.geometry.attributes.position,L=DST.geometry.attributes.lf;let live=0;
 if(car){const v=Math.abs(car.vf||0)+Math.abs(car.vl||0)*1.6;dA+=v*dt;if(v>7&&dA>.55){dA=0;for(const s of[-1,1]){const D=TM[CTY.indexOf(car.type)].D,c=Math.cos(car.a),q=Math.sin(car.a),i=dN=(dN+1)%DST.N,x=D.ax[1]-.35,z=s*(D.W-.18);P_.setXYZ(i,car.x+c*x-q*z,.16,-(car.y+q*x+c*z));DST.v[i*3]=c*v*.18+R(-.4,.4);DST.v[i*3+1]=R(.25,.7);DST.v[i*3+2]=-q*v*.18+R(-.4,.4);L.setXY(i,0,Math.min(.24,(v-5)*.026)*R(.7,1.2))}}}
 for(let i=0;i<DST.N;i++){const a=L.getX(i);if(a>=1)continue;live++;L.setX(i,a+dt/1.5);const k=Math.exp(-dt*1.6);P_.setXYZ(i,P_.getX(i)+DST.v[i*3]*dt,P_.getY(i)+DST.v[i*3+1]*dt,P_.getZ(i)+DST.v[i*3+2]*dt);for(let e=0;e<3;e++)DST.v[i*3+e]*=k}
 DST.visible=live>0;if(live){P_.needsUpdate=L.needsUpdate=true;const n=isNight;DST.material.uniforms.c.value.setRGB(...(n===0?[.62,.53,.42]:n===1?[.34,.24,.17]:[.075,.062,.048]));DST.material.uniforms.h.value=renderer.domElement.height}}
function drawCars(){""")
r('KIT.CARS.van={','KIT.CARS.classic={top:19,accel:4.4,brake:9,reverse:5,turn:1.6,grip:.15,slide:.045,L:4.75,W:1.78};KIT.CARS.van={')
r('kP(11.)*vec3(1.,.96,.88)*(on*5.5+.10)','kP(11.)*vec3(1.,.96,.88)*(on*11.+.10)');r('kP(6.)*vec3(1.,.95,.85)*on*.10','kP(6.)*vec3(1.,.95,.85)*on*.045')
open('index.html','w').write(s)
