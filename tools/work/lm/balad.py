"""عمارة البلد على صور فهد: برج بحجر عسلي وشبابيك مشبّكة وأحزمة زجاج، وشرفات متدرجة عند ركن بوابة شارع قابل، وقاعدة بعقود.
المحلي: u شرقًا وv شمالًا من الركن الجنوبي الغربي، وموضعه في اللعبة BLD (buildings/albalad-building.js)
  python3 balad.py && python3 ../../pack.py lm_balad"""
import sys,random,os
from core import *
from kiosk import Pl
ORG=(-375.6,-159.0);A,B=22.0,23.0;V0=4.6;PU=9.6   # البرج u:0..22 v:4.6..23، والقاعدة الأمامية u:0..9.6 v:0..4.6
Z0,FH,NF=7.6,3.45,8;Z1=Z0+FH*NF;ZT=Z1+3.35
ST='#d8bd8c';OC='#c6a26c';WD='#7d4030';WK='#9a5641';GL='#35639f';IR='#4a2a20'
WARM=(1.0,.66,.30)
def tint(c,k):return tuple(min(1,v*k) for v in lin(c))
def g3(k):return tuple(v*k for v in WARM)
def side(m,name):
    """وجوه البرج والقاعدة: الأصل واتجاه اليمين والناظم وإزاحة شبكة الألواح في عالم اللعبة"""
    o,u,n,L,h=dict(W=((0,B),(0,-1),(-1,0),B,-(ORG[1]+B)),S=((0,V0),(1,0),(0,-1),A,ORG[0]),E=((A,V0),(0,1),(1,0),B-V0,ORG[1]+V0),N=((A,B),(-1,0),(0,1),A,-(ORG[0]+A)),
      s=((0,0),(1,0),(0,-1),PU,ORG[0]),e=((PU,0),(0,1),(1,0),V0,ORG[1]))[name]
    q=Pl(m,(*o,0),u,n);q.L=L;q.h=h;q.k=ord(name);return q
def sub(q,u,o):
    """المستوى نفسه مزاحًا u جانبًا وo للخارج"""
    p=q.P(u,0,o);r=Pl(q.m,p,q.u,q.n);r.h=q.h+u;r.k=q.k;return r
def rnd(*a):return random.Random(hash(tuple(ord(x) if isinstance(x,str) else x for x in a))).random()
def slab(q,u0,u1,z0,z1,c=ST,o=0,gl=None,vr=.34):
    """تكسية ألواح حجر على شبكة الوصلات نفسها التي ترسمها خامة اللعبة (1.30×0.72)، لكل لوح لونه"""
    if u1-u0<.01 or z1-z0<.01:return
    k=math.floor(z0/.72+1e-6)
    while k*.72<z1-1e-4:
        a,b=max(z0,k*.72),min(z1,(k+1)*.72);of=.5 if k%2 else 0;i=math.floor((q.h+u0)/1.3+of+1e-6)
        while (i-of)*1.3-q.h<u1-1e-4:
            x0,x1=max(u0,(i-of)*1.3-q.h),min(u1,(i+1-of)*1.3-q.h);r=rnd(q.k,k,i);w=rnd(q.k,i,k,3)-.5;t=tint(c,1-vr/2+vr*r);t=(min(1,t[0]*(1+.08*w)),t[1],t[2]*(1-.34*w))
            if x1-x0>.004 and b-a>.004:q.m.poly([q.P(x0,a,o),q.P(x1,a,o),q.P(x1,b,o),q.P(x0,b,o)],'trav',t,[g3(gl(z)) for z in(a,a,b,b)] if gl else (0,0,0))
            i+=1
        k+=1
def quad(q,u0,u1,z0,z1,mat,c,o=0,g=(0,0,0)):q.m.poly([q.P(u0,z0,o),q.P(u1,z0,o),q.P(u1,z1,o),q.P(u0,z1,o)],mat,c,g)
def rod(q,u0,z0,u1,z1,w,o0,o1,c=WD,mat='wood'):
    """عارضة خفيفة: وجه وجانبان"""
    L=math.hypot(u1-u0,z1-z0);nx,nz=-(z1-z0)/L*w/2,(u1-u0)/L*w/2;a,b,d,e=(u0+nx,z0+nz),(u1+nx,z1+nz),(u1-nx,z1-nz),(u0-nx,z0-nz);P=q.P
    q.m.poly([P(*e,o1),P(*d,o1),P(*b,o1),P(*a,o1)],mat,c);q.m.poly([P(*a,o1),P(*b,o1),P(*b,o0),P(*a,o0)],mat,c);q.m.poly([P(*e,o0),P(*d,o0),P(*d,o1),P(*e,o1)],mat,c)
def reveal(q,u0,u1,z0,z1,d,c=ST,mat='trav',g=(0,0,0)):
    P=q.P;m=q.m;t=tint(c,.86)
    m.poly([P(u0,z0,0),P(u1,z0,0),P(u1,z0,-d),P(u0,z0,-d)][::-1],mat,t,g);m.poly([P(u0,z1,0),P(u1,z1,0),P(u1,z1,-d),P(u0,z1,-d)],mat,t,g)
    m.poly([P(u0,z0,0),P(u0,z0,-d),P(u0,z1,-d),P(u0,z1,0)][::-1],mat,t,g);m.poly([P(u1,z0,0),P(u1,z0,-d),P(u1,z1,-d),P(u1,z1,0)],mat,t,g)
