"""سيارة سيدان وجيب عائلي بمقاسات حقيقية: هيكل مشدود بين مقاطع، ثم تنعيم، وتلوين حسب الجزء"""
import bpy,numpy as np,json,base64,math,sys
def smooth(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def build(kind):
    L,Wd,H,wb,fo=(4.88,1.86,1.46,2.78,1.0) if kind=='sedan' else (5.0,1.98,1.88,2.85,.92)
    wr=.345 if kind=='sedan' else .40;xf=L/2-fo;xr=xf-wb;cl=.17 if kind=='sedan' else .24
    I=lambda T:(lambda x:np.interp(x,[a for a,_ in T],[b for _,b in T]))
    if kind=='sedan':
        belt=I([(-2.44,.88),(-2.3,.98),(-1.7,1.0),(-.8,.965),(.6,.93),(1.0,.92),(1.7,.84),(2.2,.74),(2.44,.60)]);roof=I([(-1.78,1.02),(-1.15,1.33),(-.75,1.43),(-.2,1.46),(.2,1.44),(.55,1.33),(1.08,.955)]);cab=(-1.72,1.02)
    else:
        belt=I([(-2.5,1.02),(-2.4,1.12),(-1.0,1.14),(.7,1.12),(1.0,1.11),(1.7,1.05),(2.3,.98),(2.5,.80)]);roof=I([(-2.38,1.16),(-2.2,1.70),(-1.9,1.83),(-.6,1.88),(.2,1.86),(.5,1.74),(1.02,1.14)]);cab=(-2.36,.98)
    plan=lambda x:Wd/2*(1-.30*np.clip((abs(x)-L/2+.75)/.75,0,1)**2.4)
    nx=96;xs=np.linspace(-L/2,L/2,nx);V=[];C=[];lev=[0,.12,.30,.48,.60,.76,.90,1.0]
    rows=[]
    for x in xs:
        w=plan(x);b=belt(x);sec=[]
        end=np.clip((abs(x)-L/2+.10)/.10,0,1)
        for t in lev:
            z=cl+(b-cl)*t;tum=1-.055*(1-t)**2-.018*np.exp(-((t-.60)/.05)**2)*0-.075*max(0,t-.62)**1.3/.38**1.3+.012*math.exp(-((t-.72)/.05)**2);sec.append([x*(1-.012*end*(abs(t-.5)*2)**2),w*tum*(1-.03*end),z])
        # سطح الغطاء
        zc=b+(.045 if kind=='sedan' else .05)*(1-end);yt=sec[-1][1]
        for q in(.93,.70,.36,0):sec.append([x,yt*q,b+(zc-b)*(1-q**2.2)])
        rows.append(sec)
    A=np.array(rows);m=A.shape[1]
    # أقواس العجلات: تُدفع الرؤوس القريبة إلى حافة القوس
    for xc in(xf,xr):
        R=wr+.055
        for i in range(nx):
            for j in range(6):
                dx=A[i,j,0]-xc;dz=A[i,j,2]-wr;r=math.hypot(dx,dz)
                if abs(dx)<R*1.0 and r<R:
                    A[i,j,2]=wr+math.sqrt(max(R*R-dx*dx,0));A[i,j,1]+=.012
    v=A.reshape(-1,3);F=[];col=[]
    PAINT,GL,BLK,CH,HL,TL,RUB,RIM,PLT=range(9)
    for i in range(nx-1):
        for j in range(m-1):
            q=[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1];P=v[q]
            if j<6 and max(P[:,2])-min(P[:,2])<.004:continue
            x=P[:,0].mean();z=P[:,2].mean();c=PAINT
            if j==0:c=BLK
            F.append(q);col.append(c)
    # الواجهتان
    for i,s in((0,1),(nx-1,-1)):
        o=i*m;c0=len(v);v=np.r_[v,[[v[o+k,0],0,v[o+k,2]] for k in range(m)]];
        for k in range(m-1):
            q=[o+k,o+k+1,c0+k+1,c0+k];F.append(q if s>0 else q[::-1]);col.append(BLK if k==0 else PAINT)
    # المقصورة
    nc=30;cx=np.linspace(cab[0],cab[1],nc);B=[]
    for x in cx:
        yb=np.interp(x,xs,A[:,7,1])*.955;zb=belt(x)-.01;zr=max(roof(x),zb+.004);h=zr-zb;hm=(H-1.0);k=h/hm
        t=[0,.10,.86,.95,1.0];B.append([[x,yb-(.0 if a==0 else .26*(a**1.25))*min(1,k)*(.85 if kind=='sedan' else .62),zb+h*(a if a<1 else 1)] for a in t[:4]]+[[x,(yb-.26*(.85 if kind=='sedan' else .62)*min(1,k))*q,zr+.022*min(1,k)*(1-q*q)] for q in(.90,.55,0)])
    B=np.array(B);mb=B.shape[1];o=len(v);v=np.r_[v,B.reshape(-1,3)]
    pil=(-.33,.02) if kind=='sedan' else (-1.25,.02)
    for i in range(nc-1):
        x=cx[i:i+2].mean();s0=(roof(cx[i+1])-roof(cx[i]))/(cx[i+1]-cx[i]);slope=abs(s0)>.40
        for j in range(mb-1):
            if j==1:                       # الزجاج الجانبي مع أعمدة
                h=roof(x)-belt(x);c=GL if h>.14 and not abs(x+.28)<.045 and not (kind!='sedan' and abs(x+1.28)<.05) else PAINT
                if kind=='sedan' and x<-1.12:c=PAINT
            elif j>=4:c=GL if slope else PAINT
            elif j==3:c=PAINT
            else:c=BLK if j==0 else PAINT
            F.append([o+i*mb+j,o+(i+1)*mb+j,o+(i+1)*mb+j+1,o+i*mb+j+1]);col.append(c)
    # مرآة للنصف الآخر
    n=len(v);v=np.r_[v,v*[1,-1,1]];F+= [[a+n for a in q[::-1]] for q in F];col+=col
    me=bpy.data.meshes.new('b');me.from_pydata([(p[0],-p[1],p[2]) for p in v],[],[q[::-1] for q in F]);me.polygons.foreach_set('material_index',[0]*len(F))
    for k in range(9):me.materials.append(bpy.data.materials.new(str(k)))
    me.polygons.foreach_set('material_index',col);ob=bpy.data.objects.new('b',me);bpy.context.scene.collection.objects.link(ob)
    w_=ob.modifiers.new('w','WELD');w_.merge_threshold=.0012
    parts=[(ob,None)];out=[]
    def add(vs,fs,c,sm=False):out.append((np.array(vs,float),fs,c,sm))
    def box(x0,x1,y0,y1,z0,z1,c):
        a=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];add(a,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],c)
    def rev(prof,xc,yc,zc,c,n=26,sgn=1):
        a=[];
        for r,y in prof:
            for k in range(n):t=2*math.pi*k/n;a.append((xc+r*math.cos(t),yc+sgn*y,zc+r*math.sin(t)))
        fs=[[p*n+k,p*n+(k+1)%n,(p+1)*n+(k+1)%n,(p+1)*n+k] for p in range(len(prof)-1) for k in range(n)]
        add(a,fs if sgn<0 else [f[::-1] for f in fs],c,True)
    for xc in(xf,xr):
        for s in(1,-1):
            y=s*(Wd/2-.115);rr=wr*.70;rev([(rr*.98,-.10),(wr*.93,-.105),(wr,-.07),(wr,.07),(wr*.94,.105),(rr*1.02,.10),(rr*.98,.085)],xc,y,wr,RUB,28,s);rev([(rr*.98,.09),(rr*.93,.085),(rr*.90,.02),(.02,.012)],xc,y,wr,BLK,20,s);rev([(.055,.02),(.05,.075),(.0,.08)],xc,y,wr,RIM,10,s);rev([(rr*.985,.088),(rr*.985,.097),(rr*.90,.092),(rr*.89,.06)],xc,y,wr,RIM,28,s)
            for k in range(10):
                t=2*math.pi*k/10+(.12 if k%2 else -.12);d=np.array([math.cos(t),math.sin(t)]);e=np.array([-d[1],d[0]]);a=[]
                for r,hw,yy in((.045,.017,.072),(rr*.92,.021,.086)):
                    for sd in(-1,1):p=d*r+e*hw*sd;a.append((xc+p[0],y+s*yy,wr+p[1]))
                    for sd in(-1,1):p=d*r+e*hw*sd*1.2;a.append((xc+p[0],y+s*(yy-.03),wr+p[1]))
                f=[[0,1,3+2,4],[0,4,6,2],[1,3,7,5]];add(a,f if s<0 else [q[::-1] for q in f],RIM)
            # بطانة القوس
            R=wr+.06;n=14;a=[];
            for k in range(n+1):t=math.pi*k/n*1.04-.06;a+=[(xc+R*math.cos(t),s*(Wd/2-.02),wr+R*math.sin(t)),(xc+R*math.cos(t),s*(Wd/2-.32),wr+R*math.sin(t))]
            f=[[2*k,2*k+1,2*k+3,2*k+2] for k in range(n)];add(a,f if s>0 else [q[::-1] for q in f],BLK)
    # مصابيح ملتفة حول الأركان: تُسقط على سطح الهيكل
    def patch(x0,x1,z0,z1,c,off=.006,front=None,nxx=7,nz=4,taper=0):
        for s in(1,-1):
            a=[]
            for i in range(nxx):
                u=i/(nxx-1);x=x0+(x1-x0)*u;zz0=z0+taper*u;zz1=z1-taper*(1-u)*.6
                w=np.interp(x,xs,[np.interp(.6,lev,r[:8,1]) for r in A])
                for j in range(nz):
                    z=zz0+(zz1-zz0)*j/(nz-1);t=np.clip((z-cl)/(belt(x)-cl),0,1);y=np.interp(x,xs,[np.interp(t,lev,r[:8,1]) for r in A]);a.append((x+(off if x>0 else -off)*.6,s*(y+off),z))
            f=[[i*nz+j,(i+1)*nz+j,(i+1)*nz+j+1,i*nz+j+1] for i in range(nxx-1) for j in range(nz-1)];add(a,f if s<0 else [q[::-1] for q in f],c,True)
    def face(x,y0,y1,z0,z1,c,off=.008,n=10):
        a=[];sg=1 if x>0 else -1;xe=sg*(L/2+off)
        for i in range(n+1):
            y=y0+(y1-y0)*i/n;a+=[(xe-sg*.0,y,z0),(xe,y,z1)]
        f=[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n)];add(a,f if sg>0 else [q[::-1] for q in f],c)
    e=plan(L/2)*.93
    zb=belt(L/2);zr=belt(-L/2)
    if kind=='sedan':
        patch(1.98,2.435,.585,.70,HL,taper=.03);patch(-2.10,-2.435,.70,.86,TL,taper=.02)
        face(1,-e*.72,e*.72,.40,.56,BLK);[face(1,-e*.72,e*.72,z,z+.012,CH,.012) for z in(.43,.47,.51,.55)];face(1,-e*.95,e*.95,.22,.30,BLK);face(1,-.26,.26,.33,.40,PLT,.016,1);face(-1,-.26,.26,.62,.73,PLT,.014,1);face(-1,-e*.98,e*.98,.74,.775,TL,.010);face(-1,-e*.95,e*.95,.22,.34,BLK)
    else:
        patch(2.12,2.495,.80,.94,HL,taper=.02);patch(-2.18,-2.495,.86,1.08,TL)
        face(1,-e*.74,e*.74,.52,.78,BLK);[face(1,-e*.74,e*.74,z,z+.02,CH,.014) for z in(.56,.62,.68,.74)];face(1,-e*.95,e*.95,.30,.42,BLK);face(1,-.26,.26,.42,.50,PLT,.018,1);face(-1,-.26,.26,.76,.88,PLT,.014,1);face(-1,-e*.95,e*.95,.30,.44,BLK)
        for s in(1,-1):box(-1.95,.2,s*.62-.018,s*.62+.018,1.895,1.925,BLK)
    # خطوط الأبواب ومقابض ومرايا وعتبة
    yb=lambda x,z:np.interp(x,xs,[np.interp(np.clip((z-cl)/(belt(x)-cl),0,1),lev,r[:8,1]) for r in A])
    for s in(1,-1):
        for x in((1.02,-.28,-1.18) if kind=='sedan' else (1.02,-.28,-1.28)):
            zz=np.linspace(cl+.13,belt(x)-.012,9);a=[];
            for z in zz:y=s*(yb(x,z)+.0022);a+=[(x-.0045,y,z),(x+.0045,y,z)]
            f=[[2*k,2*k+1,2*k+3,2*k+2] for k in range(8)];add(a,f if s<0 else [q[::-1] for q in f],BLK)
        for x in(-.10,-1.0) if kind=='sedan' else (-.10,-1.08):z=belt(x)-.15;y=s*(yb(x,z)+.018);box(x-.10,x+.10,min(y-.012,y+.012),max(y-.012,y+.012),z-.014,z+.014,CH)
        x=.86;z=belt(x)+.09;y=s*(Wd/2+.06);t=np.linspace(0,2*math.pi,12,endpoint=False);a=[]
        for xx,k in((-.055,.96),(.0,1.06),(.07,.9),(.10,.4)):a+=[(x+xx,y+.105*k*math.cos(q),z+.075*k*math.sin(q)) for q in t]
        f=[[p*12+k,p*12+(k+1)%12,(p+1)*12+(k+1)%12,(p+1)*12+k] for p in range(3) for k in range(12)];add(a,f,PAINT,True);add(a[:12],[list(range(12))],GL);box(x+.0,x+.05,min(y-s*.16,y-s*.07),max(y-s*.16,y-s*.07),z-.055,z-.02,BLK)
        box(xr+wr+.07,xf-wr-.07,min(s*(Wd/2-.05),s*(Wd/2-.075)),max(s*(Wd/2-.05),s*(Wd/2-.075)),cl-.0,cl+.055,BLK)
    box(-L/2+.3,L/2-.3,-Wd/2+.12,Wd/2-.12,cl-.02,cl+.03,BLK)
    # تجميع
    dg=bpy.context.evaluated_depsgraph_get();M=ob.evaluated_get(dg).to_mesh();P=np.array([x.co[:] for x in M.vertices]);M.calc_loop_triangles();T=np.array([t.vertices[:] for t in M.loop_triangles]);MI=np.array([M.polygons[t.polygon_index].material_index for t in M.loop_triangles])
    def orient(P,T):
        c=P[T].mean(1);n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);r=c-np.stack([c[:,0]*.80,c[:,1]*0,np.full(len(c),.62)],1);f=(n*r).sum(1)<0;T=T.copy();T[f]=T[f][:,::-1];return T
    T=orient(P,T)
    def nrm(P,T,sm=True):
        fn=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
        if not sm:return np.repeat(fn/np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-9),3,0)
        k=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel();u=fn/np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12);res=np.zeros((len(T)*3,3));inc=[[] for _ in range(k.max()+1)]
        for ti,t in enumerate(T):
            for c in t:inc[k[c]].append(ti)
        for ti,t in enumerate(T):
            for q,c in enumerate(t):
                near=[a for a in inc[k[c]] if u[a]@u[ti]>.80];v_=fn[near].sum(0);res[ti*3+q]=v_/max(np.linalg.norm(v_),1e-12)
        return res
    PP=[P[T].reshape(-1,3)];NN=[nrm(P,T)];CC=[np.repeat(MI,3)]
    for a,f,c,sm in out:
        t=np.array([[q[0],q[k],q[k+1]] for q in f for k in range(1,len(q)-1)]);t=orient(a,t) if (sm and c in(HL,TL)) or c in(CH,PLT) and len(a)>8 or (c==BLK and len(a)==18) else t;PP.append(a[t].reshape(-1,3));NN.append(nrm(a,t,sm));CC.append(np.full(len(t)*3,c))
    PP=np.concatenate(PP);NN=np.concatenate(NN);CC=np.concatenate(CC)
    return PP,NN,CC
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);sys.path.insert(0,'../hum');D={}
    for k in('sedan','suv'):
        P,N,C=build(k);Q=np.stack([P[:,0],P[:,2],-P[:,1]],1);n=np.stack([N[:,0],N[:,2],-N[:,1]],1);key=np.c_[np.round(Q*4000).astype(int),np.round(n*120).astype(int),C];u,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True)
        D[k]=dict(v=len(ix),t=len(P)//3,p=base64.b64encode(np.round(Q[ix]*8000).astype('<i2').tobytes()).decode(),n=base64.b64encode(np.round(n[ix]*127).astype('i1').tobytes()).decode(),c=base64.b64encode(C[ix].astype('u1').tobytes()).decode(),i=base64.b64encode(inv.ravel().astype('<u2').tobytes()).decode());print(k,D[k]['v'],D[k]['t']);np.savez(k,P=P,N=N,C=C)
    json.dump(D,open('/home/claude/work/b4/t/cars.json','w'))
