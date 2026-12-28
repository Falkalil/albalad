"""بيت نصيف من الداخل حسب صور فهد: البهو، والمجلس الأحمر، ومجلس المؤسس، ومجلس الجلسات الأرضية، وقاعة الحجر.
الضوء مخبوز بـ Cycles (مباشر ومنعكس) في رؤوس الشبكة.
  python3 tools/work/lm/nasif_in.py [غرفة…] && python3 tools/pack.py lm_nasif"""
import os,sys;os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'.')
import core;PAT=['wall','rug0','rug1','rug2','kilim','plush','flor','ikat','flow','pearl','latt','plank','art','brick','blom'];core.MATS+=PAT;TINT=['wall','brick','plank'];BASE=['wall','stone']
from core import *
from kiosk import Pl
import random,time
OUT='../b6/t/lm_nasif.json';DW='#3a2015';BR='#6b3d24';GR='#2f6b4f';GD='#c79a35';OR='#b5622c';CR='#7d1a1e'
class Room:
    def __init__(s):s.m=M();s.L=[];s.A=[];s.S=[]
    def solid(s,x0,x1,y0,y1):s.S.append([round((x0+x1)/2,2),round((y0+y1)/2,2),round(x1-x0,2),round(y1-y0,2),0])
def walls(m,W,D):return dict(s=Pl(m,(0,-D,0),(-1,0),(0,1)),e=Pl(m,(W,0,0),(0,-1),(-1,0)),n=Pl(m,(0,D,0),(1,0),(0,-1)),w=Pl(m,(-W,0,0),(0,1),(1,0)))
off=lambda q,d,u=0:Pl(q.m,q.P(u,0,d),q.u,q.n)
def quad(m,P,d,mat,c,uv=None,g=(0,0,0)):
    a,b,e=[Vector(p) for p in P[:3]];f=(b-a).cross(e-b).dot(Vector(d))>0;m.poly(P if f else P[::-1],mat,c,g,uv if uv is None or f else uv[::-1])
def rect(q,u0,u1,z0,z1,o,mat,c,g=(0,0,0),uv=False):quad(q.m,[q.P(u0,z0,o),q.P(u1,z0,o),q.P(u1,z1,o),q.P(u0,z1,o)],(*q.n,0),mat,c,[(0,0),(1,0),(1,1),(0,1)] if uv else None,g)
def plan(m,x0,x1,y0,y1,z,mat,c,uv=False,up=1,rot=0):
    U=[(0,0),(1,0),(1,1),(0,1)];U=U[rot:]+U[:rot];quad(m,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],(0,0,up),mat,c,U if uv else None)
def qb(q,u0,u1,z0,z1,o0,o1,mat,c,b=0,seg=2):
    if min(abs(q.u[0]),abs(q.u[1]))>.01:   # جدار مائل: الصندوق يدور معه
        C=q.P((u0+u1)/2,(z0+z1)/2,(o0+o1)/2);T=Matrix.Translation(C)@Matrix.Rotation(math.atan2(q.u[1],q.u[0]),4,'Z');x,y,z=abs(u1-u0)/2,abs(o1-o0)/2,(z1-z0)/2
        if b:q.m.obj(bevbox(-x,x,-y,y,-z,z,b,seg),mat,c,mat4=T)
        else:t=M();t.box(-x,x,-y,y,-z,z,mat,c);q.m.add(t,T)
        return
    A,B=q.P(u0,0,o0),q.P(u1,0,o1);x0,x1=sorted((A[0],B[0]));y0,y1=sorted((A[1],B[1]))
    if b:q.m.obj(bevbox(x0,x1,y0,y1,z0,z1,b,seg),mat,c)
    else:q.m.box(x0,x1,y0,y1,z0,z1,mat,c)
    return x0,x1,y0,y1
def pil(m,x,y,z,sx,sy,sz,a=0,t=0,mat='fabric',c='#fff',b=.05,seg=2):
    """وسادة أو صندوق مدوّر الحواف: a حول الرأسي، t ميل للخلف"""
    m.obj(bevbox(-sx/2,sx/2,-sy/2,sy/2,-sz/2,sz/2,b,seg),mat,c,mat4=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(t,4,'X'))
def bolster(m,x,y,z,r,L,a,mat,c,c2=None):
    n=12;T=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z');pr=[(0,-L/2),(r*.7,-L/2),(r,-L/2+.03),(r,-L*.28),(r,L*.28),(r,L/2-.03),(r*.7,L/2),(0,L/2)]
    for k,((r0,u0),(r1,u1)) in enumerate(zip(pr,pr[1:])):
        for i in range(n):
            t0,t1=2*math.pi*i/n,2*math.pi*(i+1)/n;P=[(u0,r0*math.cos(t0),r0*math.sin(t0)),(u1,r1*math.cos(t0),r1*math.sin(t0)),(u1,r1*math.cos(t1),r1*math.sin(t1)),(u0,r0*math.cos(t1),r0*math.sin(t1))]
            if r0<1e-6:P=P[1:]
            elif r1<1e-6:P=[P[0],P[1],P[3]]
            C=sum((Vector(p) for p in P),Vector())/len(P);d=Vector(((-1 if k==0 else 1 if k==6 else 0),C.y,C.z));P=[tuple(T@Vector(p)) for p in P];mid=c2 and k==3;quad(m,P,T.to_3x3()@d,'fabric' if mid else mat,c2 if mid else c)
# ---- أقواس الجدران
def arch(w,rise,n=12):return [(w/2*-math.cos(math.pi*i/n),rise*math.sin(math.pi*i/n)) for i in range(n+1)]
def point(w,rise,n=8):
    L=[(-w/2+w/2*(1-math.cos(math.pi/2*i/n)),rise*math.sin(math.pi/2*i/n)*(1+.10*(i/n)**4)) for i in range(n+1)];return L+[(-a,b) for a,b in L[-2::-1]]
def foil(w,rise):
    T=[(1,0),(.99,.14),(.90,.27),(.76,.33),(.70,.34),(.695,.46),(.60,.60),(.47,.67),(.40,.68),(.395,.78),(.28,.90),(.12,.97),(0,1.05)];return [(-a*w/2,b*rise) for a,b in T]+[(a*w/2,b*rise) for a,b in T[-2::-1]]
def wall(q,E,H,ops=(),mat='wall',c='#efe6d6',z0=0,back=None):
    """جدار بفتحات مقوّسة غائرة. كل فتحة: u عرض، من z0 إلى zs ثم القوس، بعمق dp"""
    u=-E
    for o in sorted(ops,key=lambda o:o['u']):
        w=o['w'];a,b=o['u']-w/2,o['u']+w/2;rect(q,u,a,z0,H,0,mat,c)
        if o['z0']>z0:rect(q,a,b,z0,o['z0'],0,mat,c)
        A=[(o['u']+x,o['zs']+z) for x,z in o['arc']]
        for (x0,h0),(x1,h1) in zip(A,A[1:]):
            if x1-x0>1e-5:quad(q.m,[q.P(x0,h0),q.P(x1,h1),q.P(x1,H),q.P(x0,H)],(*q.n,0),mat,c)
        K=[(a,o['z0'])]+A+[(b,o['z0'])];d=o['dp'];cx,cz=o['u'],(o['z0']+o['zs'])/2
        for (x0,h0),(x1,h1) in zip(K,K[1:]+K[:1]):
            if o['z0']<=0.001 and h0==h1==o['z0']:continue
            mx,mz=(x0+x1)/2,(h0+h1)/2;t=Vector((x1-x0,h1-h0));nn=(-t.y,t.x);s=1 if nn[0]*(cx-mx)+nn[1]*(cz-mz)>0 else -1
            if t.length>1e-6:quad(q.m,[q.P(x0,h0),q.P(x1,h1),q.P(x1,h1,-d),q.P(x0,h0,-d)],(q.u[0]*nn[0]*s,q.u[1]*nn[0]*s,nn[1]*s),mat,c)
        if o.get('back',1):
            for (x0,h0),(x1,h1) in zip(A,A[1:]):
                if x1-x0>1e-5:quad(q.m,[q.P(x0,o['z0'],-d),q.P(x1,o['z0'],-d),q.P(x1,h1,-d),q.P(x0,h0,-d)],(*q.n,0),*(o.get('bk') or (mat,c)))
        u=b
    rect(q,u,E,z0,H,0,mat,c)
op=lambda u,w,z0,zs,arc,dp=.45,**k:dict(u=u,w=w,z0=z0,zs=zs,arc=arc,dp=dp,**k)
def tak(q,E,zs,ops=(),c='#43261a',seed=1):
    """التكاليل: أعواد الخشب الغائرة في الجدار، تنقطع عند الفتحات"""
    rn=random.Random(seed)
    for z in zs:
        S=[-E]
        for o in sorted(ops,key=lambda o:o['u']):
            top=o['zs']+max(b for _,b in o['arc'])
            if o['z0']-.05<z<top+.05:S+=[o['u']-o['w']/2-.02,o['u']+o['w']/2+.02]
        S.append(E)
        for a,b in zip(S[::2],S[1::2]):
            if b-a<.12:continue
            n=max(1,round((b-a)/1.1))
            for i in range(n):
                x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;w=.075+.02*rn.random();q.bar(x0,z+rn.uniform(-.008,.008),x1-.004,z+rn.uniform(-.008,.008),w,.028,'wood',c)
def arcframe(q,A,t,h,mat,c):
    for (x0,h0),(x1,h1) in zip(A,A[1:]):
        if math.hypot(x1-x0,h1-h0)>1e-4:q.bar(x0,h0,x1,h1,t,h,mat,c)
GLOW=(1.5,1.12,.66)
def pane(q,A,zb,o,g=GLOW,c='#fff2d8'):
    for (x0,h0),(x1,h1) in zip(A,A[1:]):
        if x1-x0>1e-5:quad(q.m,[q.P(x0,zb,o),q.P(x1,zb,o),q.P(x1,h1,o),q.P(x0,h0,o)],(*q.n,0),'emis',c,None,g)
def warch(u,w,zs,rise,k=1):return [(u+x*k,zs+z*k) for x,z in arch(w,rise)]
def louv(q,u0,u1,z0,z1,c,h=.05,p=.075,vert=False):
    """درفة بريش مائلة"""
    q.frame(u0+.035,u1-.035,z0+.035,z1-.035,.07,h,'wood',c)
    if vert:
        n=max(2,round((u1-u0-.14)/.085))
        for i in range(n):x=u0+.07+(u1-u0-.14)*(i+.5)/n;q.bar(x,z0+.07,x,z1-.07,.038,h*.7,'wood',c)
        return
    n=max(2,round((z1-z0-.14)/p));e=(z1-z0-.14)/n
    for i in range(n):z=z0+.07+i*e;quad(q.m,[q.P(u0+.07,z,h*.9),q.P(u1-.07,z,h*.9),q.P(u1-.07,z+e*.95,.006),q.P(u0+.07,z+e*.95,.006)],(*q.n,.3),'wood',c)
