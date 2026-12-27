/* خطوة القيادة */
const FX=new KIT.FixedStep(),CT={gas:0,brake:0,steer:0,hand:false};
function driveStep(dt){const K=I.keys;let g=(K.KeyW||K.ArrowUp||I.gas)?1:0,b=(K.KeyS||K.ArrowDown||I.brk)?1:0,s=(K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0);if(I.mx||I.my){s=clamp(I.mx*1.25,-1,1);if(!g&&!b){if(I.my>.45)g=1;else if(I.my<-.55)b=1}}
  // السيارة تقف للناس ولا تصدمهم
  const cs=Math.cos(car.a),sn=Math.sin(car.a),vf=car.vf,rev=b&&vf<.6||vf<-.2;let stop=false;for(const f of near_){if(f.car)continue;const dx=f.x-car.x,dy=f.y-car.y,u=(dx*cs+dy*sn)*(rev?-1:1),v=Math.abs(dy*cs-dx*sn);if(u>1.5&&v<1.35&&u-2.9<vf*vf/18+Math.abs(vf)*.12+.35){stop=true;break}}
  if(stop){g=0;b=vf>.4?1:0;if(rev&&vf<0)g=1;if(sayHorn<=0){sayHorn=2.5;horn(.10)}}sayHorn-=dt;zoneT-=dt;CT.gas=g;CT.brake=b;CT.steer=s;CT.hand=!!K.Space||(stop&&Math.abs(vf)<1.2);
  let h=0;zoneHit=false;FX.run(dt,k=>{zoneHit=false;car.step(CT,k);if(zoneHit){if(car.hit>0&&zoneT<=0){zoneT=4;toast('الأزقة للمشاة، انزل وأكمل مشيًا')}car.hit=0}if(stop&&Math.abs(car.vf)<.5)car.vf=0;h=Math.max(h,car.hit)});hitF=h;if(h>2){thud(Math.min(.9,h*.07));shake=Math.min(1,shake+h*.05)}
  const ac=(car.vf-(car.pv||0))/(dt||1);car.pv=car.vf;car.dive=(car.dive||0)+(clamp(ac*.0035,-.03,.025)-(car.dive||0))*Math.min(1,dt*6);car.roll=(car.roll||0)+(clamp(car.w*car.vf*.0035,-.045,.045)-(car.roll||0))*Math.min(1,dt*6);
  {const c=Math.cos(car.a),s=Math.sin(car.a);for(const f of near_){if(f.car||f.driver)continue;const dx=f.x-car.x,dy=f.y-car.y,u=dx*c+dy*s,v=dy*c-dx*s;if(Math.abs(u)<2.75&&Math.abs(v)<1.3){for(const q of[v<0?-1.32:1.32,v<0?1.32:-1.32]){const X=car.x+c*u-s*q,Y=car.y+s*u+c*q;if(!blocked(X,Y)){f.x=X;f.y=Y;break}}}}}P.x=car.x;P.y=car.y;V.x=V.y=0;V.sp=0;walked+=0;lookT-=dt;if(lookT<=0&&car.speed>.6){const w=(car.vf<-1.2?car.a+PI:car.a)-PI/2;P.yaw+=wrap(w-P.yaw)*Math.min(1,dt*3.2);P.pitch+=(-.10-P.pitch)*Math.min(1,dt*2)}rumble()}
let shake=0;
