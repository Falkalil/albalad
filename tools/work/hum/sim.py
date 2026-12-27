"""محاكاة قماش للثوب والشماغ: يأخذ أجزاء الشخصية ويعيد إطاراتها بثنيات فيزيائية"""
import bpy,numpy as np
from char import *
def grid_up(q,nR,nC,frames_P,kr,kc):
    pass
def tri(F):return np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])
def weld(F,P):
    u,ix,inv=np.unique(np.round(P,5),axis=0,return_index=True,return_inverse=True);return ix,inv.ravel()
def subdiv(P,F,uv,n):
    """تقسيم خطي (الإطارات أيضًا) مع حفظ الدرزات"""
    for _ in range(n):
        N=P.shape[1];E=np.concatenate([np.sort(F[:,[i,(i+1)%4]],1) for i in range(4)]);u,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel().reshape(4,-1)
        P=np.concatenate([P,(P[:,u[:,0]]+P[:,u[:,1]])/2,P[:,F].mean(2)],1);uv=np.concatenate([uv,(uv[u[:,0]]+uv[u[:,1]])/2,uv[F].mean(1)]);e=inv+N;c=N+len(u)+np.arange(len(F))
        F=np.concatenate([np.stack([F[:,i],e[i],c,e[(i-1)%4]],1) for i in range(4)])
    return P,F,uv
import ctypes
LIB=ctypes.CDLL('/home/claude/work/hum/cl.so')
REST=None;BODY=None;HEAD0=None;TL=.93
fp=lambda a:np.ascontiguousarray(a,np.float32);ip=lambda a:np.ascontiguousarray(a,np.int32)
def simulate(P,F,pin,colliders,seq,grab,kb=.06,thick=.006,damp=1.6,fric=.35,it=14,sub=10):
    """seq=[(فهرس، مدة)]؛ grab={فهرس:[مواضع الحفظ في التسلسل]}"""
    Q,G=colliders[0];Nn=np.array([normals(q,G) for q in Q]);n=P.shape[1]
    E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]],F[:,[0,2]],F[:,[1,3]]]),1),axis=0)
    # أزواج الانحناء: جيران متقابلان عبر رأس
    nb=[set() for _ in range(n)];fs=[set() for _ in range(n)]
    for k,f in enumerate(F.tolist()):
        for a in range(4):nb[f[a]].update((f[(a+1)%4],f[(a-1)%4]));fs[f[a]].add(k)
    BB=[(a,b) for v in range(n) for a in nb[v] for b in nb[v] if a<b and not fs[a]&fs[b]&fs[v]];B=np.unique(np.array(BB),axis=0)
    R=REST if REST is not None else P[seq[0][0]];ln=lambda e:np.linalg.norm(R[e[:,0]]-R[e[:,1]],axis=1);rg=np.random.default_rng(0);E=E[rg.permutation(len(E))]
    sv=[];
    for i in sorted(grab):
        for k in grab[i]:sv.append((i,k))
    out=np.zeros((len(sv),n,3),np.float32);x=fp(P[seq[0][0]].copy());a=[fp(P),fp(pin),ip(E),fp(ln(E)),ip(B),fp(ln(B)),fp(Q),fp(Nn),ip([s for s,_ in seq]),fp([d for _,d in seq]),ip([k for _,k in sv])];c=ctypes;pt=lambda z:z.ctypes.data_as(c.c_void_p);fl=c.c_float
    LIB.run(n,pt(x),pt(a[0]),pt(a[1]),len(E),pt(a[2]),pt(a[3]),len(B),pt(a[4]),pt(a[5]),fl(kb),Q.shape[1],pt(a[6]),pt(a[7]),len(seq),pt(a[8]),pt(a[9]),sub,it,fl(thick),fl(damp),fl(fric),len(sv),pt(a[10]),pt(out))
    res={}
    for i in grab:
        o=[out[q] for q,(j,_) in enumerate(sv) if j==i]
        if len(o)==2:
            sg=[g for g in SEG if g[0]<=i<g[0]+g[1]][0];w=np.clip(((i-sg[0])/sg[1]-.5)/.5,0,1);w=w*w*(3-2*w);res[i]=o[1]*(1-w)+o[0]*w
        else:res[i]=o[0]
    return res