def lat(q,u0,u1,z0,z1,o0,o1,glass=True,lit=0):
    """شباك: إطار خارجي، ونطاق زخرفة متعرجة ومعينات، ثم إطار داخلي حول الزجاج"""
    W,H=u1-u0,z1-z0;bw,bh=W*.215,H*.20;a,b,c,d=u0+bw,u1-bw,z0+bh,z1-bh
    if glass:
        r=rnd(q.k,round(u0*9),round(z0*9));quad(q,u0,u1,z0,z1,'glass',tint(GL,.8+.4*r),o0,g3(.15) if lit else (.015,.02,.035))
    for x in((u0,z0+.05,u1,z0+.05),(u0,z1-.05,u1,z1-.05),(u0+.05,z0,u0+.05,z1),(u1-.05,z0,u1-.05,z1)):rod(q,*x,.11,o0,o1+.03)
    for x in((a,c,b,c),(a,d,b,d),(a,c,a,d),(b,c,b,d)):rod(q,*x,.10,o0,o1+.02)
    for x in((a,z0,a,c),(b,z0,b,c),(a,d,a,z1),(b,d,b,z1),(u0,c,a,c),(u0,d,a,d),(b,c,u1,c),(b,d,u1,d)):rod(q,*x,.07,o0,o1)
    n=5;w=(b-a)/n
    for z,y in((z0+.1,c-.05),(d+.05,z1-.1)):
        for i in range(n):x=a+i*w;rod(q,x,z,x+w/2,y,.055,o0,o1,WK);rod(q,x+w/2,y,x+w,z,.055,o0,o1,WK)
    n=3;w=(d-c)/n
    for x0,x1 in((u0+.1,a-.05),(b+.05,u1-.1)):
        for i in range(n):z=c+i*w;rod(q,x0,z,x1,z+w,.055,o0,o1,WK);rod(q,x1,z,x0,z+w,.055,o0,o1,WK)
    for x0,x1 in((u0+.1,a-.05),(b+.05,u1-.1)):
        for z,y in((z0+.1,c-.05),(d+.05,z1-.1)):rod(q,x0,z,x1,y,.05,o0,o1,WK);rod(q,x1,z,x0,y,.05,o0,o1,WK)
def strip(q,u0,u1,z0,z1,o0,o1):
    """نطاق مشربية أفقي طويل"""
    for z in(z0,(z0+z1)/2,z1):rod(q,u0,z,u1,z,.075,o0,o1+.02)
    n=max(1,round((u1-u0)/.62));w=(u1-u0)/n;zm=(z0+z1)/2
    for i in range(n):
        x=u0+i*w
        for a,b in((z0,zm),(zm,z1)):rod(q,x,a,x+w,b,.05,o0,o1,WK);rod(q,x,b,x+w,a,.05,o0,o1,WK)
    k=max(1,round((u1-u0)/2.3))
    for i in range(k+1):x=u0+(u1-u0)*i/k;rod(q,x,z0,x,z1,.08,o0,o1+.02)
def night(z,l):return .95*math.exp(-abs(z-l)/.42)
def cell(q,u0,u1,f,lit=0,w=3.2,h=2.45):
    """خلية طابق بشباك واحد"""
    z0,z1=Z0+f*FH,Z0+(f+1)*FH;uc=(u0+u1)/2;w=min(w,u1-u0-.9);a,b=uc-w/2,uc+w/2;c=z0+.52;d=c+h;gl=lambda z:night(z,z0)*(f>0)+night(z,z1)
    slab(q,u0,u1,z0,c,gl=gl);slab(q,u0,u1,d,z1,gl=gl);slab(q,u0,a,c,d,gl=gl);slab(q,b,u1,c,d,gl=gl)
    reveal(q,a,b,c,d,.30);lat(q,a,b,c,d,-.28,-.10,True,lit)
def band(q,u0,u1,f,full=False):
    """حزام زجاج أزرق: full متصل بلا حجر بين الطوابق"""
    z0,z1=Z0+f*FH,Z0+(f+1)*FH;c,d=(z0,z1) if full else (z0+.42,z1-.42)
    if not full:gl=lambda z:night(z,z0)+night(z,z1);slab(q,u0,u1,z0,c,gl=gl);slab(q,u0,u1,d,z1,gl=gl)
    n=max(1,round((u1-u0)/1.5));w=(u1-u0)/n
    for i in range(n):
        for a,b in((c,(c+d)/2),((c+d)/2,d)):quad(q,u0+i*w,u0+(i+1)*w,a,b,'glass',tint(GL,1+.35*rnd(q.k,f,i,a)),-.06,(.015,.02,.035))
        rod(q,u0+i*w,c,u0+i*w,d,.05,-.06,-.02,'#27405f','metal')
    for z in(c,(c+d)/2,d):rod(q,u0,z,u1,z,.05,-.06,-.02,'#27405f','metal')
    strip(q,u0,u1,d-1.35,d-.25,-.05,.12)
