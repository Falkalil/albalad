/* مجمع المحمل: البرج والمبنى الطويل والجسر بالعقد الكبير، مع بوابة حجرية صغيرة على مدخل شارع قابل */
/* جامع يوسف محمد الناغي عند تقاطع طريق الملك عبدالعزيز وشارع المؤسسة */
const NAG={x:-386,y:-307.5,a:-106.6*Math.PI/180},nagW=(u,v)=>[NAG.x+Math.cos(NAG.a)*u-Math.sin(NAG.a)*v,NAG.y+Math.sin(NAG.a)*u+Math.cos(NAG.a)*v];
WORLD.b[1563]=[[[-16,-12],[16,-12],[16,12],[-16,12]].flatMap(q=>nagW(...q)),3,4,'0000',0];
WORLD.b[1556]=[[[-1,-1],[1,-1],[1,1],[-1,1]].flatMap(q=>nagW(...q)),1,4,'0000',0];
function clearNaghi(){const fl=(x,y,m=2)=>{const c=Math.cos(NAG.a),s=Math.sin(NAG.a),u=(x-NAG.x)*c+(y-NAG.y)*s,v=-(x-NAG.x)*s+(y-NAG.y)*c;return Math.abs(u)<16+m&&Math.abs(v)<12+m},hit=w=>{const p=w[0];for(let i=0;i<p.length;i+=2)if(fl(p[i],p[i+1],1))return true;return inside(p,...nagW(0,0))||inside(p,...nagW(-8,0))||inside(p,...nagW(8,0))};
  for(const k of['lawn','path'])if(GREEN[k])GREEN[k]=GREEN[k].filter(w=>!hit(w));
  const ft=(q,n,d,nm_)=>{const o=[];for(let i=0;i<q.length;i+=n)if(!fl(q[i]/d,q[i+1]/d,3.2)&&(d<2||n===3||/grass|flow|blade/.test(nm_||'')||Math.hypot(q[i]/d+460.5,q[i+1]/d+528)>12))for(let k=0;k<n;k++)o.push(q[i+k]);return o};
  for(const n in GREEN.t)GREEN.t[n]=ft(GREEN.t[n],4,10,n);for(const k of['pits','bench'])GREEN[k]=ft(GREEN[k],3,1);GREEN.lamps=ft(GREEN.lamps,3,10)}
function buildNaghi(){lmAdd(LMD.mahmal.naghi,NAG.x,NAG.y,NAG.a);
  for(let u=-13;u<14;u+=4.4)LX.push([...nagW(u,-13.4),2.6,3]);for(let v=-9;v<10;v+=4.5)LX.push([...nagW(-17.4,v),2.6,3]);for(let u=-14;u<15;u+=4)LX.push([...nagW(u,-12.9),9.2,1.4]);
  WORLD.lm.push({n:'جامع يوسف محمد الناغي',x:NAG.x,y:NAG.y,b:1563,s:nagW(-3,-16),t:'جامع بحجر فاتح وشرائط وردية ومئذنة مثمنة بألواح مزخرفة، على تقاطع طريق الملك عبدالعزيز وشارع المؤسسة.',g:[21.4826956,39.1838652]})}
