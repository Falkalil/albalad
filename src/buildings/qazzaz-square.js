/* برحة قزاز: عمارة قزاز، بوابة سوق المحمل، الزير والمرش والنافورة، والبسطات */
const BRH={x0:-536,x1:-404,y0:-131,y1:-103.6},inBrh=(x,y,m=0)=>x>BRH.x0-m&&x<BRH.x1+m&&y>BRH.y0-m&&y<BRH.y1+m,ZEER=[-431,-117.5],MRSH=[-468,-117.5],FNT8=[-504,-117.5],BOOTH=[],FLAGS=[],FANS=[];
{const drop=new Set([371,372,373,376,377,378,379,381,384]);RING.b=RING.b.filter((b,i)=>!drop.has(i));
 GZI=WORLD.b.length;WORLD.b.push([[-494,-161,-456,-161,-456,-134.6,-460.6,-130,-494,-130],6,4,'00000','عمارة قزاز']);LMSKIP.add(GZI);LMSKIP.add(267);
 WORLD.b.push([[-519,-103.2,-450,-103.1,-450,-80,-519,-80],2,13,'1000',0]);WORLD.b[266][3]='1011';
 const L=n=>WORLD.lm.find(l=>l.n===n);Object.assign(L('مركز قزاز'),{n:'مركز الفيصلية',t:'مركز تجاري منخفض ممتد شمال برحة قزاز، تظلل دكاكينه مظلة عريضة.'});WORLD.b[272][4]='مركز الفيصلية';
 Object.assign(L('برحة قزاز'),{x:-468,y:-117,s:[-446,-113],t:'ساحة مبلطة أمام عمارة قزاز وبوابة سوق المحمل. فيها الزير الحجري ومجسم المرش والنافورة المثمنة، وتمتلئ بالبسطات في رمضان.'});
 WORLD.lm.push({n:'عمارة قزاز',x:-475,y:-146,b:GZI,s:[-453.5,-127.5],t:'عمارة قزاز للعطور على البرحة، بأعمدة محززة ومزهريات بارزة على جدارها وعقود مضيئة في دورها الأرضي.',g:[21.4843284,39.1830608]})}
var GZI;
// البصلي مبنى قائم بذاته على موقعه، وفرن الشيخ على شارع الذهب
const BSL={x:280,y:62.45,a:Math.atan2(-2.1,18.2)},FRS={x:-286,y:218,a:1.745},CLR=[[-289,217.6,7.6,7.2],[-467,-485,9.5,14]],SQV=[],MKS=[],MKZ=[];
const atW=o=>{const c=Math.cos(o.a),s=Math.sin(o.a);return(u,v)=>[o.x+u*c+v*s,o.y+u*s-v*c]}; // v إلى الخارج
{LMSKIP.add(392);const W=atW(FRS);LMSKIP.add(WORLD.b.length);WORLD.b.push([[...W(-5,0),...W(5,0),...W(5,-7),...W(-5,-7)],1,4,'00000','فرن الشيخ']);
 WORLD.lm.push({k:'r',n:'فرن الشيخ',x:FRS.x,y:FRS.y,s:W(-.4,3.6),t:'فرن شعبي على شارع الذهب منذ عام ١٩٢٠م، اشتهر بالعيش الحب. واجهته مبنية على صورته، وموضعه هنا تقريبي.',g:[21.4875315,39.184746]});
 WALK.push([[-376,-163.4,-403.5,-164.4],3.4],[[-161,-143.2,-131.5,-142.4],3.4]);const z=WALK.slice(-2);z[0][0].z=[3.7,20.9,-388.5,-164];z[1][0].z=[5.8,21.6,-147.5,-142.9]}
function clearBarha(){const St=(x,y,m)=>x>-495-m&&x<-455+m&&y>-162-m&&y<-129+m,bad=(x,y,m)=>inBrh(x,y,m)||St(x,y,m)||x>-520-m&&x<-449&&y>-104&&y<-79+m;
  const hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(bad(p[i],p[i+1],.5))return true;return inside(p,-468,-117)||inside(p,-475,-146)};for(const k of['lawn','path'])GREEN[k]=GREEN[k].filter(w=>!hit(w));
  const ft=(q,n,d)=>{const o=[];for(let i=0;i<q.length;i+=n)if(!bad(q[i]/d,q[i+1]/d,1.6))for(let k=0;k<n;k++)o.push(q[i+k]);return o};for(const n in GREEN.t)GREEN.t[n]=ft(GREEN.t[n],4,10);for(const k of['pits','bench'])GREEN[k]=ft(GREEN[k],3,1);GREEN.lamps=ft(GREEN.lamps,3,10)}
