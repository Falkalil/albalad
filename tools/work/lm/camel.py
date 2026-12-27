"""الجمل: جسم أملس من دوال مسافة (بلا Blender). رأسه نحو +x وz أعلى. يستبدل قطع الجمل داخل lm_era ويترك الباقي كما هو.
  pip install scikit-image trimesh embreex fast-simplification
  python3 tools/unpack.py && python3 tools/work/lm/camel.py && python3 tools/pack.py lm_era"""
import os,sys,json,zlib,base64,numpy as np,trimesh,fast_simplification as fs
from skimage.measure import marching_cubes as MC
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/b6/';os.makedirs(B+'t',exist_ok=True)
lin=lambda h:np.where((c:=np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.)<=.04045,c/12.92,((c+.055)/1.055)**2.4)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
rg=np.random.default_rng(4);_G=rg.random((32,32,32))
def noise(p,f):
    q=p*f;i=np.floor(q).astype(int);t=q-i;t=t*t*(3-2*t);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+_G[(i[...,0]+a)%32,(i[...,1]+b)%32,(i[...,2]+c)%32]*np.abs(1-a-t[...,0])*np.abs(1-b-t[...,1])*np.abs(1-c-t[...,2])
    return o*2-1
def ell(p,c,r,ry=0.,rx=0.):
    q=p-np.array(c)
    if ry:C,S=np.cos(ry),np.sin(ry);q=np.stack([q[...,0]*C-q[...,2]*S,q[...,1],q[...,0]*S+q[...,2]*C],-1)
    if rx:C,S=np.cos(rx),np.sin(rx);q=np.stack([q[...,0],q[...,1]*C-q[...,2]*S,q[...,1]*S+q[...,2]*C],-1)
    r=np.array(r);k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/r**2,axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def cone(p,a,b,ra,rb,fy=1.):
    """كبسولة بنصفي قطر، مضغوطة عرضًا بالنسبة fy"""
    s=np.array([1,1/fy,1]);p=p*s;a=np.array(a)*s;b=np.array(b)*s;ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return (np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t))*(fy if fy<1 else 1)**.5
def sm(*d,k=.06):
    o=d[0]
    for e in d[1:]:h=np.clip(.5+.5*(o-e)/k,0,1);o=o*(1-h)+e*h-k*h*(1-h)
    return o
def cut(d,e,k=.01):return -sm(-d,e,k=k)
ab=lambda p:np.stack([p[...,0],np.abs(p[...,1]),p[...,2]],-1)
NK=[(.60,1.34,.185),(.84,1.20,.140),(1.02,1.20,.115),(1.15,1.33,.099),(1.225,1.52,.088),(1.265,1.74,.080),(1.31,1.95,.075),(1.385,2.10,.072)]
def torso(p,k=1):
    q=ab(p);d=sm(ell(p,(.16,0,1.31),(.50,.275,.33)),ell(p,(.50,0,1.27),(.26,.215,.28)),ell(p,(-.24,0,1.37),(.42,.235,.255)),ell(p,(-.56,0,1.385),(.27,.205,.225)),k=.09)
    d=sm(d,ell(p,(-.05,0,1.60),(.37,.165,.21)),cone(p,(-.05,0,1.58),(-.09,0,1.845),.20,.085,.70),k=.10)
    d=sm(d,ell(q,(.42,.155,1.22),(.15,.085,.25)),ell(q,(-.52,.130,1.24),(.20,.095,.25)),k=.06)
    return sm(d,cone(p,(-.74,0,1.42),(-.84,0,1.36),.07,.035),ell(p,(.37,0,.985),(.13,.105,.075)),k=.05)
def neck(p):
    # قوس ناعم يمر بالنقاط
    P=np.array(NK);t=np.linspace(0,len(P)-1,22);from_=lambda c:np.interp(t,range(len(P)),c)
    from scipy.interpolate import CubicSpline as CS;S=CS(range(len(P)),P)(t);d=None
    for a,b in zip(S,S[1:]):e=cone(p,(a[0],0,a[1]),(b[0],0,b[1]),a[2],b[2],.80);d=e if d is None else sm(d,e,k=.02)
    return d