def orange(r,q,o,split,power=60):
    """شباك المجلس: زجاج بإطار برتقالي فوق، ودرف داكنة تحت"""
    p=off(q,-o['dp']+.04);u,w,z0,zs=o['u'],o['w'],o['z0'],o['zs'];rise=max(b for _,b in o['arc']);A=warch(u,w-.04,zs,rise-.02);pane(p,A,split,.004);B=warch(u,w-.09,zs,rise-.045);C=[(B[0][0],split+.04)]+B+[(B[-1][0],split+.04)];arcframe(p,C,.085,.06,'wood',OR);p.bar(u-w/2,split+.03,u+w/2,split+.03,.09,.07,'wood',OR);p.bar(u,split,u,zs+rise-.03,.05,.05,'wood',OR)
    for k in(1,2,3):
        z=split+(zs+rise*.72-split)*k/3.5;p.bar(u-w/2+.05,z,u+w/2-.05,z,.034,.045,'wood',OR)
    p.bar(u-w/4,split,u-w/4,zs+rise*.8,.026,.04,'wood',OR);p.bar(u+w/4,split,u+w/4,zs+rise*.8,.026,.04,'wood',OR)
    if split-z0>.2:
        for a,b in((u-w/2,u),(u,u+w/2)):rect(p,a,b,z0,split,.002,'wood','#160c07');louv(p,a+.01,b-.01,z0+.01,split-.02,'#3b2116')
    r.A.append((q.P(u,(split+zs+rise)/2,-o['dp']+.16),q.n,w*.8,(zs+rise-split)*.8,power,(1,.86,.66)))
def greenw(r,q,o,mid,power=70,c='#5d7046'):
    """شباك البهو: درف خضراء بقضبان رأسية وقوس مشبّك"""
    p=off(q,-o['dp']+.04);u,w,z0,zs=o['u'],o['w'],o['z0'],o['zs'];rise=max(b for _,b in o['arc']);A=warch(u,w-.04,zs,rise-.02);pane(p,A,z0,.004,(.95,.85,.62),'#fff6e2');B=warch(u,w-.10,zs,rise-.05);arcframe(p,[(B[0][0],z0)]+B+[(B[-1][0],z0)],.10,.09,'wood',c);p.bar(u-w/2,zs,u+w/2,zs,.11,.10,'wood',c);p.bar(u-w/2,mid,u+w/2,mid,.09,.09,'wood',c);p.bar(u,z0,u,zs,.08,.09,'wood',c)
    n=9
    for i in range(1,n):x=u-w/2+w*i/n;t=(x-u)/(w/2);h=zs+rise*math.sqrt(max(0,1-t*t))*.92;p.bar(x,zs,x,h,.05,.05,'wood',c)
    for a,b in((u-w/2+.05,u-.03),(u+.03,u+w/2-.05)):louv(p,a,b,mid+.04,zs-.05,c,.06,vert=True);louv(p,a,b,z0+.03,mid-.05,c,.06,vert=True)
    r.A.append((q.P(u,(z0+zs)/2,-o['dp']+.2),q.n,w*.8,(zs-z0)*.8,power,(1,.93,.80)))
def rosette(q,u,z,a,b,c='#3b6656'):
    n=28;E=lambda k,s:(u+a*s*math.cos(k*2*math.pi/n),z+b*s*math.sin(k*2*math.pi/n))
    for k in range(n):quad(q.m,[q.P(u,z,.012),q.P(*E(k,1),.012),q.P(*E(k+1,1),.012)],(*q.n,0),'wood','#1d2a24');q.bar(*E(k,1),*E(k+1,1),.055,.05,'wood',c);q.bar(*E(k,.26),*E(k+1,.26),.035,.045,'wood',c)
    for k in range(0,n,2):q.bar(*E(k,.26),*E(k,.97),.040,.035,'wood',c)
def panels(q,u0,u1,z0,z1,nz,c,c2,h=.05,rails=()):
    rect(q,u0,u1,z0,z1,.004,'wood',c);q.frame(u0+.05,u1-.05,z0+.05,z1-.05,.10,h,'wood',c)
    e=(z1-z0-.10)/nz
    for i in range(nz):
        a=z0+.05+i*e;q.bar(u0+.05,a,u1-.05,a,.08,h,'wood',c);q.frame(u0+.13,u1-.13,a+.09,a+e-.09,.035,h*.6,'wood',c2);rect(q,u0+.16,u1-.16,a+.12,a+e-.12,.022,'wood',c2)
def dbl(q,u,w,h,c,c2,nz=4,lin_=None):
    for a,b in((u-w/2,u-.01),(u+.01,u+w/2)):panels(q,a,b,0,h,nz,c,c2)
    q.bar(u,0,u,h,.05,.075,'wood',c2);q.frame(u-w/2-.05,u+w/2+.05,-.06,h+.05,.12,.10,'wood',c)
    for s in(-1,1):x,y,_=q.P(u+s*.09,0,.08);q.m.lathe(x,y,[(0,.98),(.035,1.0),(.045,1.03),(.035,1.06),(0,1.08)],8,'metal',GD)
    if lin_:q.bar(u-w/2-.45,h+.16,u+w/2+.45,h+.16,.14,.12,'wood',lin_)
def lat(q,A,zb,o,c,cell=.10):
    """مشبّك خرط داخل قوس"""
    p=off(q,o);u0,u1=A[0][0],A[-1][0];top=lambda x:max([h0+(h1-h0)*(x-a)/(b-a) for (a,h0),(b,h1) in zip(A,A[1:]) if b-a>1e-6 and a-1e-6<=x<=b+1e-6] or [zb])
    for (x0,h0),(x1,h1) in zip(A,A[1:]):
        if x1-x0>1e-5:quad(q.m,[p.P(x0,zb),p.P(x1,zb),p.P(x1,h1),p.P(x0,h0)],(*q.n,0),'emis','#e8d8b8',None,(.16,.13,.08))
    n=round((u1-u0)/cell)
    for i in range(1,n):
        x=u0+(u1-u0)*i/n
        if top(x)-zb>.03:p.bar(x,zb,x,top(x),.03,.03,'wood',c)
    z=zb+cell
    while z<max(b for _,b in A)-.02:
        X=[x for x in np.linspace(u0,u1,41) if top(x)>=z]
        if len(X)>1:p.bar(X[0],z,X[-1],z,.03,.024,'wood',c)
        z+=cell
    arcframe(p,A,.09,.07,'wood',c);p.bar(u0,zb,u1,zb,.09,.07,'wood',c)
# ---- أدوات ومفروشات
def lathe(m,x,y,z,P,mat,c,s=1,n=14):m.lathe(x,y,[(a*s,z+b*s) for a,b in P],n,mat,c)
def vase(m,x,y,z,s,c,mat='conc'):lathe(m,x,y,z,[(.05,0),(.10,.06),(.13,.18),(.10,.29),(.05,.35),(.05,.41),(.08,.45),(.045,.44)],mat,c,s,12)
def dalla(m,x,y,z,s=1,a=0,c='#d0a040'):
    lathe(m,x,y,z,[(.055,0),(.085,.03),(.09,.09),(.05,.17),(.04,.21),(.065,.23),(.04,.30),(.012,.36),(.018,.385),(0,.40)],'metal',c,s,12);C,S=math.cos(a),math.sin(a);P=lambda d,h:(x+C*d*s,y+S*d*s,z+h*s);m.obj(curve([P(.06,.12),P(.13,.19),P(.19,.235)],.011*s,3,True,1),'metal',c);m.obj(curve([P(-.055,.21),P(-.15,.20),P(-.14,.10),P(-.08,.05)],.008*s,3,True,1),'metal',c)
def samovar(m,x,y,z,s=1,c='#c08a35'):lathe(m,x,y,z,[(.09,0),(.09,.03),(.04,.06),(.05,.10),(.12,.17),(.125,.31),(.08,.38),(.09,.40),(.03,.43),(.045,.48),(.03,.52),(0,.53)],'metal',c,s,14);[m.obj(curve([(x+d*.11*s,y,z+.30*s),(x+d*.19*s,y,z+.27*s),(x+d*.12*s,y,z+.21*s)],.009*s,3,True,1),'metal',c) for d in(-1,1)]
def shisha(m,x,y,z,s=1):lathe(m,x,y,z,[(.09,0),(.11,.05),(.10,.14),(.03,.20),(.022,.30),(.045,.33),(.02,.36),(.018,.50),(.04,.53),(.06,.58),(.03,.59)],'metal','#8a6a3a',s,12)
def bowl(m,x,y,z,s=1,c='#8a4a2a',mat='metal'):lathe(m,x,y,z,[(.04,0),(.05,.015),(.10,.07),(.115,.08),(.10,.075),(0,.03)],mat,c,s,12)
def cup(m,x,y,z,c='#f3ede0'):lathe(m,x,y,z,[(.018,0),(.034,.05),(.030,.05),(0,.012)],'conc',c,1,8)
def bulb(r,x,y,z,top,I=60):
    m=r.m;m.cyl(x,y,z+.12,top,.006,.006,4,'fabric','#2b2018',False);m.lathe(x,y,[(0,z+.14),(.03,z+.13),(.03,z+.07)],8,'metal',GD);m.lathe(x,y,[(.028,z+.07),(.055,z+.01),(.05,z-.05),(0,z-.085)],10,'emis','#fff0cc',g=(3.8,3.1,1.9));r.L.append((x,y,z-.24,I,.08))
def octt(r,x,y,s=1,pearl=False,h=.52):
    """طربيزة مثمّنة بعقود صغيرة"""
    m=r.m;R=.26*s;mt,c=('pearl','#a08a6a') if pearl else ('wood','#5a2418');ph=math.pi/8
    m.lathe(x,y,[(0,h),(R*1.16,h),(R*1.16,h-.035),(R*.98,h-.05)][::-1],8,mt,c,ph);m.lathe(x,y,[(R*.92,.0),(R*.92,h-.05)],8,mt,c,ph)
    for i in range(8):
        a=i*math.pi/4;ap=R*.92*math.cos(math.pi/8);q=Pl(m,(x+ap*math.cos(a),y+ap*math.sin(a),0),(-math.sin(a),math.cos(a)),(math.cos(a),math.sin(a)));w=R*.44;A=[(u*w/.5*.5,h*.42+v) for u,v in arch(1,.09*s,6)]
        for (x0,h0),(x1,h1) in zip(A,A[1:]):quad(m,[q.P(x0,0,.004),q.P(x1,0,.004),q.P(x1,h1,.004),q.P(x0,h0,.004)],(*q.n,0),'wood','#120805')
        q.star(0,h*.70,.045*s,'#c9b58a' if pearl else '#3a140e',.006,6)
    r.solid(x-R,x+R,y-R,y+R)
def tbl(r,x0,x1,y0,y1,h,c=DW,t=.06):
    m=r.m;m.obj(bevbox(x0,x1,y0,y1,h-t,h,.012,1),'wood',c);m.box(x0+.12,x1-.12,y0+.12,y1-.12,h,h+.006,'wood','#6b4430');m.box(x0+.05,x1-.05,y0+.05,y1-.05,h-t-.09,h-t,'wood',c)
    for a in(x0+.07,x1-.07):
        for b in(y0+.07,y1-.07):m.box(a-.04,a+.04,b-.04,b+.04,0,h-t,'wood',c)
    r.solid(x0,x1,y0,y1)
def bench(r,q,u0,u1,cush='#efe9dc',alt=None,arms=True):
    """كنبة المجلس الأحمر: هيكل داكن بخرط، ومساند بيضاء مائلة"""
    m=r.m;an=math.atan2(q.u[1],q.u[0]);x0,x1,y0,y1=qb(q,u0,u1,.07,.30,.04,.84,'wood',DW,.012,1);r.solid(x0,x1,y0,y1);rect(q,u0+.06,u1-.06,.10,.27,.846,'latt','#4a2a1c');n=max(1,round((u1-u0)/1.5));w=(u1-u0)/n
    for i in range(n):qb(q,u0+i*w+.015,u0+(i+1)*w-.015,.30,.45,.08,.83,'fabric',cush,.045)
    k=max(1,round((u1-u0)/.62));w=(u1-u0-.1)/k
    for i in range(k):
        u=u0+.05+(i+.5)*w;x,y,_=q.P(u,0,.21);c=alt if alt and i%4==3 else cush;pil(m,x,y,.70,w*.96,.17,.50,an+(.05 if i%2 else -.04),.24 if q.n[1]*math.cos(an)-q.n[0]*math.sin(an)<0 else -.24,'flow' if c=='flow' else 'fabric','#8a3030' if c=='flow' else c,.07)
    if arms:
        for u in(u0,u1):qb(q,u-.04,u+.04,.0,.62,.02,.86,'wood',DW,.012,1);rect(Pl(m,q.P(u,0,0),q.n,q.u),.08,.80,.36,.56,.043,'latt','#4a2a1c');rect(Pl(m,q.P(u,0,0),q.n,(-q.u[0],-q.u[1])),.08,.80,.36,.56,.043,'latt','#4a2a1c')
    else:qb(q,u0,u1,0,.08,.1,.78,'wood',DW)
