/* التحكم: عصا عائمة يسارًا، ونظر يمينًا */
const C=$('c'),stk=$('stick'),kn=stk.firstElementChild;let sj=null,lk=null;
C.addEventListener('pointerdown',e=>{if(!playing)return;audio();C.setPointerCapture(e.pointerId);if(e.pointerType==='mouse'){lk={id:e.pointerId,x:e.clientX,y:e.clientY};try{const r=C.requestPointerLock&&C.requestPointerLock();if(r&&r.catch)r.catch(()=>{})}catch(_){}return}
  if(!sj&&e.clientX<innerWidth*.45&&e.clientY>innerHeight*.35){sj={id:e.pointerId,x:e.clientX,y:e.clientY};{const h=stk.offsetWidth/2;stk.style.left=e.clientX-h+'px';stk.style.bottom='auto';stk.style.top=e.clientY-h+'px'}}else if(!lk)lk={id:e.pointerId,x:e.clientX,y:e.clientY}});
C.addEventListener('pointermove',e=>{if(document.pointerLockElement===C){look(e.movementX*.0023,e.movementY*.0023);return}
  if(sj&&e.pointerId===sj.id){let dx=e.clientX-sj.x,dy=e.clientY-sj.y;const d=Math.hypot(dx,dy),m=stk.offsetWidth*.387;if(d>m){dx*=m/d;dy*=m/d}kn.style.transform=`translate(${dx}px,${dy}px)`;I.mx=dx/m;I.my=-dy/m;I.edge=d>m*1.75;kn.style.background=I.edge?'#1f7a6b':'';if(d<7)I.mx=I.my=0}
  else if(lk&&e.pointerId===lk.id){look((e.clientX-lk.x)*.0052,(e.clientY-lk.y)*.0045);lk.x=e.clientX;lk.y=e.clientY}});
const up=e=>{if(sj&&e.pointerId===sj.id){sj=null;I.mx=I.my=0;I.edge=false;kn.style.background='';kn.style.transform='';stk.style.cssText=''}if(lk&&e.pointerId===lk.id)lk=null};C.addEventListener('pointerup',up);C.addEventListener('pointercancel',up);
const LK={x:0,y:0};function lookStep(dt){if(!LK.x&&!LK.y)return;const k=REDUCED?1:1-Math.exp(-dt*24),a=LK.x*k,b=LK.y*k;LK.x=Math.abs(LK.x-a)<1e-5?0:LK.x-a;LK.y=Math.abs(LK.y-b)<1e-5?0:LK.y-b;look_(a,b)}
function look(dx,dy){if(window.__fast)return look_(dx,dy);LK.x+=dx;LK.y+=dy}
function look_(dx,dy){lookT=1.4;P.yaw-=dx;P.pitch=clamp(P.pitch-dy,car?-.6:third?-.75:-1.2,car?.12:third?.95:1.35)}
addEventListener('keydown',e=>{if(!playing)return;if(e.code==='KeyV'){if(!car||DRN)$('bView').click();return}if(e.code==='KeyB'){if(!e.repeat)scoot();return}if(e.code==='KeyM'){$('map').hidden?openMap():$('map').hidden=true;return}if(e.code==='Escape')$('map').hidden=true;if(!$('map').hidden)return;if(e.code==='KeyF'||e.code==='KeyE'){if(!e.repeat)act();return}if(e.code==='Space'&&e.target.tagName!=='BUTTON'){I.keys.Space=true;e.preventDefault()}if(/^(Arrow|Key[WASD]|Shift)/.test(e.code)){I.keys[e.code]=true;if(e.code.startsWith('Arrow'))e.preventDefault()}});
addEventListener('keyup',e=>I.keys[e.code]=false);addEventListener('blur',()=>I.keys={});
addEventListener('contextmenu',e=>e.preventDefault());

