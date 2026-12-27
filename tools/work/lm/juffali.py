from core import *
# مسجد الجفالي: المسقط من صورة القمر الصناعي (٢٥ قبة، صحن بقبة زجاجية، رواق جنوبي غربي، منارة شمالية شرقية) والتفاصيل من الصور الثلاث
W_='#dedad0';W2='#d2ccbf';G_='#aaa498';WD='#4a251d';WD2='#35190f';HW=9.0
def gl(z,k=1):t=max(0,1-z/9.5);return (.50*t*k+.05,.41*t*k+.042,.28*t*k+.03)
def cells(q,x0,x1,z0,z1,holes=(),mat='plas',c=W_,y=0):
    xs=sorted({x0,x1,*[v for h in holes for v in h[:2]]});zs=sorted({z0,z1,*[z for z in(2.2,4.6,7) if z0<z<z1],*[v for h in holes for v in h[2:4]]})
    for a,b in zip(xs,xs[1:]):
        for e,f in zip(zs,zs[1:]):
            mx,mz=(a+b)/2,(e+f)/2
            if any(h[0]<mx<h[1] and h[2]<mz<h[3] for h in holes):continue
            q.poly([(a,y,e),(b,y,e),(b,y,f),(a,y,f)],mat,c,[gl(e),gl(e),gl(f),gl(f)])
def joints(q,x0,x1,top,skip=(),y=0):
    z=1.5
    while z<top-.3:
        ss=[(x0,x1)]
        for a,b,e,f in skip:
            if e-.05<z<f+.05:ss=[t for s in ss for t in((s[0],min(s[1],a)),(max(s[0],b),s[1])) if t[1]-t[0]>.05]
        for a,b in ss:q.box(a,b,y-.008,y,z,z+.035,'plas',G_,skip='nwe')
        z+=1.5
def reveal(q,a,b,e,f,d,c=W2):
    for P in([(a,0,e),(b,0,e),(b,d,e),(a,d,e)],[(b,0,e),(b,0,f),(b,d,f),(b,d,e)],[(b,0,f),(a,0,f),(a,d,f),(b,d,f)],[(a,0,f),(a,0,e),(a,d,e),(a,d,f)]):q.poly(P,'plas',c)
def lattice(q,a,b,e,f,y,s=.17,lit=True):
    q.poly([(a,y+.10,e),(b,y+.10,e),(b,y+.10,f),(a,y+.10,f)],'glass','#2a2119',(1.0,.62,.28) if lit else (0,0,0))
    n=max(2,round((b-a)/s));m=max(2,round((f-e)/s))
    for i in range(n+1):x=a+(b-a)*i/n;w=.05 if i in(0,n) else .022;q.box(max(a,x-w),min(b,x+w),y,y+.05,e,f,'wood',WD,skip='ntb')
    for j in range(m+1):z=e+(f-e)*j/m;w=.05 if j in(0,m) else .022;q.box(a,b,y+.004,y+.05,max(e,z-w),min(f,z+w),'wood',WD,skip='nwe')
def butt(q,x,w=1.7,d=2.0,top=6.9):
    """دعامة مائلة: عريضة أسفلها وتذوب في الجدار أعلاها"""
    a,b=x-w/2,x+w/2;k=.45;zs=[0,2.3,4.6,top-.9]
    dep=lambda z:d*(1-z/top*.62)
    for e,f in zip(zs,zs[1:]):
        q.poly([(a,-dep(e),e),(b,-dep(e),e),(b,-dep(f),f),(a,-dep(f),f)],'plas',W_,[gl(e),gl(e),gl(f),gl(f)])
        q.poly([(a,0,e),(a,-dep(e),e),(a,-dep(f),f),(a,0,f)],'plas',W_,[gl(e,.6)]*2+[gl(f,.6)]*2);q.poly([(b,-dep(e),e),(b,0,e),(b,0,f),(b,-dep(f),f)],'plas',W_,[gl(e,.6)]*2+[gl(f,.6)]*2)
    z=zs[-1];y=-dep(z);q.poly([(a,y,z),(b,y,z),(b,0,top),(a,0,top)],'plas',W_,[gl(z),gl(z),gl(top),gl(top)]);q.poly([(a,0,z),(a,y,z),(a,0,top)],'plas',W_);q.poly([(b,y,z),(b,0,z),(b,0,top)],'plas',W_)
    for z in(1.5,3.0,4.5):q.box(a,b,-dep(z)-.03,-dep(z)+.02,z,z+.035,'plas',G_,skip='nwe')