def floorseat(r,q,u0,u1,mat='flor',d=.92,h=.40,back=True,c='#5a5a3c'):
    """جلسة أرضية محشوة بقماش منقوش"""
    m=r.m;an=math.atan2(q.u[1],q.u[0]);n=max(1,round((u1-u0)/1.7));w=(u1-u0)/n;tl=.20 if q.n[1]*math.cos(an)-q.n[0]*math.sin(an)<0 else -.20
    for i in range(n):x0,x1,y0,y1=qb(q,u0+i*w+.01,u0+(i+1)*w-.01,.0,h,.03,d,mat,c,.085,3)
    A,B=q.P(u0,0,.03),q.P(u1,0,d);r.solid(*sorted((A[0],B[0])),*sorted((A[1],B[1])))
    if back:
        k=max(1,round((u1-u0)/.92));w=(u1-u0)/k
        for i in range(k):x,y,_=q.P(u0+(i+.5)*w,0,.20);pil(m,x,y,h+.24,w*.98,.22,.50,an,tl,mat,c,.085,3)
def rug(m,x0,x1,y0,y1,k,rot=0,fr=True):
    plan(m,x0,x1,y0,y1,.016,k,{'rug0':'#7a2622','rug1':'#7a1a1a','rug2':'#8a7458','kilim':'#c8baa0'}[k],True,rot=rot)
    for i in range(int((x1-x0)/.05)):
        x=x0+.025+i*.05
        for y,s in((y0,-1),(y1,1)):plan(m,x-.009,x+.009,min(y,y+s*.07),max(y,y+s*.07),.012,'fabric','#d8ccb0')
def frame(q,u,z,w,h,c='#5a3a22',mat='art',t=.05,cc='#c8b890'):q.frame(u-w/2,u+w/2,z,z+h,t,.035,'metal' if c==GD else 'wood',c);rect(q,u-w/2+t*.4,u+w/2-t*.4,z+t*.4,z+h-t*.4,.014,mat,cc,uv=mat=='art')
def palm(m,x,y,z,s,rn,c='#3f6a34'):
    for i in range(13):
        a=i*2.4+rn.uniform(-.2,.2);L=s*rn.uniform(.75,1.1);el=rn.uniform(.75,1.35);P=[Vector((x+math.cos(a)*L*t*math.cos(el)*(.35+.9*t),y+math.sin(a)*L*t*math.cos(el)*(.35+.9*t),z+L*(math.sin(el)*t*1.15-.75*t**2.6))) for t in np.linspace(0,1,9)];m.obj(curve(P,.008,1,False,0),'fabric','#5c7a3c')
        for k in range(2,9):
            d=(P[k]-P[k-1]).normalized();sd=Vector((-math.sin(a),math.cos(a),0))
            for s_ in(-1,1):b=P[k];e=b+(sd*s_*.85+d*.55-Vector((0,0,.22)))*s*.26*(1.1-k/12);o=d*.035*s;m.poly([tuple(b-o),tuple((b+e)/2-o*1.1),tuple(e),tuple((b+e)/2+o*1.1),tuple(b+o)],'fabric',c)
def pearl_chair(r,x,y,a,s=1,pad='#c9a08c'):
    """كرسي مصدّف"""
    o=M();mt,c='pearl','#8a7458'
    for u,v in((-.27,-.24),(.27,-.24),(-.27,.25),(.27,.25)):o.lathe(u,v,[(.022,0),(.035,.05),(.026,.12),(.036,.30),(.036,.42)],6,mt,c)
    o.box(-.32,.32,-.30,.30,.36,.45,mt,c);t=bevbox(-.29,.29,-.27,.28,.44,.52,.04,2);o.obj(t,'fabric',pad)
    A=[(-.30,.45),(-.33,.80),(-.30,1.08),(-.22,1.16),(-.12,1.17),(-.06,1.24),(0,1.29),(.06,1.24),(.12,1.17),(.22,1.16),(.30,1.08),(.33,.80),(.30,.45)];Y=lambda h:-.27-.16*(h-.45)
    for d in(0,.05):P=[(u,Y(h)-d,h) for u,h in A];o.poly(P if d else P[::-1],mt,c)
    for (u0,h0),(u1,h1) in zip(A,A[1:]):o.poly([(u0,Y(h0),h0),(u1,Y(h1),h1),(u1,Y(h1)-.05,h1),(u0,Y(h0)-.05,h0)],mt,c)
    P=[(u,Y(h)+.012,h) for u,h in((-.19,.62),(.19,.62),(.21,.86),(.14,1.0),(-.14,1.0),(-.21,.86))];o.poly(P[::-1],'fabric',pad)
    for d in(-1,1):o.obj(curve([(d*.31,-.30,.72),(d*.33,-.05,.74),(d*.33,.20,.72),(d*.32,.28,.66)],.028,3,True,1),mt,c);o.obj(curve([(d*.32,.22,.44),(d*.33,.24,.60),(d*.33,.20,.71)],.022,2,True,1),mt,c)
    # الواجهة في النموذج نحو +y
    r.m.add(o,Matrix.Translation((x,y,0))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(s,4));r.solid(x-.34,x+.34,y-.34,y+.34)
def lantern(r,x,y,z,top,s=1,I=160,c='#b9ad8c'):
    """ثريا القبة المخرّمة وتحتها قناديل"""
    m=r.m;m.cyl(x,y,z+.62*s,top,.010,.010,5,'metal','#5a4a32',False);L=lambda P,mt,c_,n=12,g=(0,0,0):m.lathe(x,y,[(a*s,z+b*s) for a,b in P],n,mt,c_,g=g);L([(0,.64),(.03,.60),(.02,.55),(.10,.52),(.26,.42),(.34,.27),(.36,.24)],'metal',c);L([(.36,.24),(.36,.20)],'metal',c);L([(.33,.20),(.33,-.12)],'emis','#ffe2a8',12,(1.7,1.25,.65));L([(.36,-.12),(.36,-.17),(.30,-.22),(.10,-.26),(0,-.27)],'metal',c)
    for i in range(12):
        t=(i+.5)*math.pi/6;a,b=math.cos(t),math.sin(t);m.cyl(x+.345*s*a,y+.345*s*b,z-.14*s,z+.22*s,.018*s,.018*s,5,'metal',c,False)
        for k in(-.05,.04,.13):t2=t+math.pi/6;m.obj(curve([(x+.34*s*a,y+.34*s*b,z+k*s),(x+.34*s*math.cos(t2),y+.34*s*math.sin(t2),z+(k+.05)*s)],.008*s,1,False,0),'metal',c)
        x1,y1=x+.31*s*a,y+.31*s*b;m.lathe(x1,y1,[(.012*s,z-.22*s),(.05*s,z-.27*s),(.045*s,z-.33*s),(0,z-.36*s)],7,'metal',c)
    r.L.append((x,y,z-.55*s,I,.16))
def chand(r,x,y,z,top,I=260,n=10,c='#d8a838'):
    m=r.m;m.cyl(x,y,z+.55,top,.012,.012,6,'metal',c,False);m.lathe(x,y,[(0,z-.34),(.05,z-.30),(.03,z-.24),(.12,z-.12),(.15,z-.02),(.06,z+.08),(.04,z+.20),(.09,z+.30),(.05,z+.40),(.06,z+.52),(0,z+.58)],14,'metal',c)
    for i in range(n):
        t=i*2*math.pi/n;a,b=math.cos(t),math.sin(t);R=.68 if i%2 else .56;h=.10 if i%2 else .22;P=lambda d,e:(x+a*d,y+b*d,z+e);m.obj(curve([P(.10,-.02),P(.30,-.14),P(R-.08,-.06),P(R,h)],.020,4,True,1),'metal',c);m.lathe(x+a*R,y+b*R,[(.02,z+h-.01),(.07,z+h+.02),(.075,z+h+.04),(.03,z+h+.05),(.028,z+h+.10)],8,'metal',c);m.lathe(x+a*R,y+b*R,[(.026,z+h+.10),(.050,z+h+.16),(.035,z+h+.22),(0,z+h+.28)],8,'emis','#fff0cc',g=(3.2,2.6,1.5))
        t+=math.pi/n;a,b=math.cos(t),math.sin(t);m.obj(curve([P(.08,.24),P(.26,.38),P(.38,.24),P(.33,.12)],.014,3,True,1),'metal',c)
    r.L.append((x,y,z-.55,I,.30))
def ringl(r,x,y,z,top,I=200):
    m=r.m;R=.62;c='#241c16';m.cyl(x,y,z+.55,top,.012,.012,5,'metal',c,False)
    m.lathe(x,y,[(R,z-.03),(R+.02,z-.03),(R+.02,z+.03),(R,z+.03),(R,z-.03)],24,'metal',c)
    for i in range(8):t=i*math.pi/4;a,b=math.cos(t)*R,math.sin(t)*R;m.obj(curve([(x,y,z+.55),(x+a,y+b,z+.02)],.008,1,False,0),'metal',c) if i%2==0 else None;m.cyl(x+a,y+b,z,z+.10,.03,.03,7,'metal',c);m.lathe(x+a,y+b,[(.025,z+.10),(.05,z+.17),(.04,z+.23),(0,z+.27)],8,'emis','#ffe2a8',g=(3.4,2.5,1.3))
    r.L.append((x,y,z-.35,I,.35))
def tlamp(r,x,y,z,s=1,I=22,c='#6a4a2a'):
    m=r.m;lathe(m,x,y,z,[(.07,0),(.09,.02),(.05,.07),(.08,.17),(.03,.27),(.02,.33)],'metal',c,s,12);m.lathe(x,y,[(.15*s,z+.32*s),(.10*s,z+.58*s)],14,'emis','#ffdca0',g=(1.5,1.05,.5));r.L.append((x,y,z+.72*s,I,.08))
def clock(r,q,u):
    m=r.m;qb(q,u-.26,u+.26,0,.55,.04,.40,'wood',DW,.02,1);qb(q,u-.20,u+.20,.55,1.55,.06,.36,'wood','#4a2a1a',.015,1);qb(q,u-.27,u+.27,1.55,2.12,.03,.41,'wood',DW,.02,1);p=off(q,.41);n=20
    for k in range(n):a,b=[t*2*math.pi/n for t in(k,k+1)];quad(m,[p.P(u,1.82,.012),p.P(u+.18*math.cos(a),1.82+.18*math.sin(a),.012),p.P(u+.18*math.cos(b),1.82+.18*math.sin(b),.012)],(*q.n,0),'conc','#efe4c4');p.bar(u+.19*math.cos(a),1.82+.19*math.sin(a),u+.19*math.cos(b),1.82+.19*math.sin(b),.03,.03,'metal',GD)
    p.bar(u,1.82,u+.05,1.93,.016,.02,'wood','#150c08');p.bar(u,1.82,u-.11,1.86,.012,.024,'wood','#150c08');A=[(u-.27,2.12),(u-.16,2.26),(u-.05,2.20),(u,2.34),(u+.05,2.20),(u+.16,2.26),(u+.27,2.12)];quad(m,[q.P(a,b,.38) for a,b in A],(*q.n,0),'wood',DW);p2=off(q,.36);rect(p2,u-.13,u+.13,.70,1.45,.004,'glass','#2a1a10');p2.bar(u,1.42,u,.98,.012,.012,'metal',GD);x,y,_=q.P(u,0,.375);m.lathe(x,y,[(0,.86),(.05,.90),(.05,.96),(0,1.0)],10,'metal',GD);r.solid(*sorted((q.P(u-.27,0,0)[0],q.P(u+.27,0,.42)[0])),*sorted((q.P(u-.27,0,0)[1],q.P(u+.27,0,.42)[1])))
