"""قط: شكل محسوب من عظام وكتل، ثم سطح مثلثي، ثم وضعيات مشي وجلوس"""
import sys,json,base64,numpy as np;sys.path.insert(0,'/home/claude/work/hum')
from skimage.measure import marching_cubes
from PIL import Image,ImageFilter
v3=lambda *a:np.array(a,float)
J=dict(pel=v3(0,.222,-.135),sp=v3(0,.226,-.03),che=v3(0,.214,.085),nk=v3(0,.246,.135),hd=v3(0,.292,.190))
for s,n in((1,'L'),(-1,'R')):
    J.update({'sh'+n:v3(.036*s,.200,.098),'el'+n:v3(.040*s,.122,.070),'wr'+n:v3(.034*s,.040,.092),'fp'+n:v3(.034*s,.012,.108),'hp'+n:v3(.040*s,.198,-.138),'kn'+n:v3(.047*s,.124,-.092),'hk'+n:v3(.040*s,.064,-.172),'bp'+n:v3(.038*s,.012,-.142)})
TL=[v3(0,.232,-.182),v3(0,.236,-.235),v3(0,.225,-.285),v3(0,.210,-.332),v3(0,.206,-.378),v3(0,.216,-.420)]
for i,p in enumerate(TL):J[f't{i}']=p
BN=[('pel','sp',None),('sp','che','pel'),('che','nk','sp'),('nk','hd','che'),('hd','snt','nk')]
J['snt']=J['hd']+v3(0,-.012,.052)
for n in 'LR':BN+=[('sh'+n,'el'+n,'che'),('el'+n,'wr'+n,'sh'+n),('wr'+n,'fp'+n,'el'+n),('hp'+n,'kn'+n,'pel'),('kn'+n,'hk'+n,'hp'+n),('hk'+n,'bp'+n,'kn'+n)]
BN+=[('pel','t0',None)]+[(f't{i}',f't{i+1}',None) for i in range(5)]
def cone(P,a,b,ra,rb,sx=1.):
    q=P.copy();a=a.copy();b=b.copy();c=a[0];q=(q-[c,0,0])*[1/sx,1,1]+[c,0,0];d=b-a;t=np.clip(((q-a)@d)/(d@d),0,1);t2=t*t*(3-2*t);return (np.linalg.norm(q-a-t[:,None]*d,axis=1)-(ra+(rb-ra)*t2))*min(1,sx)
def ell(P,c,r,rx=0):
    q=P-c
    if rx:co,si=np.cos(rx),np.sin(rx);q=np.stack([q[:,0],q[:,1]*co-q[:,2]*si,q[:,1]*si+q[:,2]*co],1)
    k0=np.linalg.norm(q/r,axis=1);k1=np.linalg.norm(q/np.square(r),axis=1);return k0*(k0-1)/np.maximum(k1,1e-9)