def cuspwin(q,x):
    """شباك خشبي بعتبة عريضة وعنق علوي ضيق وقوس مفصّص أبيض فوقه"""
    lattice(q,x-.85,x+.85,1.25,4.45,.22);lattice(q,x-.46,x+.46,4.8,5.75,.22)
    q.box(x-1.28,x+1.28,-.10,.24,4.42,4.82,'wood',WD);q.box(x-1.0,x+1.0,-.06,.24,1.08,1.27,'wood',WD)
    P=[(-.62,5.72),(-.62,6.05),(-.50,6.15),(-.42,6.38),(-.20,6.48),(-.12,6.62),(0,6.74),(.12,6.62),(.20,6.48),(.42,6.38),(.50,6.15),(.62,6.05),(.62,5.72)]
    m=[(x+a,-.02,b) for a,b in P];q.obj(curve(m,.035,1,bez=False,bres=0),'plas','#ffffff')
def dome(m,x,y,z,r,drum=.45,h=1.02,n=32,fin=False,mat='plas',c=W_):
    g=(.17,.14,.095);pr=[(r+.1,z),(r+.1,z+drum),(r,z+drum)]
    for i in range(1,11):t=i/10;pr.append((r*math.cos(t*math.pi/2)**.97 if t<1 else .0,z+drum+r*h*(.80*math.sin(t*math.pi/2)+.20*t**3)))
    m.lathe(x,y,pr,n,mat,c,g=g)
    if fin:
        t=z+drum+r*h;m.lathe(x,y,[(.05,t-.1),(.05,t+.3),(.16,t+.45),(.05,t+.62),(.11,t+.8),(.04,t+.95),(.03,t+1.5),(0,t+1.55)],8,'metal','#4a3b26')
def star(q,cx,cz,r,n,y,w=.012,c='#c9c3b7'):
    """نجمة هندسية بارزة"""
    for k in range(n):
        for s in(1,-1):
            a=2*math.pi*k/n;b=a+s*2*math.pi*(3 if n==8 else 2)/n/1.0
            A,B=Vector((cx+r*math.cos(a),cz+r*math.sin(a))),Vector((cx+r*math.cos(b),cz+r*math.sin(b)));u=(B-A).normalized();n_=Vector((-u.y,u.x))*w
            if s>0:q.poly([(*(v:=A-n_)[:1],y,v[1]),((v:=B-n_)[0],y,v[1]),((v:=B+n_)[0],y,v[1]),((v:=A+n_)[0],y,v[1])],'plas',c)
def ringb(q,cx,cz,r0,r1,y,n=28,mat='plas',c='#cfc9bd',d=.03):
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;p=lambda r,t,o:(cx+r*math.cos(t),o,cz+r*math.sin(t));q.poly([p(r0,a,y-d),p(r1,a,y-d),p(r1,b,y-d),p(r0,b,y-d)][::-1] if 0 else [p(r0,b,y-d),p(r0,a,y-d),p(r1,a,y-d),p(r1,b,y-d)],mat,c);q.poly([p(r1,a,y-d),p(r1,a,y),p(r1,b,y),p(r1,b,y-d)],mat,c);q.poly([p(r0,b,y-d),p(r0,b,y),p(r0,a,y),p(r0,a,y-d)],mat,c)
def pyr(q,cx,cz,rx,rz,y,h,mat,c):
    P=[(cx-rx,y,cz),(cx,y,cz-rz),(cx+rx,y,cz),(cx,y,cz+rz)];t=(cx,y-h,cz)
    for a,b in zip(P,P[1:]+P[:1]):q.poly([a,b,t],mat,c)
def band(q,pts,w,y,step=.17):
    """شريط محفور بمعيّنات ومثلثات على طول مسار"""
    acc=0;L=[]
    for a,b in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b);l=(b-a).length;u=(b-a)/l;n=Vector((-u.y,u.x));P=lambda s,t,o=0:((a+u*s+n*t).x,y-o,(a+u*s+n*t).y)
        def Q(s0,s1,t0,t1,o,c):
            F=[P(s0,t0,o),P(s1,t0,o),P(s1,t1,o),P(s0,t1,o)];q.poly(F,'plas',c)
        Q(0,l,-w/2,w/2,.012,'#d3cdc1')
        for t in(-w/2,w/2-.018):Q(0,l,t,t+.018,.030,W_)
        k=max(1,round(l/step));
        for i in range(k):
            s=(i+.5)*l/k;h=l/k*.44;v=w*.36;T=P(s,0,.034)
            R=[P(s-h,0,.012),P(s,-v,.012),P(s+h,0,.012),P(s,v,.012)]
            for e,f in zip(R,R[1:]+R[:1]):q.poly([e,f,T],'plas',W_)
            for sg in(1,-1):
                R=[P(s+l/k/2-h*.7,sg*w*.42,.012),P(s+l/k/2+h*.7,sg*w*.42,.012),P(s+l/k/2,sg*w*.10,.012)];R=R if sg<0 else R[::-1];T2=P(s+l/k/2,sg*w*.30,.030)
                for e,f in zip(R,R[1:]+R[:1]):q.poly([e,f,T2],'plas',W_)
