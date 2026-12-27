"""قراءة تسجيلات CMU ونقلها إلى هيكل الشخصية"""
import numpy as np,glob
def rx(a,ax):
    c,s=np.cos(a),np.sin(a);z=np.zeros_like(a);o=np.ones_like(a);M={'X':[o,z,z,z,c,-s,z,s,c],'Y':[c,z,s,z,o,z,-s,z,c],'Z':[c,-s,z,s,c,z,z,z,o]}[ax];return np.stack(M,-1).reshape(a.shape+(3,3))
def load(n):
    f=glob.glob(f'/home/claude/work/mo/c/data/*/{n}.bvh')[0];L=open(f).read().split();i=0;J=[];st=[];cur=None
    while L[i]!='MOTION':
        w=L[i]
        if w in('ROOT','JOINT'):J.append(dict(n=L[i+1],p=st[-1] if st else -1,ch=[]));cur=len(J)-1;i+=2
        elif w=='End':cur=-2;i+=2
        elif w=='{':st.append(cur);i+=1
        elif w=='}':st.pop();i+=1
        elif w=='OFFSET':
            if st[-1]!=-2:J[st[-1]]['o']=np.array(L[i+1:i+4],float)
            i+=4
        elif w=='CHANNELS':k=int(L[i+1]);J[st[-1]]['ch']=L[i+2:i+2+k];i+=2+k
        else:i+=1
    nf=int(L[i+2]);dt=float(L[i+5]);D=np.array(L[i+6:],float).reshape(nf,-1);G=[];P=[];k=0
    for j in J:
        R=np.tile(np.eye(3),(nf,1,1));t=np.tile(j['o'],(nf,1))
        for c in j['ch']:
            v=D[:,k];k+=1
            if c[1:]=='position':t=t.copy();t[:,'XYZ'.index(c[0])]=v
            else:R=R@rx(np.radians(v),c[0])
        if j['p']<0:G.append(R);P.append(t)
        else:a=j['p'];G.append(G[a]@R);P.append(P[a]+np.einsum('nij,j->ni',G[a],j['o']))
    return dict(name=n,ix={j['n']:a for a,j in enumerate(J)},G=np.array(G),P=np.array(P)*0.0254*1.0/.45*.45,dt=dt,n=nf)
def ortho(M):
    U,_,V=np.linalg.svd(M);d=np.sign(np.linalg.det(U@V));U=U.copy();U[...,:,2]*=d[...,None];return U@V
class Clip:
    def __init__(s,n,rng=None):
        m=load(n);s.m=m;ix=m['ix'];s.ix=ix;G,P=m['G'],m['P'];s.T0=G[:,0].copy();s.P0=P[:,0].copy()
        a,b=rng or (2,m['n']);G=G[:,a:b];P=P[:,a:b]
        # الاتجاه: من مسار الحوض أو من خط الوركين عند الوقوف
        h=P[ix['Hips']];v=h[-1]-h[0];hip=(P[ix['LeftUpLeg']]-P[ix['RightUpLeg']]).mean(0);fw=np.cross(hip,[0,1,0])
        if np.hypot(v[0],v[2])<.8:v=fw
        y=np.arctan2(v[0],v[2]);R=rx(np.array(-y),'Y');s.G=np.einsum('ij,anjk->anik',R,G);s.P=np.einsum('ij,anj->ani',R,P);s.dt=m['dt']
        s.leg=sum(np.linalg.norm(s.P0[ix[a]]-s.P0[ix[b]]) for a,b in(('LeftUpLeg','LeftLeg'),('LeftLeg','LeftFoot')))
    def feat(s):
        r=s.P[s.ix['Hips']];F=np.concatenate([s.P[s.ix[k]]-r for k in('LeftFoot','RightFoot','LeftLeg','RightLeg','LeftHand','RightHand','LeftForeArm','RightForeArm','Head')],1);return F
    def cycle(s,lo,hi):
        F=s.feat();V=np.gradient(F,axis=0)/s.dt*.12;F=np.c_[F,V];n=len(F);best=None
        for T in range(int(lo/s.dt),min(int(hi/s.dt),n-2)):
            d=((F[T:]-F[:-T])**2).sum(1);
            d=np.convolve(d,np.ones(3)/3,'same');i=int(d[1:-1].argmin())+1 if len(d)>3 else int(d.argmin())
            if best is None or d[i]<best[0]:best=(d[i],i,T)
        s.err,s.i,s.T=best;h=s.P[s.ix['Hips']];s.dist=h[s.i+s.T,2]-h[s.i,2];return s
    def sample(s,N,fade=.35):
        """N إطارًا لدورة مغلقة: دورانات عامة نسبةً إلى وضعية T، وموضع الحوض بلا تقدم"""
        T,i0=s.T,s.i;out=[];pos=[];h=s.P[s.ix['Hips']];drift=(h[i0+T]-h[i0])
        # لتبدأ الدورة عند ملامسة القدم اليسرى
        def at(t):
            a=int(np.floor(t));f=t-a;a=min(max(a,0),len(h)-2);return (1-f)*s.G[:,a]+f*s.G[:,a+1],(1-f)*h[a]+f*h[a+1]
        for k in range(N):
            u=k/N;M,p=at(i0+u*T);w=np.clip((u-(1-fade))/fade,0,1);w=w*w*(3-2*w)
            if w>0 and i0+u*T-T>=0:M2,p2=at(i0+u*T-T);p2=p2+drift;M=(1-w)*M+w*M2;p=(1-w)*p+w*p2
            elif w>0:
                e=s.G[:,i0]-s.G[:,i0+T];M=M+w*e;p=p+w*(h[i0]+drift-h[i0+T])
            out.append(ortho(M));pos.append(p-h[i0]-drift*u+np.array([0,h[i0][1],0]))
        pos=np.array(pos);pos[:,[0,2]]-=pos[:,[0,2]].mean(0);O=np.array(out)
        if s.dist>.2:
            fz=[]
            for k in range(N):
                a=int(min(i0+k/N*T,len(h)-1));fz.append(s.P[s.ix['LeftFoot'],a,2]-h[a,2])
            r=int(np.argmax(fz));O=np.roll(O,-r,0);pos=np.roll(pos,-r,0)   # الطور صفر = أقصى تقدم للقدم اليسرى
        return O@s.T0.transpose(0,2,1)[None],pos
if __name__=='__main__':
    for n in '07_01 07_02 07_03 07_06 07_07 07_08 07_09 07_10 07_11 07_12 08_01 08_02 08_03 08_06 08_08 08_09 08_10 35_01 35_02 35_03 35_04 16_15 16_16 16_47 49_01 37_01'.split():
        try:c=Clip(n).cycle(.8,1.5);print(n,c.m['n'],'err %.4f T %.2fs dist %.2f v %.2f leg %.2f'%(c.err,c.T*c.dt,c.dist,c.dist/(c.T*c.dt),c.leg))
        except Exception as e:print(n,e)
    for n in '35_17 35_18 35_19 35_20 35_21 35_22 35_23 35_24 35_25 35_26 16_45 16_46'.split():
        try:c=Clip(n).cycle(.55,.95);print(n,c.m['n'],'err %.4f T %.2fs dist %.2f v %.2f'%(c.err,c.T*c.dt,c.dist,c.dist/(c.T*c.dt)))
        except Exception as e:print(n,e)
    for n in '77_02 82_08 40_10 40_11'.split():
        c=Clip(n);h=c.P[c.ix['Hips']];v=np.linalg.norm(np.gradient(h,axis=0),axis=1)/c.dt;print(n,c.m['n'],c.dt,[round(float(x),2) for x in v[::120]])