SEG=[]
def schedule(INFO):
    """وقوف ثم مشي ثم جري، بأزمنة التسجيل الحقيقية"""
    global SEG;SEG=[];o=0
    for c in INFO:SEG.append((o,c['n'],c['T']/c['n']));o+=c['n']
    idle=SEG[1];a=idle[0];seq=[(a,.05)]*46;grab={}
    def loop(sg,cy):
        o,n,dt=sg
        for i in range(n):grab[o+i]=[]
        for c in range(cy):
            for i in range(n):
                seq.append((o+i,dt if i or c else .10))
                if c>=cy-2:grab[o+i].append(len(seq)-1)
        seq.append((o,dt))
    if idle[1]>1:loop(idle,3)
    else:grab[a]=[45]
    loop(SEG[0],5)
    if len(SEG)>2:loop(SEG[2],5)
    return seq,grab
def prep(q,n):
    P,F,uv=subdiv(q['frames']*.1,q['F'],q['uv'],n);ix,inv=weld(F,P[0]);G=inv[F];ok=np.array([len(set(f))==4 for f in G.tolist()]);return P,F,uv,ix,inv,G[ok]
def drive(q,n,pinf,restf,col,seq,grab,**k):
    P,F,uv,ix,inv,G=prep(q,n);Pw=P[:,ix];used=np.unique(G);assert len(used)==len(ix),(len(used),len(ix))
    global REST;REST=restf(Pw[seq[0][0]].copy());X=simulate(Pw,G,pinf(Pw[seq[0][0]],ix),col,seq,grab,**k)
    out=np.array([X[i] if i in X else Pw[i] for i in range(len(P))]);
    return dict(q,frames=out[:,inv]*10,F=F,uv=uv)