def head(p):
    q=ab(p);d=sm(ell(p,(1.425,0,2.150),(.128,.080,.092),-.10),cone(p,(1.49,0,2.142),(1.705,0,2.070),.070,.047,.80),k=.05)
    d=sm(d,ell(q,(1.455,.036,2.105),(.085,.036,.060)),cone(p,(1.50,0,2.062),(1.720,0,2.012),.044,.027,.85),k=.03)
    d=sm(d,ell(q,(1.752,.018,2.052),(.048,.030,.040),.35),ell(p,(1.735,0,2.004),(.036,.027,.020)),k=.014)
    d=sm(d,ell(q,(1.487,.066,2.200),(.048,.018,.016),-.15),k=.018)
    d=cut(d,ell(q,(1.505,.083,2.172),(.027,.016,.017)),.012);d=cut(d,ell(q,(1.786,.024,2.070),(.017,.0055,.0085),.7),.004)
    d=cut(d,cone(p,(1.62,0,2.032),(1.80,0,2.024),.0035,.0045,14),.004)
    e=ell(q,(1.345,.086,2.262),(.026,.019,.060),-.30,-.35);e=cut(e,ell(q,(1.364,.098,2.270),(.015,.013,.044),-.30,-.35),.006);return sm(d,e,k=.014)
def hair(p,dz):
    """وبر أطول على السنام والكتف ونحر الرقبة"""
    z=p[...,2]-dz;x=p[...,0];hump=sst(1.66,1.82,z)*(x<.4);man=sst(.50,.72,x)*sst(1.95,1.25,z+.45*(1.22-x)*(x>1.0));sh=sst(1.40,1.56,z)*sst(.75,.35,np.abs(x-.35));top=sst(2.215,2.245,z)*sst(1.44,1.36,x)*(np.abs(p[...,1])<.05);return np.clip(hump+man+.45*sh+top*.8,0,1)
def body(p,dz=0.):
    q=p-np.array([0,0,dz]);d=sm(torso(q),neck(q),k=.09);d=sm(d,head(q),k=.035);h=hair(p,dz);n=noise(q*[1,1,.45],26)*.6+noise(q*[1,1,.5],55)*.4;return d-h*(.012+.013*n)-.0025*noise(q,9)
def sit(p):
    q=ab(p);d=body(p,-.885);f=sm(cone(q,(.44,.165,.33),(.66,.175,.105),.115,.070,.8),cone(q,(.66,.175,.080),(.26,.200,.052),.066,.042),k=.04);f=sm(f,ell(q,(.18,.205,.045),(.105,.062,.036)),k=.03)
    h=sm(cone(q,(-.54,.150,.44),(-.20,.245,.24),.165,.105,.70),cone(q,(-.20,.245,.22),(-.76,.235,.115),.095,.060,.9),k=.06);h=sm(h,cone(q,(-.76,.235,.085),(-.34,.285,.050),.060,.041),k=.04);h=sm(h,ell(q,(-.25,.290,.044),(.110,.062,.035)),k=.03)
    return sm(sm(d,f,k=.05),h,k=.05)
def up(front):
    def f(p):
        d=sm(cone(p,(0,0,.04),(.0,0,-.27),.118,.074,.72),cone(p,(0,0,-.27),(0,0,-.60),.074,.056,.85),k=.03) if front else sm(cone(p,(.0,0,.02),(.03,0,-.27),.165,.098,.56),cone(p,(.03,0,-.27),(0,0,-.62),.098,.055,.80),k=.04)
        return d-.002*noise(p,14)
    return f
