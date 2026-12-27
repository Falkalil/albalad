/* قطط الحي */
const cats=[],CATS=[];
function buildCats(roads,souq){for(let i=0;i<70;i++){const r=pick(rnd()<.6?souq:roads),q=r[3],j=2*(rnd()*(q.length/2-1)|0),u=rnd(),dx=q[j+2]-q[j],dy=q[j+3]-q[j+1],l=Math.hypot(dx,dy)||1,o=R(.30,.46)*r[2]*(rnd()<.5?1:-1),x=q[j]+dx*u-dy/l*o,y=q[j+1]+dy*u+dx/l*o;if(blocked(x,y))continue;const n=rnd()<.3?2:1;for(let k=0;k<n;k++)cats.push({c:rnd()*4|0,hx:x,hy:y,x:x+k*.5,y:y+k*.3,a:rnd()*6.3,st:rnd()<.5?1:rnd()<.5?2:0,t:R(2,12),tx:x,ty:y,ph:rnd(),id:rnd(),w:0,z:0,v:0,s:R(.92,1.12)})}}
function stepCats(dt){if(!CATS.length)return;for(const c of CATS)c.n=0,c.dm=1e9;const fx=-Math.sin(P.yaw),fy=Math.cos(P.yaw);
  for(const c of cats){const dx=c.x-P.x,dy=c.y-P.y,dd=Math.hypot(dx,dy);if(dd>48)continue;c.t-=dt;
    // تهرب من اللاعب إذا جرى نحوها
    if(!c.calm&&dd<(car?6:V.sp>2.8?3.6:1.0)&&(V.sp>.4||car)&&c.st!==3){c.st=3;c.t=R(1.2,2.2);const a=Math.atan2(dy,dx)+R(-.6,.6);c.tx=c.x+Math.cos(a)*5;c.ty=c.y+Math.sin(a)*5}
    if(c.t<0){const u=rnd();c.st=c.st===0||c.st===3?(u<.62?1:2):(u<.6?0:c.st);c.t=c.st?R(6,18):R(4,9);if(c.st===0){const a=rnd()*6.3,r=R(1.5,4.5);c.tx=c.hx+Math.cos(a)*r;c.ty=c.hy+Math.sin(a)*r}}
    const mv=c.st===0||c.st===3,gx=c.tx-c.x,gy=c.ty-c.y,gd=Math.hypot(gx,gy);let sp=mv?(c.st===3?3.4:.55):0;if(mv&&gd<.25){c.t=Math.min(c.t,.01);sp=0}
    c.v+=(sp-c.v)*Math.min(1,dt*5);if(c.v>.03&&gd>.05){const ta=Math.atan2(gx,-gy);c.a+=Math.atan2(Math.sin(ta-c.a),Math.cos(ta-c.a))*Math.min(1,dt*6);const nx=c.x+Math.sin(c.a)*c.v*dt,ny=c.y-Math.cos(c.a)*c.v*dt;if(blocked(nx,ny)){c.tx=c.hx;c.ty=c.hy;c.t=Math.min(c.t,1.5);if(c.st===3){c.st=1;c.t=4}}else{c.x=nx;c.y=ny}}
    const k=Math.min(1,dt*3.2);c.w+=((mv?1:0)-c.w)*k;c.z+=((c.st===2?1:0)-c.z)*k;const M=CATS[c.c];c.ph=(c.ph+(c.w>.3?c.v*dt/(M.stride*c.s*(c.v>1.5?1.9:1)):dt/5))%1;c.id=(c.id+dt/M.Ti)%1;
    if(M.n>=16||(dd>5&&dx*fx+dy*fy<-3))continue;M.dm=Math.min(M.dm,dd);O.position.set(c.x,.012,-c.y);O.rotation.set(0,c.a,0);O.scale.setScalar(c.s);O.updateMatrix();M.m.setMatrixAt(M.n,O.matrix);M.an.setXYZW(M.n,c.ph,c.w,c.z,c.id);M.n++}
  for(const M of CATS){M.m.count=M.n;M.m.instanceMatrix.needsUpdate=M.an.needsUpdate=true;M.shells.forEach((x,i)=>{x.count=M.n;x.visible=M.dm<8&&M.n>0&&(POST.q>1||i%2===0)})}}

