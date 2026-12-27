s=open('base.html').read()
def r(a,b,cnt=False):
    global s
    assert a in s,'NOT FOUND: '+a[:90]; s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---------- الواجهة ----------
r('<button id="bRun" aria-pressed="false">جري</button>','<button id="bView" aria-pressed="false">من عيني</button>\n  <button id="bRun" aria-pressed="false">جري</button>')
r('بشوارعها وأسمائها الحقيقية.</p>','بشوارعها ومعالمها وأسمائها الحقيقية.</p>')
r('العصا على اليسار للمشي،','العصا على اليسار للمشي، وادفعها بعيدًا للجري،')
r('وM للخريطة. مخططات','وM للخريطة وV لتغيير المنظور. مخططات')
r('© مساهمو OpenStreetMap.','© مساهمو OpenStreetMap. الشخصيات من MakeHuman والخامات المصوّرة من Poly Haven (CC0)، والحركة من مكتبة CMU.')
r('<span id="hs">نبني البيوت والأزقة…</span>','<span id="hs">نجهّز الخامات والناس…</span><div id="pb"><i></i></div>')
r('@media(min-width:900px){#mini','#pb{width:min(260px,70vw);height:8px;border-radius:4px;background:#6b3a22;margin:16px auto 0;overflow:hidden}#pb i{display:block;height:100%;width:0;background:#f6ecda}\n@media(min-width:900px){#mini')
# ---------- الخامات ----------
cut("const WD=[[","/* ---------- المشهد ---------- */",r"""
const SIGN=['عطور وبخور','أقمشة','بهارات','ذهب ومجوهرات','مشالح','عسل وسمن','تمور','سبح وخواتم','أحذية شرقية','مكسرات','مفروشات','ساعات','خياط','ملابس','قهوة وهيل','بخاري'];
const IMG={},PPL={};let CARS;
async function load(){
  const T1=['w0','w1','w3','g0','g1','g2','ros','w4','w5','queen','pink','brick','slat','postw'],ims=[];
  for(const k of T1)ims.push(k+'.jpg',k+'_n.jpg',k+'_e.jpg');ims.push('sett.jpg','sett_n.jpg','slab.jpg','slab_n.jpg','tar.jpg','tar_n.jpg','leaf.png','palm.png','grain.png','weave.png');
  const pp=['hero','red','white','old','bare','boy','abaya','niqab','taupe','work','casual'];for(const p of pp)ims.push('p_'+p+'.jpg');
  let n=0;const all=ims.length+pp.length*3,tick=k=>{n+=k;$('pb').firstElementChild.style.width=Math.round(n/all*100)+'%'};
  await Promise.all([fetch('t/cars.json').then(r=>r.json()).then(d=>CARS=d),...ims.map(f=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{IMG[f.replace(/\.\w+$/,'')]=i;tick(1);ok()};i.onerror=()=>no(new Error(f));i.src='t/'+f})),...pp.map(p=>fetch('t/p_'+p+'.json').then(r=>{if(!r.ok)throw new Error(p);return r.json()}).then(d=>{PPL[p]=d;tick(3)}))])}
function itex(k,srgb=true,wrap=true){const t=new T.Texture(IMG[k]);t.wrapS=t.wrapT=wrap?T.RepeatWrapping:T.ClampToEdgeWrapping;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;t.needsUpdate=true;return t}
// حبيبات الحجر الدقيقة وتفاوت اللون الواسع: تُضاف فوق كل خامة حسب موضعها في العالم
const DU={};function detail(m,amp=1,macro=1){m.onBeforeCompile=sh=>{sh.uniforms.gr=DU.gr||(DU.gr={value:itex('grain',false)});sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;').replace('#include <fog_vertex>',`#include <fog_vertex>
vec4 wq=vec4(transformed,1.);vec3 wn=objectNormal;
#ifdef USE_INSTANCING
wq=instanceMatrix*wq;wn=mat3(instanceMatrix)*wn;
#endif
vWP=(modelMatrix*wq).xyz;vWN=mat3(modelMatrix)*wn;`);
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
uniform sampler2D gr;varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF;`).replace('#include <map_fragment>',`#include <map_fragment>
{vec3 an=abs(vWN);vec2 q=an.y>.6?vWP.xz*vec2(1.,-1.):an.x>an.z?vec2(vWP.z*-sign(vWN.x),vWP.y):vec2(vWP.x*sign(vWN.z),vWP.y);dF=1.-smoothstep(5.,24.,length(vWP-cameraPosition));
dG=texture2D(gr,q*1.15).xyz-.502;vec3 d2=texture2D(gr,q*4.1+.37).xyz-.502;dG=dG*.75+d2*.6*(1.-smoothstep(2.,9.,length(vWP-cameraPosition)));
float M=texture2D(gr,(vWP.xz+vWP.y*.7)*.021,3.).x*.5+texture2D(gr,(vWP.xz-vWP.y*.4)*.0063+.3,4.).x*.5;diffuseColor.rgb*=(1.+dG.x*1.5*dF*${amp.toFixed(2)})*(1.+(M-.5)*${(macro*1.5).toFixed(2)});}`)
 .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{vec3 wN=normalize(vWN);vec3 B=abs(wN.y)>.6?vec3(0.,0.,-1.):vec3(0.,1.,0.);vec3 Tn=normalize(cross(B,wN));normal=normalize(normal+(viewMatrix*vec4((Tn*dG.y+B*dG.z)*1.1*dF*${amp.toFixed(2)},0.)).xyz);}`)};m.customProgramCacheKey=()=>'dt'+amp+macro;return m}
function pbr(k,{dt=1,...o}={}){const m=detail(new T.MeshStandardMaterial(Object.assign({map:itex(k),normalMap:itex(k+'_n',false),roughness:.88,metalness:0,vertexColors:true,envMapIntensity:.5,shadowSide:T.DoubleSide},o)),dt);if(IMG[k+'_e']){m.emissiveMap=itex(k+'_e');m.emissive=new T.Color(0,0,0);night.push(m)}return m}
function signed(k,off){const i=IMG[k],[c,g]=cv(i.width,i.height);g.drawImage(i,0,0);g.textAlign='center';g.textBaseline='middle';const px=i.width/32;g.font=`${px*.42|0}px Lalezar, Tahoma`;for(let b=0;b<8;b++){const x=(b+.5)*4*px,y=(4.2-3.35)/4.2*i.height,d=g.getImageData(x-px,y,1,1).data,l=d[0]+d[1]+d[2]>420;g.save();g.translate(x,y);g.scale(i.height/i.width*32/4.2<1?1:1,1);g.fillStyle=l?'#5a2018':'#f3e6c8';g.fillText(SIGN[(b+off)%16],0,0,px*2.9);g.restore()}const t=tex(c);return t}
function paving(k){return itex(k)}
""")
r("function noise(g,w,h,n,a","function noise(g,w,h,n,a")
# ---------- المصيّر والإضاءة ----------
r("scene.fog=new T.Fog(0xdfe3dc,60,330);","scene.fog=new T.Fog(0xdfe3dc,60,330);let envD,envN;")
cut("const skyM=new T.ShaderMaterial","const sky=new T.Mesh","""const skyM=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color()},b:{value:new T.Color()},n:{value:0},lin:{value:0},sd:{value:new T.Vector3(.46,.72,.5).normalize()}},vertexShader:'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v;uniform vec3 a,b,sd;uniform float n,lin;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,m=.5;for(int i=0;i<5;i++){s+=m*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p;m*=.5;}return s;}
void main(){vec3 d=normalize(v);float t=pow(clamp(d.y,0.,1.),.5);vec3 c=mix(b,a,t);float s=max(dot(d,sd),0.);
c+=(1.-n)*(vec3(1.,.9,.72)*pow(s,900.)*6.+vec3(1.,.86,.62)*pow(s,14.)*.22);
if(d.y>.02){vec2 q=d.xz/(d.y+.16)*1.15;float k=smoothstep(.50,.86,fb(q*vec2(1.,1.7)+3.))*smoothstep(.02,.22,d.y);float sh=fb(q*vec2(1.,1.7)+3.25);c=mix(c,mix(vec3(1.),vec3(.80,.84,.90),sh)*mix(1.,.10,n),k*mix(.62,.35,n));}
if(n>.5&&d.y>.03){vec2 q=floor(vec2(atan(d.z,d.x)*260.,d.y*300.));c+=vec3(step(.9984,h(q+7.)))*.7*t;c+=vec3(1.,.97,.85)*smoothstep(.9992,.9995,dot(d,sd));}
if(d.y<0.)c=mix(c,vec3(.42,.36,.29)*mix(1.,.08,n),smoothstep(0.,-.12,d.y));
gl_FragColor=linearToOutputTexel(vec4(lin>.5?c:min(c,1.),1.));}`});
""")
r("sun.shadow.normalBias=.12;","sun.shadow.normalBias=.05;")
r("renderer.toneMapping=T.ACESFilmicToneMapping;","""renderer.toneMapping=T.CustomToneMapping;T.ShaderChunk.tonemapping_pars_fragment=T.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',`vec3 CustomToneMapping( vec3 x ){x*=toneMappingExposure;float l=dot(x,vec3(.2126,.7152,.0722));x=mix(vec3(l),x,.93);x=max(x,0.);
  vec3 c=(x*(.46*x+.105))/(x*(.415*x+.30)+.125);return clamp(pow(c,vec3(.94))*vec3(1.012,1.,.985),0.,1.);}`);""")
