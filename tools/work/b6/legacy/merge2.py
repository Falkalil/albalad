# دمج نسختي اللعبة: الأساس هو النسخة الحيّة (بيت نصيف، القيادة، العم صالح) وفوقها الحياة والسيارات والوجوه
import re
s=open('base.html').read()
def r(a,b,cnt=False):
    global s
    
    if a not in s: open('/tmp/part.html','w').write(s); raise SystemExit('NOT FOUND: '+a[:140])
    s=s.replace(a,b)
L=open('life_patch.py').read();C=open('car_patch.py').read()
def stmt(src,start):
    """يستخرج عبارة r(...) كاملة تبدأ بنص معيّن"""
    i=src.index(start);j=src.index('\nr(',i+1) if '\nr(' in src[i+1:] else len(src);return src[i:j]
g=globals()
# 1) زحام بالشخصيات الجديدة
L_=L
r("ims.push('gia.webp','gib.webp','gic.webp');","pp.push('cat');ims.push('cat0.jpg','cat1.jpg','cat2.jpg','cat3.jpg','gia.webp','gib.webp','gic.webp');")
r("fetch('t/p_'+p+'.json')","fetch('t/'+(p==='cat'?'':'p_')+p+'.json')")
r("CREW={};let hero;","CREW={},FEM=new Set(['abaya','niqab','taupe','girl']),ACT=[];let hero,acX=1e9,acY=0;const kind=()=>{let u=rnd();for(const [n,w] of KINDS){if(u<w)return n;u-=w}return 'red'};\n// القريبون فقط يُحسبون كل إطار\nfunction refreshFolk(){if(Math.hypot(P.x-acX,P.y-acY)<9)return;acX=P.x;acY=P.y;ACT.length=0;for(const f of folk)if(!f.still||Math.abs(f.x-acX)<76&&Math.abs(f.y-acY)<76)ACT.push(f)}\n")
r("CREW[k]=person(k,26);","CREW[k]=person(k,CAP);")
r("function buildPeople(){","const CAP=34;function buildPeople(){")
r("for(let i=0;i<230;i++){let u=rnd(),k='red';for(const [n,w] of KINDS){if(u<w){k=n;break}u-=w}const r=rnd()<.6?","for(let i=0;i<430;i++){const k=kind(),r=rnd()<.72?")
i=L.index("  const still=(k,x,y,a,tk");j=L.index("  buildCats(roads,souq);");ST=L[i:j+len("  buildCats(roads,souq);")]
ST=ST.replace("['bare','youth','afri','clerk','casual','old','work']","['bare','casual','old','work','hood','bare']").replace("i<70","i<60")
ST=ST.replace("if(!blocked(X,Y))still(t,X,Y,","if(!blocked(X,Y)&&!onBig(X,Y,.8))still(t,X,Y,").replace("if(!blocked(X,Y))still(kind(),X,Y,","if(!blocked(X,Y)&&!onBig(X,Y,0))still(kind(),X,Y,").replace("if(inn||!blocked(X,Y))still(","if(inn||!blocked(X,Y)&&!onBig(X,Y,0))still(")
# زبائن عند محلات الذهب والصرافة
ST=ST.replace("  // حلقات حديث","  SPQ.forEach(q=>{const [x,,y,ry]=q,nx=Math.sin(ry),ny=-Math.cos(ry);if(q[5][0]!=='s'&&rnd()<.8)still(pick(['bare','casual','red']),x-nx*1.42-ny*(q[5][0]==='x'?.6:1)*(rnd()<.5?1:-1),y-ny*1.42+nx*.6,Math.atan2(nx,-ny),.3);if(rnd()<.55)for(let j=0;j<2;j++){const X=x+nx*.85-ny*(j-.5)*1.1,Y=y+ny*.85+nx*(j-.5)*1.1;if(!blocked(X,Y))still(kind(),X,Y,Math.atan2(-nx,ny)+R(-.3,.3),.3)}});\n  // حلقات حديث")
r("f.L=L;f.d=rnd()*L}","f.L=L;f.d=rnd()*L}\n"+ST)
r("for(const f of folk){const dd=","refreshFolk();for(const f of ACT){const dd=")
r("near=!car&&dd<1.25;","near=!car&&dd<1.25;if(f.still){if(dd>62||(dd>7&&(f.x-P.x)*fx+(f.y-P.y)*fy<-4)||Math.hypot(f.x-cam.position.x,f.y+cam.position.z)<1.15)continue;if(f.hx===undefined){f.hx=f.x;f.hy=f.y}let hm=[f.hx,f.hy];if(mov.length){const q=dodge(f,f.x,f.y);if(q)hm=q;else if(mov.some(c=>Math.hypot(c.x-f.hx,c.y-f.hy)<11))hm=[f.x,f.y]}f.x+=(hm[0]-f.x)*Math.min(1,dt*2.5);f.y+=(hm[1]-f.y)*Math.min(1,dt*2.5);const tg=near&&playing?Math.atan2(P.x-f.x,-(P.y-f.y)):f.a0+Math.sin(t*.21+f.ph*40)*.13;f.a+=wrap(tg-f.a)*Math.min(1,dt*3);const c=CREW[f.k];if(c.n>=CAP)continue;O.position.set(f.x,0,-f.y);O.rotation.set(0,f.a,0);O.scale.setScalar(f.s);O.updateMatrix();c.m.setMatrixAt(c.n,O.matrix);c.an.setXYZW(c.n,f.ph,0,0,(t/c.Ti+f.id)%1);c.n++;continue}")
r("if(dd>70||c.n>=22","if(dd>70||c.n>=CAP-1")
r("for(const k in CREW){const c=CREW[k];c.m.count=c.n;","stepCats(dt,t);for(const k in CREW){const c=CREW[k];c.m.count=c.n;")
# جسم القطط: دالة الشخصيات السابقة مع الفراء
o4=open('b4.html').read();a=o4.index("function person(k,cap");b=o4.index("const folk=[]",a);b=min(b,o4.index("const TM=[]",a));PET=o4[a:b].replace("function person(","function petBody(").replace("itex('weave',false)","itex('cat0',false)")
# 3) القطط
i=L.index("/* قطط الحي */");j=L.index("/* حركة المرور");CATJS=PET+L[i:j].replace("person('cat',","petBody('cat',").replace("i<64","i<70").replace("!c.calm&&dd<(car?6:V.sp>2.8?3.6:1.0)&&(V.sp>.4||car)&&c.st!==3","!c.calm&&dd<(car?6:V.sp>2.8?3.6:1.0)&&(V.sp>.4||car)&&c.st!==3")
# 4) السيارات
i=C.index("const CTY=");j=C.index("'''+s[b:]");CARJS="const TM=[],HLU={value:0};\n"+C[i:j].replace("const PARK=[];\n","").replace("o.dip||0","o.dive||0").replace("for(const o of PARK)drawCar(o);","for(const o of PARK)if(!o.gone)drawCar(o);").replace("function drawCars(L)","function drawFleet(L)")
CP=C[C.index("const CPN="):];CP=CP[:CP.index("\n/* الناس")]
r("const folk=[],KINDS=",CARJS+CP+"\n"+CATJS+"\nconst folk=[],KINDS=")
i=s.index("const wh=[];for(const X of[-1.32,1.36])");j=s.index("for(const c of cars){rectSolid(c[0],c[2],4.95,1.95,c[3]);PARK.push(")
k=s.index("}nasifSolids()",j)
s=s[:i]+"buildTraffic(CARS);\n  for(const c of cars){rectSolid(c[0],c[2],4.95,1.95,c[3]);PARK.push({x:c[0],y:c[2],a:c[3],type:pickCar(),paint:carPaint(),spin:rnd()*6,ref:[],solid:solids[solids.length-1]})}nasifSolids()"+s[k+len("}nasifSolids()"):]
# أقواس الكتلة الأصلية
i=s.index("function drawCars(){for(const c of CARG){");j=s.index("glow.visible=!!car&&isNight>0;")
s=s[:i]+"function drawCars(){const L=[...TR.cars,...free_];if(car)L.push(car);drawFleet(L);"+s[j:]
r("make:()=>({type:rnd()<.38?'suv':'sedan',paint:pick(PAINT)})","make:()=>({type:pickCar(),paint:carPaint()})")
r("const KIT=window.OW,","const KIT=window.OW;KIT.CARS.pickup={top:19,accel:4.6,brake:10,reverse:5,turn:1.5,grip:.17,slide:.05,L:5.2,W:1.95};const ")
r("SHL.value.setRGB(","HLU.value=[0,2.2,2.6][n];SHL.value.setRGB(")
r("if(rnd()<.45&&!nearTurn(x,y,r))cars.push","if(rnd()<.6&&!nearTurn(x,y,r))cars.push")
# 5) البسطات والنخيل
i=L.index("# ---------- بسطات السوق");STALL="\n".join(l for l in L[i:].split("\n") if not l.startswith('r("for(const f of folk){const dd="') and not l.startswith('r("const HI={};"')).replace("for(const q of st){q[4]=rnd()*3|0;","for(const q of st){if(inGold(q[0],q[2])){q[4]=9;continue}q[4]=rnd()*3|0;");exec(STALL,g)
# 6) كاميرا وذاكرة ومشي آلي
r("px=P.x+c*sR,py=P.y+s*sR,ok=!camHit(px,py)&&!camHit(P.x+c*(sR+.25),P.y+s*(sR+.25)),X=ok?px:P.x,Y=ok?py:P.y","px=SM.x+c*sR,py=SM.y+s*sR,ok=!camHit(px,py)&&!camHit(SM.x+c*(sR+.25),SM.y+s*(sR+.25)),X=ok?px:SM.x,Y=ok?py:SM.y")
r("if(third&&playing||!playing||car){","{const k=car||Math.hypot(SM.x-P.x,SM.y-P.y)>3?1:Math.min(1,dt*9);SM.x+=(P.x-SM.x)*k;SM.y+=(P.y-SM.y)*k}if(third&&playing||!playing||car){")
r("(car?Math.min(6,car.speed*.3):sc?sc.v*.55:0)","(REDUCED?0:car?Math.min(6,car.speed*.3):sc?sc.v*.55:HA.r*5)")
r("if(Math.abs(w-cam.fov)>.05){","if(Math.abs(w-cam.fov)>.05&&!window.__fov){")
r("let third=true,camD=3,camR=3.1;","let third=true,camD=3,camR=3.1;const SM={x:0,y:0},REDUCED=matchMedia('(prefers-reduced-motion:reduce)').matches;")
i=C.index("# ذاكرة الجوال");j=C.index("# البسطات والمظلات");exec(C[i:j],g)
for t in ('r("wx=dx/(d||1)*v;','r("if(stuck>1.2)','r("let stuck=0;"'):exec(stmt(C,t),g)
r("ims.push('cat0.jpg'","for(const k of['sedan','suv','pickup'])ims.push('car_'+k+'.jpg','car_'+k+'_m.jpg','car_'+k+'_n.jpg');ims.push('cat0.jpg'")
# 7) مهمات إضافية وقائمتها
r("  MS=new KIT.Missions(MI,","""  {const Lm=n=>WORLD.lm.find(l=>l.n.includes(n)),pts=a=>a.map(n=>{const l=Lm(n);return {id:n,x:l.s[0],y:l.s[1]}}),dr=(n,t,o)=>{const l=Lm(n),p=onRoad(null,l.s[0],l.s[1]);return Object.assign({do:'go',x:p.x,y:p.y,r:11,by:'car',text:t},o)};
   const l=Lm('مسجد الشافعي');let b=null;for(let r=9;r<24&&!b;r+=2)for(let k=0;k<16;k++){const a=k*PI/8,x=l.s[0]+Math.cos(a)*r,y=l.s[1]+Math.sin(a)*r;if(!blocked(x,y)&&!blocked(x+.6,y)&&!blocked(x-.6,y)){b=[x,y];break}}b=b||l.s;cats.push({c:1,hx:b[0],hy:b[1],x:b[0],y:b[1],a:1,st:1,t:1e9,tx:b[0],ty:b[1],ph:0,id:0,w:0,z:0,v:0,s:1.08,calm:1});
   MI.push({id:'photo',title:'مصوّر الرواشين',about:'زر خمسة من بيوت البلد القديمة',win:'زرت البيوت الخمسة كلها.',reward:60,steps:[{do:'visit',r:9,text:'زر البيوت القديمة',points:pts(['بيت نصيف','بيت باعشن','بيت المتبولي','بيت الشربتلي','بيت باخش'])}]},
    {id:'gates',title:'أبواب جدة',about:'مرّ على أبواب المدينة الثلاثة',win:'مررت على الأبواب الثلاثة.',reward:60,steps:[{do:'visit',r:14,text:'زر أبواب المدينة',points:pts(['باب جديد','باب مكة','باب شريف'])}]},
    {id:'cat',title:'القط الضائع',about:'قط برتقالي خرج من بيته قرب مسجد الشافعي',win:'وجدت القط، وأهله بانتظاره.',reward:40,steps:[{do:'visit',r:2.6,text:'اقترب من القط البرتقالي قرب مسجد الشافعي',points:[{id:'القط',x:b[0],y:b[1]}]}]},
    {id:'post',title:'بريد عاجل',about:'من مبنى البريد إلى باب جديد قبل انتهاء الوقت',win:'وصل الطرد في وقته.',reward:80,steps:[{do:'enter',text:'اركب أي سيارة واقفة'},dr('مبنى البريد','استلم الطرد من مبنى البريد'),dr('باب جديد','أوصل الطرد إلى باب جديد',{time:300})]})}
  MS=new KIT.Missions(MI,""")
