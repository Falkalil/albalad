import re
s=open('index.html').read();LMJ=open('lm.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:120]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r('<script src="world.js"></script>','<script src="world.js"></script>\n<script src="ring.js"></script>')
# 1) حدود العالم والأرض
r("const LIM={x0:-618,x1:562,y0:-518,y1:470}","const LIM={x0:-1072,x1:1278,y0:-972,y1:948}")
r("new T.PlaneGeometry(1700,1500)","new T.PlaneGeometry(4200,3800)")
r("new T.SphereGeometry(700,24,14)","new T.SphereGeometry(1500,24,14)");r("new T.PerspectiveCamera(70,1,.12,900)","new T.PerspectiveCamera(70,1,.14,1900)")
r("const from=new Int32Array(GW*GHt).fill(-1),q=new Int32Array(GW*GHt);","const from=(BF[0]=BF[0]||new Int32Array(GW*GHt)).fill(-1),q=BF[1]=BF[1]||new Int32Array(GW*GHt);")
r("let grid,path=[]","const BF=[];let grid,path=[]")
r("X>-625&&X<600&&","X>LIM.x0&&X<LIM.x1&&Y>LIM.y0&&Y<LIM.y1&&")
r("if(x<-625||x>590||blocked(x,y)","if(x<LIM.x0||x>LIM.x1||y<LIM.y0||y>LIM.y1||blocked(x,y)")
BB="const B=r[4]||(r[4]=(()=>{const q=r[3],b=[1e9,-1e9,1e9,-1e9];for(let i=0;i<q.length;i+=2){b[0]=Math.min(b[0],q[i]-r[2]);b[1]=Math.max(b[1],q[i]+r[2]);b[2]=Math.min(b[2],q[i+1]-r[2]);b[3]=Math.max(b[3],q[i+1]+r[2])}return b})());if(x<B[0]-14||x>B[1]+14||y<B[2]-14||y>B[3]+14)return false;"
r("WORLD.r.some(r=>{if(r===me)return false;const q=r[3],w=","WORLD.r.some(r=>{if(r===me)return false;"+BB+"const q=r[3],w=")
r("if(r===me||!['primary','secondary','tertiary'].includes(r[0]))return false;const q=r[3];","if(r===me||!['primary','secondary','tertiary'].includes(r[0]))return false;"+BB+"const q=r[3];")
r("if(x<-615||x>560||y<-515||y>455)continue;","if(x<LIM.x0+5||x>LIM.x1-5||y<LIM.y0+5||y>LIM.y1-5)continue;")
r("{count:13,near:55,far:230,gone:270","{count:15,near:55,far:250,gone:290")
# 2) الخريطة
r("[c,g]=cv(1230*s,1060*s);g.scale(s,s);g.translate(640,520);","[c,g]=cv(2400*s,1970*s);g.scale(s,s);g.translate(1095,970);");r("function mapBase(){const s=2,","function mapBase(){const s=1.3,")
r("g.fillRect(-640,-540,1230,1060);","g.fillRect(-1095,-1000,2400,1970);{const pp=(P,c)=>{g.fillStyle=c;for(const w of P){g.beginPath();for(const h of w){for(let i=0;i<h.length;i+=2)i?g.lineTo(h[i],h[i+1]):g.moveTo(h[i],h[i+1]);g.closePath()}g.fill('evenodd')}};pp(RING.sand,'#dccba4');pp(RING.green,'#c4cfa8');pp(RING.water,'#8fc0cc');pp(RING.road,'#fffaf0');pp([[RING.bay.plaza],[RING.bay.square]],'#e6d3b8');pp([[RING.bay.island],...BEDS.map(b=>[b])],'#c4cfa8');pp([[[...JF(0,-9),...JF(9.6,-9),...JF(9.6,0),...JF(38,0),...JF(38,70.5),...JF(0,70.5)]]],'#1f7a6b');for(const [p] of RING.b){g.beginPath();for(let i=0;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.closePath();g.fillStyle='#cdb491';g.fill()}}")
r("mg.drawImage(base,-640,-520,1230,1060)","mg.drawImage(base,-1095,-970,2400,1970)");r("g.drawImage(base,X(-640),Y(520),1230*B.s,1060*B.s)","g.drawImage(base,X(-1095),Y(970),2400*B.s,1970*B.s)")
r("for(const l of WORLD.lm){mg.beginPath();mg.arc(l.x,-l.y,5,0,7);mg.fillStyle=l===dest?'#c2371f':'#1f7a6b';","for(const l of WORLD.lm){mg.beginPath();mg.arc(l.x,-l.y,l.k?3.6:5,0,7);mg.fillStyle=l===dest?'#c2371f':l.k?'#b5651d':'#1f7a6b';")
r("g.beginPath();g.arc(x,y,7,0,7);g.fillStyle=l===B.sel?'#c2371f':'#1f7a6b';","if(l.k&&B.s<1.05&&l!==B.sel)continue;g.beginPath();g.arc(x,y,l.k?6:7,0,7);g.fillStyle=l===B.sel?'#c2371f':l.k?'#b5651d':'#1f7a6b';")
r("put(l.n,x,y+18,'18px Lalezar, Tahoma','#2a1710')","put(l.n,x,y+18,(l.k?'15px':'18px')+' Lalezar, Tahoma',l.k?'#7a3f0e':'#2a1710')")
r("من ${WORLD.lm.length} معلمًا","من ${WORLD.lm.length} مكانًا")
r("if(P.x<-395)return 'البنط';","if(P.y<-835)return 'الهنداوية';if(P.x>-255&&P.x<-140&&P.y>690&&P.y<850)return 'ساحة مسجد الجفالي';if(P.x>-240&&P.x<-62&&P.y>450&&P.y<600)return 'ميدان البيعة';if(P.y>470&&P.x<-560)return 'البغدادية الغربية';if(P.y>520)return P.x<60?'البغدادية الشرقية':P.x<560?'العمارية':'الكندرة';if(P.x>562)return P.y>-20?'الكندرة':'السبيل';if(P.y>250&&P.x>240)return 'العمارية';if(P.x<-690)return 'بحيرة الأربعين';if(P.x<-395)return 'البنط';")
# 3) الإضاءة خارج الحجم المحسوب
r("vec3 gE=vec3(gA.r*gA.r,","float gX=smoothstep(0.,16.,max(max(-650.-gp.x,gp.x-590.),max(-550.-(-gp.z),-gp.z-500.)));vec3 gE=vec3(gA.r*gA.r,")
r("float gn=gD.x*gN.x+gD.z*gN.y-gD.y*gN.z;","gE=mix(gE,vec3(.52+.30*smoothstep(0.,9.,gp.y),.17,.085*exp(-max(gp.y-1.,0.)/6.5)+.004),gX);gA.a=mix(gA.a,1.,gX);gD=mix(gD,vec3(0.,0.,.42),gX);float gn=gD.x*gN.x+gD.z*gN.y-gD.y*gN.z;")
# 4) التحميل والمعالم
r("await Promise.all([fetch('t/cars.json')","await Promise.all([...['corniche','ncb','garage','museum','shafii','mimar','props','front','juffali','bay'].map(k=>fetch('t/lm_'+k+'.json').then(r=>r.json()).then(d=>LMD[k]=d)),fetch('t/cars.json')")
r("function buildHouses(){",LMJ+open('ring_code.js').read()+"\nfunction buildHouses(){")
r("else addSolid(p);CURP=p;","else addSolid(p);if(LMSKIP.has(CURB))continue;CURP=p;")
r("buildHouses();buildShops();","buildRingGround();buildHouses();buildRing();buildLandmarks();findPlaces();buildShops();")
r("buildProps();LOW=false;","buildProps();buildStreetLife();LOW=false;buildBay();")
r("for(const [n,H,c,o] of[['مسجد الشافعي',21,'#fff4de',true],['مسجد المعمار',19,'#ffffff',false],","for(const [n,H,c,o] of[['مسجد الشافعي',0,'shafii',true],['مسجد المعمار',0,'mimar',false],")
r("mk(l,best[0],best[1],H,c,o)}","if(H)mk(l,best[0],best[1],H,c,o);else{const j=Math.atan2(p[3]-p[1],p[2]-p[0]);lmAdd(LMD[c],best[0],best[1],j);rectSolid(best[0],best[1],o?5:3.6,o?5:3.6,j);for(let t=0;t<16;t++){const a=t*PI/8,R=o?5.2:4.2;LX.push([best[0]+Math.cos(a)*R,best[1]+Math.sin(a)*R,.6,3],[best[0]+Math.cos(a)*(o?4.6:3.4),best[1]+Math.sin(a)*(o?4.6:3.4),15,2.2])}}}")
r(",['مركز الكورنيش التجاري',5.4,16]]","]")
r("if(best)post(best[0]","if(best&&!l.k)post(best[0]")
# 5) الأعمدة والحبال
i=s.index("  instanced(merge([[cyl(.04,.055,3.6,0,1.8,0),'#2b2119']");j=s.index("  // مظلات ودكك على الأسواق");s=s[:i]+s[j:]
r("along(['p','r','s'],19,-.35,(x,y)=>lamps.push([x,0,y]));along(['primary','tertiary','secondary'],30,1.2,(x,y)=>lamps.push([x,0,y]));","along(['p','r','s'],17,-.35,(x,y,a,r,cx,cy)=>lamps.push([x,0,y,Math.atan2(cy-y,cx-x),r[0]==='p'&&r[2]>4.4?'lamp4':'lamp1']));along(['primary','tertiary','secondary'],27,1.3,(x,y,a,r,cx,cy)=>{const q=Math.atan2(cy-y,cx-x),old=r[1]==='شارع الذهب';lamps.push([x,0,y,q,old?'lamp4':'street'])});bayLamps();buildLamps();")
i=s.index("  const pos=[],ln=[];along(['p'],11,0,");j=s.index("  // حواف أرصفة بارزة على الشوارع الكبرى");s=s[:i]+"  buildStrings();\n"+s[j:]
i=s.index("   const W=[];for(let i=0;i<4;i++)W.push([bx(1.7,.035,.105");j=s.index("for(const b of be)rectSolid(b[0],b[2],1.7,.6,b[3]);");s=s[:i]+"   "+s[j:]
i=s.index("instanced(merge(W),detail(");j=s.index("}\n  // سيارات على الشوارع الكبرى");s=s[:i]+"inst('bench',be.map(b=>[b[0],b[2],b[3]]),90)"+s[j:]
# 6) ألوان الليل والمغرب
r("for(const m of night)m.emissive.copy(","NGHT.value=[0,.85,1][n];for(const m of LEDS)m.color.setScalar([.95,2.1,2.3][n]*(m.userData.d||1));for(const m of night)m.emissive.copy(")
r("a:0x2a4a7a,b:0x8c90a4,hz:0xff9650,fog:0x857f8c","a:0x27406f,b:0x8a87a6,hz:0xf09a6a,fog:0x7d7a90");r("f:[25,430]","f:[30,760]");r("f:[40,620]","f:[60,1050]")
r("a:0x070c1e,b:0x171c36,hz:0x2a2338,fog:0x10142a","a:0x081130,b:0x1d2a58,hz:0x2c2a4c,fog:0x141b38");r("f:[15,300]","f:[20,560]")
r("// نخيل على الشوارع الكبرى","// نخيل على الشوارع الكبرى والميدان") if "// نخيل على الشوارع الكبرى" in s else None
r("const pal=[];along(['primary','tertiary'],24,2.2,(x,y)=>{if(x>-330)pal.push([x,0,y])});","const pal=[];along(['primary','tertiary'],24,2.2,(x,y)=>{if(x>-330)pal.push([x,0,y])});bayPalms(pal);")
r("  for(const f of folk){let L=0;f.sg=[0];","  for(let i=0;i<88;i++){const w=WALK[i%WALK.length],k=kind();folk.push({k,q:w[0],d:0,dir:rnd()<.5?1:-1,o:R(-.36,.36)*w[1],v:k==='old'?R(.6,.8):R(.95,1.35),x:0,y:0,a:0,ph:rnd(),w:1,s:R(.96,1.05),stop:0,t:rnd()*30})}\n  for(const f of folk){let L=0;f.sg=[0];")
r("const GI={giA","const giL=Array.from({length:12},()=>new T.Vector4(0,-99,0,0));\nconst GI={giA")
r("giC:{value:new T.Vector3()},","giC:{value:new T.Vector3()},giL:{value:giL},")
r("uniform vec3 giSky,giSun,giLamp,giC;uniform float giH;","uniform vec3 giSky,giSun,giLamp,giC;uniform float giH;uniform vec4 giL[12];")
r("gA.a=mix(gA.a,1.,gX);","gA.a=mix(gA.a,1.,gX);if(gX>.01){float gq=0.;for(int i=0;i<12;i++){vec3 gd=giL[i].xyz-gW;float g2=dot(gd,gd);gq+=giL[i].w*max(0.,.35+.65*dot(gd,gN)/sqrt(g2+.01))/(g2+1.2)*max(0.,1.-sqrt(g2)/20.);}gE.z+=gq*.5*gX;}")
r("sx=P.x;sy=P.y;sun.target","sx=P.x;sy=P.y;nearLights();sun.target")
r("p.at(s,q);for(const c of PARK)","p.at(s,q);for(const o of cell(q.x,q.y).slice())if(o.low&&o.x1-o.x0<4&&o.y1-o.y0<4&&inside(o.p,q.x,q.y))dropSolid(o);for(const c of PARK)")
i=s.index("function buildLabels(){");j=s.index("l.n,'جدة التاريخية')",i);s=s[:j]+"l.n,l.y>470?'شمال البلد':'جدة التاريخية')"+s[j+len("l.n,'جدة التاريخية')"):]
# 7) مهمة المقاهي
r("MI.push({id:'photo'","MI.push({id:'cafes',title:'جولة القهوة',about:'مرّ على خمسة من مقاهي البلد',win:'مررت على المقاهي الخمسة كلها.',reward:60,steps:[{do:'visit',r:7,text:'زر مقاهي البلد',points:WORLD.lm.filter(l=>l.k==='c').slice(0,5).map(l=>({id:l.n,x:l.s[0],y:l.s[1]}))}]});\n   MI.push({id:'photo'")
r("init();makeGrid();startRoads();","init();makeGrid();fixSpots();startRoads();")
r("window.__g={save:","window.__g={mats,SOL:solids,LX,TAB,WORLD_:WORLD,STR,save:")
open('index.html','w').write(s);print('lm',len(s))
# 8) ذاكرة وأداء: مخازن مضغوطة، تحرير نسخة المعالج بعد الرفع، وإخفاء ما هو خارج زاوية النظر
s=open('index.html').read()
r("let SINK=null;function bin(","""class Buf{constructor(K,m){this.K=K;this.m=m;this.a=new K(384);this.length=0}push(...v){const n=this.length+v.length;if(n>this.a.length){const q=new this.K(Math.max(n,this.a.length*1.6|0));q.set(this.a);this.a=q}const m=this.m;for(let i=0;i<v.length;i++){const x=v[i]*m;this.a[this.length+i]=m===1?x:x>m?m:Math.round(x)}this.length=n;return n}cut(){return this.a.slice(0,this.length)}scale(i,k){this.a[i]*=k}}
const mkBin=m=>({m,p:new Buf(Float32Array,1),n:new Buf(Int8Array,127),u:new Buf(Float32Array,1),c:new Buf(Uint8Array,255)}),freeUp=function(){this.array=null};
let SINK=null;function bin(""")
r("bins.set(k,b={m,p:[],n:[],u:[],c:[]})","bins.set(k,b=mkBin(m))")
r("SINK={p:[],n:[],u:[],c:[]}","SINK=mkBin('')",0)
import re as R_
i=s.index("function flush(){");j=s.index("\n",i);L=s[i:j]
for a,n,t in(('position',3,'p'),('normal',3,'n'),('uv',2,'u'),('color',3,'c')):
    q=f"g.setAttribute('{a}',new T.Float32BufferAttribute(b.{t},{n}))";assert q in L,q
    L=L.replace(q,f"g.setAttribute('{a}',new T.BufferAttribute(b.{t}.cut(),{n}{',true' if t in 'nc' else ''}).onUpload(freeUp));b.{t}=null")
L=L.replace("if(!b.p.length)continue;","if(!b.p||!b.p.length)continue;").replace("const m=new T.Mesh(g,mats[b.m]);","g.computeBoundingSphere();const m=new T.Mesh(g,mats[b.m]);")
s=s[:i]+L+s[j:]
r("N=Math.max(1,Math.round(L/1));","N=Math.max(1,Math.round(L/2));");r("(k++>>1)%2","(k++)%2")
r("b.c[n+k*3+q]*=dark","b.c.scale(n+k*3+q,dark)")
r("[.72,.82,.86]]));return true},75)","[.72,.82,.86]]));return true},55,true,40)");r("[.7,.95,1.2]]));return true},75)","[.7,.95,1.2]]));return true},55,true,40)")
i=s.index("function cullV(){");j=s.index("\n",i)
s=s[:i]+"function cullV(){const x=cam.position.x,y=-cam.position.z,a=-Math.sin(P.yaw),b=Math.cos(P.yaw),h=Math.min(1.5,Math.atan(Math.tan(cam.fov*PI/360)*cam.aspect)+.06),ch=Math.cos(h),sh=Math.sin(h),up=Math.abs(P.pitch)>.7;for(const f of far)if(!f.st){if(!f.on){f.m.visible=false;continue}const dx=f.x-x,dy=f.y-y,r=(f.R||50),w=dx*a+dy*b;f.m.visible=up?w>-r:w>-r&&Math.abs(dx*b-dy*a)*ch-w*sh<r+4}}"+s[j:]
open('index.html','w').write(s)

s=open('index.html').read()
r("gx<GW-1&&gy<GHt-1)grid[gy*GW+gx]=1}","gx<GW-1&&gy<GHt-1&&!grid[gy*GW+gx]){grid[gy*GW+gx]=1;MK.push(gy*GW+gx)}}if(MK.length>7)unMark();")
r("if(d<(path.length>1?1.3:.8))path.shift();","if(d<(path.length>1?(d>.45&&!clearLine([P.x,P.y],path[1])?.45:1.3):.8))path.shift();")
r("function goTo(l,keep){","const MK=[];function unMark(){for(const i of MK)grid[i]=0;MK.length=0}\nfunction goTo(l,keep){if(!keep)unMark();")
open('index.html','w').write(s)
# 10) جودة أعلى: وحدات واجهات ونباتات وأرضيات
s=open('index.html').read()
r('<script src="ring.js"></script>','<script src="ring.js"></script>\n<script src="green.js"></script>')
r("function flush(){",open('hq.js').read()+"function flush(){")
r("const T1=['w0','w1','w3','g0','g1','g2','ros','w4','w5',","const T1=['w0','w1','w3','g0','g1','g2','ros','mA','mB','mC','mG',")
r("'slab.jpg','slab_n.jpg','tar.jpg','tar_n.jpg','leaf.png','palm.png','grain.png'","...['asph','pave','conc','grass'].flatMap(k=>[k+'.jpg',k+'_n.jpg']),'veg.webp','palm2.webp','leaf.png','grain.png'")
r("'juffali','bay'].map(k=>fetch('t/lm_'+k+'.json')","'juffali','bay'].map(k=>fetch('t/lm_'+k+'.json')");r("fetch('t/cars.json')","...['mods','veg'].map(k=>fetch('t/'+k+'.json').then(r=>r.json()).then(d=>LMD[k]=d)),fetch('t/cars.json')")
r("4:'w4',5:'w5',","4:'mA',5:'mC',")
r("for(const k of['w0','w1','w3','w4','w5','slat','postw'])","for(const k of['w0','w1','w3','mA','mB','mC','mG','slat','postw'])")
r("nasifMat();buildGround();","nasifMat();initFields();buildGround();")
r("const slab={map:paving('slab'),normalMap:itex('slab_n',false)}","const slab={map:paving('pave'),normalMap:itex('pave_n',false),color:0xbcb6ad,envMapIntensity:.32}")
r("tar={map:itex('tar'),normalMap:itex('tar_n',false),roughness:.95,color:0xfff0de,envMapIntensity:.32}","tar={map:itex('asph'),normalMap:itex('asph_n',false),roughness:.9,color:0x5d6068,envMapIntensity:.36}")
r("ps.getX(i)/2.8,-ps.getZ(i)/2.8)","ps.getX(i)/4.8,-ps.getZ(i)/4.8)");r("envMapIntensity:.45},slab,{color:0xe8dfd0})","envMapIntensity:.32},{map:itex('conc'),normalMap:itex('conc_n',false),color:0xa39c90})")
r("ribbon(big,3.4,slab,1,2.8);ribbon(res,1.4,slab,2,2.8);","ribbon(big,3.4,slab,1,2);ribbon(res,1.4,slab,2,2);");r("ribbon(big,0,tar,6,3.2);","ribbon(big,0,tar,6,4);buildMarks(big);")
i=s.index("  const dash=[];for(const r of big)");j=s.index("\n}\n",i);s=s[:i]+s[j:]
r("map:itex('tar'),normalMap:itex('tar_n',false),color:0xfff0de,polygonOffsetUnits:-4}),.007,.4,3.2)","map:itex('asph'),normalMap:itex('asph_n',false),color:0x5d6068,polygonOffsetUnits:-4}),.007,.4,4)")
r("lay(RING.green,pm({map:tex(c2),color:0xa8ac98,polygonOffsetUnits:-5}),.009,.5,5);","buildGreen(lay,pm);")
r("lay(RING.sand,pm({map:tex(c),color:0xc9bfae,polygonOffsetUnits:-2}),.004,.2,6);","")
# الواجهات: الجدار البعيد يرجع 28 سم خلف الوحدات القريبة
r("const o=st===13?2.4:0,X=nx*o,Y=ny*o;","const MO=MODW[W0],o=st===13?2.4:MO?-.28:0,X=nx*o,Y=ny*o,X1=o>0?X:0,Y1=o>0?Y:0;if(MO&&fl>1)modBays(MO,cx,cy,ax,ay,(bx-ax)/L,(by-ay)/L,nx,ny,bays,L/bays,fl,uo,vo,col);")
r("if(o){const b=bin('pl',cx,cy),c=new T.Color(.62,.58,.5);","if(o>0){const b=bin('pl',cx,cy),c=new T.Color(.62,.58,.5);")
r("wall(cap,cx,cy,ax+X,ay+Y,bx+X,by+Y,h,h+par,","wall(cap,cx,cy,ax+X1,ay+Y1,bx+X1,by+Y1,h,h+par,")
r("if(fl>1&&(old||st===4||st===5)){","if(fl>1&&old){")
# المحيط
r("W=qs?'w1':st%2?'w4':'w5',","W=qs?'w1':['mA','mB','mC'][(st*5+(p[0]|0)%7+70)%3],MO=MODW[W],")
r("else wall(qs?'w1':'pl',cx,cy,ax,ay,bx,by,0,GH,nx,ny,uo,qs?uo+bays/4:L/3,0,qs?.5:GH/3,col,.8);\n      wall(W,cx,cy,ax,ay,bx,by,GH,h,","else{const I=qs?0:-.28;wall(qs?'w1':'mG',cx,cy,ax+nx*I,ay+ny*I,bx+nx*I,by+ny*I,0,GH,nx,ny,uo,uo+bays/4,0,qs?.5:1,col,qs?.8:0);if(!qs){const a=Math.atan2(nx,-ny),gc=[col.r,col.g,col.b];for(let b=0;b<bays;b++){const s=(b+.5)*bw,k=(Math.round(uo*4)+b)%4;FM.add('G'+k,ax+ux*s,ay+uy*s,a,1,ks,0,gc)}}}\n      const I=qs?0:-.28;if(MO)modBays(MO,cx,cy,ax,ay,ux,uy,nx,ny,bays,bw,fl,uo,vo,col);wall(W,cx,cy,ax+nx*I,ay+ny*I,bx+nx*I,by+ny*I,GH,h,")
i=s.index("      if(ex[i]==='2'&&!qs)for(let f=0;f<fl-1;f++)for(let b=(f+i)%2;");j=s.index("\n",i);s=s[:i]+s[j+1:]
# الأشجار القديمة تُستبدل
i=s.index("  // نخيل على الشوارع الكبرى والميدان");j=s.index("  // المدفعان على القاعدة الحجرية")
s=s[:i]+"""  {const pal=[],ne=[];for(let i=0;i<7;i++){const a=i*.9,x=-137+Math.cos(a)*27,y=412+Math.sin(a)*27;if(!blocked(x,y))pal.push([x,0,y,a])}bayPalms(pal);ne.push([...(([x,y])=>[x,0,y])(NW(7,12.9)),1,1.25]);for(const [x,y] of[[-150,424],[-118,430],[-160,398],[-15,-480],[515,8],[548,-30],[-446,-100],[-446,-126],[-414,-124]])if(!blocked(x,y))ne.push([x,0,y,x%6,.95]);plantAll(pal,ne)}
"""+s[j:]
r("bayLamps();buildLamps();","bayLamps();for(let i=0;i<GREEN.lamps.length;i+=3){const x=GREEN.lamps[i]/10,y=GREEN.lamps[i+1]/10;lamps.push([x,0,y,GREEN.lamps[i+2]/10,'lamp1'])}buildLamps();")
r("LOW=false;buildBay();","LOW=false;buildBay();lampPools();");r("buildLabels();flush();","buildLabels();FT.pack();FM.pack();initBlades();flush();")
r("cullV();GI.giC","WIND.value=REDUCED?0:t;{const yw=P.yaw;FT.update(cam.position.x,-cam.position.z,yw);FM.update(cam.position.x,-cam.position.z,yw);stepBlades(P.x,P.y)}cullV();GI.giC")
r("window.__g={mats,","window.__g={zone:(x,y)=>inZone(x,y),FT,FM,get GB(){return GB},mats,")
open('index.html','w').write(s)

s=open('index.html').read()
r("sun:0xffdfb4,si:5.1,lamp:0,ex:.80,bs:.05","sun:0xffe6c8,si:4.9,lamp:0,ex:.74,bs:.05")
open('index.html','w').write(s)

s=open('index.html').read()
r("if(plain)wall(cap,cx,cy,ax,ay,bx,by,0,h+par,nx,ny,0,L/3,0,(h+par)/3,old||sp?col:new T.Color(.74,.66,.52),.8);","if(plain&&MODW[W0]&&fl>1&&L>6){const u=(bx-ax)/L,v=(by-ay)/L;wall(cap,cx,cy,ax,ay,bx,by,0,GH,nx,ny,0,L/3,0,GH/3,col,.8);modBays(MODW[W0],cx,cy,ax,ay,u,v,nx,ny,bays,L/bays,fl,uo,vo,col);wall(W0,cx,cy,ax-nx*.28,ay-ny*.28,bx-nx*.28,by-ny*.28,GH,h,nx,ny,uo,uo+bays/4,vo,vo+(fl-1)/2,col);wall(cap,cx,cy,ax,ay,bx,by,h,h+par,nx,ny,0,L/3,0,par/3,col)}\n      else if(plain)wall(cap,cx,cy,ax,ay,bx,by,0,h+par,nx,ny,0,L/3,0,(h+par)/3,old||sp?col:new T.Color(.74,.66,.52),.8);")
r("pp(RING.green,'#c4cfa8');","pp(RING.green,'#c4cfa8');pp(GREEN.lawn,'#bccb9a');pp(GREEN.path,'#efe4cc');")
r("sky:[.17,.21,.35],sk:.30","sky:[.18,.22,.35],sk:.40")
open('index.html','w').write(s)

s=open('index.html').read()
r("const o={low:LOW,p,","const o={low:LOW,g:GRN,p,")
r("RD=KIT.buildRoads(R_,{blocked,bounds:LIM});","RD=KIT.buildRoads(R_,{blocked:(x,y)=>cell(x,y).some(o=>!o.g&&x>o.x0&&x<o.x1&&y>o.y0&&y<o.y1&&inside(o.p,x,y)),bounds:LIM});{const q={},bad=new Set(),mk=(p,W)=>{for(let s=0;s<=p.length;s+=.7){p.at(s,q);for(const k of[-W,-W/2,0,W/2,W]){const x=q.x+Math.sin(q.a)*k,y=q.y-Math.cos(q.a)*k;for(const o of cell(x,y))if(o.g&&x>o.x0&&x<o.x1&&y>o.y0&&y<o.y1&&inside(o.p,x,y))bad.add(o)}}};for(const l of RD.lanes){mk(l.path,1.5);for(const k of l.next)mk(k.path,2.6)}window.__bad=bad.size;for(const o of bad)dropSolid(o)}")
open('index.html','w').write(s)

# الإشارات والأحاديث والمظلات والسكوتر
s=open('index.html').read()
r("const SCV=[7,10.5];","const SCV=[8.5,13];")
r("if(was!==null&&!!J!==was&&w>8){","if(false){")
r("function startRoads(){",open('rt.js').read()+open('say.js').read()+"function startRoads(){")
r("make:()=>({type:pickCar(),paint:carPaint()})})}","make:()=>({type:pickCar(),paint:carPaint()})});buildSignals()}")
r("'props','front','juffali','bay']","'props','front','juffali','bay','mast']")
r("if(playing||t<3)TR.step(dt,P.x,P.y,near_);","if(playing||t<3){TR.step(dt,P.x,P.y,near_);stepSignals(dt)}if(TK&&(car||sc||Math.hypot(TK.x-P.x,TK.y-P.y)>4.5))endTalk();")
r("near=!car&&dd<1.25;","near=f===TK||!car&&dd<1.25;")
r("<button id=\"tx\"></button></div></div>","<button id=\"tx\"></button></div><div id=\"tc\" hidden></div></div>")
r("#talk #tx{",".tk #acts,.tk #stick{visibility:hidden}#talk [hidden]{display:none}#talk #tc{display:grid;grid-template-columns:1fr 1fr;gap:8px}#talk #tc button{min-height:46px;padding:8px 10px;line-height:1.35;font-size:16px}#talk #tc .bye{background:#dccbad;color:var(--ink)}#talk #tc .bye:nth-child(odd){grid-column:1/-1}#talk #tx{")
r("function panel(t,s,ok,fn,no){","function panel(t,s,ok,fn,no){endTalk();")
r("else if(carNear()){k='in';l='اركب'}","else{const c=carNear(),f=sc?null:folkNear();if(f&&(!c||Math.hypot(f.x-P.x,f.y-P.y)<Math.hypot(c[0].x-P.x,c[0].y-P.y)-1.2)){k='chat';l='تحدّث'}else if(c){k='in';l='اركب'}}")
r("if(actK==='talk')talk();","if(actK==='talk')talk();else if(actK==='chat')chat(folkNear());")
r("X,Y,Math.atan2(nx,-ny),.3)}\n    if(rnd()<.42)","X,Y,Math.atan2(nx,-ny),.3),folk[folk.length-1].shop=i}\n    if(rnd()<.42)")
i=s.index("instanced(merge([[g,'#ffffff'],[v,'#e4e4e4'],[cyl(.022");j=s.index("for(const q of aw)if(inGold",i)
s=s[:i]+"shopAwnings(tex(c));for(const q of aw)if(!inGold(q[0],q[2]))rnd();"+s[j:]
r(" const seen=new Set();scene.traverse("," giHook()}\nconst seenM=new Set();function giHook(){const seen=seenM;scene.traverse(");r("fixSpots();startRoads();","fixSpots();startRoads();giHook();")
r("window.__g={","window.__g={MAST,folkNear,chat,get TK(){return TK},endTalk,shopAw:()=>window.__aw,ACT,")
open('index.html','w').write(s)

# الكشكات
s=open('index.html').read()
r("let hero,acX=1e9",'let hero,acX=1e9') if "let hero,acX=1e9" in s else None
r("function startRoads(){",open('ksk.js').read()+"function startRoads(){")
r("'juffali','bay','mast']","'juffali','bay','mast','kiosk']")
r("pp.push('cat');","pp.push('cat');ims.push('p_vend.webp');")
r("nasifMat();initFields();","PPL.vend=PPL.bare;IMG.p_vend_n=IMG.p_bare_n;nasifMat();initFields();")
r("buildStreetLife();LOW=false;","buildStreetLife();placeKiosks();LOW=false;")
r("CREW[k]=person(k,CAP);","CREW[k]=person(k,CAP);CREW.vend=person('vend',12);")
r("  // حلقات حديث\n","  kioskFolk(still);\n  // حلقات حديث\n")
r("  stepCats(dt,t);for(const k in CREW)","  stepCats(dt,t);kioskStepQ=1;for(const k in CREW)")
r("c.an.needsUpdate=true}\n  // شخصية","c.an.needsUpdate=true}kioskStep(t);\n  // شخصية")
s=s.replace("kioskStepQ=1;","")
r("const WARES=[","const WARES=[") if 0 else None
r("'الأحذية الشرقية'],\nWSAY=[","'الأحذية الشرقية','البليلة والعصيرات','البطاطس','الكبدة'],\nWSAY=[")
r("'جرّبها وامش خطوتين، المقاس أهم من الشكل.']];","'جرّبها وامش خطوتين، المقاس أهم من الشكل.'],['بليلة بالخل والكمون والحمر، وعندي تمر هندي وسوبيا باردين.','البليلة توها طالعة من القدر، شوف البخار! أزيد لك حمر؟','بعد البليلة خذ كاس تمر هندي، يبرّد على القلب.'],['بطاطس مقرمشة، عادي وجبنة وحار. إيش تحب؟','أقليها قدامك، ما أقدّم إلا الحار من المقلاة.','الجبنة مع الشطة، هذي طلب أهل الحارة.'],['كبدة على الصاج بالفلفل والطماطم، في صامولي حار.','الكبدة مقطعة صغار، تستوي بسرعة وتطلع طرية.','حط عليها ليمون وشوية شطة، وادع لي بعدها.']];")
r("function ware(f){","""function ware(f){if(f.shop>7){const it=[['بليلة','تمر هندي'],['بطاطس عادي','بطاطس بالجبنة والشطة'],['صامولي كبدة','صحن كبدة حار']][f.shop-8],e=['تفضل، بالعافية! حط الخل والكمون على كيفك.','تفضل، بالعافية! انتبه حارة.','تفضل، بالعافية! خذ معها ليمون.'][f.shop-8],d=it[1]==='تمر هندي'?'تفضل بارد، بالعافية على قلبك.':e;sayBox(f.nm,fresh(f,'w',WSAY[f.shop]),[['هات '+it[0],()=>home(f,e)],['هات '+it[1],()=>home(f,d)],['إيش تنصحني؟',()=>ware(f)],['بعدين إن شاء الله',()=>home(f,'حياك أي وقت.')]]);return}""")
r("let TK=null,tkS=null;","let TK=null,tkS=null;const VND=['عم سعيد','عبده','مرزوق','عثمان','جابر','مبروك'];")
r("f.nm||pick(WHO[f.k]||WHO.bare)","f.nm||pick(f.k==='vend'?VND:WHO[f.k]||WHO.bare)")
r("window.__g={MAST,","window.__g={KSK,MAST,")
open('index.html','w').write(s)

# البوابتان والمتحف
s=open('index.html').read()
r("function buildGates(){",open('mus.js').read()+"function buildGates(){")
r("for(const l of WORLD.lm.filter(l=>l.w)){const a=l.a*PI/180,","for(const l of WORLD.lm.filter(l=>l.w)){if(l.n!=='باب جديد'){stoneGate(l);continue}const a=l.a*PI/180,")
r("'bay','mast','kiosk']","'bay','mast','kiosk','gate','ittihad']")
r("const g=(Math.round(go*8)+b)%8,c0=(b+.5)*bw,uf=s=>go+s/bw/8;houseBay(","if(museBay(cx,cy,ax,ay,ux,uy,nx,ny,b,bw,bays,go))continue;const g=(Math.round(go*8)+b)%8,c0=(b+.5)*bw,uf=s=>go+s/bw/8;houseBay(")
r("placeKiosks();LOW=false;","placeKiosks();LOW=false;buildMuseum();")
r("  kioskFolk(still);","  kioskFolk(still);if(MUS){const n=folk.length;still('casual',...MUS.W(1.35,1.9),Math.atan2(-MUS.W(1,0)[0]+MUS.W(0,0)[0],MUS.W(1,0)[1]-MUS.W(0,0)[1]),.4);folk[n].mus=1;still('red',...MUS.W(-1.0,4.2),MUS.ry,.3);still('boy',...MUS.W(-.3,4.3),MUS.ry,.3)}")
r("function home(f,s){const o=[];","function home(f,s){const o=[];if(f.mus)o.push(['احكِ لي عن المتحف',()=>home(f,fresh(f,'m',MUSAY))]);")
r("window.__g={","window.__g={get MUS(){return MUS},")
open('index.html','w').write(s)

# الفلاح والمقبرتان
s=open('index.html').read()
r("function buildGates(){",open('fal.js').read()+"function buildGates(){")
r("'gate','ittihad']","'gate','ittihad','falah']")
r("nasifMat();initFields();buildGround();","nasifMat();initFields();clearSites();buildGround();")
r("buildGates();buildMinarets();","buildGates();buildSites();buildMinarets();")
i=s.index("  const C=WORLD.cem;addSolid(C);const w=new T.Color(.96");j=s.index("\n",i);s=s[:i]+s[j+1:]
open('index.html','w').write(s)

# المحمل
s=open('index.html').read()
r("function buildGates(){",open('mah.js').read()+"function buildGates(){")
r("'ittihad','falah']","'ittihad','falah','mahmal']")
r("CURB=-1;for(const [p,fl,st,ex,nm] of WORLD.b){CURB++;","CURB=-1;for(const [p,flo,st,ex,nm] of WORLD.b){CURB++;const fl=CURB===266||CURB===207?1:flo;")
i=s.index("  boxTo('pink',-399,-187,8.6,24,7,5");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("buildSites();buildMinarets();","buildSites();buildMahmal();buildMinarets();")
open('index.html','w').write(s)

# جامع الناغي
s=open('index.html').read()
r("function buildMahmal(){",open('nag.js').read()+"function buildMahmal(){")
r("LMSKIP=new Set([195,196,199,271])","LMSKIP=new Set([195,196,199,271,1556,1563])")
r("clearSites();buildGround();","clearSites();clearNaghi();buildGround();")
r("buildSites();buildMahmal();","buildSites();buildMahmal();buildNaghi();")
open('index.html','w').write(s)

# البيك
s=open('index.html').read()
r("const PLC=[","const PLC=[['r','البيك',21.48074,39.182995],")
r("t=clamp((x-p[e])*ux+(y-p[e+1])*uy,Math.min(L/2,2.45),L-Math.min(L/2,2.45))","mg=Math.min(L/2,n==='البيك'?7.6:2.45),t=clamp((x-p[e])*ux+(y-p[e+1])*uy,mg,L-mg)")
r("FRN[k].push([X,0,Y,a,kx]);","FRN[k].push([X,0,Y,a,kx]);if(n==='البيك'){for(const s of[-4.8,4.8]){LOW=true;rectSolid(X+ux*s+nx*.5,Y+uy*s+ny*.5,4.7,1,a);LOW=false;FRN[k].push([X+ux*s,0,Y+uy*s,a,1]);LX.push([X+ux*s+nx*1.8,Y+uy*s+ny*1.8,2.6,3.2])}boxTo('pl',X+nx*.14,Y+ny*.14,4.5,9.2,.28,1.7,a,new T.Color('#7a1f18'));led('البيك',X+nx*.34,Y+ny*.34,5.36,9,a,{c:'#ffe9c0',d:.9});LX.push([X+nx*2.6,Y+ny*2.6,4.6,3.6])}")
open('index.html','w').write(s)

# برحة قزاز
s=open('index.html').read()
r("function buildMahmal(){",open('barha.js').read()+"function buildMahmal(){")
r("'falah','mahmal']","'falah','mahmal','qazzaz']")
r("clearSites();clearNaghi();","clearSites();clearNaghi();clearBarha();")
r("buildMahmal();buildNaghi();","buildMahmal();buildNaghi();buildBarha();")
r("['','',44,[-430,-113,-429.9,-113]],","")
r("['','',14,[-500,-118,-440,-114]]","['','',27.4,[-521,-117.3,-418,-117.3]]")
r("[-430,-113,20],","")
r("[-446,-100],[-446,-126],[-414,-124]","[-409,-124]")
r("['مركز قزاز',6.0,12]","['مركز الفيصلية',6.0,12]")
r("if(Math.hypot(P.x+430,P.y+113)<24)return 'برحة قزاز';","if(inBrh(P.x,P.y))return 'برحة قزاز';")
r("  kioskFolk(still);","  kioskFolk(still);barhaFolk(still);")
open('index.html','w').write(s)

# الدخول والوقت والمهمات
s=open('index.html').read()
r("/* كل خطوة */",open('life.js').read()+open('inside.js').read()+"/* كل خطوة */")
r("return [clamp(x,LIM.x0,LIM.x1),clamp(y,LIM.y0,LIM.y1)]}","return INS?[x,y]:[clamp(x,LIM.x0,LIM.x1),clamp(y,LIM.y0,LIM.y1)]}")
r("function whereAmI(){let b=null;","function whereAmI(){let b=null;if(INS)return ROOMS[INS.k].n;")
r("Math.abs(f.y-acY)<76)ACT.push(f)}","Math.abs(f.y-acY)<76)if(!hideF(f))ACT.push(f)}")
r("barhaFolk(still);","barhaFolk(still);roomFolk(still);ramFolk(still);")
r("const state=()=>({x:P.x,y:P.y,yaw:P.yaw,","const state=()=>({x:INS?INS.x:P.x,y:INS?INS.y:P.y,yaw:P.yaw,life:lifeSave(),")
r("if(s.night)light(+s.night%3);MS.load(s.ms)}","if(s.night)light(+s.night%3);MS.load(s.ms);lifeLoad(s.life||{h:[9,17.6,20.5][+s.night%3||0]})}")
r("if(saved)restore(saved);else{","if(saved)restore(saved);else{MS.points=50;")
r("()=>light((isNight+1)%3)","()=>{if(!INS)setHour([17.6,20.5,9][isNight])}")
r("function scoot(off){","function scoot(off){if(INS&&!sc)return;")
r("function openMap(){if(!playing)return;","function openMap(){if(!playing)return;if(INS){toast('اخرج من المكان أولًا');return}")
r("ctxT=.2;trimRoute();","ctxT=.2;if(!INS)trimRoute();")
r("if(MS.now)reroute();\n","if(MS.now&&!INS)reroute();\n")
r("let k='',l='';if(car){","let k='',l='';const dr=nearDoor();if(car){")
r("k='chat';l='تحدّث'}else if(c){k='in';l='اركب'}}","k='chat';l='تحدّث'}else if(dr){k=INS?'exit':'door';l=INS?'اخرج':ROOMS[dr].in}else if(c){k='in';l='اركب'}}")
r("if(k!==actK){actK=k;$('bAct').textContent=l}","if(k!==actK||l!==$('bAct').textContent){actK=k;$('bAct').textContent=l}")
r("function act(){if(!$('talk').hidden)return;","function act(){if(!$('talk').hidden)return;if(actK==='door')return enter(nearDoor());if(actK==='exit')return exitRoom();")
r("function play(dt,t){","function play(dt,t){if(playing)dayStep(dt);")
r("if(e==='step'){thudOk();reroute(true)}","if(e==='step'){thudOk();reroute(true);storyStep(w)}")
r("  MS=new KIT.Missions(MI,","  storyMis();roomDoors();buildFans();MS=new KIT.Missions(MI,")
s=s.replace(" نقطة، ورصيدك "," ريال، ورصيدك ")
r("['نزّل شوي',()=>{const h=Math.round(p*.17)*5;home(f,rnd()<.65?'عشانك بـ'+num(h)+'، وما أقدر أنزل بعدها.':'والله ما يوفي معي. خذها وادع لي.')}],['سعر طيب، أمرّك وأنا راجع',()=>home(f,'أحجزها لك. المحل ما هو رايح مكان.')]","['آخذ واحدة',()=>buy(f,p)],...(FOODS.has(f.shop)?[]:[['نزّل شوي',()=>{const h=Math.max(5,Math.round(p*.17)*5);if(rnd()<.65&&h<p){f.pr=h;sayBox(f.nm,'عشانك بـ'+num(h)+'، وما أقدر أنزل بعدها.',[['تم، آخذها',()=>buy(f,h)],['أفكر فيها',()=>home(f,'على راحتك.')]])}else sayBox(f.nm,'والله ما يوفي معي. هذا آخر سعر.',[['طيب، آخذها',()=>buy(f,p)],['أفكر فيها',()=>home(f,'على راحتك.')]])}]])")
r("const p=f.pr=f.pr||(R(4,18)|0)*5;","const p=priceOf(f);")
r("function home(f,s){const o=[];","function home(f,s){const o=[];if(f.guide)o.push(['احكِ لي عن البيت',()=>home(f,fresh(f,'n',['بُني هذا البيت في أواخر القرن التاسع عشر، وهو أشهر بيوت البلد.','الشجرة التي أمام البيت نيم قديمة، والناس تعرف البيت بها.','الروشان يدخّل الهوا ويحفظ الخصوصية: تشوف الشارع وما أحد يشوفك.']))]);")
r("$('ct').textContent=l.t;","$('ct').textContent=l.t;$('cq').hidden=QDONE.has(l.n)||!QZ.some(q=>q[0]===l.n);$('cq').dataset.n=l.n;")
r("}$('mis').hidden=false}","}openOpt();$('mis').hidden=false}")
r('<h2>المهمات</h2><div id="ml">','<div id="mo"></div><h2>المهمات</h2><div id="ml">')
r('<button id="bMis">مهمات</button>','<button id="bCam">صوّر</button>\n  <button id="bMis">القائمة</button>')
r('<button id="cx">','<button id="cq" hidden>سؤال البطاقة</button><button id="cx">')
r('<small id="ws"></small></div>','<small id="ws"></small><small id="clk"></small></div>')
r('<div class="ui" id="mis"','<div id="fade"></div><div class="ui" id="alb" hidden role="dialog" aria-label="ألبومي"><h2>ألبومي</h2><div></div><button id="albx">إغلاق</button></div>\n<div class="ui" id="mis"')
r("#mis h2{","#fade{position:fixed;inset:0;background:#120c08;opacity:0;pointer-events:none;transition:opacity .24s;z-index:9}#fade.on{opacity:1}#fade.fl{opacity:.75;background:#fff;transition:none}#clk{display:block}#mo{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-bottom:14px}#mo button{padding:9px 6px;font-size:15px;background:#dccbad;color:var(--ink)}#mo button[aria-pressed=true]{background:#1f7a6b;color:#fff}#alb{left:12px;right:12px;top:calc(140px + env(safe-area-inset-top));max-width:440px;max-height:64vh;overflow:auto;margin-inline:auto;background:var(--stone);color:var(--ink);border-radius:14px;padding:16px;z-index:14;touch-action:pan-y}#alb>div{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0 12px}#alb figure{margin:0}#alb img{width:100%;border-radius:8px;display:block}#alb figcaption{font-size:13px}\n#mis h2{")
r("window.__g={","window.__g={ACT_:()=>{acX=1e9;refreshFolk();return ACT},home_:f=>{endTalk();TK=f;f.nm='بائع';home(f,'')},frame_:ms=>frame(ms),jumpIn:(x,y)=>{P.x=ROOMS[INS.k].o[0]+x;P.y=ROOMS[INS.k].o[1]+y;P.yaw=0;HA.yaw=PI;SM.x=P.x;SM.y=P.y},ROOMS,DAY,BAG,QDONE,enter,exitRoom,buy,quiz,shoot,setHour,get INS(){return INS},get PRAY(){return PRAY},get ALB(){return ALB},BOOTH,")
r("requestAnimationFrame(frame);const raw","requestAnimationFrame(frame);if(SNAP&&playing){tick(0.0001,ms/1000);snapNow()}const raw")
i=s.index("  {const pr=[[5.2,0],[5.5,.35]");j=s.index("\n",i);s=s[:i]+s[j+1:]
open('index.html','w').write(s)
s=open('index.html').read()
r("['صامولي كبدة','صحن كبدة حار']][f.shop-8]","['صامولي كبدة','صحن كبدة حار'],['وجبة دجاج مقرمش','ساندويتش دجاج']][f.shop-8],PR=[[8,5],[6,8],[10,15],[20,10]][f.shop-8]")
r("'تفضل، بالعافية! خذ معها ليمون.'][f.shop-8]","'تفضل، بالعافية! خذ معها ليمون.','تفضل، بالعافية! الطاولات فاضية، خذ راحتك.'][f.shop-8]")
r("[['هات '+it[0],()=>home(f,e)],['هات '+it[1],()=>home(f,d)]","[['هات '+it[0]+' بـ'+num(PR[0]),()=>eatBuy(f,PR[0],e)],['هات '+it[1]+' بـ'+num(PR[1]),()=>eatBuy(f,PR[1],d)]")
r("const priceOf=","function eatBuy(f,p,s){if(DAY.ram&&DAY.h>5&&DAY.h<17.75)return home(f,'الأكل بعد أذان المغرب إن شاء الله. رمضان كريم.');if(MS.points<p)return home(f,'رصيدك '+num(MS.points)+' ريال، والسعر '+num(p)+'. كمّل مهمة وارجع لي.');MS.points-=p;thudOk();home(f,s+' باقي معك '+num(MS.points)+' ريال.');sv=24}\nconst priceOf=")
open('index.html','w').write(s)

# التوقيع في شاشة البداية
s=open('index.html').read()
r('  <button id="go">','  <div id="by"><span>تصميم فهد الشيخي</span><a href="https://wa.me/966509230447" target="_blank" rel="noopener" aria-label="تواصل عبر واتساب"><svg viewBox="0 0 24 24" width="26" height="26" fill="#fff" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.98L2.1 22l5.16-1.36A9.93 9.93 0 1 0 12.04 2zm0 1.8a8.12 8.12 0 1 1-4.3 15l-.3-.18-3.06.8.82-2.98-.2-.31A8.12 8.12 0 0 1 12.04 3.8zM8.6 7.33c-.2 0-.5.07-.77.36-.26.28-1 .98-1 2.4 0 1.4 1.03 2.77 1.17 2.96.15.19 2 3.18 4.93 4.33 2.44.96 2.93.77 3.46.72.53-.05 1.7-.7 1.95-1.37.24-.68.24-1.26.17-1.38-.08-.12-.27-.19-.56-.33-.29-.15-1.7-.84-1.97-.94-.26-.1-.45-.14-.64.15-.2.28-.74.93-.9 1.12-.17.2-.34.22-.63.07-.29-.14-1.21-.45-2.3-1.42-.86-.76-1.43-1.7-1.6-1.99-.17-.29-.02-.44.13-.59.13-.13.29-.33.43-.5.14-.17.19-.29.28-.48.1-.2.05-.36-.02-.5-.07-.15-.63-1.55-.88-2.12-.23-.55-.46-.48-.64-.48z"/></svg></a></div>\n  <button id="go">')
r("#start p{","#by{display:flex;align-items:center;gap:12px;margin:0 0 14px;font:400 23px Lalezar,Tahoma,sans-serif}#by a{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#1fa855;flex:none}#by a:focus-visible{outline:3px solid #fff;outline-offset:2px}\n#start p{")
open('index.html','w').write(s)

# بطاقات المعالم بلمسة بدل ظهورها وحدها، والخيارات أسفل شاشة الجوال
r("if(car||MS.now)continue;if(sc){toast('زرت '+l.n);continue}$('cl').href=","$('cl').href=")
r("if(!seenL.has(l.n)&&(car||MS.now))toast('زرت '+l.n);seenL.add(l.n);","if(!seenL.has(l.n))toast('زرت '+l.n);seenL.add(l.n);")
r("$('card').hidden=false;setTimeout(()=>{if(carded===l)$('card').hidden=true},9000);return}}if(carded&&Math.hypot(P.x-carded.s[0],P.y-carded.s[1])>14){carded=null;$('card').hidden=true}}","$('bInf').hidden=!!car;return}}if(carded&&Math.hypot(P.x-carded.s[0],P.y-carded.s[1])>14){carded=null;$('card').hidden=true;$('bInf').hidden=true}}\n$('bInf').onclick=()=>{$('card').hidden=!$('card').hidden};")
r("function setMode(){const d=!!car;","function setMode(){const d=!!car;$('bInf').hidden=true;carded=null;")
s=s.replace("$('mini').hidden=true;$('card').hidden=true;","$('mini').hidden=true;$('bInf').hidden=true;$('card').hidden=true;",1)
r('  <button id="bAct" hidden></button>\n  <button id="bAuto" aria-pressed="false" hidden>امشِ بي</button>\n','  <div id="ax"><button id="bAct" hidden></button><button id="bInf" hidden>عن المكان</button><button id="bAuto" aria-pressed="false" hidden>امشِ بي</button></div><div id="ab">\n')
r('  <button id="bMis">القائمة</button>\n</div>','  <button id="bMis">القائمة</button>\n</div></div>')
r('>أكمل المشي</button>','>إغلاق</button>')
r("</style>\n</head>","""#ax,#ab{display:contents}#bInf{background:var(--door)}
@media all{#acts,.drv #acts{top:auto;left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom));display:flex;flex-direction:column;gap:8px;align-items:stretch;pointer-events:none}#acts button{pointer-events:auto}
#ax{display:flex;gap:8px;justify-content:flex-start}#ab{display:flex;gap:4px;padding:4px;border-radius:14px;background:var(--wood)}#ab button{flex:1 1 0;min-width:0;min-height:48px;padding:0 2px;border-radius:10px;font-size:13.5px;white-space:nowrap}#ax button{min-height:48px}
#bRun{order:1}#bSc{order:2}#bCam{order:3}#bView{order:4}#bNight{order:5}#bMis{order:6}
#stick{bottom:calc(140px + env(safe-area-inset-bottom))}#ped,.drv #ped{bottom:calc(80px + env(safe-area-inset-bottom))}
#card,#mis,#alb{left:8px;right:8px;z-index:14;top:auto;bottom:calc(76px + env(safe-area-inset-bottom))}#talk{z-index:15}}
@media(pointer:fine) and (min-width:700px){#acts,.drv #acts{left:0;right:0;margin-inline:auto;width:min(560px,calc(100% - 24px));bottom:14px}#ab button{font-size:15px}#ax{justify-content:center}#card,#mis,#alb,#talk{bottom:84px}.drv #acts{width:min(320px,calc(100% - 24px))}.drv #ped{bottom:14px}}
@media(any-pointer:coarse) and (orientation:portrait){.drv #ax{margin-bottom:116px}}
@media(any-pointer:coarse) and (max-height:460px){#acts,.drv #acts{left:auto;right:12px;width:min(480px,calc(100% - 190px));grid-template-rows:none}#stick{bottom:calc(20px + env(safe-area-inset-bottom))}#mis,#alb{max-height:calc(100vh - 96px)}.drv #ax{margin-bottom:96px}#card{margin-inline:auto 0}}
</style>
</head>""")
r("__g={ACT_:","__g={cam_:cam,POST_:POST,GIC_:GI,ACT_:") if "__g={ACT_:" in s else None
s=s.replace("!matchMedia('(pointer:coarse)').matches","!matchMedia('(any-pointer:coarse)').matches")

# ---------- المباني الشهيرة بوحدات مجسمة ----------
r("'queen','pink','brick','slat','postw'],ims=[]","'queen','mP','mQ','mK','mS','mO','mH','mJ'],ims=[]")
r("9:'queen',10:'pink',11:'brick',12:'postw',13:'slat'}","9:'mQ',10:'mQ',11:'mK',12:'mP',13:'mS'}")
r("for(const k of['w0','w1','w3','mA','mB','mC','mG','slat','postw'])mats[k]=pbr(k);","for(const k of['w0','w1','w3','mA','mB','mC','mG','mP','mQ','mK','mS','mO','mH','mJ'])mats[k]=pbr(k);")
r("mats.pink=pbr('pink',{dt:.25,roughness:.34,envMapIntensity:1.15});mats.brick=pbr('brick',{dt:.25,roughness:.45,envMapIntensity:.8});","")
r("const MODW={mA:'A',mB:'B',mC:'C'};","const MODW={mA:'A',mB:'B',mC:'C',mP:'P',mQ:'Q',mK:'K',mS:'S',mO:'O'},MOD0={P:.46,Q:.5,K:.52,S:.36,O:.2},MODR={P:210,Q:150,K:210,S:180,O:95,H:180,J:180,G:260};")
r("null,58,0,n[0]==='G'?260:420,0,true)","null,58,0,MODR[n[0]]||420,0,true)")
r("plain=e===0||L<2.2||(st===9&&L>15.6);","plain=e===0||L<2.2||(st===9&&L>15.6);const W0=plain&&st===9?'mO':W1;")
r("const old=st<4,W0=WALL[st],","const old=st<4,W1=WALL[st],")
r("wall(W0,cx,cy,ax-nx*.28,ay-ny*.28,bx-nx*.28,by-ny*.28,GH,h,","const D0=MOD0[MODW[W0]]||.28;wall(W0,cx,cy,ax-nx*D0,ay-ny*D0,bx-nx*D0,by-ny*D0,GH,h,")
r("if(gk===W0)wall(W0,cx,cy,ax,ay,bx,by,0,GH,nx,ny,uo,uo+L/16,0,GH/7.2,col,.8);","if(gk===W0){const G=st===12?'H':'J',Z=G==='H'?1:.8,u=(bx-ax)/L,v=(by-ay)/L,lm=WORLD.lm.find(l=>l.n===(st===12?'مبنى البريد':'مؤسسة النقد')),fr=lm&&(lm.s[0]-ax)*nx+(lm.s[1]-ay)*ny>1;wall('m'+G,cx,cy,ax-nx*Z,ay-ny*Z,bx-nx*Z,by-ny*Z,0,GH,nx,ny,uo,uo+bays/4,0,1,col);for(let b=0;b<bays;b++){let k=(Math.round(uo*4)+b)%4;if(!k&&!fr)k=2;if(fr&&b===bays>>1)k=0;FM.add(G+k,ax+u*(b+.5)*L/bays,ay+v*(b+.5)*L/bays,Math.atan2(nx,-ny),1,L/bays/BAY,0,[col.r,col.g,col.b])}}")
r("o=st===13?2.4:MO?-.28:0,","o=st===13?2.4:MO?-(MOD0[MO]||.28):0,")
r("if(MO&&fl>1)modBays(MO,cx,cy,ax,ay,(bx-ax)/L,(by-ay)/L,nx,ny,bays,L/bays,fl,uo,vo,col);\n","if(MO&&fl>1){const e=st===13?2.76:0;modBays(MO,cx,cy,ax+nx*e,ay+ny*e,(bx-ax)/L,(by-ay)/L,nx,ny,bays,L/bays,fl,uo,vo,col)}\n")
r("uo+(sp?L/16:bays/4),vo,vo+(fl-1)/2,st===13?new T.Color(1,.9,.72):col)","uo+(sp&&!MO?L/16:bays/4),vo,vo+(fl-1)/2,col)")
r("boxTo('queen',l.x+Math.sin(-a)*18.2,l.y+Math.cos(a)*18.2,0,11,1.4,19.5,a,new T.Color(.62,.66,.72))","const ex=-Math.sin(a),ey=Math.cos(a),X=l.x+ex*18.2,Y=l.y+ey*18.2;boxTo('pl',X,Y,4.2,11.5,1.4,.35,a,new T.Color(.5,.47,.43));boxTo('pl',X,Y,22.5,11.5,2.2,.5,a,new T.Color(.5,.47,.43));for(let f=0;f<5;f++)for(let b=0;b<3;b++)FM.add('Q'+((f*3+b)%8),X+ex*.75+Math.cos(a)*(b-1)*3.67,Y+ey*.75+Math.sin(a)*(b-1)*3.67,Math.atan2(ex,-ey),1,3.67/4,4.5+f*3.6,[.8,.78,.76]);for(const q of[-1,1])boxTo('pl',X+Math.cos(a)*q*5.65,Y+Math.sin(a)*q*5.65,4.5,.2,2.0,18,a,new T.Color(.5,.47,.43))")

r("if(!k&&!fr)k=2;if(fr&&b===bays>>1)k=0;","if(!k)k=fr?1:2;if(fr&&b===bays>>1)k=0;")
r("map:plate(l.n),transparent:true,depthTest:false,fog:false","map:plate(l.n),transparent:true,depthTest:true,depthWrite:false,fog:false")
# ---------- خامات قريبة مصوّرة: حجر مرجاني وجص وخشب ----------
r("'leaf.png','grain.png');","'leaf.png','grain.png','dCoral.webp','dPlas.webp','dWood.webp','dCloth.webp');")
r("sh.uniforms.gr=DU.gr||(DU.gr={value:itex('grain',false)});","sh.uniforms.gr=DU.gr||(DU.gr={value:itex('grain',false)});for(const k of['dCoral','dPlas','dWood'])sh.uniforms[k]=DU[k]||(DU[k]={value:itex(k,false)});")
r("uniform sampler2D gr;varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF;`","uniform sampler2D gr,dCoral,dPlas,dWood;varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF;`")
r("float M=texture2D(gr,(vWP.xz+vWP.y*.7)*.021,3.)","""float dQ=length(vWP-cameraPosition)+(${amp.toFixed(2)}<.55?99.:0.);
if(an.y<.6&&dQ<${MOB?"20.":"34."}){vec3 dc=diffuseColor.rgb;
#ifdef USE_MAP
dc=mapTexelToLinear(texture2D(map,vUv,4.5)).rgb;
#ifdef USE_COLOR
dc*=vColor.rgb;
#endif
#endif
float mx=max(dc.r,max(dc.g,dc.b)),mn=min(dc.r,min(dc.g,dc.b)),st=(mx-mn)/max(mx,.02),wd=smoothstep(.46,.62,st)*(1.-smoothstep(.32,.60,mx)),sn;
#ifdef USE_MAP
wd*=1.-smoothstep(.17,.27,mx);
#endif
sn=smoothstep(.20,.36,st)*(1.-wd);float fd=1.-smoothstep(${MOB?"9.,20.":"16.,34."},dQ);
vec3 a=texture2D(dCoral,q*.42).xyz,b=texture2D(dPlas,q*.37+.31).xyz,w=texture2D(dWood,q*vec2(1.7,.55)).xyz;float pw=smoothstep(.025,.07,st);vec3 e=(a*sn+b*(1.-sn-wd)+w*wd)-.5;e.x*=sn*1.25+(1.-sn-wd)*.55*pw+wd*1.05;e.yz*=mix(1.,pw,1.-sn-wd);e.yz*=sn*1.6+(1.-sn-wd)*1.15+wd*1.5;dG=dG*(1.-.55*fd)+e*fd*1.15;dF=max(dF,fd);}
float M=texture2D(gr,(vWP.xz+vWP.y*.7)*.021,3.)""")
# ---------- تكيّف العين مع الإضاءة، وتدرج لوني أهدأ ----------
r("  mF=mk(`uniform sampler2D t;uniform vec2 r;","""  mL=mk(`uniform sampler2D t;uniform float k;void main(){float s=0.,w=0.;for(int i=0;i<9;i++)for(int j=0;j<9;j++){vec2 p=(vec2(float(i),float(j))+.5)/9.;vec3 c=min(texture2D(t,p).rgb,vec3(3.));float g=1.2-length(p-.5);s+=log(max(dot(c,vec3(.21,.72,.07)),.004))*g;w+=g;}gl_FragColor=vec4(vec3(exp(s/w)),k);}`,{t:U(null),k:U(1)}),
  mF=mk(`uniform sampler2D t;uniform vec2 r;""")
r("{const am=renderer.shadowMap.autoUpdate;renderer.setRenderTarget(A);renderer.render(scene,cam);","{const am=renderer.shadowMap.autoUpdate;renderer.setRenderTarget(A);renderer.render(scene,cam);{const n=performance.now(),q=POST.lt?Math.min(1,(n-POST.lt)/620):1;POST.lt=n;mL.uniforms.t.value=A.texture;mL.uniforms.k.value=window.__fast?1:q;const ac=renderer.autoClear;renderer.autoClear=false;go(mL,LU);renderer.autoClear=ac;mC.uniforms.lu.value=LU.texture}")
r("L=rt({type:T.UnsignedByteType}),bl=","L=rt({type:T.UnsignedByteType}),LU=new T.WebGLRenderTarget(1,1,{type:T.HalfFloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:false,stencilBuffer:false}),bl=")
r("uniform sampler2D t,ao,b0,b1,b2,b3;uniform float ex,bs,as,se;","uniform sampler2D t,ao,b0,b1,b2,b3,lu;uniform float ex,bs,as,se,am;")
r("vec3(.10,.085,.08),vec3(1.),a),as);","vec3(.20,.17,.155),vec3(1.),a),as);float eA=clamp(pow(.34/max(texture2D(lu,vec2(.5)).x,.008),.70),.66,am);")
r("c*=ex;c=tm(c*.92);","c*=ex*eA;{float l0=dot(c,vec3(.21,.72,.07));c*=1./(1.+max(0.,l0-.62)*.42);}c=tm(c*.90);")
r("{t:U(null),ao:U(null),b0:U(null),","{lu:U(null),am:U(2.3),t:U(null),ao:U(null),b0:U(null),")
s=s.replace("C.ex.value=K.ex;","C.ex.value=K.ex;C.am.value=[3.3,1.6,1.4][n];",1)
r("mL=mk(`uniform sampler2D t;uniform float k;","mL=mk(`uniform sampler2D t;uniform float k;") if 0 else None
r("  let w=0,h=0;POST.C=mC.uniforms;","  mL.transparent=true;let w=0,h=0;POST.C=mC.uniforms;")
# ---------- ظلال أدق قرب اللاعب ----------
r("{left:-62,right:62,top:62,bottom:-62,near:10,far:260}","{left:-46,right:46,top:46,bottom:-46,near:10,far:260}")
r("smoothstep(44.,58.,distance(gW.xz,giC.xz))","smoothstep(32.,43.,distance(gW.xz,giC.xz))")
# ---------- الناس: بشرة وقماش وتنوع ألوان ----------
r("#include <common>\\nvarying float vAO;').replace('#include <map_fragment>','#include <map_fragment>\\ndiffuseColor.rgb*=mix(.40,1.08,vAO);')","""#include <common>\\nvarying float vAO;varying float vId;varying vec3 vPS;uniform sampler2D dCloth;float skM,clM;float hs(float n){return fract(sin(n*12.9898)*43758.5453);}').replace('#include <map_fragment>',`#include <map_fragment>
{vec3 c=diffuseColor.rgb;float pI=floor(vId+.5);float mx=max(c.r,max(c.g,c.b)),mn=min(c.r,min(c.g,c.b)),st=(mx-mn)/max(mx,.01);skM=smoothstep(.30,.46,st)*(1.-smoothstep(.78,.90,st))*smoothstep(.035,.09,mx)*step(c.b,c.g*1.02)*smoothstep(1.08,1.3,c.r/max(c.g,.01))*(1.-smoothstep(3.4,4.6,c.r/max(c.g,.01)));clM=1.-skM;
float wh=smoothstep(.42,.60,mn)*(1.-smoothstep(.10,.22,st));vec3 tw=mix(vec3(.93,.925,.91),mix(vec3(.90,.86,.77),vec3(.86,.89,.92),step(.62,hs(pI+3.))),step(.45,hs(pI+1.)));c=mix(c,c*tw*.94,wh*step(.5,pI));
float dy=step(.5,pI)*clM*(1.-wh)*smoothstep(.05,.10,mx)*PP_TINT*(1.-smoothstep(PP_NECK,PP_NECK+.012,vPS.y));vec3 tn=.62+.76*vec3(hs(pI+5.),hs(pI+7.),hs(pI+9.));c=mix(c,dot(c,vec3(.33))*tn*1.05,dy*.62);diffuseColor.rgb=c;}
diffuseColor.rgb*=mix(.46,1.08,vAO);`)""")
r("""varying float vAO;varying vec3 vPP;uniform highp sampler2D tp;""","""varying float vAO;varying float vId;varying vec3 vPS;varying vec3 vPP;uniform highp sampler2D tp;""")
r("""#ifndef DP
vAO=nq.a;
#endif""","""#ifndef DP
vAO=nq.a;vId=pid;
#endif""")

r("uniform highp sampler2D tp;uniform highp sampler2D tn;attribute vec4 anim;","uniform highp sampler2D tp;uniform highp sampler2D tn;attribute vec4 anim;attribute float pid;") if s.count("uniform highp sampler2D tp;uniform highp sampler2D tn;attribute vec4 anim;")==1 else None
a=s.index('function person(');b=s.index('function petBody(') if s.index('function petBody(')>a else s.index('const folk=[]')
seg=s[a:b];n0=len(seg)
def R(x,y,c=1):
    global seg
    assert seg.count(x)>=1,(x,seg.count(x));seg=seg.replace(x,y,c)
if 'attribute float pid;' not in seg:R("attribute vec4 anim;","attribute vec4 anim;attribute float pid;")
R("g.setAttribute('anim',an);","g.setAttribute('anim',an);const pi=new T.InstancedBufferAttribute(new Float32Array(cap),1);pi.setUsage(T.DynamicDrawUsage);g.setAttribute('pid',pi);")
R("return {m,an,rg,","return {m,an,pi,rg,")
seg=seg.replace("PP_NECK","${(/girl|taupe/.test(k)?2:d.h*.832).toFixed(3)}")
R("PP_TINT","${/casual|work|boy|girl|taupe|hood/.test(k)?'1.':'0.'}")
R("mat.onBeforeCompile=sh=>{patch(sh);","mat.onBeforeCompile=sh=>{patch(sh);sh.uniforms.dCloth=DU.dCloth||(DU.dCloth={value:itex('dCloth',false)});")
R("mapN.xy*=normalScale;'))","mapN.xy*=normalScale;{float cf=1.-smoothstep(1.2,5.5,length(vViewPosition));if(cf>.0){vec2 cn=texture2D(dCloth,vUv*vec2(46.)).yz-.5;mapN.xy+=cn*4.2*cf*clM;vec2 pn=texture2D(dCloth,vUv*vec2(21.)).zy-.5;mapN.xy+=pn*1.6*cf*skM;}}')).replace('#include <lights_fragment_end>',`#include <lights_fragment_end>\n#if NUM_DIR_LIGHTS > 0\n{vec3 sN=geometry.normal,sL=directionalLights[0].direction;float nl=dot(sN,sL),wr=clamp((nl+.42)/1.42,0.,1.);wr=wr*wr-max(0.,nl)*.55;reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*vec3(.62,.20,.10)*max(0.,wr)*skM*.34*gA.a;float rm=pow(1.-clamp(dot(sN,geometry.viewDir),0.,1.),3.5);reflectedLight.indirectDiffuse+=diffuseColor.rgb*(irradiance*.32)*rm*(clM*.9+skM*.35);reflectedLight.directSpecular*=mix(1.,.72,clM);}\n#endif`)")
s=s[:a]+seg+s[b:]
s=s.replace("c.an.setXYZW(c.n,f.ph","c.pi.setX(c.n,f.pid||(f.pid=1+(Math.random()*90|0)));c.an.setXYZW(c.n,f.ph").replace("c.an.setXYZW(c.n,0,0,0,(t/c.Ti)%1)","c.pi.setX(c.n,2);c.an.setXYZW(c.n,0,0,0,(t/c.Ti)%1)").replace("c.m.instanceMatrix.needsUpdate=true;c.an.needsUpdate=true}","c.m.instanceMatrix.needsUpdate=true;c.an.needsUpdate=c.pi.needsUpdate=true}")

r("irradiance=PI*(giSky*gE.x*max(.12,1.+gn)","irradiance=PI*((giSky*gE.x*.95+giSky*vec3(1.12,1.,.80)*.055)*max(.30,1.+gn)")
r("#include <begin_vertex>',`#ifndef DP\nvAO=nq.a;vId=pid;\n#endif","#include <begin_vertex>',`#ifndef DP\nvAO=nq.a;vId=pid;\n#endif")if 0 else None
a=s.index('function person(');b=s.index('function petBody(')
seg=s[a:b]
k="transformed=mix(transformed,sP(WR),anim.z);':''}`)};";assert k in seg
seg=seg.replace(k,"transformed=mix(transformed,sP(WR),anim.z);':''}\n#ifndef DP\nvPS=transformed;\n#endif`)};",1)
k="mapN.xy+=pn*1.6*cf*skM;}}'))";assert k in seg
seg=seg.replace(k,"mapN.xy+=pn*1.6*cf*skM;}}')+`\n{float fy=vPS.y,fd=${/hero|red|white|old|bare|abaya|niqab/.test(k)?'1.':'0.'}*clM*(1.-smoothstep(9.,20.,length(vViewPosition)))*smoothstep(.06,.2,fy)*(1.-smoothstep(1.18,1.42,fy));if(fd>.01){float fa=atan(vPS.x,vPS.z),pj=floor(vId+.5);float fh=sin(fa*7.+sin(fy*2.3+pj)*1.7+pj)*.5+sin(fa*13.+fy*2.6-pj*2.)*.30+sin(fa*21.-fy*4.3+pj)*.16;fh=fh*(1.-abs(fh)*.35);float am=mix(.006,.021,1.-smoothstep(.25,1.25,fy))*fd;vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),ga1=cross(sy,normal),ga2=cross(normal,sx);float dt=dot(sx,ga1);vec3 gd=sign(dt)*(dFdx(fh)*ga1+dFdy(fh)*ga2)*am;normal=normalize(abs(dt)*normal-gd);float cr=clamp((fh+0.8)/0.9,0.0,1.0);diffuseColor.rgb*=1.0-0.24*fd*(1.0-cr);}}`)",1)
s=s[:a]+seg+s[b:]

# ---------- شبابيك وأبواب ورواشين مجسمة للبيوت وبيت نصيف ----------
r("J:180,G:260};","J:180,G:260,V:62,W:55,D:60,R:58,N:85};const SMP={};function smp(k,u,v,w=.10,h=.12){const q=k+u.toFixed(3)+v.toFixed(3);if(SMP[q])return SMP[q];const i=IMG[k],[c,g]=cv(8,8);g.drawImage(i,(u-w/2)*i.width,(v-h/2)*i.height,w*i.width,h*i.height,0,0,8,8);const d=g.getImageData(0,0,8,8).data,o=[0,0,0];for(let n=0;n<256;n+=4)for(let e=0;e<3;e++)o[e]+=Math.pow(d[n+e]/255,2.2)/64;return SMP[q]=o.map(x=>Math.min(1,x*1.55))}")
r("houseBay(cx,cy,ax,ay,ux,uy,nx,ny,b,bw,go,ks,!(g%2),[col.r*.84,col.g*.84,col.b*.84]);","houseBay(cx,cy,ax,ay,ux,uy,nx,ny,b,bw,go,ks,!(g%2),[col.r*.84,col.g*.84,col.b*.84]);if(!nas){const T3=smp('g0',(g+.5)/8,g%2?.55:.78,.03,.18);FM.add(g%2?'W'+(b*3+i)%2:'D'+(b+i)%2,ax+ux*c0,ay+uy*c0,Math.atan2(nx,-ny),1,ks,0,T3)}")
r("if(taken.has((f+1)*100+b))continue;relief(W0,cx,cy,ax,ay,ux,uy,nx,ny,c0-.60*ks","if(taken.has((f+1)*100+b))continue;if(!nas){const rw=(f+Math.round(vo*2))%2,cl=(Math.round(uo*4)+b)%4;FM.add('V'+(f*5+b*3+i)%3,ax+ux*c0,ay+uy*c0,Math.atan2(nx,-ny),1,ks,z,smp(W0,(cl+.5)/4,1-(rw+.36)/2,.06,.05))}relief(W0,cx,cy,ax,ay,ux,uy,nx,ny,c0-.60*ks")
r("c.setRGB(k,k*R(.95,1),k*R(.88,1))}return true};","c.setRGB(k,k*R(.95,1),k*R(.88,1))}const s_=Math.sin(it[3]),c_=Math.cos(it[3]);FM.add('R0',it[0]+s_*.803*1,it[2]-c_*.803,it[3],1,it[4],it[1],[.245*c.r,.125*c.g,.070*c.b]);return true};")
a=s.index("for(const h of H){if(front&&h.k==='door')continue;const o=-.19;");
s=s[:a]+"const NF=(F,k,sx,q,o,z,h=1)=>{const p=F.X(q,o,z),n=F.n;FM.add(k,p[0],-p[2],Math.atan2(n[0],n[2]),h,sx,z,[.20,.085,.052])};"+s[a:]
r("pan(F,h.k,h.s-h.w/2-.02,h.s+h.w/2+.02,h.z0,h.z1,o,WH);","pan(F,h.k,h.s-h.w/2-.02,h.s+h.w/2+.02,h.z0,h.z1,o,WH);NF(F,h.k==='door'?'N5':h.k==='win'?'N0':'N1',h.k==='door'?1:h.w,h.s,h.k==='door'?-.02:.03,h.z0,h.k==='door'?1.0:(h.z1-h.z0)/2.85);")
r("pan(FD,'door',.53,2.47,1.12,4.27,-.15,C3(1.12,1,.95));","pan(FD,'door',.53,2.47,1.12,4.27,-.15,C3(1.12,1,.95));NF(FD,'N4',1,1.5,.02,1.13);")
r("pan(F,k,0,L,z0,z1,0,WH);for(const z of[z0+.55","pan(F,k,0,L,z0,z1,0,WH);{const p=F.X(L/2,.01,z0),n=F.n;FM.add(L>2?'N2':'N3',p[0],-p[2],Math.atan2(n[0],n[2]),1,1,z0,[.20,.085,.052])}for(const z of[z0+.55")

# ---------- تحميل أخف: أساس أولًا والبقية أثناء اللعب ----------
import json as _j
a=s.index('async function load(){');b=s.index('const TCACHE={},MOB=')
_l=open('load.js').read().replace('/*BUN*/0',open('bundle.json').read())
s=s[:a]+s[b:]
r("if(MOB&&/^(p_|car_|cat)/.test(k)&&IMG[k].width>=1024&&!IMG[k].half){const i=IMG[k],[c,g]=cv(i.width/2,i.height/2);g.imageSmoothingQuality='high';g.drawImage(i,0,0,c.width,c.height);c.half=1;IMG[k]=c}const t=new T.Texture(IMG[k]);","const t=new T.Texture(IMG[k]);if(LTX.includes(k.replace(/_[ne]$/,'')))(LTS[k]||(LTS[k]=[])).push(t);")
k_="function itex(k,srgb=true,wrap=true){";assert s.count(k_)==1;s=s.replace(k_,"\n"+_l+k_)
r("const b64=s=>Uint8Array","const b64=s=>typeof s==='function'?s():Uint8Array")
r("function lmGeo(D,G,inst){const B=","function lmGeo(D,G,inst){if(!G.p){const g=new T.BufferGeometry();(G.wait||(G.wait=[])).push(g);return g}const B=")
r("g.setIndex(new T.BufferAttribute(B(G.i,G.w?Uint32Array:Uint16Array),1));return g}","g.setIndex(new T.BufferAttribute(B(G.i,G.w?Uint32Array:Uint16Array),1));g.computeBoundingSphere();for(const a in g.attributes)g.attributes[a].onUpload(freeUp);g.index.onUpload(freeUp);return g}")
r("fetch('t/lm_rooms.json').then(r=>{if(!r.ok)throw 0;return r.json()})","get_('lm_rooms.bin')")
r("hero=person('hero',1,true);for(const [k] of KINDS)CREW[k]=person(k,CAP);CREW.vend=person('vend',12);","")
r("for(let i=0;i<4;i++)CATS.push(petBody('cat',16,false,'cat'+i));PPL.cat=null;for(let i=0;i<70;i++)","for(let i=0;i<70;i++)")
r("function stepCats(dt){","function stepCats(dt){if(!CATS.length)return;")
# برنامج رسم واحد لكل الناس بدل برنامج لكل شخص
a=s.index('function person(');b=s.index('function petBody(');seg=s[a:b]
def R2(x,y,n=1):
    global seg
    assert seg.count(x)==n,(x,seg.count(x));seg=seg.replace(x,y)
R2("sh.uniforms.tn={value:tn};","sh.uniforms.tn={value:tn};sh.uniforms.uP={value:new T.Vector4(nw,ni,nr,v)};sh.uniforms.uN={value:/girl|taupe/.test(k)?2:d.h*.832};")
R2("attribute vec4 anim;attribute float pid;\n","attribute vec4 anim;attribute float pid;uniform vec4 uP;\n")
R2("int i=f*${v}+gl_VertexID;","int i=f*int(uP.w)+gl_VertexID;")
R2("#define WW 0.,${nw}.,anim.x","#define WW 0.,uP.x,anim.x");R2("#define WI ${nw}.,${ni}.,anim.w","#define WI uP.x,uP.y,anim.w");R2("#define WR ${nw+ni}.,${nr}.,anim.x","#define WR uP.x+uP.y,uP.z,anim.x");R2("#define RD ${nw+ni+nr}","#define RD int(uP.x+uP.y+uP.z)")
R2("${(/girl|taupe/.test(k)?2:d.h*.832).toFixed(3)}","uN",2)
R2("uniform sampler2D dCloth;float skM,clM;","uniform sampler2D dCloth;uniform float uN;float skM,clM;")
R2("mat.customProgramCacheKey=()=>'p'+k;","mat.customProgramCacheKey=()=>'P'+(nr?1:0)+(/casual|work|boy|girl|taupe|hood/.test(k)?1:0)+(/hero|red|white|old|bare|abaya|niqab/.test(k)?1:0);")
R2("dm.customProgramCacheKey=()=>'d'+k;","dm.customProgramCacheKey=()=>'D'+(nr?1:0);")
s=s[:a]+seg+s[b:]
# البناء على خطوات حتى لا تتجمد الشاشة
r("PPL.vend=PPL.bare;IMG.p_vend_n=IMG.p_bare_n;nasifMat();","PPL.vend=PPL.bare;IMG.p_vend_n=IMG.p_bare_n;return ['نرصف الشوارع…',()=>{nasifMat();")
r("buildGround();buildRingGround();buildHouses();buildRing();buildLandmarks();","buildGround();buildRingGround()},'نبني البيوت…',buildHouses,buildRing,()=>{buildLandmarks();")
r("findPlaces();buildShops();buildGates();buildSites();buildMahmal();buildNaghi();buildBarha();buildMinarets();LOW=true;buildProps();buildStreetLife();placeKiosks();LOW=false;","findPlaces()},'نفتح الدكاكين…',buildShops,()=>{buildGates();buildSites()},()=>{buildMahmal();buildNaghi();buildBarha();buildMinarets()},()=>{LOW=true;buildProps();buildStreetLife();placeKiosks();LOW=false},()=>{")
r("buildScooter();buildPeople();buildLabels();FT.pack();FM.pack();initBlades();flush();giInit();POST.init();","buildScooter()},'ينزل الناس إلى السوق…',()=>{hero=person('hero',1,true);PPL.hero=null},...['red','white','old','bare','abaya'].map(k=>()=>{CREW[k]=person(k,CAP)}),()=>{CREW.vend=person('vend',12);for(const k of LP_)CREW[k]=CREW[ALT_[k]];buildPeople();buildLabels()},'نضيء المكان…',()=>{FT.pack();FM.pack();initBlades()},flush,()=>{giInit();POST.init()}];")
r("function boot(hot){\n  init();","async function boot(hot){\n  const st=init(),nf=st.filter(f=>f.call).length;let dn=0;for(const f of st){if(!f.call){$('hs').textContent=f;continue}await nap(0);const t0=performance.now();f();(window.__bt||(window.__bt=[])).push(Math.round(performance.now()-t0));$('pb').firstElementChild.style.width=80+20*++dn/nf+'%'}await nap(0);")
r("$('hold').hidden=true;$('start').hidden=false;","$('hold').hidden=true;$('start').hidden=false;loadLate();")
r("h?.ready?h.ready(boot):boot(h?.data)}catch(e){$('hs').textContent='تعذر بناء المشهد: '+e.message;throw e}","const no=e=>{$('hs').textContent='تعذر بناء المشهد: '+e.message;throw e};h?.ready?h.ready(x=>boot(x).catch(no)):boot(h?.data).catch(no)}catch(e){$('hs').textContent='تعذر بناء المشهد: '+e.message;throw e}")

# ---------- سماء وبحر ----------
r("n:{value:0},dk:{value:0},hz:","n:{value:0},ct:WIND,dk:{value:0},hz:")if 'const WIND={value:0}' in s.split('const skyM=')[0] else r("n:{value:0},dk:{value:0},hz:","n:{value:0},ct:{value:0},dk:{value:0},hz:")
a=s.index('void main(){vec3 d=normalize(v);float t=pow(');b=s.index('gl_FragColor=linearToOutputTexel(vec4(c,1.));}`});',a)
s=s[:a]+"""uniform float ct;
vec2 cl(vec2 q,float m){float w=fb(q*.7+vec2(4.1,1.7));float f=fb(q+w*.55);return vec2(smoothstep(m,m+.30,f),f);}
void main(){vec3 d=normalize(v);float y=max(d.y,0.),t=pow(y,.42);vec3 c=mix(b,a,t);float s=max(dot(d,sd),0.);
vec3 lo=normalize(vec3(-.93,.055,-.30));float az=max(dot(normalize(d.xz+1e-4),normalize(lo.xz)),-1.)*.5+.5,sl=max(dot(d,lo),0.);
c=mix(c,vec3(.93,.90,.84)*mix(1.,.0,max(n,dk)),(1.-n)*(1.-dk)*.55*exp(-y*9.));
{float w=exp(-y*4.6);vec3 g=mix(hz,vec3(1.35,.42,.16),pow(az,3.)*exp(-y*11.));c=mix(c,g,dk*w*(.18+.82*az*az*az));c=mix(c,vec3(.55,.24,.36),dk*.30*exp(-pow((d.y-.24)*5.,2.))*az);c+=dk*(vec3(1.,.45,.15)*pow(sl,26.)*.55+vec3(1.,.55,.22)*pow(sl,300.)*1.4);float dsk=smoothstep(.99935,.99965,sl);c=mix(c,vec3(5.5,2.3,.75),dk*dsk);}
c+=(1.-n)*(1.-dk)*(vec3(1.,.93,.80)*smoothstep(.99965,.99985,s)*16.+vec3(1.,.90,.72)*pow(s,520.)*2.4+vec3(1.,.86,.62)*pow(s,10.)*.20);
if(n>.5&&d.y>.02){vec2 q=floor(vec2(atan(d.z,d.x)*300.,d.y*340.));float r=h(q+7.);float tw=.65+.35*sin(ct*2.+r*90.);c+=vec3(.9,.95,1.1)*(step(.9982,r)*.55+step(.99975,r)*1.3)*tw*t;float mo=dot(d,sd);vec2 mp=vec2(dot(d,normalize(cross(sd,vec3(0.,1.,0.)))),d.y-sd.y)*46.;c+=vec3(1.,.97,.88)*smoothstep(.99955,.99968,mo)*(1.05-.35*smoothstep(.45,.75,ns(mp*2.3+9.)))*1.5+vec3(.35,.42,.62)*pow(max(mo,0.),90.)*.35;}
if(d.y>.012){vec2 q=d.xz/(d.y+.12);float fd=smoothstep(.012,.16,d.y);vec2 w=vec2(ct*.0042,ct*.0017);
vec2 k=cl(q*vec2(.62,.95)+w+3.,.50);vec3 L=mix(sd,lo,dk);float sh=clamp((fb(q*vec2(.62,.95)+w+3.+normalize(L.xz)*.16+.0)-k.y)*2.6+.42,0.,1.);
vec3 day=mix(vec3(1.55,1.50,1.42),vec3(.60,.67,.79),sh*.85+.25*k.x),eve=mix(vec3(1.9,.72,.34)*(.35+.95*az*az),vec3(.24,.19,.31),sh*.8+.15);vec3 C=mix(day,eve,dk);C=mix(C,vec3(.055,.065,.115)+vec3(.10,.12,.17)*pow(max(dot(d,sd),0.),6.),n);C+=(1.-n)*(1.-dk)*vec3(1.,.92,.75)*pow(s,24.)*(1.-k.x)*.9;
float ci=smoothstep(.46,.86,fb(q*vec2(.34,2.1)+w*2.2+11.))*.34*(1.-k.x);c=mix(c,mix(mix(vec3(1.35),vec3(1.5,.62,.42)*(.3+az),dk),vec3(.09,.10,.16),n),ci*fd*mix(1.,.5,n));c=mix(c,C,k.x*fd*mix(.86,.6,n));}
if(d.y<0.)c=mix(c,vec3(.42,.36,.29)*mix(1.,.08,n),smoothstep(0.,-.12,d.y));
"""+s[b:]
# البحر
a=s.index("const M=new T.MeshStandardMaterial({color:0x143640");b=s.index("lay(RING.water,M,.012,.6,9)}",a)
s=s[:a]+"""const M=new T.MeshStandardMaterial({color:0xffffff,roughness:.09,metalness:.0,envMapIntensity:1.0,normalMap:nm,normalScale:new T.Vector2(1,1),polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-8});nm.anisotropy=aniso;const sdT=seaField();
   M.onBeforeCompile=sh=>{sh.uniforms.wT=WIND;sh.uniforms.sdF={value:sdT};sh.uniforms.ngW=NGHT;sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
uniform float wT,ngW;uniform sampler2D sdF;float wFo,wFar;float wh_(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}float wn_(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(wh_(i),wh_(i+vec2(1,0)),f.x),mix(wh_(i+vec2(0,1)),wh_(i+vec2(1,1)),f.x),f.y);}`).replace('#include <map_fragment>',`{vec2 w=vUv*9.;vec2 u=(w-vec2(-1106.,-546.))/vec2(880.,1500.);float sd_=texture2D(sdF,u).r*40.;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)sd_=40.;float dp=smoothstep(.5,26.,sd_+wn_(w*.07)*7.-3.);vec3 cs=vec3(.040,.135,.128),cm=vec3(.011,.058,.074),cd=vec3(.0038,.022,.040);vec3 c=mix(mix(cs,cm,smoothstep(0.,.5,dp)),cd,smoothstep(.4,1.,dp));c*=mix(.86,1.10,wn_(w*.018+wT*.02));
wFar=smoothstep(30.,340.,length(vViewPosition));float n1=wn_(w*1.6+vec2(wT*.35,-wT*.2)),n2=wn_(w*4.7-vec2(wT*.5,wT*.3));float sw=fract(sd_*.17+wT*.075+wn_(w*.11)*.55);float band=smoothstep(.72,.97,sw)*(1.-smoothstep(3.,9.5,sd_));float edge=1.-smoothstep(.25,1.6+.7*sin(wT*.8+w.x*.15+w.y*.11),sd_);wFo=clamp((band*.8+edge)*smoothstep(.30,.72,n1*.55+n2*.55),0.,1.);float cap=smoothstep(.84,.98,wn_(w*vec2(.30,.55)+wT*.16)*.62+n1*.40)*dp*.25*(1.-smoothstep(25.,110.,length(vViewPosition)));wFo=max(wFo,cap*(1.-wFar));diffuseColor.rgb=mix(c*mix(1.,.5,ngW),vec3(.66,.71,.71),wFo*.72);}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.07,.24,wFar),.75,wFo);').replace('#include <normal_fragment_maps>',`{vec2 w=vUv*9.;vec2 a=texture2D(normalMap,w*.052+vec2(wT*.011,wT*.006)).xy*2.-1.,b=texture2D(normalMap,w*.171-vec2(wT*.022,-wT*.013)).xy*2.-1.,e=texture2D(normalMap,w.yx*.53+vec2(-wT*.05,wT*.035)).xy*2.-1.;vec2 k=a*.34+b*.24*(1.-wFar*.75)+e*.15*(1.-smoothstep(8.,60.,length(vViewPosition)));k*=mix(1.,.55,wFar);vec3 nw=normalize(vec3(k.x,1.,-k.y));normal=normalize((viewMatrix*vec4(nw,0.)).xyz);}`)};M.customProgramCacheKey=()=>'sea1';RING.water.push([[-1077.,-520.,-1077.,163.,-1500.,420.,-2090.,900.,-2090.,-1500.,-1500.,-900.]]);"""+s[b:]
r("let WTR;",r"""let WTR,SDJ;
// حقل المسافة إلى الشاطئ: للون الماء والزبد وصوت الموج
function seaField(){const W=440,H=750,x0=-1106,y0=-546,[c,g]=cv(W,H);g.fillStyle='#000';g.fillRect(0,0,W,H);g.fillStyle='#fff';const L=[...RING.water,[[-1400,-520,-1077,-520,-1077,163,-1400,163]]];for(const w of L){g.beginPath();for(const h of w)for(let i=0;i<h.length;i+=2){const X=(h[i]-x0)/2,Y=(h[i+1]-y0)/2;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.fill('evenodd')}
  const d=g.getImageData(0,0,W,H).data,run=ins=>{const f=new Float32Array(W*H);for(let i=0;i<W*H;i++)f[i]=(d[i*4]>127)===ins?1e4:0;const q=(i,j,k)=>{if(f[j]+k<f[i])f[i]=f[j]+k};for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(x)q(i,i-1,1);if(y){q(i,i-W,1);if(x)q(i,i-W-1,1.414);if(x<W-1)q(i,i-W+1,1.414)}}for(let y=H-1;y>=0;y--)for(let x=W-1;x>=0;x--){const i=y*W+x;if(x<W-1)q(i,i+1,1);if(y<H-1){q(i,i+W,1);if(x<W-1)q(i,i+W+1,1.414);if(x)q(i,i+W-1,1.414)}}return f},A=run(true),B=run(false),t=new Uint8Array(W*H*4);
  for(let i=0;i<W*H;i++){t[i*4]=Math.min(255,Math.max(0,A[i]*2-1)/40*255);t[i*4+3]=255}SDJ=(x,y)=>{const X=clamp((x-x0)/2|0,0,W-1),Y=clamp((y-y0)/2|0,0,H-1),i=Y*W+X;return B[i]*2+Math.hypot(x-(X*2+x0),y-(Y*2+y0))*(X===0||X===W-1||Y===0||Y===H-1?1:0)-(A[i]>0?A[i]*2:0)};const T_=new T.DataTexture(t,W,H,T.RGBAFormat);T_.magFilter=T_.minFilter=T.LinearFilter;T_.needsUpdate=true;return T_}
const seaD=(x,y)=>SDJ?SDJ(x,y):999;""")

# ---------- مقاهي وأطفال وأصوات ----------
r("async function boot(hot){\n","async function boot(hot){\n  skyM.uniforms.ct=WIND;")
r("function buildMuseum(){",open('cafe.js').read().replace('/*SND*/0',open('../../snd/snd.json').read())+"\nfunction buildMuseum(){")
r("buildMuseum();buildBay();","buildMuseum();buildBay();buildCafes();buildBoats();")
r("for(const k of LP_)CREW[k]=CREW[ALT_[k]];","for(const k of LP_)CREW[k]=CREW[ALT_[k]];for(const k of SITK)CREW[k]=STUB;")
r("const map=itex('p_'+k,true,false);map.flipY=false;const patch=","const kt=k.replace(/^s(?=red|white|bare|old|casual)/,'');const map=itex('p_'+kt,true,false);map.flipY=false;const patch=")
r("const nm=itex('p_'+k+'_n',false,false);nm.flipY=false;const mat=new T.MeshStandardMaterial({map,normalMap:nm,","const nm=itex('p_'+kt+'_n',false,false);nm.flipY=false;const mat=new T.MeshStandardMaterial({map,normalMap:nm,")
a=s.index('function person(');b=s.index('function petBody(');seg=s[a:b];assert seg.count("return {m,an,pi,rg,")==1;seg=seg.replace("return {m,an,pi,rg,","return {hand:d.hand,m,an,pi,rg,");s=s[:a]+seg+s[b:]
r("clearNaghi();clearBarha();","clearNaghi();clearBarha();clearCafe();")
r("kioskFolk(still);barhaFolk","folk.push(...CF_);kioskFolk(still);barhaFolk")
r("const hideF=f=>f.ram&&!DAY.ram||","const hideF=f=>f.ram&&!DAY.ram||f.sit&&PRAY>0||")
r("let hm=[f.hx,f.hy];if(mov.length){","let hm=[f.hx,f.hy];if(mov.length&&!f.sit){")
r("const tg=near&&playing?Math.atan2(P.x-f.x,-(P.y-f.y)):f.a0+Math.sin(t*.21+f.ph*40)*.13;","const tg=f.sit?f.a0:near&&playing?Math.atan2(P.x-f.x,-(P.y-f.y)):f.a0+Math.sin(t*.21+f.ph*40)*.13;")
r("  stepCats(dt,t);for(const k in CREW)","  cafeStep(dt,t);stepCats(dt,t);for(const k in CREW)")
# أطفال مع أهلهم وأطفال يركضون في الأزقة
r("  for(const f of folk){let L=0;f.sg=[0];","""  {const pr=folk.filter(f=>['abaya','niqab','red','white','taupe'].includes(f.k));for(let i=0;i<64;i++){const p=pr[rnd()*pr.length|0];if(p.kid)continue;p.kid=1;p.v=Math.min(p.v,1.02);folk.push({...p,kid:0,par:p,k:rnd()<.5?'girl':'boy',s:R(.70,.9),ph:rnd(),pid:0})}
   for(let i=0;i<26;i++){const r=pick(souq);folk.push({k:rnd()<.7?'boy':'girl',run:1,q:r[3],d:0,dir:rnd()<.5?1:-1,o:R(-.3,.3)*r[2],v:R(2.3,3.0),x:0,y:0,a:0,ph:rnd(),w:1,s:R(.76,.96),stop:0,t:rnd()*12})}}
  for(const f of folk){let L=0;f.sg=[0];""")
r("const go=!near&&!f.stop;","if(f.par){const p=f.par;f.d=p.d-.15*p.dir;f.dir=p.dir;f.stop=p.stop;f.o=p.o+(p.o>0?-.62:.62)}const go=!near&&!f.stop;")
r("f.d+=f.dir*adv;","if(!f.par)f.d+=f.dir*adv;")
r("f.ph=(f.ph+adv/(c.stride*f.s))%1;","const rz=f.run&&c.rstride?1:0;f.ph=(f.ph+adv/((rz?c.rstride:c.stride)*f.s))%1;")
r("c.an.setXYZW(c.n,f.ph,f.w,0,(t/c.Ti+f.o+9)%1);","c.an.setXYZW(c.n,f.ph,f.w,rz*f.w,(t/c.Ti+f.o+9)%1);")
r("['boy',.05]","['boy',.08]");r("['bare',.11]","['bare',.09]");r("['girl',.02]","['girl',.04]");r("['red',.18]","['red',.15]")
# الصوت
a=s.index("function amb(){if(!ac");b=s.index("callT-=.5;if(callT<0",a);
s=s[:a]+"function amb(){sndAmb();if(!ac||ac.state==='closed')return;if(!AM){try{ambInit()}catch(e){AM={};return}}if(!AM.wat)return;const on=DAY.snd&&playing&&!document.hidden,t=ac.currentTime,st=(g,v)=>g.gain.setTargetAtTime(on?v:0,t,.7),D=(x,y,r)=>Math.max(0,1-Math.hypot(P.x-x,P.y-y)/r);st(AM.wat,INS?0:Math.max(D(...FNT8,16),D(...ZEER,14)*.8,D(...FNT,30))*.12);\n  "+s[b:]
a=s.index("const bab=noise_(9,");b=s.index("wat=noise_(3,",a);s=s[:a]+"const "+s[b:]
r("AM={bab:mk(bab,'lowpass',2300,.4),sea:mk(sea,'lowpass',900,.3),wat:","AM={wat:")
r("function foot(){if(!ac)return;","function foot(){if(!ac)return;if(SND){if(DAY.snd)SND.step(sc?0:V.sp>2.8?.5:.30);return}")
r("s.buffer=b;s.loop=true;g.gain.value=.5;s.connect(g).connect(ac.destination);s.start()}catch(e){ac=null}","s.buffer=b;s.loop=true;g.gain.value=.5;s.connect(g).connect(ac.destination);s.start();bgG=g}catch(e){ac=null}")
r("let ac;function audio(){","let ac,bgG;function audio(){")
r("function sndAmb(){if(!ac)return;if(!SND){sndInit();return}","function sndAmb(){if(!ac)return;if(!SND){sndInit();return}if(bgG){bgG.gain.setTargetAtTime(DAY.snd?.10:0,ac.currentTime,1)}")
r("home(f,f.met?","if(SND&&DAY.snd)SND.hi(f);home(f,f.met?")
r("const LTX=","const LTX=") if 0 else None
s=s.replace("jobs.push(N[0],N[1],ca,","jobs.push(lm('cafe'),pe('boy'),pe('sred'),pe('sbare'),pe('girl'),N[0],pe('swhite'),pe('sold'),N[1],ca,pe('scasual'),",1).replace("...LTX.slice(0,4).map(tx),pe('girl'),","...LTX.slice(0,4).map(tx),",1).replace("N[3],pe('boy'),","N[3],",1)
s=s.replace("Promise.all([get_('p_'+k+'.bin'),img_('p_'+k),img_('p_'+k+'_n')])","Promise.all([get_('p_'+k+'.bin'),...(k[0]==='s'&&k!=='saleh'?(k==='scasual'?['casual']:[]):[k]).flatMap(q=>IMG['p_'+q+'_n']?[]:[img_('p_'+q),img_('p_'+q+'_n')])])",1)
r("  let i=0,bad=0;const run=async","  setTimeout(()=>{if(ac)sndInit()},1500);let i=0,bad=0;const run=async")

r('function buildMuseum(){',r'''
/* مراكب على الماء تتمايل */
const BT=[];function buildBoats(){const D=LMD.cafe,sp=[];let s=77;const r=()=>(s=s*16807%2147483647)/2147483647;for(let n=0;n<4000&&sp.length<34;n++){const x=-1070+r()*820,y=-540+r()*1480,d=seaD(x,y),big=sp.filter(q=>q.k==='dhow').length<9&&r()<.5;if(d>(big?-13:-5)||d<-75||sp.some(q=>Math.hypot(q.x-x,q.y-y)<26))continue;sp.push({k:big?'dhow':'boat',x,y,a:r()*6.3,p:r()*6.3})}
  for(let i=0;i<5;i++)sp.push({k:'dhow',x:-1180-r()*500,y:-420+r()*620,a:r()*6.3,p:r()*6});
  for(const b of sp){const G=new T.Group();for(const g of D[b.k].g){const m=new T.Mesh(g.geo||(g.geo=lmGeo(D[b.k],g)),lmMat(g.m));m.castShadow=false;m.receiveShadow=true;G.add(m)}G.position.set(b.x,b.k==='dhow'?.25:.12,-b.y);G.rotation.y=b.a;G.rotation.order='YXZ';scene.add(G);b.g=G;BT.push(b)}
  // نوارس تحوم فوق البحيرة
  const g=new T.BufferGeometry(),w=[[0,0,.16],[-.10,.02,-.02],[.10,.02,-.02],[0,0,-.20],[.62,.0,-.06],[.60,0,.05],[-.62,0,-.06],[-.60,0,.05]],f=[[0,2,1],[1,2,3],[2,0,5],[2,5,4],[1,7,0],[1,6,7]],p=[],k=[];for(const t of f)for(const i of t){p.push(...w[i]);k.push(Math.abs(w[i][0])/.62)}g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('wk',new T.Float32BufferAttribute(k,1));g.computeVertexNormals();
  const m=new T.MeshStandardMaterial({color:0xe9ebec,roughness:.8,side:T.DoubleSide,envMapIntensity:.6});m.onBeforeCompile=sh=>{sh.uniforms.wT=WIND;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute float wk;uniform float wT;').replace('#include <begin_vertex>','#include <begin_vertex>\n{float ph=instanceMatrix[3].x*.7+instanceMatrix[3].z*.4;float gl=smoothstep(-.2,.5,sin(wT*.5+ph));transformed.y+=wk*wk*(.10+sin(wT*7.5+ph)*.30*gl);}')};m.customProgramCacheKey=()=>'gull';GUL=new T.InstancedMesh(g,m,26);GUL.frustumCulled=false;scene.add(GUL)}
let GUL;function boatStep(t){const n=seaD(P.x,P.y)<520;for(const b of BT){const v=b.g.visible=n&&Math.hypot(b.x-P.x,b.y-P.y)<(b.k==='dhow'?760:300)*Math.max(.7,FK);if(v){const k=b.k==='dhow'?1:1.9;b.g.position.y=(b.k==='dhow'?.25:.12)+Math.sin(t*.8+b.p)*.07;b.g.rotation.x=Math.sin(t*.7+b.p)*.022*k;b.g.rotation.z=Math.sin(t*.93+b.p*2)*.014*k}}
  GUL.visible=n&&isNight<2;if(GUL.visible){for(let i=0;i<26;i++){const c=i%3,cx=[-560,-880,-640][c],cy=[620,20,330][c],r=26+i*4.2,w=.11+.02*(i%5),a=t*w*(i%2?1:-1)+i*1.7,x=cx+Math.cos(a)*r*1.4,y=cy+Math.sin(a)*r;O.position.set(x,9+(i%7)*2.4+Math.sin(t*.4+i)*1.5,-y);const s=i%2?1:-1;O.rotation.set(0,Math.atan2(-Math.sin(a)*1.4*s,-Math.cos(a)*s),.25*s,'YXZ');O.scale.setScalar(1.15);O.updateMatrix();GUL.setMatrixAt(i,O.matrix)}O.rotation.set(0,0,0,'XYZ');GUL.instanceMatrix.needsUpdate=true}}
'''+'\nfunction buildMuseum(){')
r("WIND.value=REDUCED?0:t;","WIND.value=REDUCED?0:t;boatStep(t);if(SND&&(hud&1)===0)SND.upd();")

# ---------- سلاسة: كاميرا وحركة ومستويات رسم تتكيف ----------
r("function look(dx,dy){lookT=1.4;P.yaw-=dx;","const LK={x:0,y:0};function lookStep(dt){if(!LK.x&&!LK.y)return;const k=REDUCED?1:1-Math.exp(-dt*24),a=LK.x*k,b=LK.y*k;LK.x=Math.abs(LK.x-a)<1e-5?0:LK.x-a;LK.y=Math.abs(LK.y-b)<1e-5?0:LK.y-b;look_(a,b)}\nfunction look(dx,dy){if(window.__fast)return look_(dx,dy);LK.x+=dx;LK.y+=dy}\nfunction look_(dx,dy){lookT=1.4;P.yaw-=dx;")
r("function tick(dt,t){\n","function tick(dt,t){\n  lookStep(dt);")
r("const k=1-Math.exp(-dt*9);V.x+=(wx-V.x)*k;","const k=1-Math.exp(-dt*(wx||wy?(Math.hypot(wx,wy)>V.sp+.6?5.2:8.5):11));V.x+=(wx-V.x)*k;")
r("const dt=clamp(raw/1000,0,.05),t=ms/1000;tick(dt,t);","dtS+=(clamp(raw,0,50)-dtS)*(Math.abs(raw-dtS)<9?.22:1);const dt=clamp(dtS/1000,0,.05),t=ms/1000;tick(dt,t);")
r("let pr=Math.min(devicePixelRatio||1,1.6);","""let dtS=16;const DPR_=devicePixelRatio||1,LVS=[{q:1,pr:.8,fk:.5,sh:0},{q:1,pr:.95,fk:.62,sh:1},{q:1,pr:1.2,fk:.8,sh:1},{q:1,pr:1.5,fk:1,sh:1},{q:2,pr:1.6,fk:1,sh:1}];let LV=MOB?2:4,lvUp=0,lvMax=4;try{const v=JSON.parse(localStorage.getItem(KEY+'-lv'));if(v>=0&&v<5)LV=Math.max(1,v)}catch(e){}if(window.__fast)LV=4;
function setLv(n,keep){LV=n;const L=LVS[n];POST.q=L.q;FK=L.fk;const p=Math.min(DPR_,L.pr);if(p!==pr){pr=p;size()}cull();FT.x=1e9;FM.x=1e9;if(!L.sh&&sun.castShadow){NOSH=true;sun.castShadow=false;for(const m of Object.values(mats))m.needsUpdate=true}if(keep)try{localStorage.setItem(KEY+'-lv',n)}catch(e){}}
let pr=Math.min(DPR_,LVS[LV].pr);""")
a=s.index("  if(playing&&raw<200){ft=ft*.96+raw*.04;");b=s.index("function tick(dt,t){",a)
s=s[:a]+"""  // تقييم مستمر: ينزل مستوى عند البطء، ويرتفع عند الراحة
  if(playing&&raw<200&&window.__late){ft=ft*.95+raw*.05;ftN++;if(ftN>70&&ft>29&&LV>0){ftN=-40;lvMax=LV-1;ft=20;setLv(LV-1,true)}else if(ftN>420&&ft<18.6&&LV<lvMax){ftN=0;setLv(LV+1,true)}}}
"""+s[b:]
r("light(0);size();","light(0);{const L=LVS[LV];POST.q=L.q;FK=L.fk}size();")
# أوراق الشجر: ضوء ينفذ من خلالها وحدود أدق
s=s.replace("vec2 px=vUv*1024.;","vec2 px=vUv*'+(k==='veg'&&!MOB?'2048.':'1024.')+';",1)
s=s.replace("diffuseColor.a*=1.+ld*.32;}","diffuseColor.a*=1.+ld*.20;vec3 gx=cross(dFdx(vViewPosition),dFdy(vViewPosition));float ed=abs(dot(normalize(gx),normalize(vViewPosition)));diffuseColor.a*=smoothstep(.04,.42,ed)*.45+.55*step(.16,ed);}",1)
r("reflectedLight.directDiffuse*=.56;reflectedLight.directSpecular*=0.;","reflectedLight.directDiffuse*=.62;reflectedLight.directSpecular*=0.;")
r("max(0.,dot(-geometry.normal,directionalLights[0].direction))*.13*gA.a;","(.05+max(0.,dot(-geometry.normal,directionalLights[0].direction))*.20+.55*pow(max(0.,dot(-geometry.viewDir,directionalLights[0].direction)),4.)*.6)*vec3(1.25,1.15,.45)*gA.a;")

r("q.renderOrder=20;scene.add(q);return q}","q.renderOrder=20;q.visible=!!window.__late;LEDQ.push(q);scene.add(q);return q}")
r("normal=normalize((viewMatrix*vec4(nw,0.)).xyz);}`)};","normal=normalize((viewMatrix*vec4(nw,0.)).xyz);}`).replace('#include <lights_fragment_end>',`#include <lights_fragment_end>\n{float nn_=smoothstep(.9,1.,ngW);reflectedLight.indirectDiffuse*=mix(.55,.22,nn_);reflectedLight.indirectSpecular=mix(reflectedLight.indirectSpecular,dot(reflectedLight.indirectSpecular,vec3(.4))*vec3(.42,.60,1.05),nn_*.9);}`)};")
r("window.__g={cam_:cam,","window.__g={get SND(){return SND},KG,CAFE,get LV(){return LV},setLv,seaD,cam_:cam,")

r("makeGrid();fixSpots();startRoads();","makeGrid();fixSpots();startRoads();{const S=new Set(),q={};for(const l of RD.lanes)for(const p of [l.path,...l.next.map(k=>k.path)])for(let s=0;s<=p.length;s+=1){p.at(s,q);for(const a of[-1,0,1])for(const b of[-1,0,1])S.add((Math.round(q.x)+a)+','+(Math.round(q.y)+b))}for(let i=folk.length-1;i>=0;i--){const f=folk[i];if(f.still&&!f.sit&&f.shop===undefined&&S.has(Math.round(f.x)+','+Math.round(f.y)))folk.splice(i,1)}acX=1e9}")

r("f.x+=(hm[0]-f.x)*Math.min(1,dt*2.5);f.y+=(hm[1]-f.y)*Math.min(1,dt*2.5);","{const vz=hm[0]!==f.hx||hm[1]!==f.hy?9:2.5;f.x+=(hm[0]-f.x)*Math.min(1,dt*vz);f.y+=(hm[1]-f.y)*Math.min(1,dt*vz)}")

r("والسيارات من Mint (CC0) بعد إزالة العلامات.","والسيارات من Mint (CC0) بعد إزالة العلامات. أصوات الكلام مولّدة بنموذجي dii وmiro من OpenVoiceOS (CC BY-NC-SA 4.0).")

# ---------- تنعيم زمني، ولمعان متفاوت، وخشب وأرضيات أدق ----------
r("  mL.transparent=true;let w=0,h=0;POST.C=mC.uniforms;","""  const HT=[rt({type:T.UnsignedByteType}),rt({type:T.UnsignedByteType})],mT=mk(`uniform sampler2D t,h_;uniform highp sampler2D d;uniform highp mat4 iv,pv;uniform vec2 r;uniform float k;void main(){vec4 c=texture2D(t,u);highp float z=texture2D(d,u).x;highp vec4 w=iv*vec4(vec3(u,z)*2.-1.,1.);highp vec4 q=pv*vec4(w.xyz/w.w,1.);vec2 p=q.xy/q.w*.5+.5;vec3 m1=c.rgb,m2=c.rgb*c.rgb,mn=c.rgb,mx=c.rgb;for(int i=0;i<8;i++){float a=float(i)*.785398;vec3 s=texture2D(t,u+vec2(sign(floor(cos(a)*1.5+.5)),sign(floor(sin(a)*1.5+.5)))*r).rgb;m1+=s;m2+=s*s;mn=min(mn,s);mx=max(mx,s);}m1/=9.;vec3 sg=sqrt(max(vec3(0.),m2/9.-m1*m1));vec3 lo=max(mn,m1-sg*1.25),hi=min(mx,m1+sg*1.25);vec4 h=texture2D(h_,p),h0=texture2D(h_,u);vec3 q0=abs(h.rgb-c.rgb),q1=abs(h0.rgb-c.rgb);if(q1.x+q1.y+q1.z+.03<q0.x+q0.y+q0.z)h=h0;float o=(p.x<0.||p.y<0.||p.x>1.||p.y>1.||q.w<=0.)?1.:0.;vec3 hc=clamp(h.rgb,lo-.004,hi+.004);float v=length((p-u)/r);float a=mix(max(.09,min(.30,v*.022+.09)),1.,max(o,k));vec3 e=mix(hc,c.rgb,a);gl_FragColor=vec4(e,dot(e,vec3(.299,.587,.114)));}`,{t:U(null),h_:U(null),d:U(A.depthTexture),iv:U(new T.Matrix4()),pv:U(new T.Matrix4()),r:U(new T.Vector2()),k:U(1)}),PV=new T.Matrix4(),CV=new T.Matrix4(),PJ=new T.Matrix4(),hal=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r-.5};let hi_=0,fr=0,fresh=true;
  mL.transparent=true;let w=0,h=0;POST.C=mC.uniforms;POST.cut=()=>{fresh=true};""")
r("A.setSize(W,H);L.setSize(W,H);","A.setSize(W,H);L.setSize(W,H);HT[0].setSize(W,H);HT[1].setSize(W,H);fresh=true;")
r("renderer.setRenderTarget(A);renderer.render(scene,cam);{const n=performance.now()","PJ.copy(cam.projectionMatrix);cam.updateMatrixWorld();CV.multiplyMatrices(PJ,cam.matrixWorldInverse.copy(cam.matrixWorld).invert());fr=(fr+1)%16;cam.projectionMatrix.elements[8]+=hal(fr+1,2)*2/w;cam.projectionMatrix.elements[9]+=hal(fr+1,3)*2/h;renderer.setRenderTarget(A);renderer.render(scene,cam);cam.projectionMatrix.copy(PJ);{const n=performance.now()")
r("go(mC,L);mF.uniforms.t.value=L.texture;","go(mC,L);{const m=mT.uniforms;m.t.value=L.texture;m.h_.value=HT[hi_].texture;m.iv.value.copy(CV).invert();m.pv.value.copy(PV);m.r.value.set(1/w,1/h);m.k.value=fresh?1:0;fresh=false;hi_^=1;go(mT,HT[hi_]);PV.copy(CV)}mF.uniforms.t.value=HT[hi_].texture;")
r("o+=(m.rgb-e)*.28;","o+=clamp((m.rgb-e)*.62,-.09,.09);")
r("diffuseColor.rgb*=(1.+dG.x*1.5*dF*${amp.toFixed(2)})*(1.+(M-.5)*${(macro*1.5).toFixed(2)});}`)","float gu_=smoothstep(.55,.65,an.y);mM=M-.5;diffuseColor.rgb*=(1.+dG.x*1.5*dF*${amp.toFixed(2)})*(1.+mM*${(macro*1.5).toFixed(2)}*mix(1.,.40,gu_));mM=mM*(.5+gu_)+gu_*.10;}`).replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\\nroughnessFactor=clamp(roughnessFactor-mM*.55-dG.x*.45*dF,.30,1.);')")
r("varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF;`)","varying vec3 vWP;varying vec3 vWN;vec3 dG;float dF,mM;`)")
r("const bm=detail(lmModMat(),.6,.7)","const bm=detail(lmModMat(),1.,.9)")
r("lay(RING.road,pm({map:itex('asph'),normalMap:itex('asph_n',false),color:0x5d6068,polygonOffsetUnits:-4}),.007,.4,4)","lay(RING.road,pm({map:itex('asph'),normalMap:itex('asph_n',false),color:0x5d6068,polygonOffsetUnits:-4}),.007,.4,2.2)")

r("{a:0x081130,b:0x1d2a58,","{a:0x060b1f,b:0x161f42,")

# ---------- سيارات مجسمة جديدة ----------
a=s.index("function buildTraffic(CARS){");b=s.index("const CPN=[",a);s=s[:a]+open('cars.js').read()+s[b:]
r("const CTY=['sedan','suv','pickup'],CDIM={sedan:[2.45,.98],suv:[2.5,1.02],pickup:[2.62,1.0]};","const CTY=['sedan','suv','pickup','van','hatch'],CDIM={sedan:[2.45,.98],suv:[2.5,1.02],pickup:[2.67,1.0],van:[2.47,.95],hatch:[2.0,.92]};")
r("return u<.52?'sedan':u<.84?'suv':'pickup'}","return u<.40?'sedan':u<.66?'suv':u<.79?'pickup':u<.90?'hatch':'van'}")
r("KIT.CARS.pickup={","KIT.CARS.van={top:18,accel:4.2,brake:9,reverse:5,turn:1.45,grip:.18,slide:.05,L:4.95,W:1.85};KIT.CARS.hatch={top:20,accel:5.2,brake:11,reverse:5,turn:1.85,grip:.17,slide:.04,L:4.0,W:1.75};KIT.CARS.pickup={")
r("const CPN=['#eeeeea','#eeeeea','#f1f1ee','#dedcd5','#a9adb1','#7d8287','#2a2c30','#1c1d20','#6e1f22','#c2b8a2'","const CPN=['#dcdcd8','#dcdcd8','#dedfdd','#d3d0c8','#9da1a5','#6d7277','#24262a','#131417','#5e1518','#b3a78e'")

# ---------- سماء مصورة حقيقية (Poly Haven CC0) ----------
a=s.index("void main(){vec3 d=normalize(v);float y=max(d.y,0.),t=pow(y,.42)");b=s.index("gl_FragColor=linearToOutputTexel(vec4(c,1.));}`});",a)
s=s[:a]+r"""uniform sampler2D tx;uniform vec2 of_;
void main(){vec3 d=normalize(v);float y=max(d.y,0.),s=max(dot(d,sd),0.);vec3 lo=normalize(vec3(-.93,.055,-.30));float az=dot(normalize(d.xz+1e-4),normalize(lo.xz))*.5+.5;
vec2 uv=vec2(atan(d.z,d.x)*.15915494+of_.x,clamp(asin(clamp(d.y,-1.,1.))*.63661977,.0025,.9985));vec2 e_=vec2(1.1/4096.,0.),f_=vec2(0.,1.1/1024.);vec3 c0=texture2D(tx,uv).rgb,c=(texture2D(tx,uv+e_+f_*.5).rgb+texture2D(tx,uv-e_-f_*.5).rgb+texture2D(tx,uv+f_-e_*.5).rgb+texture2D(tx,uv-f_+e_*.5).rgb)*.25;float st_=smoothstep(.02,.08,abs(c0.g-c.g));c=mix(c,c0,st_);c+=(h(gl_FragCoord.xy*.013+fract(ct))-.5)*mix(.010,.004,n);c=max(c,0.);c*=c*of_.y;
float dy=(1.-n)*(1.-dk);
c=mix(c,vec3(.80,.86,.93)*1.02,dy*(.62*exp(-y*13.)+.10*exp(-y*3.)));
c=mix(c,mix(hz*.55,vec3(1.2,.44,.17),az*az*az),dk*exp(-y*12.)*(.20+.34*az));
c=mix(c,vec3(.10,.085,.10)*.55,n*.45*exp(-y*6.));
c+=dy*(vec3(1.,.95,.84)*smoothstep(.99965,.99985,s)*14.+vec3(1.,.92,.78)*pow(s,520.)*2.4+vec3(1.,.90,.72)*pow(s,14.)*.14);
if(n>.5){vec2 q=floor(uv*vec2(2600.,650.));float tw=sin(ct*2.3+h(q)*90.);c*=1.+st_*(.1+.5*tw);vec3 md=normalize(vec3(sd.x,.3151*length(sd.xz),sd.z));float mo=max(dot(d,md),0.);vec2 mp=vec2(dot(d,normalize(cross(md,vec3(0.,1.,0.)))),d.y-md.y)*70.;c=mix(c,vec3(.13,.15,.19),.9*smoothstep(.9975,.9996,mo));c+=vec3(.42,.46,.56)*pow(mo,2600.)*.8;c=mix(c,vec3(1.75,1.68,1.5)*(1.-.38*smoothstep(.42,.70,ns(mp*1.7+9.)*.65+ns(mp*4.1+2.)*.35)),smoothstep(.99984,.99988,mo));}
if(d.y<0.)c=mix(c,vec3(.42,.36,.29)*mix(1.,.08,n),smoothstep(0.,-.12,d.y));
"""+s[b:]
r("lin:{value:0},sd:","lin:{value:0},tx:{value:null},of_:{value:new T.Vector2()},sd:")
r("function light(n){isNight=n;","""const SKT=[],SKV=[[.5957,2.53,.74],[.6069,1.24,.6],[.5996,.095,.3]],SKU={tx:skyM.uniforms.tx,of_:skyM.uniforms.of_,kr:{value:1}};
function skyTex(n){if(!SKT[n]){const t=SKT[n]=new T.Texture(IMG['sky'+n]);t.wrapS=T.RepeatWrapping;t.generateMipmaps=false;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true}const d=n===1?{x:-.93,z:-.30}:skyM.uniforms.sd.value;SKU.tx.value=SKT[n];SKU.of_.value.set(SKV[n][0]-Math.atan2(d.z,d.x)/(2*PI),SKV[n][1]);SKU.kr.value=[1,1,.8][n]}
function light(n){isNight=n;skyTex(n);""")
r("والسيارات من Mint (CC0) بعد إزالة العلامات.","والسماء صور حقيقية من Poly Haven (CC0).")

# ---------- بروز الواجهات البعيدة وظلالها ----------
r("const mats={},night=[];",r"""const mats={},night=[];
// واجهة بعيدة: خريطة بروز تعطي المشربية والشرفة والمكيف عمقها وظلها بلا مضلعات إضافية
const HMI={A:0,B:1,C:2,P:3,Q:4,K:5,S:6,G:7,H:8,J:9};function relf(m,k){const L=k[1],b={A:.28,B:.28,C:.28,G:.28}[L]||MOD0[L]||.42,[c,g]=cv(512,256);g.drawImage(IMG.mh,0,HMI[L]*256,512,256,0,0,512,256);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;const sy=/[GHJ]/.test(L)?1/4.2:1/7.2,old=m.onBeforeCompile,K=m.customProgramCacheKey();
  m.onBeforeCompile=(sh,r)=>{old(sh,r);sh.uniforms.hT={value:t};sh.uniforms.hB={value:b};sh.uniforms.hS={value:new T.Vector2(1/16,sy)};let f=sh.fragmentShader;for(const x of['map_fragment','emissivemap_fragment','aomap_fragment'])if(!f.includes('#include <'+x+'>'))throw new Error('relief '+x);
   f=f.replace('#include <common>',`#include <common>
uniform sampler2D hT;uniform float hB;uniform vec2 hS;float hsh=1.;vec2 uvP;float hz_(vec2 u){return texture2D(hT,u,-1.).r*1.67-.42;}`).replace('#include <map_fragment>',`uvP=vUv;vec2 gx_=dFdx(vUv),gy_=dFdy(vUv);{float ds=length(vViewPosition),kf=smoothstep(46.,60.,ds)*(1.-smoothstep(330.,430.,ds));if(kf>.01){vec3 N=normalize(vNormal),U=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),G=cross(U,N),V=normalize(vViewPosition);vec2 sl=vec2(dot(V,G),dot(V,U))/max(dot(V,N),.16);sl*=min(1.,2.4/max(length(sl),.01));sl*=hS;
float z=1.25,dz=(1.25+.42)/14.,pz=z,ph=0.;vec2 u=vUv+sl*(z+hB);for(int i=0;i<14;i++){float h=hz_(u);if(h>=z)break;ph=z-h;pz=z;z-=dz;u=vUv+sl*(z+hB);}
{float h=hz_(u),a=max(h-z,0.);z=mix(z,pz,clamp(a/(a+ph+1e-4),0.,1.));u=vUv+sl*(z+hB);}uvP=mix(vUv,u,kf);
#if NUM_DIR_LIGHTS > 0
vec3 S=directionalLights[0].direction;float sz=dot(N,S);if(sz>.03){vec2 q=vec2(dot(S,G),dot(S,U))/max(sz,.14)*hS;float o=0.,st=(1.25-z)/9.;for(int i=1;i<=9;i++){float w=st*(float(i)-.35);o=max(o,(hz_(u+q*w)-(z+w))*7.);}hsh=1.-kf*smoothstep(.12,.75,o);}
#endif
{float a0=hz_(u);float av=texture2D(hT,u,3.4).r*1.67-.42;hsh*=1.;diffuseColor.rgb*=mix(1.,clamp(1.-(av-a0)*1.15,.45,1.08),kf);}}}
#ifdef USE_MAP
{vec4 tc=texture2DGradEXT(map,uvP,gx_,gy_);diffuseColor*=mapTexelToLinear(tc);}
#endif`).replace('#include <emissivemap_fragment>',T.ShaderChunk.emissivemap_fragment.replace('texture2D( emissiveMap, vUv )','texture2DGradEXT(emissiveMap,uvP,gx_,gy_)')).replace('#include <aomap_fragment>','#include <aomap_fragment>\nreflectedLight.directDiffuse*=hsh;reflectedLight.directSpecular*=hsh;');sh.fragmentShader=f};m.customProgramCacheKey=()=>K+'rel';return m}""")
r("mats.queen=pbr('queen',{dt:.25,","for(const k of['mA','mB','mC','mG','mP','mQ','mK','mS','mH','mJ'])relf(mats[k],k);mats.queen=pbr('queen',{dt:.25,")

# ---------- الأسطح والأفق ----------
r("function buildRing(){",open('roofs.js').read()+"\nfunction buildRing(){")
r("function initFields(){FT=new Field(32);FM=new Field(24);","function initFields(){FT=new Field(32);FM=new Field(24);roofKinds();")
assert s.count("dk=new T.Color(.72,.68,.6)")==2;s=s.replace("dk=new T.Color(.72,.68,.6)","dk=roofTone()")
r("else if(!qs){roofBox(p,'pl',cx,cy,h,R(3,4.5)","else if(!qs){roofStuff(p,h);roofBox(p,'pl',cx,cy,h,R(3,4.5)")
r("    if(!old&&!sp&&rnd()<.7){const w=new T.Color(.9,.9,.88);","    if(!mosque&&!sp)roofStuff(p,h);if(!old&&!sp&&rnd()<.7){const w=new T.Color(.9,.9,.88);")
r("col.multiplyScalar(R(.88,1.04));const uo=","col.multiplyScalar(R(.74,.92));const uo=")
r("h,2,2,1.7,rnd(),new T.Color(.95,.95,.93))}}}","h,2,2,1.7,rnd(),new T.Color(.95,.95,.93))}}buildSkyline()}")
r("const sky=new T.Mesh(new T.SphereGeometry(1500,24,14),skyM);","skyM.depthTest=false;const sky=new T.Mesh(new T.SphereGeometry(1500,24,14),skyM);sky.renderOrder=-50;")
r("fog:0xcdd0cd,n:0,dk:0,f:[60,1050]","fog:0xc4d3e0,n:0,dk:0,f:[90,1750]")
r("fog:0x7d7a90,n:0,dk:1,f:[30,760]","fog:0x5f566c,n:0,dk:1,f:[40,1300]")
r("fog:0x141b38,n:1,dk:0,f:[20,560]","fog:0x171b2b,n:1,dk:0,f:[20,1100]")

r("gD=mix(gD,vec3(0.,0.,.42),gX);","{float gR=smoothstep(.55,.8,gN.y)*smoothstep(3.9,4.4,gW.y);gE=max(gE,vec3(.46,.12,.0)*gR);float gZ=(1.-smoothstep(0.,.05,gA.r+gA.a))*smoothstep(4.,5.,gW.y);gE=max(gE,vec3(.36,.12,.0)*gZ);gA.a=mix(gA.a,1.,max(gR,gZ));}gD=mix(gD,vec3(0.,0.,.42),gX);")

# البحر يعكس صورة السماء نفسها
r("sh.uniforms.ngW=NGHT;sh.fragmentShader=","sh.uniforms.ngW=NGHT;sh.uniforms.skT=SKU.tx;sh.uniforms.skO=SKU.of_;sh.fragmentShader=")
r("uniform float wT,ngW;uniform sampler2D sdF;","uniform float wT,ngW;uniform sampler2D sdF,skT;uniform vec2 skO;vec3 skS(vec3 d){vec3 k=texture2D(skT,vec2(atan(d.z,d.x)*.15915494+skO.x,clamp(asin(clamp(d.y,0.,1.))*.63661977,.004,.9985))).rgb;return k*k*skO.y;}")
a=s.index("float nn_=smoothstep(.9,1.,ngW);");b=s.index("nn_*.9);}`)",a)
s=s[:a]+"""float nn_=smoothstep(.9,1.,ngW);reflectedLight.indirectDiffuse*=mix(.55,.22,nn_);vec3 vd=normalize(vViewPosition),rw=normalize((vec4(reflect(-vd,normal),0.)*viewMatrix).xyz);float nv=clamp((vec4(vd,0.)*viewMatrix).y,0.,1.);rw.y=abs(rw.y)+.05+.10*wFar;vec3 k=(skS(normalize(rw))+skS(normalize(rw+vec3(0.,.07,0.)))+skS(normalize(rw+vec3(0.,.16,0.))))/3.;k=min(k,vec3(3.));float F=.02+.98*pow(1.-nv,5.);F=min(F,mix(.78,.46,wFar));reflectedLight.indirectSpecular=k*F*(1.-wFo*.85);}`)"""+s[b+len("nn_*.9);}`)"):]

# ---------- الأجهزة اللوحية ----------
r("MOB=matchMedia('(pointer:coarse)').matches&&Math.min(screen.width,screen.height)<560","TBL=matchMedia('(any-pointer:coarse)').matches&&Math.min(screen.width,screen.height)>=560&&Math.min(screen.width,screen.height)<1100,MOB=matchMedia('(pointer:coarse)').matches&&(Math.min(screen.width,screen.height)<560||TBL&&(navigator.deviceMemory||8)<=4)")
r("let LV=MOB?2:4,","let LV=MOB?2:TBL?3:4,")
r("\n</style>\n</head>",r"""
@media(any-pointer:coarse) and (min-width:700px) and (min-height:560px){body{font-size:18px}
#acts,.drv #acts{left:0;right:0;margin-inline:auto;width:min(700px,calc(100% - 32px));bottom:calc(16px + env(safe-area-inset-bottom))}#ab{padding:6px;border-radius:18px}#ab button{font-size:18px;min-height:58px;border-radius:13px}#ax{justify-content:center}#ax button{font-size:19px;min-height:58px;padding:0 26px}
#where{font-size:27px;padding:10px 20px 8px;top:calc(18px + env(safe-area-inset-top));left:18px}#where small{font-size:16px}#mini{width:172px;height:172px;top:calc(18px + env(safe-area-inset-top));right:18px}#msn{top:calc(128px + env(safe-area-inset-top));left:18px;font-size:18px}#msr{font-size:16px}
#stick{width:156px;height:156px;left:34px;bottom:calc(116px + env(safe-area-inset-bottom))}#stick i{width:68px;height:68px;margin:-34px}
#card,#mis,#alb,#talk{max-width:560px;bottom:calc(108px + env(safe-area-inset-bottom))}#ml span,#mo button,#talk #tc button{font-size:17px}#mo button,#talk #tc button{min-height:54px}
.drv #ped{right:30px;bottom:calc(108px + env(safe-area-inset-bottom));gap:18px}#ped button{width:104px;height:104px;font-size:18px}#ped #bGas{height:140px;border-radius:52px}
.drv #acts{width:min(380px,calc(100% - 32px))}
#start{padding:40px 48px calc(48px + env(safe-area-inset-bottom))}#start h1{font-size:104px}#by{font-size:28px}#start button{font-size:24px;min-height:66px;max-width:480px}#start small{font-size:15px}#mh b{font-size:28px}#mp{max-width:560px}}
@media(any-pointer:coarse) and (min-width:1000px) and (min-height:560px) and (orientation:landscape){#acts{width:min(700px,calc(100% - 430px))}#stick{bottom:calc(30px + env(safe-area-inset-bottom))}.drv #ped{bottom:calc(30px + env(safe-area-inset-bottom))}.drv #ax{margin-bottom:0}}
</style>
</head>""")

r("stk.style.left=e.clientX-62+'px';stk.style.bottom='auto';stk.style.top=e.clientY-62+'px'","{const h=stk.offsetWidth/2;stk.style.left=e.clientX-h+'px';stk.style.bottom='auto';stk.style.top=e.clientY-h+'px'}")
r("const d=Math.hypot(dx,dy),m=48;","const d=Math.hypot(dx,dy),m=stk.offsetWidth*.387;")
r("I.edge=d>84;","I.edge=d>m*1.75;")
open('index.html','w').write(s)
