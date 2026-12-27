from core import *
from kiosk import Pl
PL='#efe9dc';PD='#d9d0be';GN='#1f5b3d';GD2='#2c7550';ST='#b9ab90';BR='#c98f35'
def seg(u,w,z1,rise,n=8):
    """قوس مفلطح: من اليمين إلى اليسار"""
    if rise>=w/2-1e-6:return [(u+w/2*math.cos(math.pi*i/n),z1-rise+rise*math.sin(math.pi*i/n)) for i in range(n+1)]
    R=(w*w/4+rise*rise)/(2*rise);a=math.asin(w/2/R);return [(u+R*math.sin(a-2*a*i/n),z1-R+R*math.cos(a-2*a*i/n)) for i in range(n+1)]
def bay(m,q,u0,u1,z0,z1,op,col=PL,mat='plas'):
    """حائط بفتحة واحدة. op=(u,w,za,zb,rise,kind) أو None"""
    P=lambda u,z,o=0:q.P(u,z,o)
    if not op:m.poly([P(u0,z0),P(u1,z0),P(u1,z1),P(u0,z1)],mat,col);return
    u,w,za,zb,rise,kind=op;A=seg(u,w,zb,rise);a,b=u-w/2,u+w/2;zs=zb-rise if rise else zb
    if za>z0+.001:m.poly([P(u0,z0),P(u1,z0),P(u1,za),P(u0,za)],mat,col)
    m.poly([P(u0,za),P(a,za),P(a,A[-1][1]),P(u0,A[-1][1])],mat,col);m.poly([P(b,za),P(u1,za),P(u1,A[0][1]),P(b,A[0][1])],mat,col)
    m.poly([P(u0,A[-1][1]),P(a,A[-1][1]),P(a,z1),P(u0,z1)],mat,col);m.poly([P(b,A[0][1]),P(u1,A[0][1]),P(u1,z1),P(b,z1)],mat,col)
    for p,s in zip(A,A[1:]):m.poly([P(s[0],s[1]),P(p[0],p[1]),P(p[0],z1),P(s[0],z1)],mat,col)
    d=-.62 if kind=='arc' else -.34;O=[(b,za)]+A+[(a,za)]
    for p,s in zip(O,O[1:]):m.poly([P(*p),P(*s),P(*s,d),P(*p,d)],mat,PD)
    m.poly([P(a,za),P(b,za),P(b,za,d),P(a,za,d)],mat,PD)
    if kind=='arc':   # ظهر العقد
        for p,s in zip(A,A[1:]):m.poly([P(p[0],p[1],d),P(s[0],s[1],d),P(s[0],z1,d),P(p[0],z1,d)],mat,col)
        for x0,x1 in((u0,a),(b,u1)):m.poly([P(x1,za,d),P(x0,za,d),P(x0,z1,d),P(x1,z1,d)],mat,col)
        return
    # إطار بارز وعتبة
    E=[(x,z) for x,z in O]
    for p,s in zip(E,E[1:]):q.bar(*p,*s,.13,.05,mat,'#f7f3ea')
    if kind=='win':q.bar(a-.12,za-.05,b+.12,za-.05,.10,.12,'stone',ST)
    m.poly([P(x,z,d+.01) for x,z in O],'wood','#16251c' if kind=='win' else GN,(.75,.5,.22) if kind=='win' and int(u*7+za*3)%3==0 else (0,0,0))
    class In(Pl):pass
    r=Pl(m,P(0,0,d+.02),q.u,q.n);r.o=P(0,0,d+.02)
    if kind=='win':
        for x in(a+.04,b-.04,u):r.bar(x,za,x,zs,.08,.06,'wood',GN)
        for z in(za+.04,za+(zs-za)*.5,zs-.02):r.bar(a,z,b,z,.08,.06,'wood',GN)
        for c,e in((a+.08,u-.04),(u+.04,b-.08)):
            z=za+.12
            while z<zs-.10:
                if abs(z-(za+(zs-za)*.5))>.06:r.bar(c,z,e,z,.055,.03,'wood',GD2)
                z+=.082
        for i in range(1,6):t=math.pi*i/6;r.bar(u,zs,u+w*.46*math.cos(t),zs+(rise-.03)*math.sin(t),.03,.04,'wood',GD2)
    else:
        for s_ in(-1,1):
            r.frame(*sorted((u+s_*.05,u+s_*(w/2-.10))),za+.12,zs-.05,.09,.06,'wood',GD2)
            for k in range(3):
                h=(zs-za-.35)/3;z=za+.22+k*h;x0,x1=sorted((u+s_*.18,u+s_*(w/2-.24)));r.frame(x0,x1,z,z+h-.16,.05,.05,'wood','#17452f');r.star((x0+x1)/2,z+h/2-.08,.13,GD2,.04,8)
            for k in range(6):r.star(u+s_*(w/2-.05),za+.3+k*.4,.022,BR,.07,4)
        for i in range(1,8):t=math.pi*i/8;r.bar(u,zs,u+w*.47*math.cos(t),zs+(rise-.06)*math.sin(t),.04,.05,'wood',GD2)
