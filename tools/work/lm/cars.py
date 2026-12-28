"""سيارات بلا علامات: أسطح محسوبة، نوافذ وفواصل أبواب وأنوار وعجلات مجسمة"""
import sys,numpy as np,math
CL=['paint','glass','chrome','black','rubber','rim','head','tail','amber','plate','dark','drl','int','drv','led']
COL=dict(paint='#ffffff',glass='#0c1013',chrome='#c9ccd0',black='#141517',rubber='#17171a',rim='#c2c6ca',head='#23272c',tail='#6a0a0d',amber='#c05a10',plate='#dcdcd6',dark='#08080a',drl='#ffffff',int='#4a443d',drv='#efece4',led='#a01014')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a+1e-9),0,1))
def spl(pts):
    p=np.array(sorted(pts),float);from scipy.interpolate import PchipInterpolator as P;f=P(p[:,0],p[:,1],extrapolate=False);lo,hi=p[0],p[-1]
    return lambda x:np.where(x<=lo[0],lo[1],np.where(x>=hi[0],hi[1],np.nan_to_num(f(np.clip(x,lo[0],hi[0])))))
T=dict(
 sedan=dict(p=(9.5,3.4),L=4.88,W=.92,ax=(1.47,-1.36),R=.335,sill=.185,H=1.45,belt=[(-2.44,.93),(-2.2,1.0),(-1.7,1.02),(-1.0,.985),(0,.955),(.8,.945),(1.3,.915),(1.9,.835),(2.25,.755),(2.44,.70)],front=[(.15,-.13),(.25,-.03),(.42,0),(.58,-.02),(.70,-.06),(.80,-.12)],rear=[(.18,-.14),(.32,-.02),(.52,0),(.80,-.045),(.95,-.07),(1.02,-.10)],a=(1.06,.20),c=(-1.80,-1.02),yb=.80,yr=.565,doors=(.92,-.10,-1.13),win=[(.60,-.08),(-.16,-1.17)],crown=.05,roofd=.035,quarter=(-1.22,-1.52)),
 suv=dict(p=(13.,4.2),L=4.95,W=.965,ax=(1.50,-1.34),R=.40,sill=.37,H=1.87,belt=[(-2.475,1.10),(-2.2,1.16),(-1,1.15),(0,1.135),(1,1.13),(1.6,1.12),(2.1,1.10),(2.36,1.065),(2.475,1.02)],front=[(.30,-.14),(.42,-.03),(.60,0),(.85,-.02),(1.0,-.045),(1.12,-.09)],rear=[(.32,-.12),(.48,0),(.70,-.01),(1.0,-.035),(1.16,-.05)],a=(1.08,.55),c=(-2.36,-2.12),yb=.875,yr=.685,doors=(1.0,-.05,-1.02),win=[(.70,-.03),(-.10,-1.02),(-1.12,-2.02)],crown=.045,roofd=.03,rails=1,clad=1,quarter=None),
 pickup=dict(p=(16.,4.6),L=5.32,W=.93,ax=(1.62,-1.46),R=.385,sill=.40,H=1.79,belt=[(-2.66,1.07),(-1,1.08),(0,1.075),(1,1.07),(1.7,1.065),(2.2,1.05),(2.5,1.02),(2.66,.985)],front=[(.32,-.14),(.44,-.03),(.62,0),(.86,-.010),(1.0,-.035),(1.12,-.09)],rear=[(.36,-.06),(.5,0),(.62,0),(.64,-.05),(1.07,-.05)],a=(1.16,.58),c=(-.74,-.55),yb=.80,yr=.615,doors=(1.08,.12,-.66),win=[(.80,.14),(.06,-.62)],crown=.05,roofd=.03,bed=1,clad=1,quarter=None),
 van=dict(p=(10.,3.2),L=4.92,W=.895,ax=(1.42,-1.22),R=.33,sill=.26,H=2.02,belt=[(-2.46,1.10),(-1,1.10),(1,1.09),(1.8,1.06),(2.2,1.0),(2.46,.93)],front=[(.18,-.10),(.32,0),(.55,0),(.80,-.03),(1.0,-.08),(1.08,-.12)],rear=[(.22,-.05),(.40,0),(1.1,-.015)],a=(2.06,1.40),c=(-2.42,-2.33),yb=.845,yr=.70,doors=(1.72,.72,-.62),win=[(1.55,.74),(.66,-.60),(-.70,-2.12)],crown=.03,roofd=.035,quarter=None),
 classic=dict(**{'as':'sedan'},p=(16.,4.2),L=4.72,W=.87,ax=(1.42,-1.30),R=.315,sill=.225,H=1.43,belt=[(-2.36,.90),(-2.1,.935),(-1,.94),(0,.935),(1,.925),(1.8,.895),(2.2,.86),(2.36,.83)],front=[(.18,-.06),(.30,-.01),(.45,0),(.62,-.005),(.76,-.02),(.88,-.05)],rear=[(.22,-.05),(.36,0),(.7,-.005),(.88,-.03),(.95,-.05)],a=(.98,.42),c=(-1.62,-1.16),yb=.775,yr=.61,doors=(.86,-.08,-1.02),win=[(.56,-.06),(-.13,-1.02)],crown=.03,roofd=.028,quarter=None,old=1),
 hatch=dict(L=3.98,W=.86,ax=(1.24,-1.24),R=.305,sill=.19,H=1.50,belt=[(-1.99,.95),(-1.6,1.02),(-.8,1.0),(0,.965),(.7,.945),(1.2,.91),(1.65,.82),(1.99,.70)],front=[(.15,-.12),(.27,-.02),(.42,0),(.58,-.02),(.72,-.07),(.82,-.14)],rear=[(.20,-.12),(.35,0),(.55,0),(.9,-.05),(1.02,-.08)],a=(.96,.22),c=(-1.86,-1.52),yb=.765,yr=.555,doors=(.80,-.16,-1.02),win=[(.50,-.13),(-.21,-1.06)],crown=.05,roofd=.03,quarter=(-1.12,-1.42)))
