/* بيوت البلد */
const GONE=[];let KEEP=false,NASR=0;const ros=[],TINT=[[1,1,1],[1,.96,.88],[1,.93,.82],[.90,.88,.84],[.96,.99,1],[1,.90,.82],[.93,.86,.74],[.88,.95,.95],[1,1,1],[1,.97,.9]];
// قطعة بارزة من الواجهة نفسها: وجه أمامي بنفس الصورة وجوانب تلقي ظلًا
function relief(m,cx,cy,ax,ay,ux,uy,nx,ny,s0,s1,z0,z1,off,uf,vf,c,back=0,sc=.62,keep=0){const b=bin(keep||KEEP?m:m+'~',ax+ux*(s0+s1)/2,ay+uy*(s0+s1)/2),X=(s,o)=>[ax+ux*s+nx*o,ay+uy*s+ny*o],q=(P,U,N,k)=>{for(const i of[0,1,2,0,2,3]){b.p.push(P[i][0],P[i][2],-P[i][1]);b.u.push(U[i][0],U[i][1]);b.n.push(N[0],N[2],-N[1]);b.c.push(c.r*k,c.g*k,c.b*k)}};
  const A=X(s0,off),B=X(s1,off),C=X(s0,back),D=X(s1,back),u0=uf(s0),u1=uf(s1),v0=vf(z0),v1=vf(z1),e=.012,ue=(u1-u0)*.05,ve=(v1-v0)*.03;
  q([[...A,z0],[...B,z0],[...B,z1],[...A,z1]],[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],[nx,ny,0],1);
  q([[...C,z0],[...A,z0],[...A,z1],[...C,z1]],[[u0+ue,v0],[u0+ue*1.4,v0],[u0+ue*1.4,v1],[u0+ue,v1]],[-ux,-uy,0],sc+.2);
  q([[...B,z0],[...D,z0],[...D,z1],[...B,z1]],[[u1-ue*1.4,v0],[u1-ue,v0],[u1-ue,v1],[u1-ue*1.4,v1]],[ux,uy,0],sc+.2);
  q([[...A,z1],[...B,z1],[...D,z1],[...C,z1]],[[u0,v1-ve],[u1,v1-ve],[u1,v1-ve*1.6],[u0,v1-ve*1.6]],[0,0,1],1);
  q([[...C,z0],[...D,z0],[...B,z0],[...A,z0]],[[u0,v0+ve],[u1,v0+ve],[u1,v0+ve*1.6],[u0,v0+ve*1.6]],[0,0,-1],sc)}

function wall(m,cx,cy,ax,ay,bx,by,z0,z1,nx,ny,u0,u1,v0,v1,c,dark){const b=bin(m,cx,cy),n=b.c.length;quad(b,ax,ay,bx,by,z0,z1,nx,ny,u0,u1,v0,v1,c);if(dark)for(const k of[0,1,3])for(let q=0;q<3;q++)b.c.scale(n+k*3+q,dark)}
const SKIND=(()=>{const f=s=>/ذهب|مجوهر|خواتم/.test(s)?1:/قماش|أقمش|مفروش|خياط|سجاد/.test(s)?2:/مشالح|ثوب|ثياب|عبا|ملابس|أزياء|شماغ|غتر|بشوت|أحرام|إحرام/.test(s)?3:/تمر|تمور|عسل|سمن|حلو|مكسر/.test(s)?4:/عطر|عطور|عود|بخور/.test(s)?5:/نحاس|تحف|أنتيك|هدايا|فضيات|ساع/.test(s)?6:/حذ|أحذية|حقائ|جلد|بكسي|نعال/.test(s)?7:/بهار|عطار|قهوة|هيل|بن/.test(s)?0:-1;let n=0;return SIGN.map(s=>{const k=f(s);return k<0?[6,0,2,7][n++%4]:k})})();