def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def sdf(P):
    j=J;d=cone(P,j['pel'],j['sp'],.050,.050,.86);d=sm(d,cone(P,j['sp'],j['che'],.050,.056,.84),.03);d=sm(d,ell(P,v3(0,.196,-.03),v3(.040,.046,.10)),.03);d=sm(d,ell(P,v3(0,.198,.095),v3(.042,.058,.058)),.025);d=sm(d,cone(P,j['che']+[0,.012,.02],j['hd']+[0,-.004,-.012],.044,.032,.9),.028)
    H=j['hd'];h=ell(P,H+[0,.004,.002],v3(.0435,.0385,.043));h=sm(h,ell(P,H+[0,-.010,.030],v3(.026,.020,.024)),.014);h=sm(h,ell(P,H+[0,.004,.036],v3(.010,.012,.022),.35),.012)
    for s in(1,-1):
        h=sm(h,ell(P,H+[.020*s,-.010,.014],v3(.020,.018,.020)),.014);h=sm(h,ell(P,H+[.0085*s,-.0135,.045],v3(.0105,.0085,.0095)),.006)
        e0=H+[.021*s,.026,-.004];e1=H+[.031*s,.068,-.006];q=P-e0;ax=(e1-e0)/np.linalg.norm(e1-e0);t=q@ax;L=.047;w=.0225*(1-np.clip(t/L,0,1)**1.15)+.0015;fr=v3(.35*s,.0,.94);fr-=ax*(fr@ax);fr/=np.linalg.norm(fr);sd=np.cross(ax,fr);u=q@sd;f=q@fr;bend=f+18*u*u*1.0-.004;ear=np.maximum(np.maximum(abs(u)-w,abs(bend)-.0028),np.maximum(-t-.01,t-L));h=sm(h,ear,.006)
        h=-sm(-h,-(-ell(P,H+[.0165*s,.0075,.0385],v3(.0088,.0072,.0075))),.003) if 0 else h
    d=sm(d,h,.018)
    for n in 'LR':
        l=cone(P,j['sh'+n],j['el'+n],.032,.0195);l=sm(l,cone(P,j['el'+n],j['wr'+n],.0175,.0115),.010);l=sm(l,cone(P,j['wr'+n],j['fp'+n],.0118,.0125),.008);l=sm(l,ell(P,j['fp'+n]+[0,.002,.006],v3(.0145,.0115,.0175)),.006);d=sm(d,l,.020)
        l=cone(P,j['hp'+n],j['kn'+n],.044,.0265);l=sm(l,cone(P,j['kn'+n],j['hk'+n],.024,.0115),.014);l=sm(l,cone(P,j['hk'+n],j['bp'+n],.0112,.0118),.007);l=sm(l,ell(P,j['bp'+n]+[0,.002,.010],v3(.0145,.0115,.019)),.006);d=sm(d,l,.022)
    t=cone(P,j['pel']+[0,.006,-.02],TL[0],.024,.0165);
    for i in range(5):t=sm(t,cone(P,TL[i],TL[i+1],.0165-.0012*i,.0153-.0012*i),.006)
    return sm(d,t,.012)
st=.0032;gx,gy,gz=[np.arange(a,b,st) for a,b in((-.085,.0851),(-.012,.38),(-.455,.275))]
G=np.stack(np.meshgrid(gx,gy,gz,indexing='ij'),-1).reshape(-1,3);D=np.concatenate([sdf(g) for g in np.array_split(G,20)]).reshape(len(gx),len(gy),len(gz))
V,F,_,_=marching_cubes(D,0,spacing=(st,)*3);V+=[gx[0],gy[0],gz[0]];F=F[:,::-1];V[:,1]=np.maximum(V[:,1],.0)
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
def dec(V,F,n):
    m=bpy.data.meshes.new('c');m.from_pydata(V.tolist(),[],F.tolist());o=bpy.data.objects.new('c',m);bpy.context.scene.collection.objects.link(o);s=o.modifiers.new('s','SMOOTH');s.iterations=2;s.factor=.4;d=o.modifiers.new('d','DECIMATE');d.ratio=n/len(F);e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();P=np.array([x.co[:] for x in e.vertices]);e.calc_loop_triangles();T=np.array([t.vertices[:] for t in e.loop_triangles]);return P,T
V,F=dec(V,F,6400);print('mesh',V.shape,F.shape)
n_=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);c_=V[F].mean(1)
if (n_*(c_-[0,.2,-.03])).sum()<0:F=F[:,::-1]
# أوزان
def seg(P,a,b):d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)
RD=dict(pel=.05,sp=.05,che=.045,nk=.034,hd=.036);Ds=[]
for a,b,_ in BN:
    r=RD.get(a,.03 if a[:2] in('sh','hp') else .02 if a[:2]=='kn' else .013)
    if a=='pel' and b=='t0':r=.02
    d=seg(V,J[a],J[b])-r
    if a[-1] in 'LR' and len(a)==3:d=d+np.where(V[:,0]*(1 if a[-1]=='L' else -1)<-.002,.06,0)
    if a=='hd':d=np.where((V[:,1]>J['hd'][1]-.004)|(V[:,2]>J['hd'][2]+.006),d-.02,d+.004)
    Ds.append(d)
