function buildRos(){
  // جسم الروشان من خامة مرسومة بالتفاصيل (الواجهة 0..2.6م والجانب 2.8..3.6م) مع كرانيش بارزة فعليًا
  const uvb=(w,h,d,x,y,z,z0,z1)=>{const g=new T.BoxGeometry(w,h,d).toNonIndexed(),p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i),v=(z0+(Y/h+.5)*(z1-z0))/3.6;if(Math.abs(n.getX(i))>.5)u.setXY(i,(2.8+(Z/d+.5)*.8)/3.6,v);else if(Math.abs(n.getY(i))>.5)u.setXY(i,(X/w+.5)*.7,(z0+.02)/3.6);else u.setXY(i,(X/w+.5)*2.6/3.6,v)}g.translate(x,y,z);return g};
  const parts=[[uvb(2.6,3.02,.8,0,1.69,.4,.2,3.0),'#ffffff'],[uvb(2.78,.2,.98,0,.16,.43,0,.2),'#ffffff'],[uvb(2.3,.2,.7,0,-.04,.3,0,.18),'#e8e2da'],[uvb(1.6,.2,.44,0,-.23,.2,0,.18),'#d8d0c6'],[uvb(2.86,.12,1.06,0,3.24,.46,3.0,3.12),'#ffffff'],[uvb(3.0,.1,1.2,0,3.35,.5,3.14,3.28),'#ffffff']];
  const crown=[[uvb(2.72,.44,.1,0,3.6,.94,3.2,3.6),'#ffffff'],[uvb(.1,.44,.9,-1.36,3.6,.5,3.2,3.6),'#ffffff'],[uvb(.1,.44,.9,1.36,3.6,.5,3.2,3.6),'#ffffff']];
  const mat=pbr('ros',{roughness:.66,envMapIntensity:.6});mats.ros=mat;
  const set=(o,it,c)=>{o.rotation.y=it[3];o.scale.set(it[4],1,1);if(it[6])c.setRGB(...[[.40,.80,.74],[.52,.74,.92],[1.15,1.02,.86],[.62,.80,.55]][it[6]-1]);else{const k=it[7]?1:R(.72,1.22);c.setRGB(k,k*R(.95,1),k*R(.88,1))}const s_=Math.sin(it[3]),c_=Math.cos(it[3]);FM.add('R0',it[0]+s_*.803*1,it[2]-c_*.803,it[3],1,it[4],it[1],[.245*c.r,.125*c.g,.070*c.b]);return true};
  instanced(merge(parts),mat,ros.filter(r=>!r[5]),set,130);instanced(merge(parts.concat(crown)),mat,ros.filter(r=>r[5]),set,130);
}

