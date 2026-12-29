/* عمارة الملكة: واجهة الدور الأرضي ببابين دوّارين وبوابة جانبية مقابل عمارة البلد (tools/work/lm/queen.py)، ومقهى دارة القهوة في الداخل (queen_in.py) */
const QN={x:-383,y:-107,b:204,w:[]},QP=WORLD.b[204][0],
 // نقطة على ضلع الواجهة i: المسافة u من بدايته، وo للخارج
 qnW=(i,u,o)=>{const a=[QP[i*2],QP[i*2+1]],d=[QP[i*2+2]-a[0],QP[i*2+3]-a[1]],L=Math.hypot(...d),c=d[0]/L,s=d[1]/L;return [a[0]+c*u+s*o,a[1]+s*u-c*o,Math.atan2(-s,-c)]};
BSD[205]=[662422695,1020700245];
function buildQueen(){const D=LMD.queen;lmAdd(D.queen,QN.x,QN.y,0);
 for(const u of[2.95,8.65]){const p=qnW(2,u,-.10),g=lmAdd(D.wings,p[0],p[1],0);g.position.y=.30;QN.w.push(g);const q=qnW(2,u,.45),a=Math.atan2(QP[7]-QP[5],QP[6]-QP[4]);LOW=true;rectSolid(q[0],q[1],3.9,1.65,a);LOW=false;const l=qnW(2,u,.5);LX.push([l[0],l[1],3.0,3.4])}
 for(const [i,U] of[[0,[2,5.5,9]],[1,[2.5,6.5,10.5]],[2,[5.8]],[3,[2,6,10]],[4,[1.2,9.6,13.4]]])for(const u of U)LX.push([...qnW(i,u,.75).slice(0,2),3.5,2.4]);LX.push([...qnW(4,5.4,.9).slice(0,2),2.8,3.4]);
 const s=qnW(2,2.95,2.0);WORLD.lm.push({k:'c',n:'دارة القهوة',x:-370,y:-104,s:s.slice(0,2),t:'من أقدم مقاهي البلد، في الدور الأرضي داخل عمارة الملكة. ادخل من الباب الدوّار أو من البوابة الجانبية المقابلة لعمارة البلد.',g:[21.4855-104/110700,39.1876-370/103590]})}
// أبواب الداخل: d خارج المبنى، وo اتجاه الخروج، وp نقطة الدخول، وt موضع زر الخروج
function queenDoors(){const m=qnW(2,2.95,1.9),s=qnW(4,5.4,1.7),y=(i)=>{const d=[QP[i*2+2]-QP[i*2],QP[i*2+3]-QP[i*2+1]],L=Math.hypot(...d);return Math.atan2(-d[1]/L,-d[0]/L)};
 ROOMS.queen.es=[{d:m.slice(0,2),o:y(2),p:[-6.3,-9.4],t:[-6.3,-10.7],yaw:0},{d:s.slice(0,2),o:y(4),p:[6.2,-.9],t:[7.9,-.9],yaw:PI/2}];ROOMS.queen.d=ROOMS.queen.es[0].d}
function queenStep(dt){const a=.55*dt;if(!INS&&Math.hypot(P.x-QN.x,P.y-QN.y)<70)for(const g of QN.w)g.rotation.y+=a;if(INS&&INS.k==='queen'&&ML&&ML.wg)ML.wg.rotation.y+=a}
function queenInit(G,D){const N=LITE?.6:1,W=ML=MLS.queen={G,f:[],vx:roomVox(G,D)};
 // أجنحة الباب الدوّار من الداخل
 {const g=new T.Group(),gl=new T.MeshBasicMaterial({color:0xbcd4d8,transparent:true,opacity:.22,depthWrite:false,side:T.DoubleSide}),go=new T.MeshBasicMaterial({color:new T.Color('#b98a34').convertSRGBToLinear()});for(let k=0;k<2;k++){const p=new T.Mesh(new T.BoxGeometry(2.3,2.2,.02),gl),b=new T.Mesh(merge([[new T.BoxGeometry(2.36,.07,.05).translate(0,-1.1,0),'#ffffff'],[new T.BoxGeometry(2.36,.05,.05).translate(0,1.1,0),'#ffffff'],[new T.BoxGeometry(.06,2.2,.05).translate(-1.15,0,0),'#ffffff'],[new T.BoxGeometry(.06,2.2,.05).translate(1.15,0,0),'#ffffff']]),go);for(const m of[p,b]){m.position.y=1.18;m.rotation.y=k*PI/2;g.add(m)}}g.position.set(-6.3,0,11.88);G.add(g);W.wg=g}
 // المارة في الممرين
 const K=['white','red','abaya','niqab','casual','white','work','abaya','bare','boy','hood','taupe'];for(let i=0;i<10*N;i++)W.f.push({k:pick(K),L:0,m:'p',x:-6.3+pick([-1.9,-1.2,1.2,1.9])+R(-.2,.2),y:R(-9,10),y0:-9.2,y1:10.4,v:R(.6,1.05)*(rnd()<.5?1:-1),ph:rnd(),id:rnd(),s:R(.96,1.05)});
 for(const [x,y,a] of[[-8.2,-7,PI],[-8.2,3,PI],[-8.1,7.6,PI],[-4.2,-6.4,0],[-2.6,-2.8,-PI/2],[2.9,-2.8,-PI/2]])if(rnd()<(LITE?.5:.9))W.f.push({k:pick(['abaya','white','casual','red','niqab']),L:0,m:'s',x,y,ang:a+PI,ph:rnd(),id:rnd(),s:1})}
function queenFolk(A){const S=[[-2.23,4.22,0],[-1.57,2.78,3.142],[-.8,5,1.571],[.6,5,-1.571],[.27,3.72,0],[.93,2.28,3.142],[5.7,4.6,1.571],[7.1,4.6,-1.571],[8.3,3.6,-1.571],[-1.9,.55,1.571],[-.5,.55,-1.571],[1.6,.45,-1.571]],K=['swhite','sred','sold','scasual','sbare'];S.forEach(([x,y,a],i)=>{const f=A('queen',x,y,a,undefined,K[(i*3+1)%5]);f.sit=1;f.tk=0});
 const b=A('queen',5.75,7.75,0,17,'work');b.nm='القهوجي';A('queen',.3,7.75,0,17,'work').nm='القهوجي';const h=A('queen',5.75,5.75,PI,undefined,'white');h.nm='أبو تركي';A('queen',2.4,5.85,PI,undefined,'abaya')}