def triangle(sh,seq,grab,NW,J,hq=True,agal=True):
    """شماغ حقيقي: مربع قماش مطوي مثلثًا يُلقى على الرأس ثم ينسدل بالجاذبية"""
    B_=BODY*.1;hd=wHead[:13380]>.6;I=HEAD0*.1;ey=.5*(I[:,1].max()+I[:,1].min())+.0;c=np.array([0,I[:,1].max()-.115,I[:,2].mean()-.004]);L=TL;nU,nV=(141,52) if hq else (81,30)
    u=np.linspace(-L+.035,L-.035,nU);t=np.linspace(0,1,nV);UU=np.repeat(u[None],nV,0);VV=t[:,None]*(L-abs(u))[None]
    D=I-c;Dn=D/np.linalg.norm(D,axis=1,keepdims=True);Dr=np.linalg.norm(D,axis=1)
    def surf(a,b):
        ph=math.radians(24)+b/.112;ps=a/.098;d=np.stack([np.sin(ps),np.cos(ps)*np.sin(ph),np.cos(ps)*np.cos(ph)],-1).reshape(-1,3);w=np.exp((d@Dn.T-1)*420)+1e-30;r=(w*Dr).sum(1)/w.sum(1);aa,bb=a.ravel(),b.ravel();r=r+.013+.022*np.exp(-(bb/.026)**2)+(.017*np.exp(-(aa/.0065)**2)-.007*np.exp(-((abs(aa)-.020)/.010)**2))*np.exp(-(bb/.060)**2)+.003*np.sin(a.ravel()*150)*np.exp(-(b.ravel()/.05)**2);return c+d*r[:,None]
    cu=np.clip(UU,-.145,.145);cv=np.clip(VV,0,.25);P0=surf(cu,cv).reshape(nV,nU,3);du=abs(UU)-abs(cu);dv=VV-cv;P0=P0+du[...,None]*np.stack([np.sign(UU)*.955,np.full_like(UU,-.295),np.zeros_like(UU)],-1)+dv[...,None]*np.array([0,-.25,-.968]);P0=P0.reshape(-1,3)
    F=np.array([[a*nU+i,(a+1)*nU+i,(a+1)*nU+i+1,a*nU+i+1] for a in range(nV-1) for i in range(nU-1)])
    A=I-I.mean(0);P=[];RM=[];TM_=[]
    for f in range(len(B_)):
        X=B_[f][hd];U_,_,Vt=np.linalg.svd(A.T@(X-X.mean(0)));R=(U_@np.diag([1,1,np.sign(np.linalg.det(U_@Vt))])@Vt).T;RM.append(R);TM_.append(X.mean(0));P.append((P0-I.mean(0))@R.T+X.mean(0))
    P=np.array(P);pin=np.clip((.150-abs(UU))/.012,0,1)*np.clip((.250-VV)/.02,0,1)*np.clip((VV-.010)/.02+(abs(UU)<.05),0,1);global REST
    # الطول الأصلي من القماش المفرود
    REST=np.stack([UU,np.zeros_like(UU),-VV],-1).reshape(-1,3)
    hb=((wHead+wNeck+wTorso)[:13380][FV]>.5).all(1);ids=np.unique(FV[hb]);mp=-np.ones(13380,int);mp[ids]=np.arange(len(ids));Q=np.concatenate([B_[:,ids],sh['frames']*.1],1);G=np.concatenate([mp[FV[hb]],sh['F']+len(ids)])
    X=simulate(P,F,pin.ravel(),[(Q,G)],seq,grab,kb=.10,thick=.0095,damp=2.2,fric=.5,it=18,sub=12);fr=np.array([X[i] for i in range(len(P))])*10;W0=np.zeros((len(P0),W.shape[1]))
    # عقال فوق الشماغ
    global AGAL;AGAL=[];th=np.linspace(0,2*np.pi,40 if hq else 20,endpoint=False);el=np.radians(35+9*np.cos(th))
    for j in((0,1) if agal else ()):
        e=el+j*.20;d=np.stack([np.cos(e)*np.sin(th),np.sin(e),np.cos(e)*np.cos(th)],1);w=np.exp((d@Dn.T-1)*300)+1e-30;Rr=(w*Dr).sum(1)/w.sum(1)
        S_=P0[pin.ravel()>.9]-c;Sr=np.linalg.norm(S_,axis=1);w2=np.exp(((d@(S_/Sr[:,None]).T)-1)*500)+1e-30;Rr=np.maximum(Rr+.014,(w2*Sr).sum(1)/w2.sum(1))+.0065;p_,f_=tube(c+d*(Rr-.0025)[:,None],.0088,8 if hq else 5,True);p_=(p_-I.mean(0))@RM[NW].T+TM_[NW];AGAL.append(dict(n='agal',P=p_*10,bind=NW,F=f_,uv=np.full((len(p_),2),.5),part='dark',dec=1,raw=True,rigid=True,HB=True))
    global HRT;HRT=[];Bw=B_
    return dict(n='drape',P=fr[NW],frames=fr,W=W0,F=F,uv=np.stack([(UU/L+1)/2,VV/L],-1).reshape(-1,2),part='drape',dec=1,two=True)
