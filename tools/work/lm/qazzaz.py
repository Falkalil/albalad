from core import *
from kiosk import Pl,bottle
from mahmal import edges,tint,glass,granite,GR,GL,DK,uband
import random
CR='#e6dccb';TR_='#f0e8da';SH='#c9bca6';OX,OY=-470,-130
def rect(m,q,u0,u1,z0,z1,o,mat,c,g=(0,0,0)):m.poly([q.P(u0,z0,o),q.P(u1,z0,o),q.P(u1,z1,o),q.P(u0,z1,o)],mat,c,g)
def off(q,d):return Pl(q.m,q.P(0,0,d),q.u,q.n)
def pil(m,q,u,z0,z1,w=.66,h=.24,fl=5):
    """عمود محزز بقاعدة وتاج"""
    q.bar(u,z0,u,z1,w,h*.55,'conc',TR_);e=off(q,h*.55)
    for i in range(fl):e.bar(u-w*.36+i*w*.72/(fl-1),z0+.35,u-w*.36+i*w*.18,z1-.35,w*.10,h*.45,'conc',TR_)
    for a,b,k,p in((z0,z0+.30,1.22,1.15),(z1-.30,z1,1.25,1.2),(z1-.42,z1-.32,1.08,1.05)):q.bar(u,a,u,b,w*k,h*p,'conc',TR_)
def corn(m,q,L,z,h,p,den=True,lit=False):
    """كورنيش متدرج بأسنان"""
    for a,b,k in((0,.22,.35),(.62,.80,.72),(.80,1,1)):q.bar(-L/2-p*k,z+h*(a+b)/2,L/2+p*k,z+h*(a+b)/2,h*(b-a),p*k,'conc',TR_)
    rect(m,q,-L/2,L/2,z,z+h,.02,'conc',SH)
    if den:
        n=round(L/.34)
        for i in range(n):u=-L/2+L*(i+.5)/n;q.bar(u,z+h*.30,u,z+h*.60,.17,p*.55,'conc',TR_)
    m.poly([q.P(-L/2-p,z+h,p),q.P(L/2+p,z+h,p),q.P(L/2,z+h,0),q.P(-L/2,z+h,0)],'conc','#d9cfbd')
    if lit:e=off(q,p);e.bar(-L/2-p,z+h-.04,L/2+p,z+h-.04,.05,.03,'emis','#ffe2a8');[m.F.__setitem__(-k,(*m.F[-k][:3],[(4,3,1.4)]*4,None)) for k in range(1,6)]
def urn(m,q,u,z,s=1.0):
    x,y,_=q.P(u,0,.02);pr=[(.05,0),(.20,.05),(.10,.16),(.10,.24),(.34,.42),(.46,.72),(.50,.98),(.56,1.02),(.56,1.10)];m.lathe(x,y,[(a*s,z+b*s) for a,b in pr],16,'conc','#cfc3ae',rib=.10)
    m.lathe(x,y,[(.52*s,z+1.10*s),(.60*s,z+1.4*s),(.56*s,z+1.75*s),(.40*s,z+2.05*s),(.18*s,z+2.22*s),(0,z+2.26*s)],16,'conc','#dacfbc',rib=.14)
    e=off(q,.0);e.bar(u,z-.32*s,u,z-.02,.62*s,.42*s,'conc',TR_);e.bar(u,z-.50*s,u,z-.32*s,.34*s,.26*s,'conc',SH)
def goods(m,q,u0,u1,o,r,z=(.95,1.65,2.35)):
    for zz in z:
        q2=off(q,o);q2.bar(u0+.05,zz,u1-.05,zz,.035,.30,'glass','#cfe3e6');u=u0+.22
        while u<u1-.2:x,y,_=q.P(u,0,o+.16);bottle(m,x,y,zz+.02,r.choice(['#d9a63c','#b9d3dc','#e7b7c0','#8c5a2b','#d8c7e0','#7fae9a','#f0dca0']),r.uniform(.18,.32),r.uniform(.035,.06),r.choice(['#d8b04a','#e9e9e4','#2a2422']));u+=r.uniform(.24,.38)