def low(p):
    q=ab(p);d=sm(ell(p,(.004,0,-.005),(.064,.054,.080)),cone(p,(0,0,-.05),(-.004,0,-.30),.046,.036),cone(p,(-.004,0,-.30),(0,0,-.53),.036,.040),k=.03);d=sm(d,ell(p,(.004,0,-.545),(.054,.050,.050)),k=.03)
    t=sm(ell(q,(.040,.037,-.606),(.098,.043,.034)),ell(p,(-.030,0,-.604),(.060,.062,.034)),k=.02);return np.maximum(sm(d,t,k=.035),-.640-p[...,2])
# ---- ألوان
T_=lin('#b48d5e');mx=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
def coat(P,N,dz=0.,kind='b'):
    q=P-np.array([0,0,dz]);x,y,z=q.T;n=noise(q,3.1)*.5+noise(q,11)*.3+noise(q*[1,1,.4],48)*.35;c=np.tile(T_,(len(P),1))*(1+.16*n)[:,None]
    if kind=='b':
        dk=lin('#5a3a1e');c=mx(c,dk,np.clip(hair(P,dz)*(.62+.8*n),0,.9));c=mx(c,lin('#7d5930'),sst(1.40,1.62,z)*.6*(x<.9));c=mx(c,lin('#cfb189'),np.clip(sst(-.2,-.85,N[:,2]),0,1)*.75*(x<1.3)*(z>.95))
        hd=sst(1.30,1.42,x)*sst(1.9,2.0,z);c=mx(c,lin('#bd986a'),hd*.6);c=mx(c,lin('#8a7058'),hd*sst(1.66,1.76,x)*.75);c=mx(c,lin('#4a3524'),hd*sst(.040,.022,np.hypot((x-1.505)*.9,z-2.172))*.85);c=mx(c,lin('#2a1a12'),hd*sst(.016,.006,np.hypot(x-1.787,z-2.071)));c=mx(c,lin('#3c271b'),hd*sst(.0085,.003,np.abs(z-2.028))*(x>1.635)*.85);c=mx(c,lin('#6e5038'),sst(.035,.0,np.hypot(x-1.36,z-2.268)-.012)*hd*(np.abs(y)>.084)*.6)
        c=mx(c,lin('#5c422e'),sst(1.0,.95,z)*(np.abs(x-.37)<.17)*(np.abs(y)<.12)*.9)
        if dz:c=mx(c,lin('#7f6344'),sst(.10,.03,P[:,2])*.75);c=mx(c,lin('#6b4e36'),sst(.13,.05,np.hypot(P[:,0]-.70,P[:,2]-.07))*.7)
    elif kind=='l':
        c=mx(c,lin('#cba97c'),sst(-.05,-.35,z)*.55);c=mx(c,lin('#6b4e36'),sst(.075,.03,np.hypot(x-.06,z))*.9);c=mx(c,lin('#7c6248'),sst(-.555,-.59,z)*.8);c=mx(c,lin('#2f221a'),sst(.112,.124,x)*sst(-.575,-.59,z));c=mx(c,lin('#4b382a'),sst(.010,.003,np.abs(y))*(x>.03)*(z<-.575))
    return np.clip(c,.01,1)
def grad(f,P,e=.003):
    g=np.stack([f(P+np.eye(3)[i]*e)-f(P-np.eye(3)[i]*e) for i in range(3)],1);return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def surf(f,lo,hi,h,n,m=None):
    ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];V=np.empty([len(a) for a in ax],'f4')
    for i in range(0,len(ax[0]),24):g=np.stack(np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'),-1);V[i:i+24]=f(g)
    v,F,_,_=MC(V,0,spacing=(h,)*3);v=v+np.array(lo);t=trimesh.Trimesh(v,F);t=max(t.split(only_watertight=False),key=lambda q:len(q.faces));v,F=np.asarray(t.vertices),np.asarray(t.faces)
    if t.volume<0:F=F[:,::-1]
    out=[]
    for k in n:
        a,b=fs.simplify(v.astype('f4'),F.astype('i4'),target_count=k,agg=3 if k>600 and k!=900 and k!=1000 else 8);a=a.astype(float)
        for _ in range(3):N=grad(f,a);a=a-N*f(a)[:,None].clip(-.01,.01)*.8
        c=a[b];fn=np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0]);keep=np.linalg.norm(fn,axis=1)>1e-10;b=b[keep];out.append((a,b,grad(f,a)))
    return out