def clothe(parts,J,V,INFO,nd=1,tri_=False,hq=True,agal=True,saudi=False):
    NW=INFO[0]['n'];seq,grab=schedule(INFO);S={q['n']:q for q in parts};b=[f for f in range(0)]
    import human as H
    # جسم للتصادم بلا ذراعين
    vb=BODY;arm=(wArm+wHand)[:13380]
    fa=(arm[FV]<.35).all(1);ids=np.unique(FV[fa]);mp=-np.ones(13380,int);mp[ids]=np.arange(len(ids));B0=vb[:,ids]*.1;FB=mp[FV[fa]]
    ff=(((wArm+wHand+wTorso)[:13380])[FV]>.3).all(1);i2=np.unique(FV[ff]);mp2=-np.ones(13380,int);mp2[i2]=np.arange(len(i2));B2=vb[:,i2]*.1;F2=mp2[FV[ff]]
    res={}
    if 'shirt' in S:
        q=S['shirt'];wa=q['W'][:,[BI[n] for n in BI if n.startswith(('upperarm','lowerarm','wrist'))]].sum(1)
        dw=np.linalg.norm(q['P']-np.where(q['P'][:,:1]>0,J['wrist.L____head'],J['wrist.R____head']),axis=1);P,F,uv,ix,inv,G=prep(dict(q,uv=np.c_[q['uv'],wa,(dw<1.0)*1. if saudi else dw*0]),nd);W_=uv[:,2][ix];CF_=uv[:,3][ix];WAS=uv[:,2]
        def pin(p,ix):return np.maximum(np.where(W_<.35,1.,np.clip(1-(W_-.35)/.3,.0,1)),CF_)
        def rest(p):return p
        res['shirt']=drive(q,nd,pin,rest,[(B2,F2)],seq,grab,kb=.16 if saudi else .05,thick=.007)
    sh=res.get('shirt',S.get('shirt'))
    if 'skirt' in S:
        # الصف الأعلى يلتصق بسطح القميص
        q=dict(S['skirt']);fr=q['frames'].copy();t0=q['uv'][:,1]<1e-6;sf=sh['frames']
        for f in range(len(fr)):
            x=fr[f][t0];s_=sf[f][WAS<.35];s_=s_[(s_[:,1]>x[:,1].min()-.4)&(s_[:,1]<x[:,1].max()+.4)];c=x[:,[0,2]].mean(0);s_=s_[(np.linalg.norm(s_[:,[0,2]]-c,axis=1)<2.05)];a1=np.arctan2(s_[:,0]-c[0],s_[:,2]-c[1]);r1=np.linalg.norm(s_[:,[0,2]]-c,axis=1);a=np.arctan2(x[:,0]-c[0],x[:,2]-c[1]);d=np.cos(a[:,None]-a1[None]);w=np.exp((d-1)*260-((x[:,1][:,None]-s_[:,1][None])/.13)**2)+1e-30;r=(w*r1).sum(1)/w.sum(1)+.02
            fr[f][t0,0]=c[0]+np.sin(a)*r;fr[f][t0,2]=c[1]+np.cos(a)*r
        q['frames']=fr;S['skirt']=q
        top_=prep(dict(S['skirt'],uv=S['skirt']['uv']),nd);tv=top_[2][:,1][top_[3]]
        def pin(p,ix):return np.where(tv<1e-6,1.,0.)
        def rest(p):
            c=p[:,[0,2]].mean(0);t=np.clip((p[:,1].max()-p[:,1])/.35,0,1);k=1+(.07 if saudi else .16)*t;p[:,0]=c[0]+(p[:,0]-c[0])*k;p[:,2]=c[1]+(p[:,2]-c[1])*k;return p
        q0=S['shirt'];wa=q0['W'][:,[BI[n] for n in BI if n.startswith(('upperarm','lowerarm','wrist'))]].sum(1);fk=(wa[q0['F']]<.3).all(1);CB=(np.concatenate([B0,q0['frames']*.1],1),np.concatenate([FB,q0['F'][fk]+B0.shape[1]]))
        res['skirt']=drive(S['skirt'],nd,pin,rest,[CB],seq,grab,kb=.26 if saudi else .08,thick=.006,damp=2.4 if saudi else 1.6)
    if tri_:parts=parts+[triangle(sh,seq,grab,NW,J,hq,agal)]+AGAL
    if 'drape' in S:
        q=S['drape'];hw=q['W'][:,BI['head']]
        P,F,uv,ix,inv,G=prep(dict(q,uv=np.c_[q['uv'],hw]),nd);H_=uv[:,2][ix]
        def pin(p,ix):return np.clip((H_-.55)/.4,0,1)
        def rest(p):return p
        res['drape']=drive(q,nd,pin,rest,[(sh['frames']*.1,sh['F'])],seq,grab,kb=.05,thick=.013)
    parts=[res.get(q['n'],q) for q in parts]
    if tri_:import char;parts+=char.details(parts,NW,hq)
    return parts