def arch(m,q,u,w,Z,r_,rnd,zs=3.25,sign=True):
    """خانة عقد: فتحة عميقة مضيئة فيها رفوف عطور"""
    N=16;p=[(u+r_*math.cos(math.pi*i/N),zs+r_*math.sin(math.pi*i/N)) for i in range(N+1)]
    rect(m,q,u+r_,u+w/2,0,zs,0,'conc',CR);rect(m,q,u-w/2,u-r_,0,zs,0,'conc',CR)
    rect(m,q,u+r_,u+w/2,zs,Z,0,'conc',CR);rect(m,q,u-w/2,u-r_,zs,Z,0,'conc',CR)
    for a,b in zip(p,p[1:]):m.poly([q.P(b[0],b[1]),q.P(a[0],a[1]),q.P(a[0],Z),q.P(b[0],Z)],'conc',CR)
    D=-1.1;S=[(u+r_,.35)]+p+[(u-r_,.35)]
    for a,b in zip(S,S[1:]):m.poly([q.P(*a,0),q.P(*b,0),q.P(*b,D),q.P(*a,D)],'conc','#efe6d6',(.35,.28,.18))
    m.poly([q.P(a,b,D) for a,b in S],'conc','#f3ead6',(1.0,.80,.50));rect(m,q,u-r_,u+r_,0,.35,0,'conc',SH);m.poly([q.P(u-r_,.35,0),q.P(u+r_,.35,0),q.P(u+r_,.35,D),q.P(u-r_,.35,D)],'conc','#efe6d6')
    goods(m,q,u-r_+.05,u+r_-.05,D+.05,rnd)
    if sign:q.bar(u-r_,zs+.02,u+r_,zs+.02,.44,.05,'conc','#1d1f22');m.poly([q.P(a,b,-.05) for a,b in p],'glass','#26343c',(.10,.09,.07))
    e=q
    for a,b in zip(p,p[1:]):
        o=1+.16/r_;A,B=((a[0]-u)*o+u,(a[1]-zs)*o+zs),((b[0]-u)*o+u,(b[1]-zs)*o+zs);e.bar(*A,*B,.24,.12,'conc',TR_)
        o=1+.02/r_;A,B=((a[0]-u)*o+u,(a[1]-zs)*o+zs),((b[0]-u)*o+u,(b[1]-zs)*o+zs);m.poly([q.P(*A,.14),q.P(A[0]*1,A[1]+.05,.14),q.P(B[0],B[1]+.05,.14),q.P(*B,.14)][::-1],'emis','#fff2d6',(4,3.5,2.6))
    for s in(-1,1):q.bar(u+s*(r_+.14),0,u+s*(r_+.14),zs-.12,.24,.10,'conc',TR_);q.bar(u+s*(r_+.14),zs-.06,u+s*(r_+.14),zs+.06,.34,.16,'conc',TR_)
def upper(m,q,L,n,z0,H,r,win=False,urns=True,L_ok=True):
    w=L/n
    for i in range(n):
        u=-L/2+(i+.5)*w;k=max(1,round((H-z0)/3.9));dz=(H-z0)/k
        for j in range(k):rect(m,q,u-w/2,u+w/2,z0+j*dz,z0+(j+1)*dz,0,'conc',tint(CR,r.uniform(.965,1.02)))
        if win and L_ok and (i%2==0 or win==2):
            for j in range(int((H-z0-2.6)/3.75)):
                z=z0+2.1+j*3.75;lit=r.random()<.3;rect(m,q,u-.62,u+.62,z,z+1.95,.03,'glass','#25333c',(1.1,.8,.45) if lit else (.05,.06,.08));q.frame(u-.70,u+.70,z-.02,z+1.98,.17,.13,'conc',TR_);q.bar(u,z,u,z+1.95,.07,.07,'conc',TR_);q.bar(u-.62,z+1.2,u+.62,z+1.2,.06,.07,'conc',TR_);q.bar(u-1.0,z+2.24,u+1.0,z+2.24,.18,.30,'conc',TR_);q.bar(u-.86,z-.16,u+.86,z-.16,.13,.42,'conc',TR_)
                e=off(q,.38);e.bar(u-.8,z+.50,u+.8,z+.50,.04,.03,'metal','#1d1b1a')
                for t in range(9):e.bar(u-.76+t*.19,z-.08,u-.76+t*.19,z+.5,.025,.02,'metal','#1d1b1a')
        elif urns:urn(m,q,u,z0+1.0,.95)
    for i in range(n+1):
        for d in(-.42,.42):
            x=-L/2+i*w+d
            if abs(x)<L/2-.2:pil(m,q,x,z0+.05,H-.1,.52,.20,3 if win else 4)