Ds=np.array(Ds).T;W=np.exp(-np.maximum(Ds-Ds.min(1,keepdims=True),0)/.0075);W[W<.04]=0;W/=W.sum(1,keepdims=True)
L0={(a,b):np.linalg.norm(J[b]-J[a]) for a,b,_ in BN}
def al(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c+1e-9)
def rotm(ax,t):c,s=np.cos(t),np.sin(t);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def pose(Q,hr):
    """Q: مواضع المفاصل، hr: دوران الجمجمة"""
    Ms=[]
    for a,b,_ in BN:
        R=hr if a=='hd' else al(J[b]-J[a],Q[b]-Q[a]);Ms.append((R,Q[a]-R@J[a]))
    X=np.zeros_like(V);
    for k,(R,t) in enumerate(Ms):X+=W[:,k:k+1]*(V@R.T+t)
    return X,Ms
def ik(a,c,l1,l2,fw):
    """مفصل وسط في المستوى الجانبي"""
    d=c-a;L=min(np.linalg.norm(d),(l1+l2)*.995);d=d/np.linalg.norm(d);x=(l1*l1-l2*l2+L*L)/(2*L);h=np.sqrt(max(l1*l1-x*x,0));n=np.cross(v3(1,0,0),d);n/=np.linalg.norm(n);n=n if n[2]*fw>0 else -n;return a+d*x+n*h,a+d*L
def walk(p):
    Q={k:x.copy() for k,x in J.items()};bob=.004*np.sin(4*np.pi*p);sw=np.sin(2*np.pi*p)
    for k in('pel','sp','che','nk','hd','snt'):Q[k][1]+=bob
    Q['pel'][0]+=.004*sw;Q['che'][0]-=.004*sw;Q['nk'][1]-=.012;Q['nk'][2]+=.006;Q['hd']=Q['nk']+v3(0,.030,.060)*(L0[('nk','hd')]/np.linalg.norm(v3(0,.030,.060)));S=.30;du=.64
    for n,o in(('L',0),('R',.5)):
        for (h,k,f,t),oo,z0 in((('hp','kn','hk','bp'),0,-.142),(('sh','el','wr','fp'),.25,.108)):
            q=(p+o+oo)%1;half=S*du/2
            if q<du:z=half-S*q;y=0;u=0
            else:u=(q-du)/(1-du);e=u*u*(3-2*u);z=-half+2*half*e;y=.034*np.sin(np.pi*u)
            top=Q[h+n]=J[h+n]+v3(.003*sw,bob+(.006*np.cos(2*np.pi*q)),(.012 if h=='sh' else .004)*np.cos(2*np.pi*(q-.05)));paw=v3(J[t+n][0]*.72,J[t+n][1]+y,z0+z)
            # ميل المشط: يرتفع الكعب آخر الارتكاز
            if h=='hp':a=np.radians(np.interp(q,[0,.3,du,.8,1],[62,60,28,40,62]));d=v3(0,np.sin(a),-np.cos(a))*L0[(f+n,t+n)]
            else:a=np.radians(np.interp(q,[0,.3,du,.8,1],[72,88,125,150,72]));d=v3(0,np.sin(a),-np.cos(a))*L0[(f+n,t+n)]
            fk=paw+d;m,fk2=ik(top,fk,L0[(h+n,k+n)],L0[(k+n,f+n)],1 if h=='hp' else -1);Q[k+n]=m;Q[f+n]=fk2;Q[t+n]=paw+(fk2-fk)
    tail(Q,[(-.35+.05*sw,.10*np.sin(2*np.pi*p-i*.5)) for i in range(5)],base=v3(0,.010,-.047),up=[.25,.45,.5,.35,.0]);return Q,rotm('x',.10+.02*np.sin(4*np.pi*p))
