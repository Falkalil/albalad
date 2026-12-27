from rig import *
N=24
def sit(k,var=0,test=False):
    s=Rig(k);h=s.h;r=s.r;robe=k in('red','white','abaya','niqab','taupe');out=[]
    y=r[:,1];x=r[:,0];armw=np.maximum(s.W['aL'],s.W['aR']);low=1-ss(.05,.5,armw)
    for f in range(N):
        t=f/N;X=r.copy();br=np.sin(2*np.pi*t*3)
        # الساقان: ثني الركبة ثم الورك
        zc=.02
        fl=ss(1.02*h,.78*h,y)*low if False else (1-ss(.78*h,1.04*h,y))*low
        X[:,2]=np.where(True,zc+(X[:,2]-zc)*(1-(.36 if robe else .16)*fl*ss(.10*h,.3*h,y)),0)
        sp=1+(.22 if robe else .0)*fl*ss(.05,.5,y);X[:,0]*=sp
        kn=(1-ss(.40*h,.60*h,y))*low;kp=np.array([0,s.knee,zc]);X=s.rot(X,kp,np.array([np.radians(86),0,0]),kn)
        if not robe:   # تباعد الركبتين
            sg=np.sign(r[:,0]);X[:,0]+=sg*.055*h*fl*np.clip((s.hip-y)/(.4*h),0,1)
        hp=np.array([0,s.hip,zc-.01]);X=s.rot(X,hp,np.array([np.radians(-84),0,0]),fl)
        # ميل الجذع إلى الخلف قليلًا
        tr=ss(.90*h,1.25*h,y)*(1-0*armw);tr=np.maximum(tr,armw);lean=np.array([np.radians(-7+1.0*br*.4),0,0]);hd=ss(1.50*h,1.60*h,y)*(1-armw)
        # الذراعان
        nk=np.array([0,1.52*h,0]);yaw=np.radians([14*np.sin(2*np.pi*t+var)+6*np.sin(4*np.pi*t+1)][0]);X=s.rot(X,nk,np.array([np.radians(5),yaw,0]),hd)
        up=0
        if var%3!=2:
            c=(t*1.0)%1;up=ss(.10,.22,c)*(1-ss(.36,.50,c))
        J=s.J;L=lambda a,b:np.linalg.norm(J[a]-J[b]);sR,sL=J['sR'],J['sL']
        mouth=np.array([-.105*h,1.475*h,.225*h]);lap=np.array([-.17*h,1.12*h,.34*h]) if var%3!=2 else np.array([-.12*h,1.04*h,.36*h]);tg=lap*(1-up)+mouth*up+np.array([-.05,0,.07])*h*np.sin(np.pi*up)
        e,w=ik(sR,tg,L('sR','eR'),L('eR','wR'),np.array([-.75,-1,-.25]));X=s.arm(X,'R',e,w)
        tg=np.array([.17*h,1.075*h,.37*h])+np.array([0,.012*br*.3,0]);e,w=ik(sL,tg,L('sL','eL'),L('eL','wL'),np.array([.8,-.9,-.3]));X=s.arm(X,'L',e,w)
        X=s.rot(X,hp,lean,tr)
        out.append(X)
    P=np.array(out);foot=P[0][y<.05*h][:,1].min();P[:,:,1]-=foot
    return s,P
if __name__=='__main__':
    import cv2;r=[]
    for k,v in(('red',0),('bare',1),('old',0),('casual',2)):
        s,P=sit(k,v);C=cols(k,s.U)
        for f in(0,7):draw(P[f],s.I,C,'/tmp/s.png',views=((35,0),(90,0)),S=480);r.append(cv2.imread('/tmp/s.png'))
    cv2.imwrite('/tmp/s.png',np.vstack([np.hstack(r[i:i+2]) for i in range(0,8,2)]))