def store():
    m=M();r=random.Random(21);T=6.9;Z=5.55;P=[(-24,-31),(14,-31),(14,-4.6),(9.4,0),(-24,0)];H=22.0
    for k,(q,L) in enumerate(edges(P)):
        q.o=(q.o[0]-q.n[0]*.12,q.o[1]-q.n[1]*.12,0);q.m=m
        if k==2:continue
        n=max(2,round(L/4.7));w=L/n
        for i in range(n):
            u=-L/2+(i+.5)*w
            if k in(1,3):arch(m,q,u,w,Z,1.52,r)
            else:rect(m,q,u-w/2,u+w/2,0,Z,0,'conc',CR)
        for i in range(n+1):
            x=max(-L/2+.36,min(L/2-.36,-L/2+i*w));pil(m,q,x,0,Z,.62,.30)
        corn(m,q,L,Z,1.3,.75,True,k in(1,3));upper(m,q,L,n,T,H,r);corn(m,q,L,H,1.5,.9,False)
    # الركن المشطوف والمدخل
    q,L=[(a,b) for a,b in edges(P)][2];q.m=m;q.o=(q.o[0]-q.n[0]*.12,q.o[1]-q.n[1]*.12,0)
    D=1.75
    for s in(-1,1):a,b=sorted((s*L/2,s*D));rect(m,q,a,b,0,Z,0,'conc',CR)
    rect(m,q,-D,D,4.55,Z,0,'conc',CR);B=-3.2;fl='#e9dfc8'
    for a,b in(((-D,0),(-D,4.55)),((D,4.55),(D,0))):m.poly([q.P(*a,0),q.P(*a,B),q.P(*b,B),q.P(*b,0)],'conc',fl,(.8,.62,.36));m.poly([q.P(*b,0),q.P(*b,B),q.P(*a,B),q.P(*a,0)],'conc',fl,(.8,.62,.36))
    rect(m,q,-D,D,.36,4.55,B,'conc','#f6e4b8',(1.6,1.2,.62));m.poly([q.P(-D,.36,0),q.P(D,.36,0),q.P(D,.36,B),q.P(-D,.36,B)],'stone','#d9cdb4');m.poly([q.P(-D,4.55,B),q.P(D,4.55,B),q.P(D,4.55,0),q.P(-D,4.55,0)],'conc','#fff6e0',(1.6,1.3,.8))
    goods(m,q,-1.6,-.5,B+.05,r,(1.0,1.6,2.2,2.8));goods(m,q,.5,1.6,B+.05,r,(1.0,1.6,2.2,2.8))
    x,y,_=q.P(0,0,-1.6);m.lathe(x,y,[(.05,4.5),(.05,4.1),(.55,3.95),(.62,3.8),(.3,3.55),(0,3.5)],14,'emis','#fff0c8',g=(4,3.3,2.0))
    for s in(-1,1):pil(m,q,s*(D+.28),.36,4.5,.42,.34);pil(m,q,s*(L/2-.42),0,Z,.66,.32)
    q.bar(-D,4.1,D,4.1,.62,.16,'conc','#1b1d20')
    # مظلة نصف قبة قماش
    N=14;K=6;R=D+.35
    for i in range(N):
        for j in range(K):
            f=lambda a,b:q.P(-R*math.cos(math.pi*a/N)*math.cos(math.pi/2*b/K),4.62+1.35*math.sin(math.pi/2*b/K),.05+1.35*math.sin(math.pi*a/N)*math.cos(math.pi/2*b/K));F=[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)];F=F if j<K-1 else F[:3];c=tint('#8c3b2e',1.05 if i%2 else .92);m.poly(F,'fabric',c);m.poly(F[::-1],'fabric',c)
        g=lambda a,z:q.P(-R*math.cos(math.pi*a/N),z,.05+1.35*math.sin(math.pi*a/N));F=[g(i,4.36),g(i+1,4.36),g(i+1,4.62),g(i,4.62)];m.poly(F,'fabric','#7c3227');m.poly(F[::-1],'fabric','#7c3227')
    for k,(rr,z0,z1) in enumerate(((2.55,0,.12),(2.2,.12,.24),(1.85,.24,.36))):
        c=[q.P(-rr*math.cos(math.pi*i/12),z1,rr*.62*math.sin(math.pi*i/12)) for i in range(13)];m.poly(c,'stone','#e8ddc8') if False else m.poly(c[::-1],'stone','#e8ddc8') if (c[1][0]-c[0][0])*(c[6][1]-c[0][1])-(c[1][1]-c[0][1])*(c[6][0]-c[0][0])<0 else m.poly(c,'stone','#e8ddc8')
        for a,b in zip(c,c[1:]):F=[(a[0],a[1],z0),(b[0],b[1],z0),b,a];m.poly(F,'stone','#cdbfa6');m.poly(F[::-1],'stone','#cdbfa6')
    corn(m,q,L,Z,1.3,.75,True,True)
    k=4
    for j in range(k):rect(m,q,-L/2,L/2,T+(H-T)*j/k,T+(H-T)*(j+1)/k,0,'conc',tint(CR,r.uniform(.97,1.01)))
    urn(m,q,0,T+.9,1.1)
    for s in(-1,1):pil(m,q,s*(L/2-1.05),T+.05,H-.1,.6,.22);pil(m,q,s*(L/2-.30),T+.05,H-.1,.5,.20)
    corn(m,q,L,H,1.5,.9,False);m.poly([(x,y,H+1.1) for x,y in P],'conc','#b9ae9b')
    for x,y in((-14,-20),(0,-12)):m.box(x-2,x+2,y-1.5,y+1.5,H+1.1,H+3.2,'conc','#c9bfae')
    # الجزء ذو الشبابيك، بعرض 11.1 م حتى جدار عمارة بقشان (bugshan.py)، وينتهي عند طابقها السابع كما في صورة فهد
    P=[(x-OX,y-OY) for x,y in((-498.2,-164.2),(-495.9,-132.3),(-506.97,-131.53),(-509.2,-163.45))];H=31.2
    for k,(q,L) in enumerate(edges(P)):
        q.m=m;q.o=(q.o[0]-q.n[0]*.12,q.o[1]-q.n[1]*.12,0);n=round(L/4.7);w=L/n
        for i in range(n):
            u=-L/2+(i+.5)*w
            if k==1 or(k==2):arch(m,q,u,w,Z,1.52,r)
            else:rect(m,q,u-w/2,u+w/2,0,Z,0,'conc',CR)
        for i in range(n+1):pil(m,q,max(-L/2+.36,min(L/2-.36,-L/2+i*w)),0,Z,.62,.30)
        corn(m,q,L,Z,1.3,.75,True,k in(1,2));upper(m,q,L,n,T,H,r,True,k in(1,2),k!=0);corn(m,q,L,H,1.9,1.1,True)
    m.poly([(x,y,H+1.5) for x,y in P],'conc','#b9ae9b');m.box(-34,-29,-22,-12,H+1.5,H+4.4,'conc','#cfc5b3');return m
