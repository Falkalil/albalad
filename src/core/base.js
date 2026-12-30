const $=i=>document.getElementById(i),T=THREE,PI=Math.PI,KEY='balad3d-2';
let seed=1448;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,pick=a=>a[rnd()*a.length|0],R=(a,b)=>a+rnd()*(b-a);
const clamp=(v,a,b)=>v<a?a:v>b?b:v,num=n=>Math.round(n).toLocaleString('ar-SA-u-nu-latn');
/* ذاكرة سفاري: الآيفون والآيباد يغلقان الصفحة إذا تجاوزت حدًا من الذاكرة، والأندرويد أوسع بكثير.
   THRIFT: تُفرَّغ كل لوحة رسم من الذاكرة بعد رفعها إلى كرت الشاشة، وتُصغّر لوحات الأسماء والخريطة. ‎?ios للاختبار على أي جهاز */
const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||/Mac/.test(navigator.userAgent)&&navigator.maxTouchPoints>1;
const THRIFT=IOS||/[?&]ios/.test(location.search),VER='30.12-1',cvFree=c=>{c.width=c.height=0},cvUp=(t,c)=>{if(!THRIFT)return t;c.q_=(c.q_||0)+1;t.onUpdate=()=>{t.onUpdate=null;if(!--c.q_)cvFree(c)};return t};
/* الوضع الخفيف LITE: كروت الشاشة الضعيفة (مثل Adreno 610 في Redmi Pad SE). خامات وإضاءة مبسطة، ومسافات أقصر، بلا ظلال متحركة ولا انعكاس.
   يُحدد مرة عند الفتح: من اسم كرت الشاشة، أو لأن الجهاز عجز في المرة السابقة (KEY-lite)، أو ‎?lite للاختبار */
const GPU_=(()=>{try{const g=document.createElement('canvas').getContext('webgl'),e=g.getExtension('WEBGL_debug_renderer_info'),n=String(g.getParameter(e?e.UNMASKED_RENDERER_WEBGL:g.RENDERER));const l=g.getExtension('WEBGL_lose_context');l&&l.loseContext();return n}catch(e){return ''}})(),
 GPUn=(/(Adreno[^,)]*\)? ?\d+|Mali-\w+|PowerVR[^,)]*|Xclipse \d+|Apple[^,)]*|SwiftShader)/.exec(GPU_)||[GPU_])[0].replace('(TM) ','').slice(0,32),
 /* إن أغلق سفاري الصفحة أثناء اللعب بقيت العلامة -try، فتُفتح المرة التالية بالوضع الخفيف. تُمسح العلامة عند الخروج العادي، ويُنسى الأمر مع كل نسخة جديدة */
 CRASH=IOS&&(()=>{try{const k=KEY+'-try',c=KEY+'-crash',L=localStorage;if(L.getItem(k)===VER)L.setItem(c,VER);const set=()=>{try{document.hidden?L.removeItem(k):L.setItem(k,VER)}catch(e){}};set();document.addEventListener('visibilitychange',set);addEventListener('pagehide',()=>{try{L.removeItem(k)}catch(e){}});addEventListener('pageshow',set);return L.getItem(c)===VER}catch(e){return false}})(),
 LITE=/[?&]lite/.test(location.search)||CRASH||/Adreno[^\d]*([345]\d\d|6[01]\d)\b|Mali-(T|4|G3|G5[127])|PowerVR/.test(GPU_)||(()=>{try{return localStorage.getItem(KEY+'-lite')==='1'}catch(e){return false}})();
