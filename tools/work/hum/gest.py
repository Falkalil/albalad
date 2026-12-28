"""حركات الوقوف: حديث واستماع والتفات وهاتف وضحك، من Microsoft Rocketbox (MIT).
كل شخصية تحصل على أوزان عظام (3 لكل رأس) بمطابقة سطحها مع جسم Rocketbox في الوقفة نفسها، والحركات مصفوفات عظام مشتركة بين الجميع.
  python3 tools/unpack.py && python3 tools/work/hum/gest_fbx.py && python3 tools/work/hum/gest.py && python3 tools/pack.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hb import *
sys.path.insert(0,B);os.chdir(B);import mkpack as K
G='/tmp/gest/';FPS=10
KEEP=['Pelvis','Spine','Spine1','Spine2','Neck','Head','MJaw','LEyeBlinkTop','REyeBlinkTop','L Clavicle','L UpperArm','L Forearm','L Hand','R Clavicle','R UpperArm','R Forearm','R Hand','L Thigh','L Calf','L Foot','R Thigh','R Calf','R Foot'];NB=len(KEEP)
CL=[('talk1','m_gestic_talk_neutral_01',0,1068),('talk2','m_gestic_talk_neutral_02',0,1333),('talk3','m_gestic_talk_relaxed_01',0,971),('lis','m_gestic_listen_neutral_01',0,977),('acc','m_gestic_listen_accept_01',0,112),('look1','m_idle_look_around_01',0,140),('look2','m_idle_look_around_02',0,136),('think','m_gestic_thoughtful_01',0,406),('laugh','m_gestic_laugh_low',0,338),('wait','m_idle_neutral_03',0,1001),('wave','m_wave_01',0,86),
 ('ftalk1','f_gestic_talk_neutral_01',0,821),('ftalk2','f_gestic_talk_relaxed_01',0,826),('flis','f_gestic_listen_neutral_01',0,644),('facc','f_gestic_listen_accept_01',0,62),('flook1','f_idle_look_around_01',0,135),('fwait','f_idle_neutral_01',0,467)]
REF=dict(m=('m_gestic_listen_neutral_01',24),f=('f_gestic_talk_relaxed_01',780))
AX=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1]],float)
AV={g:dict(np.load(G+g+'_av.npz',allow_pickle=True)) for g in 'mf'};RM={}
def anim(f):z=np.load(G+f+'.npz',allow_pickle=True);return list(z['B']),z['L'].astype(float)
S={}
for g,(f,i) in REF.items():
    b,L=anim(f);a=AV[g];L=L[i];RM[g]=L[[b.index(k) for k in KEEP]];M=L[[b.index(k) for k in a['B']]]@np.linalg.inv(a['M']);w=a['w']/a['w'].sum(1,keepdims=True);V=np.einsum('vb,bij,vj->vi',w,M,np.c_[a['V'],np.ones(len(w))])@AX.T
    m=np.zeros((len(a['B']),NB))
    for j in range(len(a['B'])):
        q=j
        while q>=0 and a['B'][q] not in KEEP:q=a['par'][q]
        m[j,KEEP.index(a['B'][q]) if q>=0 else 0]=1
    w=w@m;T=a['T'];P=V[:,:3];A=np.linalg.norm(np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]),axis=1);n=normals(P,T);r=np.random.default_rng(1);t=np.r_[r.choice(len(T),60000,p=A/A.sum()),r.choice(np.flatnonzero(P[T].mean(1)[:,1]>1.42),25000)];u=np.sort(r.random((len(t),2)),1);c=np.stack([u[:,0],u[:,1]-u[:,0],1-u[:,1]],1)
    S[g]=(np.einsum('nk,nkd->nd',c,P[T[t]]),np.einsum('nk,nkd->nd',c,n[T[t]]),np.einsum('nk,nkb->nb',c,w[T[t]]),P[:,1].max())
def bind(k,g):
    m,P,uv,I=person('p_'+k);X=P[m['ci'][0][0]];s=1.8/m['h'] if g=='m' else 1.71/m['h'];X=X*s;N=normals(X,I);if_=np.einsum('i,i',N[X[:,1]>1.6][:,1],np.ones((X[:,1]>1.6).sum()))
    if if_<0:N=-N
    p,n,w,_=S[g];tr=cKDTree(p);d,j=tr.query(X,60);e=d+.045*(1-np.einsum('vki,vi->vk',n[j],N));o=np.argsort(e,1)[:,:10];e=np.take_along_axis(e,o,1);j=np.take_along_axis(j,o,1);q=1/(e+.004)**2;q/=q.sum(1,keepdims=True);W=np.einsum('vk,vkb->vb',q,w[j])
    # تنعيم على سطح الشخصية بعد وصل الدرزات، والوجه يبقى حادًا
    _,r=np.unique(np.round(X*8000).astype(np.int64),axis=0,return_inverse=True);r=r.ravel();R=r.max()+1;Wr=np.zeros((R,NB));ct=np.bincount(r,minlength=R)[:,None]
    for b in range(NB):Wr[:,b]=np.bincount(r,W[:,b],R)
    Wr/=ct;E=np.unique(np.sort(np.concatenate([r[I[:,[0,1]]],r[I[:,[1,2]]],r[I[:,[2,0]]]]),1),axis=0);Ad=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(R,R)).tocsr();dg=np.maximum(np.asarray(Ad.sum(1)),1);Y=np.zeros(R);Y[r]=X[:,1];far=np.zeros(R);far[r]=d[:,0]
    body=np.where((Y<1.44)|(far>.02),1.,0.)[:,None]
    for _ in range(4):Wr=Wr*(1-.5*body)+.5*body*(Ad@Wr)/dg
    # ذيل الشماغ والطرحة يتبع الصدر لا الذراع
    if k in('red','white','hero','abaya','niqab','taupe','girl'):
        lo=(far>.035)&(Y>.95);arm=[KEEP.index(x) for x in KEEP if 'Arm' in x or 'Forearm' in x or 'Hand' in x];q=Wr[lo][:,arm].sum(1);Z=Wr[lo];Z[:,arm]*=.25;Z[:,3]+=q*.75;Wr[lo]=Z
    W=Wr[r];o=np.argsort(-W,1)[:,:3];w3=np.take_along_axis(W,o,1);w3/=w3.sum(1,keepdims=True);q=np.round(w3*255).astype(int);q[:,0]+=255-q.sum(1);H=W[:,5]>.5;pv=np.array([0,1.50 if g=='m' else 1.42,X[H][:,2].mean()-.02])/s
    return dict(k=float(s),pv=[round(float(v),4) for v in pv],i=base64.b64encode(np.c_[o,np.zeros(len(o),int)].astype('u1').tobytes()).decode(),w=base64.b64encode(np.c_[q,np.zeros(len(q),int)].astype('u1').tobytes()).decode())
def quat(R):
    from scipy.spatial.transform import Rotation as Ro
    return Ro.from_matrix(R.reshape(-1,3,3)).as_quat().reshape(R.shape[:-2]+(4,))
O=dict(nb=NB,fps=FPS,c={},b={});Q=[];n0=0
for name,f,a,b in CL:
    bn,L=anim(f);g=f[0];L=L[a:b][:,[bn.index(k) for k in KEEP]];inv=np.linalg.inv(RM[g]);D=AX@L@inv@np.linalg.inv(AX);ix=np.arange(0,len(L)-1e-6,30/FPS).round().astype(int).clip(0,len(L)-1);D=D[ix];q=quat(D[...,:3,:3])
    for t in range(1,len(q)):s=np.sign((q[t]*q[t-1]).sum(-1,keepdims=True));q[t]*=np.where(s==0,1,s)
    Q.append(np.concatenate([q*32700,D[...,:3,3]*8000],-1));O['c'][name]=[n0,len(D)];n0+=len(D);print(name,len(D),'انزياح',np.abs(D[0]-np.eye(4)).max().round(3),np.abs(D[-1]-np.eye(4)).max().round(3))
Q=np.concatenate(Q).round().clip(-32767,32767).astype(np.int32);O['n']=n0;d=np.diff(Q,axis=0,prepend=0)&65535;d=np.where(d>32767,d-65536,d);z=((d<<1)^(d>>31))&65535;z=z.transpose(1,2,0).reshape(-1);O['d']=base64.b64encode(np.concatenate([z&255,z>>8]).astype('u1').tobytes()).decode()
for k,g in dict(hero='m',essam='m',guard='m',red='m',white='m',old='m',bare='m',boy='m',work='m',casual='m',hood='m',abaya='f',niqab='f',taupe='f',girl='f').items():O['b'][k]=bind(k,g)
p=K.Pk();p.meta=K.generic(p,O);print('إطارات',n0,'حجم',K.dump('ges',p))