CAM=[(-.42,0),(-.36,0),(-.33,.34),(-.20,.36),(-.17,0),(-.11,0),(-.06,.38),(.12,.36),(.15,0),(.21,0),(.24,.40),(.33,.52),(.40,.78),(.52,.82),(.55,.90),(.42,.96),(.34,.92),(.24,.66),(.14,.66),(.06,.90),(-.06,.90),(-.16,.68),(-.30,.64),(-.38,.46),(-.44,.30)]
def gate():
    m=M();r=random.Random(6);q=Pl(m,(0,0,0),(1,0),(0,-1));H=30.15;S='#8f7c6e';G2='#5fa3c6'
    def skin(u0,u1,z0,z1,strip=True):
        granite(m,q,u0,u1,z0,z1,r,.12,1.6,1.9)
        n=round((z1-z0)/3.8)
        for j in range(1,n):q2=off(q,.12);q2.frame(u0+.12,min(u0+1.15,u1),z0+(z1-z0)*j/n-.35,z0+(z1-z0)*j/n+.35,.03,.012,'trav','#b38f79')
        if strip:glass(m,q,(u0+u1)/2,1.15,z0+.02,z1-.02,r,.15,GL)
    C=[(13.3,15.02,4.2,H,0),(9.5,13.3,13.8,H,1),(6,9.5,17.8,26,1),(3,6,21.5,26,1)]
    for s in(-1,1):
        for u0,u1,z0,z1,st in C:
            a,b=sorted((s*u0,s*u1));skin(a,b,z0,z1,st)
            if z0>5:m.poly([q.P(a,z0,-2.6),q.P(b,z0,-2.6),q.P(b,z0,.12),q.P(a,z0,.12)][::-1],'conc',S);m.poly([q.P(a,z0,-2.6),q.P(b,z0,-2.6),q.P(b,z0,.12),q.P(a,z0,.12)],'conc',S);off(q,.12).bar(a,z0+.1,b,z0+.1,.2,.05,'conc','#4a3f3a')
        for u,z0,z1,o in((13.3,4.2,13.8,-2.6),(9.5,13.8,17.8,-2.6),(6,17.8,21.5,-2.6),(3,21.5,26,-2.6),(9.5,26,H,-5),(3,0,10.6,-2.6)):
            F=[q.P(s*u,z0,.12),q.P(s*u,z0,o),q.P(s*u,z1,o),q.P(s*u,z1,.12)];m.poly(F,'glass',G2,(.1,.12,.14));m.poly(F[::-1],'glass',G2,(.1,.12,.14))
        a,b=sorted((s*3,s*9.5));m.poly([q.P(a,26,.12),q.P(b,26,.12),q.P(b,26,-5),q.P(a,26,-5)],'conc','#b8ad9b')
        for i in range(4):x0,x1=a+(b-a)*i/4,a+(b-a)*(i+1)/4;rect(m,q,x0,x1,26,H-.1,-5,'glass',tint(G2,r.uniform(.9,1.1)),(.2,.2,.2));F=[q.P(x0,26,.05),q.P(x1,26,.05),q.P(x1,27,.05),q.P(x0,27,.05)];m.poly(F,'glass','#a9d0de');m.poly(F[::-1],'glass','#a9d0de')
        q.bar(a,27,b,27,.05,.10,'metal','#c9d2d6')
        # القاعدة وحاجز الشرفة الزجاجي
        a,b=sorted((s*3,s*13.3));skin(a,b,4.2,10.6,False)
        for u in(4.7,7.9,11.1):glass(m,q,s*u,1.35,4.9,10.5,r,.15,DK)
        m.poly([q.P(a,10.6,.12),q.P(b,10.6,.12),q.P(b,10.6,-2.6),q.P(a,10.6,-2.6)],'conc','#b8ad9b')
        for i in range(6):x0,x1=a+(b-a)*i/6+.04,a+(b-a)*(i+1)/6-.04;F=[q.P(x0,10.6,.2),q.P(x1,10.6,.2),q.P(x1,11.75,.2),q.P(x0,11.75,.2)];m.poly(F,'glass','#9fcbdb');m.poly(F[::-1],'glass','#9fcbdb')
        q.bar(a,11.78,b,11.78,.06,.24,'metal','#c9d2d6')
        # المحلات أسفل الواجهة
        a,b=sorted((s*3,s*15.02));q.bar(a,3.82,b,3.82,.76,.30,'trav',GR)
        for i in range(3):
            x0,x1=a+(b-a)*i/3,a+(b-a)*(i+1)/3;rect(m,q,x0,x1,0,3.45,.05,'conc','#e9dcc0',(1.3,1.0,.6));goods(m,q,x0+.4,x1-.4,.06,r,(1.0,1.6,2.2,2.8));q.bar(x0+.4,.35,x1-.4,.35,.7,.42,'wood','#5a3a28')
        for i in range(4):u=a+(b-a)*i/3;u=max(a+.4,min(b-.4,u));x,y,_=q.P(u,0,.62);m.cyl(x,y,0,3.45,.36,.36,18,'trav',GR,False);m.cyl(x,y,0,.18,.46,.46,18,'trav',GR)
    for i in range(18):   # الجدار الزجاجي الغائر
        a,b=-13.3+26.6*i/18,-13.3+26.6*(i+1)/18;z=4.2
        while z<25.9:e=min(z+1.9,26);rect(m,q,a,b,z,e,-2.6,'glass',tint(G2,r.uniform(.8,1.12)),(.9,.7,.4) if r.random()<.10 else (.08,.10,.12));z=e
        off(q,-2.6).bar(a,4.2,a,26,.06,.05,'metal','#9db4c0')
    for j in range(1,12):off(q,-2.6).bar(-13.3,4.2+j*1.9,13.3,4.2+j*1.9,.06,.05,'metal','#9db4c0')
    # أسطوانة الزجاج وقبوها الممتد على السطح
    R=2.65;zc=30.2;zb=20.4;o=.7
    for i in range(4):
        a,b=-R+2*R*i/4,-R+2*R*(i+1)/4;z=zb
        while z<zc-.01:e=min(z+1.96,zc);rect(m,q,a,b,z,e,o,'glass',tint(GL,r.uniform(.88,1.08)),(.10,.12,.14));z=e
        off(q,o).bar(a,zb,a,zc,.05,.04,'metal','#b7c3c9')
    off(q,o).bar(R,zb,R,zc,.05,.04,'metal','#b7c3c9')
    for j in range(6):off(q,o).bar(-R,zb+j*1.96,R,zb+j*1.96,.05,.04,'metal','#b7c3c9')
    N=16;p=[(R*math.cos(math.pi*i/N),zc+R*math.sin(math.pi*i/N)) for i in range(N+1)]
    for a,b in zip(p,p[1:]):
        m.poly([q.P(0,zc,o),q.P(*a,o),q.P(*b,o)],'glass',tint(GL,r.uniform(.9,1.08)),(.10,.12,.14));off(q,o).bar(*a,*b,.10,.08,'metal','#b7c3c9')
        for j in range(20):y0,y1=o-j*4.2,o-(j+1)*4.2;m.poly([q.P(*a,y0),q.P(*a,y1),q.P(*b,y1),q.P(*b,y0)],'glass',tint(GL,r.uniform(.85,1.1)),(.06,.07,.09))
    for s in(-1,1):F=[q.P(s*R,zb,o),q.P(s*R,zb,-5),q.P(s*R,zc,-5),q.P(s*R,zc,o)];m.poly(F,'glass',GL,(.1,.12,.14));m.poly(F[::-1],'glass',GL,(.1,.12,.14))
    m.poly([q.P(-R,zb,o),q.P(R,zb,o),q.P(R,zb,-2.6),q.P(-R,zb,-2.6)],'conc',S)
    m.poly([q.P(-R,zb,-2.6),q.P(R,zb,-2.6),q.P(R,zb,o),q.P(-R,zb,o)],'conc',S)
    # عقدا الجمال
    for RR,oo,n,k in((4.05,.42,13,1.05),(3.05,-.4,11,.92)):
        zc_=7.0;f=off(q,oo)
        for i in range(28):a,b=math.pi*i/28,math.pi*(i+1)/28;f.bar(RR*math.cos(a),zc_+RR*math.sin(a),RR*math.cos(b),zc_+RR*math.sin(b),.13,.10,'metal','#14161a')
        for s in(-1,1):f.bar(s*RR,3.6,s*RR,zc_,.13,.10,'metal','#14161a')
        for i in range(n):
            t=math.pi*(i+.5)/n;x,z=(RR+.06)*math.cos(t),zc_+(RR+.06)*math.sin(t);ux,uz=math.sin(t),-math.cos(t);nx,nz=math.cos(t),math.sin(t);sg=1
            Q=[(x+(ux*a+nx*b)*k,z+(uz*a+nz*b)*k) for a,b in CAM];m.poly([f.P(a,b,.06) for a,b in Q],'metal','#14161a');m.poly([f.P(a,b,.03) for a,b in Q][::-1],'metal','#14161a')
    # المدخل
    rect(m,q,-3,3,0,5.2,.05,'glass','#27404d',(.9,.68,.38))
    for u in(-2.9,-1.5,0,1.5,2.9):off(q,.05).bar(u,0,u,3.1,.10,.10,'metal','#d2d6d8')
    q.bar(-3,3.3,3,3.3,.5,1.1,'metal','#c9ced0');rect(m,q,-2.6,2.6,.05,3.0,.06,'conc','#ffe9c4',(1.2,.92,.55));goods(m,q,-2.6,-1.6,.07,r);goods(m,q,1.6,2.6,.07,r)
    return m