def onion(m,x,y,z,R,balls=4,n=24):
    pr=[(.86,0),(.93,.10),(1.0,.30),(1.02,.52),(.96,.78),(.82,1.02),(.60,1.24),(.36,1.42),(.18,1.56),(.09,1.68),(.06,1.78)]
    m.lathe(x,y,[(r*R,z+h*R) for r,h in pr],n,'plas','#f3eee2',rib=.035);m.lathe(x,y,[(R*.98,z-R*.16),(R*1.04,z-R*.12),(R*1.04,z-R*.02),(R*.88,z+.01)],n,'plas','#fbf8f0')
    h=z+1.74*R;r=R*.155
    for i in range(balls):
        m.lathe(x,y,[(r*math.sin(math.pi*k/8),h+r-r*math.cos(math.pi*k/8)) for k in range(9)],14,'metal',BR);h+=1.86*r;r*=.74
    m.cyl(x,y,h,h+R*.22,.014*R+.006,.004,6,'metal',BR)
def falah():
    m=M();Z1,Z2,ZP=4.7,9.2,10.15
    def face(o,u,n,L,k,skip=lambda i:False,win=(1.05,2.15),doors=()):
        q=Pl(m,o,u,n);w=L/k
        for i in range(k):
            a,b=-L/2+i*w,-L/2+(i+1)*w;c=(a+b)/2
            if skip(i):continue
            for f,(z0,z1) in enumerate(((0,Z1),(Z1,Z2))):bay(m,q,a,b,z0,z1,((c,1.25,z0,z0+2.75,.28,'door2') if i in doors else (c,win[0],z0+1.05,z0+1.05+win[1],.22,'win')))
        return q
    def trims(q,L,gap=None):
        S=[(-L/2,L/2)] if not gap else [(-L/2,-gap),(gap,L/2)]
        for a,b in S:
            q.bar(a,.28,b,.28,.56,.07,'stone','#c5b799');q.bar(a,Z1+.02,b,Z1+.02,.22,.10,'plas','#f7f3ea');q.bar(a,Z2+.04,b,Z2+.04,.26,.20,'plas','#f7f3ea');q.bar(a,Z2+.24,b,Z2+.24,.12,.28,'plas','#f7f3ea')
            m.poly([q.P(a,Z2+.3),q.P(b,Z2+.3),q.P(b,ZP),q.P(a,ZP)],'plas',PL);q.bar(a,ZP,b,ZP,.14,.07,'plas','#f7f3ea')
            n=max(1,round((b-a)/1.5))
            for i in range(n):x=a+(b-a)*(i+.5)/n;q.star(x,(Z2+ZP)/2+.14,.20,PD,.03,8)
    s=face((0,-12,0),(1,0),(0,-1),30,10,lambda i:i in(4,5));trims(s,30,3.0)
    e=face((15,0,0),(0,1),(1,0),24,8);trims(e,24);w=face((-15,0,0),(0,-1),(-1,0),24,8);trims(w,24)
    for x in(-11.5,11.5):q=face((x,12,0),(-1,0),(0,1),7,2);trims(q,7)
    # الجدران خلف الرواق: أبواب الفصول وشبابيكها
    c1=face((-8,4,0),(0,1),(1,0),16,5,doors=(0,2,4));c2=face((8,4,0),(0,-1),(-1,0),16,5,doors=(0,2,4));c3=face((0,-4,0),(-1,0),(0,1),16,5,doors=(1,3))
    for q,L in((c1,16),(c2,16),(c3,16)):
        m.poly([q.P(-L/2,Z2),q.P(L/2,Z2),q.P(L/2,ZP),q.P(-L/2,ZP)],'plas',PL)
    # الرواق على دعامات حجرية، طابقان
    G=2.3
    for f,(z0,z1) in enumerate(((0,Z1),(Z1,Z2))):
        for o,u,n,L,k in(((-8+G,(12-4+G)/2,0),(0,1),(1,0),16-G,4),((8-G,(12-4+G)/2,0),(0,-1),(-1,0),16-G,4),((0,-4+G,0),(-1,0),(0,1),16-2*G,4)):
            q=Pl(m,o,u,n);w=L/k
            for i in range(k):bay(m,q,-L/2+i*w,-L/2+(i+1)*w,z0,z1,(-L/2+(i+.5)*w,w-.75,z0+(0 if f==0 else .0),z0+3.75-(.3 if f else 0),(w-.75)/2*.8,'arc'))
            q.bar(-L/2,z1-.05,L/2,z1-.05,.2,.09,'plas','#f7f3ea')
            for i in range(k+1):q.bar(-L/2+i*w,z0+.1,-L/2+i*w,z0+2.3,.42,.03,'stone','#d3c5a5')
            if f:
                q.bar(-L/2,z0+.98,L/2,z0+.98,.09,.05,'wood',GN)
                for i in range(int(L/.16)):x=-L/2+.08+i*.16;q.bar(x,z0+.06,x,z0+.95,.035,.03,'wood',GD2)
            m.poly([q.P(-L/2,Z2-.001),q.P(L/2,Z2-.001),q.P(L/2,Z2+.55),q.P(-L/2,Z2+.55)],'plas',PL) if f else 0
    for x0,x1,y0,y1 in((-7.95,-8+G-.06,-3.95,11.94),(8-G+.06,7.95,-3.95,11.94),(-8+G,8-G,-3.95,-4+G-.06)):
        m.box(x0,x1,y0,y1,Z1-.22,Z1-.02,'wood','#6a4830');m.box(x0,x1,y0,y1,Z2-.02,Z2+.18,'wood','#6a4830');m.box(x0,x1,y0,y1,-.02,.10,'stone','#cdbf9f')
        for k in range(int(max(x1-x0,y1-y0)/.6)):
            if y1-y0>x1-x0:y=y0+.3+k*.6;[m.box(x0,x1,y-.05,y+.05,z-.36,z-.22,'wood','#5a3a26') for z in(Z1,Z2+.18)]
            else:x=x0+.3+k*.6;[m.box(x-.05,x+.05,y0,y1,z-.36,z-.22,'wood','#5a3a26') for z in(Z1,Z2+.18)]
    for x in(-8+G,8-G):
        for z0,z1 in((0,Z1),(Z1,Z2)):m.box(x-.3,x+.3,12-.02,12.02,z0,z1,'plas',PL)
    for x in((-15,-8),(8,15),(-15,15)):
        y=(-4,12) if x!=(-15,15) else(-12,-4);m.box(*x,*y,Z2+.1,Z2+.35,'plas','#cfc4ab')
    for a in((-15,-14.8,-12,12),(14.8,15,-12,12),(-15,-3,-12,-11.8),(3,15,-12,-11.8),(-15,-8,11.8,12),(8,15,11.8,12),(-8.2,-8,-4,12),(8,8.2,-4,12),(-8,8,-4.2,-4)):m.box(*a,Z2+.3,ZP,'plas',PL)
    # كتلة المدخل
    H=11.1;q=Pl(m,(0,-13.1,0),(1,0),(0,-1));bay(m,q,-3,3,0,5.1,(0,2.35,0,3.95,1.175,'door'))
    for c in(-1.7,0,1.7):bay(m,q,c-.85-(.45 if c<0 else 0),c+.85+(.45 if c>0 else 0),5.1,9.0,(c,.95,5.9,8.2,.475,'win'))
    m.poly([q.P(-3,9),q.P(3,9),q.P(3,H),q.P(-3,H)],'plas',PL)
    for s_ in(-1,1):sd=Pl(m,(s_*3,-12.55,0),(0,s_),(s_,0));m.poly([sd.P(-.55,0),sd.P(.55,0),sd.P(.55,H),sd.P(-.55,H)],'plas',PL)
    m.box(-3,3,-13.1,-8.4,H-.2,H,'plas','#e6ddc9');m.poly([(3,-8.4,ZP-1),(-3,-8.4,ZP-1),(-3,-8.4,H),(3,-8.4,H)],'plas',PL)
    for s_ in(-1,1):sd=Pl(m,(s_*3,-10.2,0),(0,s_),(s_,0));m.poly([sd.P(-1.85,Z2),sd.P(1.85,Z2),sd.P(1.85,H),sd.P(-1.85,H)],'plas',PL)
    q.bar(-3.05,H,3.05,H,.24,.18,'plas','#fbf8f0');q.bar(-3.05,9.0,3.05,9.0,.18,.12,'plas','#fbf8f0');q.bar(-3.0,5.12,3.0,5.12,.2,.12,'plas','#fbf8f0');q.frame(-2.75,2.75,9.35,10.75,.08,.05,'plas','#fbf8f0');q.lattice(-2.6,2.6,9.5,10.6,PD,.5)
    # الإطار المنقوش الداكن حول الباب بتاج ومدلاة كما في صور الباب
    CV='#4a2c22';C2='#7a3a2a'
    for s_ in(-1,1):
        u=s_*1.62;q.bar(u,0,u,4.05,.62,.10,'wood',CV);Pl(m,(0,-13.2,0),(1,0),(0,-1)).lattice(u-.26,u+.26,.55,3.8,'#a5522f',.26)
        q.bar(u,.22,u,.22,.8,.2,'stone','#8d7f68');q.star(u,4.0,.17,BR,.14,10)
    for p,s in zip(seg(0,2.62,4.08,1.31,14),seg(0,2.62,4.08,1.31,14)[1:]):q.bar(*p,*s,.16,.16,'wood',GN)
    q.bar(-1.22,0,-1.22,2.8,.18,.16,'wood',GN);q.bar(1.22,0,1.22,2.8,.18,.16,'wood',GN)
    q.bar(-1.95,4.28,1.95,4.28,.42,.14,'wood',CV);Pl(m,(0,-13.24,0),(1,0),(0,-1)).key(-1.85,1.85,4.17,4.39,BR)
    T=[(-1.55+3.1*i/16,4.5+.52*math.sin(math.pi*i/16)) for i in range(17)]
    for a,b in zip(T,T[1:]):m.poly([q.P(a[0],4.48,.12),q.P(b[0],4.48,.12),q.P(b[0],b[1],.12),q.P(a[0],a[1],.12)],'wood',C2);q.bar(*a,*b,.10,.17,'wood',CV)
    q.star(0,4.72,.17,'#b5402c',.16,14);q.star(0,4.72,.09,BR,.20,10)
    m.obj(bevbox(-1.7,1.7,-14.1,-13.1,0,.16,b=.02),'stone','#b7a98c')
    # القباب
    m.lathe(0,-10.7,[(2.35,H),(2.35,H+.25),(2.12,H+.3),(2.12,H+1.25),(2.3,H+1.32),(2.3,H+1.45)],8,'plas',PL,ph=math.pi/8)
    for i in range(8):
        t=i*math.pi/4;d=Pl(m,(2.02*math.cos(t),-10.7+2.02*math.sin(t),0),(-math.sin(t),math.cos(t)),(math.cos(t),math.sin(t)));A=[(.28,H+.45)]+seg(0,.56,H+1.12,.28,6)+[(-.28,H+.45)];m.poly([d.P(x,z,.012) for x,z in A][::-1] if False else [d.P(x,z,-.045) for x,z in A],'glass','#1d3a30',(1.2,.8,.35));[d.bar(*p,*s,.06,.0,'plas','#fbf8f0') for p,s in zip(A,A[1:])]
    onion(m,0,-10.7,H+1.62,2.15,5,28)
    for x in(-14.1,14.1):
        for y in(-11.1,11.1):m.lathe(x,y,[(.95,ZP-.6),(.95,ZP+.35),(1.02,ZP+.40),(1.02,ZP+.5)],8,'plas',PL,ph=math.pi/8);onion(m,x,y,ZP+.62,.88,3,18)
    # فناء: ساري علم ومقاعد وبئر قديم
    m.cyl(0,5,0,9.5,.06,.035,10,'metal','#c9c9c4');m.cyl(0,5,0,.35,.5,.45,12,'stone',ST)
    m.lathe(-4.0,9.2,[(.85,0),(.85,.8),(.92,.82),(.92,.92),(.66,.92),(.66,.2)],18,'stone','#c5b48f');m.lathe(-4,9.2,[(.66,.5),(0,.5)],18,'conc','#141414')
    for x in(-2.4,2.4):
        for y in(2.0,8.0):m.obj(bevbox(x-.9,x+.9,y-.2,y+.2,.40,.47,b=.01),'wood','#8a5a34');[m.box(x+k-.05,x+k+.05,y-.18,y+.18,0,.4,'metal','#333333') for k in(-.7,.7)]
    # لمبتا المدخل
    for s_ in(-1,1):m.obj(curve([(s_*2.55,-13.1,3.5),(s_*2.55,-13.5,3.75),(s_*2.55,-13.55,3.55)],.02,4,bres=1),'metal','#1b1b1b');m.lathe(s_*2.55,-13.55,[(.02,3.2),(.11,3.28),(.13,3.5),(.02,3.58)],8,'emis','#ffe2a6',g=(4,2.9,1.4))
    return m