def tube(P,r,n=6,close=False):
    P=np.asarray(P,float);d=np.gradient(P,axis=0) if not close else np.roll(P,-1,0)-np.roll(P,1,0);d/=np.linalg.norm(d,axis=1,keepdims=True);u=np.array([0,0,1.])
    A=np.cross(d,u);b=np.linalg.norm(A,axis=1)<.2;A[b]=np.cross(d[b],[0,1.,0]);A/=np.linalg.norm(A,axis=1,keepdims=True);C=np.cross(d,A);t=np.arange(n)*2*np.pi/n;r=np.broadcast_to(r,len(P));N=A[:,None]*np.cos(t)[None,:,None]+C[:,None]*np.sin(t)[None,:,None];V=(P[:,None]+N*r[:,None,None]).reshape(-1,3);m=len(P)
    F=[(i*n+j,((i+1)%m)*n+j,((i+1)%m)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m if close else m-1) for j in range(n)];F=np.array([t for a,b_,c,e in F for t in((a,b_,c),(a,c,e))]);N=N.reshape(-1,3);k=F[0];s=np.cross(V[k[1]]-V[k[0]],V[k[2]]-V[k[0]])@N[k[0]];return V,(F if s>0 else F[:,::-1]),N
def ball(c,r,n=1):t=trimesh.creation.icosphere(n);V=np.asarray(t.vertices);return V*r+np.array(c),np.asarray(t.faces),V
def ring(f,c,nrm,off,n=18):
    """حلقة تلتصق بسطح الجسم في مستوى عمودي على الاتجاه nrm"""
    nrm=np.array(nrm,float);nrm/=np.linalg.norm(nrm);u=np.array([0,1.,0]);w=np.cross(nrm,u);P=[]
    for t in np.arange(n)*2*np.pi/n:
        e=u*np.cos(t)+w*np.sin(t);r=np.linspace(.01,.2,160);v=f(np.array(c)+e*r[:,None]);k=np.flatnonzero(v>0);P.append(np.array(c)+e*(r[k[0]] if len(k) else .1)+e*off)
    return np.array(P)
