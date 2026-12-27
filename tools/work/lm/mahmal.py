from core import *
from kiosk import Pl
from falah import onion
import random,gate
GR='#d6b098';GL='#7eb3d3';DK='#2c4353'
OX,OY=-400,-187
def tint(c,k):return tuple(min(1,v*k) for v in lin(c))
def granite(m,q,u0,u1,z0,z1,r,o=0,cu=3.7,cz=3.6,c=GR):
    n=max(1,round((u1-u0)/cu));k=max(1,round((z1-z0)/cz))
    for i in range(n):
        for j in range(k):
            a,b=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;d,e=z0+(z1-z0)*j/k,z0+(z1-z0)*(j+1)/k;m.poly([q.P(a,d,o),q.P(b,d,o),q.P(b,e,o),q.P(a,e,o)],'trav',tint(c,r.uniform(.93,1.05)))
    for j in range(1,k):z=z0+(z1-z0)*j/k;q2=Pl(m,q.P(0,0,o),q.u,q.n);q2.bar(u0,z,u1,z,.05,.006,'trav','#9c7a66')
def glass(m,q,u,w,z0,z1,r,o=.05,c=GL,fl=3.6):
    """شريط زجاج رأسي مقسم بقواطع"""
    z=z0
    while z<z1-.05:
        e=min(z+fl,z1);k=r.uniform(.82,1.12);g=(.9,.62,.3) if r.random()<.16 else (.05,.07,.10);m.poly([q.P(u-w/2,z,o),q.P(u+w/2,z,o),q.P(u+w/2,e,o),q.P(u-w/2,e,o)],'glass',tint(c,k),g);z=e
    q2=Pl(m,q.P(0,0,o),q.u,q.n);z=z0+fl/2
    while z<z1-.2:q2.bar(u-w/2,z,u+w/2,z,.05,.02,'metal','#8fa3ae');z+=fl/2
    for s in(-1,1):q2.bar(u+s*w/2,z0,u+s*w/2,z1,.07,.05,'metal','#b7c3c9')
def uband(m,q,u,R,w,z0,zc,r,o=.05,n=14):
    """إطار زجاجي على شكل عقد مقلوب U"""
    for s in(-1,1):glass(m,q,u+s*R,w,z0,zc,r,o)
    for i in range(n):
        a,b=math.pi*i/n,math.pi*(i+1)/n;f=lambda t,d:q.P(u+d*math.cos(t),zc+d*math.sin(t),o);m.poly([f(a,R-w/2),f(a,R+w/2),f(b,R+w/2),f(b,R-w/2)],'glass',tint(GL,r.uniform(.9,1.1)),(.05,.07,.1))
        q2=Pl(m,q.P(0,0,o),q.u,q.n)
        for d in(R-w/2,R+w/2):q2.bar(u+d*math.cos(a),zc+d*math.sin(a),u+d*math.cos(b),zc+d*math.sin(b),.07,.05,'metal','#b7c3c9')
def edges(P):
    n=len(P);cx=sum(p[0] for p in P)/n;cy=sum(p[1] for p in P)/n
    for i in range(n):
        a,b=P[i],P[(i+1)%n];L=math.hypot(b[0]-a[0],b[1]-a[1]);u=((b[0]-a[0])/L,(b[1]-a[1])/L);nx=(u[1],-u[0]);mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if nx[0]*(mx-cx)+nx[1]*(my-cy)<0:u=(-u[0],-u[1]);nx=(-nx[0],-nx[1])
        yield Pl(None,(mx+nx[0]*.12,my+nx[1]*.12,0),u,nx),L