function buildBarha(){const D=LMD.qazzaz,a0=Math.atan2(.0499,-.99875),oct=(x,y,r)=>Array.from({length:8},(_,i)=>[x+r*Math.cos(PI/8+i*PI/4),y+r*Math.sin(PI/8+i*PI/4)]).flat(),one=(k,x,y,ry,r)=>{for(const G of LU(D[k]))instanced(lmGeo(D[k],G),lmMat(G.m),[[x,0,y,ry]],(o,it)=>{o.rotation.y=it[3];return 0},r,G.m!=='emis')};
  lmAdd(D.store,-470,-130,0);lmAdd(D.gate,-419.7,-133.05,a0);
  one('zeer',...ZEER,.4,260);addSolid(oct(...ZEER,4.25));one('marash',...MRSH,-.5,320);addSolid(oct(...MRSH,4.4));one('font8',...FNT8,0,200);addSolid(oct(...FNT8,3.15));
  // خطوط البلاط المتقاطعة
  {const V=[],K=[],add=(x0,y0,x1,y1)=>{const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy),nx=-dy/L*.55,ny=dx/L*.55;for(const [x,y] of[[x0-nx,y0-ny],[x1-nx,y1-ny],[x1+nx,y1+ny],[x0-nx,y0-ny],[x1+nx,y1+ny],[x0+nx,y0+ny]]){V.push(x,.06,-y);K.push(x/2.4,y/2.4)}};for(let x=-532;x<-420;x+=14){add(x,-125.5,x+14,-109.5);add(x,-109.5,x+14,-125.5)}for(const y of[-126.4,-108.6])add(-532,y,-420,y);
   const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(V,3));g.setAttribute('uv',new T.Float32BufferAttribute(K,2));g.setAttribute('normal',new T.Float32BufferAttribute(V.map((_,i)=>i%3===1?1:0),3));const m=new T.MeshStandardMaterial({map:mats.st.map,roughness:.8,envMapIntensity:.4,color:new T.Color('#fff4dc').convertSRGBToLinear()});m.polygonOffset=true;m.polygonOffsetFactor=0;m.polygonOffsetUnits=-72;m.side=T.DoubleSide;const q=new T.Mesh(g,m);q.receiveShadow=true;q.renderOrder=7;scene.add(q)}
  // البسطات صفّان متقابلان
  {const S=[[],[],[]];let i=0;for(const [y,ry] of[[-109.0,0],[-125.3,PI]])for(let x=-524;x<=-449;x+=8.2){if(y<-120&&x>-462)continue;const k=i++%3;S[k].push([x,0,y,ry]);BOOTH.push({k,x,y,ry});rectSolid(x,y,3.9,2.7,ry);const f=ry?1:-1;LX.push([x-.8,y+f*1.5,2.1,1.5],[x+.8,y+f*1.5,2.1,1.5],[x,y-f*.2,2.0,1.1])}S.forEach((L,k)=>{const B=D['booth'+k];for(const G of LU(B))instanced(lmGeo(B,G),lmMat(G.m),L,(o,it)=>{o.rotation.y=it[3];return 0},95,G.m!=='emis',30)})}
  // حبال اللمبات والأعلام
  {const N=[];for(let i=0;i<15;i++){const x=-530+i*8,n=i%2;N.push([x,n?-104.6:-128.6,n?5.2:5.9])}for(const [x,y] of N)if(y<-120&&(x>-456||x<-520)||y>-110)POL.push([x,y,6]),rectSolid(x,y,.2,.2,0);
   for(let i=0;i+1<N.length;i++){const a=N[i],b=N[i+1];if(i%2)hang(a,b,.9,.8);const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy),n=Math.round(L/.62);let p=null;for(let k=0;k<=n;k++){const t=k/n,q=[a[0]+dx*t,a[2]+.35+(b[2]-a[2])*t-4*.8*t*(1-t),-(a[1]+dy*t)];if(p)LN.push(...p,...q);p=q;if(k&&k<n&&k%2)FLAGS.push([q[0],q[1],-q[2],Math.atan2(dy,dx),(i*3+k)%5]);if(k%9===4)FANS.push([q[0],q[1],-q[2]])}}
   const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-.15,0,0,.15,0,0,0,-.46,.05],3));g.setAttribute('normal',new T.Float32BufferAttribute([0,0,1,0,0,1,0,0,1],3));['#a5284d','#e07b2c','#6a2350','#d9a63c','#c04a35'].forEach((c,k)=>instanced(g,new T.MeshStandardMaterial({color:new T.Color(c).convertSRGBToLinear(),side:T.DoubleSide,roughness:.9}),FLAGS.filter(f=>f[4]===k),(o,it)=>{o.rotation.y=it[3];return 0},130,false,40))}
  for(let x=-514;x<-458;x+=4.7)LX.push([x,-128.4,2.2,2.4]);for(let y=-157;y<-137;y+=4.7)LX.push([-454.4,y,2.2,2.2]);LX.push([-456.5,-130.5,2.8,4]);for(let u=-13;u<14;u+=4.3)LX.push([-419.7+u,-131.2-u*.05,2.0,2.6]);
  for(let i=0;i<6;i++){const a=i*PI/3;LX.push([ZEER[0]+Math.cos(a)*5,ZEER[1]+Math.sin(a)*5,.8,1.8],[MRSH[0]+Math.cos(a)*5,MRSH[1]+Math.sin(a)*5,.8,1.8])}
  led('قــــزاز',-458.0,-132.0,19.3,4.6,2.356,{c:'#3a332c',gl:0,d:.3});led('GAZZAZ',-458.0,-132.0,16.4,3.6,2.356,{c:'#8fdcff',sh:'rgba(80,190,255,.95)',f:'700 104px Georgia, serif'});led('قزاز   GAZZAZ',-458.02,-132.02,4.12,3.3,2.356,{c:'#fff6e4',f:'600 92px "IBM Plex Sans Arabic", Georgia'});
  led('سوق المحمل',-419.65,-132.9,4.55,6.4,a0,{c:'#ffe6b0',sh:'rgba(255,190,90,.8)'})}