def evegate():
    """بوابة مقبرة أمنا حواء: إطار خرساني بزاويتين مشطوفتين وباب حديد أخضر"""
    m=M();C='#a39d92';q=Pl(m,(0,0,0),(1,0),(0,-1));W,H=2.7,4.3;w,h,c=2.0,3.55,.55
    A=[(w,0),(w,h-c),(w-c,h),(-w+c,h),(-w,h-c),(-w,0)];B=[(W,0),(W,H),(W,H),(-W,H),(-W,H),(-W,0)]
    for (a,b),(x,y) in zip(zip(A,A[1:]),zip(B,B[1:])):m.poly([q.P(*b),q.P(*a),q.P(*x),q.P(*y)][::-1] if False else [q.P(*a),q.P(*x),q.P(*y),q.P(*b)],'conc',C);m.poly([q.P(*a),q.P(*b),q.P(*b,-1.9),q.P(*a,-1.9)],'conc','#8a847a');m.poly([q.P(*b),q.P(*a),q.P(*a,-1.9),q.P(*b,-1.9)],'conc','#8a847a')
    m.box(-W,W,0.0,2.0,H-.02,H,'conc','#b5afa3');m.box(-W,-W+.01,0,2.0,0,H,'conc',C);m.box(W-.01,W,0,2.0,0,H,'conc',C);m.poly([(W,2,0),(-W,2,0),(-W,2,H),(W,2,H)],'conc',C)
    m.poly([q.P(-w,0,-1.9),q.P(w,0,-1.9),q.P(w,h,-1.9),q.P(-w,h,-1.9)],'conc','#7d776d')
    G='#14603a';r=Pl(m,(0,1.88,0),(1,0),(0,-1));m.poly([r.P(-1.6,.03,.02),r.P(1.6,.03,.02),r.P(1.6,2.85,.02),r.P(-1.6,2.85,.02)],'metal',G);r.frame(-1.62,1.62,.03,2.87,.12,.08,'metal','#0f4a2c')
    for s_ in(-1,1):
        for i in range(2):
            for j in range(4):x0=s_*(.10+i*.74);x1=s_*(.76+i*.74);r.frame(*sorted((x0,x1)),.12+j*.68,.74+j*.68,.05,.05,'metal','#1a7547')
        r.bar(s_*.05,.9,s_*.05,1.5,.05,.10,'metal','#c9c9c4')
    r.bar(0,.03,0,2.85,.05,.07,'metal','#0f4a2c')
    # لوحة على قائمين، وكشك حراسة صغير
    for x in(3.75,5.25):m.cyl(x,-1.0,0,1.75,.05,.05,8,'metal','#c4c6c6');m.cyl(x,-1.0,0,.5,.09,.09,8,'conc','#d8d2c4')
    m.obj(bevbox(3.55,5.45,-1.05,-.98,1.05,1.80,b=.01),'metal','#eef2f5')
    X=8.0;m.lathe(X,-1.6,[(1.5,0),(1.5,1.05)],8,'plas','#e6dcc0',ph=math.pi/8);m.lathe(X,-1.6,[(1.58,1.05),(1.58,1.13),(1.45,1.13)],8,'wood','#6b5036',ph=math.pi/8);m.lathe(X,-1.6,[(1.42,1.13),(1.42,1.95)],8,'glass','#23323a',ph=math.pi/8)
    for i in range(8):t=math.pi/8+i*math.pi/4;m.box(X+1.44*math.cos(t)-.05,X+1.44*math.cos(t)+.05,-1.6+1.44*math.sin(t)-.05,-1.6+1.44*math.sin(t)+.05,1.1,1.95,'plas','#e6dcc0')
    m.lathe(X,-1.6,[(1.5,1.95),(1.75,2.0),(1.75,2.42),(0,2.95)],8,'plas','#2f6b4a',ph=math.pi/8);return m