r("toast('أخذت كيس '+m.id)","toast(MS.now&&MS.now.m.id==='saleh1'?'أخذت كيس '+m.id:'وصلت: '+m.id)")
r("else if(e==='pass'){clearRoute();panel(","else if(e==='pass'){clearRoute();if(m.id!=='saleh1')panel('أكملت المهمة',m.win+' كسبت '+num(m.reward)+' نقطة، ورصيدك '+num(MS.points)+'.','تم');else panel(")
r("else if(e==='fail'){clearRoute();if(car)car.vf=car.vl=0;panel(","else if(e==='fail'){clearRoute();if(car)car.vf=car.vl=0;if(m.id!=='saleh1')panel(m.title,w==='time'?'انتهى الوقت قبل الوصول.':'صدمات كثيرة في الطريق.','أعد المحاولة',()=>MS.start(m.id),'لاحقًا');else panel(")
r("n:c.id?'كيس '+c.id:MS.now.i===1?'السيارة':'باب مكة'","n:MS.now.m.id!=='saleh1'?(c.id||'هدف المهمة'):c.id?'كيس '+c.id:MS.now.i===1?'السيارة':'باب مكة'")
r("function thudOk(){","""function openMis(){const l=$('ml');l.textContent='';const N=MS.now;for(const m of MS.list){const b=document.createElement('button'),h=document.createElement('b'),p=document.createElement('span'),on=N&&N.m===m,dn=MS.done.has(m.id);h.textContent=m.title;p.textContent=on?'جارية الآن، المس لإلغائها':dn?'أكملتها':m.about||'يبدأها العم صالح في ساحة بيت نصيف';b.append(h,p);b.disabled=dn||!!N&&!on;b.onclick=()=>{$('mis').hidden=true;if(on){MS.now=null;tgt=null;clearRoute();toast('ألغيت المهمة')}else if(m.id==='saleh1'){goTo({n:'العم صالح',x:saleh.x,y:saleh.y,s:[saleh.x,saleh.y]})}else MS.start(m.id)};l.append(b)}$('mis').hidden=false}
$('bMis').onclick=()=>$('mis').hidden?openMis():$('mis').hidden=true;$('mq').onclick=()=>$('mis').hidden=true;
function thudOk(){""")
r('  <button id="bRun" aria-pressed="false">جري</button>\n</div>','  <button id="bRun" aria-pressed="false">جري</button>\n  <button id="bMis">مهمات</button>\n</div>\n<div class="ui" id="mis" hidden role="dialog" aria-label="المهمات"><h2>المهمات</h2><div id="ml"></div><button id="mq">إغلاق</button></div>')
r("#bAct{background:#c2371f!important}","#bAct{background:#c2371f!important}\n#mis{left:12px;right:12px;top:calc(140px + env(safe-area-inset-top));max-width:440px;max-height:62vh;overflow:auto;margin-inline:auto;background:var(--stone);color:var(--ink);border-radius:14px;padding:16px;z-index:14;box-shadow:0 8px 30px #0007;touch-action:pan-y}\n#mis h2{font-size:28px;margin-bottom:8px}#ml{display:grid;gap:10px;margin-bottom:12px}#ml button{display:block;width:100%;text-align:start;padding:10px 14px;background:var(--wood)}#ml b{display:block;font:400 20px Lalezar,Tahoma,sans-serif}#ml span{font-weight:400;font-size:14px}#ml button[disabled]{background:#cbb994;color:var(--ink)}#mq{background:#dccbad;color:var(--ink)}\n.drv #bMis{display:none}")

