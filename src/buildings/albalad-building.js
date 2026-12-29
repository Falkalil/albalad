/* عمارة البلد بين عمارة الملكة وبوابة شارع قابل: برج بحجر عسلي وشبابيك مشبّكة وشرفات متدرجة (tools/work/lm/balad.py) */
const BLD={x:-375.6,y:-159,b:1622},bldW=(u,v)=>[BLD.x+u,BLD.y+v];
WORLD.b[1622]=[[[0,0],[9.6,0],[9.6,4.6],[22,4.6],[22,23],[0,23]].flatMap(q=>bldW(...q)),10,5,'102111',0];
// بذرة العشوائية بعد البيتين كما كانت قبل العمارة، حتى لا تتغيّر ألوان بقية بيوت البلد
const BSD={1620:[1032155425,1868581931],1623:[599128158,1414702127]};
// البيت المجاور من الشرق: ركنه الغربي يُقص ليقف عند جدار العمارة
WORLD.b[1619][0]=[-350.3,-156.2,-334.4,-148,-344,-129.4,-349.6,-132,-353,-131.35,-353,-151];WORLD.b[1619][3]='011100';
// ممر المشاة بين شارع قابل وسوق المحمل: لا شجر ولا أحواض في طريق الناس
const inPass=(x,y,m)=>x>-412&&x<-372&&Math.abs(y+164.3-(x+388)*.036)<m;
function clearBalad(){const by=(x,y,m)=>x>BLD.x-4.4&&x<BLD.x+22+m&&y>BLD.y-m&&y<BLD.y+23+m;
 const ft=(q,n,d,k)=>{const big=/neem|ficus|date|wash|boug/.test(k)?5:3.7,o=[];for(let i=0;i<q.length;i+=n){const x=q[i]/d,y=q[i+1]/d;if(!inPass(x,y,big)&&!by(x,y,1))for(let j=0;j<n;j++)o.push(q[i+j])}return o};
 for(const n in GREEN.t)GREEN.t[n]=ft(GREEN.t[n],4,10,n);GREEN.pits=ft(GREEN.pits,3,1,'neem');GREEN.bench=ft(GREEN.bench,3,1,'');GREEN.lamps=ft(GREEN.lamps,3,10,'');
 for(const k of['lawn','path'])for(const w of GREEN[k]||[])for(const p of Array.isArray(w[0])?w:[w])for(let i=0;i<p.length;i+=2)if(p[i]>-412&&p[i]<-392&&p[i+1]>-173&&p[i+1]<-154){const c=-164.3+(p[i]+388)*.036;if(p[i+1]<c)p[i+1]=Math.min(p[i+1],c-3.9);else p[i+1]=Math.max(p[i+1],c+3.9)}}
function baladSolid(){HS_=38;addSolid([[0,4.6],[22,4.6],[22,23],[0,23]].flatMap(q=>bldW(...q)));addSolid([[-.28,-.28],[9.88,-.28],[9.88,4.7],[-.28,4.7]].flatMap(q=>bldW(...q)));addSolid([[-.28,4.5],[.2,4.5],[.2,23],[-.28,23]].flatMap(q=>bldW(...q)));HS_=undefined}
function buildBalad(){lmAdd(LMD.balad,BLD.x,BLD.y,0);
 for(const v of[4,8.4,12.4,16.4,20.3])LX.push([...bldW(-1.1,v),.6,3]);for(const u of[2.6,6.9])LX.push([...bldW(u,-1.1),.6,2.8]);LX.push([...bldW(10.8,2.3),1.2,2.4]);
 for(const v of[3.2,7,11])LX.push([...bldW(-2.3,v),10.6,2.2]);for(const u of[11.7,15.8,19.9])LX.push([...bldW(u,3.2),3.6,2.4]);
 WORLD.lm.push({n:'عمارة البلد',x:BLD.x+11,y:BLD.y+13,b:1622,s:bldW(-2.7,9),t:'برج بحجر عسلي بين عمارة الملكة وبوابة شارع قابل. شبابيكه محاطة بزخرفة خشبية، وله شرفات متدرجة وقاعدة بعقود.',g:[21.4855+(BLD.y+13)/110700,39.1876+(BLD.x+11)/103590]})}
