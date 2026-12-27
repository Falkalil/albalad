/* مجمع المحمل: البرج والمبنى الطويل والجسر بالعقد الكبير، مع بوابة حجرية صغيرة على مدخل شارع قابل */
function buildMahmal(){const D=LMD.mahmal;lmAdd(D.mahmal,-400,-187,0);
  const x=-380.6,y=-163.6,a=PI/2+.05,c=Math.cos(a),s=Math.sin(a);for(const G of D.qabil.g)instanced(lmGeo(D.qabil,G),lmMat(G.m),[[x,0,y,a]],(o,it)=>{o.rotation.y=it[3];return 0},260);
  for(const u of[-2.55,2.55])rectSolid(x+c*u,y+s*u,1.3,3.4,a);LX.push([x-3,y,3,2.2]);
  for(let i=0;i<4;i++)for(const v of[-1.8,1.8])LX.push([-405.1+i*5,-187+v,7.6,3.4]);
  WORLD.lm.push({n:'جسر المحمل',x:-397.6,y:-187,s:[-403.6,-196],t:'جسر زجاجي بعقد نصف دائري كبير من الغرانيت الوردي، يربط مبنيي المحمل فوق طريق الملك عبدالعزيز.',g:[21.4838108,39.1837618]})}
