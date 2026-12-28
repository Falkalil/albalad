// الخريطة الكبيرة
const bc=$('map').firstElementChild,bg2=bc.getContext('2d'),B={x:0,y:0,s:1,sel:null};
function drawMap(){const d=Math.min(devicePixelRatio,2),w=innerWidth,h=innerHeight;if(bc.width!==w*d|0||bc.height!==h*d|0){bc.width=w*d;bc.height=h*d}const g=bg2,X=x=>w/2+(x-B.x)*B.s,Y=y=>h/2-(y-B.y)*B.s;g.setTransform(d,0,0,d,0,0);g.fillStyle='#e7dac0';g.fillRect(0,0,w,h);g.drawImage(base,X(-1095),Y(970),2400*B.s,1970*B.s);
  if(path.length){g.strokeStyle='#c2371f';g.lineWidth=4;g.setLineDash([8,6]);g.beginPath();g.moveTo(X(P.x),Y(P.y));for(const p of path)g.lineTo(X(p[0]),Y(p[1]));g.stroke();g.setLineDash([])}
  g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const used=[];
  const put=(t,x,y,f,c)=>{g.font=f;const tw=g.measureText(t).width/2+3;if(x<-50||x>w+50||used.some(u=>Math.abs(u[0]-x)<u[2]+tw&&Math.abs(u[1]-y)<17))return;used.push([x,y,tw]);g.strokeStyle='#fffaf0';g.lineWidth=4;g.strokeText(t,x,y);g.fillStyle=c;g.fillText(t,x,y)};
  for(const l of WORLD.lm){const x=X(l.x),y=Y(l.y);if(l.k&&B.s<1.05&&l!==B.sel)continue;g.beginPath();g.arc(x,y,l.k?6:7,0,7);g.fillStyle=l===B.sel?'#c2371f':l.k?'#b5651d':'#1f7a6b';g.fill();g.strokeStyle='#fff';g.lineWidth=2.5;g.stroke();put(l.n,x,y+18,(l.k?'15px':'18px')+' Lalezar, Tahoma',l.k?'#7a3f0e':'#2a1710')}
  if(B.s>.75){const s={};for(const r of WORLD.r)if(r[1]&&!s[r[1]]){s[r[1]]=1;const q=r[3],i=(q.length/4|0)*2;put(r[1],X(q[i]),Y(q[i+1]),'14px "IBM Plex Sans Arabic", Tahoma','#6b3a22')}}
  {const m=MS.now?MS.target(P):saleh;if(m){g.beginPath();g.arc(X(m.x),Y(m.y),9,0,7);g.fillStyle='#f0a020';g.fill();g.strokeStyle='#2a1710';g.lineWidth=2.5;g.stroke();put(MS.now?'هدف المهمة':'العم صالح',X(m.x),Y(m.y)-20,'18px Lalezar, Tahoma','#7a3a00')}}
  if(B.sel&&!B.sel.t){g.beginPath();g.arc(X(B.sel.x),Y(B.sel.y),8,0,7);g.fillStyle='#c2371f';g.fill();g.strokeStyle='#fff';g.lineWidth=3;g.stroke()}
  g.save();g.translate(X(P.x),Y(P.y));g.rotate(-P.yaw);g.fillStyle='#c2371f';g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(0,-13);g.lineTo(9,10);g.lineTo(0,5);g.lineTo(-9,10);g.closePath();g.stroke();g.fill();g.restore()}