function barhaFolk(still){for(const b of BOOTH){const f=b.ry?1:-1,n=folk.length;still('vend',b.x-.2,b.y-f*.25,b.ry,.5);folk[n].shop=[10,8,9][b.k];const c=pick(['red','white','casual','abaya','niqab','taupe','hood','boy']);const p=[b.x+R(-.9,.9),b.y+f*2.15];if(!blocked(...p))still(c,...p,b.ry+PI+R(-.25,.25),.4)}
  for(const [x,y,a] of[[-446,-121,.6],[-444.6,-121.8,2.4],[-487,-116,1],[-485.6,-117,3.4],[-436,-110.4,2],[-424,-126.5,2.9],[-452.6,-126.3,-.7]])if(!blocked(x,y))still(pick(['red','white','old','abaya','casual']),x,y,a,.5)}
function buildMahmal(){const D=LMD.mahmal;lmAdd(D.mahmal,-400,-187,0);
  const x=-380.6,y=-163.6,a=PI/2+.05,c=Math.cos(a),s=Math.sin(a);for(const G of LU(D.qabil))instanced(lmGeo(D.qabil,G),lmMat(G.m),[[x,0,y,a]],(o,it)=>{o.rotation.y=it[3];return 0},260);
  for(const u of[-2.55,2.55])rectSolid(x+c*u,y+s*u,1.3,3.4,a);LX.push([x-3,y,3,2.2]);
  for(let i=0;i<4;i++)for(const v of[-1.8,1.8])LX.push([-405.1+i*5,-187+v,7.6,3.4]);
  WORLD.lm.push({n:'جسر المحمل',x:-397.6,y:-187,s:[-403.6,-196],t:'جسر زجاجي بعقد نصف دائري كبير من الغرانيت الوردي، يربط مبنيي المحمل فوق طريق الملك عبدالعزيز.',g:[21.4838108,39.1837618]})}
