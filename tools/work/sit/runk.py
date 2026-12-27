from rig import *
import mocap as MO,cv2
c=MO.Clip('35_18').cycle(.6,.95);NR=14
def run(k):
    s=Rig(k);h=s.h;r=s.r;ix=c.ix;D,pos=c.sample(NR);P0=c.P0;out=[];leg=(s.hip-.08*h);S=leg/c.leg
    armw=np.maximum(s.W['aL'],s.W['aR']);low=1-ss(.05,.5,armw);y=r[:,1];x=r[:,0]
    sid={'L':ss(-.02*h,.02*h,x),'R':1-ss(-.02*h,.02*h,x)}
    ld=np.minimum(*[np.hypot(x-sx*(.09+.0*y)*h,r[:,2]+.0) for sx in(1,-1)]);cl=(ss(.055*h,.085*h,ld)*ss(.16*h,.24*h,y))*(k=='girl')
    sm=s.S;cw=cl[s.ix]
    for _ in range(3):cw=.5*cw+.5*(sm@cw)
    cl=np.maximum(cl,cw[s.inv]);
    if k=='girl':
        for q in 'LR':s.W['a'+q]=s.W['a'+q]*(1-ss(.0,.10,(.19*h+.05*(1.4*h-y)/h*.6)-np.abs(x))*(y<1.25*h));s.W['f'+q]=np.minimum(s.W['f'+q],s.W['a'+q])
    wide={'L':ss(-.24*h,.24*h,x),'R':1-ss(-.24*h,.24*h,x)};sid={q:sid[q]*(1-cl)+wide[q]*cl for q in 'LR'}
    for f in range(NR):
        X=r.copy();G=D[f];dv=lambda a,b:(lambda v:v/np.linalg.norm(v))(G[ix[a]]@(P0[ix[b]]-P0[ix[a]]))
        # الساقان
        for sd,Lm in(('L','Left'),('R','Right')):
            sx=1 if sd=='L' else -1;w=sid[sd]*low;th=dv(Lm+'UpLeg',Lm+'Leg');sh=dv(Lm+'Leg',Lm+'Foot');hp=np.array([sx*.09*h,s.hip,0]);kp=np.array([sx*.10*h,s.knee,.01]);an=np.array([sx*.10*h,.10*h,-.03*h])
            R0=Ro.from_rotvec(s.aim(kp-hp,th));R1=Ro.from_rotvec(s.aim(R0.apply(an-kp),sh));k1=R0.apply(kp-hp)+hp
            wt=(1-ss(.76*h,1.0*h,y))*w;wk=(1-ss(.42*h,.58*h,y))*w;X=s.rot(X,hp,R0.as_rotvec(),wt*(1-.42*cl));X=s.rot(X,k1,R1.as_rotvec(),wk*(1-.72*cl))
            ft=dv(Lm+'Foot',Lm+'ToeBase') if Lm+'ToeBase' in ix else None
            if ft is not None:
                a1=R1.apply(R0.apply(an-kp))+k1;cur=(R1*R0).apply(np.array([0,-.30,.95]));X=s.rot(X,a1,s.aim(cur,ft)*.8,(1-ss(.07*h,.13*h,y))*w)
        J=s.J
        for sd,Lm in(('L','Left'),('R','Right')):
            ua=dv(Lm+'Arm',Lm+'ForeArm');fa=dv(Lm+'ForeArm',Lm+'Hand');l1=np.linalg.norm(J['e'+sd]-J['s'+sd]);l2=np.linalg.norm(J['w'+sd]-J['e'+sd]);e=J['s'+sd]+ua*l1;X=s.arm(X,sd,e,e+fa*l2)
        hp=np.array([0,s.hip,0]);tr=np.maximum(ss(.86*h,1.2*h,y),armw);X=s.rot(X,hp,np.array([np.radians(9),0,0]),tr);X=s.rot(X,np.array([0,1.5*h,.05*h]),np.array([np.radians(-7),0,0]),ss(1.48*h,1.58*h,y)*(1-armw))
        X[:,1]+=pos[f][1]*S-s.hip;out.append(X)
    P=np.array(out);P[:,:,1]-=np.quantile(P[:,:,1].min(1),.12);return s,P,float(c.dist*S)
if __name__=='__main__':
    r=[]
    for k in('boy','girl'):
        s,P,st=run(k);C=cols(k,s.U);print(k,st,c.T*c.dt)
        a=[]
        for f in(0,3,6,9):draw(P[f],s.I,C,'/tmp/s.png',views=((60,0),),S=460);a.append(cv2.imread('/tmp/s.png'))
        r.append(np.hstack(a))
    cv2.imwrite('/tmp/s.png',np.vstack(r))