def tail(Q,_,base,up,sd=0):
    Q['t0']=Q['pel']+al(J['sp']-J['pel'],Q['sp']-Q['pel'])@(J['t0']-J['pel'])
    a=0
    for i in range(5):
        d=v3(_[i][1]+sd,np.sin(up[i]),-np.cos(up[i]));d/=np.linalg.norm(d);Q[f't{i+1}']=Q[f't{i}']+d*L0[(f't{i}',f't{i+1}')]
def chain(Q,names,pts):
    for k in range(1,len(names)):
        a,b=names[k-1],names[k];d=pts[k]-pts[k-1];Q[b]=Q[a]+d/np.linalg.norm(d)*L0[(a,b)]
def sit(p):
    s=np.sin(2*np.pi*p);Q={};Q['pel']=v3(0,.082,-.085);chain(Q,['pel','sp','che','nk','hd'],[v3(0,.08,-.09),v3(0,.165,-.045),v3(0,.235,.02+.001*s),v3(0,.29,.045),v3(0,.345,.085)])
    for n,g in(('L',1),('R',-1)):
        Q['sh'+n]=Q['che']+v3(.036*g,-.022,.018);chain(Q,['sh'+n,'el'+n,'wr'+n,'fp'+n],[v3(.036*g,.2,.04),v3(.036*g,.125,.022),v3(.026*g,.042,.046),v3(.026*g,.012,.062)])
        dy=.012-Q['fp'+n][1]
        for k in('el','wr','fp'):Q[k+n][1]+=dy*(.4 if k=='el' else 1)
        Q['hp'+n]=Q['pel']+v3(.042*g,-.010,-.002);chain(Q,['hp'+n,'kn'+n,'hk'+n,'bp'+n],[v3(.042*g,.07,-.085),v3(.066*g,.088,.0),v3(.058*g,.022,-.078),v3(.058*g,.012,-.03)]);Q['bp'+n][1]=.012;Q['hk'+n][1]=max(.018,Q['hk'+n][1])
    pts=[v3(0,.03,-.135),v3(.05,.016,-.165),v3(.105,.014,-.15),v3(.135,.014,-.10),v3(.13,.014,-.05),v3(.10+.01*s,.016+.012*max(0,np.sin(4*np.pi*p)),-.008)];Q['t0']=pts[0];chain(Q,[f't{i}' for i in range(6)],pts);Q['snt']=Q['hd']+v3(0,0,.05);return Q,rotm('y',.55*np.sin(2*np.pi*p)+.25*np.sin(4*np.pi*p))@rotm('x',.12+.08*np.sin(4*np.pi*p+1))
def lie(p):
    s=np.sin(2*np.pi*p);Q={};Q['pel']=v3(0,.075,-.13);chain(Q,['pel','sp','che','nk','hd'],[v3(0,.075,-.13),v3(0,.092+.002*s,-.03),v3(0,.088+.002*s,.085),v3(0,.125,.135),v3(0,.170,.185)])
    for n,g in(('L',1),('R',-1)):
        Q['sh'+n]=Q['che']+v3(.038*g,-.018,.012);chain(Q,['sh'+n,'el'+n,'wr'+n,'fp'+n],[v3(.038*g,.07,.1),v3(.05*g,.03,.045),v3(.034*g,.014,.13),v3(.032*g,.012,.15)]);Q['hp'+n]=Q['pel']+v3(.042*g,-.012,0);chain(Q,['hp'+n,'kn'+n,'hk'+n,'bp'+n],[v3(.042*g,.06,-.13),v3(.07*g,.075,-.055),v3(.062*g,.02,-.13),v3(.062*g,.012,-.09)])
    pts=[v3(0,.04,-.18),v3(-.05,.016,-.215),v3(-.105,.014,-.20),v3(-.135,.014,-.155),v3(-.13,.014,-.105),v3(-.115,.016,-.06)];Q['t0']=pts[0];chain(Q,[f't{i}' for i in range(6)],pts);Q['snt']=Q['hd']+v3(0,0,.05);return Q,rotm('y',.35*s)@rotm('x',.05)