class Mo:
    def __init__(s):s.g={}
    def add(s,m,V,F,N,C,glow=None,far=None):s.g.setdefault(m,[]).append((V,F,N,np.broadcast_to(C,(len(V),3)),far))
    def pack(s,dist=.7,ao=True,ground=None,aomin=.36):
        A=[(V,F) for L in s.g.values() for V,F,*_ in L];o=np.cumsum([0]+[len(v) for v,_ in A]);tm=trimesh.Trimesh(np.concatenate([v for v,_ in A]),np.concatenate([f+k for (_,f),k in zip(A,o)]),process=False)
        if ground is not None:g=trimesh.creation.box((6,6,.02));g.apply_translation((0,0,ground-.012));tm=trimesh.util.concatenate([tm,g])
        rt=trimesh.ray.ray_pyembree.RayMeshIntersector(tm);r=np.random.default_rng(1);D=r.normal(size=(64,3));D/=np.linalg.norm(D,axis=1,keepdims=True)
        def occ(V,N):
            if not ao:return np.ones(len(V))
            h=np.zeros(len(V));w=np.zeros(len(V))
            for d in D:
                c=N@d;k=np.flatnonzero(c>.05);loc,ir,_=rt.intersects_location(V[k]+N[k]*.004,np.tile(d,(len(k),1)),multiple_hits=False);q=np.zeros(len(k));q[ir]=1-np.clip(np.linalg.norm(loc-V[k][ir],axis=1)/dist,0,1)**.7 if len(ir) else 0;h[k]+=q*c[k];w[k]+=c[k]
            return 1-h/np.maximum(w,1e-6)
        X=[]
        for m,L in s.g.items():
            V=[];F=[];N=[];C=[];J=[];b=0
            for v,f,n,c,far in L:
                a=occ(v,n);V.append(v);N.append(n);C.append(c*(aomin+(1-aomin)*a)[:,None]);F.append(f+b);b+=len(v)
                if far is None:J.append(f+b-len(v))
                elif far==0:J.append(np.array([[b-1]*3]))
                else:v2,f2,n2,c2=far;a=occ(v2,n2);V.append(v2);N.append(n2);C.append(c2*(aomin+(1-aomin)*a)[:,None]);J.append(f2+b);b+=len(v2)
            X.append((m,*[np.concatenate(q) for q in(V,F,N,C,J)]))
        AP=np.concatenate([x[1] for x in X]);cv=lambda V:np.stack([V[:,0],V[:,2],-V[:,1]],1);lo,hi=cv(AP).min(0),cv(AP).max(0);b64=lambda a:base64.b64encode(a.tobytes()).decode();out=dict(lo=[round(float(v)-.001,3) for v in lo],hi=[round(float(v)+.001,3) for v in hi],g=[]);lo,hi=np.array(out['lo']),np.array(out['hi'])
        for m,V,F,N,C,J in X:
            a=np.abs(N).argmax(1);uv=np.where((a==2)[:,None],V[:,:2],np.stack([np.where(a==1,V[:,0],V[:,1]),V[:,2]],1));w=int(len(V)>65535);I='<u4' if w else '<u2'
            d=dict(m=m,p=b64(np.round((cv(V)-lo)/(hi-lo)*65535).astype('<u2')),n=b64(np.round(cv(N)*127).astype('i1')),c=b64(np.round(np.sqrt(np.clip(C,0,1))*255).astype('u1')),e=0,u=b64(np.round(uv*128).astype('<i2')),i=b64(F.astype(I)),w=w,j=b64(J.astype(I)));out['g'].append(d)
        print('مثلثات',sum(len(x[2]) for x in X),'بعيد',sum(len(x[5]) for x in X));return out
def halter(m,f,dz):
    red=lin('#8e2b22');o=np.array([0,0,dz])
    for c,n,r in(((1.625,0,2.075),(1,0,-.30),.0085),((1.425,0,2.13),(1,0,.55),.009)):V=tube(ring(f,np.array(c)+o,n,.004),r,5,True);m.add('fabric',*V,red,far=0)
    for s in(-1,1):
        a=[];
        for t in np.linspace(0,1,7):x=1.60-.165*t;z=2.085+dz+.035*t;y=np.linspace(0,.16,140);v=f(np.stack([np.full(140,x),s*y,np.full(140,z)],1));a.append((x,s*(y[np.flatnonzero(v>0)[0]]+.004),z))
        m.add('fabric',*tube(a,.008,5),red,far=0)
    # رسن يتدلى من تحت الفك
    m.add('fabric',*tube([(1.625,0,2.018+dz),(1.60,.02,1.90+dz),(1.50,.05,1.70+dz),(1.38,.085,1.55+dz),(1.20,.108,1.44+dz)],.007,5),lin('#c9b48c'),far=0)
def eyes(m,dz):
    for s in(-1,1):m.add('glass',*ball((1.504,s*.0650,2.172+dz),.0205,2),lin('#160c07'),far=0)
def cbody():
    m=Mo();(a,b,n),(a2,b2,n2)=surf(body,(-.92,-.36,.86),(1.86,.36,2.34),.0125,(5600,900));m.add('plas',a,b,n,coat(a,n),far=(a2,b2,n2,coat(a2,n2)))
    V,F,N=tube([(-.82,0,1.385),(-.885,0,1.30),(-.925,0,1.14),(-.935,0,.98)],[.026,.022,.017,.015],6);m.add('plas',V,F,N,lin('#a27a4c'));q=lambda p:ell(p,(-.935,0,.90),(.030,.026,.105))-.010*noise(p*[1,1,.3],40);(a,b,n),=surf(q,(-1.0,-.07,.75),(-.87,.07,1.03),.01,(140,));m.add('plas',a,b,n,lin('#3d281a'));eyes(m,0);halter(m,body,0);return m.pack()