MB='#e9e4da'
def zeer():
    """الزير الحجري داخل حوضه"""
    m=M();m.lathe(0,0,[(4.2,0),(4.2,.35),(4.0,.42)],48,'stone','#b5ab99');m.lathe(0,0,[(3.55,.42),(3.75,.75),(3.95,.95),(3.95,1.1),(3.6,1.1),(3.5,.8)],48,'stone',MB,rib=.035);m.poly([(3.55*math.cos(2*math.pi*i/40),3.55*math.sin(2*math.pi*i/40),.86) for i in range(40)],'glass','#5f8f96')
    pr=[(1.35,.8),(1.35,1.0),(1.15,1.12),(.75,1.45),(.62,1.75),(.66,1.95),(.92,2.1),(1.0,2.2),(.95,2.32),(.70,2.42),(1.0,2.55),(1.42,2.8),(1.60,3.15),(1.66,3.6),(1.62,4.4),(1.52,4.75),(1.58,4.80),(1.72,4.95),(1.62,5.02),(1.70,5.12),(1.60,5.18),(1.66,5.28),(1.45,5.36),(.55,5.5),(.42,5.62),(.55,5.8),(.60,5.95),(.40,6.15),(.52,6.4),(.80,6.85),(.86,6.95),(.70,6.95),(.45,6.6),(0,6.5)]
    m.lathe(0,0,pr,40,'stone',MB)
    for i in range(4):t=i*math.pi/2+.4;x,y=1.66*math.cos(t),1.66*math.sin(t);m.obj(curve([(x,y,3.1),(x*1.16,y*1.16,3.12),(x*1.2,y*1.2,2.98)],.05),'metal','#6b5a3a')
    return m
