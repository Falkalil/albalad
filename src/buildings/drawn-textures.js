/* ---------- الخامات: ترسم كلها في المتصفح ---------- */
const FH=3.6,GH=4.2,BAY=4;
function cv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');return [c,g]}
let aniso=4;
function tex(c,srgb=true){const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=aniso;if(srgb)t.encoding=T.sRGBEncoding;return t}
function noise(g,w,h,n,a,dark='60,45,30',light='255,250,240'){for(let i=0;i<n;i++){const s=Math.pow(rnd(),2.5)*w/16+1.5;g.fillStyle=`rgba(${rnd()<.55?dark:light},${rnd()*a*.6})`;g.beginPath();g.ellipse(rnd()*w,rnd()*h,s,s*R(.3,1),rnd()*3,0,7);g.fill()}}
function stains(g,w,h,n){for(let i=0;i<n;i++){const x=rnd()*w,l=R(h*.1,h*.5),y=rnd()*h*.6,q=g.createLinearGradient(0,y,0,y+l);q.addColorStop(0,`rgba(80,62,44,${R(.05,.2)})`);q.addColorStop(1,'rgba(80,62,44,0)');g.fillStyle=q;g.fillRect(x,y,R(3,16),l)}}
function blocks(g,w,h,bw,bh,a){for(let y=0,r=0;y<h;y+=bh,r++)for(let x=-(r%2)*bw/2;x<w;x+=bw){g.fillStyle=`rgba(${rnd()<.5?'120,92,58':'255,246,225'},${rnd()*a})`;g.fillRect(x+1,y+1,bw-2,bh-2);g.strokeStyle='rgba(95,72,46,.33)';g.lineWidth=1.4;g.strokeRect(x,y,bw,bh)}}
function lattice(g,x,y,w,h,col,gap=7){g.fillStyle=col[1];g.fillRect(x,y,w,h);g.strokeStyle=col[0];g.lineWidth=2.1;g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.beginPath();for(let i=-h;i<w+h;i+=gap){g.moveTo(x+i,y);g.lineTo(x+i+h,y+h);g.moveTo(x+i,y+h);g.lineTo(x+i+h,y)}g.stroke();g.restore();g.lineWidth=4;g.strokeRect(x,y,w,h)}

const SIGN=['عطور وبخور','أقمشة','بهارات','ذهب ومجوهرات','مشالح','عسل وسمن','تمور','سبح وخواتم','أحذية شرقية','مكسرات','مفروشات','ساعات','خياط','ملابس','قهوة وهيل','بخاري'];
const IMG={},PPL={};let CARS;
const TCACHE={},TBL=matchMedia('(any-pointer:coarse)').matches&&Math.min(screen.width,screen.height)>=560&&Math.min(screen.width,screen.height)<1100,MOB=matchMedia('(pointer:coarse)').matches&&(Math.min(screen.width,screen.height)<560||TBL&&(navigator.deviceMemory||8)<=4);
