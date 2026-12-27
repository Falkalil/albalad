# نقل شكل وجلد رأس ممسوح ضوئيًا (Lee Perry-Smith, CC BY 3.0) إلى رأس الشخصية مع إبقاء العينين
import numpy as np,cv2,os
from scipy.spatial import cKDTree
from scan import load
HD='/home/claude/work/head/'
def rast(uv3,val3,W_,H_):
    """تنقيط مثلثات في فضاء الخامة: uv3 (T,3,2) بالبكسل، val3 (T,3,C)"""
    C=val3.shape[2];out=np.zeros((H_,W_,C),np.float32);m=np.zeros((H_,W_),bool)
    for u,v in zip(uv3,val3):
        x0,y0=np.floor(u.min(0)-1).astype(int);x1,y1=np.ceil(u.max(0)+1).astype(int);x0=max(x0,0);y0=max(y0,0);x1=min(x1,W_-1);y1=min(y1,H_-1)
        if x1<x0 or y1<y0:continue
        a,b,c=u;d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9:continue
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5);w1=((X-a[0])*(c[1]-a[1])-(c[0]-a[0])*(Y-a[1]))/d;w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/d;w0=1-w1-w2;e=-.6/max(np.sqrt(abs(d)),1);k=(w0>=e)&(w1>=e)&(w2>=e)
        if k.any():out[y0:y1+1,x0:x1+1][k]=(w0[k][:,None]*v[0]+w1[k][:,None]*v[1]+w2[k][:,None]*v[2]);m[y0:y1+1,x0:x1+1]|=k
    return out,m
_c={}
def scan():
    if _c:return _c
    P,U,F,_=load();Q=np.empty_like(P);s=.46
    Q[:,0]=P[:,0]*s;Q[:,1]=6.94+(P[:,1]-1.1)*s;Q[:,2]=1.69+(P[:,2]-2.59)*s;_c.update(P=Q,U=U,F=F)
    n=cv2.imread(HD+'Infinite-Level_02_Tangent_SmoothUV.jpg')[...,::-1].astype(np.float32)/127.5-1;n=cv2.resize(n,(1024,1024),interpolation=cv2.INTER_AREA)
    gx,gy=-n[...,0],n[...,1];fx=np.fft.fftfreq(1024)[None];fy=np.fft.fftfreq(1024)[:,None];d=(fx**2+fy**2);d[0,0]=1;h=np.real(np.fft.ifft2((-1j*fx*np.fft.fft2(gx)-1j*fy*np.fft.fft2(gy))/(2*np.pi*d)));h=h-cv2.GaussianBlur(h,(0,0),14);h/=h.std()
    col=cv2.imread(HD+'Map-COL.jpg')[...,::-1].astype(np.float32);uv=np.stack([U[F][...,0],1-U[F][...,1]],-1)*1024;pos,m=rast(uv,Q[F],1024,1024)
    ok=m&(pos[...,1]>5.6);_c.update(T=cKDTree(pos[ok]),C=np.c_[col[ok],h[ok]].astype(np.float32),TV=cKDTree(pos[ok]),X=pos[ok]);return _c
def anchor(V,J):
    """مطابقة الأنف والعينين والذقن بين الرأسين لكل عمر ومقاس"""
    h=V[:13380];c=h[(abs(h[:,0])<.12)];mu=(J['oris05____tail']+J['oris01____tail'])/2;e=J['eye.L____head'];n=c[(c[:,1]>mu[1]+.1)&(c[:,1]<e[1])];i=n[:,2].argmax();ny=np.median(n[n[:,2]>n[i,2]-.02][:,1]);k=(e[1]-ny)/(7.284-6.94);kx=e[0]/.3078
    return lambda q:np.stack([q[:,0]/kx,(q[:,1]-ny)/k+6.94,(q[:,2]-n[i,2])/k+1.69],1),lambda q:np.stack([q[:,0]*kx,(q[:,1]-6.94)*k+ny,(q[:,2]-1.69)*k+n[i,2]],1)