def marash():
    """مجسم المرش على عمود رخام مثمن داخل سور حديد"""
    m=M();ph=math.pi/8;m.lathe(0,0,[(4.4,0),(4.4,.38),(4.05,.38),(4.05,.12),(0,.12)],8,'stone','#cfc6b6',ph=ph)
    for r0,z0,z1 in((2.0,.12,.55),(1.6,.55,1.0),(1.25,1.0,1.9),(1.38,1.9,2.05)):m.lathe(0,0,[(r0,z0),(r0,z1),(0,z1+.01)],8,'stone',MB,ph=ph)
    m.lathe(0,0,[(.86,2.05),(.78,8.6),(.95,8.75),(0,8.8)],8,'stone',MB,ph=ph)
    for i in range(8):
        t,u=ph+i*math.pi/4,ph+(i+1)*math.pi/4;a,b=(4.22*math.cos(t),4.22*math.sin(t)),(4.22*math.cos(u),4.22*math.sin(u))
        for z in(.55,1.35):m.obj(curve([(*a,z),(*b,z)],.022,2,False),'metal','#3a3532')
        for k in range(17):f=k/17;x,y=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f;m.cyl(x,y,.38,1.5,.014,.014,5,'metal','#3a3532')
    # جسم المرش مائل: فوهة طويلة لأسفل وقمع لأعلى
    g=M();c='#a9a59b';g.lathe(0,0,[(0,-6.4),(.16,-6.35),(.17,-6.2),(.12,-6.1),(.20,-4),(.32,-2.2),(.42,-1.55)],16,'stone',c)
    g.lathe(0,0,[(.46,-1.6),(.62,-1.45),(1.05,-1.05),(1.38,-.4),(1.42,.15),(1.22,.75),(.80,1.2),(.52,1.4),(.60,1.5)],36,'stone',c,rib=.055)
    g.lathe(0,0,[(.52,1.45),(.42,1.8),(.50,2.2),(.80,2.6),(1.25,2.88),(1.62,3.0),(1.66,3.05),(1.5,3.05),(1.1,2.85),(.6,2.5),(.2,2.1),(0,2.0)],36,'stone',c,rib=.045)
    m.add(g,Matrix.Translation((0,0,9.75))@Matrix.Rotation(math.radians(52),4,'Y'));return m