def lamps_(q,u0,u1,z,st=4.5,o=.0):
    """خط إنارة أفقي على مستوى الطابق مع كشافات صغيرة داكنة"""
    n=max(1,round((u1-u0)/st));w=(u1-u0)/n
    for i in range(n):
        for k in range(6):
            x=lambda t:u0+(i+t/6)*w;e=lambda t:1.0+2.6*math.exp(-min(t,6-t)/6*7);P=[q.P(x(k),z-.055,o+.05),q.P(x(k+1),z-.055,o+.05),q.P(x(k+1),z+.055,o+.05),q.P(x(k),z+.055,o+.05)];G=[tuple(v*e(t) for v in(1,.74,.40)) for t in(k,k+1,k+1,k)];q.m.poly(P,'emis','#e9cf98',G)
    for i in range(n+1):
        x=min(max(u0+i*w,u0+.12),u1-.12);r=sub(q,x,o);p=[r.P(-.06,z-.05,0),r.P(.06,z-.05,0),r.P(.06,z-.05,.26),r.P(-.06,z-.05,.26)];t=[(a,b,c+.13) for a,b,c in p];m=q.m
        m.poly(t,'metal',IR);m.poly(p[::-1],'metal',IR)
        for j in range(4):m.poly([p[j],p[(j+1)%4],t[(j+1)%4],t[j]],'metal',IR)
def crown(q,L,ops,lat_=(),sign=None):
    """التاج: جدار بفتحات نافذة ترى السماء من خلالها"""
    T=.55;z0,z1=Z1,ZT;c,d=Z1+.72,Z1+2.62;gl=lambda z:night(z,z0)+night(z,z1);r=Pl(q.m,q.P(L,0,-T),(-q.u[0],-q.u[1]),(-q.n[0],-q.n[1]));r.h=0;r.k=q.k+9
    for s,f in((q,lambda a,b:(a,b)),(r,lambda a,b:(L-b,L-a))):
        g=gl if s is q else None;slab(s,0,L,z0,c,gl=g);slab(s,0,L,d,z1,gl=g);x=0
        for a,b in sorted(f(a,b) for a,b in ops):slab(s,x,a,c,d,gl=g);x=b
        slab(s,x,L,c,d,gl=g)
    for i,(a,b) in enumerate(ops):
        reveal(q,a,b,c,d,T)
        if i in lat_:lat(q,a,b,c,d,-.34,-.22,False)
    q.m.poly([q.P(0,z1,.05),q.P(L,z1,.05),q.P(L,z1,-T-.05),q.P(0,z1,-T-.05)],'trav',ST);q.bar(0,z1-.09,L,z1-.09,.18,.05,'trav',tint(ST,1.05))
    lamps_(q,0,L,z1-.22,4.5,.05)
def arcwall(q,L,arch,top,o=.28,c=OC,lines=True):
    """قاعدة بعقود: arch=(مركز،عرض،بداية القوس،نوع)، وtop حافة علوية متدرجة [(u,z)...]"""
    q=sub(q,0,o);P=q.P;m=q.m;N=14;tp=lambda u:[z for a,z in top if a<=u+1e-6][-1];cuts=sorted({0,L,*[a for a,_ in top if a>0],*[v for a in arch for v in(a[0]-a[1]/2,a[0]+a[1]/2)]})
    gl=lambda z:1.35*math.exp(-abs(z-.1)/1.5)
    for u0,u1 in zip(cuts,cuts[1:]):
        w=[a for a in arch if a[0]-a[1]/2<=u0+1e-6 and a[0]+a[1]/2>=u1-1e-6];zt=tp(u0);z=0
        if w:
            uc,W,zs,_=w[0];R=W/2;z=math.ceil((zs+R+.05)/.36)*.36;f=lambda u:zs+math.sqrt(max(0,R*R-(u-uc)**2));k=max(2,round(N*(u1-u0)/W))
            for i in range(k):
                t0,t1=[uc-R*math.cos(math.pi*((u0-uc+R)/W+(u1-u0)/W*j/k)) for j in(i,i+1)];m.poly([P(t0,f(t0)),P(t1,f(t1)),P(t1,z),P(t0,z)],'trav',tint(c,.95+.08*rnd(i,uc)),[g3(gl(3)*.6)]*4)
        slab(q,u0,u1,z,zt,c,gl=gl,vr=.30);m.poly([P(u0,zt,0),P(u1,zt,0),P(u1,zt,-o-.02),P(u0,zt,-o-.02)],'trav',tint(c,1.1))
    for (a,za),(b,zb) in zip(top,top[1:]):   # جوانب الدرجات
        if za!=zb:l,h=min(za,zb),max(za,zb);X=[P(b,l,0),P(b,l,-o),P(b,h,-o),P(b,h,0)];m.poly(X if za>zb else X[::-1],'trav',c)
    for s in(0,L):X=[P(s,0,0),P(s,0,-o),P(s,tp(min(s,L-.01)),-o),P(s,tp(min(s,L-.01)),0)];m.poly(X if s else X[::-1],'trav',c)
    if lines:
        z=.62
        while z<8:
            ed=[(uc-(W/2 if z<zs else math.sqrt(max(0,W*W/4-(z-zs)**2))),uc+(W/2 if z<zs else math.sqrt(max(0,W*W/4-(z-zs)**2)))) for uc,W,zs,_ in arch if z<zs+W/2];x=0
            for a,b in ed+[(L,L)]:
                while x<a-.02:
                    e=min([a]+[t for t,_ in top if t>x+1e-6])
                    if tp(x)>z+.12:q.bar(x,z,e,z,.10,.045,'wood','#5d3120')
                    x=e
                x=b
            z+=1.02
    for uc,W,zs,kind in arch:
        R=W/2;D=1.0;O=[(uc+R,0),(uc+R,zs)]+[(uc+R*math.cos(math.pi*i/N),zs+R*math.sin(math.pi*i/N)) for i in range(1,N)]+[(uc-R,zs),(uc-R,0)]
        for p,s in zip(O,O[1:]):m.poly([P(*p),P(*s),P(*s,-D),P(*p,-D)],'trav',tint(c,.95),[g3(.25+1.25*math.exp(-max(0,zs+R-z)/2.2)) for _,z in(p,s,s,p)])
        m.poly([P(uc-R,.012,0),P(uc+R,.012,0),P(uc+R,.012,-D),P(uc-R,.012,-D)],'stone','#a89a86');fan=O[1:-1];r=sub(q,0,-D)
        warm=kind in('door','glass');m.poly([r.P(*p,.02) for p in fan],'metal','#1b232b',g3(.30) if warm else (.02,.02,.03))
        if kind=='shutter':
            quad(r,uc-R,uc+R,0,zs-.5,'metal','#a98f58',.02);z=.12
            while z<zs-.5:r.bar(uc-R,z,uc+R,z,.05,.05,'metal','#b89d66');z+=.145
            r.bar(uc-R,zs-.35,uc+R,zs-.35,.34,.12,'metal','#8d9296')
        elif kind in('fold','wood'):
            h=zs if kind=='wood' else 2.75;quad(r,uc-R,uc+R,0,h,'wood','#7c2c1e',.03);n=max(2,round(W/.62))
            for i in range(n+1):x=uc-R+W*i/n;rod(r,x,0,x,h,.07,.03,.10,'#93382a')
            for z in(.12,.95,1.75,h-.06):rod(r,uc-R,z,uc+R,z,.08,.03,.09,'#93382a')
            for i in range(n):x=uc-R+W*(i+.5)/n;quad(r,x-.18,x+.18,1.05,1.62,'wood','#5a1d14',.045);quad(r,x-.18,x+.18,1.86,h-.22,'wood','#5a1d14',.045)
            if kind=='fold':quad(r,uc-R,uc+R,h,zs,'glass','#141b22',.02);r.bar(uc-R,h+.08,uc+R,h+.08,.18,.12,'wood',WD)
        else:
            quad(r,uc-R,uc+R,0,zs,'metal','#1b232b',.02,[g3(.05),g3(.05),g3(.30),g3(.30)]);r.bar(uc-R,2.55,uc+R,2.55,.10,.08,'metal','#2a2522')
            for i in range(5 if W>2 else 3):x=uc-R+W*i/((5 if W>2 else 3)-1);r.bar(x,0,x,zs,.07,.07,'metal','#2a2522')
        rod(r,uc-R,zs,uc+R,zs,.10,.02,.09,'#2f211b')
        for i in range(1,6):t=math.pi*i/6;rod(r,uc,zs,uc+R*math.cos(t),zs+R*math.sin(t),.05,.02,.07,'#2f211b')