def leg(f,lo,hi,n,kind,dz):
    m=Mo();(a,b,N),(a2,b2,N2)=surf(f,lo,hi,.009,n);c=lambda A,M:coat(A+[0,0,dz],M,0,'u') if kind=='u' else coat(A,M,0,'l');m.add('plas',a,b,N,c(a,N),far=(a2,b2,N2,c(a2,N2)));return m.pack(.25)
def csit():
    m=Mo();(a,b,n),(a2,b2,n2)=surf(sit,(-.95,-.46,-.01),(1.86,.46,1.46),.0125,(6400,1000));dz=-.885;f=lambda p:body(p,dz);m.add('plas',a,b,n,coat(a,n,dz),far=(a2,b2,n2,coat(a2,n2,dz)));V=tube([(-.82,0,.50),(-.90,.03,.38),(-.93,.07,.20),(-.95,.12,.06)],[.026,.021,.017,.022],6);m.add('plas',*V,lin('#8a6238'));eyes(m,dz);halter(m,f,dz);return m.pack(ground=0)
def blanket(m,x0=-.46,x1=.40,zb=1.30):
    """كساء صوف مقلّم يلتف على الظهر حول السنام"""
    def f(p):
        d=np.maximum(torso(p)-.028-.004*noise(p,16),-(torso(p)-.004));bx=np.maximum(np.maximum(x0-p[...,0],p[...,0]-x1),zb-p[...,2]);h=ell(p,(-.07,0,1.86),(.20,.16,.24));return cut(sm(d,d,k=.001),h,.02) if False else -sm(-np.maximum(d,bx),h,k=.02)
    (a,b,n),(a2,b2,n2)=surf(f,(x0-.03,-.36,zb-.03),(x1+.03,.36,1.90),.011,(3800,420))
    def c(P):
        s=(P[:,0]-x0)/.086;i=np.floor(s).astype(int);L=np.array([lin(k) for k in('#7b2420','#d2bb8a','#2c3b4e','#d2bb8a','#9a5a2a','#d2bb8a')]);o=L[i%6]*(1+.12*noise(P,30))[:,None];e=sst(.045,.03,P[:,2]-zb);return mx(o,lin('#5c1c18'),e*.9)
    m.add('fabric',a,b,n,c(a),far=(a2,b2,n2,c(a2)))
def sack(m,c,r,col,seed):
    c=np.array(c);o=np.array([seed*3.1,seed*1.7,0])
    def f(p):
        q=p-c;x,y,z=q[...,0]/r[0],q[...,1]/r[1],q[...,2]/r[2];w=1+.10*np.cos(z*1.6)-.28*sst(.55,1.0,z);d=((np.abs(x/w)**2.8+np.abs(y/w)**2.6+np.abs(z)**3.2)**(1/2.9)-1)*min(r);t=cone(p,c+[0,0,r[2]*.92],c+[0,0,r[2]*1.22],.035,.055);d=sm(d,t,k=.05);fold=np.sin(np.arctan2(y,x)*9+seed)*sst(.35,.95,z);return d-.012*noise(p+o,7)-.004*noise(p+o,24)-.007*fold
    (a,b,n),(a2,b2,n2)=surf(f,c-np.array(r)*1.25-.02,c+np.array(r)*[1.25,1.3,1.45]+.02,.013,(620,130));C=lambda P:lin(col)*(1+.20*noise(P+o,6)+.10*noise(P+o,40))[:,None];m.add('fabric',a,b,n,C(a),far=(a2,b2,n2,C(a2)));t=np.arange(12)*np.pi/6;m.add('fabric',*tube(np.stack([c[0]+np.cos(t)*.040,c[1]+np.sin(t)*.040,np.full(12,c[2]+r[2]*1.04)],1),.009,5,True),lin('#4d3520'),far=0)
