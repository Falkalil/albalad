/* ---------- الدورة ---------- */
let dtS=16;const DPR_=devicePixelRatio||1,LVS=[{q:1,pr:.8,fk:.5,sh:0},{q:1,pr:.95,fk:.62,sh:1},{q:1,pr:1.2,fk:.8,sh:1},{q:1,pr:1.5,fk:1,sh:1},{q:2,pr:MOB||TBL?1.75:2,fk:1,sh:1}];let LV=MOB?2:TBL?3:4,lvUp=0,lvMax=4;try{const v=JSON.parse(localStorage.getItem(KEY+'-lv'));if(v>=0&&v<5)LV=Math.max(1,v)}catch(e){}if(window.__fast)LV=4;
/* الوضوح: اختيار اللاعب من القائمة. 0 سلس (دقة منخفضة ومؤثرات أقل)، 1 متوازن (الدقة تتبع مستوى الأداء)، 2 عالٍ (دقة ثابتة قريبة من دقة الشاشة)،
   3 أقصى (دقة الشاشة كاملة وكل المؤثرات وظلال أدق، ولا تنخفض إلا تحت 22 إطارًا).
   في العالي تنخفض المؤثرات أولًا عند البطء، ثم الدقة درجة درجة عبر prK */
const CQN=['سلس','متوازن','عالٍ','أقصى'];let CQ=1,prK=1;try{const v=JSON.parse(localStorage.getItem(KEY+'-cq'));if(v===0||v===2||v===3)CQ=v}catch(e){}if(CQ===0){LV=Math.min(LV,2);lvMax=2}if(CQ===3)LV=4;
const prOf=n=>{const q=LVS[n].pr;return CQ===3?Math.min(Math.max(DPR_,2),Math.sqrt(9e6/(innerWidth*innerHeight)))*prK:CQ===2?Math.max(Math.min(DPR_,q),(DPR_<1.5?1.5:Math.min(DPR_,2.5))*prK):Math.min(DPR_,CQ?q:Math.min(q,1))};
function setCQ(n){CQ=n;prK=1;lvMax=n?4:2;ft=20;ftN=-40;try{localStorage.setItem(KEY+'-cq',n)}catch(e){}shRes();setLv(n===3?4:n?LV:Math.min(LV,2))}
function shRes(){const s=!MOB||CQ===3?2048:1024,h=sun.shadow;if(h.mapSize.x===s)return;h.mapSize.set(s,s);if(h.map){h.map.dispose();h.map=null}shX=1e9}
function setLv(n,keep){LV=n;const L=LVS[n];POST.q=L.q;FK=L.fk;const p=prOf(n);if(p!==pr){pr=p;size()}cull(1);FT.x=1e9;FM.x=1e9;if(!L.sh&&sun.castShadow){NOSH=true;sun.castShadow=false;for(const m of Object.values(mats))m.needsUpdate=true}if(keep)try{localStorage.setItem(KEY+'-lv',n)}catch(e){}}
let pr=prOf(LV);function size(){const w=innerWidth,h=innerHeight;renderer.setPixelRatio(pr);renderer.setSize(w,h,false);if(POST.size)POST.size(Math.round(w*pr),Math.round(h*pr));cam.aspect=w/h;cam.fov=w<h?78:66;cam.updateProjectionMatrix();if(DRN)DRN.n=0;if(!$('map').hidden)drawMap()}addEventListener('resize',size);
let last=0,hud=0,ft=16,ftN=0,sx=1e9,sy=1e9;
let FK=1,NOSH=false;function cullV(){igStep();const x=cam.position.x,y=-cam.position.z,a=-Math.sin(P.yaw),b=Math.cos(P.yaw),{up,h}=wedge(.08),ch=Math.cos(h),sh=Math.sin(h);for(const f of far)if(!f.st){if(!f.on){f.m.visible=false;continue}const dx=f.x-x,dy=f.y-y,r=(f.R||50),w=dx*a+dy*b;f.m.visible=up||w>-r&&Math.abs(dx*b-dy*a)*ch-w*sh<r+4}}
function cull(all){FARU.m.value=58*(FK<1?.75:1)-2;FARU.r.value=146*FK-5;if(all){igX=1e9;igJ=null}lodStep();for(const f of far)f.m.visible=f.on=Math.hypot(f.x-cam.position.x,f.y+cam.position.z)<f.r*FK&&(!f.e||f.e===ERL)}
function frame(ms){requestAnimationFrame(frame);if(CINE){last=ms;return}if(SNAP&&playing){tick(.0001,ms/1000);cine();return}const raw=ms-last;last=ms;if(document.hidden)return;dtS+=(clamp(raw,0,50)-dtS)*(Math.abs(raw-dtS)<9?.22:1);const dt=clamp(dtS/1000,0,.05),t=ms/1000;tick(dt,t);
  // تقييم مستمر: ينزل مستوى عند البطء، ويرتفع عند الراحة
  if(playing&&raw<200&&window.__late){ft=ft*.95+raw*.05;ftN++;if(CQ===3&&prK>.6){if(ftN>120&&ft>45){ftN=-40;ft=20;prK-=.15;setLv(LV)}}else if(CQ===2&&LV<3&&prK>.6&&ftN>70&&ft>27){ftN=-40;ft=20;prK-=.15;setLv(LV)}else if(ftN>70&&ft>(LV>1?24:29)&&LV>0){ftN=-40;lvMax=LV-1;ft=20;setLv(LV-1,true)}else if(ftN>420&&ft<18.6&&LV<lvMax){ftN=0;setLv(LV+1,true)}}}