def leaf(w,h):
    """درفة باب بثلاث حشوات محفورة"""
    q=M();c='#5e2a22';c2='#7a3a2d';q.box(0,w,0,.09,0,h,'wood',c)
    for z0,z1,sq in((.32,1.36,1),(1.55,2.80,2),(2.98,3.86,1)):
        a,b=.18,w-.14;q.box(a-.02,b+.02,-.012,0,z0-.02,z1+.02,'wood',WD2,skip='n');cx,cz=(a+b)/2,(z0+z1)/2
        nx=round((b-a)/.075);nz=round((z1-z0)/.075);dx,dz=(b-a)/nx,(z1-z0)/nz
        for i in range(nx):
            for j in range(nz):
                if i in(0,1,nx-1,nx-2) or j in(0,1,nz-1,nz-2):pyr(q,a+(i+.5)*dx,z0+(j+.5)*dz,dx*.46,dz*.46,-.012,.022,'wood',c2)
        r=min(b-a,z1-z0)/2-.17;ringb(q,cx,cz,r-.02,r,-.012,24,'wood',c2,.022);ringb(q,cx,cz,r*.52,r*.52+.018,-.012,18,'wood',c2,.022)
        for k in range(6):
            t=math.pi/2+k*math.pi/3;u=Vector((math.cos(t),math.sin(t)));v=Vector((-u.y,u.x));f=lambda s,o,e:((cx+u.x*s*r+v.x*o*r),-.012-e,(cz+u.y*s*r+v.y*o*r))
            R=[f(.10,0,0),f(.30,-.13,0),f(.50,0,0),f(.30,.13,0)];T=f(.30,0,.03)
            for e,g in zip(R,R[1:]+R[:1]):q.poly([e,g,T],'wood',c2)
            t2=t+math.pi/6;pyr(q,cx+r*.74*math.cos(t2),cz+r*.74*math.sin(t2),r*.17,r*.17,-.012,.028,'wood',c2)
        for sx in(-1,1):
            for sz in(-1,1):X,Z=cx+sx*((b-a)/2-.24),cz+sz*((z1-z0)/2-.24);ringb(q,X,Z,.052,.066,-.012,12,'wood',c2,.02);pyr(q,X,Z,.036,.036,-.012,.026,'wood',c2)
    return q