class B:
    def __init__(s):s.F=[];s.w=0
    def f(s,P,m,c=None):
        q=[tuple(map(float,p)) for p in P];u=[]
        for p in q:
            if not u or max(abs(a-b) for a,b in zip(p,u[-1]))>1e-5:u.append(p)
        if len(u)>1 and max(abs(a-b) for a,b in zip(u[0],u[-1]))<=1e-5:u.pop()
        if len(u)>=3:s.F.append((u,CL.index(m),c or COL[m],s.w))
    def both(s,P,m,c=None):s.f(P,m,c);s.f([(x,-y,z) for x,y,z in P][::-1],m,c)
    def box(s,x0,x1,y0,y1,z0,z1,m,mir=False,c=None):
        p=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        for a in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):(s.both if mir else s.f)([p[i] for i in a],m,c)
def grid(b,G,mat,mir=True,regs=(),flip=False):
    """شبكة نقاط G[i][j] ومناطق غائرة: (i0,i1,j0,j1,عمق,مادة,مادة الجدار)"""
    ni,nj=G.shape[:2];own=-np.ones((ni-1,nj-1),int)
    for k,r in enumerate(regs):own[r[0]:r[1],r[2]:r[3]]=k
    N=np.zeros_like(G);du=np.gradient(G,axis=0);dv=np.gradient(G,axis=1);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9;N*=-1 if flip else 1
    e=(b.both if mir else b.f);o=(lambda P,m:e(P[::-1],m)) if flip else e
    D=[G-N*r[4] for r in regs]
    for i in range(ni-1):
        for j in range(nj-1):
            k=own[i,j];g=G if k<0 else D[k];o([g[i,j],g[i+1,j],g[i+1,j+1],g[i,j+1]],mat(i,j) if k<0 else regs[k][5])
            if k>=0 and abs(regs[k][4])>1e-4:
                w=regs[k][6]
                for (a,c),(p,q) in((((i,j),(i,j+1)),(i-1,j)),(((i+1,j+1),(i+1,j)),(i+1,j)),(((i+1,j),(i,j)),(i,j-1)),(((i,j+1),(i+1,j+1)),(i,j+1))):
                    if 0<=p<ni-1 and (not 0<=q<nj-1 or own[p,q]!=k):o([G[a],g[a],g[c],G[c]][::1],w)
    return N