def cload():
    m=Mo();blanket(m)
    for s in(-1,1):
        for x,k in((-.235,0),(.225,1)):sack(m,(x,s*(.405+.01*k),1.345),(.200,.128,.30),('#b89d6c','#a88b5a')[(k+(s>0))%2],s*2+k+3)
        for z in(1.44,1.22):
            P=[]
            for t in np.linspace(0,1,15):x=-.47+.93*t;P.append((x,s*(.405+.168*(1-abs(2*t-1)**5)+(-.012 if .42<t<.58 else 0)-(.12*(abs(2*t-1)>.97))),z))
            m.add('fabric',*tube(P,.010,5),lin('#5c4227'),far=0)
        m.add('wood',*tube([(-.36,s*.10,1.70),(-.36,s*.31,1.44)],.021,6),lin('#6b4126'));m.add('wood',*tube([(.30,s*.08,1.70),(.30,s*.30,1.44)],.021,6),lin('#6b4126'))
        m.add('wood',*tube([(-.42,s*.285,1.50),(.36,s*.275,1.50)],.019,6),lin('#74492b'))
    for x in(-.36,.30):m.add('wood',*tube([(x,.02,1.64),(x,-.10,1.79)],.021,6),lin('#6b4126'));m.add('wood',*tube([(x,-.02,1.64),(x,.10,1.79)],.021,6),lin('#6b4126'))
    return m.pack()
# ---- قراءة النماذج المضغوطة وإعادتها كما هي
def unpk(n):
    raw=zlib.decompress(open(B+'d/'+n+'.bin','rb').read(),31);k=int.from_bytes(raw[:4],'little');M=json.loads(raw[8:8+k]);b=np.frombuffer(raw[8+k:],'u1');e=lambda a:base64.b64encode(a.tobytes()).decode()
    def d2(o,n,t):z=b[o:o+n*t].astype('i4')|b[o+n*t:o+2*n*t].astype('i4')<<8;return (np.cumsum(((z>>1)^-(z&1)).reshape(t,n).T,0)&65535).astype('<u2')
    d1=lambda o,n:b[o:o+3*n].reshape(3,n).T.copy();di=lambda o,n:(lambda z:np.cumsum((z>>1)^-(z&1)))(b[o:o+n].astype('i8')|b[o+n:o+2*n].astype('i8')<<8|b[o+2*n:o+3*n].astype('i8')<<16)
    for v in M.values():
        G=[]
        for g in v['g']:
            N,O=g['N'],g['o'];t='<u4' if g['w'] else '<u2';q=dict(m=g['m'],w=g['w'],p=e(d2(O[0],N,3)),n=e(d1(O[1],N)),c=e(d1(O[2],N)),e=e(d1(O[3],N)) if O[3]>=0 else 0,u=e(d2(O[4],N,2)),i=e(di(O[5],g['I']).astype(t)))
            if len(O)>6:q['j']=e(di(O[6],g['J']).astype(t))
            G.append(q)
        v['g']=G
    return M
if __name__=='__main__':
    P=unpk('lm_era');L=dict(cbody=cbody,lfu=lambda:leg(up(1),(-.16,-.13,-.70),(.16,.13,.20),(620,150),'u',1.24),lbu=lambda:leg(up(0),(-.22,-.14,-.72),(.22,.14,.23),(700,160),'u',1.26),lfl=lambda:leg(low,(-.13,-.11,-.66),(.17,.11,.11),(900,170),'l',0),csit=csit,cload=cload)
    for k in sys.argv[1:] or L:print(k);P[k]=L[k]()
    json.dump(P,open(B+'t/lm_era.json','w'),separators=(',',':'));print(os.path.getsize(B+'t/lm_era.json')//1024,'KB')