r('p.push(v[i],0,-v[i+1])','p.push(v[i],off*.005,-v[i+1])')
# ---------- المباني ----------
cut("const mats={},night=[];","function flush(){","""const mats={},night=[];
const WALL={0:'w0',1:'w1',2:'w0',3:'w3',4:'w4',5:'w5',9:'queen',10:'pink',11:'brick',12:'postw',13:'slat'};
function init(){
  for(const k of['w0','w1','w3','w4','w5','slat','postw'])mats[k]=pbr(k);mats.queen=pbr('queen',{dt:.25,roughness:.5,envMapIntensity:1});mats.pink=pbr('pink',{dt:.25,roughness:.34,envMapIntensity:1.15});mats.brick=pbr('brick',{dt:.25,roughness:.45,envMapIntensity:.8});
  mats.g0=pbr('g0');mats.g1=pbr('g1');mats.g2=pbr('g2');mats.g1.map=signed('g1',0);mats.g2.map=signed('g2',8);
  {const [c,g]=cv(512,512);g.fillStyle='#e4dccb';g.fillRect(0,0,512,512);noise(g,512,512,900,.16);stains(g,512,512,40);mats.pl=detail(new T.MeshStandardMaterial({map:tex(c),vertexColors:true,roughness:.92,envMapIntensity:.5}))}
  {const [c,g]=cv(1,1);const m=itex('w1'),n=itex('w1_n',false);mats.st=detail(new T.MeshStandardMaterial({map:cropTex('g0'),vertexColors:true,roughness:.9,envMapIntensity:.5}))}
  {const [c,g]=cv(8,64),q=g.createLinearGradient(0,0,0,64);q.addColorStop(0,'rgba(30,20,12,0)');q.addColorStop(1,'rgba(30,20,12,.62)');g.fillStyle=q;g.fillRect(0,0,8,64);const t=tex(c);t.wrapT=T.ClampToEdgeWrapping;mats.ao=new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-60})}
  buildGround();buildHouses();buildGates();buildMinarets();buildProps();buildPeople();buildLabels();flush();
}
// قصّ جزء من خامة وتكراره (حجر الواجهات بلا نوافذ)
function cropTex(k,x,w,y,h){const i=IMG[k],[c,g]=cv(512,512);g.drawImage(i,4096*.1125,60,150,300,0,0,256,512);g.save();g.translate(512,0);g.scale(-1,1);g.drawImage(i,4096*.1125,60,150,300,0,0,256,512);g.restore();return tex(c)}
""")
r("const m=new T.Mesh(g,mats[b.m]);m.castShadow=m.receiveShadow=true;scene.add(m)}bins.clear()","const m=new T.Mesh(g,mats[b.m]);m.castShadow=b.m!=='ao';m.receiveShadow=true;if(b.m==='ao')m.renderOrder=9;scene.add(m)}bins.clear()")
r("new T.MeshLambertMaterial({map:mat,polygonOffset:true,polygonOffsetFactor:-off,polygonOffsetUnits:-off*4})","detail(new T.MeshStandardMaterial(Object.assign({roughness:.86,envMapIntensity:.45,polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-off*6},mat)),.7,1.5)")
cut("  const g=new T.PlaneGeometry(1500,1500)","  const dash=[]","""  const big=WORLD.r.filter(r=>['primary','secondary','tertiary'].includes(r[0])),small=WORLD.r.filter(r=>!big.includes(r)),res=small.filter(r=>r[0]==='r'),ped=small.filter(r=>r[0]!=='r');
  const slab={map:paving('slab'),normalMap:itex('slab_n',false)},stone={map:paving('sett'),normalMap:itex('sett_n',false),normalScale:new T.Vector2(1.2,1.2),roughness:.78,color:0xffffff,envMapIntensity:.4},tar={map:itex('tar'),normalMap:itex('tar_n',false),roughness:.95,color:0xfff0de,envMapIntensity:.32};
  const g=new T.PlaneGeometry(1700,1500);g.rotateX(-PI/2);const uv=g.attributes.uv,ps=g.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,ps.getX(i)/2.8,-ps.getZ(i)/2.8);const m=new T.Mesh(g,detail(new T.MeshStandardMaterial(Object.assign({roughness:.9,envMapIntensity:.45},slab,{color:0xe8dfd0})),.7,1.5));m.receiveShadow=true;scene.add(m);
  ribbon(big,3.4,slab,1,2.8);ribbon(res,1.4,slab,2,2.8);ribbon(ped,.8,stone,3,2.5);ribbon(res,0,stone,4,2.5);
  ribbon([['','',30,[-6,-150,-5.9,-150]],['','',52,[-137,412,-136.9,412]],['','',42,[530,-15,530.1,-15]],['','',34,[-26,-491,-25.9,-491]],['','',44,[-430,-113,-429.9,-113]],['','',14,[-500,-118,-440,-114]]],0,stone,5,2.5);
  ribbon(big,0,tar,6,3.2);
""")
r("ribbon(dash,0,tex(c),7,1);","ribbon(dash,0,{map:tex(c)},7,1);")
cut("const ros=[]","function boxTo(","""const ros=[],TINT=[[1,1,1],[.98,.95,.9],[1,.97,.92],[.94,.92,.89],[1,.99,.96],[.97,.92,.85]];
function wall(m,cx,cy,ax,ay,bx,by,z0,z1,nx,ny,u0,u1,v0,v1,c,dark){const b=bin(m,cx,cy),n=b.c.length;quad(b,ax,ay,bx,by,z0,z1,nx,ny,u0,u1,v0,v1,c);if(dark)for(const k of[0,1,3])for(let q=0;q<3;q++)b.c[n+k*3+q]*=dark}
function buildHouses(){
  for(const [p,fl,st,ex,nm] of WORLD.b){addSolid(p);const n=p.length/2,t=pick(TINT),k=R(.86,1.04),col=new T.Color(t[0]*k,t[1]*k,t[2]*k),mosque=nm&&nm.includes('مسجد'),sp=st>=9;
    const old=st<4,W0=WALL[st],h=GH+(fl-1)*FH,par=old?R(.7,1.5):.9;let cx=0,cy=0;for(let i=0;i<n;i++){cx+=p[i*2]/n;cy+=p[i*2+1]/n}
    if(sp)col.setRGB(1,1,1);const uo=(rnd()*4|0)/4,vo=(rnd()*2|0)/2,go=(rnd()*8|0)/8,cap=st===3||st===1?'st':'pl';
    for(let i=0;i<n;i++){const ax=p[i*2],ay=p[i*2+1],j=(i+1)%n,bx=p[j*2],by=p[j*2+1],L=Math.hypot(bx-ax,by-ay);if(L<.05)continue;const nx=(by-ay)/L,ny=-(bx-ax)/L,e=+ex[i],bays=Math.max(1,Math.round(L/BAY)),plain=e===0||L<2.2||(st===9&&L>15.6);
      if(plain)wall(cap,cx,cy,ax,ay,bx,by,0,h+par,nx,ny,0,L/3,0,(h+par)/3,old||sp?col:new T.Color(.74,.66,.52),.8);
      else{const gk=st===11||st===12?W0:mosque?'g0':!old?'g2':e===2?'g1':'g0';
        if(gk===W0)wall(W0,cx,cy,ax,ay,bx,by,0,GH,nx,ny,uo,uo+L/16,0,GH/7.2,col,.8);else wall(gk,cx,cy,ax,ay,bx,by,0,GH,nx,ny,go,go+bays/8,0,1,col,.86);
        const o=st===13?2.4:0,X=nx*o,Y=ny*o;
        if(fl>1){wall(W0,cx,cy,ax+X,ay+Y,bx+X,by+Y,GH,h,nx,ny,uo,uo+(sp?L/16:bays/4),vo,vo+(fl-1)/2,st===13?new T.Color(1,.9,.72):col);if(o){const b=bin('pl',cx,cy),c=new T.Color(.62,.58,.5);for(const [x,y] of[[ax,ay],[bx,by],[bx+X,by+Y],[ax,ay],[bx+X,by+Y],[ax+X,ay+Y]]){b.p.push(x,GH,-y);b.n.push(0,-1,0);b.u.push(x/3,y/3);b.c.push(c.r,c.g,c.b)}}}
        wall(cap,cx,cy,ax+X,ay+Y,bx+X,by+Y,h,h+par,nx,ny,0,L/3,0,par/3,col);
        if(old&&fl>1&&!mosque){for(let b=0;b<bays;b++){if(nm?bays>3&&b%2:rnd()<.45)continue;const f=(b+.5)/bays,to=nm||rnd()<.6?fl-1:1+(rnd()*(fl-1)|0),tone=!nm&&rnd()<.16?1:0;for(let q=1;q<=to;q++)ros.push([ax+(bx-ax)*f,GH+(q-1)*FH-.06,ay+(by-ay)*f,Math.atan2(nx,-ny),Math.min(1.15,L/bays/3.4),q===to,tone,nm])}}}
      if(e){const b=bin('ao',cx,cy),w=1.15,q=[[ax,ay,0],[ax+nx*w,ay+ny*w,1],[bx+nx*w,by+ny*w,1],[ax,ay,0],[bx+nx*w,by+ny*w,1],[bx,by,0]];for(const [x,y,v] of q){b.p.push(x,.05,-y);b.n.push(0,1,0);b.u.push(.5,v);b.c.push(1,1,1)}}}
    const sh=[];for(let i=0;i<n;i++)sh.push(new T.Vector2(p[i*2],p[i*2+1]));const b=bin('pl',cx,cy),dk=new T.Color(.72,.68,.6);for(const f of T.ShapeUtils.triangulateShape(sh,[]))for(const v of f){b.p.push(sh[v].x,h,-sh[v].y);b.n.push(0,1,0);b.u.push(sh[v].x/4,sh[v].y/4);b.c.push(dk.r,dk.g,dk.b)}
    if(old&&n<9&&rnd()<.4&&!mosque){const s=R(1.8,3);boxTo(cap,cx,cy,h,s*2,s*2,2.7,Math.atan2(p[3]-p[1],p[2]-p[0]),col)}
    if(!old&&!sp&&rnd()<.7){const w=new T.Color(.9,.9,.88);boxTo('pl',cx+R(-3,3),cy+R(-3,3),h,R(2,4),R(2,3.5),R(1.6,2.8),rnd(),w)}
    if(st===9){boxTo('pl',cx,cy,h,14,12,5,.2,new T.Color(.95,.93,.9))}
  }
  // جسر المحمل فوق شارع الملك عبدالعزيز
  boxTo('pink',-399,-187,8.6,24,7,5,.03,new T.Color(1,1,1));{const c=new T.Color(.8,.72,.66),b=bin('pl',-399,-187);for(const [x,y] of[[-411,-190.5],[-387,-183.5],[-387,-190.5],[-411,-190.5],[-411,-183.5],[-387,-183.5]]){b.p.push(x,8.6,-y);b.n.push(0,-1,0);b.u.push(x/3,y/3);b.c.push(c.r,c.g,c.b)}}
  // مدخل مؤسسة النقد الزجاجي
  {const l=WORLD.lm.find(l=>l.n==='مؤسسة النقد'),a=-11.3*PI/180;boxTo('queen',l.x+Math.sin(-a)*18.2,l.y+Math.cos(a)*18.2,0,11,1.4,19.5,a,new T.Color(.62,.66,.72))}
  buildRos();
  const C=WORLD.cem;addSolid(C);const w=new T.Color(.96,.93,.86);for(let i=0;i<C.length;i+=2){const j=(i+2)%C.length,L=Math.hypot(C[j]-C[i],C[j+1]-C[i+1]);quad(bin('pl',C[i],C[i+1]),C[i],C[i+1],C[j],C[j+1],0,3,(C[j+1]-C[i+1])/L,-(C[j]-C[i])/L,0,L/3,0,1,w);quad(bin('pl',C[i],C[i+1]),C[j],C[j+1],C[i],C[i+1],0,3,-(C[j+1]-C[i+1])/L,(C[j]-C[i])/L,0,L/3,0,1,w)}
}
""")
cut("function buildRos(){","/* أبواب المدينة */","""function buildRos(){
  // جسم الروشان من خامة مرسومة بالتفاصيل (الواجهة 0..2.6م والجانب 2.8..3.6م) مع كرانيش بارزة فعليًا
  const uvb=(w,h,d,x,y,z,z0,z1)=>{const g=new T.BoxGeometry(w,h,d).toNonIndexed(),p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i),v=(z0+(Y/h+.5)*(z1-z0))/3.6;if(Math.abs(n.getX(i))>.5)u.setXY(i,(2.8+(Z/d+.5)*.8)/3.6,v);else if(Math.abs(n.getY(i))>.5)u.setXY(i,(X/w+.5)*.7,(z0+.02)/3.6);else u.setXY(i,(X/w+.5)*2.6/3.6,v)}g.translate(x,y,z);return g};
  const parts=[[uvb(2.6,3.02,.8,0,1.69,.4,.2,3.0),'#ffffff'],[uvb(2.78,.2,.98,0,.16,.43,0,.2),'#ffffff'],[uvb(2.3,.2,.7,0,-.04,.3,0,.18),'#e8e2da'],[uvb(1.6,.2,.44,0,-.23,.2,0,.18),'#d8d0c6'],[uvb(2.86,.12,1.06,0,3.24,.46,3.0,3.12),'#ffffff'],[uvb(3.0,.1,1.2,0,3.35,.5,3.14,3.28),'#ffffff']];
  const crown=[[uvb(2.72,.44,.1,0,3.6,.94,3.2,3.6),'#ffffff'],[uvb(.1,.44,.9,-1.36,3.6,.5,3.2,3.6),'#ffffff'],[uvb(.1,.44,.9,1.36,3.6,.5,3.2,3.6),'#ffffff']];
  const mat=pbr('ros',{roughness:.66,envMapIntensity:.6});mats.ros=mat;
  const set=(o,it,c)=>{o.rotation.y=it[3];o.scale.set(it[4],1,1);if(it[6])c.setRGB(.42,.86,.80);else{const k=it[7]?1:R(.72,1.22);c.setRGB(k,k*R(.95,1),k*R(.88,1))}return true};
  instanced(merge(parts),mat,ros.filter(r=>!r[5]),set,130);instanced(merge(parts.concat(crown)),mat,ros.filter(r=>r[5]),set,130);
}

""")
s=s.replace("g=g.index?g.toNonIndexed():g;const k","g=g.index?g.toNonIndexed():g;const k")
r("mk(l,best[0],best[1],H,c,o)}","mk(l,best[0],best[1],H,c,o)}")
r("['مسجد المعمار',19,'#ffffff',false]]","['مسجد المعمار',19,'#ffffff',false],['مسجد عكاش',18,'#ffffff',false],['مسجد المغربي',16,'#fff4de',true]]")
s=s.replace("MeshLambertMaterial(","MeshStandardMaterial(")
# ---------- أشجار ----------
cut("    const m=new T.Mesh(merge(P),V);m.position.set(x,0,-y);m.scale.setScalar(s)","  // المدفعان","""    NE.push([x,0,y,rnd()*6,s]);rectSolid(x,y,.9*s,.9*s,.4)};
  const NE=[];neem(8,-145.5,1.05);for(const [x,y] of[[-150,424],[-118,430],[-160,398],[-15,-480],[515,8],[548,-30],[-446,-100],[-446,-126],[-414,-124]])if(!blocked(x,y))neem(x,y,R(.8,1));
  along(['primary'],15,2.3,(x,y)=>{if(x<-330&&!blocked(x+1.5,y)&&!blocked(x-1.5,y))neem(x,y,R(.85,1.15))});
  {const tr=[[cyl(.17,.34,3.6,0,1.8,0,9),'#8d765a']];for(const a of[.4,1.9,3.4,5]){const g=cyl(.06,.13,2.6,0,1.3,0,6);g.rotateZ(.62);g.rotateY(a);g.translate(0,3.2,0);tr.push([g,'#8d765a'])}const bark=new T.MeshStandardMaterial({vertexColors:true,roughness:.95});instanced(merge(tr),bark,NE,(o,it)=>{o.rotation.y=it[3];o.scale.setScalar(it[4]);return 0},220);
   const L=[];for(let i=0;i<64;i++){const g=new T.PlaneGeometry(2.3,2.3),a=rnd()*6.3,ph=Math.acos(R(-.35,1)),rr=R(1.5,2.5),dx=Math.sin(ph)*Math.cos(a),dy=Math.cos(ph),dz=Math.sin(ph)*Math.sin(a);g.rotateZ(rnd()*6);g.rotateX(R(-1.2,1.2));g.rotateY(rnd()*6);g.translate(dx*rr*1.12,5.1+dy*rr*.86,dz*rr*1.12);const p=g.attributes.position,n=g.attributes.normal;for(let k=0;k<p.count;k++){const v=new T.Vector3(p.getX(k),(p.getY(k)-4.7)*1.1,p.getZ(k)).normalize();n.setXYZ(k,v.x,v.y,v.z)}const s=.62+.5*(dy*.5+.5);L.push([g,new T.Color(s,s*R(.96,1.06),s*.9)])}
   const lf=new T.MeshStandardMaterial({map:itex('leaf',true,false),alphaTest:.42,side:T.DoubleSide,vertexColors:true,roughness:.8,envMapIntensity:.5});lf.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;','float faceDirection = 1.0;')};instanced(merge(L),lf,NE,(o,it)=>{o.rotation.y=it[3];o.scale.setScalar(it[4]);return 0},220)}
""")
r("const k=new T.Color(col).convertSRGBToLinear();p.push","const k=col.isColor?col:new T.Color(col).convertSRGBToLinear();p.push")
cut("  {const P=[[cyl(.17,.26,7,0,3.5,0),'#8a6b48']]","  // شجرة النيم","""  {const P=[[cyl(.17,.26,7,0,3.5,0),'#8a6b48']];for(let k=0;k<8;k++)P.push([cyl(.27,.2,.16,0,.5+k*.85,0),'#7a5f42']);const F=[];for(let k=0;k<20;k++){const g=new T.PlaneGeometry(1,3.3,1,6),q=g.attributes.position,up=k%2?.2:1.0;for(let i=0;i<q.count;i++){const t=(q.getY(i)+1.65)/3.3;q.setXYZ(i,q.getX(i),7+t*(1.2+up)-t*t*(2.7-up*.8),.08+t*(3.0-up*.5))}g.computeVertexNormals();g.rotateY(k*PI*2/20+(k%3)*.12);F.push([g,k%2?'#e8f0d8':'#ffffff'])}const st=(o,it)=>{const a=it[3]||(it[3]=1+rnd()*5);o.rotation.y=a;const s=.85+(a*7%1)*.4;o.scale.set(s,s,s);return 0};instanced(merge(P),V,pal,st,220);instanced(merge(F),new T.MeshStandardMaterial({map:itex('palm',true,false),alphaTest:.4,vertexColors:true,side:T.DoubleSide,roughness:.75}),pal,st,220)}
""")
r("along(['primary','tertiary'],24,2.2,(x,y)=>pal.push([x,0,y]))","along(['primary','tertiary'],24,2.2,(x,y)=>{if(x>-330)pal.push([x,0,y])})")
r("Math.abs(X)<620)","X>-625&&X<600)")
# حوض برحة قزاز
r("  // حبال الإضاءة فوق الأسواق","""  {const pr=[[5.2,0],[5.5,.35],[5.35,.85],[4.9,1.0],[4.5,.8],[4.3,.4],[0,.32]].map(a=>new T.Vector2(a[0],a[1])),g=new T.LatheGeometry(pr,48),q=g.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i),z=q.getZ(i),a=Math.atan2(z,x),r=Math.hypot(x,z);if(r>4&&q.getY(i)>.2)q.setY(i,q.getY(i)*(1+.35*Math.sin(a*3)))}g.computeVertexNormals();const m=new T.Mesh(merge([[g,'#e6cf9f']]),mats.pl);m.position.set(-438,0,113);m.castShadow=m.receiveShadow=true;scene.add(m);const p=[];for(let i=0;i<14;i++)p.push(-438+Math.cos(i*PI/7)*5.5,-113+Math.sin(i*PI/7)*5.5);addSolid(p)}
  // حبال الإضاءة فوق الأسواق""")
