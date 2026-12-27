"""مدرسة الفلاح على صورها، والبيك بواجهة وعمود لوحة ولوحات إرشاد، وأماكن سريعة في الخريطة"""
s=open('index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:raise SystemExit(f'p7 {c}!={n}: {a[:130]}')
    s=s.replace(a,b)
# ---- الفلاح ----
r("return Math.abs(u)<19&&v>-30&&v<16}","return u>-21&&u<33&&v>-30&&v<16.5}")
i=s.index("{const U=[[-15.1,-12.1],[-3.1,-12.1]");j=s.index("LOW=false}",i)+len("LOW=false}")
s=s[:i]+"""{const B=(u,v,w,d)=>rectSolid(...falW(u,v),w,d,FAL.a);B(-2,-9,34,8);B(19.7,-10.35,9.4,.7);B(27.7,-.45,6.6,23.9);B(-11.3,3.5,7.4,17);B(11.3,3.5,7.4,17);B(0,-4.5,15.2,1.9);LOW=true;for(const g of[-1,1]){B(g*8.35,13.4,13.3,.4);B(g*15,12.7,.3,1.5);for(let i=0;i<5;i++)B(g*5.95,.2+i*2.9,.3,.3);B(g*1.5,12.55,.12,1.6)}for(const u of[-2.9,0,2.9])B(u,.59,.3,.3);for(const u of[-3.6,-1.4,1])for(const v of[2.6,7.6])B(u,v,1.7,.42);B(4.2,4.5,.9,.9);B(6.5,-13.4,1.1,.6);B(5.3,-13.42,.34,.34);B(7.7,-13.42,.34,.34);LOW=false}"""+s[j:]
i=s.index("for(const u of[-11,-6,6,11])LX.push([...falW(u,-14.5)");j=s.index("[...falW(0,-2.6),3.4,1.8]);",i)+len("[...falW(0,-2.6),3.4,1.8]);")
s=s[:i]+"for(const u of[-15,-8,6,12])LX.push([...falW(u,-14.6),3.2,2.2]);LX.push([...falW(-.5,-14.4),3.4,2.8],[...falW(19.7,-12.6),4.2,3.2],[...falW(0,4),3.4,3.0],[...falW(-6,8),3.2,1.8],[...falW(6,8),3.2,1.8],[...falW(-9,14.4),3,1.8],[...falW(9,14.4),3,1.8]);"+s[j:]
r("T1('مدرسة الفلاح',92,122,'#f6eccf');T1('تأسست عام ١٣٢٣هـ',182,52,'#e2bd63');","T1('مدرسة الفلاح الابتدائية',92,104,'#f6eccf');T1('أسسها محمد علي زينل رحمه الله  •  ١٣٢٣هـ',182,46,'#e2bd63','IBM Plex Sans Arabic');")
r("sg(FAL.x,FAL.y,FAL.a,4.6,1.04,0,10.05,13.17,0,230);","sg(FAL.x,FAL.y,FAL.a,6.3,1.42,19.75,6.0,10.775,0,230);")
r("s:falW(0,-16),t:'أسسها الحاج محمد علي زينل عام ١٣٢٣هـ (١٩٠٥م). مبنى من دورين بالحجر المنقبي على شكل حرف U حول فناء، فوق مدخله قبة بصلية وكرات نحاسية.'","s:falW(-.5,-16.8),t:'أسسها الحاج محمد علي زينل عام ١٣٢٣هـ (١٩٠٥م) في حارة المظلوم. جدار طويل بشبابيك شيش خضراء وباب منقوش، وخلفه فناء المبنى التاريخي وقبته الخضراء.'")
# ---- البيك: على موقعه في النخلة الذهبية، بواجهة ظاهرة ----
r("const sq=SQK[n];if(n==='البصلي للأسماك'){","""const sq=SQK[n];if(n==='البيك'){const p=WORLD.b[257][0],dx=p[2]-p[0],dy=p[3]-p[1],o={x:p[0]+dx*.42,y:p[1]+dy*.42,a:Math.atan2(dy,dx)},W=atW(o);used.push(W(-6,0),W(0,0),W(6,0));lmAdd(LMD.falah.baik,o.x,o.y,o.a);rectSolid(...W(0,1.3),15,2.6,o.a);rectSolid(...W(-9.6,4.2),.6,2,o.a);LOW=true;for(const u of[-2.2,2.2])rectSolid(...W(u,4.1),.3,1.5,o.a);for(const u of[-6.9,6.9])rectSolid(...W(u,3.4),.6,.6,o.a);LOW=false;
   led('البيك',...W(-2.3,2.94),4.3,6.6,o.a,{r:300,f:'270px Lalezar, Tahoma',c:'#ffffff',d:1});led('ALBAIK',...W(3.4,2.94),4.26,6.6,o.a,{r:260,f:'600 170px Georgia, serif',c:'#ffd45a',d:1});for(const g of[1,-1]){led('البيك',...W(-9.6+g*.25,4.2),8.95,4.6,o.a+g*PI/2,{r:330,f:'300px Lalezar, Tahoma',c:'#ffffff',d:1.1});led('ALBAIK',...W(-9.6+g*.25,4.2),7.72,4.4,o.a+g*PI/2,{r:240,f:'600 180px Georgia, serif',c:'#ffd45a',d:1.1})}
   for(const u of[-5,0,5])LX.push([...W(u,3.6),2.8,3.4]);LX.push([...W(-9.6,5.6),5,2.5]);BAIK={...o,W};WORLD.lm.push({k,n,x:o.x,y:o.y,s:W(0,4.4),t:'مطعم دجاج مقرمش جداوي، جنوب سوق المحمل على موقعه في الخريطة. ادخل واطلب من البائع.',g:[la,lo]});return}
  if(n==='البصلي للأسماك'){""")
r("function findPlaces(){","let BAIK=null;\nfunction findPlaces(){")
r("function buildCafes(){buildSouq();","""function guidePosts(){if(BAIK)for(const [x,y,a] of[[-404.5,-213,PI],[-424,-300,PI],[-456,-398,PI],[-398,-172.5,PI]])for(let k=0,X=x,Y=y;k<40;k++){if(!blocked(X,Y)&&!onBig(X,Y,.3)){const d=Math.round(Math.hypot(BAIK.x-X,BAIK.y-Y)/10)*10;post(X,Y,a,'البيك ↑','جنوبًا على بعد '+num(d)+' متر','#a3121d',1.5);addSolid(circ(X,Y,.08,5));break}X=x+Math.cos(k*2.4)*k*.35;Y=y+Math.sin(k*2.4)*k*.35}}
function buildCafes(){buildSouq();guidePosts();""")
# ---- أماكن سريعة في شاشة الخريطة ----
r('<div id="mp"><span','<div id="mp"><div id="mfav"></div><span')
r("$('mini').onclick=openMap;","""const favs=()=>{if($('mfav').firstChild)return;for(const n of['البيك','البصلي للأسماك','فرن الشيخ','مدرسة الفلاح','بيت نصيف','برحة قزاز','سوق المحمل','جامع الناغي','متحف الاتحاد','مسجد الجفالي','متحف البحر الأحمر']){const l=WORLD.lm.find(l=>l.n===n)||WORLD.lm.find(l=>l.n.includes(n));if(!l)continue;const b=document.createElement('button');b.textContent=n;b.onclick=()=>{B.x=l.x;B.y=l.y;B.s=Math.max(B.s,1.7);sel(l);drawMap()};$('mfav').append(b)}};
$('mini').onclick=()=>{favs();openMap()};""")
r("</style>","#mfav{display:flex;gap:8px;overflow-x:auto;padding:2px 0 10px;scrollbar-width:none;touch-action:pan-x;-webkit-overflow-scrolling:touch}#mfav::-webkit-scrollbar{display:none}#mfav button{flex:none;min-height:40px;padding:0 14px;font-size:14px;white-space:nowrap}\n</style>")
open('index.html','w').write(s)
