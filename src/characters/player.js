/* ---------- اللاعب ---------- */
const P={x:-9,y:-147,yaw:0,pitch:.05},V={x:0,y:0,sp:0},I={mx:0,my:0,run:false,keys:{}};let playing=false,bob=0,walked=0;
const LIM={x0:-1072,x1:1278,y0:-972,y1:948};let third=true,camD=3,camR=3.1;const SM={x:0,y:0},REDUCED=matchMedia('(prefers-reduced-motion:reduce)').matches;
// شق أضيق من الجسم بين مبنيين: جدار من جهتين متقابلتين
const seam=(x,y)=>[[1,0],[0,1],[.7,.7],[.7,-.7]].some(([a,b])=>camHit(x+a*.2,y+b*.2)&&camHit(x-a*.2,y-b*.2));
// r: نصف قطر الجسم. لا يُسمح بموضع داخل مبنى إن كان الموضع السابق خارجه (الدخول من بين مبنيين متلاصقين)
function collide(x,y,r=.36,cm=false){if(RF)return roofCol(x,y);const x0_=x,y0_=y;let hit=false;for(let it=0;it<6;it++){hit=false;for(const ox of[-1,0,1])for(const oy of[-1,0,1]){if(it&&(ox||oy))continue;for(const o of cell(x+ox*r,y+oy*r)){if(o.e&&o.e!==ERL||cm&&o.low||x<o.x0-r||x>o.x1+r||y<o.y0-r||y>o.y1+r)continue;const p=o.p,inn=inside(p,x,y);let bd=1e9,bx=0,by=0;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2){const dx=p[i]-p[j],dy=p[i+1]-p[j+1],t=clamp(((x-p[j])*dx+(y-p[j+1])*dy)/(dx*dx+dy*dy||1),0,1),qx=p[j]+dx*t,qy=p[j+1]+dy*t,d=Math.hypot(x-qx,y-qy);if(d<bd){bd=d;bx=qx;by=qy}}
      if(inn||bd<r){const s=inn?-1:1,L=bd||1e-4,ux=(x-bx)/L*s,uy=(y-by)/L*s,k=r+.001;x=bx+ux*k;y=by+uy*k;hit=true}}}if(!hit)break}if(cm)return camHit(x,y)?[x0_,y0_]:[x,y];if(!INS&&!DRN&&(camHit(x,y)||hit&&seam(x,y))&&!camHit(P.x,P.y)&&!seam(P.x,P.y))return [P.x,P.y];return INS?[x,y]:[clamp(x,LIM.x0,LIM.x1),clamp(y,LIM.y0,LIM.y1)]}
// ما يبرز من الواجهات بارتفاع الرأس (روشان أرضي، لوحة، درفة) يوقف الجسم، ولا يحبس من كان داخله
const headIn=(x,y)=>camVox(x,y,1.45),bodyStep=(ox,oy,x,y)=>{if(auto||RF||INS||!headIn(x,y)||headIn(ox,oy))return [x,y];if(!headIn(x,oy)&&!camHit(x,oy))return [x,oy];if(!headIn(ox,y)&&!camHit(ox,y))return [ox,y];return [ox,oy]};
function move(dt){if(SWG)return;if(MRD)return rideStep(dt);if(DRN)return droneStep(dt);if(car)return driveStep(dt);if(sc)return scootStep(dt);
  let fx=I.mx,fy=I.my;const K=I.keys;if(K.KeyW||K.ArrowUp)fy=1;if(K.KeyS||K.ArrowDown)fy=-1;if(K.KeyD)fx=1;if(K.KeyA)fx=-1;if(K.ArrowLeft)P.yaw+=dt*1.9;if(K.ArrowRight)P.yaw-=dt*1.9;
  let m=Math.hypot(fx,fy);if(m>1){fx/=m;fy/=m;m=1}const run=I.run||I.edge||K.ShiftLeft||K.ShiftRight||false,sp=run?4.5:1.7;
  let wx,wy;if(m>.05){if(auto){auto=false;autoUI()}const s=Math.sin(P.yaw),c=Math.cos(P.yaw);wx=(-s*fy+c*fx)*sp;wy=(c*fy+s*fx)*sp}
  else if(auto&&path.length){const q=path[0],dx=q[0]-P.x,dy=q[1]-P.y,d=Math.hypot(dx,dy);if(d<(path.length>1?(d>.45&&!clearLine([P.x,P.y],path[1])?.45:1.3):.8))path.shift();const v=(run?4.7:1.95);wx=dx/(d||1)*v;wy=dy/(d||1)*v;if(sideT>0){sideT-=dt;const q=.95*sideS;[wx,wy]=[wx*.35-wy*q,wy*.35+wx*q]}const ta=Math.atan2(-dx,dy);P.yaw+=Math.atan2(Math.sin(ta-P.yaw),Math.cos(ta-P.yaw))*Math.min(1,dt*2.6);P.pitch+=(.02-P.pitch)*dt}
  else wx=wy=0;
  const k=1-Math.exp(-dt*(wx||wy?(Math.hypot(wx,wy)>V.sp+.6?5.2:8.5):11));V.x+=(wx-V.x)*k;V.y+=(wy-V.y)*k;const d=Math.hypot(V.x,V.y)*dt,n=Math.max(1,Math.ceil(d/.25)),ox=P.x,oy=P.y;for(let i=0;i<n;i++){const a=P.x,b=P.y,q=collide(a+V.x*dt/n,b+V.y*dt/n);[P.x,P.y]=bodyStep(a,b,...q)}
  {const q=offCars(P.x,P.y);if(q)[P.x,P.y]=collide(q[0],q[1])}
  const real=Math.hypot(P.x-ox,P.y-oy);V.sp=real/(dt||1);walked+=real;const pb=bob;bob+=real*(PI/(V.sp>2.8?1.3:.78));if(Math.floor(pb/PI)!==Math.floor(bob/PI)&&real>0)foot();
  if(auto&&path.length&&V.sp<.4){stuck+=dt;if(stuck>.6){stuck=0;sideN=(sideN+1)%4;if(sideN===3&&dest){const q=path[0]||[P.x,P.y],d=Math.hypot(q[0]-P.x,q[1]-P.y)||1;for(const k of[.7,1.5]){const gx=Math.floor(P.x+(q[0]-P.x)/d*k-GX),gy=Math.floor(P.y+(q[1]-P.y)/d*k-GY);if(gx>0&&gy>0&&gx<GW-1&&gy<GHt-1&&!grid[gy*GW+gx]){grid[gy*GW+gx]=1;MK.push(gy*GW+gx)}}if(MK.length>7)unMark();goTo(dest,true)}sideS=sideN%2?1:-1;sideT=.55+sideN*.2}}else stuck=0;
}
let stuck=0,sideT=0,sideS=1,sideN=0;