def font8():
    m=M();ph=math.pi/8;m.lathe(0,0,[(3.15,0),(3.15,.08),(3.05,.10),(3.05,.98)],8,'stone','#e4dfd6',ph=ph);m.lathe(0,0,[(3.22,.98),(3.22,1.14),(2.72,1.14),(2.72,.7)],8,'stone','#d8c9ae',ph=ph)
    for i in range(8):
        t,u=ph+i*math.pi/4,ph+(i+1)*math.pi/4;R=3.055;a,b=(R*math.cos(t),R*math.sin(t)),(R*math.cos(u),R*math.sin(u));L=math.hypot(b[0]-a[0],b[1]-a[1]);d=((b[0]-a[0])/L,(b[1]-a[1])/L);q=Pl(m,(*a,0),d,(d[1],-d[0]));
        q.bar(0,.54,L,.54,.02,.004,'stone','#8f887c')
        for f in(.34,.67):q.bar(L*f,.1,L*f,.54,.02,.004,'stone','#8f887c');q.bar(L*(f-.16),.54,L*(f-.16),.98,.02,.004,'stone','#8f887c')
    m.poly([(2.74*math.cos(ph+i*math.pi/4)*1,2.74*math.sin(ph+i*math.pi/4),.86) for i in range(8)],'glass','#6f8f7c')
    import random;r=random.Random(2)
    for k in range(26):t=r.uniform(0,6.28);d=r.uniform(0,.22);h=r.uniform(.4,1.0);m.lathe(d*math.cos(t),d*math.sin(t),[(.05,.86),(.035,.86+h*.7),(.05,.86+h*.9),(0,.86+h)],6,'glass','#e8f4f6')
    return m