def portal():
    """البوابة من الصورة: عرض الجدار -3.4..3.4، والقوس الثلاثي المفصّص، والباب الخشبي المحفور"""
    q=M();D=.95;H=HW+.05;s=.00475;top=8.39
    half=[(2.04,0),(2.04,5.82)]+[(1.0+1.04*math.cos(t),5.82+.62*math.sin(t)) for t in[math.pi/2*i/8 for i in range(1,9)]]+[(1.0,6.44),(1.0,7.2)]+[(1.0-(i/9)**1.75*1.0,7.2+1.19*math.sin(math.pi/2*(i/9)**.80)) for i in range(1,10)]
    half=[p for i,p in enumerate(half) if not i or Vector(p)-Vector(half[i-1])!=Vector((0,0))];half[-1]=(0,top);O=half+[(-x,z) for x,z in half[::-1][1:]]
    # الجدار حول القوس: شرائح من حافة القوس إلى الحد الخارجي
    X=3.4
    for sg in(1,-1):
        for (x0,z0),(x1,z1) in zip(half,half[1:]):
            if z1-z0<1e-4:continue
            P=[(sg*x0,0,z0),(sg*X,0,z0),(sg*X,0,z1),(sg*x1,0,z1)];q.poly(P if sg>0 else P[::-1],'plas',W_,[gl(z0),gl(z0),gl(z1),gl(z1)])
        a=[(0,0,top),(sg*X,0,top),(sg*X,0,H),(0,0,H)];q.poly(a if sg>0 else a[::-1],'plas',W_)
    for (x0,z0),(x1,z1) in zip(O,O[1:]):q.poly([(x0,0,z0),(x0,D,z0),(x1,D,z1),(x1,0,z1)][::-1] if 0 else [(x0,0,z0),(x1,0,z1),(x1,D,z1),(x0,D,z0)],'plas',W2,(.32,.26,.17))
    # خلفية التجويف مع فتحة الباب
    dw,dh=1.49,4.15;hs=[(-dw,dw,0,dh),(-.33,.33,5.36,6.32)]
    cells(q,-2.04,2.04,0,top,hs,y=D)
    for a,b,e,f in(hs[1],):
        for P in([(a,D,e),(b,D,e),(b,D+.1,e),(a,D+.1,e)],[(b,D,e),(b,D,f),(b,D+.1,f),(b,D+.1,e)],[(b,D,f),(a,D,f),(a,D+.1,f),(b,D+.1,f)],[(a,D,f),(a,D,e),(a,D+.1,e),(a,D+.1,f)]):q.poly(P,'plas',W2)
        q.box(a-.13,b+.13,D-.03,D,e-.14,e,'plas',W_);q.box(a-.13,b+.13,D-.03,D,f,f+.10,'plas',W_);q.box(a-.13,a,D-.03,D,e,f,'plas',W_);q.box(b,b+.13,D-.03,D,e,f,'plas',W_)
        q.box(a,b,D+.05,D+.1,e,f,'wood',WD);
        for j in range(8):
            for i in range(4 if j%2 else 5):
                x=a+.04+(i+(.5 if j%2 else 0))*.145;z=e+.08+j*.114
                if x<a+.04 or x>b-.03:continue
                q.poly([(x+.036*(1 if k%2 else .6)*math.cos(k*math.pi/8),D+.046,z+.036*(1 if k%2 else .6)*math.sin(k*math.pi/8)) for k in range(16)],'glass','#0d0605',(.8,.45,.18))
    # أسنان ركن الباب المدرّجة
    for sg in(1,-1):
        for i in range(4):x=dw-.05*(3-i)-.0;z=dh-.34+i*.085;a,b=sorted((sg*(dw-.05*(i+1)),sg*dw));q.box(a,b,D-.02,D+.45,z,z+.09,'plas',W_)
    for P in([(dw,D,0),(dw,D,dh),(dw,D+.5,dh),(dw,D+.5,0)],[(-dw,D,dh),(-dw,D,0),(-dw,D+.5,0),(-dw,D+.5,dh)],[(dw,D,dh),(-dw,D,dh),(-dw,D+.5,dh),(dw,D+.5,dh)]):q.poly(P,'plas',W2,(.2,.16,.1))
    lf=leaf(dw,dh);q.add(lf,Matrix.Translation((-dw,D+.38,0)));mr=M()
    for P,mt,c,g,u in leaf(dw,dh).F:mr.F.append(([(-x,y,z) for x,y,z in P][::-1],mt,c,g[::-1],u))
    q.add(mr,Matrix.Translation((dw,D+.38,0))@Matrix.Rotation(-.42,4,'Z'))
    q.poly([(-dw,D+2.4,0),(dw,D+2.4,0),(dw,D+2.4,dh),(-dw,D+2.4,dh)],'plas','#4a3a28',(.5,.3,.12))
    for P in([(-dw,D+.5,0),(-dw,D+2.4,0),(-dw,D+2.4,dh),(-dw,D+.5,dh)][::-1],[(dw,D+2.4,0),(dw,D+.5,0),(dw,D+.5,dh),(dw,D+2.4,dh)][::-1],[(-dw,D+.5,dh),(dw,D+.5,dh),(dw,D+2.4,dh),(-dw,D+2.4,dh)][::-1],[(-dw,D+.5,.01),(dw,D+.5,.01),(dw,D+2.4,.01),(-dw,D+2.4,.01)]):q.poly(P,'conc','#4a3a28',(.4,.25,.1));q.poly(P[::-1],'conc','#4a3a28',(.4,.25,.1))
    for i in range(3):q.lathe(.12,D+1.9,[(0,2.2+i*.16),(.06,2.24+i*.16),(.05,2.33+i*.16),(0,2.34+i*.16)],8,'emis','#ffe3a0',g=(4,2.7,1.1))
    for x,y in((-.09,D+.33),(.20,D+.27)):q.obj(curve([(x,y+.04,1.38),(x,y-.02,1.44),(x,y-.02,1.84),(x,y+.04,1.90)],.018,2,bres=1),'metal','#d9b04a');pyr(q,x,1.36,.05,.07,y+.04,.03,'metal','#d9b04a');pyr(q,x,1.92,.05,.07,y+.04,.03,'metal','#d9b04a')
    # الأشرطة المحفورة
    b=[(x+(.10 if x>1.02 or z>7.2 else .10)*(1),z) for x,z in half if z>=5.82]
    off=[]
    for i,(x,z) in enumerate(half[1:]):
        a=Vector(half[1:][max(0,i-1)]);c=Vector(half[1:][min(len(half)-2,i+1)]);t=(c-a).normalized();n=Vector((t.y,-t.x));off.append((x+n.x*.10,z+n.y*.10))
    off[-1]=(0,top+.12);seen=[off[0]]
    for p in off[1:]:
        if (Vector(p)-Vector(seen[-1])).length>.05:seen.append(p)
    band(q,seen,.17,0);band(q,[(-x,z) for x,z in seen[::-1]],.17,0)
    for sg in(1,-1):band(q,[(sg*2.31,4.60),(sg*2.31,8.78)],.17,0)
    band(q,[(2.40,8.87),(-2.40,8.87)],.17,0)
    for sg in(1,-1):ringb(q,sg*1.5,8.15-.0,.175,.19,0);star(q,sg*1.5,8.15,.17,8,-.018)
    ringb(q,0,6.95,.20,.225,D,28);star(q,0,6.95,.19,8,D-.018,.008);ringb(q,0,6.95,.075,.09,D,18)
    for k in range(20):t=k*math.pi/10;pyr(q,.145*math.cos(t),6.95+.145*math.sin(t),.016,.016,D,.02,'plas',W_)
    for sg in(1,-1):   # خرطوشتان
        cx=sg*1.13;P=[(-.61,5.36),(-.61,5.40),(-.50,5.58),(-.30,5.68),(-.10,5.65),(0,5.72),(.10,5.65),(.30,5.68),(.50,5.58),(.61,5.40),(.61,5.36),(-.61,5.36)];q.obj(curve([(cx+a,D-.004,z) for a,z in P],.010,0,bez=False,bres=0),'plas','#bdb7ab')
    # شريط الأشكال الثلاثية
    q.box(-1.93,1.93,D-.006,D,4.48,5.10,'plas','#b9b3a7',skip='n');r=.088;dx=r*math.sqrt(3)
    for j in range(5):
        for i in range(27):
            cx=-1.93+.08+(i+(j%2)*.5)*dx;cz=4.56+j*r*1.5
            if cx>1.86 or cz>5.05:continue
            for k in range(3):
                t=math.pi/2+k*2*math.pi/3+(math.pi if (i+j)%2 else 0)*0;u=Vector((math.cos(t),math.sin(t)));v=Vector((-u.y,u.x))*r*.34;e=Vector((cx,cz))+u*r*.93;c=Vector((cx,cz));P=[c-v,e-v,e+v,c+v]
                if min(p.y for p in P)<4.485 or max(p.y for p in P)>5.095 or abs(e.x)>1.92:continue
                q.poly([(p.x,D-.024,p.y) for p in P],'plas',W_)
    joints(q,-X,-2.45,H,());joints(q,2.45,X,H,())
    # العرائس المفرّغة أعلى الجدار
    for x0 in(-2.62,.14):
        for i in range(6):
            w=.413;a=x0+i*w;z=H;c=a+w/2
            def bar(P,h=.055):
                for (xa,za),(xb,zb) in zip(P,P[1:]):
                    d=Vector((xb-xa,zb-za)).normalized();n=Vector((-d.y,d.x))*h;F=[(xa-n.x,za-n.y),(xb-n.x,zb-n.y),(xb+n.x,zb+n.y),(xa+n.x,za+n.y)]
                    q.poly([(p[0],.02,p[1]) for p in F],'plas',W_);q.poly([(p[0],.20,p[1]) for p in F][::-1],'plas',W_)
                    for e,f in((F[3],F[2]),(F[1],F[0])):q.poly([(e[0],.20,e[1]),(f[0],.20,f[1]),(f[0],.02,f[1]),(e[0],.02,e[1])],'plas',W2)
            bar([(a,z),(a+.05,z+.16),(a+.15,z+.33),(c+.13,z+.47)]);bar([(a+w,z),(a+w-.05,z+.16),(a+w-.15,z+.33),(c-.13,z+.47)]);bar([(a+.02,z+.44),(a+w-.02,z+.44)],.05)
            for sg in(1,-1):q.poly([(c+sg*.06,.03,z+.47),(c+sg*.19,.03,z+.47),(c+sg*.20,.03,z+.66)][::sg],'plas',W_);q.poly([(c+sg*.06,.19,z+.47),(c+sg*.19,.19,z+.47),(c+sg*.20,.19,z+.66)][::-sg],'plas',W_)
    return q