def car(k,lod=0):
    t=T[k];k=t.get('as',k);b=B();A0=t['L']/2;W=t['W'];hi=lod==0;belt=spl(t['belt']);fr=spl(t['front']);re=spl(t['rear']);p1,p2=t.get('p',(8.,3.));R=t['R'];Ra=R+.065;az=R
    zb0=float(belt(0));zl=t['sill'];hh=zb0-zl;old=t.get('old')
    pr=spl([(zl-.05,.915),(zl+hh*.10,.968),(zl+hh*.235,.993),(zl+hh*.265,.984),(zl+hh*.50,.958 if not old else .985),(zl+hh*.70,.975 if not old else .992),(zl+hh*.775,.996),(zl+hh*.80,1.006),(zl+hh*.835,.990),(zl+hh*.93,.974),(zb0+.10,.940)])
    yn=lambda x:W*(1-np.minimum(np.abs(x/A0),1)**p1)**(1/p2)
    def hoop(x,z):
        s=ss(A0*.62,A0,np.abs(x));dx=np.where(x>0,fr(z),-re(z))*s;y=yn(x)*pr(z)
        for a in t['ax']:  # انتفاخ خفيف حول الأقواس
            d=np.hypot(x-a,(z-az));y=y+.014*np.exp(-((d-Ra)/.07)**2)*(np.abs(x)<A0*.93)
        return np.stack([x+dx,y,z],-1)
    # المحطات الطولية: كثيفة عند الأقواس والأركان
    gaps=[g for g in t['doors']];X=[]
    n=26 if hi else 8;xs=list(np.linspace(-A0*.80,A0*.80,n))
    for a in t['ax']:xs=[x for x in xs if abs(x-a)>Ra+.02];xs+=list(a+Ra*np.cos(np.linspace(0,math.pi,19 if hi else 7)))
    q=np.array([1,.93,.86,.78,.70,.60,.50,.40,.30,.20,.10,0] if hi else [.9,.62,.32,0]);qx=A0*(1-(q*1.0)**p2)**(1/p1);qx[-1]=A0
    c0=A0*np.array([.825,.85,.875,.90,.925] if hi else [.88]);
    xs+=list(c0)+list(-c0)
    qa=[v for v in qx if v>A0*.935];xs+=qa+[-v for v in qa]
    if hi:
        for g in gaps:xs=[x for x in xs if abs(x-g)>.02]+[g-.004,g+.004]
    xs=np.array(sorted(xs));xs=xs[np.r_[True,(np.diff(xs)>.0008)|(np.abs(np.diff(yn(xs)))>.03)]];n=len(xs)
    zs0=t['sill'];vr=np.array([0,.045,.10,.16,.235,.265,.34,.44,.54,.62,.70,.775,.80,.835,.885,.92,.955,.975,1] if hi else [0,.12,.34,.56,.74,.88,1.]);V=len(vr)
    Zn=zs0+(belt(xs)[:,None]-zs0)*vr[None];arch=np.full(n,-9.)
    for a in t['ax']:d=np.abs(xs-a);m=d<=Ra+1e-6;arch[m]=az+np.sqrt(np.maximum(Ra**2-d[m]**2,0))
    Z=np.maximum(Zn,arch[:,None]);G=hoop(np.repeat(xs[:,None],V,1),Z)
    iv=lambda v:int(np.argmin(abs(vr-v)));ix=lambda x:int(np.argmin(abs(xs-x)));regs=[]
    clad=t.get('clad')
    jd=iv(.10);fz=.9*A0
    if hi:
        for g in gaps:i=ix(g-.004);regs.append((i,i+1,jd,V-1,.012,'dark','dark'))
        i0,i1=ix(gaps[2]+.004),ix(gaps[0]-.004)
        for g0,g1 in((gaps[2],gaps[1]),(gaps[1],gaps[0])):pass
    # المقدمة: شبك وأنوار، والمؤخرة: أنوار ولوحة
    xf=lambda y:A0*(1-min(1,(y/W))**p2)**(1/p1)
    def rng(y0,y1,s=1):
        a=sorted((s*xf(y0),s*xf(y1)));return ix(a[0]),ix(a[1])
    big=k in('suv','pickup');gy=.52*W if big else .50*W;ly=.60*W
    HV=(.70,.884) if big else (.62,.884) if t.get('old') else (.78,.92);t['HV']=HV
    if hi:
        g0,g1=iv(.54 if big else .62),iv(.92 if big else .84);a,c=rng(gy,0);regs.append((a,n-1,g0,g1,.045,'dark','chrome'))
        a2,c2=rng(.78*W if big else .70*W,0);regs.append((a2,n-1,iv(.16),iv(.34),.05,'dark','black'))
        a,c=rng(ly,0);l0=ix(A0*(.85 if not big else .90));t['hr']=(l0,a);regs.append((l0,a,iv(HV[0]),iv(HV[1]),.022,'head','black'))
        # خلف
        TV=(.54,.92) if k in('suv','van') else (.70,.92) if k!='pickup' else (.54,.92);t['TV']=TV;r0,r1=iv(TV[0]),iv(TV[1])
        tw=.44*W if k in('sedan','hatch') else .78*W;aa=ix(-xf(tw));bb=ix(-A0*(.875 if k in('sedan','hatch') else .925));bb=max(bb,aa+3);t['tr']=(aa,bb);regs.append((aa,bb,r0,r1,-.008,'tail','black'))
        a,c=ix(-xf(0)),ix(-xf(.30*W));regs.append((0,c,iv(.44) if k!='pickup' else iv(.24),iv(.62) if k!='pickup' else iv(.34),.02,'dark' if k=='x' else 'paint','paint'))
    def mt(i,j):
        x=(xs[i]+xs[i+1])/2;v=(vr[j]+vr[j+1])/2;y=W*yn(x)/W
        if not hi:
            if x>0 and yn(x)<gy and .5<v<.9:return 'dark'
            if x>A0*.85 and yn(x)>ly*.9 and .7<v<.9:return 'head'
            if x<-A0*.88 and yn(x)>.55*W and .6<v<.92:return 'tail'
        if v<(.10 if clad else .045):return 'black'
        if hi and .955<v<.975 and abs(x)>A0*.88 and x>0:return 'dark'
        return 'paint'
    # الرؤوس تبدأ من الخلف إلى الأمام على الجانب الأيسر: الناظم إلى الخارج
    grid(b,G,mt,True,regs,flip=True)
    top=G[:,-1]
    # غطاء المحرك والصندوق
    xa,xa1=t['a'];xc,xc1=t['c'];yb=t['yb']
    base=lambda x:np.minimum(yb,yn(x)*.915);yv=np.array([0,.2,.4,.52,.60,.68,.82,.90,.945,.958,1] if hi else [0,.5,.85,1]);J=len(yv)
    def deck(i0,i1,cr,back=False):
        Q=np.zeros((i1-i0,J,3))
        for a,i in enumerate(range(i0,i1)):
            e=top[i];zc=cr*ss(0,.55,abs(abs(e[0])-A0)/A0*2.2);Q[a,:,0]=e[0]+.0*yv;Q[a,:,1]=e[1]*yv;bul=.021*np.exp(-((yv-.60)/.085)**2)*ss(0,.5,(A0-abs(e[0]))) if not back else 0
            Q[a,:,2]=e[2]+(zc+.018*min(1,(A0-abs(xs[i]))/.10))*(1-yv**2.6)+bul
        rg=[(1,len(Q)-1,8,9,.010,'dark','dark')] if hi else []
        grid(b,Q,lambda i,j:'paint',True,rg);return Q
    ia=ix(xa);H_=deck(ia,n,t['crown'])
    ic=ix(xc)
    if not t.get('bed') and k in('sedan',):deck(0,ic+1,t['crown']*.7,True)
    elif not t.get('bed'):
        Q=np.stack([top[:ic+1]*np.array([1,q,1])+np.array([0,0,.012*(1-q*q)]) for q in(0,.33,.66,1)],1);grid(b,Q,lambda i,j:'paint',True)
    # الكتف بين الهيكل والمقصورة
    I=np.arange(ic,ia+1);bs=np.stack([top[I][:,0],base(xs[I]),top[I][:,2]+.012],1);Q=np.stack([bs,(bs*.35+top[I]*.65)+np.array([0,0,.004]),top[I]],1);grid(b,Q,lambda i,j:'paint' ,True)
    # المقصورة
    H=t['H'];roof=spl([(xc1-.02,H-(.05 if k!='sedan' else .07)),(xc1*.6+xa1*.4,H-.004),(xa1*.7+xc1*.3,H),(xa1,H-.055)]);yr=t['yr'];bz=lambda x:belt(x)+.012
    def cab(s_,tt):  # s: موضع عند القاعدة، يميل نحو السقف
        u=(s_-xc)/(xa-xc);xt=xc1+(xa1-xc1)*u;x=s_*(1-tt)+xt*tt;z=bz(s_)*(1-tt)+(roof(xt)-t['roofd'])*tt;yt=yr*(1-.10*ss(.55,1,abs(2*u-1))*(1 if k in('sedan','hatch') else .35));y=base(s_)*(1-tt)+yt*tt+.030*np.sin(np.pi*np.clip(tt,0,1)*.92);return np.stack([x,y,z],-1)
    inv=lambda x,tt:brent(lambda s:float(cab(np.array(s),tt)[0])-x,xc-1,xa+1)
    def brent(f,a,c):
        from scipy.optimize import brentq;return brentq(f,a,c)
    sb=[xc,xa];wn=[];W_=[inv_ for inv_ in []]
    for w1,w0 in t['win']+([t['quarter']] if t.get('quarter') else []):
        a=brent(lambda s:float(cab(np.array(s),.45)[0])-w0,xc-.8,xa+.8);c=brent(lambda s:float(cab(np.array(s),.45)[0])-w1,xc-.8,xa+.8);a=max(a,xc+.07);c=min(c,xa-.075);wn.append((a,c));sb+=[a,c,a-.016,c+.016]
    if hi:sb+=list(np.linspace(xc,xa,18))
    sb=np.array(sorted(sb));sb=sb[np.r_[True,np.diff(sb)>.004]];tv=np.array([0,.03,.055,.2,.4,.6,.78,.885,.915,.96,1] if hi else [0,.055,.5,.9,1]);S=cab(np.repeat(sb[:,None],len(tv),1),np.repeat(tv[None],len(sb),0))
    js=lambda v:int(np.argmin(abs(sb-v)));w0j,w1j=(2,7) if hi else (1,3);rg=[(js(a),js(c),w0j,w1j,.014 if hi else 0,'glass','black') for a,c in wn]
    fa,fc=min(a for a,c in wn)-.016,max(c for a,c in wn)+.016
    def cm(i,j):
        m=(sb[i]+sb[i+1])/2;q=(tv[j]+tv[j+1])/2
        if fa-.002<m<fc+.002 and tv[w0j]-.03<q<tv[w1j]+.035:return ('chrome' if (q<.056 and k in('sedan','suv')) else 'black')
        return 'paint'
    grid(b,S,cm,True,rg,flip=True)
    # الزجاج الأمامي والخلفي والسقف
    def shield(s0,sg,bow0,bow1,dz):
        yq=np.array([-1,-.955,-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,.955,1] if hi else [-1,-.5,0,.5,1]);tq=np.array([-.14 if sg>0 else -.045,.05,.25,.5,.75,.93,1] if hi else [-.1,.5,1]);Q=np.zeros((len(yq),len(tq),3))
        for j,tt in enumerate(tq):
            e=cab(np.array(s0),tt);Q[:,j,0]=e[0]+sg*(bow0*(1-max(tt,0))+bow1*max(tt,0))*(1-yq**2);Q[:,j,1]=e[1]*yq;Q[:,j,2]=e[2]+(dz*(1-max(tt,0))+(t['roofd']+.008)*max(tt,0))*(1-np.abs(yq)**2.6)
        r=[(1,len(yq)-2,1,len(tq)-2,.006,'glass','black')] if hi else [];grid(b,Q,lambda i,j:'black' if hi and j<len(tq)-1 else ('glass' if not hi else 'black'),False,r,flip=sg<0);return Q
    F_=shield(xa,1,.085,.05,.03);R_=shield(xc,-1,.05 if k=='sedan' else .03,.04 if k=='sedan' else .02,.02)
    u=np.linspace(0,1,13 if hi else 4);yq=np.array([-1,-.97,-.85,-.6,-.3,0,.3,.6,.85,.97,1] if hi else [-1,-.6,0,.6,1]);Q=np.zeros((len(u),len(yq),3))
    for i,q in enumerate(u):
        e=cab(np.array(xc+(xa-xc)*q),1.);Q[i,:,0]=e[0]+(.05*q**3-(.04 if k=='sedan' else .02)*(1-q)**3)*(1-yq**2);Q[i,:,1]=e[1]*yq;Q[i,:,2]=e[2]+(t['roofd']+.008)*(1-np.abs(yq)**2.6)
    grid(b,Q,lambda i,j:'paint',False)
    # صندوق النقل
    if t.get('bed'):
        x0,x1=-A0+.30,xc-.03;yi=W-.11;z0,z1=.66,float(belt(-1.5))
        i1=ix(xc);
        for P in([(x0,yi,z0),(x1,yi,z0),(x1,yi,z1),(x0,yi,z1)],):b.both(P,'black')
        b.f([(x0,-yi,z0),(x1,-yi,z0),(x1,yi,z0),(x0,yi,z0)],'black');b.f([(x1,-yi,z0),(x1,-yi,z1+.0),(x1,yi,z1),(x1,yi,z0)][::1],'black');b.f([(x0,-yi,z0),(x0,yi,z0),(x0,yi,z1),(x0,-yi,z1)],'black')
        for i in range(0,i1):
            e,f=top[i],top[i+1];y0,y1=min(yi,e[1]),min(yi,f[1]);g=lambda p,y:(max(p[0],x0) if y>=yi-1e-6 and p[0]<x0 else p[0],y,p[2]+.012);b.both([(e[0],e[1],e[2]),(e[0],y0,e[2]+.01),(f[0],y1,f[2]+.01),(f[0],f[1],f[2])],'black' if hi else 'paint')
        b.f([(-A0+.05,-yi*.62,z1+.01),(x0,-yi,z1+.01),(x0,yi,z1+.01),(-A0+.05,yi*.62,z1+.01)],'black')
        if hi:
            for i in range(9):y=-yi+.12+i*(2*yi-.24)/8;b.box(x0,x1,y-.02,y+.02,z0,z0+.012,'black')
            for s in(-1,1):pass
            b.box(x1-.03,x1+.02,-yi,yi,z1,z1+.05,'black')
    # أسفل الهيكل وتجاويف العجلات
    zf=t['sill']+.03;b.f([(-A0*.92,-W*.4,zf),(-A0*.82,-W*.84,zf),(A0*.82,-W*.84,zf),(A0*.95,-W*.4,zf),(A0*.95,W*.4,zf),(A0*.82,W*.84,zf),(-A0*.82,W*.84,zf),(-A0*.92,W*.4,zf)][::-1],'dark')
    for a in t['ax']:
        th=np.linspace(0,math.pi,13 if hi else 6);yi=W-.34
        for u0,u1 in zip(th,th[1:]):
            p=lambda u,y:(a+Ra*math.cos(u),y,az+Ra*math.sin(u));yo=lambda u:float(hoop(np.array(p(u,0)[0]),np.array(max(p(u,0)[2],zs0)))[1])-.004
            b.both([p(u0,yo(u0)),p(u1,yo(u1)),p(u1,yi),p(u0,yi)][::-1],'dark');b.both([p(u0,yi),p(u1,yi),(a,yi,az)][::-1],'dark')
    if hi:inside(b,t,k,W,S,sb,tv,cm,rg,cab,belt,xa,xc,Q)
    if hi:detail(b,t,k,A0,W,xs,vr,G,top,hoop,belt,cab,xa,xc,big,ly,gy,xf,ix,iv,yn)
    wheels(b,t,k,hi);return b