def booth(k):
    """كشك رمضاني خشبي بشبك ومصابيح"""
    m=M();r=random.Random(40+k);W,D=1.75,1.2;WD='#8a4f2e'
    for x in(-W,W):
        for y in(-D,D):m.box(x-.07,x+.07,y-.07,y+.07,0,2.55,'wood',WD)
    F=[((0,-D-.07),(1,0),(0,-1),W+.12),((W+.07,0),(0,1),(1,0),D+.12),((0,D+.07),(-1,0),(0,1),W+.12),((-W-.07,0),(0,-1),(-1,0),D+.12)]
    for o,u,n,E in F:
        q=Pl(m,(*o,0),u,n);q.frame(-E,E,2.5,3.0,.09,.05,'wood',WD);k_=int(E*2/.16)
        for i in range(k_+3):
            for s in(-1,1):
                a=-E+i*.16;b=a-.42
                if a<=E+.42:
                    x0,x1=(a,b) if s>0 else (-a,-b);z0,z1=2.54,2.96
                    if abs(x0)>E:t=(abs(x0)-E)/.42;x0=math.copysign(E,x0);z0+=.42*t
                    if abs(x1)>E:t=(abs(x1)-E)/.42;x1=math.copysign(E,x1);z1-=.42*t
                    q.bar(x0,z0,x1,z1,.028,.02 if s>0 else .035,'wood','#9c5f3a')
        rect(m,q,-E,E,2.5,3.0,-.02,'wood','#54301d')
    m.box(-W-.1,W+.1,-D-.1,D+.1,2.98,3.04,'fabric','#a48f6d')
    for i in range(7):x=-W+i*.55;m.obj(curve([(x,-D-.12,3.05),(x+.2,0,3.16),(x+.1,D+.1,3.05)],.07),'fabric','#a48f6d')
    m.box(-W,W,-D-.02,-D+.62,0,.86,'wood','#6e4027');m.box(-W-.06,W+.06,-D-.12,-D+.7,.86,.92,'metal','#b9bcbd')
    q=Pl(m,(0,-D-.02,0),(1,0),(0,-1))
    for i in range(4):q.frame(-W+.08+i*.87,-W+.80+i*.87,.12,.76,.05,.025,'wood','#8a5233')
    for x in(-1.2,-.4,.4,1.2):m.cyl(x,-D+.05,2.2,2.5,.006,.006,4,'metal','#222222',False);m.lathe(x,-D+.05,[(.02,2.24),(.05,2.16),(.055,2.1),(.03,2.04),(0,2.03)],8,'emis','#fff0c8',g=(4,3.2,1.9))
    y=-D+.28
    if k==0:   # صاج كبدة ولهب
        m.lathe(-.6,y,[(.5,.95),(.56,1.03),(.54,1.03),(.46,.98),(0,.97)],24,'metal','#3a3734')
        for i in range(70):t=r.uniform(0,6.28);d=.42*math.sqrt(r.random());x0,y0=-.6+d*math.cos(t),y+d*math.sin(t);s=r.uniform(.025,.05);m.lathe(x0,y0,[(s,.985),(s*.8,1.0+s*.6),(0,1.01+s*.7)],5,'conc',r.choice(['#6b3a22','#7d4427','#d9a63c','#3f7a35','#b5402c']))
        for i in range(6):m.lathe(.45+i*.2-.1*(i%2),y+.12*(i%2),[(.10,.93),(.12,1.0),(0,1.05)],10,'conc','#dfb873')
    elif k==1: # قدور بليلة وسوبيا
        for i,c in enumerate(['#efe6d6','#8e2233','#b9bcbd']):m.lathe(-1.1+i*.62,y,[(.22,.93),(.24,1.0),(.23,1.45),(.25,1.47),(.18,1.47),(.17,1.30),(0,1.30)],18,'metal' if i==2 else 'glass',c)
        for i in range(9):bottle(m,.75+(i%3)*.17,y-.14+(i//3)*.16,.93,r.choice(['#8e2233','#efe6d6','#6b2a18']),.24,.04)
    else:      # بطاطس وبسبوسة
        for i in range(3):m.box(-1.5+i*.72,-.88+i*.72,y-.24,y+.24,.93,.98,'metal','#c9ccce');[m.box(-1.46+i*.72+a*.15,-1.34+i*.72+a*.15,y-.2+b_*.14,y-.09+b_*.14,.98,1.03,'conc',['#c98a34','#d9a94a','#8a4a22'][i]) for a in range(4) for b_ in range(3)]
        for i in range(5):m.lathe(.85+i*.16,y,[(.05,.93),(.075,1.12),(.07,1.12),(0,.97)],8,'conc','#b3261c')
    m.box(.9,1.55,.35,.95,0,.75,'metal','#e8e8e4');m.lathe(-1.35,.7,[(.15,0),(.16,.1),(.16,.45),(.08,.55),(.08,.62),(0,.62)],14,'metal','#c4561f');return m
def fanoos():
    m=M();c='#c79a35';m.cyl(0,0,-.35,0,.008,.008,4,'metal','#4a3b22',False);m.lathe(0,0,[(0,-.33),(.05,-.36),(.07,-.42),(.17,-.52),(.19,-.55)],6,'metal',c);m.lathe(0,0,[(.15,-.55),(.18,-.80),(.13,-1.02)],6,'emis','#ffcf80',g=(4,2.4,.9));m.lathe(0,0,[(.19,-1.02),(.17,-1.08),(.06,-1.14),(0,-1.2)],6,'metal',c)
    for i in range(6):t=i*math.pi/3;x,y=math.cos(t),math.sin(t);m.obj(curve([(.155*x,.155*y,-.55),(.19*x,.19*y,-.80),(.135*x,.135*y,-1.02)],.012,3,False),'metal',c)
    return m