# عينان وأنف وشوارب تتبع الجمجمة
H=J['hd'];EX=[];
def ball(c,r,uv,n=8,flat=1.):
    P=[];T=[];
    for i in range(n+1):
        for k in range(2*n):a=np.pi*i/n;b=np.pi*k/n;P.append(c+r*v3(np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)*flat))
    for i in range(n):
        for k in range(2*n):o=i*2*n;q=[o+k,o+(k+1)%(2*n),o+2*n+(k+1)%(2*n),o+2*n+k];T+=[[q[0],q[3],q[2]],[q[0],q[2],q[1]]]
    P=np.array(P);U=np.stack([np.interp(np.hypot(*(P-c)[:,:2].T)/r,[0,1],[0,1])*0+uv[0]+(P-c)[:,0]/r*.03,uv[1]+(P-c)[:,1]/r*.03],1);return P,np.array(T),U
ex=[]
for s in(1,-1):
    # موضع العين على السطح
    q=V[(abs(V[:,0]-.0165*s)<.004)&(abs(V[:,1]-H[1]-.007)<.004)];z=q[:,2].max();ex.append(ball(v3(.0165*s,H[1]+.007,z-.0052),.0080,(.62,.92)))
q=V[abs(V[:,0])<.004];ns=q[q[:,2].argmax()];ex.append(ball(v3(0,ns[1]+.004,ns[2]-.001),.0036,(.78,.92),5))
for s in(1,-1):
    for k in range(4):
        a=v3(.012*s,H[1]-.012-.002*k,ns[2]-.010);b=a+v3(.052*s,.008-.007*k,-.006-.004*k);m=(a+b)/2+v3(0,.004,0);w=v3(0,.00045,0);P=np.array([a-w,a+w,m+w*.6,b]);ex.append((P,np.array([[0,1,2],[0,2,3],[0,2,1],[0,3,2]]),np.tile([.92,.92],(4,1))))
hi=[i for i,b in enumerate(BN) if b[0]=='hd'][0];n0=len(V)
# إسقاط جانبي للخامة
z0,z1,y0,y1=-.45,.27,-.005,.375;U=np.stack([(V[:,2]-z0)/(z1-z0)*.98+.01,1-((V[:,1]-y0)/(y1-y0)*.80+.01)],1);base=n0;FF=[F];UU=[U]
for P,T,u in ex:FF.append(T+base);UU.append(np.stack([u[:,0],1-u[:,1]],1));base+=len(P)
FF=np.concatenate(FF);UU=np.concatenate(UU);fr=[];CI=[[16,.5,.30],[16,7.,0],[8,5.,0]]
for f,(n,_,_) in zip((walk,sit,lie),CI):
    for k in range(n):
        Q,hr=f(k/n);X,M=pose(Q,hr);R,t=M[hi];fr.append(np.concatenate([X]+[P@R.T+t for P,_,_ in ex]))
