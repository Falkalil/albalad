from core import *
# متحف البحر الأحمر من الصورة: جناحان بأركان مستديرة ووسط متراجع، دعامات وكرانيش، وشيش خشبي داكن بعقود قليلة الارتفاع
CR='#efe5d2';C2='#e2d3b8';WD='#4a2d22';WD2='#5a3828'
def bay(q,x0,x1,H,kind=0):
    """فتحات خليّة واحدة على y=0 نحو -y"""
    mid=(x0+x1)/2;W=x1-x0
    rows=[(1.0,5.2,.74),(6.3,8.5,.66),(9.6,13.3,.70),(13.9,15.3,.70)] if kind==0 else [(1.0,5.0,.62),(9.6,13.0,.62),(13.9,15.0,.55)]
    def arch(w,z0,z1,rise,N=8):
        return [(mid-w/2,z0),(mid+w/2,z0)]+[(mid+w/2*math.cos(math.pi*i/N) , z1-rise+rise*math.sin(math.pi*i/N)) for i in range(N+1)]
    zs=0;prev=0
    for z0,z1,k in rows:
        w=W*k;rise=min(.75,w*.14);P=arch(w,z0,z1,rise);d=.38
        # الجدار حول الفتحة: يمين ويسار وفوق العقد
        q.poly([(x0,0,prev),(x1,0,prev),(x1,0,z0),(x0,0,z0)],'plas',CR);q.poly([(x0,0,z0),(mid-w/2,0,z0),(mid-w/2,0,z1),(x0,0,z1)],'plas',CR);q.poly([(mid+w/2,0,z0),(x1,0,z0),(x1,0,z1),(mid+w/2,0,z1)],'plas',CR)
        top=P[2:]
        for a,b_ in zip(top,top[1:]):q.poly([(b_[0],0,b_[1]),(a[0],0,a[1]),(a[0],0,z1),(b_[0],0,z1)],'plas',CR)
        for a,b_ in zip(P,P[1:]+P[:1]):q.poly([(a[0],0,a[1]),(b_[0],0,b_[1]),(b_[0],d,b_[1]),(a[0],d,a[1])],'plas',C2)
        q.poly([(p[0],d,p[1]) for p in P],'wood',WD)
        # إطار وضلف وشرائح
        n=max(2,round(w/.95));ww=w/n;zt=z1-rise;hz=z0+(zt-z0)*.42 if z1-z0>3 else z0
        q.box(mid-w/2,mid+w/2,d-.13,d,zt-.07,zt+.07,'wood',WD2);q.box(mid-w/2,mid+w/2,d-.16,d,z0,z0+.12,'wood',WD2)
        if hz>z0:q.box(mid-w/2,mid+w/2,d-.13,d,hz-.06,hz+.06,'wood',WD2)
        for i in range(n+1):x=mid-w/2+i*ww;q.box(x-.045,x+.045,d-.12,d,z0,zt,'wood',WD2,skip='tb')
        for i in range(n):
            a=mid-w/2+i*ww+.06;c=a+ww-.12
            if z1-z0<2.4:
                q.poly([(a,d-.02,z0+.15),(c,d-.02,z0+.15),(c,d-.02,zt-.1),(a,d-.02,zt-.1)],'glass','#3a4448',(1.1,.72,.34) if (i+int(x0*3))%3 else (.1,.08,.06))
            else:
                z=hz+.12
                while z<zt-.12:q.poly([(a,d-.02,z+.10),(a,d-.09,z),(c,d-.09,z),(c,d-.02,z+.10)],'wood','#6b4433');z+=.15
                # عقد صغير وقضبان أسفل الضلفة
                q.poly([(a,d-.02,z0+.15),(c,d-.02,z0+.15),(c,d-.02,hz-.1),(a,d-.02,hz-.1)],'glass','#2a2020',(.75,.42,.16) if (i+int(x0))%2 else (.12,.08,.05))
                for j in range(5):xx=a+(c-a)*(j+.5)/5;q.box(xx-.012,xx+.012,d-.06,d-.03,z0+.12,hz-.08,'wood',WD2,skip='tb')
                for j in range(4):
                    t0,t1=math.pi*j/4,math.pi*(j+1)/4;r=(c-a)/2;xm=(a+c)/2;q.poly([(xm+r*math.cos(t1),d-.07,hz-.42+.32*math.sin(t1)),(xm+r*math.cos(t0),d-.07,hz-.42+.32*math.sin(t0)),(xm+r*math.cos(t0),d-.07,hz-.06),(xm+r*math.cos(t1),d-.07,hz-.06)],'wood',WD2)
        prev=z1
    q.poly([(x0,0,prev),(x1,0,prev),(x1,0,H),(x0,0,H)],'plas',CR)