def asadgate():
    """بوابة مقبرة الأسد: عقد أبيض وباب شبك حديد"""
    m=M();q=Pl(m,(0,0,0),(1,0),(0,-1));C='#ece4d2'
    for s_ in(-1,1):m.box(*sorted((s_*1.75,s_*2.55)),-.12,.62,0,4.2,'plas',C);m.box(*sorted((s_*1.68,s_*2.62)),-.19,.69,4.2,4.38,'plas','#f7f3ea');m.box(*sorted((s_*1.68,s_*2.62)),-.19,.69,0,.45,'stone','#b8a988');m.lathe(s_*2.15,.25,[(.36,4.38),(.42,4.6),(.30,4.95),(.05,5.15),(0,5.3)],12,'plas','#f7f3ea')
    bay(m,q,-1.75,1.75,2.2,4.6,(0,3.1,2.2,4.0,1.1,'arc'),C);m.box(-1.8,1.8,-.06,.66,4.6,4.75,'plas','#f7f3ea');m.box(-1.75,1.75,.0,.62,4.5,4.6,'plas',C)
    r=Pl(m,(0,.28,0),(1,0),(0,-1));K='#22352b'
    for s_ in(-1,1):
        r.frame(*sorted((s_*.03,s_*1.72)),.08,2.75,.07,.05,'metal',K);r.bar(s_*.03,1.35,s_*1.72,1.35,.06,.05,'metal',K)
        for i in range(12):x=s_*(.14+i*.135);r.bar(x,.08,x,2.95,.028,.03,'metal',K);r.star(x,3.0,.045,'#b48a34',.03,4)
    return m
def grave():
    m=M();import random;r=random.Random(4);n=14
    pr=[(1.0,0),(.9,.10),(.6,.19),(0,.22)]
    for (a,z),(b,y) in zip(pr,pr[1:]):
        for i in range(n):
            u,v=2*math.pi*i/n,2*math.pi*(i+1)/n;P=[(.38*a*math.cos(u),.98*a*math.sin(u),z),(.38*a*math.cos(v),.98*a*math.sin(v),z),(.38*b*math.cos(v),.98*b*math.sin(v),y),(.38*b*math.cos(u),.98*b*math.sin(u),y)];m.poly(P[:3] if b==0 else P,'conc',r.choice(['#b89d74','#ad926a','#c2a87f']))
    for y in(-1.05,1.05):m.obj(bevbox(-.15,.15,y-.06,y+.06,0,.40,b=.04),'conc','#a79c8a')
    return m