function buildGates(){
  const stone=mats.st;
  for(const l of WORLD.lm.filter(l=>l.w)){if(l.n!=='باب جديد'){stoneGate(l);continue}const a=l.a*PI/180,w=l.w,G=new T.Group(),one=l.n==='باب شريف',H=one?8.6:7.6,th=one?3.4:4.2;
    const s=new T.Shape();s.moveTo(-w/2,0);s.lineTo(w/2,0);s.lineTo(w/2,H);s.lineTo(-w/2,H);s.closePath();
    const arcs=one?[[0,5.2,6.6]]:[[0,5,5.9],[-w*.27,2.7,4.3],[w*.27,2.7,4.3]];for(const [x,ww,hh] of arcs){const h=new T.Path(),r=ww/2;h.moveTo(x-r,0.001);h.lineTo(x-r,hh-r);h.absarc(x,hh-r,r,PI,0,true);h.lineTo(x+r,0.001);h.closePath();s.holes.push(h)}
    const g=new T.ExtrudeGeometry(s,{depth:th,bevelEnabled:false,curveSegments:14});g.translate(0,0,-th/2);const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)/3.4,u.getY(i)/3.4);
    const P=[[g,'#fff6e2']];
    for(let x=-w/2+.5;x<=w/2-.4;x+=1.25)for(const z of[-1,1])P.push([bx(.7,.8,.4,x,H+.4,z*(th/2-.2)),'#fff0d4']);P.push([bx(w+.3,.3,th+.35,0,H-.5,0),'#eedcb8']);
    if(!one)for(const x of[-w/2,w/2]){const t=new T.CylinderGeometry(2.5,2.9,9.4,14);t.translate(x,4.7,0);P.push([t,'#fff3da']);for(let k=0;k<9;k++){const q=k*PI*2/9;P.push([bx(.8,.85,.8,x+Math.cos(q)*2.2,9.8,Math.sin(q)*2.2),'#fff0d4'])}}
    else for(const x of[-w/2+.9,w/2-.9])P.push([bx(1.9,H+1.2,th+.7,x,(H+1.2)/2,0),'#fff3da']);
    const m=new T.Mesh(merge(P),stone);m.castShadow=m.receiveShadow=true;m.position.set(l.x,0,-l.y);m.rotation.y=a;scene.add(m);
    const xs=[-w/2-(one?0:2.6)];for(const [x,ww] of [...arcs].sort((p,q)=>p[0]-q[0]))xs.push(x-ww/2,x+ww/2);xs.push(w/2+(one?0:2.6));
    for(let i=0;i<xs.length;i+=2){const c=(xs[i]+xs[i+1])/2;rectSolid(l.x+c*Math.cos(a),l.y+c*Math.sin(a),xs[i+1]-xs[i],th,a)}}
}
function buildMinarets(){
  const mk=(b,x,y,H,col,oct)=>{const P=[[bx(3.4,H*.34,3.4,0,H*.17,0),col]];const sh=(r0,r1,h,z,n)=>{const g=new T.CylinderGeometry(r1,r0,h,n);g.translate(0,z+h/2,0);P.push([g,col])};
    sh(1.55,1.4,H*.26,H*.34,oct?8:16);sh(1.5,2.2,.8,H*.6,12);sh(2.2,2.2,.9,H*.6+.8,12);sh(1.15,1.05,H*.18,H*.6+1.6,oct?8:16);sh(1.1,1.6,.6,H*.78+1.6,12);sh(1.6,1.6,.7,H*.78+2.2,12);sh(.8,.75,H*.08,H*.78+2.9,12);const d=new T.SphereGeometry(.95,14,8,0,PI*2,0,PI/2);d.scale(1,1.7,1);d.translate(0,H*.86+2.9,0);P.push([d,col]);sh(.06,.03,1.8,H*.86+4.4,6);
    const m=new T.Mesh(merge(P),oct?mats.st:mats.pl);m.position.set(x,0,-y);m.castShadow=m.receiveShadow=true;scene.add(m);rectSolid(x,y,3.4,3.4,0)};
  for(const [n,H,c,o] of[['مسجد الشافعي',0,'shafii',true],['مسجد المعمار',0,'mimar',false],['مسجد عكاش',18,'#ffffff',false],['مسجد المغربي',16,'#fff4de',true]]){const l=WORLD.lm.find(l=>l.n===n),p=WORLD.b[l.b][0];let best=null;for(let i=0;i<p.length;i+=2){const x=p[i]+(l.x-p[i])*.2,y=p[i+1]+(l.y-p[i+1])*.2,s=Math.hypot(p[i]-l.s[0],p[i+1]-l.s[1]);if(!best||s<best[2])best=[x,y,s]}if(H)mk(l,best[0],best[1],H,c,o);else{const j=Math.atan2(p[3]-p[1],p[2]-p[0]);lmAdd(LMD[c],best[0],best[1],j);rectSolid(best[0],best[1],o?5:3.6,o?5:3.6,j);for(let t=0;t<16;t++){const a=t*PI/8,R=o?5.2:4.2;LX.push([best[0]+Math.cos(a)*R,best[1]+Math.sin(a)*R,.6,3],[best[0]+Math.cos(a)*(o?4.6:3.4),best[1]+Math.sin(a)*(o?4.6:3.4),15,2.2])}}}
}