def inside(b,t,k,W,S,sb,tv,cm,rg,cab,belt,xa,xc,RQ):
    """مقصورة حقيقية: بطانة ومقاعد وطبلون ومقود وسائق"""
    ins=lambda p:np.array([p[0],p[1]*.965,p[2]-.012])
    for i in range(len(sb)-1):
        for j in range(len(tv)-1):
            if any(r[0]<=i<r[1] and r[2]<=j<r[3] for r in rg):continue
            q=[ins(S[i,j]),ins(S[i+1,j]),ins(S[i+1,j+1]),ins(S[i,j+1])];b.both(q,'int','#6a655d')
    n,m=RQ.shape[:2]
    for i in range(0,n-1,2):
        for j in range(0,m-1,2):
            i1,j1=min(i+2,n-1),min(j+2,m-1);q=[RQ[i,j],RQ[i1,j],RQ[i1,j1],RQ[i,j1]];b.f([np.array([p[0],p[1]*.97,p[2]-.03]) for p in q][::-1],'int','#8a857b')
    zb=float(belt((xa+xc)/2));y=min(t['yb'],W-.12);zf=t['sill']+.16;x0,x1=max(xc+.02,-t['L']/2+.50),xa+.0;y=y-.03 if k in('suv','van','hatch') else y
    b.both([(x0,y,zf),(x1,y,zf),(x1,y,zb+.005),(x0,y,zb+.005)],'int','#2c2926');b.f([(x0,-y,zf),(x1,-y,zf),(x1,y,zf),(x0,y,zf)],'int','#1c1a18')
    b.f([(x0,-y,zf),(x0,y,zf),(x0,y,zb),(x0,-y,zb)],'int','#24211e');b.f([(x1,-y,zf),(x1,-y,zb),(x1,y,zb),(x1,y,zf)],'int','#24211e')
    sc='#7a6a55' if k in('sedan','suv') else '#3c3b3a';g=t['doors'][1];xs=g+.10 if k!='van' else g+.18;zs_=zb-.42;ys=.37 if W>.88 else .34
    def seat(x,yy,w=.23):
        for s in(1,-1):
            blob(b,(x+.25,yy*s,zs_+.02),(.27,w,.085),'int',10,5,False);blob(b,(x-.03,yy*s,zs_+.30),(.075,w,.33),'int',10,7,False);blob(b,(x-.06,yy*s,zs_+.70),(.045,.12,.075),'int',8,5,False)
    n0=len(b.F);seat(xs,ys)
    rows=[t['doors'][2]+.12] if k!='van' else [-.55,-1.45]
    if k=='pickup':rows=[t['doors'][2]+.10]
    for x in rows:
        blob(b,(x+.22,0,zs_+.03),(.24,y*.93,.085),'int',12,5,False);blob(b,(x-.06,0,zs_+.30),(.075,y*.93,.31),'int',12,7,False)
        for s in(.42,-.42):blob(b,(x-.09,s,zs_+.66),(.04,.11,.06),'int',8,5,False)
    for i in range(n0,len(b.F)):b.F[i]=(b.F[i][0],b.F[i][1],sc,b.F[i][3])
    xd=xa-(.30 if k!='van' else .42);n0=len(b.F);blob(b,(xd+.12,0,zb-.055),(.30,y*.97,.085),'int',14,6,False);blob(b,(xd-.10,ys,zb+.005),(.09,.17,.055),'int',10,5,False)
    blob(b,(xd-.12,0,zb-.22),(.12,.12,.20),'int',8,5,False)
    for i in range(n0,len(b.F)):b.F[i]=(b.F[i][0],b.F[i][1],'#24221f',b.F[i][3])
    cx,cz=xs+.50,zb-.06;th=.40;ring=[(cx-.185*math.cos(u)*math.sin(th),ys+.185*math.sin(u),cz+.185*math.cos(u)*math.cos(th)) for u in np.linspace(0,2*math.pi,19)];tube(b,ring,.013,'int',5)
    tube(b,[(cx,ys-.17,cz),(cx,ys+.17,cz)],.014,'int',5);tube(b,[(cx+.02,ys,cz),(cx+.25,ys,cz-.12)],.03,'int',6)
    # السائق: ثوب وشماغ، يظهر في السيارات المتحركة فقط
    hx,hz_=xs+.075,min(zs_+.76,t['H']-.27);W_='#efece4';R_='#a8353a';K_='#8a5a3c'
    def part(fn,c):
        n=len(b.F);fn()
        for i in range(n,len(b.F)):b.F[i]=(b.F[i][0],CL.index('drv'),c,b.F[i][3])
    part(lambda:blob(b,(xs+.09,ys,zs_+.33),(.125,.205,.30),'drv',12,8,False,2.3),W_)
    for s in(1,-1):
        part(lambda:tube(b,[(xs+.09,ys+s*.20,zs_+.53),(xs+.20,ys+s*.25,zs_+.33),(cx-.05,ys+s*.17,cz+.05)],.052,'drv',7),W_);part(lambda:blob(b,(cx-.02,ys+s*.17,cz+.06),(.045,.035,.04),'drv',7,5,False),K_)
        part(lambda:tube(b,[(xs+.12,ys+s*.10,zs_+.12),(xs+.52,ys+s*.13,zs_+.14)],.075,'drv',7),W_)
    part(lambda:blob(b,(hx+.035,ys,hz_),(.085,.072,.11),'drv',10,8,False,2.1),K_)
    part(lambda:blob(b,(hx-.022,ys,hz_+.040),(.092,.098,.105),'drv',12,8,False,2.2),R_)
    part(lambda:blob(b,(hx-.055,ys,hz_-.13),(.085,.155,.12),'drv',12,7,False,2.2),R_)
    part(lambda:tube(b,[(hx-.02+.094*math.cos(u),ys+.100*math.sin(u),hz_+.075) for u in np.linspace(0,2*math.pi,15)],.012,'drv',5),'#111111')
