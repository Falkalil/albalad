const solids=[],CS=14,hash=new Map(); // للتصادم
let LOW=false;
let HS_;function addSolid(p){const o={low:LOW,h:HS_,e:EL,g:GRN,p,x0:1e9,x1:-1e9,y0:1e9,y1:-1e9};for(let i=0;i<p.length;i+=2){o.x0=Math.min(o.x0,p[i]);o.x1=Math.max(o.x1,p[i]);o.y0=Math.min(o.y0,p[i+1]);o.y1=Math.max(o.y1,p[i+1])}solids.push(o);
  for(let a=Math.floor((o.x0-1)/CS);a<=Math.floor((o.x1+1)/CS);a++)for(let b=Math.floor((o.y0-1)/CS);b<=Math.floor((o.y1+1)/CS);b++){const k=a*4096+b;(hash.get(k)||hash.set(k,[]).get(k)).push(o)}}
const cell=(x,y)=>hash.get(Math.floor(x/CS)*4096+Math.floor(y/CS))||[];
function inside(p,x,y){let r=false;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2)if((p[i+1]>y)!==(p[j+1]>y)&&x<(p[j]-p[i])*(y-p[i+1])/(p[j+1]-p[i+1])+p[i])r=!r;return r}
/* عوائق الكاميرا المجسمة: مظلات ولوحات وأسقف لا تظهر في مخطط الجدران */
let CVX=null;async function cvLoad(){try{const b=new Uint8Array(await (await fetch('g/cam.bin?v=@CAM@')).arrayBuffer()),d=new DataView(b.buffer),pal=new Uint16Array(b.buffer.slice(24,536)),S=[];let o=536;for(let s=0;s<3;s++){const n=d.getUint32(s*8,true),e=o+d.getUint32(s*8+4,true),k=new Uint32Array(n),m=new Uint16Array(n);let v=0;for(let i=0;i<n;i++){let q=0,z=0,c;do{c=b[o++];q|=(c&127)<<z;z+=7}while(c>127);v+=q;k[i]=v}for(let i=0;i<n;i++)m[i]=pal[b[e+i]];o=e+n;S.push([k,m])}CVX=S}catch(e){}}
const cvGet=(S,k)=>{const K=S[0];let a=0,b=K.length-1;while(a<=b){const m=a+b>>1,v=K[m];if(v===k)return S[1][m];if(v<k)a=m+1;else b=m-1}return 0};
const camCar=(x,y,h)=>{if(h>1.75||ERA||RF||INS)return false;for(const L of[TR.cars,free_,PARK])for(const c of L)if(Math.abs(c.x-x)<3&&Math.abs(c.y-y)<3&&!c.gone&&inCar(c,x,y,.25))return true;return false};
const camVox=(x,y,h)=>{if(!CVX||RF||INS)return false;const l=Math.floor((h-.25)*4);if(l<-1||l>16)return false;const k=(Math.floor(y*4)+8192)*16384+Math.floor(x*4)+8192,b=l<0?1:(7<<l)>>1;return !!((cvGet(CVX[0],k)|cvGet(CVX[ERL],k))&b)};
const camHit=(x,y)=>RF?rBox(x,y):cell(x,y).some(o=>!o.low&&(!o.e||o.e===ERL)&&x>o.x0&&x<o.x1&&y>o.y0&&y<o.y1&&inside(o.p,x,y));
const blocked=(x,y)=>RF?!roofOK(x,y):cell(x,y).some(o=>(!o.e||o.e===ERL)&&x>o.x0&&x<o.x1&&y>o.y0&&y<o.y1&&inside(o.p,x,y));
function rectSolid(cx,cy,w,d,a){const c=Math.cos(a),s=Math.sin(a),p=[];for(const [u,v] of[[-1,-1],[1,-1],[1,1],[-1,1]])p.push(cx+u*w/2*c-v*d/2*s,cy+u*w/2*s+v*d/2*c);addSolid(p)}