function openMap(){endDrone();if(!playing)return;if(INS){toast('اخرج من المكان أولًا');return}I.mx=I.my=0;I.keys={};if(document.pointerLockElement)document.exitPointerLock();B.x=P.x;B.y=P.y;B.s=Math.max(.55,Math.min(innerWidth,innerHeight)/480);sel(null);$('map').hidden=false;drawMap()}
function sel(l){B.sel=l;$('mb').hidden=!l;$('mt').textContent=l?l.n:'اختر معلمًا أو أي مكان';$('ms').textContent=l?(l.t||'مكان اخترته على الخريطة.'):'المس الخريطة، وحرّكها بإصبعك، وكبّرها بإصبعين.'}
const mp=new Map();let mvd=0,pin=0;
bc.addEventListener('pointerdown',e=>{bc.setPointerCapture(e.pointerId);mp.set(e.pointerId,[e.clientX,e.clientY]);if(mp.size===1)mvd=0;pin=0});
bc.addEventListener('pointermove',e=>{const q=mp.get(e.pointerId);if(!q)return;const dx=e.clientX-q[0],dy=e.clientY-q[1];q[0]=e.clientX;q[1]=e.clientY;mvd+=Math.abs(dx)+Math.abs(dy);if(mp.size===1){B.x-=dx/B.s;B.y+=dy/B.s}else{const [a,b]=[...mp.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pin)B.s=clamp(B.s*d/pin,.45,5);pin=d;mvd=99}B.x=clamp(B.x,-630,600);B.y=clamp(B.y,-530,500);drawMap()});
const mup=e=>{if(!mp.delete(e.pointerId))return;pin=0;if(mvd<9&&e.type==='pointerup'){const x=B.x+(e.clientX-innerWidth/2)/B.s,y=B.y-(e.clientY-innerHeight/2)/B.s;let n=null;for(const l of WORLD.lm){const d=Math.hypot(l.x-x,l.y-y)*B.s;if(d<30&&(!n||d<n[1]))n=[l,d]}if(n)sel(n[0]);else{const f=free(x,y);sel(f<0?null:{n:'هذا المكان',x:f%GW+GX+.5,y:(f/GW|0)+GY+.5,s:[f%GW+GX+.5,(f/GW|0)+GY+.5]})}drawMap()}};
bc.addEventListener('pointerup',mup);bc.addEventListener('pointercancel',mup);bc.addEventListener('wheel',e=>{B.s=clamp(B.s*Math.exp(-e.deltaY*.0015),.45,5);drawMap()},{passive:true});
const favs=()=>{if($('mfav').firstChild)return;for(const n of['البيك','البصلي للأسماك','فرن الشيخ','مدرسة الفلاح','بيت نصيف','برحة قزاز','سوق المحمل','جامع الناغي','متحف الاتحاد','مسجد الجفالي','متحف البحر الأحمر']){const l=WORLD.lm.find(l=>l.n===n)||WORLD.lm.find(l=>l.n.includes(n));if(!l)continue;const b=document.createElement('button');b.textContent=n;b.onclick=()=>{B.x=l.x;B.y=l.y;B.s=Math.max(B.s,1.7);sel(l);drawMap()};$('mfav').append(b)}};
$('mini').onclick=()=>{favs();openMap()};$('mx').onclick=()=>$('map').hidden=true;
$('mw').onclick=()=>{goTo(B.sel);auto=false;autoUI();if(car){$('bAuto').hidden=true;reroute()}$('map').hidden=true};
function jump(l){endDrone();endSwing();offRoof();leave(true);if(sc)sc.v=0;[P.x,P.y]=collide(l.s[0],l.s[1]);V.x=V.y=0;if(l.t)P.yaw=Math.atan2(-(l.x-P.x),l.y-P.y);P.pitch=l.t?.12:0;HA.yaw=P.yaw+PI;camD=1;path=[];dest=null;auto=false;autoUI();$('bAuto').hidden=true;drawDots();carded=null}
$('mj').onclick=()=>{if(chNo()){$('map').hidden=true;return}jump(B.sel);$('map').hidden=true};
$('bAuto').onclick=()=>{auto=!auto;if(auto&&dest)goTo(dest,true);autoUI()};
$('bSc').onclick=()=>scoot();$('bRun').onclick=()=>{I.run=!I.run;$('bRun').setAttribute('aria-pressed',I.run)};$('bNight').onclick=()=>{if(!INS)setHour([17.6,20.5,9][isNight])};$('bView').onclick=()=>{if(DRN)return dBig();third=!third;$('bView').textContent=third?'من عيني':'من خلفي'};