def rbox(q,uc,z0,z1,w=1.25,d=.42,o=.28):
    """رواشن صغير بين العقود"""
    r=sub(q,uc,o);m=q.m;P=r.P;c='#4f2c1f';a,b=-w/2,w/2
    for X in([P(a,z0,d),P(b,z0,d),P(b,z1,d),P(a,z1,d)],[P(b,z0,d),P(b,z0,0),P(b,z1,0),P(b,z1,d)],[P(a,z0,0),P(a,z0,d),P(a,z1,d),P(a,z1,0)],[P(a,z0,0),P(b,z0,0),P(b,z0,d),P(a,z0,d)]):m.poly(X,'wood',c)
    f=sub(r,0,d)
    for z,h in((z0+.05,.14),(z1-.05,.16),((z0+z1)/2,.10)):f.bar(a-.06,z,b+.06,z,h,.06,'wood','#6a3b29')
    for x in(a+.05,0,b-.05):f.bar(x,z0,x,z1,.08,.05,'wood','#6a3b29')
    for i in range(2):
        for j in range(2):
            x0=a+.12+i*(w/2-.04);x1=x0+w/2-.20;y0=z0+.18+j*((z1-z0)/2);y1=y0+(z1-z0)/2-.36
            for k in range(3):t=(k)/3;rod(f,x0+(x1-x0)*t,y0,x0+(x1-x0)*(t+1/3),y1,.035,0,.03,'#7d4a34');rod(f,x0+(x1-x0)*(t+1/3),y0,x0+(x1-x0)*t,y1,.035,0,.03,'#7d4a34')
    m.poly([P(a-.1,z1,0),P(a-.1,z1,d+.12),P(b+.1,z1,d+.12),P(b+.1,z1,0)],'wood',c);m.poly([P(a-.1,z1+.02,d+.12),P(b+.1,z1+.02,d+.12),P(b+.1,z1+.18,0),P(a-.1,z1+.18,0)],'wood','#6a3b29')