r("s=MI[0].steps[MS.now.i];","s=MS.now.m.steps[MS.now.i];")
r("، الصدمات ${num(MS.now.hits)} من ${num(s.maxHits)}`","${s.maxHits?`، الصدمات ${num(MS.now.hits)} من ${num(s.maxHits)}`:''}`")
r("if(MS.now&&MS.now.i===0)for(const s of SACK)","if(MS.now&&MS.now.m.id==='saleh1'&&MS.now.i===0)for(const s of SACK)")
r("for(const f of folk)if(f.x&&Math.hypot(f.x-P.x,f.y-P.y)<95)near_.push(f);","for(const f of ACT)if(f.x&&Math.hypot(f.x-P.x,f.y-P.y)<95)near_.push(f);")
r("if(Math.hypot(x+6,y+150)<17||Math.hypot(x+137,y-412)<30)return;","if(Math.hypot(x+6,y+150)<17||Math.hypot(x+137,y-412)<30||onBig(x,y,3.2)||inGold(x,y))return;")
r("a:c[3],type:pickCar()","a:c[3]+(rnd()<.5?PI:0),type:pickCar()")

# الطرق تُبنى أولًا، ثم تُزال أي سيارة واقفة في مسار المرور حتى لا ينقطع شارع
r("RD=KIT.buildRoads(R_,{blocked,bounds:LIM});","for(const c of PARK)dropSolid(c.solid);RD=KIT.buildRoads(R_,{blocked,bounds:LIM});{const q={},hit=new Set(),run=p=>{for(let s=0;s<=p.length;s+=1.5){p.at(s,q);for(const c of PARK)if(Math.abs(c.x-q.x)<5&&Math.abs(c.y-q.y)<5&&inCar(c,q.x,q.y,.95))hit.add(c)}};for(const l of RD.lanes){run(l.path);for(const k of l.next)run(k.path)}for(const c of PARK)hit.has(c)?c.gone=true:parkSolid(c)}")
r("{id:'post',title:'بريد عاجل',about:'من مبنى البريد إلى باب جديد قبل انتهاء الوقت'","{id:'post',title:'طرد عاجل',about:'من عمارة الملكة إلى باب شريف قبل انتهاء الوقت'")
r("dr('مبنى البريد','استلم الطرد من مبنى البريد'),dr('باب جديد','أوصل الطرد إلى باب جديد',{time:300})","dr('عمارة الملكة','استلم الطرد من أمام عمارة الملكة'),dr('باب شريف','أوصل الطرد إلى باب شريف',{time:300})")

# لا يتداخل جسم السيارة مع أحد
r("P.x=car.x;P.y=car.y;V.x=V.y=0;V.sp=0;walked+=0;","{const c=Math.cos(car.a),s=Math.sin(car.a);for(const f of near_){if(f.car||f.driver)continue;const dx=f.x-car.x,dy=f.y-car.y,u=dx*c+dy*s,v=dy*c-dx*s;if(Math.abs(u)<2.75&&Math.abs(v)<1.3){for(const q of[v<0?-1.32:1.32,v<0?1.32:-1.32]){const X=car.x+c*u-s*q,Y=car.y+s*u+c*q;if(!blocked(X,Y)){f.x=X;f.y=Y;break}}}}}P.x=car.x;P.y=car.y;V.x=V.y=0;V.sp=0;walked+=0;")
r("والناس وحركتهم من مكتبة Microsoft Rocketbox (برخصة MIT) مع تعديل.","والناس وحركتهم من مكتبة Microsoft Rocketbox (برخصة MIT) مع تعديل، والسيارات من Mint (CC0) بعد إزالة العلامات.")
s=s.replace("window.__g={folk,","window.__g={save:()=>{sv=24;save()},cats,folk,",1)
open('index.html','w').write(s);print(len(s))
