# هل تدخل الكاميرا في الجدران عند الاقتراب منها مشيًا وجريًا وبالسكوتر؟
import sys,os;H=os.path.dirname(os.path.abspath(__file__))
s=open(H+'/camera_sweep.py').read().replace('8181','8186')
i=s.index('    R=g.evaluate(');j=s.index('finally:')
s=s[:i]+r'''    R=g.evaluate("""([M,seed])=>{let sd=seed;const rn=()=>(sd=sd*16807%2147483647)/2147483647;const o=[];let n=0,ti=0;const W=[];
    // نقاط أمام جدران المباني على الشوارع
    for(const b of WORLD.b){const p=b[0];for(let i=0;i<p.length;i+=2){const k=(i+2)%p.length,L=Math.hypot(p[k]-p[i],p[k+1]-p[i+1]);if(L<3)continue;W.push([(p[i]+p[k])/2,(p[i+1]+p[k+1])/2,-(p[k+1]-p[i+1])/L,(p[k]-p[i])/L])}}
    const key=G.keys;const MO='MODE_';if(MO==='scoot')document.querySelector('#bSc').click();if(MO==='eye')document.querySelector('#bView').click();const blk=(x,y)=>G.camHit(x,y);let tries=0;
    while(n<M&&tries<M*20){tries++;const w=W[rn()*W.length|0];let sg=0;for(const q of[1,-1]){let ok=1;for(let d=.8;d<4.5;d+=.4)if(blk(w[0]+w[2]*q*d,w[1]+w[3]*q*d))ok=0;if(ok)sg=q}if(!sg)continue;n++;
     const nx=w[2]*sg,ny=w[3]*sg,off=(rn()-.5)*2;G.P.x=w[0]+nx*4;G.P.y=w[1]+ny*4;if(blk(G.P.x,G.P.y)){n--;continue}G.P.pitch=0;const ty=Math.atan2(nx,-ny)+off*.6;G.P.yaw=ty;for(let i=0;i<4;i++)G.tick(.03,i);
     // جرٍ نحو الجدار ثم التفات كامل وهو ملتصق به
     key.KeyW=1;key.ShiftLeft=n%2;for(let i=0;i<70;i++)G.tick(1/30,i/30);key.KeyW=0;key.ShiftLeft=0;
     for(let k=0;k<12;k++){G.P.yaw=ty+k*.5236;G.P.pitch=[0,.35,-.35][k%3];G.tick(1/30,1);const b=back();ti++;if(b[0]>12)o.push([b[0],b[1],+G.P.x.toFixed(1),+G.P.y.toFixed(1),+(G.P.yaw%6.283).toFixed(2),G.P.pitch,'near'])}
     // المشي بمحاذاته والكاميرا نحوه
     G.P.yaw=ty+1.57;G.P.pitch=0;key.KeyW=1;key.ShiftLeft=1;for(let i=0;i<60;i++){G.tick(1/30,i/30);if(i%12===5){const b=back();ti++;if(b[0]>12)o.push([b[0],b[1],+G.P.x.toFixed(1),+G.P.y.toFixed(1),+(G.P.yaw%6.283).toFixed(2),0,'run'])}}key.KeyW=0;key.ShiftLeft=0}
    o.sort((a,b)=>b[0]-a[0]);return [n,ti,o.length,o.slice(0,50)]}""",[int(sys.argv[4]) if len(sys.argv)>4 else 60,int(sys.argv[6]) if len(sys.argv)>6 else 7])
    print(R[0],'جدار',R[1],'لقطة',R[2],'محجوبة')
    for x in R[3]:print(*x)
'''+s[j:]
s=s.replace('MODE_',sys.argv[5] if len(sys.argv)>5 else 'walk')
exec(s)