def wall(m,L,bays,T,H=18.2,ground=0):
    q=M();x=0
    for w,k in bays:
        if k is None:q.poly([(x,0,0),(x+w,0,0),(x+w,0,H),(x,0,H)],'plas',CR)
        else:bay(q,x,x+w,H,k)
        x+=w
    x=0
    for w,k in bays+[(0,None)]:
        q.box(max(-.02,x-.42),min(L+.02,x+.42),-.28,.02,0,H+.45,'plas',C2,skip='nb');x+=w
    for z,h,o in((5.75,.38,.22),(8.95,.4,.24),(15.7,.42,.30),(H-.05,.22,.2)):q.box(0,L,-o,.02,z,z+h,'plas',C2,skip='n')
    # غسيل ضوء دافئ من أسفل الدعامات
    x=0
    for w,k in bays:
        for u in(.0,1.):pass
        x+=w
    m.add(q,T)
def museum():
    m=M();H=18.2;Wf=44.;D=33.;R=lambda a,x,y:Matrix.Translation((x,y,0))@Matrix.Rotation(a,4,'Z')
    rec=5.0;r=2.6;wing=15.6
    # الجناحان
    wall(m,wing-r,[(6.5,0),(6.5,0)],R(0,0,0));wall(m,wing-r,[(6.5,0),(6.5,0)],R(0,Wf-wing+r,0))
    # الركن المستدير لكل جناح
    for sx,cx in((1,wing-r),(-1,Wf-wing+r)):
        n=8;cy=r
        a0=-math.pi/2;ang=[a0+sx*math.pi/2*i/n for i in range(n+1)]
        P=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in ang]
        if sx<0:P=P[::-1]
        for j,(a,b_) in enumerate(zip(P,P[1:])):
            mid=2<=j<=5
            zz=[0,1,5,5.75,6.13,8.95,9.35,9.6,13,13.9,15,15.7,16.12,H]
            for z0,z1 in zip(zz,zz[1:]):
                op=mid and (z0,z1) in((1,5),(9.6,13),(13.9,15));band=(z0,z1) in((5.75,6.13),(8.95,9.35),(15.7,16.12))
                ex=.24 if band else -.25 if op else 0
                c=Vector((cx,cy));A,B_=[Vector(p) for p in(a,b_)];A,B_=[c+(v-c)*(1+ex/r) for v in(A,B_)]
                m.poly([(*A,z0),(*B_,z0),(*B_,z1),(*A,z1)],'wood' if op else 'plas',WD if op else C2 if band else CR,(.25,.13,.05) if op else (0,0,0))
                if band:
                    for z,fl in((z0,1),(z1,0)):
                        a2,b2=[c+(v-c)*(r/(r+.24)) for v in(A,B_)];Q=[(*A,z),(*B_,z),(*b2,z),(*a2,z)];m.poly(Q[::-1] if fl else Q,'plas',C2)
                if op:
                    k=int((z1-z0)/.16)
                    for t in range(k):z=z0+t*.16;a2,b2=[c+(v-c)*((r-.19)/(r-.25)) for v in(A,B_)];m.poly([(*a2,z),(*b2,z),(*B_,z+.12),(*A,z+.12)],'wood','#6b4433')
                    o1=lambda v:c+(v-c)*(r/(r-.25))
                    for z,up in((z0,1),(z1,0)):Q=[(*o1(A),z),(*o1(B_),z),(*B_,z),(*A,z)];m.poly(Q if up else Q[::-1],'plas',C2)
                    if j==2:m.poly([(*o1(A),z0),(*A,z0),(*A,z1),(*o1(A),z1)],'plas',C2)
                    if j==5:m.poly([(*B_,z0),(*o1(B_),z0),(*o1(B_),z1),(*B_,z1)],'plas',C2)
    # جنب الجناح إلى الوسط المتراجع
    for sx,x in((1,wing),(-1,Wf-wing)):
        a,c=(r,rec);Q=[(x,a,0),(x,c,0),(x,c,H),(x,a,H)];m.poly(Q if sx>0 else Q[::-1],'plas',CR)
    cw=Wf-2*wing;q=M();s=2.7
    bay(q,0,s,H,1);bay(q,cw-s,cw,H,1)
    # المدخل ولوحة الاسم فوقه
    a,c=s,cw-s;q.poly([(a,0,0),(a+.7,0,0),(a+.7,0,5.6),(a,0,5.6)],'plas',CR);q.poly([(c-.7,0,0),(c,0,0),(c,0,5.6),(c-.7,0,5.6)],'plas',CR);q.box(a+.7,c-.7,-.12,.3,4.4,5.6,'wood',WD2);q.poly([(a+.7,0,4.4),(c-.7,0,4.4),(c-.7,1.3,4.4),(a+.7,1.3,4.4)][::-1],'plas',C2);q.poly([(a+.7,1.3,0),(c-.7,1.3,0),(c-.7,1.3,4.4),(a+.7,1.3,4.4)],'glass','#3b3026',(1.5,1.05,.55))
    for x,k in((a+.7,1),(c-.7,-1)):q.poly([(x,0,0),(x,1.3,0),(x,1.3,4.4),(x,0,4.4)][::k],'plas',C2)
    for x in(a+.8,c-2.2):q.box(x,x+1.4,.25,.33,0,4.3,'wood',WD)
    q.poly([(a,0,5.6),(c,0,5.6),(c,0,9.6),(a,0,9.6)],'plas','#f6efe2',(.10,.08,.05));q.box(a+.5,c-.5,-.10,0,5.9,9.2,'plas','#f8f3e9',(.22,.17,.10),skip='n')
    for z0,z1,k in((9.6,13.3,1),(13.9,15.3,1)):
        q.poly([(a,0,z0-.0),(a+.6,0,z0),(a+.6,0,z1+.6),(a,0,z1+.6)],'plas',CR);q.poly([(c-.6,0,z0),(c,0,z0),(c,0,z1+.6),(c-.6,0,z1+.6)],'plas',CR);q.poly([(a+.6,.3,z0),(c-.6,.3,z0),(c-.6,.3,z1),(a+.6,.3,z1)],'wood',WD,(.3,.16,.06));q.poly([(a+.6,0,z1),(c-.6,0,z1),(c-.6,0,z1+.6),(a+.6,0,z1+.6)],'plas',CR);q.poly([(a+.6,.3,z1),(c-.6,.3,z1),(c-.6,0,z1),(a+.6,0,z1)],'plas',C2);q.poly([(a+.6,0,z0),(c-.6,0,z0),(c-.6,.3,z0),(a+.6,.3,z0)],'plas',C2)
        z=z0+.1
        while z<z1-.1:q.poly([(a+.6,.20,z),(c-.6,.20,z),(c-.6,.28,z+.11),(a+.6,.28,z+.11)],'wood','#6b4433');z+=.16
        for i in range(6):x=a+.6+(c-a-1.2)*i/5;q.box(x-.05,x+.05,.12,.3,z0,z1,'wood',WD2,skip='tb')
    q.poly([(a,0,15.9),(c,0,15.9),(c,0,H),(a,0,H)],'plas',CR)
    for x in(0,s,cw-s,cw):q.box(max(0,x-.3),min(cw,x+.3),-.22,.02,0,H+.45,'plas',C2,skip='nb')
    for z,h,o in((8.95+.65,.0,.0),(15.7,.42,.26)):
        if h:q.box(0,cw,-o,.02,z,z+h,'plas',C2,skip='n')
    m.add(q,R(0,wing,rec))
    # الجوانب والخلف
    wall(m,D,[(6.6,0)]*5,R(math.pi/2,Wf,0));wall(m,D,[(6.6,0)]*5,R(-math.pi/2,0,D));wall(m,Wf,[(7.333,0)]*6,R(math.pi,Wf,D))
    m.poly([(.3,rec+.3,H-.9),(Wf-.3,rec+.3,H-.9),(Wf-.3,D-.3,H-.9),(.3,D-.3,H-.9)],'plas','#b8ad9a');m.poly([(.3,.3,H-.9),(wing,.3,H-.9),(wing,rec+.3,H-.9),(.3,rec+.3,H-.9)],'plas','#b8ad9a');m.poly([(Wf-wing,.3,H-.9),(Wf-.3,.3,H-.9),(Wf-.3,rec+.3,H-.9),(Wf-wing,rec+.3,H-.9)],'plas','#b8ad9a')
    # المصطبة والدرج
    return m