r("[{x:0}]","[{x:0}]") if 0 else None
# ---------- الناس ----------
cut("/* الناس والحمام */","/* لوحات الأسماء */",r"""/* الناس: أجسام MakeHuman بحركة مشي مخبوزة في خامة */
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
function person(k,cap,sep=false){const d=PPL[k],CI=d.ci,nw=CI[0][0],ni=CI[1][0],nr=CI[2]?CI[2][0]:0,q=new Uint16Array(b64(d.pos)),uv=new Uint16Array(b64(d.uv)),ix0=new Uint16Array(b64(d.idx)),cut=sep?ix0.length-(()=>{let n=0;for(let i=ix0.length-3;i>=0&&ix0[i]>=d.v;i-=3)n+=3;return n})():ix0.length,ix=ix0.subarray(0,cut),vs=d.v,rr=d.rv||0,rv=sep?0:rr,v=vs+rv,F=d.f,W=1024,H=Math.ceil(v*F/W),pt=new Float32Array(W*H*4),nt=new Uint8Array(W*H*4),P=new Float32Array(v*3),N=new Float32Array(v*3),A=new Float32Array(v),K=new Float32Array(v),C=new Float32Array(v);
  // وصل الدرزات عند حساب النواظم
  const RQ=rv?new Uint16Array(b64(d.rpos)):0,RN=rv?new Int8Array(b64(d.rn)):0;const key=new Map(),rep=new Int32Array(v);for(let i=vs;i<v;i++)rep[i]=i;for(let i=0;i<vs;i++){const s=(q[i*3]>>3)+'_'+(q[i*3+1]>>3)+'_'+(q[i*3+2]>>3);rep[i]=key.has(s)?key.get(s):(key.set(s,i),i)}
  for(let f=0;f<F;f++){N.fill(0);for(let i=0;i<vs;i++)for(let c=0;c<3;c++)P[i*3+c]=d.lo[c]+q[(f*vs+i)*3+c]/65535*(d.hi[c]-d.lo[c]);
    // أجزاء صلبة تتبع الرأس: اللحية والنظارة والعقال
    for(let i=0;i<rv;i++){const m=f*12,x=[0,1,2].map(c=>d.rlo[c]+RQ[i*3+c]/65535*(d.rhi[c]-d.rlo[c]));for(let c=0;c<3;c++)P[(vs+i)*3+c]=d.rt[m+c*4]*x[0]+d.rt[m+c*4+1]*x[1]+d.rt[m+c*4+2]*x[2]+d.rt[m+c*4+3]}
    for(let t=0;t<ix.length;t+=3){const a=ix[t]*3,b=ix[t+1]*3,c=ix[t+2]*3,x1=P[b]-P[a],y1=P[b+1]-P[a+1],z1=P[b+2]-P[a+2],x2=P[c]-P[a],y2=P[c+1]-P[a+1],z2=P[c+2]-P[a+2],nx=y1*z2-z1*y2,ny=z1*x2-x1*z2,nz=x1*y2-y1*x2;for(const i of[ix[t],ix[t+1],ix[t+2]]){const r=rep[i]*3;N[r]+=nx;N[r+1]+=ny;N[r+2]+=nz}}
    for(let i=0;i<rv;i++){const m=f*12,o=(vs+i)*3;for(let c=0;c<3;c++)N[o+c]=(d.rt[m+c*4]*RN[i*3]+d.rt[m+c*4+1]*RN[i*3+1]+d.rt[m+c*4+2]*RN[i*3+2])/127}
    for(let i=0;i<v;i++){const o=(f*v+i)*4,r=rep[i]*3,l=Math.hypot(N[r],N[r+1],N[r+2])||1;pt[o]=P[i*3];pt[o+1]=P[i*3+1];pt[o+2]=P[i*3+2];nt[o]=N[r]/l*127+128;nt[o+1]=N[r+1]/l*127+128;nt[o+2]=N[r+2]/l*127+128;N[r]/=1;C[i]=l}
    // تجويف الثنيات: متوسط ميل الجيران فوق سطح الرأس
    A.fill(0);K.fill(0);for(let t=0;t<ix.length;t+=3)for(let e=0;e<3;e++){const a=rep[ix[t+e]],b=rep[ix[t+(e+1)%3]],dx=P[b*3]-P[a*3],dy=P[b*3+1]-P[a*3+1],dz=P[b*3+2]-P[a*3+2],L=Math.hypot(dx,dy,dz)||1;A[a]+=(dx*N[a*3]+dy*N[a*3+1]+dz*N[a*3+2])/L/(C[a]||1);K[a]++;A[b]-=(dx*N[b*3]+dy*N[b*3+1]+dz*N[b*3+2])/L/(C[b]||1);K[b]++}
    for(let i=0;i<v;i++){const r=rep[i];nt[(f*v+i)*4+3]=i>=vs?215:clamp(200-A[r]/(K[r]||1)*430,60,255)}}
  const tp=new T.DataTexture(pt,W,H,T.RGBAFormat,T.FloatType),tn=new T.DataTexture(nt,W,H,T.RGBAFormat);tp.needsUpdate=tn.needsUpdate=true;
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(v*3),3));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(v*3),3));g.setAttribute('uv',new T.BufferAttribute(uv,2,true));g.setIndex(new T.BufferAttribute(ix,1));const an=new T.InstancedBufferAttribute(new Float32Array(cap*4),4);an.setUsage(T.DynamicDrawUsage);g.setAttribute('anim',an);
  const map=itex('p_'+k,true,false);map.flipY=false;const patch=sh=>{sh.uniforms.tp={value:tp};sh.uniforms.tn={value:tn};sh.vertexShader=sh.vertexShader.replace('#include <common>',`#include <common>
varying float vAO;varying vec3 vPP;uniform highp sampler2D tp;uniform highp sampler2D tn;attribute vec4 anim;
ivec2 ad(int f){int i=f*${v}+gl_VertexID;return ivec2(i%1024,i/1024);}
int fr(float o,float n,float p,float d){return int(o)+int(mod(floor(p*n+d),n));}
vec3 sP(float o,float n,float p){return mix(texelFetch(tp,ad(fr(o,n,p,0.)),0).xyz,texelFetch(tp,ad(fr(o,n,p,1.)),0).xyz,fract(p*n));}
vec4 sN(float o,float n,float p){return mix(texelFetch(tn,ad(fr(o,n,p,0.)),0),texelFetch(tn,ad(fr(o,n,p,1.)),0),fract(p*n));}
#define WW 0.,${nw}.,anim.x
#define WI ${nw}.,${ni}.,anim.w
#define WR ${nw+ni}.,${nr}.,anim.x`)
    .replace('#include <beginnormal_vertex>',`vec4 nq=mix(sN(WI),sN(WW),anim.y);${nr?'if(anim.z>0.)nq=mix(nq,sN(WR),anim.z);':''}vec3 objectNormal=nq.xyz*2.-1.;`)
    .replace('#include <begin_vertex>',`#ifndef DP
vAO=nq.a;
#endif
vec3 transformed=mix(sP(WI),sP(WW),anim.y);${nr?'if(anim.z>0.)transformed=mix(transformed,sP(WR),anim.z);':''}`)};
  const mat=new T.MeshStandardMaterial({map,roughness:.82,envMapIntensity:.6,side:T.DoubleSide});mat.onBeforeCompile=sh=>{patch(sh);sh.uniforms.wv={value:DU.wv||(DU.wv=itex('weave',false))};sh.vertexShader=sh.vertexShader.replace('#include <fog_vertex>','#include <fog_vertex>\nvPP=-mvPosition.xyz;');sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying float vAO;varying vec3 vPP;uniform sampler2D wv;').replace('#include <map_fragment>',`#include <map_fragment>
{float n=(1.-smoothstep(3.,8.,length(vPP)))*step(.484,vUv.x);vec3 w=texture2D(wv,vUv*WVS).xyz-.502;diffuseColor.rgb*=(1.+w.x*1.1*n)*mix(.42,1.12,vAO);}`.replace('WVS',k==='hero'?'34.':'20.'))};mat.customProgramCacheKey=()=>'p'+k;
  const m=new T.InstancedMesh(g,mat,cap);const dm=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});dm.defines=Object.assign(dm.defines||{},{DP:1});dm.onBeforeCompile=patch;dm.customProgramCacheKey=()=>'d'+k;m.customDepthMaterial=dm;m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.count=0;scene.add(m);let rg=null;
  if(sep&&rr){const RQ=new Uint16Array(b64(d.rpos)),RN=new Int8Array(b64(d.rn)),p=new Float32Array(rr*3),nn=new Float32Array(rr*3);for(let i=0;i<rr*3;i++){p[i]=d.rlo[i%3]+RQ[i]/65535*(d.rhi[i%3]-d.rlo[i%3]);nn[i]=RN[i]/127}const G=new T.BufferGeometry();G.setAttribute('position',new T.BufferAttribute(p,3));G.setAttribute('normal',new T.BufferAttribute(nn,3));G.setAttribute('uv',new T.BufferAttribute(uv.slice(vs*2),2,true));G.setIndex(new T.BufferAttribute(ix0.slice(cut).map(i=>i-vs),1));rg=new T.Mesh(G,new T.MeshStandardMaterial({map,roughness:.62,envMapIntensity:.6,side:T.DoubleSide}));rg.matrixAutoUpdate=false;rg.castShadow=rg.receiveShadow=true;rg.frustumCulled=false;scene.add(rg)}
  const hm=(o,n,p,out)=>{const x=p*n,a=(o+Math.floor(x)%n)*12,b=(o+(Math.floor(x)+1)%n)*12,f=x%1;for(let i=0;i<12;i++)out[i]=d.rt[a+i]*(1-f)+d.rt[b+i]*f;return out},A1=[],A2=[],HM=new T.Matrix4();
  // الجزء الصلب (اللحية والنظارة والعقال) يتبع الرأس بنفس مزج الحركات
  const head=(ph,w,r,id,base)=>{if(!rg)return;hm(nw,ni,id,A1);hm(0,nw,ph,A2);for(let i=0;i<12;i++)A1[i]+=(A2[i]-A1[i])*w;if(nr&&r>0){hm(nw+ni,nr,ph,A2);for(let i=0;i<12;i++)A1[i]+=(A2[i]-A1[i])*r}HM.set(...A1,0,0,0,1);rg.matrix.multiplyMatrices(base,HM);rg.matrixWorldNeedsUpdate=true};
  return {m,an,rg,head,stride:d.stride,Ti:CI[1][1],rstride:CI[2]?CI[2][2]:0,h:d.h}}
const folk=[],KINDS=[['red',.2],['white',.17],['old',.09],['bare',.1],['boy',.06],['abaya',.11],['niqab',.11],['taupe',.05],['work',.05],['casual',.06]],CREW={};let hero;
function buildPeople(){hero=person('hero',1,true);for(const [k] of KINDS)CREW[k]=person(k,26);
  const roads=WORLD.r.filter(r=>'prs'.includes(r[0])&&r[3][0]>-560&&r[3][0]<520&&r[3][1]>-480&&r[3][1]<440),souq=roads.filter(r=>r[0]==='p'&&r[1]);souq.push(...souq.filter(r=>r[1]==='سوق العلوي'),WORLD.r.find(r=>r[1]==='شارع قابل'),['p','',5,[-470,-116,-418,-104]]);
  for(let i=0;i<230;i++){let u=rnd(),k='red';for(const [n,w] of KINDS){if(u<w){k=n;break}u-=w}const r=rnd()<.6?pick(souq):pick(roads);folk.push({k,q:r[3],d:0,dir:rnd()<.5?1:-1,o:R(-.36,.36)*r[2],v:k==='old'?R(.6,.8):R(.95,1.35),x:0,y:0,a:0,ph:rnd(),w:1,s:R(.96,1.05),stop:0,t:rnd()*30})}
  for(const f of folk){let L=0;f.sg=[0];for(let i=0;i+3<f.q.length;i+=2)f.sg.push(L+=Math.hypot(f.q[i+2]-f.q[i],f.q[i+3]-f.q[i+1]));f.L=L;f.d=rnd()*L}
  // حمامة: جسم انسيابي وذيل ورقبة ورأس ومنقار وجناحان مطويان
  const lat=(pts,sx,c)=>{const g=new T.LatheGeometry(pts.map(a=>new T.Vector2(a[0],a[1])),12);g.rotateX(PI/2);g.scale(sx,1,1);return [g,c]},pp=(r,x,y,z,c,sx=1,sy=1,sz=1)=>{const b=new T.SphereGeometry(r,9,7);b.scale(sx,sy,sz);b.translate(x,y,z);return [b,c]};
  const g=merge([lat([[0,-.17],[.022,-.165],[.03,-.11],[.045,-.05],[.056,.01],[.052,.06],[.032,.10],[0,.12]],.92,'#8b8f96'),pp(.036,0,.045,.088,'#4e5b5c',1,1.5,1),pp(.024,0,.098,.108,'#6d737b',1,1,1.2),pp(.007,0,.094,.142,'#2c2a28',1,1,2),pp(.05,.034,.014,-.03,'#777c85',.45,.75,2),pp(.05,-.034,.014,-.03,'#777c85',.45,.75,2),pp(.02,.052,.005,-.085,'#3c4046',.4,.8,2),pp(.02,-.052,.005,-.085,'#3c4046',.4,.8,2),[bx(.006,.06,.006,.018,-.06,.01),'#a8483c'],[bx(.006,.06,.006,-.018,-.06,.01),'#a8483c']]);
  birds=new T.InstancedMesh(g,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.8}),34);birds.castShadow=true;birds.frustumCulled=false;scene.add(birds);for(let i=0;i<34;i++){const a=rnd()*6.3,d=R(1,9);bs.push({hx:-9+Math.cos(a)*d,hy:-147+Math.sin(a)*d*.6,x:0,y:0,z:0,f:0,a:rnd()*6})}for(const b of bs){b.x=b.hx;b.y=b.hy}
}
let birds;const bs=[],O=new T.Object3D(),HA={ph:0,w:0,r:0,yaw:0};
function stepPeople(dt,t){
  for(const k in CREW)CREW[k].n=0;const fx=-Math.sin(P.yaw),fy=Math.cos(P.yaw);
  for(const f of folk){const dd=Math.hypot(f.x-P.x,f.y-P.y),near=dd<1.25;f.t-=dt;if(f.t<0){f.stop=!f.stop&&rnd()<.4;f.t=f.stop?R(3,9):R(12,40)}const go=!near&&!f.stop;f.w+=((go?1:0)-f.w)*Math.min(1,dt*5);const adv=f.v*f.w*dt;f.d+=f.dir*adv;if(f.d<0){f.d=0;f.dir=1}if(f.d>f.L){f.d=f.L;f.dir=-1}
    if(dd>95&&f.x)if((f.sk=(f.sk||0)+1)%12)continue;
    let k=1;while(k<f.sg.length-1&&f.sg[k]<f.d)k++;const i=(k-1)*2,l=f.sg[k]-f.sg[k-1]||1,u=(f.d-f.sg[k-1])/l,dx=(f.q[i+2]-f.q[i])/l,dy=(f.q[i+3]-f.q[i+1])/l;let of=f.o*(f.dir>0?1:-1),x=f.q[i]+dx*l*u+dy*of,y=f.q[i+1]+dy*l*u-dx*of;if(blocked(x,y)||blocked(x+dy*.4*Math.sign(of),y-dx*.4*Math.sign(of))){x=f.q[i]+dx*l*u;y=f.q[i+1]+dy*l*u}f.x+=(x-f.x)*(f.x&&dd<95?Math.min(1,dt*3):1);f.y+=(y-f.y)*(f.y&&dd<95?Math.min(1,dt*3):1);
    const ta=near&&playing?Math.atan2(P.x-f.x,-(P.y-f.y)):Math.atan2(dx*f.dir,-dy*f.dir);f.a+=Math.atan2(Math.sin(ta-f.a),Math.cos(ta-f.a))*Math.min(1,dt*4);const c=CREW[f.k];f.ph=(f.ph+adv/(c.stride*f.s))%1;
    if(dd>85||c.n>=26||Math.hypot(f.x-cam.position.x,f.y+cam.position.z)<1.15||(dd>9&&(f.x-P.x)*fx+(f.y-P.y)*fy<-6))continue;O.position.set(f.x,0,-f.y);O.rotation.set(0,f.a,0);O.scale.setScalar(f.s);O.updateMatrix();c.m.setMatrixAt(c.n,O.matrix);c.an.setXYZW(c.n,f.ph,f.w,0,0);c.n++}
  for(const k in CREW){const c=CREW[k];c.m.count=c.n;c.m.instanceMatrix.needsUpdate=true;c.an.needsUpdate=true}
  // شخصية اللاعب
  // طور الخطوة مربوط بالمسافة الفعلية حتى لا تنزلق القدم
  const mv=clamp(V.sp/.9,0,1),rn=clamp((V.sp-2.3)/1.5,0,1);HA.w+=(mv-HA.w)*Math.min(1,dt*7);HA.r+=(rn-HA.r)*Math.min(1,dt*5);const stl=hero.stride*(1+clamp((V.sp-1.45)/1.45,-.25,.09))*(1-HA.r)+hero.rstride*1.09*HA.r;HA.ph=(HA.ph+V.sp*dt/stl)%1;HA.id=((HA.id||0)+dt/hero.Ti)%1;let dy=0;
  if(V.sp>.25){const ta=Math.atan2(V.x,-V.y);dy=Math.atan2(Math.sin(ta-HA.yaw),Math.cos(ta-HA.yaw));HA.yaw+=dy*Math.min(1,dt*(6.5-HA.r*1.5))}
  HA.ln=(HA.ln||0)+(clamp(-dy*.35,-.16,.16)*(.35+HA.r*.65)*mv-(HA.ln||0))*Math.min(1,dt*6);
  O.position.set(P.x,0,-P.y);O.rotation.set(0,HA.yaw,HA.ln,'YXZ');O.scale.setScalar(1);O.updateMatrix();O.rotation.order='XYZ';hero.m.setMatrixAt(0,O.matrix);hero.an.setXYZW(0,HA.ph,HA.w,HA.r,HA.id);hero.head(HA.ph,HA.w,HA.r,HA.id,O.matrix);const vis=third&&camD>.75;hero.m.count=vis?1:0;if(hero.rg)hero.rg.visible=vis;hero.m.instanceMatrix.needsUpdate=hero.an.needsUpdate=true;
  bs.forEach((b,i)=>{if(Math.hypot(b.x-P.x,b.y-P.y)<3.2&&b.f<=0&&V.sp>.5)b.f=1;if(b.f>0){b.f-=dt*.13;const h=Math.sin(Math.min(1,1-b.f)*PI);b.z=h*7;b.a+=dt*1.7;b.x=b.hx+Math.cos(b.a+i)*h*9;b.y=b.hy+Math.sin(b.a+i)*h*9;if(b.f<=0){b.z=0;b.x=b.hx;b.y=b.hy}}O.position.set(b.x,b.z+.09,-b.y);O.rotation.set(b.z?0:Math.max(0,Math.sin(t*3+i*2))*.5,-b.a-i,b.z?Math.sin(t*26+i)*.5:0);O.scale.set(b.z?1.9:1,1,1);O.updateMatrix();birds.setMatrixAt(i,O.matrix)});birds.instanceMatrix.needsUpdate=true;
}

""")
# ---------- نهار/ليل ----------
cut("function light(n){","/* ---------- اللاعب ---------- */","""function envMap(){const pm=new T.PMREMGenerator(renderer),sc=new T.Scene(),m=sky.clone();sc.add(m);skyM.uniforms.lin.value=1;const tmp=renderer.toneMapping;renderer.toneMapping=T.NoToneMapping;const e=pm.fromScene(sc,0,1,1000).texture;renderer.toneMapping=tmp;skyM.uniforms.lin.value=0;pm.dispose();return e}
function light(n){isNight=n;const c=(h)=>new T.Color(h).convertSRGBToLinear();
  skyM.uniforms.a.value.copy(c(n?0x0b1430:0x5f97d0));skyM.uniforms.b.value.copy(c(n?0x2b2f4c:0xdfe6e6));skyM.uniforms.n.value=n?1:0;scene.fog.color.copy(c(n?0x1b2036:0xd5dadb));scene.fog.near=n?25:55;scene.fog.far=n?260:430;
  if(n)envN=envN||envMap();else envD=envD||envMap();scene.environment=n?envN:envD;
  hemi.color.copy(c(n?0x6b7db5:0xf3ece2));hemi.groundColor.copy(c(n?0x6a4d30:0xc9b08c));hemi.intensity=n?.55:.5;sun.color.copy(c(n?0x9db4ee:0xffeccd));sun.intensity=n?.35:3.35;renderer.toneMappingExposure=n?1.25:.94;
  for(const m of night)m.emissive.copy(n?new T.Color(1,1,1).multiplyScalar(m.userData.k||1.5):new T.Color(0,0,0));bulbs.visible=n;bulbs.material.opacity=.95;for(const p of pts)p.visible=n;$('bNight').textContent=n?'نهار':'ليل';$('bNight').setAttribute('aria-pressed',n)}

""")
# ---------- أثاث أدق ----------
cut("  const cars=[];along(","for(const c of cars)rectSolid","""  const cars=[];along(['primary','tertiary','secondary'],17,-1.3,(x,y,a)=>{if(rnd()<.45)cars.push([x,0,y,a])});const wh=[];for(const X of[-1.32,1.36])for(const Z of[-.8,.8]){const g=new T.CylinderGeometry(.33,.33,.2,20);g.rotateX(PI/2);g.translate(X,.33,Z);wh.push([g,'#17171a']);const h=new T.CylinderGeometry(.2,.2,.215,10);h.rotateX(PI/2);h.translate(X,.33,Z);wh.push([h,'#b9bcc0'])}
  // سيدان وجيب: خمس خامات لكل نوع (دهان، زجاج، أسود، معدن، مصابيح)
  const CK=['#ffffff','#0c1014','#16171a','#c9cbce','#f3f3ee','#7d0d0c','#17171a','#a9acb0','#e8e8e2'],grp=[[0],[1],[2,6],[3,7],[4,5,8]],MT=[new T.MeshStandardMaterial({side:T.DoubleSide,vertexColors:true,roughness:.24,metalness:.12,envMapIntensity:1.25}),new T.MeshStandardMaterial({side:T.DoubleSide,vertexColors:true,roughness:.05,metalness:.2,envMapIntensity:1.7}),new T.MeshStandardMaterial({side:T.DoubleSide,vertexColors:true,roughness:.8,envMapIntensity:.4}),new T.MeshStandardMaterial({side:T.DoubleSide,vertexColors:true,roughness:.25,metalness:.75,envMapIntensity:1.2}),new T.MeshStandardMaterial({side:T.DoubleSide,vertexColors:true,roughness:.12,envMapIntensity:1.2})];
  cars.forEach((c,i)=>{c[4]=rnd()<.38?'suv':'sedan';c[5]=pick(['#f2f2ef','#f2f2ef','#e4e3de','#8f9498','#25282c','#5d2320','#b9b2a2','#3d4a58'])});
  for(const k of['sedan','suv']){const D=CARS[k],p=new Int16Array(b64(D.p)),n=new Int8Array(b64(D.n)),cc=new Uint8Array(b64(D.c)),ix=new Uint16Array(b64(D.i)),L=cars.filter(c=>c[4]===k);grp.forEach((G,gi)=>{const I=[];for(let t=0;t<ix.length;t+=3)if(G.includes(cc[ix[t]]))I.push(ix[t],ix[t+1],ix[t+2]);const P=[],N=[],C=[];for(const i of I){const q=new T.Color(CK[cc[i]]).convertSRGBToLinear();P.push(p[i*3]/8000,p[i*3+1]/8000,p[i*3+2]/8000);N.push(n[i*3]/127,n[i*3+1]/127,n[i*3+2]/127);C.push(q.r,q.g,q.b)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));
   instanced(g,MT[gi],L,(o,it,c)=>{o.rotation.y=it[3];if(gi)return false;c.set(it[5]).convertSRGBToLinear();return true},gi>2?90:170,gi<3)})}
""")
cut("  {const P=[[bx(2,.72,.8,0,.36,0),'#7a4e2c']]","  // نخيل على","""  // أكياس خيش وبهارات وصناديق خشب
  {const P=[],mound=(x,z,r,y,c)=>{const g=new T.SphereGeometry(r,16,8,0,PI*2,0,PI/2),q=g.attributes.position;for(let i=0;i<q.count;i++)q.setY(i,Math.pow(q.getY(i)/r,1.35)*r*.95);g.computeVertexNormals();g.translate(x,y,z);P.push([g,c])},sack=(x,z,r,h,c)=>{const g=new T.LatheGeometry([[0,0],[r*.92,0],[r*1.08,h*.25],[r*1.02,h*.7],[r*.96,h*.88],[r*1.1,h*.93],[r*1.1,h],[r*.9,h],[r*.88,h*.9],[0,h*.9]].map(a=>new T.Vector2(a[0],a[1])),18),q=g.attributes.position;for(let i=0;i<q.count;i++){const a=Math.atan2(q.getZ(i),q.getX(i)),k=1+.045*Math.sin(a*7+q.getY(i)*9);q.setX(i,q.getX(i)*k);q.setZ(i,q.getZ(i)*k)}g.computeVertexNormals();g.translate(x,0,z);P.push([g,pick(['#c9ad7c','#bfa06c','#d3bb90'])]);mound(x,z,r*.88,h*.88,c)},C=['#a83a16','#c98d1a','#77742c','#6d2c14','#c2a772','#3f2314','#8e2b1a','#d8b04a'];
   for(let i=0;i<4;i++){sack(-.86+i*.57,.3,.25,.46,C[i]);sack(-.86+i*.57+.04,-.27,.25,.78,C[i+4])}
   for(let k=0;k<3;k++)for(const z of[-.62,-.98])P.push([bx(1.3,.17,.03,-1.9,.12+k*.2,z),k%2?'#8a5c34':'#97673c']);for(const x of[-2.55,-1.25])for(let k=0;k<3;k++)P.push([bx(.03,.17,.36,x,.12+k*.2,-.8),'#7d5230']);for(let i=0;i<9;i++){const g=new T.SphereGeometry(.085,10,7);g.translate(-2.42+(i%5)*.26,.6+(i>4?.07:0),-.8+(i%2?.09:-.09));P.push([g,pick(['#c9641b','#d98a22','#b9321f'])])}
   for(const q of st){rectSolid(q[0],q[2],1.9,1.1,q[3]);const a=q[3];rectSolid(q[0]-1.9*Math.cos(a)-.8*Math.sin(a)*0,q[2]-1.9*Math.sin(a),1.3,1.1,a)}
   instanced(merge(P),detail(new T.MeshStandardMaterial({vertexColors:true,roughness:.95,envMapIntensity:.5}),.45,.3),st,(o,it)=>{o.rotation.y=it[3];return 0},80)}
""")
cut("  {const g=new T.PlaneGeometry(3,1.7);g.rotateX(-PI/2+.42)","  // أكياس خيش","""  {const g=new T.PlaneGeometry(3,1.75,16,6),q=g.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i),t=q.getY(i)/1.75+.5;q.setXYZ(i,x,2.35+t*.62-Math.sin(PI*t)*.1-.05*(1-Math.cos(x*4.2)),.75-t*1.55)}g.computeVertexNormals();const v=new T.PlaneGeometry(3,.24,40,1),w=v.attributes.position;for(let i=0;i<w.count;i++){const x=w.getX(i),b=w.getY(i)<0;w.setXYZ(i,x,b?2.12+.05*Math.abs(Math.sin(x*6.3)):2.35-.05*(1-Math.cos(x*4.2)),.77)}v.computeVertexNormals();const [c,k]=cv(256,64);for(let i=0;i<8;i++){k.fillStyle=i%2?'#ffffff':'#d8c9a8';k.fillRect(i*32,0,32,64)}noise(k,256,64,300,.1);instanced(merge([[g,'#ffffff'],[v,'#e4e4e4'],[cyl(.022,.022,2.35,-1.45,1.17,.74),'#3a2618'],[cyl(.022,.022,2.35,1.45,1.17,.74),'#3a2618']]),new T.MeshStandardMaterial({map:tex(c),vertexColors:true,side:T.DoubleSide,roughness:.95}),aw,(o,it,c)=>{o.rotation.y=it[3];c.set(pick(['#e8d9b8','#a84d33','#2f6f62','#c08f3b','#efe8da','#7d3528'])).convertSRGBToLinear();return true},100)}
""")
r("cyl(.06,.09,3.6,0,1.8,0)","cyl(.04,.055,3.6,0,1.8,0)");r("cyl(.16,.2,.5,0,.25,0)","cyl(.08,.13,.55,0,.27,0,10)");r("bx(.34,.06,.34,0,3.62,0)","cyl(.16,.06,.1,0,3.64,0,6)");r("bx(.4,.08,.4,0,4.14,0)","cyl(.03,.25,.16,0,4.17,0,6)");r("bx(.26,.46,.26,0,3.88,0),lm","cyl(.18,.13,.42,0,3.88,0,6),lm")
r("I.mx=dx/m;I.my=-dy/m;if(d<7)I.mx=I.my=0","I.mx=dx/m;I.my=-dy/m;I.edge=d>84;kn.style.background=I.edge?'#1f7a6b':'';if(d<7)I.mx=I.my=0")
r("sj=null;I.mx=I.my=0;","sj=null;I.mx=I.my=0;I.edge=false;kn.style.background='';")
# ---------- الحركة والكاميرا ----------
r("const LIM={x0:-342,x1:562,y0:-518,y1:458};","const LIM={x0:-618,x1:562,y0:-518,y1:470};let third=true,camD=3,camR=3.1;")
r("const run=I.run||","const run=I.run||I.edge||");r("sp=run?8.2:3.9;","sp=run?4.5:1.7;")
r("const v=(run?7.5:4.4);","const v=(run?4.7:1.95);")
r("bob+=real*1.55;","bob+=real*(PI/(V.sp>2.8?1.3:.78));")
r("P.pitch+=(.06-P.pitch)*dt}","P.pitch+=(.02-P.pitch)*dt}")
r("cam.position.set(P.x,1.68+b,-P.y);cam.rotation.set(P.pitch,P.yaw,0);","""if(third&&playing||!playing){const s=Math.sin(P.yaw),c=Math.cos(P.yaw),cp=Math.cos(P.pitch),sR=playing?.42:.75,px=P.x+c*sR,py=P.y+s*sR,ok=!blocked(px,py)&&!blocked(P.x+c*(sR+.25),P.y+s*(sR+.25)),X=ok?px:P.x,Y=ok?py:P.y,want=playing?camR:2.6;let d=want;for(let q=.3;q<=want+.25;q+=.15){const x=X+s*q*cp,y=Y-c*q*cp;if(blocked(x,y)||blocked(x+c*.2,y+s*.2)||blocked(x-c*.2,y-s*.2)){d=Math.max(.35,q-.35);break}}camD+=(d-camD)*(d<camD?1:Math.min(1,dt*4));cam.position.set(X+s*camD*cp,Math.max(.35,1.62-Math.sin(P.pitch)*camD),-(Y-c*camD*cp));cam.rotation.set(P.pitch,P.yaw,0)}
  else{camD=0;cam.position.set(P.x,1.68+b,-P.y);cam.rotation.set(P.pitch,P.yaw,0)}""")
