from core import *
import random
LS=['#cdb48a','#c6aa7c','#d6bf97','#bfa277','#cbb083','#d2b88c','#b99b70','#dcc7a2'];MO='#8f7753'
UP=[]  # كشافات أرضية (x,y,قوة)
def glow(p,n,ups):
    e=0
    for x,y,k in ups:
        dx,dy=p[0]-x,p[1]-y;d=math.hypot(dx,dy)
        if d>3.6:continue
        if n[0]*(x-p[0])+n[1]*(y-p[1])<-.05:continue
        z=max(0,p[2]);e+=k*math.exp(-(max(0,d-.45)/(.55+.28*z))**2)*math.exp(-z/2.3)
    return (e*2.5,e*1.85,e*1.08)
class Wall:
    """مداميك من حجارة بارزة على سطح f(u,z,o)->نقطة"""
    def __init__(s,m,f,nf,r,ups):s.m,s.f,s.nf,s.r,s.ups=m,f,nf,r,ups
    def block(s,u0,u1,z0,z1,tint=None,out=None):
        r=s.r;g=.014;o=out if out is not None else r.uniform(.012,.060);c=tint or r.choice(LS);k=r.uniform(.84,1.08);c=tuple(min(1,q*k) for q in lin(c));b=min(.035,(u1-u0)*.2,(z1-z0)*.2);jw=min(.045,(u1-u0)*.10,(z1-z0)*.13);j=lambda:r.uniform(-jw,jw)
        A=[(u0+g,z0+g),(u1-g,z0+g),(u1-g,z1-g),(u0+g,z1-g)];B=[(u0+g+b+j(),z0+g+b+j()),(u1-g-b+j(),z0+g+b+j()),(u1-g-b+j(),z1-g-b+j()),(u0+g+b+j(),z1-g-b+j())]
        PA=[s.f(u,z,0) for u,z in A];PB=[s.f(u,z,o+r.uniform(-.012,.012)) for u,z in B];n=s.nf((u0+u1)/2);G=[glow(p,n,s.ups) for p in PA];H=[glow(p,n,s.ups) for p in PB]
        cu,cz=(u0+u1)/2+j(),(z0+z1)/2+j();cp=s.f(cu,cz,o+r.uniform(.008,.032));cg=glow(cp,n,s.ups)
        for i in range(4):q=(i+1)%4;s.m.poly([PB[i],PB[q],cp],'conc',tuple(v*r.uniform(.94,1.05) for v in c),[H[i],H[q],cg])
        for i in range(4):q=(i+1)%4;s.m.poly([PA[i],PA[q],PB[q],PB[i]],'conc',tuple(v*.80 for v in c),[tuple(v*.55 for v in G[i]),tuple(v*.55 for v in G[q]),H[q],H[i]])
    def fill(s,u0,u1,z0,z1,inn,wrap=False,h=(.20,.40),w=(.24,.66)):
        r=s.r;z=z0;row=0
        while z<z1-.05:
            H=min(r.uniform(*h),z1-z)
            if z1-z-H<.16:H=z1-z
            u=u0-(r.uniform(0,.3) if not wrap else 0)
            while u<u1-1e-3:
                W=r.uniform(*w);a,b_=max(u,u0),min(u+W,u1)
                if u1-b_<.16:b_=u1
                u=b_ if b_==u1 else u+W
                if b_-a<.05:continue
                # الحجر المقطوع بفتحة يُقصّ أو يُحذف
                k=[inn(a+(b_-a)*t,z+H*v) for t in(.02,.5,.98) for v in(.05,.95)]
                if all(k):s.block(a,b_,z,z+H)
                elif any(k):
                    lo,hi=a,b_
                    for t in range(20):
                        if not(inn(lo,z+.02) and inn(lo,z+H-.02)):lo+=(b_-a)/20
                        if not(inn(hi,z+.02) and inn(hi,z+H-.02)):hi-=(b_-a)/20
                    if hi-lo>.07 and all(inn(lo+(hi-lo)*t/4,z+H*v) for t in range(5) for v in(.05,.95)):s.block(lo,hi,z,z+H)
            z+=H;row+=1