def shafii():
    """منارة الشافعي المثمنة من الصورة: حجر مرجاني وتكاليل خشب، شرفتان خشبيتان، ورأس بصلي مضلّع"""
    m=M();s='#fff0d2';w='#4a2f1f';ph=math.pi/8;g=(0,0,0)
    m.box(-2.5,2.5,-2.5,2.5,0,6.5,'stone',s);oc=lambda p,mat='stone',c=s:m.lathe(0,0,p,8,mat,c,ph)
    oc([(2.75,6.5),(2.45,7.1),(2.38,13.2)])
    for z in(2.2,4.6):m.box(-2.54,2.54,-2.54,2.54,z,z+.14,'wood',w)
    for z in(8.6,10.6,12.4):oc([(2.42,z),(2.48,z),(2.48,z+.12),(2.42,z+.12)],'wood',w)
    # حطات مقرنصة متدرجة
    def corb(r0,r1,z,n):
        for i in range(n):
            a=r0+(r1-r0)*i/n;c=r0+(r1-r0)*(i+1)/n;h=.42;oc([(a,z+i*h),(c,z+i*h),(c,z+i*h+h*.62),(c-.03,z+(i+1)*h)])
            for k in range(24):t=k*math.pi/12+(.13 if i%2 else 0);R_=c*math.cos(math.pi/8)/math.cos(((t-ph)%(math.pi/4))-math.pi/8);x,y=R_*math.cos(t),R_*math.sin(t);m.cyl(x,y,z+i*h+.02,z+i*h+h*.6,.10,.17,6,'stone','#efdcb8')
        return z+n*.42
    def balc(r,z):
        oc([(0,z),(r+.12,z)][::-1],'wood','#3a241a');oc([(r+.12,z),(r+.12,z+.16),(0,z+.16)],'wood',w)
        for k in range(8):
            t0,t1=ph+k*math.pi/4,ph+(k+1)*math.pi/4;a,c=Vector((r*math.cos(t0),r*math.sin(t0))),Vector((r*math.cos(t1),r*math.sin(t1)));m.cyl(a.x,a.y,z+.16,z+1.55,.07,.07,6,'wood',w);m.cyl(a.x,a.y,z+1.55,z+1.72,.10,.02,6,'wood',w)
            L=(c-a).length;u=(c-a)/L;n=Vector((u.y,-u.x))*.03
            def bar(p,q,h=.05):
                P=[(p[0]*u+a),(q[0]*u+a)]
                for sg in(1,-1):
                    A,B_=[(P[0]+n*sg,p[1]),(P[1]+n*sg,q[1])];Q=[(*A[0],A[1]-h),(*B_[0],B_[1]-h),(*B_[0],B_[1]+h),(*A[0],A[1]+h)];m.poly(Q if sg>0 else Q[::-1],'wood',w)
            for z_ in(.3,.95,1.42):bar((0,z+z_),(L,z+z_))
            for i in range(1,14):
                x=L*i/14;m.poly([(*(a+u*(x-.025)+n),z+.3),(*(a+u*(x+.025)+n),z+.3),(*(a+u*(x+.025)+n),z+1.42),(*(a+u*(x-.025)+n),z+1.42)],'wood',w);m.poly([(*(a+u*(x+.025)-n),z+.3),(*(a+u*(x-.025)-n),z+.3),(*(a+u*(x-.025)-n),z+1.42),(*(a+u*(x+.025)-n),z+1.42)],'wood',w)
            bar((L*.3,z+.62),(L*.5,z+.92),.03);bar((L*.5,z+.92),(L*.7,z+.62),.03);bar((L*.3,z+.62),(L*.5,z+.34),.03);bar((L*.5,z+.34),(L*.7,z+.62),.03)
    z=corb(2.4,3.05,13.2,4);balc(3.1,z);oc([(1.95,z),(1.86,z+5.2)])
    for k in range(0,8,2):
        t=k*math.pi/4;r_=1.9*math.cos(math.pi/8)
        for o in(-.22,.22):
            x,y=(r_+.01)*math.cos(t)-o*math.sin(t),(r_+.01)*math.sin(t)+o*math.cos(t);d=Vector((-math.sin(t),math.cos(t)))*.14;P=Vector((x,y));m.poly([(*(P-d),z+2.6),(*(P+d),z+2.6),(*(P+d),z+3.5),(*P,z+3.75),(*(P-d),z+3.5)],'glass','#120d09')
    for q in(1.2,2.3,4.2):oc([(1.93,z+q),(1.98,z+q),(1.98,z+q+.11),(1.92,z+q+.11)],'wood',w)
    z=corb(1.88,2.35,z+5.2,4);balc(2.4,z)
    m.lathe(0,0,[(.95,z+.16),(.95,z+.7),(1.12,z+1.4),(1.18,z+1.9),(1.05,z+2.5),(.66,z+2.95),(.56,z+3.1),(.62,z+3.3),(.70,z+3.9),(.60,z+4.3),(.70,z+4.5),(.82,z+5.0),(.80,z+5.5),(.55,z+6.0),(.18,z+6.3),(.05,z+6.4)],24,'plas','#f7eedb',rib=.06)
    m.lathe(0,0,[(.05,z+6.3),(.05,z+6.6),(.2,z+6.75),(.05,z+6.92),(.04,z+7.1),(.15,z+7.25),(.04,z+7.4),(.03,z+7.9),(0,z+8)],10,'metal','#5b4a2c')
    return m