# ---- غلاف الدورين الكبيرين: بهو ودرج في الجنوب خلف عقد كبير
W1,D1,H1=5.4,8.4,4.8;YP=-5.2
def stairhall(r,up,well,cw='#efe2cc'):
    """up: جهة الدرج الصاعد، well: جهة فتحة النازل"""
    m=r.m;n=15;e=3.55/n;rs=.215
    if up:
        X=lambda t:up*(1.75+t);y0,y1=-D1,-D1+1.35;xx=lambda a,b:sorted((X(a),X(b)))
        for i in range(n):
            a,b=xx(i*e,(i+1)*e+.03);z=(i+1)*rs;m.box(a,b,y0,y1+.03,z-.05,z,'wood','#8a5836');quad(m,[(X(i*e+.02),y0,z-rs),(X(i*e+.02),y1,z-rs),(X(i*e+.02),y1,z-.05),(X(i*e+.02),y0,z-.05)],(-up,0,0),'wall','#efe2cc');quad(m,[(X(i*e),y1,0),(X((i+1)*e),y1,0),(X((i+1)*e),y1,z-.05),(X(i*e),y1,z-.05)],(0,1,0),'wall',cw);m.cyl(X((i+.5)*e),y1-.05,z,z+.86,.02,.02,6,'wood',DW,False)
        m.obj(curve([(X(0),y1-.05,1.02),(X(n*e),y1-.05,1.02+n*rs)],.042,2,False,2),'wood',DW);m.cyl(X(-.02),y1-.05,0,1.16,.05,.05,8,'wood',DW);r.solid(*xx(.1,n*e+.2),y0,y1)
        a,b=xx(1.5,n*e+.1);plan(m,a,b,y0,y1,H1-.215,'emis','#fff1d6',up=-1);m.F[-1]=(*m.F[-1][:3],[(.55,.45,.28)]*4,None);r.L.append((X(2.6),y0+.7,H1-.45,45,.2))
    if well:
        X=lambda t:well*(1.75+t);y0,y1=-D1,-D1+1.35;a,b=sorted((X(0),X(3.0)));plan(m,a,b,y0,y1,.018,'wood','#0c0705')
        for i in range(6):c,d=sorted((X(3.0-i*.3),X(3.0-i*.3-.27)));plan(m,c,d,y0,y1,.022,'wood',tuple(v*(.8-.13*i) for v in lin('#8a5836')))
        for p,q in(((X(0),y1),(X(3.0),y1)),((X(0),y0),(X(0),y1))):
            L=math.hypot(q[0]-p[0],q[1]-p[1]);k=int(L/.16);m.obj(curve([(*p,.98),(*q,.98)],.042,2,False,2),'wood',DW)
            for i in range(k+1):t=i/k;m.cyl(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,0,.96,.02,.02,6,'wood',DW,False)
        r.solid(a,b,y0,y1+.05)
def bigarch(r,c='#f0e6d4',cb='#3f2417'):
    """العقد الكبير بين الدرج والمجلس"""
    m=r.m;o=op(0,5.0,0,1.95,arch(5.0,2.35,20),.62,back=0)
    for q in(Pl(m,(0,YP+.31,0),(1,0),(0,1)),Pl(m,(0,YP-.31,0),(-1,0),(0,-1))):
        if q.n[1]>0:wall(q,W1,H1,[o],c=c)
        else:wall(q,W1,H1,[dict(o,dp=0)],c=c)
        tak(q,W1,(.62,1.98,3.2),[o],cb,3)
    for s in(-1,1):
        x=s*2.5;m.box(min(x,x-s*.03),max(x,x-s*.03),YP-.33,YP+.33,.57,.67,'wood',cb);m.box(min(x,x-s*.05),max(x,x-s*.05),YP-.34,YP+.34,1.90,2.12,'wood',cb);r.solid(*sorted((x,s*W1)),YP-.31,YP+.31)
        for t in(.55,.95):a=t;cx,cz=s*2.5*math.cos(a),1.95+2.35*math.sin(a);m.obj(curve([(cx,YP-.32,cz-.01),(cx,YP+.32,cz-.01)],.045,1,False,1),'wood',cb)
def base(r,floor_):
    m=r.m;Q=walls(m,W1,D1);floor_(m);return Q
def slabs(m,W,D,c,sz,seed,mat='stone',k0=.85,gap='#6a5a44',brick=0):
    rn=random.Random(seed);plan(m,-W,W,-D,D,-.006,mat,gap);nx,ny=round(2*W/sz[0]),round(2*D/sz[1])
    for i in range(nx):
        for j in range(ny):k=rn.uniform(k0,1.08);x,y=-W+2*W*i/nx,-D+2*D*j/ny;plan(m,x+.006,x+2*W/nx-.006,y+.006,y+2*D/ny-.006,0,mat,tuple(v*k for v in lin(c)))
def slats(m,W,D,H,c1,c2,p=.34,h=.13,w=.10,y0=None):
    plan(m,-W,W,-D,D,H,'wood',c1,up=-1);n=round(2*D/p)
    for i in range(n):y=-D+2*D*(i+.5)/n;m.box(-W,W,y-w/2,y+w/2,H-h,H,'wood',c2,skip='tew')
def lobby():
    """الدور الأرضي: البهو بالعقد الكبير والشبابيك الخضراء والثريا الذهبية"""
    r=Room();m=r.m;Q=base(r,lambda m:slabs(m,W1,D1,'#c2a47c',(.9,.6),4,'conc',.86));rn=random.Random(2);slats(m,W1,D1,H1,'#6e3a26','#5a2a18')
    A=arch(1.25,.62);S=[op(u,1.25,.30,2.75,A,.42) for u in(-5.0,-1.2)];E_=[op(-u,1.25,.30,2.75,A,.42) for u in(5.0,1.2)]
    wn=[op(u,.95,.95,2.55,arch(.95,.47),.42) for u in(-2.9,2.9)];wall(Q['n'],W1,H1,wn);we=[op(u,1.25,.30,2.75,A,.42) for u in(-6.0,-2.2)];ww=[op(u,1.25,.30,2.75,A,.42) for u in(2.2,6.0)]
    wall(Q['e'],D1,H1,we);wall(Q['w'],D1,H1,ww);wall(Q['s'],W1,H1)
    T=(.62,1.30,1.98,2.66,3.34);tak(Q['n'],W1,T,wn+[op(0,2.0,0,2.35,[(-1,0),(1,0)])],seed=1);tak(Q['e'],D1,T,we,seed=2);tak(Q['w'],D1,T,ww+[op(-1.4,1.5,0,2.4,[(-.75,0),(.75,0)])],seed=3);tak(Q['s'],W1,T,[op(0,2.4,0,3.1,[(-1.2,0),(1.2,0)])],seed=4)
    for o in wn:greenw(r,Q['n'],o,1.7,45)
    for o in we:greenw(r,Q['e'],o,1.55,70)
    for o in ww:greenw(r,Q['w'],o,1.55,70)
    for u in(-2.9,2.9):rosette(Q['n'],u,3.72,.24,.17,'#7a6a54')
    dbl(Q['n'],0,1.7,2.55,'#5a2e1a','#6d3a22',3,'#3f2114');dbl(Q['w'],-1.4,1.25,2.3,'#5d7046','#6c8052',3,'#3f2114');dbl(Q['s'],0,2.0,2.9,'#54301d','#6d4029',4,'#3f2114')
    stairhall(r,1,0);bigarch(r)
    # كليم مخطط
    rug(m,-2.6,2.6,-3.4,5.4,'kilim')
    # الكنبة الدائرية بظهر في الوسط
    bx=lambda *a,**k:m.obj(bevbox(*a),k.get('t','fabric'),k.get('c','#a0603c'));cx,cy=0,1.2;K=[(-.62,1.55),(.62,1.55),(1.05,1.0),(1.05,-1.0),(.62,-1.55),(-.62,-1.55),(-1.05,-1.0),(-1.05,1.0)]
    for z0,z1,s0,s1,mt,c in((0,.09,.90,.90,'wood','#2a160d'),(.09,.34,.97,.99,'fabric','#95583a'),(.34,.42,1.0,1.0,'fabric','#a96a48'),(.42,.47,1.0,.94,'fabric','#a96a48')):
        for i in range(8):a,b=K[i],K[(i+1)%8];quad(m,[(cx+a[0]*s0,cy+a[1]*s0,z0),(cx+b[0]*s0,cy+b[1]*s0,z0),(cx+b[0]*s1,cy+b[1]*s1,z1),(cx+a[0]*s1,cy+a[1]*s1,z1)],(a[0]+b[0],a[1]+b[1],.1),mt,c)
    m.poly([(cx+a*.94,cy+b*.94,.47) for a,b in K[::-1]],'fabric','#a96a48')
    for u in(-.70,0,.70):
        for v in(-1.1,-.55,0,.55,1.1):m.lathe(cx+u,cy+v,[(.022,.470),(.018,.482),(0,.486)],6,'fabric','#6a3a22')
    F=[(-1.05,.46),(-1.0,.72),(-.55,.90),(-.25,1.12),(0,1.20),(.25,1.12),(.55,.90),(1.0,.72),(1.05,.46)]
    for s in(-1,1):quad(m,[(cx+s*.13,cy+a,b) for a,b in F],(s,0,0),'fabric','#a96a48')
    for (a,b),(c,d) in zip(F,F[1:]):quad(m,[(cx-.13,cy+a,b),(cx+.13,cy+a,b),(cx+.13,cy+c,d),(cx-.13,cy+c,d)],(0,-(d-b),c-a),'fabric','#b57652')
    for s in(-1,1):
        for k,v in enumerate((-.62,-.12,.40)):pil(m,cx+s*.33,cy+v,.68,.44,.15,.44,s*math.pi/2+.15*k,.25 if s>0 else .25,'flow' if k==1 else 'fabric','#7a4a2a' if k!=1 else '#8a5040',.06)
    r.solid(-1.0,1.0,cy-1.5,cy+1.5)
    for x,y in((-1.75,2.9),(1.75,2.9),(0,-1.15)):octt(r,x,y,1.05,True,.56);cup(m,x+.08,y,.56);bowl(m,x-.08,y+.03,.56,.9)
    # خزانتان بنحاس وفوقهما تحف
    for s,q in((-1,Q['w']),(1,Q['e'])):
        y0,y1=(2.95,5.25);u=[y0,y1] if s<0 else [-y1,-y0];x0,x1,a,b=qb(q,*u,.10,.92,.03,.56,'wood','#4a2f1e',.012,1);r.solid(x0,x1,a,b);qb(q,*u,0,.10,.08,.50,'wood','#1c0f08');p=off(q,.56)
        for i in range(4):d=(u[1]-u[0])/4;p.frame(u[0]+i*d+.05,u[0]+(i+1)*d-.05,.16,.86,.03,.014,'metal','#8a6a3a');rect(p,u[0]+i*d+.07,u[0]+(i+1)*d-.07,.18,.84,.006,'metal','#6a4a28')
        X=s*(W1-.30);vase(m,X,3.25,.92,1.15,'#2f4a44');vase(m,X,3.62,.92,.8,'#8a4a2e');tlamp(r,X,4.55,.92,1.1,24);bowl(m,X,4.05,.92,1.4,'#c79a35')
        if s>0:
            for i in range(5):a=(i-2)*.09;m.cyl(X-.04,4.05+a,.92,1.30+.05*(2-abs(i-2)),.010,.010,6,'metal','#5a4a32');m.lathe(X-.04,4.05+a,[(.012,1.30+.05*(2-abs(i-2))),(.012,1.42+.05*(2-abs(i-2)))],6,'conc','#efe6d0');m.lathe(X-.04,4.05+a,[(.006,1.42+.05*(2-abs(i-2))),(.011,1.45+.05*(2-abs(i-2))),(0,1.49+.05*(2-abs(i-2)))],6,'emis','#ffe0a0',g=(3,2.2,1))
    # مرآتان طويلتان ولوحات
    for u in(-4.1,.0):
        q=Q['e'];A=warch(u,.62,2.35,.31);B=[(u-.31,1.15)]+A+[(u+.31,1.15)];pp=off(q,.02)
        for (x0,h0),(x1,h1) in zip(A,A[1:]):quad(m,[pp.P(x0,1.15),pp.P(x1,1.15),pp.P(x1,h1),pp.P(x0,h0)],(*q.n,0),'glass','#a9a79c')
        arcframe(pp,B+[B[0]],.07,.05,'wood','#5a2a18')
    for u,z,h in((4.1,2.05,.62),(4.1,1.32,.55),(.35,1.6,.6)):frame(Q['w'],u,z,.46,h,GD)
    # نخلة وأباجورة قائمة وأوانٍ
    lathe(m,-4.55,7.55,0,[(.16,0),(.22,.08),(.27,.34),(.25,.42),(.22,.40),(0,.37)],'conc','#b9b4a6',1,16);palm(m,-4.55,7.55,.36,1.75,rn);r.solid(-4.85,-4.25,7.25,7.85)
    lathe(m,4.5,7.6,0,[(.17,0),(.18,.05),(.06,.10),(.09,.25),(.04,.40),(.07,.65),(.03,.80),(.03,1.1)],'metal',GD,1,14);tlamp(r,4.5,7.6,1.0,1.25,30,GD);r.solid(4.3,4.7,7.4,7.8)
    chand(r,0,1.2,3.05,H1-.1,330);bulb(r,0,-6.9,3.3,H1-.1,55);r.L.append((0,-3.2,3.3,60,.4));r.lamps=[(0,1.2,2.5,9),(0,-6.9,3.0,6),(0,5.8,2.6,6),(-3.6,-1,2.4,5),(3.6,-1,2.4,5)];return r