def mahmal():
    m=M();r=random.Random(8);loc=lambda P:[(x-OX,y-OY) for x,y in P]
    # المبنى الطويل غربًا
    H=30.3
    for ei,(q,L) in enumerate(edges(loc([(-409.3,-222.7),(-404.7,-133.8),(-434.7,-132.3),(-439.3,-221.2)]))):
        if ei==1:continue
        q.m=m;granite(m,q,-L/2-.12,L/2+.12,4.2,H,r);n=max(2,round(L/7.4));w=L/n
        for i in range(n):
            u=-L/2+(i+.5)*w;uband(m,q,u,1.85,.8,5.2,H-4.2,r);glass(m,q,u,.7,5.2,H-5.4,r,.05,DK)
            if i:glass(m,q,-L/2+i*w,.75,5.2,H-1.2,r,.05,DK)
        for z,h in((H-.12,.3),(4.3,.25)):q.bar(-L/2-.12,z,L/2+.12,z,h,.22,'trav','#e3c6b3')
    e_=lambda u,o:(-419.7-.99875*u+.0499*o,-133.05+.0499*u+.99875*o);R1=loc([(-409.3,-222.7),(-404.7,-133.8),e_(-9.5,0),e_(-9.5,-5),e_(9.5,-5),e_(9.5,0),(-434.7,-132.3),(-439.3,-221.2)]);m.poly([(x,y,H-.3) for x,y in R1],'conc','#b8ad9b')
    for x,y in((-414.5-OX,-205-OY),(-430.5-OX,-175-OY),(-412.5-OX,-150-OY)):m.box(x-3,x+3,y-2.4,y+2.4,H-.3,H+2.6,'conc','#cfc5b3')
    # القاعدة شرقًا بشقوق زجاجية رأسية
    P=loc([(-389.5,-203.5),(-359.5,-204.5),(-359.0,-169.0),(-386.0,-171.0)]);HP=16.0
    for q,L in edges(P):
        q.m=m;granite(m,q,-L/2-.12,L/2+.12,4.2,HP,r);n=round(L/2.6)
        for i in range(n):glass(m,q,-L/2+(i+.5)*L/n,1.0,5.6,HP-1.9,r,.05,DK if i%3 else '#5b8199')
        q.bar(-L/2-.12,HP-.15,L/2+.12,HP-.15,.4,.24,'trav','#e3c6b3');q.bar(-L/2-.12,4.35,L/2+.12,4.35,.3,.24,'trav','#e3c6b3')
    m.poly([(x,y,HP-.4) for x,y in P],'conc','#b8ad9b')
    # البرج: قلب زجاجي بزوايا متدرجة وواجهات غرانيت بارزة
    cx,cy=-374-OX,-191.4-OY;A,B,Z0,Z1=12.6,11.0,15.0,60.5
    for (dx,dy,g) in((A,B,0),(A-1.7,B+.55,1),(A+.55,B-1.7,1)):
        for s,o,u,n,L in((0,(cx,cy-dy),(1,0),(0,-1),2*dx),(1,(cx+dx,cy),(0,1),(1,0),2*dy),(2,(cx,cy+dy),(-1,0),(0,1),2*dx),(3,(cx-dx,cy),(0,-1),(-1,0),2*dy)):
            q=Pl(m,o,u,n);k=max(2,round(L/1.7));z=Z0
            while z<Z1-.1-g*.8:
                e=min(z+3.6,Z1-g*.8)
                for i in range(k):
                    a,b=-L/2+L*i/k,-L/2+L*(i+1)/k
                    if abs((a+b)/2)<L/2-4.6:continue
                    m.poly([q.P(a,z),q.P(b,z),q.P(b,e),q.P(a,e)],'glass',tint(GL,r.uniform(.8,1.12)),(.9,.62,.3) if r.random()<.10 else (.05,.07,.1))
                q.bar(-L/2,z,L/2,z,.07,.03,'metal','#9db4c0');z=e
            for i in range(k+1):
                a=-L/2+L*i/k
                if abs(a)>L/2-4.7:q.bar(a,Z0,a,Z1-g*.8,.06,.04,'metal','#a9bcc6')
        m.box(cx-dx,cx+dx,cy-dy,cy+dy,Z1-g*.8-.02,Z1-g*.8,'conc','#8c9499')
    for o,u,n,L,D in(((cx,cy-B-1.05),(1,0),(0,-1),2*A-6.2,1.05),((cx+A+1.05,cy),(0,1),(1,0),2*B-6.2,1.05),((cx,cy+B+1.05),(-1,0),(0,1),2*A-6.2,1.05),((cx-A-1.05,cy),(0,-1),(-1,0),2*B-6.2,1.05)):
        q=Pl(m,o,u,n);Z=Z1+1.6;granite(m,q,-L/2,L/2,Z0,Z,r)
        for s in(-1,1):e=Pl(m,q.P(s*L/2,0,-1.05),(-n[0]*-1*s,-n[1]*-1*s) if s>0 else (-n[0],-n[1]),(u[0]*s,u[1]*s));m.poly([e.P(0,Z0),e.P(1.05,Z0),e.P(1.05,Z),e.P(0,Z)],'trav',GR);m.poly([e.P(0,Z0),e.P(0,Z),e.P(1.05,Z),e.P(1.05,Z0)],'trav',GR)
        w=L/3
        for i in range(3):
            c=-L/2+(i+.5)*w;R=w*.29;uband(m,q,c,R,.85,Z0+.4,Z-9.2,r)
            for s in(-1,1):glass(m,q,c+s*R,.85,Z-5.4,Z-.5,r)
        q.bar(-L/2,Z-.1,L/2,Z-.1,.25,.1,'trav','#e3c6b3');m.poly([q.P(-L/2,Z,-1.05),q.P(L/2,Z,-1.05),q.P(L/2,Z,0),q.P(-L/2,Z,0)][::-1],'trav',GR)
        m.poly([q.P(L/2,Z1,-1.05),q.P(-L/2,Z1,-1.05),q.P(-L/2,Z,-1.05),q.P(L/2,Z,-1.05)],'trav',GR)
    m.box(cx-5,cx+5,cy-4,cy+4,Z1,Z1+3.4,'conc','#c9bfae')
    # الجسر: عقد نصف دائري من الغرانيت فوق ممر زجاجي
    X,Yb=-397.6-OX,0;W=10.65;D=3.6;Rb=10.4;Ri=6.9;zb=8.7;zs=19.0
    for s in(-1,1):
        q=Pl(m,(X,Yb+s*D,0),(-s,0),(0,s))
        granite(m,q,-W,W,zb,zb+1.75,r,.10,3.5,1.75);q.bar(-W,zb+1.75,W,zb+1.75,.16,.22,'trav','#e3c6b3')
        for z0,z1 in((zb+1.75,zb+4.0),(zb+4.0,zb+6.1)):
            for i in range(12):a,b=-W+2*W*i/12,-W+2*W*(i+1)/12;m.poly([q.P(a,z0,-.15),q.P(b,z0,-.15),q.P(b,z1,-.15),q.P(a,z1,-.15)],'glass',tint('#3d6076',r.uniform(.8,1.15)),(1.1,.8,.42) if r.random()<.4 else (.12,.12,.12))
            q.bar(-W,z1,W,z1,.10,.02,'metal','#8fa3ae')
        for i in range(13):a=-W+2*W*i/12;q.bar(a,zb+1.75,a,zs,.08,.0,'metal','#8fa3ae')
        for i in range(12):a,b=-W+2*W*i/12,-W+2*W*(i+1)/12;m.poly([q.P(a,zb+6.1,-.15),q.P(b,zb+6.1,-.15),q.P(b,zs,-.15),q.P(a,zs,-.15)],'glass',tint('#4f7d99',r.uniform(.85,1.1)),(.3,.24,.15))
        # كتلتا الغرانيت المتدرجتان على الجانبين
        for a,b in((-W,-5.6),(5.6,W)):
            granite(m,q,a,b,zb+6.1,zs,r,.10,2.6,2.2);q.bar(a,zb+6.1,b,zb+6.1,.14,.2,'trav','#e3c6b3');q.bar(a,zs,b,zs,.16,.2,'trav','#e3c6b3')
        # الحلقة وزجاجها الشعاعي
        N=30;f=lambda t,d,o:q.P(d*math.cos(t),zs+d*math.sin(t),o)
        for i in range(N):
            a,b=math.pi*i/N,math.pi*(i+1)/N;m.poly([f(a,Ri,.12),f(a,Rb,.12),f(b,Rb,.12),f(b,Ri,.12)],'trav',tint(GR,1.0 if (i//3)%2 else .95));m.poly([f(b,Ri,.12),f(b,Ri,-.6),f(a,Ri,-.6),f(a,Ri,.12)],'trav','#c49e88');m.poly([f(a,Ri,.12),f(a,Ri,-.6),f(b,Ri,-.6),f(b,Ri,.12)],'trav','#c49e88')
            for d0,d1,c in((0,2.6,'#5e8ea9'),(2.6,4.9,'#6b9fbd'),(4.9,Ri,GL)):
                F=[f(a,d0,-.15),f(a,d1,-.15),f(b,d1,-.15),f(b,d0,-.15)];m.poly(F[1:] if d0==0 else F,'glass',tint(c,r.uniform(.88,1.1)),(.55,.42,.22) if r.random()<.25 else (.08,.09,.1))
        g=Pl(m,q.P(0,0,-.13),q.u,q.n)
        for i in range(1,12):t=math.pi*i/12;g.bar(0,zs,Ri*math.cos(t),zs+Ri*math.sin(t),.09,.06,'metal','#b7c3c9')
        for d in(2.6,4.9):
            for i in range(24):a,b=math.pi*i/24,math.pi*(i+1)/24;g.bar(d*math.cos(a),zs+d*math.sin(a),d*math.cos(b),zs+d*math.sin(b),.08,.05,'metal','#b7c3c9')
    N=30
    for i in range(N):
        a,b=math.pi*i/N,math.pi*(i+1)/N;m.poly([(X+Rb*math.cos(a),-D-.12,zs+Rb*math.sin(a)),(X+Rb*math.cos(a),D+.12,zs+Rb*math.sin(a)),(X+Rb*math.cos(b),D+.12,zs+Rb*math.sin(b)),(X+Rb*math.cos(b),-D-.12,zs+Rb*math.sin(b))],'trav',GR)
    m.poly([(X-W,D+.1,zb),(X+W,D+.1,zb),(X+W,-D-.1,zb),(X-W,-D-.1,zb)],'trav','#b9917b')
    for i in range(4):
        x=X-7.5+i*5
        for y in(-1.8,1.8):m.poly([(x+.16*math.cos(-t*math.pi/5),y+.16*math.sin(-t*math.pi/5),zb-.01) for t in range(10)],'emis','#fff0cc',g=(4,3.3,2.2))
    return m
def qabil():
    """بوابة حجرية رمادية صغيرة عند مدخل شارع قابل"""
    m=M();r=random.Random(3);gate.LS[:]=['#a8a498','#98958a','#b5b1a4','#8d8a80','#bcb7a8','#a09c90'];W,D,H=3.2,1.7,6.3;P=gate.ogive(3.7,3.5,5.25,10);ups=[(s*2.5,y,.8) for s in(-1,1) for y in(-2.1,2.1)]
    hole=lambda x,z:(z<3.5 and abs(x)<1.85) or (3.5<=z<5.25 and abs(x)<gate.half(P[:len(P)//2+1],z,3.5))
    for s in(-1,1):
        f=lambda u,z,o:((u if s<0 else -u),s*(D+o),z);w=gate.Wall(m,f,lambda u:(0,s),r,ups);w.fill(-W,W,0,H,lambda u,z:not hole(u,z),h=(.24,.34),w=(.3,.6))
        T=lambda x,z:f(x,z,-.004)
        for e in(-1,1):a,b=sorted((e*W,e*1.85));m.poly([T(a,0),T(b,0),T(b,3.5),T(a,3.5)],'conc','#7a766c')
        for p,q in zip(P,P[1:]):m.poly([T(*q),T(*p),T(p[0],H),T(q[0],H)],'conc','#7a766c')
        for e in(-1,1):a,b=sorted((e*W,e*1.85));m.poly([T(a,3.5),T(b,3.5),T(b,H),T(a,H)],'conc','#7a766c')
        g=lambda u,z,o:(s*(W+o),(u if s>0 else -u),z);w=gate.Wall(m,g,lambda u:(s,0),r,ups);w.fill(-D,D,0,H,lambda u,z:True,h=(.24,.34),w=(.3,.6));m.poly([g(-D,0,-.004),g(D,0,-.004),g(D,H,-.004),g(-D,H,-.004)],'conc','#7a766c')
    Q=[(1.85,0)]+P+[(-1.85,0)]
    for a,b in zip(Q,Q[1:]):
        F=[(a[0],-D,a[1]),(b[0],-D,b[1]),(b[0],D,b[1]),(a[0],D,a[1])];m.poly(F,'conc','#a39f93');m.poly(F[::-1],'conc','#a39f93')
    m.box(-W-.12,W+.12,-D-.12,D+.12,H,H+.22,'conc','#b9b5a8');return m
CS='#e4d9c4';PK='#d2a68e';WH='#f3ede1'
def diag(m,q,u0,u1,z0,z1,c,s=.30,w=.035,h=.05):
    """شبك هندسي مائل مقصوص على مستطيل"""
    m.poly([q.P(u0,z0,.004),q.P(u1,z0,.004),q.P(u1,z1,.004),q.P(u0,z1,.004)],'conc','#4c4a44',(.35,.25,.12))
    W,H=u1-u0,z1-z0;k=-H
    while k<W:
        a,b=max(0,k),min(W,k+H)
        if b-a>.05:q.bar(u0+a,z0+a-k,u0+b,z0+b-k,w,h,'conc',c);q.bar(u1-a,z0+a-k,u1-b,z0+b-k,w,h,'conc',c)
        k+=s
    q.frame(u0,u1,z0,z1,.09,h+.03,'conc',c)
def disc(m,q,u,z,R,c='#1d2b31',n=20):
    m.poly([q.P(u+R*math.cos(2*math.pi*i/n),z+R*math.sin(2*math.pi*i/n),.03) for i in range(n)],'glass',c,(.35,.26,.14))
    for i in range(n):a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;q.bar(u+R*math.cos(a),z+R*math.sin(a),u+R*math.cos(b),z+R*math.sin(b),R*.22,.10,'conc',WH)
def pwin(m,q,u,z0,low=True):
    """شباك مدبب بإطار أبيض بارز، تحته شريط شبك وشباك مربع"""
    P=gate.ogive(1.35,z0+1.35,z0+2.75,8);F=.95;o=.16
    q.bar(u-F+.13,z0-.1,u-F+.13,z0+3.2,.28,o,'conc',WH);q.bar(u+F-.13,z0-.1,u+F-.13,z0+3.2,.28,o,'conc',WH)
    for a,b in zip(P,P[1:]):m.poly([q.P(u+b[0],b[1],o),q.P(u+a[0],a[1],o),q.P(u+a[0],z0+3.2,o),q.P(u+b[0],z0+3.2,o)],'conc',WH);m.poly([q.P(u+a[0],a[1],o),q.P(u+b[0],b[1],o),q.P(u+b[0],b[1],0),q.P(u+a[0],a[1],0)],'conc','#d8d0c0');m.poly([q.P(u+a[0],a[1],o),q.P(u+a[0],a[1],0),q.P(u+b[0],b[1],0),q.P(u+b[0],b[1],o)],'conc','#d8d0c0')
    m.poly([q.P(u+x,z,.02) for x,z in [(.675,z0)]+P+[(-.675,z0)]],'glass','#1d2f38',(.34,.23,.10));q.bar(u,z0,u,z0+2.6,.05,.05,'metal','#39434a');q.bar(u-.67,z0+1.35,u+.67,z0+1.35,.05,.05,'metal','#39434a')
    q.bar(u-1.05,z0+3.2,u+1.05,z0+3.2,.16,.24,'conc',WH)
    for s in(-1,1):
        for k in range(3):q.bar(u+s*(F-.13),z0-.12-k*.13,u+s*(F-.13),z0-.24-k*.13,.26-k*.07,.15-k*.04,'conc',WH)
    if low:diag(m,q,u-.68,u+.68,z0-.75,z0-.08,'#cfc5b2',.2,.03,.04);m.poly([q.P(u-.68,z0-2.55,.02),q.P(u+.68,z0-2.55,.02),q.P(u+.68,z0-.78,.02),q.P(u-.68,z0-.78,.02)],'glass','#1b2a32',(.25,.17,.08));q.frame(u-.68,u+.68,z0-2.55,z0-.78,.09,.06,'metal','#4a4f50');q.bar(u,z0-2.5,u,z0-.8,.05,.05,'metal','#4a4f50')
def naghi():
    m=M();r=random.Random(12);L,D,H=16.0,12.0,12.6
    F=[((0,-D),(1,0),(0,-1),L),((-L,0),(0,-1),(-1,0),D),((0,D),(-1,0),(0,1),L),((L,0),(0,1),(1,0),D)]
    for k,(o,u,n,E) in enumerate(F):
        q=Pl(m,(*o,0),u,n);S=[-E,E];shops=k<2
        z0=3.9 if shops else 0
        nb=round(2*E/2.7);zz=z0
        # مداميك حجر مع شرائط وردية
        bands=[5.15,6.95,8.75,10.55]
        zs=[z0]+[v for b in bands for v in(b-.13,b+.13)]+[H]
        for a,b in zip(zs,zs[1:]):
            pk=any(abs((a+b)/2-c)<.02 for c in bands)
            for i in range(nb):x0,x1=-E+2*E*i/nb,-E+2*E*(i+1)/nb;m.poly([q.P(x0,a),q.P(x1,a),q.P(x1,b),q.P(x0,b)],'conc',tint(PK if pk else CS,r.uniform(.95,1.04)))
        if k==0:
            disc(m,q,-E+2.6,7.6,.78);W=[-E+5.8+i*(2*E-8.0)/6 for i in range(7)]
            for i,u_ in enumerate(W):pwin(m,q,u_,8.2)
            LM=[-E+.9,-E+4.1]+[(a+b)/2 for a,b in zip(W,W[1:])]+[E-.9]
        elif k==1:
            for s in(-1,1):disc(m,q,s*7.6,9.0,.78)
            q.bar(-2.75,5.6,-2.75,11.0,.5,.16,'conc',WH);q.bar(2.75,5.6,2.75,11.0,.5,.16,'conc',WH);q.bar(-3,10.95,3,10.95,.5,.18,'conc',WH);q.bar(-3,5.5,3,5.5,.22,.24,'conc',WH)
            for i in(-1,0,1):
                u_=i*1.66;P=gate.ogive(1.4,9.0,10.55,8);diag(m,q,u_-.7,u_+.7,5.65,9.0,'#d8cfbd',.26,.035,.05)
                for a,b in zip(P,P[1:]):m.poly([q.P(u_+b[0],b[1],.15),q.P(u_+a[0],a[1],.15),q.P(u_+a[0],10.8,.15),q.P(u_+b[0],10.8,.15)],'conc',WH)
                m.poly([q.P(u_+x,z,.03) for x,z in P],'conc','#8d877a');
                for s in(-1,1):q.bar(u_+s*.83,5.6,u_+s*.83,10.8,.26,.15,'conc',WH)
            LM=[-10.6,-5,5,10.6]
        else:
            LM=[]
            for i in range(5 if k==2 else 3):pwin(m,q,(-E+3.6)+i*(2*E-7.2)/(4 if k==2 else 2),8.2)
        for u_ in LM:   # مصابيح مخروطية داكنة
            c=q.P(u_,9.55,.24);m.lathe(c[0],c[1],[(.05,9.2),(.10,9.25),(.24,9.62),(.26,9.66),(.20,9.66)],10,'metal','#2a2522');m.lathe(c[0],c[1],[(.19,9.655),(0,9.665)],10,'emis','#ffe7b8',g=(4,3,1.6))
        if shops:
            n=7 if k==0 else 5;w=2*E/n
            for i in range(n):
                a=-E+i*w;b=a+w;p=.34
                for x0,x1 in((a,a+p),(b-p,b)):m.poly([q.P(x0,0),q.P(x1,0),q.P(x1,3.9),q.P(x0,3.9)],'conc',tint(CS,.96));
                for x,fl in((a+p,0),(b-p,1)):G=[q.P(x,0,0),q.P(x,3.9,0),q.P(x,3.9,-.7),q.P(x,0,-.7)];m.poly(G if fl else G[::-1],'conc','#cdbfa6')
                m.poly([q.P(a+p,3.9,-.7),q.P(b-p,3.9,-.7),q.P(b-p,3.9,0),q.P(a+p,3.9,0)][::-1],'conc','#b8ab94')
                q2=Pl(m,q.P(0,0,-.7),q.u,q.n);x0,x1=a+p,b-p;wood=(k==1 and i%2==0) or (k==0 and i==5)
                m.poly([q2.P(x0,.05),q2.P(x1,.05),q2.P(x1,3.9),q2.P(x0,3.9)],'wood' if wood else 'glass','#3b2117' if wood else '#2a2f33',(0,0,0) if wood else (.6,.44,.24))
                if wood:
                    for j in range(5):y0=x0+(x1-x0)*j/5;q2.frame(y0+.06,y0+(x1-x0)/5-.06,.2,2.75,.07,.06,'wood','#5a3524');[q2.bar(y0+.1,.35+t*.16,y0+(x1-x0)/5-.1,.35+t*.16,.07,.035,'wood','#4a2a1c') for t in range(15)]
                else:
                    for z in(.55,1.15,1.75,2.35):
                        q2.bar(x0+.1,z,x1-.1,z,.04,.10,'wood','#7a5a3c');x=x0+.25
                        while x<x1-.25:h=r.uniform(.16,.36);q2.bar(x,z+.03,x,z+.03+h,r.uniform(.09,.18),.09,'conc',r.choice(['#c9a24a','#8a2a22','#e6ddc8','#2d5a48','#d8b56a','#5a3a6a','#b9c4c8']));x+=.24
                    for x in(x0,(x0+x1)/2-.5,(x0+x1)/2+.5,x1):q2.bar(x,.05,x,2.85,.06,.16,'metal','#4d4238')
                q.bar(x0,3.28,x1,3.28,.82,-.02,'wood','#1a1512')
                q3=Pl(m,q.P(0,0,.0),q.u,q.n);q3.bar(x0-.02,3.28,x1+.02,3.28,.86,.10,'wood','#17120f')
        q.bar(-E,.22,E,.22,.44,.05,'conc','#b9ab92') if not shops else 0
        # الكورنيش المنفرج بحوامل
        q.bar(-E,H+.1,E,H+.1,.22,.14,'conc',WH);N=round(2*E/.62)
        for i in range(N):x=-E+2*E*(i+.5)/N;Q=[(x-.13,H+.2),(x+.13,H+.2)];A=[q.P(x-.13,H+.18,.05),q.P(x+.13,H+.18,.05),q.P(x+.13,H+1.15,.85),q.P(x-.13,H+1.15,.85)];m.poly(A,'conc',WH);m.poly([q.P(x-.13,H+.18,.05),q.P(x-.13,H+1.15,.85),q.P(x-.13,H+1.15,0)],'conc','#d8cfbd');m.poly([q.P(x+.13,H+.18,.05),q.P(x+.13,H+1.15,0),q.P(x+.13,H+1.15,.85)],'conc','#d8cfbd')
        m.poly([q.P(-E,H+.2,.02),q.P(E,H+.2,.02),q.P(E,H+1.15,.02),q.P(-E,H+1.15,.02)],'conc','#cfc4ae');q.bar(-E-.98,H+1.28,E+.98,H+1.28,.28,.98,'conc',WH)
        m.poly([q.P(-E-.9,H+1.15,.95),q.P(-E,H+1.15,0),q.P(E,H+1.15,0),q.P(E+.9,H+1.15,.95)],'conc','#d8cfbd')
    m.box(-L-.95,L+.95,-D-.95,D+.95,H+1.2,H+1.42,'conc','#ded4c1')
    m.lathe(4.5,2,[(7.6,H+1.4),(7.6,H+1.9),(7.2,H+2.0)]+[(7.2*math.cos(math.pi/2*i/12),H+2.0+2.9*math.sin(math.pi/2*i/12)) for i in range(1,13)],40,'plas','#f1ebdf')
    # المئذنة المثمنة بألواح الشبك
    X,Y=-L+5.2,-D+5.6;ph=math.pi/8;ZT=H+1.4
    def tier(R,z0,z1,dz=None):
        m.lathe(X,Y,[(R,z0),(R,z1)],8,'conc',CS,ph=ph);a=R*math.cos(ph)
        for i in range(8):
            t=i*math.pi/4;w=R*math.sin(ph);q=Pl(m,(X+a*math.cos(t),Y+a*math.sin(t),0),(-math.sin(t),math.cos(t)),(math.cos(t),math.sin(t)));diag(m,q,-w*.66,w*.66,z0+.25,z1-(1.65 if dz else .3),'#b5ada0',.27,.04,.05)
            if dz:disc(m,q,0,z1-.85,w*.5)
            q.bar(w*.99,z0,w*.99,z1,.16,.07,'conc',WH);q.bar(-w*.99,z0,-w*.99,z1,.16,.07,'conc',WH);z=z0+1.2
            while z<z1:q.bar(w*.80,z,w*1.0,z,.16,.075,'conc',PK);q.bar(-w*.80,z,-w*1.0,z,.16,.075,'conc',PK);z+=1.8
    def balcony(R,z,Ro):
        m.lathe(X,Y,[(R,z-1.1),(R+.18,z-1.0),(R+.22,z-.7),(Ro-.25,z-.2),(Ro,z-.12),(Ro,z)],8,'conc',WH,ph=ph);m.lathe(X,Y,[(Ro,z),(R,z+.01)],8,'conc','#d8cfbd',ph=ph);a=(Ro-.08)*math.cos(ph)
        for i in range(8):
            t=i*math.pi/4;w=(Ro-.08)*math.sin(ph);q=Pl(m,(X+a*math.cos(t),Y+a*math.sin(t),0),(-math.sin(t),math.cos(t)),(math.cos(t),math.sin(t)));diag(m,q,-w*.92,w*.92,z+.08,z+1.05,'#cfc6b5',.24,.04,.05);q.bar(-w,z+1.12,w,z+1.12,.14,.12,'conc',WH);m.poly([q.P(w,z,-.02),q.P(-w,z,-.02),q.P(-w,z+1.1,-.02),q.P(w,z+1.1,-.02)],'conc','#b9b0a0');q.bar(w,z,w,z+1.25,.16,.12,'conc',WH)
            for j in range(3):x=(-.6+j*.6)*w;b=Pl(m,(X+(R+.2)*math.cos(ph)*math.cos(t),Y+(R+.2)*math.cos(ph)*math.sin(t),0),(-math.sin(t),math.cos(t)),(math.cos(t),math.sin(t)));m.poly([b.P(x-.09,z-.95,.0),b.P(x+.09,z-.95,0),b.P(x+.09,z-.12,Ro-R-.35),b.P(x-.09,z-.12,Ro-R-.35)],'conc','#cdbfa6')
        for i in range(8):t=i*math.pi/4+ph;x,y=X+(Ro-.35)*math.cos(t),Y+(Ro-.35)*math.sin(t);m.lathe(x,y,[(.10,z+.02),(.10,z+.12),(0,z+.13)],8,'emis','#dff5e2',g=(1.4,3.2,1.9))
    tier(1.95,ZT,19.4);balcony(1.95,20.3,2.75);tier(1.8,20.3,26.6,1);balcony(1.8,27.5,2.55);tier(1.55,27.5,30.7,1)
    m.lathe(X,Y,[(1.55,30.6),(1.75,30.8),(2.15,31.3),(2.2,31.4),(2.2,31.6),(0,31.62)],8,'conc',WH,ph=ph)
    for i in range(24):t=i*math.pi/12;x,y=X+1.98*math.cos(t),Y+1.98*math.sin(t);m.box(x-.09,x+.09,y-.09,y+.09,31.6,31.95,'conc',WH);m.lathe(x,y,[(.10,31.95),(0,32.2)],4,'conc',WH)
    m.lathe(X,Y,[(1.25,31.6),(1.2,31.9)],16,'conc',WH);pr=[(1.18,31.9),(1.36,32.3),(1.40,32.8),(1.26,33.4),(.92,33.95),(.52,34.4),(.24,34.75),(.13,34.95)];m.lathe(X,Y,pr,24,'plas','#f1ebdf')
    z=34.95;k=.17
    for i in range(8):m.lathe(X,Y,[(k*math.sin(math.pi*j/6),z+k-k*math.cos(math.pi*j/6)) for j in range(7)],10,'metal','#4a3b2a');z+=1.75*k;k*=.88
    m.cyl(X,Y,z,z+1.1,.04,.01,6,'metal','#4a3b2a');return m
