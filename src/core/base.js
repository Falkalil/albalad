const $=i=>document.getElementById(i),T=THREE,PI=Math.PI,KEY='balad3d-2';
let seed=1448;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,pick=a=>a[rnd()*a.length|0],R=(a,b)=>a+rnd()*(b-a);
const clamp=(v,a,b)=>v<a?a:v>b?b:v,num=n=>Math.round(n).toLocaleString('ar-SA-u-nu-latn');

