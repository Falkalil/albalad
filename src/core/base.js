const $=i=>document.getElementById(i),T=THREE,PI=Math.PI,KEY='balad3d-2';
let seed=1448;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,pick=a=>a[rnd()*a.length|0],R=(a,b)=>a+rnd()*(b-a);
const clamp=(v,a,b)=>v<a?a:v>b?b:v,num=n=>Math.round(n).toLocaleString('ar-SA-u-nu-latn');
/* الوضع الخفيف LITE: كروت الشاشة الضعيفة (مثل Adreno 610 في Redmi Pad SE). خامات وإضاءة مبسطة، ومسافات أقصر، بلا ظلال متحركة ولا انعكاس.
   يُحدد مرة عند الفتح: من اسم كرت الشاشة، أو لأن الجهاز عجز في المرة السابقة (KEY-lite)، أو ‎?lite للاختبار */
const GPU_=(()=>{try{const g=document.createElement('canvas').getContext('webgl'),e=g.getExtension('WEBGL_debug_renderer_info'),n=String(g.getParameter(e?e.UNMASKED_RENDERER_WEBGL:g.RENDERER));const l=g.getExtension('WEBGL_lose_context');l&&l.loseContext();return n}catch(e){return ''}})(),
 GPUn=(/(Adreno[^,)]*\)? ?\d+|Mali-\w+|PowerVR[^,)]*|Xclipse \d+|Apple[^,)]*|SwiftShader)/.exec(GPU_)||[GPU_])[0].replace('(TM) ','').slice(0,32),
 LITE=/[?&]lite/.test(location.search)||/Adreno[^\d]*([345]\d\d|6[01]\d)\b|Mali-(T|4|G3|G5[127])|PowerVR/.test(GPU_)||(()=>{try{return localStorage.getItem(KEY+'-lite')==='1'}catch(e){return false}})();