r("P.pitch=clamp(P.pitch-dy,-1.2,1.35)","P.pitch=clamp(P.pitch-dy,third?-.75:-1.2,third?.95:1.35)")
r("$('bNight').onclick=()=>light(!isNight);","$('bNight').onclick=()=>light(!isNight);$('bView').onclick=()=>{third=!third;$('bView').textContent=third?'من عيني':'من خلفي'};")
r("if(e.code==='KeyM')","if(e.code==='KeyV'){$('bView').click();return}if(e.code==='KeyM')")
r("if(!playing){const a=t*.045;P.yaw=.35+Math.sin(a)*.5}","if(!playing){P.yaw=2.72+Math.sin(t*.16)*.16;HA.yaw=.15}")
r("P.x=-12;P.y=-139;P.yaw=.4;P.pitch=.14;","P.x=-14;P.y=-146;P.yaw=2.7;P.pitch=.10;")
r("function begin(){audio();playing=true;P.pitch=.05;","function begin(){audio();playing=true;P.pitch=-.02;")
r("P.pitch=l.t?.2:.05;","P.pitch=l.t?.12:0;HA.yaw=P.yaw+PI;camD=1;")
r("if(l.t)P.yaw=Math.atan2(-(l.x-P.x),l.y-P.y);","if(l.t)P.yaw=Math.atan2(-(l.x-P.x),l.y-P.y);")
r("const KEY='balad3d-1'","const KEY='balad3d-2'") if "const KEY='balad3d-1'" in s else s
s=s.replace("'balad3d-1'","'balad3d-2'")
# الخريطة أوسع
r("cv(1000*s,1060*s);g.scale(s,s);g.translate(390,520);","cv(1230*s,1060*s);g.scale(s,s);g.translate(640,520);")
r("g.fillRect(-390,-540,1000,1060);","g.fillRect(-640,-540,1230,1060);")
r("mg.drawImage(base,-390,-520,1000,1060);","mg.drawImage(base,-640,-520,1230,1060);")
r("g.drawImage(base,X(-390),Y(520),1000*B.s,1060*B.s);","g.drawImage(base,X(-640),Y(520),1230*B.s,1060*B.s);")
r("B.x=clamp(B.x,-380,600)","B.x=clamp(B.x,-630,600)")
r("function whereAmI(){let b=null;","function whereAmI(){let b=null;if(Math.hypot(P.x+430,P.y+113)<24)return 'برحة قزاز';")
r("if(x<-335||x>560","if(x<-615||x>560")
r("if(P.y<-150)return","if(P.x<-395)return 'البنط';if(P.y<-150)return")
r("l.b!=null?GH+(WORLD.b[l.b][1]-1)*FH+4","l.b!=null?Math.min(34,GH+(WORLD.b[l.b][1]-1)*FH+4)")
r("clamp((150-d)/40,0,1)*clamp((d-9)/8,0,1)","clamp((130-d)/40,0,1)*clamp((d-34)/12,0,1)")
r("s=clamp(d*.085,2.4,9)","s=clamp(d*.075,2.2,8)")
r("m.emissiveIntensity=.22;","m.emissiveIntensity=.10;")
# اسم كبير على المباني الحديثة
r("  const seen={};for(const r of WORLD.r){if(!r[1])continue;","""  for(const [n,z,w] of[['سوق المحمل',5.2,11],['عمارة الملكة',5.2,11],['مبنى البريد',4.0,9],['مؤسسة النقد',4.4,8],['مركز قزاز',6.0,12],['مركز الكورنيش التجاري',5.4,16]]){const l=WORLD.lm.find(l=>l.n===n),p=WORLD.b[l.b][0],st=WORLD.b[l.b][2];let b=null;for(let i=0;i<p.length;i+=2){const j=(i+2)%p.length,ax=p[i],ay=p[i+1],bx=p[j],by=p[j+1],L=Math.hypot(bx-ax,by-ay),x=(ax+bx)/2,y=(ay+by)/2,nx=(by-ay)/L,ny=-(bx-ax)/L,d=(l.s[0]-x)*nx+(l.s[1]-y)*ny;if(L<w*.7||d<1)continue;const q=Math.hypot(l.s[0]-x,l.s[1]-y);if(!b||q<b[0])b=[q,x,y,nx,ny,L]}if(!b)continue;const [,x,y,nx,ny,L]=b,W=Math.min(w,L*.9),[c,g]=cv(1024,160);g.font='130px Lalezar, Tahoma';g.textAlign='center';g.textBaseline='middle';g.lineWidth=16;g.lineJoin='round';g.strokeStyle=[9,11].includes(st)?'#2a2622':'#fff6e2';g.fillStyle=[9,11].includes(st)?'#fff3d6':'#7a1f14';const nn=n==='مبنى البريد'?'البريد السعودي':n==='مؤسسة النقد'?'مؤسسة النقد العربي السعودي':n;g.strokeText(nn,512,90,1000);g.fillText(n==='مبنى البريد'?'البريد السعودي':n==='مؤسسة النقد'?'مؤسسة النقد العربي السعودي':n,512,90,1000);const tx=tex(c);tx.wrapS=tx.wrapT=T.ClampToEdgeWrapping;const m=new T.Mesh(new T.PlaneGeometry(W,W*160/1024),new T.MeshStandardMaterial({map:tx,transparent:true,roughness:.4,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-8})),o=st===13?2.52:.18;m.position.set(x+nx*o,z,-(y+ny*o));m.rotation.y=Math.atan2(nx,-ny);scene.add(m)}
  const seen={};for(const r of WORLD.r){if(!r[1])continue;""")
