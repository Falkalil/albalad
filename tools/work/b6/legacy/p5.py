"""سفاري/iOS، غروب ذهبي، عينان، ممرات إنترلوك، فرن الشيخ، المركاز"""
s=open('index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:raise SystemExit(f'p5 {c}!={n}: {a[:120]}')
    s=s.replace(a,b)
# ---- العينان: قرنية لامعة وبياض أوضح ----
r("float roughnessFactor=mix(texture2D(normalMap,vUv).z,.50,skM*.85);","float eM=step(.603,vUv.x)*step(vUv.x,.672)*step(.424,vUv.y)*step(vUv.y,.498);float roughnessFactor=mix(mix(texture2D(normalMap,vUv).z,.50,skM*.85),.07,eM);diffuseColor.rgb*=1.+eM*.35;")
# ---- غروب ذهبي ----
r("dk*exp(-y*12.)*(.20+.34*az));","dk*exp(-y*12.)*(.20+.34*az));\nif(dk>.5){float l_=dot(c,vec3(.3,.55,.15)),h_=clamp(y*1.25+(1.-az)*.22,0.,1.),b_=smoothstep(.10,.55,l_);vec3 w_=mix(vec3(1.62,.90,.36),vec3(1.34,.92,.60),smoothstep(.04,.50,h_));w_=mix(w_,vec3(.90,.92,1.04),smoothstep(.45,1.,h_)*(1.-b_*.75));c=mix(c,l_*w_*mix(1.42,1.08,h_),gk*.88);c+=vec3(1.1,.52,.16)*gk*pow(az,9.)*exp(-y*5.5)*.55;}")
r("uniform vec3 a,b,sd,hz;uniform float n,lin,dk;","uniform vec3 a,b,sd,hz;uniform float n,lin,dk,gk;")
r("ct:{value:0},dk:{value:0},","ct:{value:0},gk:{value:1},dk:{value:0},")
r("GI.giD.value=1;sun.shadow.radius=1;sx=1e9}","GI.giD.value=1;sun.shadow.radius=1;sx=1e9;skyM.uniforms.gk.value=.25+.75*clamp(k*1.6+.15,0,1)}")
r("hz:0xf09a6a,fog:0x5f566c","hz:0xf4a864,fog:0x8a6a55")
r("sky:[.50,.47,.56],sk:.74","sky:[.62,.52,.45],sk:.74")
r("sh.uniforms.ngW=NGHT;","sh.uniforms.ngW=NGHT;sh.uniforms.dkS=skyM.uniforms.dk;sh.uniforms.gkS=skyM.uniforms.gk;")
r("uniform float wT,ngW;uniform sampler2D sdF,skT;","uniform float wT,ngW,dkS,gkS;uniform sampler2D sdF,skT;")
r("k=min(k,vec3(3.));float F=.02","k=min(k,vec3(3.));if(dkS>.5)k=mix(k,dot(k,vec3(.3,.55,.15))*vec3(1.42,.90,.60),gkS*.8);float F=.02")
r("customProgramCacheKey=()=>'sea1'","customProgramCacheKey=()=>'sea2'")
# ---- سفاري وiOS ----
r("const letGo=()=>{","""const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||/Mac/.test(navigator.userAgent)&&navigator.maxTouchPoints>1;
const wake=()=>{if(ac&&ac.state!=='running'&&ac.state!=='closed'&&!document.hidden)ac.resume().catch(()=>0)};for(const e of['touchend','pointerup','click'])addEventListener(e,wake,{passive:true});document.addEventListener('visibilitychange',wake);addEventListener('pageshow',wake);
for(const e of['gesturestart','gesturechange','dblclick'])document.addEventListener(e,q=>q.preventDefault(),{passive:false});
{const c=renderer.domElement;c.addEventListener('webglcontextlost',e=>{e.preventDefault();try{if(playing)save()}catch(_){}POST.lost=1;const go=()=>{if(document.hidden){document.addEventListener('visibilitychange',go,{once:true});return}location.reload()};setTimeout(go,400)})}
const letGo=()=>{""")
r("calc(100vh - 96px)}","calc(100vh - 96px);max-height:calc(100dvh - 96px)}")
r("if(!MOB&&!NOK)for(const k of UPQ)","if(!MOB&&!NOK&&!(/iPad|iPhone/.test(navigator.userAgent)||/Mac/.test(navigator.userAgent)&&navigator.maxTouchPoints>1))for(const k of UPQ)")

# ==== سوق باب مكة وفرن الشيخ والمركاز وممرات الإنترلوك ====
r("LLM=[['kiosk',-120,-130],","LLM=[['kiosk',-120,-130],['souq',277,66],")
r("var GZI;","""var GZI;
// البصلي مبنى قائم بذاته على موقعه، وفرن الشيخ على شارع الذهب
const BSL={x:280,y:62.45,a:Math.atan2(-2.1,18.2)},FRS={x:-286,y:218,a:1.745},CLR=[[-289,217.6,7.6,7.2],[-467,-485,9.5,14]],SQV=[],MKS=[],MKZ=[];
const atW=o=>{const c=Math.cos(o.a),s=Math.sin(o.a);return(u,v)=>[o.x+u*c+v*s,o.y+u*s-v*c]}; // v إلى الخارج
{LMSKIP.add(392);const W=atW(FRS);LMSKIP.add(WORLD.b.length);WORLD.b.push([[...W(-5,0),...W(5,0),...W(5,-7),...W(-5,-7)],1,4,'00000','فرن الشيخ']);
 WORLD.lm.push({k:'r',n:'فرن الشيخ',x:FRS.x,y:FRS.y,s:W(-.4,3.6),t:'فرن شعبي على شارع الذهب منذ عام ١٩٢٠م، اشتهر بالعيش الحب. واجهته مبنية على صورته، وموضعه هنا تقريبي.',g:[21.4875315,39.184746]});
 WALK.push([[-376,-163.4,-403.5,-164.4],3.4],[[-161,-143.2,-131.5,-142.4],3.4]);const z=WALK.slice(-2);z[0][0].z=[3.7,20.9,-388.5,-164];z[1][0].z=[5.8,21.6,-147.5,-142.9]}""")
r("const hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(bad(p[i],p[i+1],.2))return true;return TPOS","const hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(bad(p[i],p[i+1],.2))return true;if(CLR.some(q=>inside(p,q[0],q[1])))return true;return TPOS") if s.count("const hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(bad(p[i],p[i+1],.2))return true;return TPOS") else r("hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(bad(p[i],p[i+1],.2))return true;return TPOS","hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(bad(p[i],p[i+1],.2))return true;if(CLR.some(q=>inside(p,q[0],q[1])))return true;return TPOS")
r("const bad=(x,y,m)=>TPOS.some(q=>Math.abs(x-q[0])<4.3+m&&Math.abs(y-q[1])<3.2+m)","const bad=(x,y,m)=>TPOS.some(q=>Math.abs(x-q[0])<4.3+m&&Math.abs(y-q[1])<3.2+m)||CLR.some(q=>Math.abs(x-q[0])<q[2]+m&&Math.abs(y-q[1])<q[3]+m)")
# عابر الممر ينتظر خلوّ الطريق ولا يقف في وسطه
r("const go=!near&&!f.stop;","const z_=f.q.z,iz=z_&&f.d>z_[0]&&f.d<z_[1],go=iz?!near:!near&&!f.stop&&!(z_&&(f.dir>0?f.d>z_[0]-1&&f.d<=z_[0]:f.d<z_[1]+1&&f.d>=z_[1])&&mov.some(c=>(c.v||c.speed||0)>.8&&Math.hypot(c.x-z_[2],c.y-z_[3])<26));")
# المحلات: تأخذ أقرب جدار كبقية المطاعم، بواجهة ومعروضات خاصة بكل نوع
r("['r','البصلي للأسماك',21.4860808,39.1902538]","['r','البصلي للأسماك',21.4860808,39.1902538],"+",".join("['r','%s',%.7f,%.7f]"%(n,21.4855+y/110700,39.1876+x/103590) for n,x,y in(('سمك طازج',262.5,64.6),('سمك مقلي ومشوي',254.5,65.5),('لحمة راس وكوارع',301.5,60.2),('هريسة',287.8,54.5),('سمك وجمبري',266.4,57),('هريسة بالسمن',247.5,59.3))))
r("function findPlaces(){","""const SQK={'سمك طازج':['fish',16],'سمك وجمبري':['fish',16],'سمك مقلي ومشوي':['fry',12],'لحمة راس وكوارع':['ras',13],'مطعم الشدوي لرأس المندي':['ras',13],'هريسة':['harisa',14],'هريسة بالسمن':['harisa',14]},SQC={fish:['#134e6b','#eaf5f6'],fry:['#7a2a16','#ffe9c4'],ras:['#5a1712','#ffedc9'],harisa:['#5b3a14','#ffe9bd']};
function findPlaces(){""")
r("PLC.forEach(([k,n,la,lo],i)=>{","PLC.forEach(([k,n,la,lo],i)=>{const sq=SQK[n];if(n==='البصلي للأسماك'){const W=atW(BSL);used.push(W(-6,0),W(0,0),W(6,0));WORLD.lm.push({k,n,x:BSL.x,y:BSL.y,s:W(-1,4),t:'مطعم أسماك جداوي في سوق باب مكة منذ عام ١٩٤٩م. الواجهة مبنية على صورته: لوحة خشبية، ومظلات عنابية، وطوب مفرغ أعلى السطح.',g:[la,lo]});return}")
r("t:(k==='c'?'مقهى':'مطعم')+' في البلد، على موقعه في الخريطة.'","t:sq&&n[0]!=='م'?'محل '+n+' في سوق باب مكة حول البصلي. موضعه تقريبي.':(k==='c'?'مقهى':'مطعم')+' في البلد، على موقعه في الخريطة.'")
r("bg=k==='c'?['#2b1a12','#f3dfb6']:['#5a1712','#ffedc9'];","bg=sq?SQC[sq[0]]:k==='c'?['#2b1a12','#f3dfb6']:['#5a1712','#ffedc9'];")
r("LOW=true;rectSolid(X+nx*.5,Y+ny*.5,4.7*kx,1,a);LOW=false;FRN[k].push([X,0,Y,a,kx]);","LOW=true;rectSolid(X+nx*(sq?.66:.5),Y+ny*(sq?.66:.5),4.7*kx,sq?1.32:1,a);LOW=false;(FRN[sq?sq[0]:k]||(FRN[sq[0]]=[])).push([X,0,Y,a,kx]);if(sq)SQV.push({k:sq[0],shop:sq[1],x:X,y:Y,nx,ny,W:atW({x:X,y:Y,a}),v:[1.78,1.35],st:sq[0]==='fish'?null:sq[0]==='fry'?[-1.45,.8,1.05,1.1]:[-1.5,.78,1.25,1.3]});")
r("for(const k in FRN)for(const G of LU(LMD.front[k]))instanced(lmGeo(LMD.front[k],G)","for(const k in FRN)for(const G of LU(LMD.front[k]||LMD.souq[k]))instanced(lmGeo(LMD.front[k]||LMD.souq[k],G)")
r("function buildCafes(){","""// لوحتا البصلي وفرن الشيخ، والممرات، والمركاز
function buildSouq(){for(const [k,o] of[['basali',BSL],['furn',FRS]])lmAdd(LMD.souq[k],o.x,o.y,o.a);
 const [c,g]=cv(2048,576),tx=(t,x,y,f,col,sh)=>{g.font=f;g.textAlign='center';g.textBaseline='middle';if(sh){g.fillStyle=sh;g.fillText(t,x+4,y+5)}g.fillStyle=col;g.fillText(t,x,y)};
 g.fillStyle='#e9eeea';g.fillRect(0,0,2048,256);g.fillStyle='#8cc0c3';g.fillRect(0,34,2048,132);g.strokeStyle='rgba(40,40,40,.28)';g.lineWidth=2;for(let i=1;i<17;i++){g.beginPath();g.moveTo(i*120.5,0);g.lineTo(i*120.5,256);g.stroke()}for(const y of[66,100,134]){g.strokeStyle='rgba(255,255,255,.28)';g.beginPath();g.moveTo(0,y);g.lineTo(2048,y);g.stroke()}
 tx('مطاعم البصلي للأسماك',1024,102,'128px Lalezar, Tahoma','#ffffff','rgba(74,40,40,.75)');tx('AlBasali Seafood Restaurant',1024,208,'600 46px Georgia, serif','#e07f74');tx('تأسس عام ١٩٤٩',1560,208,'36px "IBM Plex Sans Arabic", Tahoma','#4f6f7d');tx('Established 1949',470,208,'600 36px Georgia, serif','#4f6f7d');
 for(const [x,d] of[[150,1],[1898,-1]]){g.save();g.translate(x,130);g.scale(d,1);g.strokeStyle='#dd7d72';g.lineWidth=17;g.lineCap='round';g.beginPath();g.arc(0,6,58,-2.5,1.35);g.stroke();g.lineWidth=5;for(let i=0;i<8;i++){const a=-1.7+i*.36;g.beginPath();g.moveTo(Math.cos(a)*50,6+Math.sin(a)*50);g.lineTo(Math.cos(a)*22,14+Math.sin(a)*26);g.stroke()}g.beginPath();g.moveTo(-46,-32);g.quadraticCurveTo(-88,-52,-84,-96);g.moveTo(-46,-32);g.quadraticCurveTo(-100,-30,-112,-64);g.stroke();g.fillStyle='#dd7d72';g.beginPath();g.moveTo(12,62);g.lineTo(-34,96);g.lineTo(-40,54);g.fill();g.restore()}
 g.fillStyle='#134a35';g.fillRect(0,260,1400,250);g.strokeStyle='#efe3c2';g.lineWidth=7;g.strokeRect(16,276,1368,218);g.lineWidth=2;g.strokeRect(27,287,1346,196);tx('فرن الشيخ',985,366,'138px Lalezar, Tahoma','#f7efd8');tx('منذ عام ١٩٢٠م',985,456,'42px "IBM Plex Sans Arabic", Tahoma','#efe3c2');tx('FURN AL SHAIKH',345,360,'600 50px Georgia, serif','#f7efd8');tx('SINCE 1920',345,428,'36px Georgia, serif','#efe3c2');
 const t=tex(c),m=new T.MeshStandardMaterial({map:t,emissiveMap:t,emissive:0,roughness:.62});m.userData.k=.13;night.push(m);
 for(const [o,x,w,z,h,f,u0,u1,v0,v1] of[[BSL,0,12.16,4.45,1.0,.09,0,2048,0,256],[FRS,-.8,3.76,3.28,.62,.115,0,1400,260,510]]){const p=new T.PlaneGeometry(w,h),a=p.attributes.uv;for(let i=0;i<4;i++)a.setXY(i,(u0+(u1-u0)*a.getX(i))/2048,1-(v1+(v0-v1)*a.getY(i))/576);const q=new T.Mesh(p,m),W=atW(o)(x,f);q.position.set(W[0],z,-W[1]);q.rotation.y=o.a;q.receiveShadow=true;scene.add(q)}
 const B=atW(BSL),F=atW(FRS);for(const x of[-5.8,0,5.8])LX.push([...B(x-1.2,1.2),2.7,1.5],[...B(x+1.2,1.2),2.7,1.5]);LX.push([...F(-2.9,.5),2.9,3.2],[...F(1.45,.5),2.9,3.2],[...F(-1.55,.6),1.5,2.2]);
 LOW=true;rectSolid(...F(0,1.05),1.55,.7,FRS.a);rectSolid(...F(2.05,.32),3.4,.66,FRS.a);rectSolid(...F(-3.75,.45),1.8,.6,FRS.a);rectSolid(...F(4.35,1.05),1.2,.8,FRS.a);LOW=false;
 SQV.push({k:'bread',shop:15,x:F(0,0)[0],y:F(0,0)[1],nx:Math.sin(FRS.a),ny:-Math.cos(FRS.a),W:F,v:[-.35,.42],cu:2.0},{k:'fry',shop:12,x:BSL.x,y:BSL.y,nx:Math.sin(BSL.a),ny:-Math.cos(BSL.a),W:B,v:[-2.9,.75],cu:2.2,in:[-6.4,-1.35]});
 // الإنترلوك: قوالب ٢٠×١٠ سم متعارضة
 const N=512,U=N/16,[k,h]=cv(N,N),[k2,h2]=cv(N,N);h2.fillStyle='rgb(128,128,255)';h2.fillRect(0,0,N,N);h.fillStyle='#565450';h.fillRect(0,0,N,N);let sd=7;const rr=()=>(sd=(sd*16807)%2147483647)/2147483647;
 for(let j=0;j<16;j++)for(let i=0;i<16;i++){const q=((i-j)%4+4)%4;if(q!==0&&q!==2)continue;const H=q===0,v=134+rr()*44,cc=`rgb(${v|0},${v*.975|0},${v*.93|0})`;for(const ox of[0,-N])for(const oy of[0,-N]){let x=i*U+ox,y=(H?j:j-1)*U+oy;if(ox===0&&oy===0||1){if(!H&&oy===0&&j===0){}const w=H?2*U:U,e=H?U:2*U;for(const dy of[0,N]){const Y=y+dy;if(x+w<=0||Y+e<=0||x>=N||Y>=N)continue;h.fillStyle=cc;h.fillRect(x+1.3,Y+1.3,w-2.6,e-2.6);h.fillStyle='rgba(255,255,255,.10)';h.fillRect(x+1.5,Y+1.5,w-3,2);h.fillStyle='rgba(0,0,0,.14)';h.fillRect(x+1.5,Y+e-3.5,w-3,2);h2.fillStyle='rgb(70,128,225)';h2.fillRect(x,Y,3,e);h2.fillStyle='rgb(186,128,225)';h2.fillRect(x+w-3,Y,3,e);h2.fillStyle='rgb(128,186,225)';h2.fillRect(x,Y,w,3);h2.fillStyle='rgb(128,70,225)';h2.fillRect(x,Y+e-3,w,3)}}}}
 {const d=h.getImageData(0,0,N,N);for(let i=0;i<d.data.length;i+=4){const n=(rr()-.5)*26;d.data[i]+=n;d.data[i+1]+=n;d.data[i+2]+=n}h.putImageData(d,0,0)}
 const tA=tex(k),tN=tex(k2);tA.wrapS=tA.wrapT=tN.wrapS=tN.wrapT=T.RepeatWrapping;tN.encoding=T.LinearEncoding;tA.anisotropy=tN.anisotropy=aniso;
 const im=(col,o)=>detail(new T.MeshStandardMaterial({map:tA,normalMap:tN,color:col,roughness:.84,envMapIntensity:.4,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:o}),.35,.5),
  strip=(q,o0,o1,mt,y,ro)=>{const P_=[],U_=[],X_=[];let L=0;const n=[];for(let i=0;i<q.length;i+=2){const a=Math.max(0,i-2),b=Math.min(q.length-2,i+2),dx=q[b]-q[a],dy=q[b+1]-q[a+1],l=Math.hypot(dx,dy);n.push([-dy/l,dx/l]);if(i)L+=Math.hypot(q[i]-q[i-2],q[i+1]-q[i-1]);for(const o of[o0,o1]){P_.push(q[i]+n[i/2][0]*o,y,-(q[i+1]+n[i/2][1]*o));U_.push(L/1.6,o/1.6)}if(i){const e=i-2;X_.push(e,e+2,e+3,e,e+3,e+1)}}const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(P_,3));G.setAttribute('uv',new T.Float32BufferAttribute(U_,2));G.setIndex(X_);G.computeVertexNormals();if(G.attributes.normal.getY(0)<0){const x=G.index.array;for(let i=0;i<x.length;i+=3){const t=x[i];x[i]=x[i+1];x[i+1]=t}G.computeVertexNormals()}const M=new T.Mesh(G,mt);M.receiveShadow=true;M.renderOrder=ro;scene.add(M)},
  gm=im(0xc9c5bd,-9),rd=im(0x9a4f42,-10),wh=new T.MeshStandardMaterial({color:0xdedbd0,roughness:.8,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-10});
 for(const q of[[-374.5,-163.3,-388.5,-164,-404.2,-164.6],[-158.5,-143.1,-147.5,-142.9,-133,-142.4]]){strip(q,-2.7,2.7,gm,.096,7);for(const s of[-1,1]){strip(q,s*2.7-.2,s*2.7+.2,rd,.098,8);strip(q,s*3.05-.09,s*3.05+.09,wh,.098,8)}}
 for(const [x,y,a] of[[-377.2,-159.9,PI/2],[-400.3,-168.2,-PI/2],[-156.6,-146.9,-PI/2],[-136.6,-138.6,PI/2]])if(!blocked(x,y)){post(x,y,a,'ممر مشاة','قف للمشاة','#1c4f8a',1.1);addSolid(circ(x,y,.08,5))}
 strip([...F(-5.6,2.2),...F(5.6,2.2)],-2.15,2.6,gm,.020,7)}
// المركاز: كراسٍ مشبّكة حول طاولة القهوة
const MKT=[[-279.5,212,'فرن الشيخ'],[-40,-141,'بيت نصيف'],[-446,-112,'برحة قزاز'],[66,-96,'سوق العلوي'],[236,60,'سوق باب مكة'],[7,-150,'بيت نصيف'],[-210,-152,'شارع قابل'],[128,-28,'سوق العلوي']];
function placeMarkaz(){const U=[],S=[],fit=(x,y,a,w,d0,d1)=>{const c=Math.cos(a),s=Math.sin(a);for(let u=-w;u<=w+.01;u+=.35)for(let v=d0;v<=d1+.01;v+=.35){const X=x+u*c-v*s,Y=y+u*s+v*c;if(blocked(X,Y)||onBig(X,Y,.6)||roadD(X,Y)<.35)return false}return true};
 for(const [X,Y,nm] of MKT){let ok=null;for(const big of[1,0]){for(let r=0;r<26&&!ok;r+=1)for(let k=0;k<20&&!ok;k++){const t=k*PI/10,x=X+Math.cos(t)*r,y=Y+Math.sin(t)*r;if(MKZ.some(q=>Math.hypot(q.x-x,q.y-y)<14)||POL.some(q=>Math.hypot(q[0]-x,q[1]-y)<2.8))continue;for(let j=0;j<8;j++){const a=j*PI/4;if(big?fit(x,y,a,2.25,-1.35,1.75):fit(x,y,a,1.3,-1.25,.4)){ok=[x,y,a,big];break}}}if(ok)break}
  if(!ok)continue;const [x,y,a,big]=ok,W=(u,v)=>[x+u*Math.cos(a)-v*Math.sin(a),y+u*Math.sin(a)+v*Math.cos(a)],sh=[];(big?U:S).push([x,0,y,a]);MKZ.push({x,y,a,big,nm});
  const sit=(u,v,da,p,k)=>{if(rnd()>p)return;const [px,py]=W(u,v),A=a+da;const f={k:k||pick(SITK),still:1,sit:1,x:px,y:py,a:A,a0:A,ph:0,id:rnd(),w:0,s:R(.97,1.03),tk:.35,tz:0,tt:rnd()*8};CF_.push(f);return f};
  LOW=true;if(big){rectSolid(...W(0,1.22),2.34,.68,a);for(const s of[-1,1])rectSolid(...W(s*1.62,-.05),.68,1.68,a);rectSolid(...W(0,.05),1.0,.66,a)}else{rectSolid(...W(0,.02),2.34,.7,a);rectSolid(...W(0,-.82),.76,.5,a)}LOW=false;
  if(big){sit(-.62,1.23,0,1,'sred');const f=sit(.62,1.23,0,.95,'sold');sit(1.65,-.42,-PI/2,.85);sit(1.65,.36,-PI/2,.6,'sbare');sit(-1.65,-.10,PI/2,.95);if(f){const h=W(.98,.62);f.hk=[h[0],.39,h[1]];sh.push([h[0],h[1],rnd()*6]);LOW=true;addSolid(circ(h[0],h[1],.1,5));LOW=false}}else{sit(-.55,.05,0,.95);sit(.55,.05,0,.8)}
  MKS.push({sh});LX.push([...W(0,.2),2.3,2.2])}
 for(const [k,L] of[['markaz',U],['mrk1',S]])if(L.length)for(const G of LU(LMD.souq[k]))instanced(lmGeo(LMD.souq[k],G),lmMat(G.m),L,(o,it)=>{o.rotation.y=it[3];return 0},80,true);window.__mkz=MKZ}
function buildCafes(){buildSouq();""")
r("  const D=LMD.cafe,put=(k,L,r,sh=true)","  placeMarkaz();const D=LMD.cafe,put=(k,L,r,sh=true)")
r("CAFE.flatMap(c=>c.sh)","CAFE.concat(MKS).flatMap(c=>c.sh)")
r("function kioskFolk(still){","""function kioskFolk(still){for(const c of SQV){const n=folk.length,o=Math.atan2(c.nx,-c.ny);still('vend',...c.W(...c.v),o,.5);folk[n].shop=c.shop;if(c.in)still('work',...c.W(...c.in),o,.4);const cu=c.cu||2.15;for(const u of[-.9,.35])if(rnd()<.8){const p=c.W(u+R(-.2,.2)+(c.in?-3:0),cu+R(-.1,.25));if(!blocked(...p))still(pick(['red','white','casual','abaya','bare','old']),...p,o+PI+R(-.25,.25),.4)}}""")
r("function kioskStep(t){","let KSA=null;function kioskStep(t){KSA=KSA||KSK.concat(SQV.filter(q=>q.st));")
r("let n=0;const o=O;for(const c of KSK){","let n=0;const o=O;for(const c of KSA){")
r("const [u,v,z,s]=c.k==='balila'?","const [u,v,z,s]=c.st?c.st:c.k==='balila'?")
r("['وجبة دجاج مقرمش','ساندويتش دجاج']][f.shop-8]","['وجبة دجاج مقرمش','ساندويتش دجاج'],['ناجل مقلي مع الصيادية','صحن جمبري'],['صحن لحمة راس','شوربة كوارع'],['صحن هريسة','هريسة بالسمن والسكر'],['حبة عيش حب','ربطة عيش حب'],['كيلو ناجل','كيلو جمبري']][f.shop-8]")
r("PR=[[8,5],[6,8],[10,15],[20,10]]","PR=[[8,5],[6,8],[10,15],[20,10],[45,35],[25,12],[10,14],[2,10],[60,40]]")
r("'تفضل، بالعافية! الطاولات فاضية، خذ راحتك.'][f.shop-8]","'تفضل، بالعافية! الطاولات فاضية، خذ راحتك.','بالعافية! السمك توه طالع من الزيت.','بالعافية! اعصر عليها ليمون.','بالعافية! كلها وهي حارة.','تفضل، توه طالع من الفرن.','تفضل، نظفته لك وجاهز.'][f.shop-8]")
r("const ITEM=[","""WARES.push('السمك','لحمة الراس','الهريسة','العيش الحب','السمك الطازج');WSAY.push(['الناجل والهامور نقليهم قدامك، ومعهم صيادية وطحينة.','الجمبري اليوم زين، خذ معه رز صيادية.'],['لحمة راس على النار من الفجر، والشوربة حارة.','الكوارع لينة، حط لها ليمون وخل.'],['هريسة قمح ولحم مضروبة بالمضراب، وعليها سمن بلدي.','أهل البلد يحبونها بالسمن والسكر.'],['عيش حب بالحبة السوداء والشمر، على خميرته من الصبح.','خذه حار، ومع الجبن ما يحتاج شي.'],['هذا ناجل وهذا شعور، والجمبري في الثلج. اختر وأنا أنظفه لك.','عين السمكة صافية وخيشومها أحمر، هذا الطازج.']);
const ITEM=[""")
r("FOODS=new Set([8,9,10,11])","FOODS=new Set([8,9,10,11,12,13,14,15,16])")
open('index.html','w').write(s)