def wts(V,J,FV,wHead):
    h=V[:13380];e=J['eye.L____head'];ax=abs(h[:,0]);jw=J['jaw____head'];d=np.sqrt(((ax-e[0])/.27)**2+((h[:,1]-e[1])/.17)**2)
    eye=np.clip((d-.75)/.7,0,1);ear=np.clip((.80-ax)/.1,0,1)*np.clip((h[:,2]-(jw[2]-.45))/.35,0,1);low=np.clip((h[:,1]-(e[1]-1.05))/.25,0,1);top=np.clip((e[1]+1.0-h[:,1])/.25,0,1);return eye*ear*low*top*(wHead[:13380]>.6)
def shape(V,J,FV,N,wHead,k=1.):
    S=scan();f,g=anchor(V,J);h=f(V[:13380]);w=wts(V,J,FV,wHead);dd,ii=S['T'].query(h,k=6);t=S['X'][ii].mean(1);D=(t-h)*(np.clip((.42-dd[:,0])/.15,0,1))[:,None]
    # أجزاء داخل الفم لا تقابل سطحًا خارجيًا: تتبع جيرانها
    mu=(J['oris05____tail']+J['oris01____tail'])/2;q=V[:13380];ins=(abs(q[:,0])<.42)&(abs(q[:,1]-mu[1])<.40)&(q[:,2]<mu[2]-.16-.5*q[:,0]**2);w=np.where(ins,0,w)
    E=np.concatenate([FV[:,[a,(a+1)%4]] for a in range(4)]);E=np.concatenate([E,E[:,::-1]]);n=13380;deg=np.bincount(E[:,0],minlength=n).astype(float);D=D*w[:,None];c=np.where(ins,0.,1.)
    for it in range(14):
        a=np.stack([np.bincount(E[:,0],D[E[:,1],j],n) for j in range(3)],1)/np.maximum(deg,1)[:,None];lam=np.where(ins,1,.35 if it<5 else 0)[:,None];D=D*(1-lam)+a*lam
    hv=wHead[:13380]>.3;D=D*hv[:,None];V=V.copy();V[:13380]+= (g(h+D*k)-g(h));return V