def minaret(m,x,y):
    n=8;ph=math.pi/8;gw=(.26,.21,.14);L=lambda p,k=n,mat='plas',c=W_,f=ph,g=gw:m.lathe(x,y,p,k,mat,c,ph=f,g=g)
    m.box(x-2.15,x+2.15,y-2.15,y+2.15,0,13.6,'plas',W_,gw,skip='bt')
    for z in np.arange(1.5,13.5,1.5):m.box(x-2.16,x+2.16,y-2.16,y+2.16,z,z+.035,'plas',G_,skip='bt')
    L([(3.04,13.6),(2.2,15.0)],4,f=math.pi/4);L([(2.28,13.6),(2.05,17.3)])
    def corb(r0,r1,z,k):
        for i in range(k):
            a,b=r0+(r1-r0)*i/k,r0+(r1-r0)*(i+1)/k;L([(a,z+i*.36),(b,z+i*.36+.22),(b,z+i*.36+.36)])
            for j in range(16):t=j*math.pi/8+(.2 if i%2 else 0);m.cyl(x+b*.95*math.cos(t),y+b*.95*math.sin(t),z+i*.36+.02,z+i*.36+.22,.08,.17,5,'plas',W2)
        return z+k*.36
    def balc(r,z):
        L([(0,z),(r+.1,z)][::-1],g=(0,0,0));L([(r+.1,z),(r+.1,z+.18),(0,z+.18)])
        z+=.18
        for k in range(8):
            t0,t1=ph+k*math.pi/4,ph+(k+1)*math.pi/4;a,c=Vector((x+r*math.cos(t0),y+r*math.sin(t0))),Vector((x+r*math.cos(t1),y+r*math.sin(t1)));l=(c-a).length;u=(c-a)/l;nn=Vector((u.y,-u.x))*.03
            m.cyl(a.x,a.y,z,z+2.0,.06,.05,6,'wood',WD)
            def b_(s0,s1,z0,z1):
                for sg in(1,-1):
                    P=[(*(a+u*s0+nn*sg),z+z0),(*(a+u*s1+nn*sg),z+z0),(*(a+u*s1+nn*sg),z+z1),(*(a+u*s0+nn*sg),z+z1)];m.poly(P if sg>0 else P[::-1],'wood',WD)
            for q0,q1 in((.06,.16),(.62,.70),(1.02,1.14)):b_(0,l,q0,q1)
            for i in range(1,13):s=l*i/13;b_(s-.022,s+.022,.16,1.02)
            m.obj(curve([(*a,z+2.0),(*((a+c)/2),z+1.55),(*c,z+2.0)],.028,2,bres=0),'wood',WD)
    z=corb(2.05,2.75,17.3,4);balc(2.8,z);L([(1.72,z),(1.62,z+5.3)])
    for k in range(0,8,2):
        t=k*math.pi/4;d=Vector((-math.sin(t),math.cos(t)))*.17;P=Vector((x+1.60*math.cos(t),y+1.60*math.sin(t)));m.poly([(*(P-d),z+2.4),(*(P+d),z+2.4),(*(P+d),z+3.4),(*P,z+3.7),(*(P-d),z+3.4)],'glass','#1a120c')
    for q in(1.5,3,4.5):L([(1.70,z+q),(1.73,z+q),(1.73,z+q+.05),(1.68,z+q+.05)],c=G_,g=(0,0,0))
    z=corb(1.62,2.12,z+5.3,3);balc(2.15,z)
    L([(1.12,z),(1.05,z+2.7),(1.32,z+2.95),(1.32,z+3.15),(1.08,z+3.25)],20,f=0);L([(1.12,z+3.25),(1.12,z+3.7),(1.24,z+3.8),(1.24,z+3.95),(.98,z+4.05),(.66,z+5.6),(.30,z+7.4),(.07,z+8.7),(0,z+8.75)],20,f=0)
    m.lathe(x,y,[(.05,z+8.6),(.05,z+8.9),(.17,z+9.05),(.05,z+9.2),(.12,z+9.36),(.04,z+9.5),(.03,z+10)],8,'metal','#3a3024');m.obj(curve([(x-.12,y,z+10.38),(x-.17,y,z+10.18),(x,y,z+10),(x+.17,y,z+10.18),(x+.12,y,z+10.38)],.025,2,bres=0),'metal','#3a3024')