/* مسافة الكاميرا خلف اللاعب. كانت تقفز إلى رأسه إطارات قليلة كلما مرّ عمود أو أصيص أو زاوية بينهما، فيختفي ويظهر (وميض).
   الآن: تختار الكتف الأوسع، وتتجاهل العائق الرفيع العابر، وتقترب بتدرج ما دام مكانها خاليًا، وتقفز فقط إن صارت داخل جدار */
const CMS={k:.42,s:.42,t:0,v:true};
const cHard=(x,y,s,c)=>camHit(x,y)||camHit(x+c*.2,y+s*.2)||camHit(x-c*.2,y-s*.2),cSoft=(x,y,z,s,c)=>!car&&(camCar(x,y,z)||camVox(x,y,z)||camVox(x+c*.2,y+s*.2,z)||camVox(x-c*.2,y-s*.2,z)),cHt=q=>RZ+Math.max(.35,(car?1.75:1.62)-Math.sin(P.pitch)*q);
function camRay(X,Y,s,c,cp,want,pass){let hard=want,a=0,b=0;for(let q=.3;q<=want+.25;q+=.15){const x=X+s*q*cp,y=Y-c*q*cp;if(cHard(x,y,s,c)){hard=Math.max(.35,q-.35);break}if(q>.5&&cSoft(x,y,cHt(q),s,c)){if(!a)a=q;b=q}}
  const thin=a&&b-a<.8&&hard>b+.3;return [!a?hard:thin&&pass?hard:Math.min(hard,Math.max(.35,a-.35)),a]}
function camFit(s,c,cp,want,dt){const at=k=>{const x=SM.x+c*k,y=SM.y+s*k,e=k<0?-.25:.25;return k&&(camHit(x,y)||camHit(x+c*e,y+s*e))?[SM.x,SM.y]:[x,y]};
  if(car||!playing){const [X,Y]=at(car?0:.75),d=camRay(X,Y,s,c,cp,want,0)[0];camD+=(d-camD)*(d<camD?1:Math.min(1,dt*4));CMS.v=true;return [X,Y]}
  const pass=CMS.t<.45,rk=k=>camRay(...at(k),s,c,cp,want,pass)[0];{let b=rk(CMS.k);if(b<want*.75)for(const k of[.42,0,-.42])if(k!==CMS.k){const q=rk(k);if(q>b+.5){b=q;CMS.k=k}}}
  CMS.s+=(CMS.k-CMS.s)*Math.min(1,dt*6);const [X,Y]=at(CMS.s),[d,a]=camRay(X,Y,s,c,cp,want,pass);CMS.t=a?CMS.t+dt:Math.max(0,CMS.t-dt*3);
  if(d<camD){const n=d+(camD-d)*Math.exp(-dt*11),x=X+s*n*cp,y=Y-c*n*cp;camD=cHard(x,y,s,c)||cSoft(x,y,cHt(n),s,c)?d:n}else camD+=(d-camD)*Math.min(1,dt*4);
  return [X,Y]}