def crimson(m,W,D,H,y0=None):
    """سقف ألواح خضراء بكرنيش أحمر"""
    y0=-D if y0 is None else y0;plan(m,-W,W,y0,D,H,'plank','#2f7a56',up=-1)
    for a,b,z0,z1 in((.0,.34,H-.10,H),(.0,.22,H-.24,H-.10),(.0,.10,H-.36,H-.24)):
        for x0,x1,yy0,yy1 in((-W,-W+b,y0,D),(W-b,W,y0,D),(-W,W,y0,y0+b),(-W,W,D-b,D)):m.box(x0,x1,yy0,yy1,z0,z1,'wood',CR)
def red():
    """الدور الأول: المجلس الأحمر، سقف أخضر وروشان أخضر بثلاثة أبواب"""
    r=Room();m=r.m;Q=base(r,lambda m:plan(m,-W1,W1,-D1,D1,0,'plush','#7a141c'));rn=random.Random(5);crimson(m,W1,D1,H1)
    bay=op(0,3.5,.0,2.45,arch(3.5,1.20,20),.95,bk=('wood','#274a3c'));sd=[op(u,1.05,.55,2.75,arch(1.05,.52),.55) for u in(-3.6,3.6)];wn=[bay]+sd
    ww=[op(u,1.5,.75,2.95,arch(1.5,.60),.50) for u in(2.1,5.9)];we=[op(-u,1.5,.75,2.95,arch(1.5,.60),.50) for u in(2.1,5.9)];dr=op(-1.6,1.4,0,3.1,arch(1.4,.45),.22)
    wall(Q['n'],W1,H1,wn);wall(Q['w'],D1,H1,ww+[dr]);wall(Q['e'],D1,H1,we);wall(Q['s'],W1,H1);T=(1.98,3.28);tak(Q['n'],W1,T,wn,seed=1);tak(Q['w'],D1,T,ww+[dr],seed=2);tak(Q['e'],D1,T,we,seed=3);tak(Q['s'],W1,T,seed=4)
    for o in sd:orange(r,Q['n'],o,1.75,45)
    for k,L in(('w',ww),('e',we)):
        for o in L:
            for s in(-1,1):orange(r,Q[k],dict(o,u=o['u']+s*.375,w=.72,arc=arch(.72,.45),zs=2.85),1.75,34)
    # الروشان الأوسط
    p=off(Q['n'],-.90);G2='#2f5f4c'
    for i,u in enumerate((-1.14,0,1.14)):
        w=1.02;A=warch(u,w*.80,2.35,.40);panels(p,u-w/2,u+w/2,0,1.45,1,G2,'#3a6f5a',.06);rect(p,u-w/2,u+w/2,1.45,3.05,.004,'wood',G2);pane(p,A,1.62,.012,(1.15,.85,.52));arcframe(off(p,.01),[(u-w*.4,1.60)]+A+[(u+w*.4,1.60),(u-w*.4,1.60)],.06,.05,'wood',G2);p.bar(u,1.6,u,2.75,.035,.045,'wood',OR);[p.bar(u-w*.4,z,u+w*.4,z,.03,.045,'wood',OR) for z in(1.98,2.36)]
        r.A.append((Q['n'].P(u,2.2,-.72),Q['n'].n,.8,1.1,32,(1,.85,.62)))
    for u in(-1.71,-.57,.57,1.71):p.bar(u,0,u,3.2,.15,.13,'wood','#264f40')
    p.bar(-1.75,3.12,1.75,3.12,.16,.14,'wood','#264f40');p.bar(-1.75,1.5,1.75,1.5,.10,.10,'wood','#264f40')
    for u in(-1.95,1.95):rosette(Q['n'],u,3.98,.30,.21)
    q=off(Q['w'],-.20);panels(q,-1.6-.68,-1.6-.01,0,2.35,3,'#235a3f','#2f6b4f');panels(q,-1.6+.01,-1.6+.68,0,2.35,3,'#235a3f','#2f6b4f');lat(Q['w'],warch(-1.6,1.34,3.08,.44),2.42,-.19,'#235a3f')
    stairhall(r,-1,1);bigarch(r)
    # الكنبات البيضاء على ثلاثة جدران
    n,w,e=Q['n'],Q['w'],Q['e'];bench(r,n,-4.35,-1.95,alt='flow');bench(r,off(n,-.30),-1.72,1.72,arms=False);bench(r,n,1.95,4.35,alt='flow');bench(r,w,.1,3.7,alt='flow');bench(r,w,3.95,7.3,alt='flow');bench(r,e,-7.3,-3.95,alt='flow');bench(r,e,-3.7,-.1,alt='flow');bench(r,e,.4,2.9)
    tbl(r,-1.35,.95,2.6,3.9,.50)
    for x,y in((-3.6,6.3),(-2.35,6.55),(-1.1,6.35),(.95,6.4),(2.2,6.55),(3.5,6.3),(-3.75,4.6),(-3.75,2.0),(3.75,4.7),(3.75,3.4),(3.72,1.6),(3.0,2.5)):
        octt(r,x,y,rn.uniform(.95,1.12));k=rn.random();h=.52
        if k<.45:lathe(m,x,y,h,[(.05,0),(.075,.03),(.085,.10),(.07,.09),(0,.08)],'conc','#9a6a44',1,10);[m.poly([(x,y,h+.08),(x+.10*math.cos(a)-.02*math.sin(a),y+.10*math.sin(a)+.02*math.cos(a),h+.19),(x+.15*math.cos(a),y+.15*math.sin(a),h+.22+.05*(i%3)),(x+.10*math.cos(a)+.02*math.sin(a),y+.10*math.sin(a)-.02*math.cos(a),h+.17)],'fabric','#6a7a3a' if i%3 else '#b9a05a') for i,a in enumerate(np.linspace(0,6.1,11))]
        elif k<.8:dalla(m,x,y,h,.8,rn.random()*6);cup(m,x+.12,y+.08,h);cup(m,x+.14,y-.05,h)
        else:bowl(m,x,y,h,1.2,'#c79a35');cup(m,x-.13,y+.08,h)
    dalla(m,-.6,3.3,.506,1.15,.6);dalla(m,-.25,3.45,.506,.9,1.0);bowl(m,.3,3.1,.506,1.6,'#c79a35');[cup(m,-.2+.11*i,3.0,.506) for i in range(4)]
    for u in(-3.6,3.6):
        x,y,_=n.P(u,0,-.28);lathe(m,x,y,.55,[(.13,0),(.17,.10),(.18,.26),(.15,.33),(.12,.31),(0,.29)],'metal','#7a6a52',1,14)
        for i in range(16):a=i*.39+.1;L=rn.uniform(.5,.85);b=.11;P0=Vector((x+.06*math.cos(a),y+.05*math.sin(a),.82));P1=P0+Vector((math.cos(a)*.20,math.sin(a)*.10,L));s=Vector((-math.sin(a),math.cos(a),0))*.030;m.poly([tuple(P0-s*.3),tuple(P1-s-Vector((0,0,.2))),tuple(P1),tuple(P1+s-Vector((0,0,.2))),tuple(P0+s*.3)],'fabric','#c9a878')
    clock(r,Q['w'],.0-.55+.05) if 0 else None
    for q_,u in((w,4.0),(e,-4.0),(n,-2.62),(n,2.62)):
        x,y,_=q_.P(u,0,.12);m.obj(curve([q_.P(u,2.72,.0),q_.P(u,2.78,.10),(x,y,2.62)],.010,3,True,1),'metal','#3a2a1a');m.lathe(x,y,[(0,2.60),(.05,2.56),(.065,2.50)],8,'metal','#3a2a1a');m.lathe(x,y,[(.05,2.50),(.055,2.36),(.04,2.32)],8,'emis','#ffe0a0',g=(3.2,2.3,1.1));m.lathe(x,y,[(.06,2.32),(.05,2.28),(0,2.27)],8,'metal','#3a2a1a');a,b,_=q_.P(u,0,.34);r.L.append((a,b,2.40,16,.06))
    frame(Q['s'],2.9,1.45,.9,.65,GD);frame(Q['s'],-2.9,2.2,.7,.55,'#5a3a22')
    lantern(r,-.2,2.2,3.35,H1-.05,1.35,420);bulb(r,0,-6.9,3.3,H1-.05,55);r.L.append((0,-2.6,3.4,110,.45));r.lamps=[(-.2,2.2,2.6,9),(0,-6.9,3.0,6),(-3.6,5.4,2.4,6),(3.6,5.4,2.4,6),(0,-2.6,2.8,6)];return r