def juffali():
    m=M();U,V=38.,70.5;R=lambda a,x,y:Matrix.Translation((x,y,0))@Matrix.Rotation(a,4,'Z');par=HW+.0
    # الجدار الجنوبي: أربعة شبابيك ودعامات
    q=M();wx=[12.6,19.7,26.9,34.0];hs=[]
    for x in wx:hs+=[(x-.85,x+.85,1.25,4.45),(x-.46,x+.46,4.8,5.75)]
    cells(q,9.6,U,0,HW,hs);joints(q,9.6,U,HW,[(x-1.3,x+1.3,1,5.8) for x in wx])
    for h in hs:reveal(q,*h,.24)
    for x in wx:cuspwin(q,x)
    for x in(16.1,23.3,30.4):butt(q,x)
    butt(q,U-1.0,2.0,2.2,7.4);m.add(q,R(0,0,0))
    # الشرقي: شبابيك صغيرة علوية ودعامات والمحراب، ثم البوابة قرب المنارة
    q=M();P0,P1=52.6,59.4;hs=[]
    ew=[3.6+7.55*i for i in range(6)]
    for v in ew:
        for o in(-.8,.8):hs.append((v+o-.24,v+o+.24,5.1,6.3))
    cells(q,0,P0,0,HW,hs);cells(q,P1,V,0,HW);joints(q,0,P0,HW,[(v-1.1,v+1.1,5,6.4) for v in ew]);joints(q,P1,V,HW)
    for h in hs:reveal(q,*h,.2);lattice(q,*h,.18,.12);cx=(h[0]+h[1])/2;q.obj(curve([(cx-.3,-.02,6.3),(cx-.22,-.02,6.52),(cx,-.02,6.72),(cx+.22,-.02,6.52),(cx+.3,-.02,6.3)],.03,2,bres=0),'plas','#ffffff')
    for v in(.9,7.4,14.0,22.6,30,37.4,44.8):butt(q,v,1.8,2.0,7.0)
    q.lathe(18.6,0,[(1.9,0),(1.75,5.6),(1.2,6.9),(.5,7.5),(0,7.7)],20,'plas',W_,g=(.2,.16,.11))
    m.add(q,R(math.pi/2,U,0));m.add(portal(),R(math.pi/2,U,(P0+P1)/2))
    # الشمالي والغربي
    q=M();cells(q,0,U,0,HW);joints(q,0,U,HW);[butt(q,x,1.8,2.0,7.0) for x in(1,9.5,19,28.5)];m.add(q,R(math.pi,U,V))
    q=M();ws=[V-(3.6+7.55*i) for i in range(1,6)];hs=[]
    for v in ws:hs+=[(v-.85,v+.85,1.25,4.45),(v-.46,v+.46,4.8,5.75)]
    cells(q,0,V,0,HW,hs);joints(q,0,V,HW,[(v-1.3,v+1.3,1,5.8) for v in ws]);[reveal(q,*h,.24) for h in hs];[cuspwin(q,v) for v in ws]
    for i in range(1,7):butt(q,V-(-.1+7.55*i),1.7,1.8,6.9)
    for v in(1.2,10,19):butt(q,v,1.8,1.8,6.9)
    m.add(q,R(-math.pi/2,0,V))
    # السقف وحافته والقباب الخمس والعشرون
    m.poly([(0,0,HW-.35),(U,0,HW-.35),(U,37.6,HW-.35),(0,37.6,HW-.35)],'plas','#cfc8ba')
    def rim(x0,y0,x1,y1,t=.45):
        for a in((x0,x1,y0,y0+t),(x0,x1,y1-t,y1),(x0,x0+t,y0+t,y1-t),(x1-t,x1,y0+t,y1-t)):m.box(*a,HW-.36,HW+.02,'plas',W_,skip='b')
    rim(0,0,U,37.6);rim(0,37.6,U,V)
    for i in range(5):
        for j in range(5):
            x,y=4.5+i*7.25,3.95+j*7.45;dome(m,x,y,HW-.35,3.42)
            if j==0 or i in(0,4):
                for o in(-.5,.5):m.box(x+o-.13,x+o+.13,(.3 if j==0 else y-.2),(.55 if j==0 else y+.05),HW+.02,HW+.3,'metal','#5a564e')
    # الصحن: رواق يحيط به وقبة زجاجية مضلعة
    cx0,cx1,cy0,cy1=9.5,29.5,39.,58.2
    for a in((0,cx0,37.6,V),(cx1,U,37.6,V),(cx0,cx1,cy1,V),(cx0,cx1,37.6,cy0)):m.poly([(a[0],a[2],HW-.35),(a[1],a[2],HW-.35),(a[1],a[3],HW-.35),(a[0],a[3],HW-.35)],'plas','#cfc8ba')
    rim(cx0-.4,cy0-.4,cx1+.4,cy1+.4,.4);N=10;Z=lambda i,j:HW-.1+2.6*(1-((i/N*2-1)**2))**.8*(1-((j/N*2-1)**2))**.8 if 0<i<N and 0<j<N else HW-.1
    pt=lambda i,j:(cx0+(cx1-cx0)*i/N,cy0+(cy1-cy0)*j/N,Z(i,j))
    for i in range(N):
        for j in range(N):
            for T in((pt(i,j),pt(i+1,j),pt(i+1,j+1)),(pt(i,j),pt(i+1,j+1),pt(i,j+1))):m.poly(list(T),'glass','#6d8f96',(.35,.27,.14))
    for i in range(N+1):
        for ps in([pt(i,j) for j in range(N+1)],[pt(j,i) for j in range(N+1)]):m.obj(curve(ps,.05,0,bez=False,bres=0),'metal','#cfd2cf')
    dome(m,33.6,50.5,HW-.35,3.1,1.9,1.1,fin=True);dome(m,4.4,55.6,HW-.35,3.0,.4,.85)
    for k in range(8):t=k*math.pi/4+.2;d=Vector((-math.sin(t),math.cos(t)))*.24;P=Vector((33.6+3.22*math.cos(t),50.5+3.22*math.sin(t)));m.poly([(*(P-d),HW+.2),(*(P+d),HW+.2),(*(P+d),HW+1.0),(*P,HW+1.3),(*(P-d),HW+1.0)],'glass','#1a1410',(1.2,.8,.4))
    # الرواق الجنوبي الغربي: قبة، ومدخل مقوّس إلى الشرق
    pw,pd,h=9.6,9.0,8.4;q=M()
    cells(q,0,pw,0,h);joints(q,0,pw,h);butt(q,1.0,2.0,2.0,7.0);butt(q,pw-1.0,2.0,2.0,7.0);m.add(q,R(0,0,-pd))
    q=M();cells(q,0,pd,0,h);joints(q,0,pd,h);butt(q,pd-1.1,1.8,1.8,7.0);butt(q,pd*.45,1.6,1.6,6.8);m.add(q,R(-math.pi/2,0,0))
    q=M();c_=4.7;w=1.75;sp=3.4;A=[(w*math.cos(t)*(1 if abs(math.cos(t))>.0 else 1),sp+2.35*math.sin(t)**.92) for t in[math.pi/2*i/10 for i in range(11)]];A[-1]=(0,sp+2.55)
    for sg in(1,-1):
        e=pd if sg>0 else 0
        for z0,z1 in((0,2.2),(2.2,sp)):P=[(c_+sg*w,0,z0),(e,0,z0),(e,0,z1),(c_+sg*w,0,z1)];q.poly(P if sg>0 else P[::-1],'plas',W_,[gl(z0),gl(z0),gl(z1),gl(z1)])
        for (x0,z0),(x1,z1) in zip(A,A[1:]):P=[(c_+sg*x0,0,z0),(e,0,z0),(e,0,z1),(c_+sg*x1,0,z1)];q.poly(P if sg>0 else P[::-1],'plas',W_,[gl(z0),gl(z0),gl(z1),gl(z1)])
        P=[(c_,0,A[-1][1]),(e,0,A[-1][1]),(e,0,h),(c_,0,h)];q.poly(P if sg>0 else P[::-1],'plas',W_)
    F=[(c_+w,0)]+[(c_+x,z) for x,z in A]+[(c_-x,z) for x,z in A[::-1][1:]]+[(c_-w,0)]
    for (x0,z0),(x1,z1) in zip(F,F[1:]):q.poly([(x0,0,z0),(x1,0,z1),(x1,1.1,z1),(x0,1.1,z0)],'plas',W2,(.35,.28,.17))
    q.poly([(c_-w-1,1.1,0),(c_-w,1.1,0),(c_-w,1.1,6.2),(c_-w-1,1.1,6.2)][::-1],'plas',W2)
    # داخل الرواق: مضاء وله باب خشبي
    q.poly([(.9,6.8,0),(pd-.2,6.8,0),(pd-.2,6.8,6.6),(.9,6.8,6.6)],'plas','#efe8da',(.62,.46,.26));q.poly([(.9,1.1,6.6),(pd-.2,1.1,6.6),(pd-.2,6.8,6.6),(.9,6.8,6.6)][::-1],'plas','#efe8da',(.5,.38,.22))
    q.poly([(pd-.2,1.1,0),(pd-.2,6.8,0),(pd-.2,6.8,6.6),(pd-.2,1.1,6.6)][::-1],'plas','#efe8da',(.62,.46,.26));q.poly([(.9,6.8,0),(.9,1.1,0),(.9,1.1,6.6),(.9,6.8,6.6)][::-1],'plas','#efe8da',(.62,.46,.26))
    q.poly([(.9,1.1,.02),(pd-.2,1.1,.02),(pd-.2,6.8,.02),(.9,6.8,.02)],'conc','#c9c0b0',(.3,.22,.12))
    dq=leaf(1.3,3.86);q.add(dq,Matrix.Translation((c_-1.3,6.68,0)));q.add(leaf(1.3,3.86),Matrix.Translation((c_,6.68,0)));q.lathe(c_,3.9,[(0,4.6),(.32,4.8),(.36,5.05),(.1,5.3),(0,5.3)],10,'emis','#ffe3a8',g=(3.6,2.5,1.2));q.cyl(c_,3.9,5.3,6.6,.02,.02,4,'metal','#3a2a18',False)
    joints(q,c_+w+.1,pd,h);joints(q,0,c_-w-.1,h);m.add(q,R(math.pi/2,pw,-pd))
    m.poly([(0,-pd,h-.3),(pw,-pd,h-.3),(pw,0,h-.3),(0,0,h-.3)],'plas','#cfc8ba')
    for a in((0,pw,-pd,-pd+.4),(0,.4,-pd+.4,0),(pw-.4,pw,-pd+.4,0)):m.box(*a,h-.31,h+.02,'plas',W_,skip='b')
    dome(m,pw/2,-pd/2,h-.3,3.55)
    # كتلة المنارة
    minaret(m,33.9,66.4)
    m.box(-.35,U+.35,-.3,0,0,.18,'conc','#b7afa1',skip='nb')
    ip=MATS.index('plas');F=[]
    for P,mt,c,g,u in m.F:   # إضاءة ليلية متدرجة للزخارف والوصلات
        if mt==ip and not any(any(v) for v in g):
            n=(Vector(P[1])-Vector(P[0])).cross(Vector(P[2])-Vector(P[0]))
            if n.length and abs(n.normalized().z)<.9:g=[gl(p[2]) for p in P]
        F.append((P,mt,c,g,u))
    m.F=F
    return m