def tube(b,P,r,m,n=6,mir=False):
    P=np.array(P,float);T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;K=[]
    for p,d in zip(P,T_):
        u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);K.append([p+r*(u*math.cos(a)+v*math.sin(a)) for a in np.arange(n)*2*math.pi/n])
    e=b.both if mir else b.f
    for A,B_ in zip(K,K[1:]):
        for i in range(n):j=(i+1)%n;e([A[i],A[j],B_[j],B_[i]],m)
    e(K[0][::-1],m);e(K[-1],m)
def blob(b,c,s,m,nu=10,nv=7,mir=True,sq=2.6):
    """جسم مستدير الأركان (مرايا)"""
    f=lambda a:math.copysign(abs(a)**(2/sq),a);G=[[(c[0]+s[0]*f(math.cos(v))*f(math.cos(u)),c[1]+s[1]*f(math.cos(v))*f(math.sin(u)),c[2]+s[2]*f(math.sin(v))) for v in np.linspace(-math.pi/2,math.pi/2,nv)] for u in np.linspace(0,2*math.pi,nu+1)]
    for i in range(nu):
        for j in range(nv-1):(b.both if mir else b.f)([G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]],m)
def detail(b,t,k,A0,W,xs,vr,G,top,hoop,belt,cab,xa,xc,big,ly,gy,xf,ix,iv,yn):
    zs=t['sill'];hz=lambda x,v:zs+(float(belt(x))-zs)*v;H=lambda x,z:hoop(np.array(float(x)),np.array(float(z)))
    def strip(z0,z1,y0,y1,off,m,s=1,n=9,y00=None):
        """شريط بارز على المقدمة أو المؤخرة بين عرضين"""
        ys=np.linspace(y0,y1,n);o=np.array([off*s,0,0])
        for a,c in zip(ys,ys[1:]):
            xa_,xc_=s*xf(abs(a)),s*xf(abs(c));p=lambda y,x,z:H(x,z)*np.array([1,0,1])+np.array([0,y,0])
            q=[p(a,xa_,z0)+o,p(c,xc_,z0)+o,p(c,xc_,z1)+o,p(a,xa_,z1)+o];r=[v-o*1.0-np.array([.03*s,0,0]) for v in q]
            if s<0:q=q[::-1];r=r[::-1]
            b.f(q,m);b.f([q[0],r[0],r[1],q[1]],m);b.f([q[3],q[2],r[2],r[3]],m)
            if a==ys[0]:b.f([q[0],q[3],r[3],r[0]],m)
            if c==ys[-1]:b.f([q[1],r[1],r[2],q[2]],m)
    zc=lambda v:hz(A0,v)
    g0,g1=(.54,.92) if big else (.62,.84)
    nb=3 if k=='pickup' else 5 if big else 4
    for i in range(nb):
        z=zc(g0)+(zc(g1)-zc(g0))*(i+.5)/nb;h=.017 if big else .008;strip(z-h,z+h,-gy*.97,gy*.97,-.012,'chrome' if big or i%2==0 else 'black')
    if big:strip(zc(g1)-.004,zc(g1)+.03,-gy*1.02,gy*1.02,.012,'chrome');strip(zc(g0)-.03,zc(g0)+.004,-gy*1.02,gy*1.02,.012,'chrome')
    else:strip(zc(g1)-.004,zc(g1)+.012,-gy*1.01,gy*1.01,.008,'chrome')
    for i in range(4):
        z=zc(.16)+(zc(.34)-zc(.16))*(i+.5)/4;strip(z-.006,z+.006,-.68*W,.68*W,-.02,'black')
    pz=zc(.44);strip(pz-.055,pz+.055,-.27,.27,.012,'black',1,3);strip(pz-.048,pz+.048,-.255,.255,.016,'plate',1,3)
    rz=hz(-A0,.53 if k!='pickup' else .29);strip(rz-.056,rz+.056,-.27,.27,-.004,'black',-1,3);strip(rz-.049,rz+.049,-.255,.255,.001,'plate',-1,3)
    # داخل المصابيح: عدستان وشريط نهاري
    v0,v1=t['HV'];i0,i1=t['hr'];g_=lambda q:(lambda f:G[int(f)]*(1-f%1)+G[min(int(f)+1,len(xs)-1)]*(f%1))(i0+(i1-i0)*q)
    def on(q,v):
        g=g_(q);return np.array([np.interp(v,vr,g[:,c]) for c in range(3)])
    def nr(q,v,s=1):
        a_=on(min(q+.02,1),v)-on(max(q-.02,0),v);b_=on(q,v+.02)-on(q,v-.02);n=np.cross(a_,b_);return n/np.linalg.norm(n)
    for f in(.40,.72):
        vm=(v0+v1)/2+.02;c=on(f,vm);n=nr(f,vm);r=.038 if big else .030 if t.get('old') else .022;c=c-n*.018;u=np.cross(n,(0,0,1));u/=np.linalg.norm(u);w=np.cross(u,n)
        ring=lambda rr,d:[c+n*d+rr*(u*math.cos(a)+w*math.sin(a)) for a in np.arange(14)*2*math.pi/14]
        A,B_,C_,D_=ring(r,-.002),ring(r*.92,.012),ring(r*.72,.006),ring(r*.40,.016)
        for q0,q1,m in((A,B_,'chrome'),(B_,C_,'chrome'),(C_,D_,'drl')):
            for i in range(14):j=(i+1)%14;b.both([q0[i],q0[j],q1[j],q1[i]],m)
        b.both(D_,'drl')
    tube(b,[on(q,v0+.028)-nr(q,v0+.028)*.010 for q in np.linspace(.06,.95,9)],.0075,'drl',5,True)
    if big:tube(b,[on(q,v0+.03+(v1-v0-.06)*q2)-nr(q,(v0+v1)/2)*.010 for q,q2 in((.10,0),(.10,.5),(.10,1))],.0075,'drl',5,True)
    if k in('sedan','suv'):tube(b,[on(q,v1)+nr(q,v1-.02)*.001 for q in np.linspace(0,1,9)],.006,'chrome',5,True)
    # ضباب ومخارج عادم
    for yy in(.80*W,):x=xf(yy);p=H(x,zc(.24));blob(b,(p[0]-.02,p[1]*.97,p[2]),(.035,.06,.035),'head',10,5)
    if not big and k!='van':b.box(-A0+.135,-A0+.30,.50,.61,zs+.03,zs+.075,'chrome',True)
    # المصابيح الخلفية: شريط مضيء وإشارة
    a0,a1=t['TV'];tw=.44*W if k in('sedan','hatch') else .78*W;i0,i1=t['tr']
    for vv,m,r_ in((a0+(a1-a0)*.70,'drl2',.011),(a0+(a1-a0)*.86,'drl2',.007),(a0+(a1-a0)*.28,'amber' if k!='sedan' else 'chrome',.010)):
        tube(b,[on(q,vv)+nr(q,vv)*.013 for q in np.linspace(.06,.94,9)],r_,'led' if m=='drl2' else m,6,True)
    # فاصل باب الخلف
    vg=.36 if k in('sedan','hatch') else .40
    if k!='pickup':strip(hz(-A0,vg),hz(-A0,vg)+.006,-.62*W,.62*W,.0015,'dark',-1,9)
    if k in('suv','van','pickup'):strip(hz(-A0,.16),hz(-A0,.27),-.86*W,.86*W,.012,'black',-1,11)
    if t.get('clad'): # رفرف بلاستيك حول القوس
        for a in t['ax']:
            Ra=t['R']+.065;th=np.linspace(.02,math.pi-.02,25);pp=lambda u,q,o:(lambda e:e+np.array([0,o,0]))(H(a+(Ra+q)*math.cos(u),max(t['R']+(Ra+q)*math.sin(u),zs)))
            for u0,u1 in zip(th,th[1:]):
                R_=[(-.004,-.02),(-.004,.016),(.045,.019),(.058,.0)]
                for (q0,o0),(q1,o1) in zip(R_,R_[1:]):b.both([pp(u0,q0,o0),pp(u1,q0,o0),pp(u1,q1,o1),pp(u0,q1,o1)],'black')
    if k in('sedan','suv'):strip(hz(-A0,.70 if k=='sedan' else .66),hz(-A0,.70 if k=='sedan' else .66)+.022,-tw*.96,tw*.96,.010,'chrome',-1,9)
    # مقابض وفواصل ومرايا
    for i,x in enumerate(((t['doors'][1]+.17),(t['doors'][2]+.19)) if k!='van' else (t['doors'][1]+.16,)):
        z=hz(x,.845);p=H(x,z);blob(b,(x,p[1]+.016,z),(.095,.013,.013),'chrome' if k in('sedan','suv') else 'paint',10,5);blob(b,(x,p[1]+.001,z-.002),(.07,.006,.026),'dark',10,5)
    mx=xa-.24 if k!='van' else xa-.20;mz=float(belt(mx))+.095;my=float(hoop(np.array(mx),np.array(float(belt(mx))))[1]);sz=(.055,.105,.070) if not big else (.06,.115,.095)
    blob(b,(mx,my+.105,mz+(.02 if big else 0)),sz,'paint',14,8);b.box(mx-.03,mx+.02,my-.10,my+.05,mz-.085,mz-.055,'black',True);ma=(mx-sz[0]*1.0-.001);h=sz[2]*.80;w_=sz[1]*.84;zz=mz+(.02 if big else 0)
    b.both([(ma,my+.105-w_,zz-h),(ma,my+.105-w_,zz+h),(ma,my+.105+w_,zz+h),(ma,my+.105+w_,zz-h)],'chrome','#dfe4e8')
    # خط الباب والعتبة
    cl=.60;xsd=np.linspace(-A0*.72 if k!='pickup' else -A0*.8,A0*.72,30)
    zz=lambda x:hz(x,.30);seg=[]
    if k in('suv','van'):
        ok=[x for x in np.linspace(t['ax'][1]+t['R']+.12,t['ax'][0]-t['R']-.12,14)];tube(b,[H(x,zz(x))+np.array([0,.006,0]) for x in ok],.016,'chrome' if k=='suv' else 'black',5,True)
    if big:
        x0,x1=t['ax'][1]+t['R']+.12,t['ax'][0]-t['R']-.12;b.box(x0,x1,W-.06,W+.085,zs-.075,zs-.035,'black',True);b.box(x0,x1,W-.055,W+.08,zs-.036,zs-.030,'chrome',True)
    if t.get('rails'):
        P=[cab(np.array(xc+(xa-xc)*q),1.)+np.array([0,-.045,.055-.05*(abs(2*q-1)**6)]) for q in np.linspace(.08,.90,14)];tube(b,P,.013,'chrome',6,True)
    # مساحات وهوائي
    for y0,y1 in((-.50,.06),(.10,.62)):
        P=[]
        for q in np.linspace(0,1,5):e=cab(np.array(xa),.045+.05*q);yy=(y0+(y1-y0)*q);P.append((e[0]+.085*(1-(yy/e[1])**2)+.010,yy,e[2]+.03*(1-abs(yy/e[1])**2.6)+.012))
        tube(b,P,.007,'black',4)
    xt=t['c'][1]+.18;zt=t['H']-.002
    for i,(dx,h) in enumerate(((0,.055),)):
        for s in(1,-1):
            P=[(xt+.10,0,zt),(xt-.06,s*.018,zt-.004),(xt-.045,0,zt+h)];b.f(P[::-1] if s<0 else P,'paint')
        b.f([(xt-.06,-.018,zt-.004),(xt-.06,.018,zt-.004),(xt-.045,0,zt+h)],'paint')
    if k in('suv','hatch','van'): # جناح علوي
        e=cab(np.array(xc),1.);b.box(e[0]-.10,e[0]+.06,-e[1]*.90,e[1]*.90,e[2]+.012,e[2]+.034,'paint')
        b.box(e[0]-.103,e[0]-.099,-.16,.16,e[2]+.016,e[2]+.030,'led')