def rawshan(q,uc,z0):
    """روشن من طابقين في واجهة الساحة: سفلي مغلق وشرفة عليا بمظلة مسننة"""
    r=sub(q,uc,0);m=q.m;P=r.P;R1='#7b3323';R2='#964533';R3='#5c2419';w=2.9;a,b=-w/2,w/2
    def bx(u0,u1,z0,z1,d0,d1,c):
        for X in([P(u0,z0,d1),P(u1,z0,d1),P(u1,z1,d1),P(u0,z1,d1)],[P(u1,z0,d1),P(u1,z0,d0),P(u1,z1,d0),P(u1,z1,d1)],[P(u0,z0,d0),P(u0,z0,d1),P(u0,z1,d1),P(u0,z1,d0)],[P(u0,z0,d0),P(u1,z0,d0),P(u1,z0,d1),P(u0,z0,d1)],[P(u0,z1,d1),P(u1,z1,d1),P(u1,z1,d0),P(u0,z1,d0)]):m.poly(X,'wood',c)
    for lv,(zb,h) in enumerate(((z0,5.1),(z0+6.1,5.0))):
        for i in range(4):bx(a+.12*(3-i),b-.12*(3-i),zb-.9+i*.24,zb-.9+(i+1)*.24,0,.35+i*.27,R2 if i%2 else R1)   # كوابيل متدرجة
        D=1.2;bx(a,b,zb,zb+1.25,0,D,R1);f=sub(r,0,D)
        for z in(zb+.08,zb+1.2):f.bar(a-.05,z,b+.05,z,.16,.07,'wood',R2)
        n=6
        for i in range(n):x=a+w*(i+.5)/n;f.frame(x-.17,x+.17,zb+.28,zb+1.02,.05,.05,'wood',R2);rod(f,x-.15,zb+.3,x+.15,zb+1.0,.04,0,.03,R2);rod(f,x+.15,zb+.3,x-.15,zb+1.0,.04,0,.03,R2)
        zt=zb+h-1.2;quad(r,a+.1,b-.1,zb+1.25,zt,'wood',R3,.12)
        for x in(a+.07,a+w/3,b-w/3,b-.07):bx(x-.07,x+.07,zb+1.25,zt,D-.16,D,R2)
        for y in(.3,.72):
            for x in(a,b-.12):bx(x,x+.12,zb+1.25,zt,y,y+.10,R2)
        if not lv:   # السفلي بشيش
            for i in range(3):
                x0=a+.14+i*w/3;x1=x0+w/3-.2;z=zb+1.4
                while z<zt-.1:m.poly([P(x0,z,D-.04),P(x1,z,D-.04),P(x1,z+.10,D-.12),P(x0,z+.10,D-.12)],'wood',R1);z+=.14
        else:
            for i in range(9):x=a+.1+i*(w-.2)/8;f.bar(x,zb+1.25,x,zb+1.9,.05,.0+.03,'wood',R2)
            f.bar(a,zb+1.92,b,zb+1.92,.09,.05,'wood',R2)
        k=9;W2=w+.7;X=lambda i:-W2/2+W2*i/k   # مظلة مائلة بحافة مسننة
        m.poly([P(-W2/2,zt+.05,D+.55),P(W2/2,zt+.05,D+.55),P(w/2,zt+.95,0),P(-w/2,zt+.95,0)],'wood',R1);m.poly([P(-W2/2,zt+.03,D+.55),P(-w/2,zt+.93,0),P(w/2,zt+.93,0),P(W2/2,zt+.03,D+.55)],'wood',R3)
        for s in(-1,1):Y=[P(s*W2/2,zt+.05,D+.55),P(s*W2/2,zt+.05,0),P(s*w/2,zt+.95,0)];m.poly(Y if s>0 else Y[::-1],'wood',R1)
        g=sub(r,0,D+.55)
        for i in range(k):x0,x1=X(i),X(i+1);m.poly([g.P(x0,zt+.10,.0),g.P(x0,zt-.12,.0),g.P((x0+x1)/2,zt-.34,.0),g.P(x1,zt-.12,.0),g.P(x1,zt+.10,.0)],'wood',R2);m.poly([g.P(x0,zt+.10,-.03),g.P(x0,zt-.12,-.03),g.P((x0+x1)/2,zt-.34,-.03),g.P(x1,zt-.12,-.03),g.P(x1,zt+.10,-.03)][::-1],'wood',R2)
        g.bar(-W2/2,zt+.10,W2/2,zt+.10,.10,.05,'wood',R2)
def col(m,u0,u1,v0,v1,z0,z1,c=ST,glow=None):
    """عمود أو كمرة حجر بألواح"""
    for o,u,n,L,h in(((u0,v0),(1,0),(0,-1),u1-u0,ORG[0]+u0),((u1,v0),(0,1),(1,0),v1-v0,ORG[1]+v0),((u1,v1),(-1,0),(0,1),u1-u0,-(ORG[0]+u1)),((u0,v1),(0,-1),(-1,0),v1-v0,-(ORG[1]+v1))):
        q=Pl(m,(*o,0),u,n);q.h=h;q.k=int(u0*7+v0*13)%97+n[0]*3+n[1];slab(q,0,L,z0,z1,c,gl=glow,vr=.26)
    m.poly([(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1)],'trav',c);m.poly([(u0,v1,z0),(u1,v1,z0),(u1,v0,z0),(u0,v0,z0)],'trav',tint(c,.9),g3(.5) if glow else (0,0,0))
def pergola(m,u0,u1,v0,v1,z0,z1,mid=1):
    """إطار حجري مفتوح: أربعة أعمدة وكمرات، وكشافات سفلية على الأعمدة"""
    s=.55;b=.75;gl=lambda z:1.15*math.exp(-(z1-b-z)/.9) if z<=z1-b+.01 else .25
    for x in(u0,u1-s):
        for y in(v0,v1-s):col(m,x,x+s,y,y+s,z0,z1-b,glow=gl)
    col(m,u0,u1,v0,v0+s,z1-b,z1);col(m,u0,u1,v1-s,v1,z1-b,z1);col(m,u0,u0+s,v0+s,v1-s,z1-b,z1);col(m,u1-s,u1,v0+s,v1-s,z1-b,z1)
    for i in range(1,mid+1):x=u0+(u1-u0)*i/(mid+1);col(m,x-.2,x+.2,v0+s,v1-s,z1-b+.1,z1-.1)