def paint(sk,V,J,B,FV,wHead,tone,age=0.,base=None):
    """sk: خامة الجلد (float RGB, L×L). تعيد الخامة وخريطة ارتفاع"""
    S=scan();L=sk.shape[0];f,_=anchor(V,J);w=wts(V,J,FV,wHead);hh=f(V[:13380]);uv=B['uvs'].reshape(-1,2);fu=B['faceUVs'].reshape(-1,4);sel=np.where((w[FV].max(1)>0))[0];Fv=FV[sel];Fu=fu[sel];tr=np.concatenate([Fv[:,[0,1,2]],Fv[:,[0,2,3]]]);tu=np.concatenate([Fu[:,[0,1,2]],Fu[:,[0,2,3]]]);px=np.stack([uv[:,0]*L,(1-uv[:,1])*L],1)
    val=np.c_[hh,w];M,m=rast(px[tu],val[tr],L,L);p=M[m];dd,ii=S['T'].query(p[:,:3],k=4);k=1/(dd+.002);k/=k.sum(1,keepdims=True);c=(S['C'][ii]*k[...,None]).sum(1);A=np.zeros((L,L,4),np.float32);A[m]=c;a=np.zeros((L,L),np.float32);a[m]=np.clip(p[:,3]*1.3,0,1)*np.clip((.35-dd[:,0])/.1,0,1);a=cv2.GaussianBlur(a,(0,0),L/400)
    # تعبئة خارج القناع لتجنب حواف
    fill=np.array([A[m][:,i].mean() for i in range(4)],np.float32);A[~m]=fill
    lo=lambda x,s:cv2.GaussianBlur(x,(0,0),s*L/2048)
    mm=lo(m.astype(np.float32),26)[...,None]+1e-3;scl=lo(A[...,:3]*m[...,None],26)/mm;hp=np.clip(A[...,:3]/np.maximum(scl,8),.55,1.5);t0=np.array(tone,np.float32)
    ref=scl[m].mean(0);local=np.clip(scl/ref,.72,1.22);ol=lo(sk.astype(np.float32),26);osk=np.clip(sk/np.maximum(ol,8),.6,1.4)
    lr=np.clip(scl[...,:1]/np.maximum(scl[...,1:2],8)/(ref[0]/ref[1])-1,0,1);local=local*(1-lr*[.35,0,0])
    face=t0*(local**.75)*(hp**1.15)*(osk**(.30+1.1*age));hgt=np.zeros((L,L),np.float32);hgt[m]=np.clip(A[m][:,3],-3,3)
    face*=np.clip(1+.045*hgt,.8,1.2)[...,None];olg=np.log(np.clip(osk.mean(2),.5,1.6));bump=hgt*.10*a+olg*(1.1*age+.4);
    ew=np.clip(1-cv2.GaussianBlur(a,(0,0),L/300),0,1)*(cv2.dilate(a,np.ones((L//18,L//18)))>.5);ew=cv2.GaussianBlur(ew.astype(np.float32),(0,0),L/260)[...,None];lum=sk.mean(2,keepdims=True)/max(sk.mean(),1);sk=sk*(1-ew*.8)+t0*.90*np.clip(lum,.25,1.25)*ew*.8
    # تدرج دم خفيف: الأنف والخدان أدفأ
    out=sk*(1-a[...,None])+face*a[...,None];return np.clip(out,0,255),bump

# ---------- وجوه متنوعة من ICT-FaceKit (رخصة MIT): مركبات هوية مستخلصة من مسح أشخاص حقيقيين ----------
_i={}
def ict(seed,amp=.95,mods=None):
    if not _i:
        d=np.load('/home/claude/work/ict/ict.npz');_i.update({k:d[k] for k in d.files})
    w=np.random.default_rng(seed).normal(0,1,100)*amp;w[0]*=.6
    for k,v in (mods or {}).items():w[k]=v
    P=_i['N']+np.tensordot(w.astype(np.float32),_i['I'],1);F=_i['F'];F=F[F.max(1)<11248];f=P[:11248]
    e=(P[21451:23021].mean(0)+P[23021:24591].mean(0))/2;ex=abs(P[21451:23021].mean(0)[0]-P[23021:24591].mean(0)[0])/2;c=f[(abs(f[:,0])<1)&(f[:,1]<e[1]-1)&(f[:,1]>e[1]-6)];n=c[c[:,2].argmax()]
    # سطح كثيف: رؤوس ومراكز أضلاع وأوجه
    q=f[F];S=np.concatenate([f,q.mean(1),(q+np.roll(q,1,1)).reshape(-1,3)/2,(q*.75+np.roll(q,2,1)*.25).reshape(-1,3)]);return S,e,ex,n
def shape_ict(V,J,FV,wHead,seed,k=1.,amp=.95,mods=None):
    S,e,ex,n=ict(seed,amp,mods);f,g=anchor(V,J);h=f(V[:13380]);s=.3078/ex*(1.0);T=np.empty_like(S);T[:,0]=S[:,0]*s;sy=(7.284-6.94)/(e[1]-n[1]);sy=np.clip(sy,s*.9,s*1.12);T[:,1]=7.284+(S[:,1]-e[1])*sy;T[:,2]=1.69+(S[:,2]-n[2])*s
    w=wts(V,J,FV,wHead);t=cKDTree(T);dd,ii=t.query(h,k=5);D=(T[ii].mean(1)-h)*(np.clip((.55-dd[:,0])/.15,0,1))[:,None]
    mu=(J['oris05____tail']+J['oris01____tail'])/2;q=V[:13380];ins=(abs(q[:,0])<.42)&(abs(q[:,1]-mu[1])<.40)&(q[:,2]<mu[2]-.16-.5*q[:,0]**2);w=np.where(ins,0,w);E=np.concatenate([FV[:,[a,(a+1)%4]] for a in range(4)]);E=np.concatenate([E,E[:,::-1]]);N_=13380;deg=np.maximum(np.bincount(E[:,0],minlength=N_).astype(float),1);D=D*w[:,None]
    for it in range(18):
        a=np.stack([np.bincount(E[:,0],D[E[:,1],j],N_) for j in range(3)],1)/deg[:,None];lam=np.where(ins,1,.4 if it<8 else 0)[:,None];D=D*(1-lam)+a*lam
    D=D*(wHead[:13380]>.3)[:,None];V=V.copy();V[:13380]+=g(h+D*k)-g(h);return V