def founder():
    """مجلس المؤسس: كراسي مصدّفة ومكتب وعلم أخضر"""
    r=Room();m=r.m;W,D,H=3.7,4.4,4.7;Q=walls(m,W,D);rn=random.Random(8);plan(m,-W,W,-D,D,0,'plush','#7a141c');plan(m,-W,W,-D,D,H,'plank','#3f8f86',up=-1)
    for a,b in((.30,.09),(.16,.20)):
        for x0,x1,y0,y1 in((-W,-W+a,-D,D),(W-a,W,-D,D),(-W,W,-D,-D+a),(-W,W,D-a,D)):m.box(x0,x1,y0,y1,H-b,H,'wood','#a8702e' if a>.2 else '#23574a')
    wn=[op(u,.95,.60,2.75,arch(.95,.47),.45) for u in(-2.55,0,2.55)];ww=[op(1.7,2.0,.60,2.75,arch(2.0,.75,16),.55),op(-1.7,1.3,.60,2.75,arch(1.3,.6),.45)];we=[op(-1.6,1.15,.60,2.75,arch(1.15,.55),.45),op(1.5,1.15,.60,2.75,arch(1.15,.55),.45)]
    ds=[op(u,1.35,0,2.55,arch(1.35,.60),.25) for u in(-1.9,1.9)]
    wall(Q['n'],W,H,wn);wall(Q['w'],D,H,ww);wall(Q['e'],D,H,we);wall(Q['s'],W,H,ds);T=(1.95,3.15)
    for k,E,L,s in(('n',W,wn,1),('w',D,ww,2),('e',D,we,3),('s',W,ds,4)):tak(Q[k],E,T,L,seed=s)
    for o in(wn[0],wn[2]):orange(r,Q['n'],o,1.75,34)
    orange(r,Q['n'],wn[1],2.95,6)
    for s in(-1,1):orange(r,Q['w'],dict(ww[0],u=1.7+s*.5,w=.96,arc=arch(.96,.62),zs=2.72),1.75,34)
    orange(r,Q['w'],ww[1],1.75,34)
    for o in we:
        orange(r,Q['e'],o,1.75,34);u=o['u']
        for s in(-1,1):p=Q['e'];a,b=sorted((u+s*.62,u+s*1.12));panels(p,a,b,.70,2.95,2,'#2f7f86' if o is we[0] else '#235a3f','#3a939a' if o is we[0] else '#2f6b4f',.04)
    for o in ds:
        u=o['u'];q=off(Q['s'],-.23);[panels(q,*sorted((u+s*.01,u+s*.66)),0,1.95,3,'#235a3f','#2f6b4f') for s in(-1,1)];lat(Q['s'],warch(u,1.29,2.52,.58),2.0,-.22,'#235a3f')
    rosette(Q['s'],0,3.55,.34,.20,'#235a3f')
    # الإطار الكبير فوق المكتب: رسم لبيوت البلد
    frame(Q['n'],0,1.42,1.30,1.75,GD,t=.09);rug(m,-1.75,1.75,-2.35,1.35,'rug2')
    # المكتب
    x0,x1,y0,y1=-.95,.95,2.45,3.25;m.obj(bevbox(x0-.04,x1+.04,y0-.04,y1+.04,.74,.79,.012,1),'wood','#5a2a16')
    for a,b in((x0,x0+.52),(x1-.52,x1)):
        m.box(a,b,y0,y1,.06,.74,'wood','#6a3018');q=Pl(m,((a+b)/2,y0,0),(-1,0),(0,-1));[(q.frame(-.21,.21,.12+k*.205,.30+k*.205,.022,.015,'wood','#4a2010'),m.lathe((a+b)/2,y0-.03,[(0,.19+k*.205),(.018,.21+k*.205),(0,.23+k*.205)],6,'metal',GD)) for k in range(3)]
    m.box(-.43,.43,y0+.08,y0+.11,.45,.74,'wood','#6a3018');r.solid(x0,x1,y0,y1);m.box(-.35,.35,2.62,2.98,.79,.796,'fabric','#23442f');lathe(m,.62,2.85,.79,[(.08,0),(.09,.03),(.04,.06),(.05,.12),(.02,.16)],'metal','#1c1a18',1,12);m.obj(curve([(.50,2.85,.98),(.56,2.85,1.01),(.68,2.85,1.01),(.74,2.85,.98)],.022,3,True,2),'metal','#1c1a18');tlamp(r,-.70,2.95,.79,.85,14,GD);[m.box(.05+.07*i,.10+.07*i,2.98,3.12,.79,1.0,'fabric',c) for i,c in enumerate(('#6a1f1f','#23442f','#3a2a1a'))];bowl(m,.36,2.6,.79,.6,'#c79a35')
    pearl_chair(r,0,3.72,math.pi,1.08)
    for y in(-1.75,-.85,.05,.95):pearl_chair(r,-2.85,y,-math.pi/2+rn.uniform(-.08,.08))
    for y in(-1.4,-.4,.6):pearl_chair(r,2.85,y,math.pi/2+rn.uniform(-.08,.08))
    # خزانة مصدّفة، ومذياع قديم على طاولة، وطربيزات
    m.obj(bevbox(-3.45,-2.35,3.55,4.15,0,.92,.012,1),'pearl','#9a8a6a');q=Pl(m,(-2.9,3.55,0),(-1,0),(0,-1));[q.frame(-.5,.5,.06+k*.28,.30+k*.28,.03,.015,'wood','#3a2418') for k in range(3)];r.solid(-3.45,-2.35,3.55,4.15);vase(m,-3.1,3.85,.92,.8,'#c79a35','metal');dalla(m,-2.65,3.85,.92,.9,2)
    m.box(2.35,3.15,3.45,3.95,0,.62,'pearl','#8a7458');r.solid(2.35,3.15,3.45,3.95);m.obj(bevbox(2.42,3.08,3.50,3.90,.62,1.08,.03,2),'wood','#6a3a1e');q=Pl(m,(2.75,3.50,0),(-1,0),(0,-1));rect(q,-.28,.05,.70,1.02,.008,'latt','#8a6a42');rect(q,.09,.29,.84,1.02,.008,'emis','#e8d090',(.55,.42,.2));[m.obj(curve([q.P(.13+.11*k,.75,0),q.P(.13+.11*k,.75,.035)],.024,1,False,2),'metal',GD) for k in(0,1)]
    for x,y in((1.75,2.25),(-1.95,1.75),(2.75,-2.3)):octt(r,x,y,1.0,True);dalla(m,x,y,.52,.75,1)
    # علم أخضر مسدول
    m.cyl(-1.35,3.95,0,2.75,.016,.016,8,'metal',GD);lathe(m,-1.35,3.95,0,[(.16,0),(.16,.03),(.04,.06),(.03,.10)],'metal',GD,1,14);lathe(m,-1.35,3.95,2.75,[(.02,0),(.035,.04),(0,.10)],'metal',GD,1,8);nu,nv=14,10
    G_=lambda i,j:(lambda u,v:(-1.35+.02+(.10+.34*v)*u,3.95-.05-.035*math.sin(u*15+v*2)*(.4+.6*v),2.68-1.75*v-.16*u*(1-v*.4)))(i/nu,j/nv)
    for i in range(nu):
        for j in range(nv):m.poly([G_(i,j+1),G_(i+1,j+1),G_(i+1,j),G_(i,j)],'fabric','#0f6b3a')
    lantern(r,0,.2,3.15,H-.05,1.05,230,'#8a8478');r.L.append((0,-2.6,3.2,45,.3));r.lamps=[(0,.2,2.5,8),(0,-2.8,2.5,5),(0,3.0,2.4,4)];return r
def logs(m,W,D,H,seed):
    """سقف أخشاب مدوّرة خضراء، وصفّ بني أمام الجدار"""
    rn=random.Random(seed);plan(m,-W,W,-D,D,H,'plank','#5d8a4e',up=-1);y=-D+.2;i=0
    while y<D-.1:
        br=y>D-2.1;c='#7a4526' if br else rn.choice(['#6f9656','#7da262','#668c50']);j=[rn.uniform(-.03,.03) for _ in range(4)];m.obj(curve([(-W,y+j[0],H-.10),(-W*.3,y+j[1],H-.115),(W*.35,y+j[2],H-.10),(W,y+j[3],H-.115)],rn.uniform(.060,.080),3,True,2),'wood',c);y+=.36 if br else .46;i+=1
    n=26
    for s in(-1,1):
        for k in range(round(2*D/.22)):a=-D+k*.22;x=s*W;P=[(x-s*.02,a,H-.34),(x-s*.02,a+.11,H-.44),(x-s*.02,a+.22,H-.34),(x-s*.02,a+.22,H-.12),(x-s*.02,a,H-.12)];quad(m,P,(-s,0,0),'wood','#6f9656')
    for k in range(round(2*W/.22)):
        a=-W+k*.22
        for s in(-1,1):yy=s*D;quad(m,[(a,yy-s*.02,H-.34),(a+.11,yy-s*.02,H-.44),(a+.22,yy-s*.02,H-.34),(a+.22,yy-s*.02,H-.12),(a,yy-s*.02,H-.12)],(0,-s,0),'wood','#6f9656')
    # السرّة المنقوشة في الوسط
    m.lathe(0,.6,[(0,H-.30),(.10,H-.30),(.14,H-.27),(.26,H-.27),(.30,H-.24),(.40,H-.24),(.44,H-.18)],16,'wood','#86ab6c')
    for i in range(8):a=i*math.pi/4;m.lathe(.33*math.cos(a),.6+.33*math.sin(a),[(0,H-.275),(.045,H-.265),(.06,H-.24)],8,'wood','#a9c48c')
