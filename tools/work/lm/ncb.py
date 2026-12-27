from core import *
# برج البنك الأهلي: مثلث بثلاث واجهات من الترافرتين، وفتحات كبيرة داخلها حدائق معلقة وواجهات زجاجية
def ncb(A,B,C):
    """A غرب، B شرق، C جنوب (إحداثيات محلية)، عكس عقارب الساعة C,B,A"""
    m=M();H=122.;t='#b9ac95';A,B,C=map(Vector,(A,B,C))
    cen=(A+B+C)/3
    def facade(P,Q,opens,front):
        L=(Q-P).length;u=(Q-P)/L;n=Vector((u.y,-u.x))
        X=lambda s,o,z:(P.x+u.x*s+n.x*o,P.y+u.y*s+n.y*o,z)
        q=lambda s0,s1,z0,z1,mat='trav',c=t,o=0,g=(0,0,0):m.poly([X(s0,o,z0),X(s1,o,z0),X(s1,o,z1),X(s0,o,z1)],mat,c,g)
        zs=sorted({0,H-7.6,H-6.0,H,*[v for a in opens for v in a[2:]]});base=5.4 if front else 0
        # تقسيم الواجهة إلى ألواح مع الفتحات
        cuts=[0]+[v for v in zs if v>0]
        for z0,z1 in zip(cuts,cuts[1:]):
            op=[a for a in opens if a[2]<=z0 and a[3]>=z1]
            if z0==H-7.6:continue
            if op:s0,s1=op[0][:2];q(0,s0,z0,z1);q(s1,L,z0,z1)
            else:q(0,L,max(z0,base) if z0==0 else z0,z1)
        # صف الفتحات الصغيرة قرب القمة
        k=int(L/1.45);w=L/k
        for i in range(k):
            a=i*w;q(a,a+w*.36,H-7.6,H-6);q(a+w*.36,a+w,H-7.6,H-6,'glass','#1c1e20',-.9);m.poly([X(a+w*.36,0,H-7.6),X(a+w*.36,-.9,H-7.6),X(a+w*.36,-.9,H-6),X(a+w*.36,0,H-6)],'trav','#bdb5a6');m.poly([X(a+w*.36,-.9,H-7.6),X(a+w*.36,0,H-7.6),X(a+w,0,H-7.6),X(a+w,-.9,H-7.6)],'trav','#cfc7b8')
        # خطوط الحل بين الألواح
        for (z) in np.arange(4 if not front else 6.6,H-8,1.52*2):
            ss=[(0,L)]
            for a in opens:
                if a[2]<z<a[3]:ss=[(0,a[0]),(a[1],L)]
            for s0,s1 in ss:q(s0,s1,z,z+.035,'trav','#a59c8c',.006)
        for s0,s1,z0,z1 in opens:
            TH=1.5;D=(s1-s0)*.80
            for a,b_ in(((s0,z0),(s0,z1)),((s1,z1),(s1,z0)),((s1,z0),(s0,z0)),((s0,z1),(s1,z1))):
                m.poly([X(a[0],0,a[1]),X(b_[0],0,b_[1]),X(b_[0],-TH,b_[1]),X(a[0],-TH,a[1])][::-1],'trav','#d8d0c1')
            # مسننات أسفل الفتحة
            k=int((s1-s0)/1.15);w=(s1-s0)/k
            for i in range(k):q(s0+i*w+w*.3,s0+(i+1)*w,z0-1.05,z0-.35,'glass','#26241f',.012)
            # البئر المثلث الداخلي: واجهتان زجاجيتان تلتقيان في العمق
            mid=(s0+s1)/2;d0=X(s0,-TH,0);d1=X(s1,-TH,0);ap=X(mid,-TH-D,0);fl=3.72;n_=round((z1-z0)/fl);fl=(z1-z0)/n_
            for a,b_ in((d0,ap),(ap,d1)):
                va=Vector(a[:2]);vb=Vector(b_[:2]);ll=(vb-va).length;uu=(vb-va)/ll;nn=Vector((uu.y,-uu.x))
                Y=lambda s,o,z:(va.x+uu.x*s+nn.x*o,va.y+uu.y*s+nn.y*o,z)
                for f in range(n_):
                    z=z0+f*fl;kk=round(ll/1.5);ww=ll/kk
                    for i in range(kk):
                        lit=((i*5+f*7+int(z0))%9)<3
                        m.poly([Y(i*ww+.05,0,z+.9),Y((i+1)*ww-.05,0,z+.9),Y((i+1)*ww-.05,0,z+fl-.25),Y(i*ww+.05,0,z+fl-.25)],'glass','#30464f',(.85,.72,.46) if lit else (.05,.06,.07))
                    m.poly([Y(0,.0,z-.25),Y(ll,.0,z-.25),Y(ll,.0,z+.9),Y(0,.0,z+.9)],'metal','#272a2c')
                    # ممر صيانة ودرابزين كل دور
                    if f:m.poly([Y(0,.55,z),Y(ll,.55,z),Y(ll,0,z),Y(0,0,z)],'metal','#4a463f');m.poly([Y(0,.55,z-.12),Y(ll,.55,z-.12),Y(ll,.55,z),Y(0,.55,z)],'metal','#6a6356');m.poly([Y(0,.55,z+.85),Y(ll,.55,z+.85),Y(ll,.55,z+.93),Y(0,.55,z+.93)],'metal','#6a6356')
            m.poly([(*d0[:2],z0),(*ap[:2],z0),(*d1[:2],z0)][::-1],'trav','#c9c0b0',(.25,.2,.12))
            # السقف بأضلاع مثلثة
            m.poly([(*d0[:2],z1-.1),(*ap[:2],z1-.1),(*d1[:2],z1-.1)],'conc','#cfc8bb',(.30,.24,.15))
            a,b_,c_=(Vector(v[:2]) for v in(d0,ap,d1));N=4
            pt=lambda i,j:a+(b_-a)*i/N+(c_-a)*j/N
            for i in range(N):
                for j in range(N-i):
                    for p,r in((pt(i,j),pt(i+1,j)),(pt(i,j),pt(i,j+1)),(pt(i+1,j),pt(i,j+1))):
                        v=r-p;l=v.length;v/=l;w_=Vector((-v.y,v.x))*.28
                        for sg in(1,-1):
                            e=w_*sg;Q=[(p+e),(r+e)] if sg<0 else [(r+e),(p+e)];m.poly([(Q[0].x,Q[0].y,z1-1.0),(Q[1].x,Q[1].y,z1-1.0),(Q[1].x,Q[1].y,z1-.1),(Q[0].x,Q[0].y,z1-.1)],'conc','#c4bcae',(.2,.16,.1))
                        m.poly([(*(p-w_),z1-1.0),(*(p+w_),z1-1.0),(*(r+w_),z1-1.0),(*(r-w_),z1-1.0)],'conc','#d6cfc2',(.3,.24,.15))
            for s in(.24,.5,.76):   # نخيل الحديقة المعلقة
                x,y,_=X(s0+(s1-s0)*s,-TH-3.2-(2.5 if s==.5 else 0),0);m.cyl(x,y,z0,z0+.8,.9,1.0,8,'conc','#b9b0a0');m.cyl(x,y,z0+.8,z0+3.0,.16,.12,6,'wood','#6f5a42',False)
                for k in range(11):
                    a_=k*2.399;c1,s1_=math.cos(a_),math.sin(a_);w1=Vector((-s1_,c1,0))*.22;p0=Vector((x,y,z0+3));p1=p0+Vector((c1*1.1,s1_*1.1,.75-.12*(k%4)));p2=p0+Vector((c1*2.1,s1_*2.1,-.1-.25*(k%4)))
                    m.poly([p0,p1-w1,p2,p1+w1],'fabric','#3f6a34' if k%2 else '#527c3c')
        if front:   # المدخل والمظلة
            q(0,L,0,base,'glass','#22292c',-5,(.55,.46,.30));m.poly([X(0,3.2,base-.1),X(0,-5,base-.1),X(L,-5,base-.1),X(L,3.2,base-.1)],'trav','#d8d0c1',(.55,.45,.28))
            a,c_=L*.13,L*.87;m.poly([X(a,3.2,base+.8),X(c_,3.2,base+.8),X(c_,0,base+.8),X(a,0,base+.8)],'trav',t)
            for s0,s1,o in((a,c_,3.2),):q(s0,s1,base-.1,base+.8,'trav',t,o)
            for s in(a,c_):
                P4=[X(s,0,base-.1),X(s,3.2,base-.1),X(s,3.2,base+.8),X(s,0,base+.8)];m.poly(P4 if s==a else P4[::-1],'trav',t)
            for s0,s1 in((0,a),(c_,L)):q(s0,s1,0,base,'trav',t)
            for i in range(5):
                s=a+(c_-a)*(i+.5)/5;x,y,_=X(s,2.2,0);m.box(x-.55,x+.55,y-.55,y+.55,0,base,'trav','#e4dcca',skip='tb')
    LL=(B-C).length;facade(C,B,[(LL*.27,LL*.73,20,51),(LL*.27,LL*.73,80,107)],True)
    LL=(A-B).length;facade(B,A,[(LL*.24,LL*.70,50,83)],False)
    facade(A,C,[],False)
    m.poly([(*C,H-1),(*B,H-1),(*A,H-1)],'conc','#b9b2a5')
    for P,Q in((C,B),(B,A),(A,C)):
        u=(Q-P).normalized();n=Vector((-u.y,u.x))*.8;m.poly([(*Q,H),(*(Q+n),H),(*(P+n),H),(*P,H)][::-1],'trav',t);m.poly([(*(Q+n),H-1),(*(P+n),H-1),(*(P+n),H),(*(Q+n),H)][::-1],'trav','#cfc7b8')
    # نواة المصاعد على الضلع الخلفي
    u=(C-A).normalized();n=Vector((u.y,-u.x));p=(A+C)/2+n*4.5;w=8.5
    c=[p-u*w-n*4.6,p-u*w+n*3.2,p-u*(w-3)+n*6,p+u*(w-3)+n*6,p+u*w+n*3.2,p+u*w-n*4.6]
    for a,b_ in zip(c,c[1:]):m.poly([(*a,0),(*b_,0),(*b_,H+4),(*a,H+4)],'trav','#d9d1c2')
    m.poly([(*v,H+4) for v in c],'trav','#cfc7b8')
    return m