P=np.array(fr);lo=P.min((0,1));h_=P.max((0,1));q=np.round((P-lo)/(h_-lo)*65535).astype('<u2');b6=lambda a:base64.b64encode(a.tobytes()).decode()
RPp=np.concatenate([V]+[p for p,_,_ in ex]);json.dump(dict(ci=CI,n='cat',v=P.shape[1],f=len(P),t=len(FF),nb=n0,lo=lo.round(4).tolist(),hi=h_.round(4).tolist(),stride=.30,h=.34,pos=b6(q),uv=b6(np.round(np.clip(UU,0,1)*65535).astype('<u2')),idx=b6(FF.astype('<u2')),rest=b6(np.round((RPp+.5)*60000).astype('<u2'))),open('cat.json','w'))
# خامات الفراء
from scipy.ndimage import gaussian_filter as gf
S=1024;rng=np.random.default_rng(3);yy,xx=np.mgrid[0:S,0:S]/S;Z=(xx-.01)/.98*(z1-z0)+z0;Y=((1-yy)-.01)/.80*(y1-y0)+y0
nz=lambda s:(lambda a:(a-a.mean())/a.std())(gf(rng.normal(size=(S,S)),s,mode='wrap'));n1,n2,hair=nz(30),nz(9),(lambda a:(a-a.mean())/a.std())(gf(rng.normal(size=(S,S)),(.7,5)))
def tex(name,base,strp,belly,k=1,patch=None):
    c=np.ones((S,S,3))*base;ph=Z*150+n1*1.5+Y*18+n2*.8;s=np.clip(np.sin(ph)*1.6-.35,0,1)*k;leg=(Y<.12);s=np.where(leg,np.clip(np.sin(Y*330+n1)*1.5-.5,0,1)*k,s);s=np.where((Z>.13)&(Y>.25),np.clip(np.sin(Z*260+Y*120+n1)*1.4-.6,0,1)*k*.8,s);s=gf(s,2)[...,None]
    c=c*(1-s)+np.array(strp)*s;b=np.clip((.168-Y+.008*n1)/.03,0,1)*np.clip((Z+.13)/.03,0,1);b=np.maximum(b,np.clip((.285-Y)/.012,0,1)*np.clip((Z-.205)/.012,0,1));b=np.maximum(b,np.clip((.03-Y)/.01,0,1)*.8)[...,None];c=c*(1-b*.8)+np.array(belly)*b*.8
    if patch is not None:m=np.clip((n1+patch[1])*4,0,1)[...,None];c=c*(1-m)+np.array(patch[0])*m
    c*=(1+.10*hair+.05*n2)[...,None];im=np.clip(c,0,255).astype('u1');im=np.array(im)
    def bx(u,v,r,col,f=None):
        x,y=int(u*S),int((1-v)*S)
        d=np.hypot(xx*S-x,yy*S-y);im[(abs(xx*S-x)<r)&(abs(yy*S-y)<r)]=col
        if f:f(x,y)
    def eye(x,y):
        R=.03*S;dx,dy=(xx*S-x)/R,(yy*S-y)/R;d=np.hypot(dx,dy);im[d<1.6]=(30,24,18);a=d<.93;im[a]=(np.array([168,150,58])*(1-.35*d[a])[:,None]+[10,20,0]*(d[a]<.5)[:,None]).astype('u1');im[(np.hypot(dx/.30,dy/.82)<1)]=(8,8,8);im[np.hypot(dx+.3,dy+.35)<.14]=(255,255,255)
    bx(.62,.92,52,(30,24,18),eye);bx(.78,.92,45,(164,104,96));bx(.92,.92,45,(225,222,214));Image.fromarray(im).save(f'{name}.jpg',quality=88)
tex('cat0',(150,126,98),(82,64,50),(208,194,172),.72);tex('cat1',(172,112,66),(128,74,38),(214,194,166),.6);tex('cat2',(206,201,192),(206,201,192),(212,206,198),0,((38,35,34),-.15));tex('cat3',(118,116,114),(66,64,64),(178,176,172),.5)
print(P.shape,len(FF));import prev;prev.scene(1700,1000,20)
for k,(f,ry,t) in enumerate(((2,1.57,0),(7,1.57,1),(4,.6,0),(18,1.1,0),(22,.35,1),(24,-.5,2),(34,.9,3),(10,3.6,2))):
    c,s=np.cos(ry),np.sin(ry);M=np.array([[c,0,s],[0,1,0],[-s,0,c]]);prev.mesh(P[f]*10@M.T,FF,UU*[1,-1]+[0,1],f'/home/claude/work/cat/cat{t}.jpg',off=((k%4)*.62,0,-(k//4)*.45))
prev.cam((.93,-4.2,.35),(.93,0,-.08),62);prev.render('/tmp/h1.png')