def mimar():
    """منارة بيضاء أسطوانية بشرفتين ورأس مخروطي، من الصورة"""
    m=M();w='#fbf6ec'
    m.box(-1.75,1.75,-1.75,1.75,0,11,'plas',w);
    for z in(4,7.2,9.6):m.box(-1.78,1.78,-1.78,1.78,z,z+.13,'wood','#6a4a34')
    m.lathe(0,0,[(2.42,11),(1.72,12.2)],4,'plas',w,ph=math.pi/4);n=28;L=lambda p,**k:m.lathe(0,0,p,n,'plas',w,**k)
    L([(1.62,12.0),(1.52,14.2)]);
    def b_(r,R,z):
        for i in range(3):
            a=r+(R-r)*(i+1)/3
            for k in range(n):t=(k+.5*(i%2))*2*math.pi/n;m.cyl(a*math.cos(t)*.95,a*math.sin(t)*.95,z+i*.26,z+i*.26+.2,.05,.11,5,'plas','#efe6d4')
            L([(r+(R-r)*i/3,z+i*.26),(a,z+i*.26+.2),(a,z+i*.26+.26)])
        z+=.78;L([(R,z),(R+.1,z+.05),(R+.1,z+.2),(R,z+.25),(R,z+1.05),(R+.08,z+1.08),(R+.08,z+1.2),(R-.12,z+1.2),(R-.12,z+.2),(0,z+.2)])
        for k in range(16):
            t=k*math.pi/8;d=Vector((-math.sin(t),math.cos(t)))*.11;P=Vector((math.cos(t),math.sin(t)))*(R+.012)
            for h in(.45,.75):m.poly([(*(P-d),z+h-.1),(*(P+d),z+h-.1),(*(P+d),z+h+.1),(*(P-d),z+h+.1)],'plas','#8d8270')
        return z+.2
    z=b_(1.52,2.05,14.2);L([(1.32,z),(1.24,z+4.3)]);
    for t in(0,math.pi/2,math.pi,-math.pi/2):P=Vector((math.cos(t),math.sin(t)))*1.3;d=Vector((-math.sin(t),math.cos(t)))*.13;m.poly([(*(P-d),z+2.2),(*(P+d),z+2.2),(*(P+d),z+2.9),(*(P-d),z+2.9)],'wood','#2a1a12')
    z=b_(1.24,1.7,z+4.3);L([(.98,z),(.94,z+1.9),(1.06,z+2.0),(1.06,z+2.15),(.8,z+3.0),(.42,z+4.2),(.08,z+5.0),(.05,z+5.1)])
    for t in(0,math.pi/2,math.pi,-math.pi/2):P=Vector((math.cos(t),math.sin(t)))*1.0;d=Vector((-math.sin(t),math.cos(t)))*.2;m.poly([(*(P-d),z+.2),(*(P+d),z+.2),(*(P+d),z+1.4),(*P,z+1.65),(*(P-d),z+1.4)],'wood','#2a1a12')
    m.lathe(0,0,[(.05,z+5.1),(.18,z+5.4),(.05,z+5.65),(.13,z+5.9),(.04,z+6.1),(.03,z+6.7)],10,'metal','#3a3430')
    ob=curve([(.0,0,z+6.7),(.24,0,z+6.92),(.14,0,z+7.2)],.03,bres=1);m.obj(ob,'metal','#3a3430');ob=curve([(.0,0,z+6.7),(-.24,0,z+6.92),(-.14,0,z+7.2)],.03,bres=1);m.obj(ob,'metal','#3a3430')
    return m