def rail(m,p,q_,z):
    """درابزين أفقي بني"""
    p,q_=Vector(p),Vector(q_);L=(q_-p).length;u=(q_-p)/L;q=Pl(m,(p.x,p.y,0),(u.x,u.y),(u.y,-u.x));n=max(1,round(L/1.3))
    for i in range(n+1):x=min(max(i*L/n,.03),L-.03);q.bar(x,z,x,z+1.0,.05,.05,'metal','#6b3a2a')
    for k in range(6):q.bar(0,z+.18+k*.16,L,z+.18+k*.16,.028,.03,'metal','#6b3a2a')
def word(m,q,txt,uc,zc,W,H,d=.16,c='#33383a',font=None,mat='metal',g=(0,0,0),tol=4):
    """كلمة بحروف مجسمة بارزة، والخط الأساسي Aref Ruqaa (رخصة OFL)"""
    import uharfbuzz as hb,mapbox_earcut as ec
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from shapely.geometry import Polygon;from shapely.ops import unary_union
    F=font or os.environ.get('RUQAA','/tmp/f/package/files/aref-ruqaa-arabic-700-normal.woff2');t=TTFont(F);t.flavor=None;t.save('/tmp/ruqaa.ttf');t=TTFont('/tmp/ruqaa.ttf');gs=t.getGlyphSet();od=t.getGlyphOrder()
    f=hb.Font(hb.Face(open('/tmp/ruqaa.ttf','rb').read()));b_=hb.Buffer();b_.add_str(txt);b_.guess_segment_properties();hb.shape(f,b_);x=0;G=[]
    for i,p in zip(b_.glyph_infos,b_.glyph_positions):
        pen=DecomposingRecordingPen(gs);gs[od[i.codepoint]].draw(pen);cs=[];cu=[]
        for op,a in pen.value:
            if op=='moveTo':cu=[a[0]]
            elif op=='lineTo':cu.append(a[0])
            elif op=='curveTo':p0=cu[-1];cu+=[tuple((1-s)**3*p0[j]+3*(1-s)**2*s*a[0][j]+3*(1-s)*s*s*a[1][j]+s**3*a[2][j] for j in(0,1)) for s in(.25,.5,.75,1)]
            elif op=='qCurveTo':
                pts=list(a);p0=cu[-1]
                for j in range(len(pts)-1):
                    c1=pts[j];e=pts[j+1] if j==len(pts)-2 else tuple((pts[j][k]+pts[j+1][k])/2 for k in(0,1));cu+=[tuple((1-s)**2*p0[k]+2*(1-s)*s*c1[k]+s*s*e[k] for k in(0,1)) for s in(.33,.67,1)];p0=e
            elif op in('closePath','endPath') and len(cu)>2:cs.append(cu)
        sg=None
        for c_ in sorted(cs,key=lambda c_:-abs(Polygon(c_).area)):P_=Polygon([(x+p.x_offset+a,p.y_offset+b) for a,b in c_]).buffer(0);sg=P_ if sg is None else sg.symmetric_difference(P_)
        if sg is not None:G.append(sg)
        x+=p.x_advance
    S=unary_union(G).buffer(.5).simplify(tol);x0,y0,x1,y1=S.bounds;k=W/(x1-x0);h=H/(y1-y0);X=lambda p:(uc+(p[0]-(x0+x1)/2)*k,zc+(p[1]-(y0+y1)/2)*h)
    for pg in(S.geoms if hasattr(S,'geoms') else [S]):
        rs=[list(pg.exterior.coords)[:-1]]+[list(h.coords)[:-1] for h in pg.interiors];pts=[p for r in rs for p in r];tr=ec.triangulate_float64(np.array(pts,'f8'),np.cumsum([len(r) for r in rs]).astype('u4')).reshape(-1,3)
        for t3 in tr:
            a=[X(pts[i]) for i in t3];ar=(a[1][0]-a[0][0])*(a[2][1]-a[0][1])-(a[2][0]-a[0][0])*(a[1][1]-a[0][1]);a=a if ar>0 else a[::-1];m.poly([q.P(*p,d) for p in a],mat,c,g)
        for j,r in enumerate(rs):
            ar=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]));r=r if (ar>0)==(j==0) else r[::-1]
            for a,b in zip(r,r[1:]+r[:1]):a,b=X(a),X(b);m.poly([q.P(*a,0),q.P(*b,0),q.P(*b,d),q.P(*a,d)],mat,c)