def ogive(w,zs,za,n=12):
    """عقد مدبب: نقاط من اليمين إلى اليسار"""
    h=za-zs;a=w/2;R=(a*a+h*h)/(2*a);P=[]
    t1=math.asin(min(1,h/R)) if R>=a else math.pi/2
    for i in range(n+1):t=t1*i/n;P.append((a-R+R*math.cos(t),zs+R*math.sin(t)))
    P[-1]=(0,za);return P+[(-x,z) for x,z in P[-2::-1]]
def half(P,z,zs):
    if z<=zs:return P[0][0]
    for (x0,z0),(x1,z1) in zip(P,P[1:]):
        if z0<=z<=z1:return x0+(x1-x0)*(z-z0)/(z1-z0) if z1>z0 else x0
    return 0
def gate():
    m=M();r=random.Random(11);RT,HT,HW=3.5,10.3,10.0;WL=7.35;C=WL/2+RT-.35;Y0,TH=-1.6,5.2   # واجهة الجدار y=Y0
    ups=[]
    for s_ in(-1,1):
        for t in(-2.45,-1.57,-.72,.72,1.57,2.45):ups.append((s_*C+(RT+.42)*math.cos(t),(RT+.42)*math.sin(t),1.0))
        for y in(Y0-.42,Y0+TH+.42):ups.append((s_*2.75,y,1.05))
        ups.append((s_*1.55,Y0+1.2,.8));ups.append((s_*1.55,Y0+TH-1.2,.8))
    # البرجان
    for s_ in(-1,1):
        cx=s_*C;taper=lambda z:RT-.030*z;L=2*math.pi*RT
        f=lambda u,z,o:(cx+(taper(z)+o)*math.cos(u/RT),(taper(z)+o)*math.sin(u/RT),z);nf=lambda u:(math.cos(u/RT),math.sin(u/RT))
        W=Wall(m,f,nf,r,ups);wins=[]
        for q in range(6):a=-math.pi/2+q*math.pi/3+(.35 if s_>0 else -.35);wins.append((a%(2*math.pi)*RT,.42 if q%2==0 else .16,q%2==0))
        def inn(u,z):
            for c,w,big in wins:
                d=min(abs(u-c),L-abs(u-c))
                if big:
                    if d<w+.02 and 8.05<z<9.25:return False
                elif d<w+.02 and 8.15<z<8.75:return False
            return not any(abs(z-b)<.035 for b in(4.95,6.4,7.9))
        for a,b in((0,4.91),(4.99,6.36),(6.44,7.86),(7.94,HT)):W.fill(0,L,a,b,inn,True)
        m.lathe(cx,0,[(taper(0)-.005,0),(taper(HT)-.005,HT)],40,'conc',MO,g=(.0,.0,.0))
        for b in(4.95,6.4,7.9):m.lathe(cx,0,[(taper(b)-.02,b-.05),(taper(b)+.085,b-.045),(taper(b)+.09,b+.04),(taper(b)-.02,b+.05)],48,'conc','#8d7450')
        m.lathe(cx,0,[(taper(HT)+.03,HT),(taper(HT)-.45,HT+.02),(taper(HT)-.45,HT-.7),(0,HT-.7)],40,'conc','#b79c70')
        for c,w,big in wins:
            a=c/RT;T=Matrix.Translation((cx,0,0))@Matrix.Rotation(a-math.pi/2,4,'Z')  # محلي: y للخارج
            q=M();R0=taper(8.5)
            if big:
                P=ogive(.62,8.65,9.15,8);O=ogive(.86,8.62,9.25,8);PP=[(.31,8.10)]+P+[(-.31,8.10)];OO=[(.43,8.05)]+O+[(-.43,8.05)]
                q.poly([(x,R0-.02,z) for x,z in PP],'conc','#120e0a')
                for (p0,p1),(o0,o1) in zip(zip(PP,PP[1:]),zip(OO,OO[1:])):q.poly([(p0[0],R0+.07,p0[1]),(p1[0],R0+.07,p1[1]),(o1[0],R0+.07,o1[1]),(o0[0],R0+.07,o0[1])],'conc','#e2d3b3');q.poly([(p0[0],R0-.02,p0[1]),(p1[0],R0-.02,p1[1]),(p1[0],R0+.07,p1[1]),(p0[0],R0+.07,p0[1])],'conc','#a48a60');q.poly([(o0[0],R0+.07,o0[1]),(o1[0],R0+.07,o1[1]),(o1[0],R0-.06,o1[1]),(o0[0],R0-.06,o0[1])],'conc','#b89e72')
            else:q.box(-.09,.09,R0-.05,R0+.012,8.2,8.7,'conc','#120e0a')
            m.add(q,T)
    # الجدار وعقده المدبب
    X=WL/2+.25;w1,s1,a1=3.95,4.75,7.35;w2,s2,a2=4.85,4.75,7.95;P1=ogive(w1,s1,a1);P2=ogive(w2,s2,a2);P3=ogive(5.35,s2,8.25)
    hole=lambda x,z,P=P2,s=s2:(z<s and abs(x)<P[0][0]) or (z>=s and z<P[len(P)//2][1] and abs(x)<half(P[:len(P)//2+1],z,s))
    sq=[(x0*.52+(.26 if k else 0),zz) for k,zz in((0,8.95),(1,9.42)) for x0 in range(-7,8)]
    for side,y,sg in((0,Y0,-1),(1,Y0+TH,1)):
        f=lambda u,z,o:((u if sg<0 else -u),y+sg*o,z);nf=lambda u:(0,sg)
        W=Wall(m,f,nf,r,ups)
        def inn(u,z):
            if hole(u,z,P3 if z<20 else P3):return False
            if abs(z-6.4)<.035 or abs(z-7.9)<.035 and abs(u)>2.4:return False
            return not any(abs(u-a)<.14 and abs(z-b)<.14 for a,b in sq)
        for a,b in((0,6.36),(6.44,HW)):W.fill(-X,X,a,b,inn)
        # خلفية الملاط مع فتحة العقد
        T_=lambda x,z,o=0:f(x,z,o);n=len(P3)
        m.poly([T_(-X,0,-.004),T_(-P3[0][0],0,-.004),T_(-P3[0][0],s2,-.004),T_(-X,s2,-.004)],'conc',MO);m.poly([T_(P3[0][0],0,-.004),T_(X,0,-.004),T_(X,s2,-.004),T_(P3[0][0],s2,-.004)],'conc',MO)
        for p,q in zip(P3,P3[1:]):m.poly([T_(q[0],q[1],-.004),T_(p[0],p[1],-.004),T_(p[0] if abs(p[0])<P3[0][0]-.01 else math.copysign(P3[0][0],p[0]),HW,-.004),T_(q[0],HW,-.004)],'conc',MO)
        for e in(-1,1):m.poly([T_(min(e*X,e*P3[0][0]),s2,-.004),T_(max(e*X,e*P3[0][0]),s2,-.004),T_(max(e*X,e*P3[0][0]),HW,-.004),T_(min(e*X,e*P3[0][0]),HW,-.004)],'conc',MO)
        for a,b in sq:m.poly([T_(a-.12,b-.12,.002),T_(a+.12,b-.12,.002),T_(a+.12,b+.12,.002),T_(a-.12,b+.12,.002)],'conc','#17110b')
        for e in(-1,1):
            a,b=sorted((e*X,e*2.45))
            p=[T_(a,6.355,.08),T_(b,6.355,.08),T_(b,6.445,.08),T_(a,6.445,.08)];m.poly(p,'conc','#8d7450');m.poly([T_(a,6.445,.08),T_(b,6.445,.08),T_(b,6.445,0),T_(a,6.445,0)],'conc','#8d7450')
        # حلقتا العقد: صنجات منفصلة
        def ring(PI_,PO,s0,oi,oo,yr,n0):
            QI=[(PI_[0][0],0)]+PI_+[(-PI_[0][0],0)];QO=[(PO[0][0],0)]+PO+[(-PO[0][0],0)]
            def res(Q):
                L=[0]
                for a,b in zip(Q,Q[1:]):L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
                return lambda t:(lambda d:next(((a[0]+(b[0]-a[0])*(d-l0)/(l1-l0 or 1),a[1]+(b[1]-a[1])*(d-l0)/(l1-l0 or 1)) for a,b,l0,l1 in zip(Q,Q[1:],L,L[1:]) if d<=l1+1e-9),Q[-1]))(t*L[-1])
            A,B=res(QI),res(QO);N=n0
            for i in range(N):
                g_=.018;t0,t1=(i+g_)/N,(i+1-g_)/N;o=r.uniform(-.01,.012);c=tuple(q*r.uniform(.88,1.06) for q in lin(r.choice(LS)))
                a0,a1_,b0,b1=A(t0),A(t1),B(t0),B(t1);F=[(*a0,),(*b0,),(*b1,),(*a1_,)]
                PF=[T_(x,z,yr+o) for x,z in F];gl=[glow(p,(0,sg),ups) for p in PF];m.poly(PF,'conc',c,gl)
                BK=[T_(x,z,yr-.55) for x,z in F]
                for k in range(4):q=(k+1)%4;m.poly([PF[k],BK[k],BK[q],PF[q]],'conc',tuple(v*.8 for v in c),[gl[k],(0,0,0),(0,0,0),gl[q]])
        ring(P2,P3,s2,0,0,.10,56);ring(P1,P2,s1,0,0,-.28,50)
    # القبو الداخلي بين العقدين
    Q=[(P1[0][0]+.45,0),(P1[0][0]+.45,s1)]+[(x*1.0+(.45 if x>0 else -.45 if x<0 else 0),z+.25) for x,z in P1[1:-1]]+[(-P1[0][0]-.45,s1),(-P1[0][0]-.45,0)]
    L=[0]
    for a,b in zip(Q,Q[1:]):L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    def at(d):
        for a,b,l0,l1 in zip(Q,Q[1:],L,L[1:]):
            if d<=l1+1e-9:t=(d-l0)/(l1-l0 or 1);n=(-(b[1]-a[1]),b[0]-a[0]);k=math.hypot(*n) or 1;return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,n[0]/k,n[1]/k
        return *Q[-1],1,0
    ya,yb=Y0+.75,Y0+TH-.75
    def f(u,z,o):x,zz,nx,nz=at(u);return (x+nx*o,ya+(yb-ya)*(1-z/(yb-ya)) if False else yb-z,zz+nz*o)
    vup=[(s_*1.5,y,1.5) for s_ in(-1,1) for y in(Y0+1.2,Y0+TH-1.2)]
    def vg(p):
        e=0
        for x,y,k in vup:e+=k*.55*math.exp(-((p[1]-y)/1.7)**2)*(math.exp(-p[2]/3.0)*(1 if x*p[0]>0 else .25)+.20*math.exp(-((p[2]-7)/2.2)**2))
        return (e*1.5,e*1.12,e*.66)
    y=0;rr=r
    d=0
    while d<L[-1]-.05:
        H=min(rr.uniform(.26,.36),L[-1]-d);z=0
        while z<yb-ya-.02:
            w=min(rr.uniform(.35,.7),yb-ya-z)
            if yb-ya-z-w<.15:w=yb-ya-z
            o=rr.uniform(.01,.04);g=.012;c=tuple(q*rr.uniform(.86,1.06) for q in lin(rr.choice(LS)));PB=[f(a,b,o) for a,b in((d+g,z+g),(d+H-g,z+g),(d+H-g,z+w-g),(d+g,z+w-g))];PA=[f(a,b,0) for a,b in((d,z),(d+H,z),(d+H,z+w),(d,z+w))]
            nrm=(Vector(PB[1])-Vector(PB[0])).cross(Vector(PB[2])-Vector(PB[0]));xc,zc,nx,nz=at(d+H/2)
            if nrm.x*nx+nrm.z*nz<0:PB,PA=PB[::-1],PA[::-1]
            G=[vg(p) for p in PB];m.poly(PB,'conc',c,G)
            for i in range(4):q=(i+1)%4;m.poly([PA[i],PA[q],PB[q],PB[i]],'conc',tuple(v*.75 for v in c),[tuple(v*.4 for v in G[i]),tuple(v*.4 for v in G[q]),G[q],G[i]])
            z+=w
        d+=H
    # سد ما بين العقد والقبو من الداخل، وباطن العقود
    for yv,ye,d_ in((ya,Y0-.08,1),(yb,Y0+TH+.08,-1)):
        PP=[(P1[0][0],0)]+P1+[(-P1[0][0],0)];QQ=[Q[0],Q[1]]+Q[2:-2]+[Q[-2],Q[-1]]
        while len(QQ)<len(PP):QQ.insert(len(QQ)//2,QQ[len(QQ)//2])
        for (a,b),(c,e) in zip(zip(PP,PP[1:]),zip(QQ,QQ[1:])):
            F=[(a[0],yv,a[1]),(b[0],yv,b[1]),(e[0],yv,e[1]),(c[0],yv,c[1])];gl=[vg(p) for p in F];m.poly(F,'conc','#c2a679',gl);m.poly(F[::-1],'conc','#c2a679',gl[::-1])
            k=1.012;F=[(a[0]*k,yv,a[1]*1.003),(b[0]*k,yv,b[1]*1.003),(b[0]*k,ye+d_*.42,b[1]*1.003),(a[0]*k,ye+d_*.42,a[1]*1.003)];m.poly(F,'conc','#9a8058');m.poly(F[::-1],'conc','#9a8058')
    m.box(-X,X,Y0+.02,Y0+TH-.02,HW-.12,HW-.02,'conc','#b79c70')
    # الكشافات الأرضية ومصباحان أعلى البرج
    for x,y,k in ups+vup:m.lathe(x,y,[(.13,0),(.13,.05),(.09,.055),(0,.05)],12,'metal','#2a2c2e');m.lathe(x,y,[(.085,.058),(0,.060)],12,'emis','#fff0cc',g=(4,3.3,2.0))
    # المدفعان أمام العقد
    for s_ in(-1,1):
        T=Matrix.Translation((s_*2.55,Y0-1.9,0))@Matrix.Rotation(s_*.12,4,'Z');q=M();K='#17171a'
        g=M();g.lathe(0,0,[(0,-.95),(.06,-.93),(.05,-.86),(.15,-.80),(.16,-.70),(.15,-.1),(.17,-.08),(.17,.0),(.135,.02),(.10,.95),(.135,1.0),(.135,1.08),(.075,1.09),(.07,.6)],18,'metal',K);q.add(g,Matrix.Translation((0,0,.92))@Matrix.Rotation(math.radians(82),4,'X'))
        for e in(-1,1):
            q.obj(bevbox(e*.23-.04,e*.23+.04,-.45,.95,.50,.86,b=.02),'wood','#1f1815')
            w=M();w.lathe(0,0,[(.50,-.04),(.50,.04),(.43,.04),(.43,-.04),(.50,-.04)],30,'metal',K);w.lathe(0,0,[(.09,-.08),(.09,.08),(0,.09)],12,'metal',K);w.lathe(0,0,[(0,-.09),(.09,-.08)],12,'metal',K)
            for i in range(10):t=i*math.pi/5;w.obj(curve([(0,0,0),(.45*math.cos(t),.45*math.sin(t),0)],.022,1,bez=False,bres=1),'wood','#241c18')
            q.add(w,Matrix.Translation((e*.44,0,.50))@Matrix.Rotation(math.pi/2,4,'Y'))
        q.cyl(0,0,0,0,.01,.01,3,'metal',K);q.obj(bevbox(-.44,.44,-.05,.05,.45,.55,b=.01),'metal',K);q.obj(curve([(0,.8,.62),(0,1.5,.25),(0,1.85,.06)],.055,3,bres=2),'wood','#1f1815')
        m.add(q,T)
    return m
