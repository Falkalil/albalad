import sys;sys.path.insert(0,'/home/claude/work/mo')
from base import *
from c import weld
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.transform import Rotation as Ro
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Rig:
    def __init__(s,k):
        s.k=k;s.d,s.P,s.I,s.U=load(k);d=s.d;s.r=s.P[d['ci'][0][0]].copy();r=s.r;ix,inv,A,L=weld(r,s.I);p=r[ix];s.H=d['h'];h=s.H/1.8;s.h=h;s.ix,s.inv=ix,inv
        c=A.tocoo();G=coo_matrix((np.linalg.norm(p[c.row]-p[c.col],axis=1)+1e-6,(c.row,c.col)),A.shape).tocsr();dg=np.asarray(A.sum(1)).ravel()+1e-9;s.S=diags(1/dg)@A
        s.J={}
        s.W={}
        for sd,sx in(('L',1),('R',-1)):
            m=np.where((p[:,0]*sx>.17*h)&(p[:,1]>.60*h)&(p[:,1]<1.0*h))[0];t=m[np.argmin(p[m][:,1]+(np.abs(p[m][:,0])<.8*np.abs(p[m][:,0]).max())*9)];g=dijkstra(G,indices=t,limit=1.4*h);g[~np.isfinite(g)]=9
            ar=lambda a,b:p[(g>a*h)&(g<b*h)&(p[:,0]*sx>.14*h)].mean(0)
            wr=ar(.15,.23);el=ar(.42,.52);sh=np.array([sx*.175*h,1.45*h,el[2]*.5+wr[2]*0-.01]);s.J['w'+sd]=wr;s.J['e'+sd]=el;s.J['s'+sd]=sh;s.J['t'+sd]=p[t]
            # مسافة عن محور الذراع حتى لا يدخل جانب الجذع
            def seg(a,b):
                u=b-a;tt=np.clip(((p-a)@u)/(u@u),0,1);return np.linalg.norm(p-a-tt[:,None]*u,axis=1)
            dd=np.minimum(seg(sh,el),np.minimum(seg(el,wr),seg(wr,p[t])));wa=(1-ss(.60*h,.80*h,g))*(1-ss(.085*h,.14*h,dd));u=wr-el;we=ss(-.05*h,.05*h,(p-el)@(u/np.linalg.norm(u)))*(wa>.3)
            for _ in range(4):wa=.5*wa+.5*(s.S@wa);we=.5*we+.5*(s.S@we)
            s.W['a'+sd]=wa[inv];s.W['f'+sd]=we[inv]
        s.hip=.93*h;s.knee=.50*h
    def rot(s,X,piv,rv,w):return Ro.from_rotvec(rv[None]*w[:,None]).apply(X-piv)+piv
    def aim(s,a,b):
        a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);n=np.linalg.norm(v);return v/(n+1e-9)*np.arctan2(n,a@b)
    def arm(s,X,sd,el,wr,Y=None):
        """يحرك الذراع من موضعها في الراحة إلى مرفق ورسغ جديدين"""
        J=s.J;a,e,w=J['s'+sd],J['e'+sd],J['w'+sd];R0=Ro.from_rotvec(s.aim(e-a,el-a));f1=R0.apply(w-e);R1=s.aim(f1,wr-el)
        X=s.rot(X,a,R0.as_rotvec(),s.W['a'+sd]);return s.rot(X,el,R1,s.W['f'+sd])
def ik(sh,t,l1,l2,pole):
    d=t-sh;D=min(np.linalg.norm(d),(l1+l2)*.995);u=d/np.linalg.norm(d);t=sh+u*D;c=(l1*l1-l2*l2+D*D)/(2*D);q=pole-u*(pole@u);q/=np.linalg.norm(q);return sh+u*c+q*np.sqrt(max(l1*l1-c*c,0)),t
def save(k,out,P,ci,f=None,**kw):
    r=k if hasattr(k,'d') else Rig(k);d=dict(r.d);lo=P.min((0,1));hi=P.max((0,1));q=np.round((P-lo)/(hi-lo)*65535).astype('<u2');d.update(f=len(P),lo=lo.tolist(),hi=hi.tolist(),ci=ci,pos=base64.b64encode(q.tobytes()).decode(),ride=0,**kw);json.dump(d,open(f'/home/claude/work/b5/t/p_{out}.json','w'))