def cushions():
    """مجلس الجلسات الأرضية: سقف أخضر وأرفف في كوى مفصّصة وسجادة حمراء"""
    r=Room();m=r.m;W,D,H=3.3,5.6,4.5;Q=walls(m,W,D);rn=random.Random(12);slabs(m,W,D,'#a8623c',(.42,.42),3,'brick',.82,'#6a4a34');logs(m,W,D,H,7)
    nn=[op(u,w,.98,2.55,foil(w,.78),.34) for u,w in((-2.25,1.0),(0,1.12),(2.25,1.0))];nw=[op(4.6,.95,.98,2.55,foil(.95,.78),.30)]
    we=[op(-3.35,1.7,.45,2.75,[(-.85,0),(.85,0)],.85,bk=('wood','#24130b')),op(-.7,1.75,.72,2.55,[(-.875,0),(.875,0)],.75)];ds=[op(0,1.35,0,2.45,[(-.675,0),(.675,0)],.22)];wl='#f2ede2'
    wall(Q['n'],W,H,nn,c=wl);wall(Q['w'],D,H,nw,c=wl);wall(Q['e'],D,H,we,c=wl);wall(Q['s'],W,H,ds,c=wl)
    # تكاليل قصيرة متفرقة كما في الصور
    for q,L in((Q['w'],((-4.6,-3.7,2.0),(-4.9,-3.9,1.1),(-2.8,-1.2,2.75),(-1.9,-1.4,3.25),(.6,1.5,1.55),(1.9,3.2,2.35),(-1,.4,1.0))),(Q['e'],((.4,1.7,2.95),(.6,1.5,1.35),(-2.1,-1.72,1.7),(-2.2,-1.75,3.1),(2.4,3.6,2.2),(3.0,4.4,1.2),(-5.2,-4.4,2.6))),(Q['s'],((-2.7,-1.3,2.1),(1.3,2.5,1.4),(1.2,2.2,2.9)))):
        for a,b,z in L:m.obj(curve([q.P(a,z,.0),q.P(a+(b-a)*.35,z+.03,.02),q.P(a+(b-a)*.7,z-.02,.02),q.P(b,z+.01,0)],.042,4,True,2),'wood','#4a2817')
    for u in(-3.35,-.7):Q['e'].bar(u-1.2,2.86 if u<-2 else 2.66,u+1.2,2.86 if u<-2 else 2.66,.17,.10,'wood','#4a2817')
    Q['e'].bar(-4.3,.40,.3,.40,.09,.05,'wood','#3a2015')
    for u in(-1.12,1.12):p=Q['n'];p.bar(u-.33,1.66,u+.33,1.66,.05,.05,'wood','#3a2015');P=[(-.12,.86),(.12,.86),(.12,1.35),(.17,1.42),(.10,1.48),(.17,1.60),(-.17,1.60),(-.10,1.48),(-.17,1.42),(-.12,1.35)];quad(m,[p.P(u+a,b,.03) for a,b in P],(*p.n,0),'wood','#3a2015')
    # أرفف وتحف
    def shelf(q,o):
        for k,z in enumerate((1.02,1.72,2.42)):
            w=o['w']/2;q.bar(o['u']-w-.05,z-.02,o['u']+w+.05,z-.02,.045,.05,'wood','#4a2817');A=q.P(o['u']-w,0,-o['dp']);B=q.P(o['u']+w,0,0);x0,x1=sorted((A[0],B[0]));y0,y1=sorted((A[1],B[1]));m.box(x0,x1,y0,y1,z-.04,z,'wood','#5a3420')
            it=((shisha,samovar,dalla) if k==2 else (dalla,bowl,vase,bowl) if k==1 else (cup,cup,bowl,dalla,cup));n=1 if k==2 else 3 if k==1 else 4
            for i in range(n):
                x,y,_=q.P(o['u']+(0 if n==1 else (i/(n-1)-.5)*o['w']*.72),0,-o['dp']*.45);f=rn.choice(it)
                if f is cup:cup(m,x,y,z,'#d8c8a8')
                elif f is vase:vase(m,x,y,z,.8,rn.choice(['#8a4a2e','#3a4a3a','#b3743f']))
                elif f is dalla:dalla(m,x,y,z,1.0 if n>1 else 1.25,rn.random()*6,rn.choice(['#c79a35','#8a6a3a','#a87a3a']))
                elif f is bowl:bowl(m,x,y,z,1.1,rn.choice(['#8a4a2a','#3a2a20','#a87a3a']))
                else:f(m,x,y,z,1.05)
    for o in nn:shelf(Q['n'],o)
    shelf(Q['w'],nw[0])
    # مفارش ملوّنة مطوية في الكوّة
    for k,c in enumerate(('#2a5aa8','#c04a6a','#3a6ab8','#7a4aa0','#2f7a9a')):x,y,_=Q['e'].P(-.7+rn.uniform(-.03,.03),0,-.34);pil(m,x,y,.72+.11+k*.215,.66,1.45,.225,rn.uniform(-.04,.04),0,'blom',c,.09,3)
    q=off(Q['e'],-.84);dbl(q,-3.35,1.5,2.2,'#3a2015','#4a2a1a',3);[q.bar(-4.2+.0,z,-2.5,z,.01,.01,'wood','#3a2015') for z in()]
    # الجلسة
    floorseat(r,Q['n'],-2.3,3.2);floorseat(r,Q['w'],-.6,5.5);n_=Q['n'];w_=Q['w']
    for x,y,a in((-1.7,4.85,0),(.4,4.9,.1),(-1.75,4.65,math.pi/2),(-2.55,2.6,math.pi/2),(-2.5,.9,math.pi/2),(2.75,4.95,0)):bolster(m,x,y,.53,.14,.72,a,'flor','#5a5a3c')
    bolster(m,-2.5,.55,.53,.14,.66,math.pi/2,'flor','#5a5a3c','#ece6d8');bolster(m,-2.55,2.95,.53,.14,.66,math.pi/2,'flor','#5a5a3c','#ece6d8');rug(m,-1.9,2.5,-4.3,4.4,'rug0')
    for x,y,s in((.35,2.6,1),(.35,1.75,.85),(2.2,4.0,.7)):
        a,b=.42*s,.30*s;m.obj(bevbox(x-a,x+a,y-b,y+b,.24,.29,.01,1),'wood','#b98a4a');[m.lathe(x+p*(a-.05),y+q*(b-.05),[(.02,0),(.035,.05),(.02,.10),(.035,.24)],6,'wood','#a8783a') for p in(-1,1) for q in(-1,1)];r.solid(x-a,x+a,y-b,y+b);plan(m,x-a+.06,x+a-.06,y-b+.05,y+b-.05,.292,'pearl','#8a7458');[cup(m,x-.18*s+.12*i*s,y+.04,.293) for i in range(4)]
        if s==1:dalla(m,x+.2,y-.1,.293,.8,1)
    # مقاعد خشب وعليها حقيبة وعلبة قديمة
    x0=2.55
    for y in(-2.9,-1.7):m.obj(bevbox(x0,x0+.6,y,y+1.05,.40,.46,.012,1),'wood','#a8683a');[m.box(x0+a,x0+a+.06,y+b,y+b+.06,0,.40,'wood','#96582e') for a in(.03,.51) for b in(.04,.95)];r.solid(x0,x0+.6,y,y+1.05)
    m.obj(bevbox(x0+.08,x0+.50,-2.75,-2.05,.46,.68,.04,2),'fabric','#5a4a2a');m.obj(curve([(x0+.08,-2.5,.58),(x0+.03,-2.4,.60),(x0+.08,-2.3,.58)],.012,3,True,1),'metal',GD);m.lathe(x0+.30,-1.15,[(.20,.46),(.21,.62),(.215,.625),(.20,.66),(0,.68)],20,'conc','#e4dcae')
    # كرسي مصدّف وساعة حائط ولوحات
    pearl_chair(r,2.75,2.55,math.pi/2+.5,.95);q=Q['w'];frame(q,-1.0,1.35,.62,1.0,'#2a1a10','wood',.09,'#3a2618');n=20;p=off(q,.02)
    for k in range(n):a,b=[t*2*math.pi/n for t in(k,k+1)];quad(m,[p.P(-1.0,1.92,.012),p.P(-1.0+.21*math.cos(a),1.92+.21*math.sin(a),.012),p.P(-1.0+.21*math.cos(b),1.92+.21*math.sin(b),.012)],(*q.n,0),'conc','#e8dcc0')
    p.bar(-1,1.92,-.93,2.04,.014,.02,'wood','#150c08');p.bar(-1,1.92,-1.12,1.97,.010,.022,'wood','#150c08');frame(Q['n'],-1.12,1.98,.42,.42,'#5a3420');frame(Q['w'],-3.2,1.45,.55,.75,'#7a4a2a');frame(Q['e'],1.1,1.75,.5,.7,'#7a4a2a')
    q=off(Q['s'],-.20);dbl(q,0,1.25,2.3,'#4a2a1a','#5a3420',3,'#3a2015')
    for x,y in((-.95,-1.8),(1.0,-1.8),(0,3.7),(-1.9,3.9),(1.9,3.9)):bulb(r,x,y,2.95 if y<0 else 2.75,H-.12,46 if y<0 else 30)
    r.lamps=[(0,-1.8,2.6,7),(0,3.5,2.5,7),(0,1.0,2.6,5)];return r
def coral():
    """قاعة الحجر: حجر منقبي مكشوف فوق وجلسات إيكات"""
    r=Room();m=r.m;W,D,H=3.6,5.4,5.6;Q=walls(m,W,D);rn=random.Random(15);slabs(m,W,D,'#d8cbb4',(1.2,1.2),5,'conc',.94,'#a89a84');plan(m,-W,W,-D,D,H,'wood','#4a2c1c',up=-1)
    for i in range(9):y=-D+.6+i*1.2;m.obj(bevbox(-W,W,y-.11,y+.11,H-.26,H-.01,.015,1),'wood','#40241a')
    HB=2.95;nn=[op(u,1.0,1.05,1.95,point(1.0,.62),.16) for u in(-2.1,0,2.1)];ds=[op(0,1.4,0,2.45,[(-.7,0),(.7,0)],.22)]
    for k,E,L in(('n',W,nn),('w',D,[]),('e',D,[]),('s',W,ds)):
        q=Q[k];wall(q,E,HB,L,c='#ece4d6');z=HB;j=0
        while z<H-.02:
            h=min(rn.uniform(.24,.34),H-z);u=-E
            while u<E-.01:
                w=min(rn.uniform(.28,.62),E-u);w=E-u if E-u-w<.15 else w;o=rn.uniform(0,.045);c=rn.choice(['#c9a878','#b99566','#d6b88a','#a9855a','#c4a070']);p=off(q,o);rect(p,u+.008,u+w-.008,z+.008,z+h-.008,0,'stone',c)
                for a,b in(((u+.008,z+.008),(u+w-.008,z+.008)),((u+.008,z+h-.008),(u+w-.008,z+h-.008)),((u+.008,z+.008),(u+.008,z+h-.008)),((u+w-.008,z+.008),(u+w-.008,z+h-.008))):quad(m,[p.P(*a),p.P(*b),q.P(*b,-.012),q.P(*a,-.012)],(q.u[0]*((a[0]+b[0])/2-u-w/2)+q.n[0]*.01,q.u[1]*((a[0]+b[0])/2-u-w/2)+q.n[1]*.01,(a[1]+b[1])/2-z-h/2),'stone',c)
                u+=w
            z+=h
        rect(q,-E,E,HB,H,-.012,'stone','#6a5236')
    for q,L in((Q['w'],((-4.9,-3.8,2.3),(-3.0,-1.9,2.05),(-.6,.5,2.45),(1.2,2.4,2.1),(3.2,4.4,2.35),(-1.5,-.7,1.4),(2.0,2.8,1.45))),(Q['e'],((-4.6,-3.3,2.35),(-2.4,-1.2,2.6),(-.8,.6,2.1),(1.5,2.6,2.45),(3.4,4.8,2.2),(-3.2,-2.5,1.4),(.8,1.7,1.45))),(Q['n'],((-3.5,-2.7,1.6),(-1.5,-.6,1.6),(.6,1.5,1.6),(2.7,3.5,1.6),(-1.4,-.7,2.3),(.7,1.4,2.3))),(Q['s'],((-3.2,-1.2,2.2),(1.2,3.0,2.0),(-2.9,-1.6,1.3)))):
        for a,b,z in L:q.bar(a,z,b,z,.075,.035,'wood','#33190e')
    # نوافذ صغيرة داكنة عالية
    for u in(-.45,1.35):q=Q['n'];rect(off(q,.05),u-.22,u+.22,3.75,4.55,.0,'wood','#120a06');off(q,.05).frame(u-.22,u+.22,3.75,4.55,.07,.05,'wood','#33190e');off(q,.05).bar(u,3.75,u,4.55,.03,.03,'wood','#33190e')
    for u in(-2.1,0,2.1):frame(off(Q['n'],-.15),u,1.35,.52,.62,'#4a2817')
    for q,L in((Q['w'],((-1.0,1.6),(2.9,1.55))),(Q['e'],((-2.9,1.6),(1.0,1.65)))):
        for u,z in L:frame(q,u,z,.46,.72,'#4a2817')
    q=Q['w'];x,y,_=q.P(3.95,0,.03);n=16;p=off(q,.02)
    # الجلسات
    for q,a,b in((Q['w'],-2.4,4.35),(Q['e'],-4.35,2.4)):floorseat(r,q,a,b,'ikat',.86,.46,c='#4a6a60')
    floorseat(r,Q['n'],-2.45,2.45,'ikat',.86,.46,c='#4a6a60')
    for s in(-1,1):
        for y in(-1.7,.1,1.9,3.6):bolster(m,s*(W-.55),y,.60,.14,.62,0,'fabric','#12332d','#dccfae')
    m.obj(bevbox(-.48,.48,.9,1.9,.08,.50,.08,3),'ikat','#4a6a60');m.box(-.42,.42,.96,1.84,0,.08,'wood','#231209');r.solid(-.48,.48,.9,1.9);rug(m,-1.75,1.75,-2.6,3.9,'rug1')
    for x,y in((-2.25,-2.2),(-2.2,-.6),(-2.2,1.2),(-2.2,2.9),(2.25,-2.2),(2.2,-.6),(2.2,1.2),(2.2,2.9),(-1.2,3.9),(1.2,3.9)):
        m.lathe(x,y,[(.24,.54),(.25,.56),(.25,.585),(0,.585)],16,'wood','#3a1f12');[m.obj(curve([(x+.10*math.cos(a),y+.10*math.sin(a),.55),(x+.20*math.cos(a),y+.20*math.sin(a),0)],.017,1,False,1),'wood','#3a1f12') for a in(.4,2.5,4.6)];r.solid(x-.2,x+.2,y-.2,y+.2);dalla(m,x,y,.585,1.05,rn.random()*6,'#a87a3a');cup(m,x+.14,y+.05,.585)
    # خزانتان زجاجيتان وعليهما دلال
    for s in(-1,1):
        x0,x1=sorted((s*2.62,s*3.35));m.box(x0,x1,4.6,5.2,0,.12,'wood','#33190e');m.box(x0,x1,4.6,5.2,1.55,1.66,'wood','#33190e');[m.box(a-.025,a+.025,b-.025,b+.025,.12,1.55,'wood','#33190e') for a in(x0+.03,x1-.03) for b in(4.63,5.17)];rect(Pl(m,((x0+x1)/2,5.17,0),(1,0),(0,-1)),-.34,.34,.12,1.55,0,'wood','#5a3a22');r.solid(x0,x1,4.6,5.2);cx=(x0+x1)/2
        for z in(.12,.62,1.10):m.box(x0+.03,x1-.03,4.65,5.15,z,z+.02,'wood','#4a2817');dalla(m,cx-.15,4.9,z+.02,.9,1,'#a87a3a');vase(m,cx+.16,4.9,z+.02,.7,'#b3743f')
        dalla(m,cx,4.9,1.66,1.5,2,'#b98a3a')
    q=off(Q['s'],-.20);dbl(q,0,1.3,2.3,'#33190e','#4a2817',3,'#33190e')
    ringl(r,0,1.2,3.5,H-.26,330)
    for x,y in((-1.3,-2.4),(1.3,-2.4),(-1.2,3.7),(1.2,3.7)):bulb(r,x,y,3.35,H-.26,70)
    r.lamps=[(0,1.2,2.8,9),(0,-2.6,2.7,6),(0,4.0,2.6,5)];return r