def wheels(b,t,k,hi):
    R=t['R'];rr=R*(.66 if t.get('old') else .765 if k in('sedan','hatch') else .72);wd=.115 if k in('sedan','hatch','van') else .135;n=40 if hi else 12;yo=t['W']-.012
    if k in('suv','pickup'):yo+=.006
    for w,a in enumerate(t['ax']):
        b.w=w+1
        def ring(P,m,sg=1,n_=n):
            for (r0,y0),(r1,y1) in zip(P,P[1:]):
                for i in range(n_):
                    u,v=2*math.pi*i/n_,2*math.pi*(i+1)/n_;p=lambda r,y,q:(a+r*math.cos(q),yo-y,R+r*math.sin(q));b.both([p(r0,y0,u),p(r0,y0,v),p(r1,y1,v),p(r1,y1,u)][::sg],m)
        wt=2*wd
        ring([(rr*.995,.018),(rr+.010,.004),(R*.90,.0),(R*.975,.010),(R*.996,.032),(R,wt*.5),(R*.996,wt-.03),(R*.96,wt-.008),(rr,wt)],'rubber')
        if hi:
            for q in(.30,.50,.70):ring([(R*1.0005,wt*q-.004),(R*1.0008,wt*q),(R*1.0005,wt*q+.004)],'dark')
        ring([(rr*.90,.030),(rr*.95,.012),(rr*.995,.016)],'rim');ring([(rr*.90,.03),(rr*.88,wt*.8)],'rim',-1);ring([(0.001,.115),(rr*.88,.115)],'dark')
        ring([(.03,.088),(rr*.20,.086),(rr*.21,.080),(rr*.70,.080),(rr*.715,.095)],'chrome',1)if hi else None
        if hi:
            for u,v in zip(np.linspace(.55,1.45,8),np.linspace(.55,1.45,8)[1:]):
                q=lambda r,y,c:(a+r*math.cos(c),yo-y,R+r*math.sin(c));b.both([q(rr*.50,.062,u),q(rr*.50,.062,v),q(rr*.80,.062,v),q(rr*.80,.062,u)],'black','#4a4d52');b.both([q(rr*.80,.062,u),q(rr*.80,.062,v),q(rr*.80,.10,v),q(rr*.80,.10,u)],'black','#34373b')
        N=dict(sedan=10,suv=12,pickup=12,van=8,hatch=10)[k];st=3 if hi else 1
        pair=k!='van'
        for i in range(N):
            q0=2*math.pi*(i//2)/(N/2)+(.17 if i%2 else -.17)*1. if pair else 2*math.pi*i/N;sw=.0 if pair else .0;w0,w1=((.024,.017) if k in('sedan','hatch') else (.027,.021)) if pair else (.034,.03)
            for s_ in range(st):
                f0,f1=s_/st,(s_+1)/st;ra,rb=.040+(rr*.91-.040)*f0,.040+(rr*.91-.040)*f1;d=lambda f:.036-.010*math.sin(f*2.2)+.0*f;qa,qb=q0*(1)+(0 if not pair else (-.10 if i%2 else .10)*(1-f0)),q0+(0 if not pair else (-.10 if i%2 else .10)*(1-f1));wa,wb=w0+(w1-w0)*f0,w0+(w1-w0)*f1
                p=lambda r,q,o,y:(a+r*math.cos(q)-o*math.sin(q),yo-y,R+r*math.sin(q)+o*math.cos(q));e=.007
                b.both([p(ra,qa,-wa+e,d(f0)),p(rb,qb,-wb+e,d(f1)),p(rb,qb,wb-e,d(f1)),p(ra,qa,wa-e,d(f0))][::-1],'rim')
                if hi:
                    for s in(1,-1):
                        A_=[p(ra,qa,s*(wa-e),d(f0)),p(rb,qb,s*(wb-e),d(f1)),p(rb,qb,s*wb,d(f1)+e),p(ra,qa,s*wa,d(f0)+e)];C_=[p(ra,qa,s*wa,d(f0)+e),p(rb,qb,s*wb,d(f1)+e),p(rb,qb,s*wb*.9,d(f1)+.045),p(ra,qa,s*wa*.9,d(f0)+.045)]
                        for q_ in(A_,C_):b.both(q_[::-1] if s>0 else q_,'rim')
        ring([(.001,.024),(.030,.025),(.050,.031),(.056,.05)],'rim' if k!='van' else 'black',1,16 if hi else 6)
        if hi:
            for i in range(5):
                q=2*math.pi*i/5+.3;c=(a+.040*math.cos(q),yo-.030,R+.040*math.sin(q));b.both([(c[0]+.008*math.cos(v),c[1]+.004,c[2]+.008*math.sin(v)) for v in np.arange(6)*math.pi/3][::-1],'dark')
    b.w=0