// ظهور الشخصية بهامش بين الاختفاء والعودة حتى لا ترمش
const camSee=()=>{CMS.w=(camD>.95)===CMS.v?0:(CMS.w||0)+dtS/1000;if(CMS.v?camD<.72:camD>.95&&CMS.w>.25){CMS.v=!CMS.v;CMS.w=0}return CMS.v};
function tick(dt,t){
  lookStep(dt);  if(playing&&$('map').hidden)move(dt);
  if(!playing){P.yaw=2.72+Math.sin(t*.16)*.16;HA.yaw=.15}
  const b=playing?Math.abs(Math.sin(bob))*.045*Math.min(1,V.sp/3):0;{const k=car||Math.hypot(SM.x-P.x,SM.y-P.y)>3?1:Math.min(1,dt*9);SM.x+=(P.x-SM.x)*k;SM.y+=(P.y-SM.y)*k}if(DRN)droneCam(t);else if(third&&playing||!playing||car){const s=Math.sin(P.yaw),c=Math.cos(P.yaw),cp=Math.cos(P.pitch),want=car?6.6+car.speed*.07:playing?camR+(sc?.5+sc.v*.09:0):2.6,[X,Y]=camFit(s,c,cp,want,dt);{let cx=X+s*camD*cp,cy=Y-c*camD*cp,cz=RZ+Math.max(.35,(car?1.75:1.62)-Math.sin(P.pitch)*camD);if(!RF&&!INS&&playing){[cx,cy]=collide(cx,cy,.55,true);if(!car&&camVox(cx,cy,cz)){let ok=false;for(let q=camD-.15;q>.5&&!ok;q-=.15){const x=X+s*q*cp,y=Y-c*q*cp,z=cHt(q);const w=collide(x,y,.55,true);if(!cHard(x,y,s,c)&&!camVox(...w,z)&&!camHit(...w)){[cx,cy]=w;cz=z;camD=q;ok=true}}if(!ok)for(const [e,f] of[[SM.x,SM.y],[P.x,P.y],[P.x-s*.25,P.y+c*.25],[P.x+s*.5,P.y-c*.5]])if(!camHit(e,f)&&!camVox(e,f,cz=RZ+1.62)){cx=e;cy=f;camD=Math.min(camD,.35);break}}}cam.position.set(cx,cz,-cy)}cam.rotation.set(P.pitch,P.yaw,0);if(shake>0){shake=Math.max(0,shake-dt*1.4);const q=shake*shake;cam.position.y+=Math.sin(t*71)*.12*q;cam.rotation.z=Math.sin(t*53)*.03*q}{const w=(innerWidth<innerHeight?78:66)+(REDUCED?0:car?Math.min(6,car.speed*.3):sc?sc.v*.55:HA.r*5);if(Math.abs(w-cam.fov)>.05&&!window.__fov){cam.fov+=(w-cam.fov)*Math.min(1,dt*3);cam.updateProjectionMatrix()}}}
  else{camD=0;const q=RF||INS?[P.x,P.y]:collide(P.x,P.y,.55,true);cam.position.set(q[0],RZ+1.68+b,-q[1]);cam.rotation.set(P.pitch,P.yaw,0)}sky.position.copy(cam.position);
  if(Math.hypot(P.x-sx,P.y-sy)>4){sx=P.x;sy=P.y;nearLights();sun.target.position.set(sx,0,-sy);sun.position.set(sx,0,-sy).addScaledVector(SD,130);cull();
    if(pts.length){const n=lamps.map(l=>[l,Math.hypot(l[0]-P.x,l[2]-P.y)]).sort((a,b)=>a[1]-b[1]);pts.forEach((p,i)=>n[i]&&p.position.set(n[i][0][0],3.7,-n[i][0][2]))}}
  if($('map').hidden)play(dt,t);stepPeople(dt,t);
  for(const {m,l} of tags){const d=Math.hypot(P.x-l.x,P.y-l.y);const o=clamp((130-d)/40,0,1)*clamp((d-34)/12,0,1);m.visible=playing&&o>0;m.material.opacity=o*.92;const s=clamp(d*.075,2.2,8);m.scale.set(s,s/4,1)}
  hud-=dt;msgT-=dt;if(playing&&hud<0&&$('map').hidden){hud=.12;mini();checkLm();$('wn').textContent=whereAmI();let s;if(msgT>0)s=msg;else if(dest&&path.length){const L=pathLen();if(L<4&&!MS.now){path=[];dest=null;auto=false;autoUI();$('bAuto').hidden=true;drawDots();toast('وصلت')}s=(car?num(car.speed*3.6)+' كم/س، ':'')+'إلى '+dest_(dest)+'، باقٍ '+num(L)+' م'}else if(car)s=num(car.speed*3.6)+' كم في الساعة';else if(sc&&sc.v>.5)s=num(sc.v*3.6)+' كم في الساعة';else s=`مشيت ${num(walked)} م، وزرت ${seenL.size} من ${WORLD.lm.length} مكانًا`;$('ws').textContent=s;save()}
  WIND.value=REDUCED?0:t;boatStep(t);if(SND&&(hud&1)===0)SND.upd();{const yw=P.yaw;FT.update(cam.position.x,-cam.position.z,yw);FM.update(cam.position.x,-cam.position.z,yw);stepBlades(P.x,P.y)}cullV();GI.giC.value.copy(cam.position);warmStep();if(!window.__nd){if(DRN)dRender(t);else POST.render()}}