# ---- الخبز
def grid(F,maxe):
    """يقسم الرباعيات الكبيرة شبكة منتظمة، فلا يترك تقسيم الأضلاع مثلثات مقلوبة"""
    G=[]
    for f in F:
        P=f[0]
        if len(P)!=4:G.append(f);continue
        p=np.array(P);L=np.linalg.norm(np.roll(p,-1,0)-p,axis=1);nu,nv=math.ceil(max(L[0],L[2])/maxe-1e-6),math.ceil(max(L[1],L[3])/maxe-1e-6)
        if nu<2 and nv<2:G.append(f);continue
        nu,nv=max(1,nu),max(1,nv);g=np.array(f[3],float);u=np.array(f[4],float) if f[4] else None;bl=lambda q,a,b:(q[0]*(1-a)+q[1]*a)*(1-b)+(q[3]*(1-a)+q[2]*a)*b
        for i in range(nu):
            for j in range(nv):
                C=[(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)];G.append(([tuple(bl(p,*c)) for c in C],f[1],f[2],[tuple(bl(g,*c)) for c in C],None if u is None else [tuple(bl(u,*c)) for c in C]))
    return G
def cook(r,maxe=.42,smp=220,ex=1.0):
    m=r.m;m.F=grid(m.F,maxe);bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
    for d in(bpy.data.meshes,bpy.data.lights,bpy.data.materials,bpy.data.curves):
        for x in list(d):d.remove(x)
    me=bpy.data.meshes.new('m');V=[];Fs=[]
    for P,*_ in m.F:b_=len(V);V+=P;Fs.append(list(range(b_,b_+len(P))))
    me.from_pydata(V,[],Fs);n=len(m.F);me.attributes.new('fid','INT','FACE').data.foreach_set('value',np.arange(n,dtype='i4'));me.attributes.new('gl','FLOAT_VECTOR','CORNER').data.foreach_set('vector',np.array([v for f in m.F for q in f[3] for v in q],'f4'))
    me.attributes.new('uvx','FLOAT_VECTOR','CORNER').data.foreach_set('vector',np.array([v for f in m.F for q in(f[4] or [(-9,-9)]*len(f[0])) for v in(*q,0)],'f4'))
    ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);bm=bmesh.new();bm.from_mesh(me)
    for _ in range(6):
        es=[e for e in bm.edges if e.calc_length()>maxe]
        if not es:break
        bmesh.ops.subdivide_edges(bm,edges=es,cuts=1,use_grid_fill=True)
    bmesh.ops.triangulate(bm,faces=bm.faces);bm.to_mesh(me);bm.free();nl=len(me.loops)
    fid=np.empty(len(me.polygons),'i4');me.attributes['fid'].data.foreach_get('value',fid);fid=np.repeat(fid,3);alb=np.array([f[2] for f in m.F],'f4')[fid]
    a=me.color_attributes.new('alb','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.concatenate([np.clip(alb,.01,.85),np.ones((nl,1),'f4')],1).ravel());ca=me.color_attributes.new('ao','FLOAT_COLOR','CORNER');me.color_attributes.active_color=ca
    mt=bpy.data.materials.new('x');mt.use_nodes=True;nt=mt.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');df=nt.nodes.new('ShaderNodeBsdfDiffuse');at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='alb';nt.links.new(at.outputs[0],df.inputs[0]);nt.links.new(df.outputs[0],o.inputs[0]);me.materials.append(mt)
    if 'clear' in MATS:
        t2=bpy.data.materials.new('t');t2.use_nodes=True;n2=t2.node_tree;n2.nodes.clear();o2=n2.nodes.new('ShaderNodeOutputMaterial');tb=n2.nodes.new('ShaderNodeBsdfTransparent');n2.links.new(tb.outputs[0],o2.inputs[0]);me.materials.append(t2);me.polygons.foreach_set('material_index',(np.array([f[1] for f in m.F])[fid[::3]]==MATS.index('clear')).astype('i4'))
    for x,y,z,I,rad in r.L:l=bpy.data.lights.new('p','POINT');l.energy=I;l.color=(1,.80,.55);l.shadow_soft_size=rad;q=bpy.data.objects.new('p',l);q.location=(x,y,z);bpy.context.collection.objects.link(q)
    for p,nn,w,h,I,c in r.A:l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=I;l.color=c;q=bpy.data.objects.new('a',l);q.location=p;q.rotation_mode='QUATERNION';q.rotation_quaternion=Vector((*nn,0)[:3]).to_track_quat('-Z','Z');bpy.context.collection.objects.link(q)
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=smp;sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=5
    if not sc.world:sc.world=bpy.data.worlds.new('w')
    sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[1].default_value=0
    b_=sc.render.bake;b_.target='VERTEX_COLORS';b_.use_pass_color=False;b_.use_pass_direct=b_.use_pass_indirect=True;bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
    get=lambda at,k,w:(lambda x:(at.data.foreach_get(k,x),x.reshape(-1,w))[1])(np.empty(nl*w,'f4'));E=get(me.color_attributes['ao'],'color',4)[:,:3];gl=get(me.attributes['gl'],'vector',3);ux=get(me.attributes['uvx'],'vector',3)[:,:2]
    vi=np.empty(nl,'i4');me.loops.foreach_get('vertex_index',vi);co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi];nr=np.empty(len(me.polygons)*3,'f4');me.polygons.foreach_get('normal',nr);nr=np.repeat(nr.reshape(-1,3),3,0)
    mat=np.array([f[1] for f in m.F])[fid];d=smooth(dict(co=co,n=nr,ao=np.ones(nl,'f4'),gl=gl,fid=fid,mat=mat,col=alb.copy()),35)
    # تنعيم الضجيج: متوسط الزوايا المتطابقة ثم جيرانها في المثلثات
    key=np.concatenate([np.round(co*400),np.round(d['n']*4)],1).astype(np.int64);_,iv=np.unique(key,axis=0,return_inverse=True);iv=iv.ravel();N=iv.max()+1;cn=np.bincount(iv,minlength=N)[:,None];av=lambda X:np.stack([np.bincount(iv,X[:,k],minlength=N) for k in range(3)],1)/cn;U=av(np.clip(E,0,np.percentile(E,99.7)))
    for _ in range(2):
        T=U[iv].reshape(-1,3,3);U=U*.5+av(np.repeat(T.mean(1),3,0))*.5
    E=U[iv];L=E.mean(1);wl=np.isin(mat,[MATS.index(k) for k in BASE]);md=np.median(L[wl]);E=E/md*.80*ex;k=1-np.exp(-(E+.085)*1.15);pat=np.isin(mat,[MATS.index(p) for p in PAT if p not in TINT]);col=np.where(pat[:,None],1.,d['col']);d['col']=np.clip(col*k,0,1)
    d['ux']=ux;return d
def packu(d):
    """مثل pack مع إحداثيات خامة صريحة للسجاد واللوحات (×100)"""
    keep=core.np.stack;P=None;ux=d['ux'];co=d['co'];n=np.abs(d['n']).argmax(1);uv=np.where((n==2)[:,None],co[:,:2],np.stack([np.where(n==1,co[:,0],co[:,1]),co[:,2]],1));s=ux[:,0]>-5;uv=np.where(s[:,None],ux*100,uv)
    Q=np.stack([co[:,0],co[:,2],-co[:,1]],1);N=d['n'];N=np.stack([N[:,0],N[:,2],-N[:,1]],1);lo,hi=Q.min(0),Q.max(0);col=np.sqrt(np.clip(d['col'],0,1));gl=np.sqrt(np.clip(d['gl']/4,0,1));out=dict(lo=[round(float(x),3) for x in lo],hi=[round(float(x),3) for x in hi],g=[])
    for m in np.unique(d['mat']):
        i=np.flatnonzero(d['mat']==m);raw=np.concatenate([np.round((Q[i]-lo)/(hi-lo)*65535),np.round(N[i]*31)*4,np.round(col[i]*127)*2,np.round(gl[i]*255),np.round(uv[i]*128)],1).astype(np.int64);raw[:,3:6]=np.clip(raw[:,3:6],-127,127);u,inv=np.unique(raw,axis=0,return_inverse=True);inv=inv.ravel()
        out['g'].append(dict(m=MATS[m],p=b(u[:,:3].astype('<u2')),n=b(u[:,3:6].astype('i1')),c=b(u[:,6:9].astype('u1')),e=b(u[:,9:12].astype('u1')) if u[:,9:12].any() else 0,u=b(u[:,12:14].astype('<i2')),i=b(inv.astype('<u4' if len(u)>65535 else '<u2')),w=int(len(u)>65535)))
    return out
RM=dict(nasif=lobby,nasif1=red,nasif3=founder,nasif4=cushions,nasif5=coral)
if __name__=='__main__':
    J=json.load(open(OUT)) if os.path.exists(OUT) else {};A=[a for a in sys.argv[1:] if a in RM] or list(RM);fast='--fast' in sys.argv
    for k in A:t=time.time();r=RM[k]();d=cook(r,smp=24 if fast else 220);P=packu(d);P['solids']=r.S;P['lamps']=[list(map(float,l)) for l in r.lamps];J[k]=P;print(k,len(d['co'])//3,'مثلثًا',round(time.time()-t),'ث',flush=True)
    json.dump({k:J[k] for k in RM if k in J},open(OUT,'w'),separators=(',',':'))
