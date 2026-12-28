/* طبقات الأرض متلاصقة (فرق مليمترات)، ودقة العمق على الجوال لا تفصلها فتومض. polygonOffsetFactor يزيح كل طبقة كسرًا من البكسل نحو العين حسب ميلها:
   شوارع الأحياء -.25، عشب -.5، ساحة وماء -.75، جزيرة -.85، ممرات -1، شوارع البلد -1.25 إلى -2.5، ظل وخطوط -3، أغطية -3.25، بقع ضوء -3.5. الأعلى أصغر قيمة، ولا تستعمل 0 */
function ribbon(roads,extra,mat,off,uvs){const p=[],u=[];const tri=(...v)=>{for(let i=0;i<6;i+=2){p.push(v[i],off*.005,-v[i+1]);u.push(v[i]/uvs,v[i+1]/uvs)}};
  for(const [,,w,q] of roads){const h=w/2+extra;for(let i=0;i<q.length;i+=2){const x=q[i],y=q[i+1];for(let k=0;k<12;k++){const a=k*PI/6,b=a+PI/6;tri(x,y,x+Math.cos(a)*h,y+Math.sin(a)*h,x+Math.cos(b)*h,y+Math.sin(b)*h)}
    if(i+3<q.length){const X=q[i+2],Y=q[i+3],L=Math.hypot(X-x,Y-y)||1,nx=-(Y-y)/L*h,ny=(X-x)/L*h;tri(x-nx,y-ny,X-nx,Y-ny,X+nx,Y+ny);tri(x-nx,y-ny,X+nx,Y+ny,x+nx,y+ny)}}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.computeVertexNormals();
  const m=new T.Mesh(g,detail(new T.MeshStandardMaterial(Object.assign({roughness:.86,envMapIntensity:.45,polygonOffset:true,polygonOffsetFactor:-1-off*.25,polygonOffsetUnits:-off*6},mat)),.7,1.5));m.position.y=off*.006;m.renderOrder=off;m.receiveShadow=true;scene.add(m)}
function buildGround(){
  const big=WORLD.r.filter(r=>['primary','secondary','tertiary'].includes(r[0])),small=WORLD.r.filter(r=>!big.includes(r)),res=small.filter(r=>r[0]==='r'),ped=small.filter(r=>r[0]!=='r');
  const slab={map:paving('pave'),normalMap:itex('pave_n',false),color:0xbcb6ad,envMapIntensity:.32},stone={map:paving('sett'),normalMap:itex('sett_n',false),normalScale:new T.Vector2(1.2,1.2),roughness:.78,color:0xffffff,envMapIntensity:.4},tar={map:itex('asph'),normalMap:itex('asph_n',false),roughness:.9,color:0x5d6068,envMapIntensity:.36};
  const g=new T.PlaneGeometry(4200,3800,42,38);g.rotateX(-PI/2);const uv=g.attributes.uv,ps=g.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,ps.getX(i)/4.8,-ps.getZ(i)/4.8);const m=new T.Mesh(g,detail(new T.MeshStandardMaterial(Object.assign({roughness:.9,envMapIntensity:.32},{map:itex('conc'),normalMap:itex('conc_n',false),color:0xa39c90})),.7,1.5));m.receiveShadow=true;scene.add(m);
  ribbon(big,3.4,slab,1,2);ribbon(res,1.4,slab,2,2);ribbon(ped,.8,stone,3,2.5);ribbon(res,0,stone,4,2.5);
  ribbon([['','',30,[-6,-150,-5.9,-150]],['','',52,[-137,412,-136.9,412]],['','',42,[530,-15,530.1,-15]],['','',34,[-26,-491,-25.9,-491]],['','',27.4,[-521,-117.3,-418,-117.3]]],0,stone,5,2.5);
  ribbon(big,0,tar,6,2.3);buildMarks(big);

}

