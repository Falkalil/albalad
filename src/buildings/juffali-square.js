/* مسجد الجفالي وميدان البيعة */
const JF=(()=>{const a=-7*PI/180,c=Math.cos(a),s=Math.sin(a);return (u,v)=>[-229+c*u-s*v,758.2+s*u+c*v]})(),JA=-7*PI/180,WALK=[],TUN=[[-190,493],[-150,481]],FNT=[-111,566],LTN=[-211.5,481];
{const L=n=>WORLD.lm.find(l=>l.n===n),m=L('مسجد الجفالي'),c=JF(19,33);Object.assign(m,{x:c[0],y:c[1],s:JF(49,47),t:'مسجد أبيض على طرف بحيرة الأربعين، بخمس وعشرين قبة متجاورة ومنارة بشرفتين خشبيتين.'});
 L('بحيرة الأربعين').s=[-262,560];WORLD.lm.push({n:'ميدان البيعة',x:-150,y:505,s:[-203,489],t:'ميدان واسع شمال البلد تلتقي عنده طريق المدينة وطريق الملك عبدالعزيز وشارع المطار. النافورة والمعلم هنا من تصميم خاص باللعبة.',g:[21.49006,39.18615]});
 WALK.push([[...JF(56,-14),...JF(50,20),...JF(48,56),...JF(47,68)],5],[[...JF(-3,-22),...JF(20,-16),...JF(44,-18),...JF(56,-24)],7],[[...JF(56,-24),...JF(13,-5.5)],2.4],[[...JF(-8,62),...JF(-8,20),...JF(-7,-16)],3],[[-203,498,...TUN[0],...TUN[1],-128,474],2.6],[[-203,498,...TUN[0],...TUN[1],-128,474],2.6],[[-222,492,-203,500,-180,535],3],[[-128,474,-112,478,-98,505],3])}
function buildBayGround(lay,pm){const c=itex('sett'),n=itex('sett_n',false),V2=(o,k,y,z,u)=>lay([o],pm(Object.assign({polygonOffsetUnits:-7},k)),y,z,u);
  V2([RING.bay.plaza],{map:c,normalMap:n,color:0xb8917c,roughness:.8},.011,.55,2.5);V2([RING.bay.square],{map:c,normalMap:n,color:0xc4b5a2,roughness:.8},.011,.55,2.5);
  const [k,g]=cv(256,256);g.fillStyle='#74844a';g.fillRect(0,0,256,256);noise(g,256,256,3000,.34,'34,52,18','150,166,92');const gr=tex(k);V2([RING.bay.island],{map:gr,color:0xa8ac98,opacity:0,polygonOffsetFactor:-.85},.013,.56,5);
  V2([circ(...FNT,13)],{map:c,normalMap:n,color:0xf0e0cc,roughness:.8,polygonOffsetFactor:-1.1,polygonOffsetUnits:-10},.016,.6,2.5);BEDS.forEach(b=>V2([b],{map:gr,color:0x8a8a74,opacity:0,polygonOffsetFactor:-1.1,polygonOffsetUnits:-10},.016,.6,4))}
const circ=(x,y,r,n=40)=>Array.from({length:n},(_,i)=>[x+r*Math.cos(i*2*PI/n),y+r*Math.sin(i*2*PI/n)]).flat();
const BEDS=[[-182,745,-184,712,-152,705,-154,742],[-219,708,-196,701,-197,697.5,-219,699],[-247,833,-233,836,-230,822,-236,808,-241,809]];
const inP=(p,x,y)=>inside(p,x,y);
function bayPalms(pal){let s=77;const r=()=>(s=(s*16807)%2147483647)/2147483647,P_=(x,y)=>{if(!blocked(x,y))pal.push([x,0,y,1+r()*5])};
  for(let i=0;i<260&&pal.length<900;i++){const x=-168+r()*100,y=534+r()*62;if(inP(RING.bay.island,x,y)&&Math.hypot(x-FNT[0],y-FNT[1])>17&&!pal.some(q=>Math.hypot(q[0]-x,q[2]-y)<6.5))P_(x,y)}
  for(let i=0;i<4;i++)for(let j=0;j<7;j++)P_(-172+i*6.4+(j%2)*.8,751+j*7.2);
  for(let i=0;i<90;i++){const x=-184+r()*33,y=705+r()*39;if(inP(BEDS[0],x,y)&&!pal.some(q=>Math.hypot(q[0]-x,q[2]-y)<6))P_(x,y)}
  for(const [x,y] of[[-222,515],[-214,522],[-227,484],[-182,541],[-170,530],[-150,518],[-130,515],[-104,512],[-98,498],[-108,476],[-120,466],[-165,462],[-185,465]])P_(x,y)}