def garage(R=26):
    m=M();n=40
    for f in range(6):
        z=f*2.9
        m.lathe(0,0,[(R,z+.0),(R,z+1.25)],n,'conc','#cfc6b6');m.lathe(0,0,[(R,z+1.25),(R-.3,z+1.25),(R-.3,z)],n,'conc','#b9b0a1')
        if f:m.lathe(0,0,[(0,z-.02),(R-.3,z-.02)][::-1],n,'conc','#8f887c',g=(.16,.14,.09));
        m.lathe(0,0,[(0,z+.02),(R,z+.02)][::-1],n,'conc','#8a8377') if f else None
        for i in range(20):a=i*math.pi/10;m.box(math.cos(a)*(R-1.2)-.3,math.cos(a)*(R-1.2)+.3,math.sin(a)*(R-1.2)-.3,math.sin(a)*(R-1.2)+.3,z,z+2.9,'conc','#a79f91',skip='tb')
    m.lathe(0,0,[(R,17.4),(R,18.6),(R-.3,18.6),(R-.3,17.4),(0,17.4)],n,'conc','#cfc6b6')
    m.lathe(0,0,[(6.2,0),(6.2,31),(5.6,31),(5.6,30),(0,30)],10,'conc','#a08c74',ph=.2)
    return m