def balad():
    m=M();W,S,E_,N=[side(m,k) for k in'WSEN'];bw=(B-V0)/4;bs=A/5;lit=lambda *a:rnd(*a)<.16
    # الواجهة الغربية على شارع الملك عبدالعزيز: من اليسار (الشمال) إلى اليمين (البوابة)
    for f in range(NF):
        for b in range(4):
            u0,u1=b*bw,(b+1)*bw
            if 1<=f<=3 and b==0:band(W,u0,u1,f,True)
            elif f in(4,5) and b==3 or f>=6 and b==2:band(W,u0,u1 if b==3 else u1+bw,f)
            elif f>=6 and b==3:continue
            elif f==0 and b>1:slab(W,u0,u1,Z0,Z0+FH)
            else:cell(W,u0,u1,f,lit('W',f,b))
        if f:lamps_(W,bw if f<4 and f>1 else 0,4*bw,Z0+f*FH)
    lamps_(W,0,4*bw,Z1)
    # واجهة الساحة الجنوبية
    for f in range(NF):
        for b in range(5):
            u0,u1=b*bs,(b+1)*bs
            if f>=4 and b==0:band(S,0,2*bs,f)
            elif f>=4 and b==1:continue
            elif b==2 and 2<=f<=5 or f==0 and b<2:slab(S,u0,u1,Z0+f*FH,Z0+(f+1)*FH,gl=lambda z,f=f:night(z,Z0+f*FH)+night(z,Z0+(f+1)*FH) if f else 0)
            else:cell(S,u0,u1,f,lit('S',f,b))
        if f:lamps_(S,0,A,Z0+f*FH,4.4)
    lamps_(S,0,A,Z1,4.4);rawshan(S,2.5*bs,Z0+2*FH+1.1)
    # الشرقية: عمودا شبابيك ثم كتلة حجر صماء، والشمالية نحو عمارة الملكة
    for f in range(NF):
        for b in range(2):cell(E_,b*bw,(b+1)*bw,f,lit('E',f,b))
        if f:lamps_(E_,0,2*bw,Z0+f*FH)
        for b in range(5):
            u0,u1=b*bs,(b+1)*bs
            if b<2:slab(N,u0,u1,Z0+f*FH,Z0+(f+1)*FH)
            elif b==4 and 1<=f<=3:band(N,u0,u1,f,True)
            else:cell(N,u0,u1,f,lit('N',f,b))
    X=sub(E_,0,.5);slab(X,2*bw,4*bw,0,ZT+.5);a=2*bw;m.poly([X.P(a,0,0),X.P(a,ZT+.5,0),X.P(a,ZT+.5,-3),X.P(a,0,-3)],'trav',ST);b=4*bw;m.poly([X.P(b,0,0),X.P(b,0,-3),X.P(b,ZT+.5,-3),X.P(b,ZT+.5,0)],'trav',ST);m.poly([X.P(a,ZT+.5,0),X.P(b,ZT+.5,0),X.P(b,ZT+.5,-3),X.P(a,ZT+.5,-3)],'trav',ST);Y=Pl(m,X.P(b,0,-3),(0,-1),(-1,0));Y.h=0;Y.k=5;slab(Y,0,2*bw,Z1,ZT+.5)
    # التاج واسم العمارة
    o=lambda x,n,w,g:[(x+i*(w+g),x+i*(w+g)+w) for i in range(n)];crown(W,4*bw,o(.75,2,1.55,.6)+o(4*bw-.75-3.7,2,1.55,.6));crown(S,A,o(.7,5,1.5,.62)+o(11.6,3,2.7,.75),(5,6,7));crown(E_,2*bw,o(.8,2,3.2,1.2),(0,1));crown(N,A,o(9.2,5,1.7,.85))
    word(m,W,'البـلد',2*bw,Z1+1.72,6.4,2.15)
    m.poly([(0,V0,Z1+.1),(A,V0,Z1+.1),(A,B,Z1+.1),(0,B,Z1+.1)],'conc','#b9ab92')
    for a in((13,18,15,20,2.4),(5,8,16,19,1.5),(6.2,8.6,9,11,1.2)):m.box(a[0],a[1],a[2],a[3],Z1+.1,Z1+.1+a[4],'conc','#cdbf9f' if a[4]>2 else '#c9c9c4',skip='b')
    # القاعدة
    arcwall(W,B,[(2.7,3.2,3.5,'shutter'),(6.6,1.75,2.55,'glass'),(10.6,3.2,3.5,'door'),(14.6,1.75,2.55,'glass'),(19.2,3.2,3.5,'door')],[(0,8.0),(3.2,7.55),(5.6,7.9),(7.2,8.15),(9.4,7.4),(20.4,7.2),(21.8,7.4)])
    for u in(6.6,14.6):rbox(W,u,4.5,6.7)
    s,e=side(m,'s'),side(m,'e')
    arcwall(s,PU,[(2.6,3.0,3.4,'door'),(6.9,1.7,2.55,'wood')],[(0,7.4),(4.6,7.55),(8.4,7.9)]);rbox(s,6.9,4.5,6.6)
    arcwall(e,V0,[(2.3,3.0,3.4,'fold')],[(0,7.9),(1.4,7.55)])
    q=sub(S,PU,0);LS=A-PU;pb=LS/3   # فوق محلات الذهب: دعامات حجر ولوح داكن
    slab(q,0,LS,Z0-.55,Z0,ST);slab(q,0,LS,4.2,4.45,ST)
    for i in range(4):x=min(max(i*pb,.4),LS-.4);slab(q,x-.4,x+.4,4.45,Z0-.55,ST)
    for i in range(3):a,b=(i*pb+.4 if i else .8),((i+1)*pb-.4 if i<2 else LS-.8);reveal(q,a,b,4.45,Z0-.55,.22);quad(q,a,b,4.45,Z0-.55,'metal','#2a2127',-.2);r=sub(q,0,-.2);r.frame(a+.18,b-.18,4.65,Z0-.75,.05,.03,'metal','#a8863f');r.star((a+b)/2,5.75,.55,'#a8863f',.04,8)
    col(m,-.28,0,-.28,0,0,7.4,OC);col(m,PU,PU+.28,-.28,0,0,7.9,OC);col(m,-.28,0,B,B+.12,0,7.6,OC)   # أركان القاعدة
    for q,L in((E_,2*bw),(N,A)):arcwall(q,L,[],[(0,7.6)],.12)
    # الشرفات المتدرجة عند ركن البوابة: صندوق بارز بشباكين، وركن مفتوح، ثم إطارات فوقه
    f1=Z0+FH;U=-1.9;bx0,bx1=2.6,11.4;zb=7.45;w=Pl(m,(U,bx1,0),(0,-1),(-1,0));w.h=-(ORG[1]+bx1);w.k=11;Lb=bx1-bx0;H=f1+.45;gl=lambda z:.25+1.9*math.exp(-(H-.55-z)/.75) if z<H-.5 else .2
    a_,b_=(.75,4.05),(4.75,8.05);c,d=Z0+.55,Z0+3.1;slab(w,0,Lb,zb,c,gl=gl);slab(w,0,Lb,d,H,gl=gl)
    for x0,x1 in((0,a_[0]),(a_[1],b_[0]),(b_[1],Lb)):slab(w,x0,x1,c,d,gl=gl)
    for a,b in(a_,b_):reveal(w,a,b,c,d,.3);lat(w,a,b,c,d,-.28,-.10,True,1)
    for v,n_ in((bx1,1),(bx0,-1)):y=Pl(m,(0,v,0) if n_>0 else (U,v,0),(-n_,0),(0,n_));y.h=0;y.k=12;slab(y,0,1.9,zb,H)
    m.poly([(U,bx1,zb),(0,bx1,zb),(0,0,zb),(U,0,zb)],'trav',tint(ST,.85),g3(.35));m.poly([(U,0,f1),(PU,0,f1),(PU,V0,f1),(U,V0,f1)],'stone','#a89a82');m.poly([(U,V0,f1),(0,V0,f1),(0,bx1,f1),(U,bx1,f1)],'stone','#a89a82');m.poly([(U,0,Z0),(2.6,0,Z0),(2.6,2.6,Z0),(U,2.6,Z0)],'stone','#a89a82')
    col(m,U,U+.3,bx0,bx1,f1,H);col(m,U,0,bx1-.3,bx1,f1,H)
    # الركن المفتوح تحت: إطار وفتحتان
    s_=.6;gg=lambda z:1.0*math.exp(-(Z0+2.7-z)/.9)
    col(m,U,2.6,0,2.6,zb,Z0-.02);col(m,U,U+s_,0,s_,Z0,Z0+2.7,glow=gg);col(m,2.6-s_,2.6,0,s_,Z0,Z0+2.7,glow=gg);col(m,U,2.6,0,s_,Z0+2.7,H);col(m,U,U+s_,s_,2.6,Z0+2.7,H);rail(m,(U+s_,.1),(2.6-s_,.1),Z0);rail(m,(U+.1,2.6),(U+.1,s_),Z0)
    y=Pl(m,(U,2.6,0),(1,0),(0,-1));y.h=ORG[0]+U;y.k=14;slab(y,0,4.5,Z0,f1,ST,o=.01);y=Pl(m,(2.6,2.6,0),(0,-1),(-1,0));y.h=0;y.k=15;slab(y,0,2.6,Z0,f1)
    # طابق القاعدة الأمامية: شباكان جنوبًا وواحد شرقًا
    y=sub(s,2.6,0);cell(y,0,3.5,0,1);cell(y,3.5,7.0,0,0);cell(e,0,V0,0,1);slab(s,2.6,PU,f1,H);slab(e,0,V0,f1,H);col(m,2.6,PU,0,.3,f1,H);col(m,PU-.3,PU,.3,V0,f1,H)
    lamps_(sub(s,2.6,0),0,7,f1+.05,3.5)
    pergola(m,U,3.3,2.6,8.4,H-.02,f1+FH+.1);pergola(m,5.0,PU,0,V0-.02,H-.02,f1+FH-.1);pergola(m,.1,4.3,.2,V0-.02,f1+FH+.08,f1+2*FH-.25)
    m.poly([(0,0,f1+FH+.09),(4.4,0,f1+FH+.09),(4.4,V0,f1+FH+.09),(0,V0,f1+FH+.09)],'trav',ST);col(m,0,4.4,0,V0-.02,f1+FH-.35,f1+FH+.08);col(m,0,.5,0,.5,H,f1+FH-.35,glow=gg);col(m,3.9,4.4,0,.5,H,f1+FH-.35,glow=gg)
    rail(m,(U+.1,bx1),(U+.1,8.4),H);rail(m,(U+.1,7.8),(U+.1,3.2),H);rail(m,(PU-.1,.55),(PU-.1,V0-.6),H);rail(m,(5.5,.1),(PU-.55,.1),H);rail(m,(.6,.3),(3.8,.3),f1+FH+.1)
    n=6   # شراع الظل
    P=[(4.4,.3,f1+FH+.5),(PU-.3,.3,f1+FH-.1),(PU-.3,V0,f1+FH+.7),(4.4,V0,f1+FH+1.5)]
    pt=lambda s,t:tuple((1-s)*(1-t)*P[0][k]+s*(1-t)*P[1][k]+s*t*P[2][k]+(1-s)*t*P[3][k]-(.7*math.sin(math.pi*s)*math.sin(math.pi*t) if k==2 else 0) for k in range(3))
    for i in range(n):
        for j in range(n):F=[pt(i/n,j/n),pt((i+1)/n,j/n),pt((i+1)/n,(j+1)/n),pt(i/n,(j+1)/n)];m.poly(F,'fabric','#b98d5e')
    return m
if __name__=='__main__':
    m=balad();print(len(m.F),'وجه',flush=True)
    d=smooth(bake(m,2.2,24 if len(sys.argv)<2 else int(sys.argv[1]),7,True),35);o=pack(d,0,(0,0),.50);json.dump(o,open('../b6/t/lm_balad.json','w'),separators=(',',':'));print(len(d['co'])//3,'مثلث',len(json.dumps(o))//1024,'KB',o['lo'],o['hi'])
