let EL=0,ERA=0,ERL=1,ERB=0,SEAM=null,SEAOB=null,DRN=null;const scene=new T.Scene(),cam=new T.PerspectiveCamera(70,1,.14,1900);cam.rotation.order='YXZ';cam.layers.enable(1);{const f=scene.add.bind(scene);scene.add=(...a)=>{if(EL)for(const o of a)o.traverse(m=>m.layers.set(EL));return f(...a)}}
const hemi=new T.HemisphereLight(0xcfe4ff,0xb79a72,.75),sun=new T.DirectionalLight(0xfff0d2,1.5);scene.add(hemi,sun,sun.target);
sun.castShadow=true;sun.shadow.mapSize.set(MOB?1024:2048,MOB?1024:2048);Object.assign(sun.shadow.camera,{left:-46,right:46,top:46,bottom:-46,near:10,far:260});sun.shadow.bias=-.0005;sun.shadow.normalBias=MOB?.09:.06;
scene.fog=new T.Fog(0xdfe3dc,60,330);let envD,envN;
const skyM=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color()},b:{value:new T.Color()},n:{value:0},ct:{value:0},gk:{value:1},dk:{value:0},hz:{value:new T.Color()},lin:{value:0},hd:{value:null},hi_:{value:0},ld:{value:new T.Vector3(-.93,.055,-.30).normalize()},tx:{value:null},of_:{value:new T.Vector2()},sd:{value:new T.Vector3(.46,.72,.5).normalize()}},vertexShader:'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v;uniform vec3 a,b,sd,hz;uniform float n,lin,dk,gk;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,m=.5;for(int i=0;i<5;i++){s+=m*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p;m*=.5;}return s;}
uniform float ct;
vec2 cl(vec2 q,float m){float w=fb(q*.7+vec2(4.1,1.7));float f=fb(q+w*.55);return vec2(smoothstep(m,m+.30,f),f);}
uniform sampler2D tx,hd;uniform vec2 of_;uniform float hi_;uniform vec3 ld;
void main(){vec3 d=normalize(v);float y=max(d.y,0.),s=max(dot(d,sd),0.);vec3 lo=ld;float az=dot(normalize(d.xz+1e-4),normalize(lo.xz))*.5+.5;
vec2 uv=vec2(atan(d.z,d.x)*.15915494+of_.x,clamp(asin(clamp(d.y,-1.,1.))*.63661977,.0025,.9985));vec2 e_=vec2(1.1/4096.,0.),f_=vec2(0.,1.1/1024.);vec3 c0=texture2D(tx,uv).rgb,c=(texture2D(tx,uv+e_+f_*.5).rgb+texture2D(tx,uv-e_-f_*.5).rgb+texture2D(tx,uv+f_-e_*.5).rgb+texture2D(tx,uv-f_+e_*.5).rgb)*.25;float st_=smoothstep(.02,.08,abs(c0.g-c.g));c=mix(c,c0,st_);c+=(h(gl_FragCoord.xy*.013+fract(ct))-.5)*mix(.010,.004,n);c=max(c,0.);c*=c*of_.y;if(lin>.5){c=texture2D(hd,vec2(uv.x,(hi_+clamp(asin(clamp(d.y,0.,1.))*.63661977,.008,.992))/3.)).rgb;c=(exp2(c*8.00562455)-1.)/16.;}
float dy=(1.-n)*(1.-dk);
c=mix(c,vec3(.80,.86,.93)*1.02,dy*(.62*exp(-y*13.)+.10*exp(-y*3.)));
c=mix(c,mix(hz*.55,vec3(1.2,.44,.17),az*az*az),dk*exp(-y*12.)*(.20+.34*az));
if(dk>.5){float l_=dot(c,vec3(.3,.55,.15)),h_=clamp(y*1.25+(1.-az)*.22,0.,1.),b_=smoothstep(.10,.55,l_);vec3 w_=mix(vec3(1.62,.90,.36),vec3(1.34,.92,.60),smoothstep(.04,.50,h_));w_=mix(w_,vec3(.78,.90,1.22),smoothstep(.22,.80,h_)*(1.-b_*.75));c=mix(c,l_*w_*mix(1.42,1.08,h_),gk*.88);c+=vec3(1.1,.52,.16)*gk*pow(az,9.)*exp(-y*5.5)*.55;}
c=mix(c,vec3(.10,.085,.10)*.55,n*.45*exp(-y*6.));
c+=dy*(vec3(1.,.95,.84)*smoothstep(.99965,.99985,s)*14.+vec3(1.,.92,.78)*pow(s,520.)*2.4+vec3(1.,.90,.72)*pow(s,14.)*.14);
if(n>.5){vec2 q=floor(uv*vec2(2600.,650.));float tw=sin(ct*2.3+h(q)*90.);c*=1.+st_*(.1+.5*tw);vec3 md=normalize(vec3(sd.x,.3151*length(sd.xz),sd.z));float mo=max(dot(d,md),0.);vec2 mp=vec2(dot(d,normalize(cross(md,vec3(0.,1.,0.)))),d.y-md.y)*70.;c=mix(c,vec3(.13,.15,.19),.9*smoothstep(.9975,.9996,mo));c+=vec3(.42,.46,.56)*pow(mo,2600.)*.8;c=mix(c,vec3(1.75,1.68,1.5)*(1.-.38*smoothstep(.42,.70,ns(mp*1.7+9.)*.65+ns(mp*4.1+2.)*.35)),smoothstep(.99984,.99988,mo));}
if(d.y<0.)c=mix(c,vec3(.42,.36,.29)*mix(1.,.08,n),smoothstep(0.,-.12,d.y));
gl_FragColor=linearToOutputTexel(vec4(c,1.));}`});
skyM.depthTest=false;const sky=new T.Mesh(new T.SphereGeometry(1500,24,14),skyM);sky.renderOrder=-50;sky.frustumCulled=false;scene.add(sky);