r("const o={p,x0:1e9","const o={low:LOW,p,x0:1e9");r("function addSolid(p){","let LOW=false;\nfunction addSolid(p){")
r("const blocked=(x,y)=>cell","const camHit=(x,y)=>cell(x,y).some(o=>!o.low&&x>o.x0&&x<o.x1&&y>o.y0&&y<o.y1&&inside(o.p,x,y));\nconst blocked=(x,y)=>cell")
r("buildProps();buildPeople()","LOW=true;buildProps();LOW=false;buildPeople()")
r("if(blocked(x,y)||blocked(x+c*.2,y+s*.2)||blocked(x-c*.2,y-s*.2))","if(camHit(x,y)||camHit(x+c*.2,y+s*.2)||camHit(x-c*.2,y-s*.2))")
r("ok=!blocked(px,py)&&!blocked(P.x+c*(sR+.25),P.y+s*(sR+.25))","ok=!camHit(px,py)&&!camHit(P.x+c*(sR+.25),P.y+s*(sR+.25))")
r('rectSolid(c[0],c[2],4.3,1.8,c[3])','rectSolid(c[0],c[2],4.95,1.95,c[3])')
exec(open('gi_patch.py').read())
exec(open('geo_patch.py').read())
# التحميل
r("fonts.then(()=>setTimeout(","Promise.all([fonts,load()]).then(()=>setTimeout(")
r("throw e}},30));","throw e}},30)).catch(e=>{$('hs').textContent='تعذر تحميل ملف ('+e.message+')، أعد فتح الصفحة.'});")
r("info:renderer.info,","info:renderer.info,view:v=>third=v,")
r("let pr=Math.min(devicePixelRatio||1,1.75)","let pr=Math.min(devicePixelRatio||1,1.6)")
r("window.__g={P,V,I,step:move,","window.__g={P,V,I,step:move,HA,scene,cam,renderer,")
import re
s=re.sub(r'(<meta name="claude:search" content=")[^"]*','\\1لعبة عالم مفتوح ثلاثية الأبعاد في جدة التاريخية (البلد). يمشي اللاعب بشخصيته بين الأزقة والبيوت الحجازية ذات الرواشين، ويزور بيت نصيف وسوق المحمل وبرحة قزاز وعمارة الملكة ومبنى البريد ومؤسسة النقد ومسجد الشافعي وباب مكة وباب جديد.',s)
exec(open('shop_patch.py').read())
exec(open('life_patch.py').read())
exec(open('car_patch.py').read())
open('index.html','w').write(s);print(len(s))