function bayLamps(){const S=(x,y,a,k)=>{if(!blocked(x,y))lamps.push([x,0,y,a,k])};for(const [u,v] of[[52,5],[52,24],[52,43],[52,62],[4,-19],[24,-19],[44,-21],[-9,5],[-9,30],[-9,55]])S(...JF(u,v),JA+(u>50?0:PI/2),'street');
  for(const [x,y] of[[-203,506],[-196,476],[-172,512],[-150,505],[-132,496],[-112,488],[-128,466],[-190,527]])S(x,y,.4,'lamp4');for(let i=0;i<8;i++){const a=i*PI/4+.4;S(FNT[0]+Math.cos(a)*14,FNT[1]+Math.sin(a)*14,a+PI,'lamp1')}}
function lmInst(D,list,range,cell=60){for(const G of LU(D))instanced(G.geo||(G.geo=lmGeo(D,G)),lmMat(G.m),list.map(q=>[q[0],0,q[1],q[2]||0,q[3]||1]),(o,it)=>{o.rotation.y=it[3];o.scale.x=it[4];return 0},range,G.m!=='emis',cell)}
function buildBay(){const B=LMD.bay,rs=(u0,u1,v0,v1)=>addSolid([...JF(u0,v0),...JF(u1,v0),...JF(u1,v1),...JF(u0,v1)]);
  lmAdd(LMD.juffali);
  rs(0,38,0,70.5);rs(0,9.6,-9,-8.5);rs(0,2.9,-8.6,0);rs(8.5,9.6,-9,-6);rs(8.5,9.6,-2.5,0);rs(1.6,9.6,-.9,0);
  LOW=true;for(const u of[16.1,23.3,30.4,37])rs(u-.9,u+.9,-1.9,0);for(const v of[.9,7.4,14,22.6,30,37.4,44.8])rs(38,39.9,v-.9,v+.9);rs(38,39.6,16.8,20.4);for(const u of[1,8.6])rs(u-1,u+1,-11,-9);LOW=false;
  for(let v=2;v<70;v+=5.5){LX.push([...JF(40.6,v),1.2,3.4],[...JF(-2.4,v),1.2,2.6])}for(let u=12;u<38;u+=5)LX.push([...JF(u,-2.6),1.2,3.4]);LX.push([...JF(4.8,-4.5),4.6,5],[...JF(11.5,-4.5),2.6,3.5],[...JF(41,56),3,6]);
  // أحواض العشب بحافة حجرية وخصل طويلة كما في الصورة
  const tf=[];let s=5;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(const p of BEDS){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let i=0;i<p.length;i+=2){x0=Math.min(x0,p[i]);x1=Math.max(x1,p[i]);y0=Math.min(y0,p[i+1]);y1=Math.max(y1,p[i+1]);const j=(i+2)%p.length,dx=p[j]-p[i],dy=p[j+1]-p[i+1];boxTo('pl',(p[i]+p[j])/2,(p[i+1]+p[j+1])/2,0,Math.hypot(dx,dy)+.3,.34,.38,Math.atan2(dy,dx),new T.Color(.93,.9,.84))}
    for(let y=y0;y<y1;y+=1.0)for(let x=x0;x<x1;x+=1.0){const X=x+r()*.9,Y=y+r()*.9;if([[.6,0],[-.6,0],[0,.6],[0,-.6]].every(q=>inP(p,X+q[0],Y+q[1])))tf.push([X,0,Y,r()*6,.7+r()*.6])}LOW=true;addSolid(p);LOW=false}
  {const P=[];for(let i=0;i<26;i++){const a=i*2.4,l=.35+r()*.45,h=.55+r()*.35,b=r()*.18,g=new T.BufferGeometry(),c=Math.cos(a),z=Math.sin(a),w=.018,m=[c*(b+l*.45),h*.85,z*(b+l*.45)],e=[c*(b+l),h*(.55+r()*.4),z*(b+l)],o=[c*b,0,z*b],t=[-z*w,0,c*w],V=(p,k)=>[p[0]+t[0]*k,p[1],p[2]+t[2]*k];g.setAttribute('position',new T.Float32BufferAttribute([...V(o,1),...V(o,-1),...V(m,-1),...V(o,1),...V(m,-1),...V(m,1),...V(m,1),...V(m,-1),...e],3));g.setAttribute('normal',new T.Float32BufferAttribute(Array(9).fill([0,1,0]).flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(Array(18).fill(.02),2));P.push([g,['#7f9a3c','#94ad48','#6b8733','#a8b85a'][i%4]])}
   instanced(merge(P),new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.8,envMapIntensity:.4}),tf,(o,it)=>{o.rotation.y=it[3];o.scale.setScalar(it[4]);return 0},62,false,26)}
  // الجزيرة: سور مسنن وساريتان والنافورة
  lmInst(B.fountain,[FNT],320);addSolid(circ(...FNT,8,16));for(let i=0;i<10;i++){const a=i*PI/5;LX.push([FNT[0]+Math.cos(a)*9.2,FNT[1]+Math.sin(a)*9.2,1.1,3])}
  const ml=[],p=RING.bay.island;for(let i=0;i<p.length;i+=2){const j=(i+2)%p.length,dx=p[j]-p[i],dy=p[j+1]-p[i+1],L=Math.hypot(dx,dy);if(L<1)continue;const n=Math.max(1,Math.round(L/2)),a=Math.atan2(dy,dx);for(let k=0;k<n;k++){const x=p[i]+dx*(k+.5)/n-dy/L*.6,y=p[i+1]+dy*(k+.5)/n+dx/L*.6;if(Math.hypot(x+112,y-535)<4||Math.hypot(x+152,y-575)<4||Math.hypot(x+71,y-556)<4)continue;ml.push([x,y,a,L/n/2]);LOW=true;rectSolid(x,y,L/n,.4,a);LOW=false}}lmInst(B.merlon,ml,130,40);
  const pl=[[-133,548],[-92,545]];lmInst(B.pole,pl,420);for(const q of pl)addSolid(circ(...q,1.1,8));
  // الساحة: الفانوس، وجدار المنقبي، ونفق الأنوار
  lmInst(B.lantern,[LTN],420);addSolid(circ(...LTN,4.2,6));for(let i=0;i<8;i++){const a=i*PI/4;LX.push([LTN[0]+Math.cos(a)*5.4,LTN[1]+Math.sin(a)*5.4,2.4,3.4])}
  {const x=-206,y=468,a=.45;lmInst(B.vault,[[x,y,a]],160);rectSolid(x-Math.sin(a)*2.1,y+Math.cos(a)*2.1,3.3,4.3,a);LX.push([x+Math.sin(a)*2,y-Math.cos(a)*2,.8,2.5])}
  inst('bench',[[-200,512,2.4],[-184,508,.3],[-160,508,-.2],[-142,498,2.9],[-120,484,.4],[FNT[0]+11.4,FNT[1],-PI/2],[FNT[0]-11.4,FNT[1],PI/2],[FNT[0],FNT[1]+11.4,0]].map(b=>{if(!blocked(b[0],b[1])){rectSolid(b[0],b[1],1.9,.7,b[2]);return b}}).filter(Boolean),90);
  buildTunnel()}
