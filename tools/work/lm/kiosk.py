from core import *
import random
G='#b98f34';DW='#3b1f16';DW2='#532c1d';ST='#c3c7ca'
def bb(m,a,mat='wood',c=DW,b=.012):m.obj(bevbox(*a,b=b),mat,c)
class Pl:
    """لوح رأسي: u على العرض، z للأعلى، o بروز للخارج"""
    def __init__(s,m,o,u,n):s.m,s.o,s.u,s.n=m,o,u,n
    def P(s,u,z,o=0):return (s.o[0]+s.u[0]*u+s.n[0]*o,s.o[1]+s.u[1]*u+s.n[1]*o,z)
    def bar(s,u0,z0,u1,z1,w,h,mat,c):
        L=math.hypot(u1-u0,z1-z0);
        if L<1e-6:return
        nx,nz=-(z1-z0)/L*w/2,(u1-u0)/L*w/2;Q=[(u0+nx,z0+nz),(u1+nx,z1+nz),(u1-nx,z1-nz),(u0-nx,z0-nz)][::-1]
        s.m.poly([s.P(a,b,h) for a,b in Q],mat,c)
        for i in range(4):a,b=Q[i],Q[(i+1)%4];s.m.poly([s.P(*a,0),s.P(*b,0),s.P(*b,h),s.P(*a,h)],mat,c)
    def key(s,u0,u1,z0,z1,c=G):
        """زخرفة المفتاح"""
        H=z1-z0;n=max(1,round((u1-u0)/H/1.05));w=(u1-u0)/n;t=H*.13;h=.012
        s.bar(u0,z0,u1,z0,t,h,'metal',c);s.bar(u0,z1,u1,z1,t,h,'metal',c)
        for i in range(n):
            x=u0+i*w;a=[(x+.12*w,z0),(x+.12*w,z0+.78*H),(x+.80*w,z0+.78*H),(x+.80*w,z0+.24*H),(x+.42*w,z0+.24*H),(x+.42*w,z0+.52*H)]
            for p,q in zip(a,a[1:]):s.bar(*p,*q,t,h,'metal',c)
    def frame(s,u0,u1,z0,z1,w,h,mat,c):
        for a in((u0,z0,u1,z0),(u0,z1,u1,z1),(u0,z0,u0,z1),(u1,z0,u1,z1)):s.bar(*a,w,h,mat,c)
    def star(s,u,z,r,c=G,h=.02,n=12):
        P=[(u+(r if i%2==0 else r*.76)*math.cos(math.pi*i/n),z+(r if i%2==0 else r*.76)*math.sin(math.pi*i/n)) for i in range(2*n)]
        for i in range(2*n):a,b=P[i],P[(i+1)%(2*n)];s.m.poly([s.P(u,z,h+.008),s.P(*a,h),s.P(*b,h)],'metal',c);s.m.poly([s.P(*a,0),s.P(*b,0),s.P(*b,h),s.P(*a,h)],'metal',c)
    def lattice(s,u0,u1,z0,z1,c,cell=.26):
        """نجمة ثمانية متكررة بارزة"""
        nu=max(1,round((u1-u0)/cell));nz=max(1,round((z1-z0)/cell));a,b=(u1-u0)/nu,(z1-z0)/nz;w=.012;h=.010
        for i in range(nu):
            for j in range(nz):
                x,y=u0+(i+.5)*a,z0+(j+.5)*b;A=[(x+a*.5*math.cos(t)*.98,y+b*.5*math.sin(t)*.98) for t in[math.pi/4*k for k in range(8)]]
                for k in range(8):s.bar(*A[k],*A[(k+3)%8],w,h,'wood',c)
                for cx,cy in((0,0),(a,0)):
                    pass
    def panel(s,u0,u1,z0,z1,stars=1,k=.09):
        s.key(u0+.03,u1-.03,z1-k,z1-.02);s.key(u0+.03,u1-.03,z0+.02,z0+k)
        I=.05+k;s.frame(u0+.05,u1-.05,z0+I,z1-I,.030,.028,'metal','#a57f2e');s.lattice(u0+.10,u1-.10,z0+I+.05,z1-I-.05,'#6d3d28')
        for i in range(stars):s.star(u0+(u1-u0)*(i+.5)/stars,(z0+z1)/2,min(.12,(z1-z0)*.2))
def bottle(m,x,y,z,c,h=.22,r=.035,cap='#e9e9e4'):m.lathe(x,y,[(r,z),(r,z+h*.62),(r*.42,z+h*.82),(r*.42,z+h*.9)],8,'glass',c);m.cyl(x,y,z+h*.88,z+h,r*.5,r*.5,8,'conc',cap)
def squeeze(m,x,y,z,c):m.lathe(x,y,[(.034,z),(.034,z+.16),(.02,z+.19),(.018,z+.2),(.004,z+.26)],9,'conc',c)
def pot(m,x,y,z,r,h,lid=True):
    m.lathe(x,y,[(r*.96,z),(r,z+.02),(r,z+h),(r*1.04,z+h+.015),(r*.97,z+h+.02)],22,'metal',ST)
    for k in range(1,5):m.lathe(x,y,[(r,z+h*k/5-.006),(r+.008,z+h*k/5),(r,z+h*k/5+.006)],22,'metal','#aeb3b6')
    if lid:m.lathe(x,y,[(r*.98,z+h+.02),(r*.80,z+h+.09),(r*.40,z+h+.14),(0,z+h+.15)],22,'metal','#d5d8da');m.lathe(x,y,[(.012,z+h+.14),(.012,z+h+.18),(.03,z+h+.19),(.03,z+h+.21),(0,z+h+.215)],8,'metal','#222222')
    for s_ in(-1,1):m.obj(curve([(x+s_*r,y-.05,z+h*.75),(x+s_*(r+.05),y,z+h*.78),(x+s_*r,y+.05,z+h*.75)],.008,4,bres=1),'metal','#9da2a5')
def heap(m,x,y,z,r,h,n,s,cols,rnd,mat='conc',fl=.8):
    for i in range(n):
        a=rnd.random()*6.283;q=math.sqrt(rnd.random())*r;t=1-(q/r)**2;px,py,pz=x+q*math.cos(a),y+q*math.sin(a),z+h*t;k=s*(.8+.4*rnd.random());m.lathe(px,py,[(k,pz),(k*.75,pz+k*fl*.8),(0,pz+k*fl)],6,mat,rnd.choice(cols),ph=a)
def lantern(m,x,y,z,r=.13):
    """فانوس فسيفساء معلق"""
    m.cyl(x,y,z+r*1.5,z+r*1.5+.22,.006,.006,5,'metal','#8a6a2c');m.lathe(x,y,[(.05,z+r*1.05),(.03,z+r*1.3),(0,z+r*1.5)],10,'metal','#8a6a2c')
    C=['#d8412c','#e8b13a','#2f8f86','#f2e3b0','#c9672a'];n=14;R=[(math.sin(math.pi*k/7)*r+.012,z-math.cos(math.pi*k/7)*r) for k in range(8)]
    for k in range(7):
        for i in range(n):
            u,v=2*math.pi*i/n,2*math.pi*(i+1)/n;(r0,z0),(r1,z1)=R[k],R[k+1];c=lin(C[(i*2+k*3)%5]);m.poly([(x+r0*math.cos(u),y+r0*math.sin(u),z0),(x+r0*math.cos(v),y+r0*math.sin(v),z0),(x+r1*math.cos(v),y+r1*math.sin(v),z1),(x+r1*math.cos(u),y+r1*math.sin(u),z1)],'emis',C[(i*2+k*3)%5],g=tuple(q*1.5+.10*w for q,w in zip(c,(1,.72,.35))))
    m.lathe(x,y,[(0,z-r-.07),(.02,z-r-.05),(.05,z-r*.98)],10,'metal','#8a6a2c')
    for i in range(9):t=i*.698;m.cyl(x+.05*math.cos(t),y+.05*math.sin(t),z-r-.10,z-r*.95,.003,.004,4,'metal','#b98f34')
def scallop(m,p,q,z0,z1,c,cell=.30,edge='#f1ece2'):
    """طرف مظلة متموّج بين نقطتين"""
    L=math.hypot(q[0]-p[0],q[1]-p[1]);n=max(2,round(L/cell))*6
    for i in range(n):
        f,g=i/n,(i+1)/n;d=lambda t:.055*abs(math.sin(math.pi*t*n/6));A=(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f);B=(p[0]+(q[0]-p[0])*g,p[1]+(q[1]-p[1])*g)
        m.poly([(*A,z0-d(f)),(*B,z0-d(g)),(*B,z1),(*A,z1)],'fabric',c);nx,ny=(B[1]-A[1])*.02/ (L/n),-(B[0]-A[0])*.02/(L/n)
        m.poly([(A[0]+nx*.15,A[1]+ny*.15,z0-d(f)-.012),(B[0]+nx*.15,B[1]+ny*.15,z0-d(g)-.012),(B[0]+nx*.15,B[1]+ny*.15,z0-d(g)+.006),(A[0]+nx*.15,A[1]+ny*.15,z0-d(f)+.006)],'fabric',edge)
def canopy(m,x,y,z0,z1,zt,inset,c):
    a=[(-x,-y),(x,-y),(x,y),(-x,y)];b=[(-x+inset,-y+inset),(x-inset,-y+inset),(x-inset,y-inset),(-x+inset,y-inset)]
    for i in range(4):j=(i+1)%4;m.poly([(*a[i],z1),(*a[j],z1),(*b[j],zt),(*b[i],zt)],'fabric',c);scallop(m,a[i],a[j],z0,z1,c)
    m.poly([(*p,zt) for p in b],'fabric',c);m.poly([(p[0]*.985,p[1]*.985,z1-.01) for p in a][::-1],'wood','#5a321f')
def balila():
    m=M();r=random.Random(5);W,D=2.3,1.15;RED='#a5162a'
    # القاعدة والواجهة المنقوشة
    for x0,x1,y0,y1 in((-W,W,-D,-D+.5),(-W,-W+.5,-D+.5,D),(W-.5,W,-D+.5,D)):m.box(x0,x1,y0,y1,.10,1.02,'wood',DW);m.box(x0+.03,x1-.03,y0+.03,y1-.03,0,.10,'wood','#24120c')
    for pl,L in((Pl(m,(0,-D),(1,0),(0,-1)),W),(Pl(m,(W,0),(0,1),(1,0)),D),(Pl(m,(-W,0),(0,-1),(-1,0)),D)):
        n=3 if L==W else 1;w=2*L/n
        for i in range(n):pl.panel(-L+i*w+.02,-L+(i+1)*w-.02,.12,.70,1)
        for i in range(n+1):u=min(L-.03,max(-L+.03,-L+i*w));pl.bar(u,.10,u,1.02,.06,.03,'wood',DW2)
        # شريط مضيء خلف زخرفة مفرغة
        a=[pl.P(-L+.05,.735,.006),pl.P(L-.05,.735,.006),pl.P(L-.05,.835,.006),pl.P(-L+.05,.835,.006)];m.poly(a,'emis','#fff1cf',g=(2.6,2.1,1.3));k=int(2*L/.10)
        for i in range(k):u=-L+.05+(2*L-.1)*(i+.5)/k;h=.05;pl.bar(u-h,.735,u+h,.835,.016,.014,'wood',DW);pl.bar(u-h,.835,u+h,.735,.016,.014,'wood',DW)
        for z in(.725,.845):pl.bar(-L,z,L,z,.02,.03,'metal','#8f6c2a')
        if L==W:
            pl.key(-L+.04,-1.2,.87,.99);pl.key(1.2,L-.04,.87,.99)
        else:pl.key(-L+.04,L-.04,.87,.99)
    for a in((-W-.05,W+.05,-D-.06,-D+.52,1.02,1.07),(-W-.05,-W+.52,-D+.5,D+.03,1.02,1.07),(W-.52,W+.05,-D+.5,D+.03,1.02,1.07)):bb(m,a,'metal','#a9adb0')
    # الأعمدة والسقف
    for x in(-W+.07,W-.07):
        for y in(-D+.07,D-.07):
            bb(m,(x-.07,x+.07,y-.07,y+.07,1.05,2.52),'wood',DW2)
            for z in(1.12,2.35):bb(m,(x-.085,x+.085,y-.085,y+.085,z,z+.05),'metal',G)
            for s_ in(-1,1):Pl(m,(x,y-.07 if y<0 else y+.07),(1,0),(0,-1 if y<0 else 1)).bar(s_*.035,1.25,s_*.035,2.3,.012,.01,'metal',G)
    for a in((-W,W,-D,-D+.12),(-W,W,D-.12,D),(-W,-W+.12,-D,D),(W-.12,W,-D,D)):bb(m,(*a,2.40,2.54),'wood',DW2)
    canopy(m,W+.55,D+.55,2.36,2.80,2.98,.62,RED)
    # إضاءة السقف وفوانيس الأركان
    m.box(-W+.2,W-.2,-.62,-.58,2.46,2.49,'metal','#eeeeee')
    for i in range(7):x=-1.8+i*.6;m.cyl(x,-.60,2.30,2.46,.035,.035,9,'metal','#151515');m.poly([(x+.03*math.cos(-t*math.pi/4),-.60+.03*math.sin(-t*math.pi/4),2.297) for t in range(8)],'emis','#fff3d6',g=(4,3.2,2))
    for x in(-W-.30,W+.30):
        for y in(-D-.25,D+.25):lantern(m,x,y,2.02,.13)
    for x in(-.75,.75):lantern(m,x,.62,2.05,.11)
    # الخزانة الخلفية
    bb(m,(-1.15,1.15,.80,1.12,0,2.36),'wood',DW2);b=Pl(m,(0,.80),(1,0),(0,-1));m.poly([b.P(-1.0,1.95,.004),b.P(1.0,1.95,.004),b.P(1.0,2.22,.004),b.P(-1.0,2.22,.004)],'emis','#ffe9b8',g=(2.4,1.8,.9));b.lattice(-1.0,1.0,1.95,2.22,DW,.14);b.key(-1.08,1.08,2.25,2.34)
    m.poly([b.P(-1.0,1.02,.004),b.P(1.0,1.02,.004),b.P(1.0,1.9,.004),b.P(-1.0,1.9,.004)],'wood','#2a130c')
    for z in(1.05,1.34,1.62):
        m.box(-1.0,1.0,.60,.80,z,z+.02,'wood','#8a5a34')
        for i in range(15):bottle(m,-.93+i*.133,.70,z+.02,r.choice(['#7d1420','#c8641e','#d59a22','#2f6d33','#5a1330','#e2d9bd']),.23,.036,r.choice(['#e8e2d0','#c02a2a','#d8a52c']))
    # ثلاجتا العرض
    for sx in(-1,1):
        x=sx*1.72;K='#121314'
        for dx in(-.27,.27):
            for dy in(-.2,.2):m.box(x+dx-.015,x+dx+.015,-.86+dy-.015,-.86+dy+.015,1.07,1.92,'metal',K)
        for z in(1.07,1.34,1.61,1.90):m.box(x-.285,x+.285,-1.075,-.645,z,z+.02,'metal',K if z in(1.07,1.90) else '#cfd6da')
        m.box(x-.27,x-.262,-1.05,-.67,1.1,1.88,'emis','#eaf4ff',g=(1.5,1.7,1.9));m.box(x+.262,x+.27,-1.05,-.67,1.1,1.88,'emis','#eaf4ff',g=(1.5,1.7,1.9))
        for z in(1.09,1.36,1.63):
            for i in range(5):
                for j in range(2):bottle(m,x-.2+i*.1,-.98+j*.16,z,('#d9560f' if sx>0 else '#e9eef0') if z<1.5 else ('#e9eef0' if sx>0 else '#7c1226'),.21,.036)
    # قدور البليلة والأدوات
    pot(m,.62,-.92,1.07,.23,.24);pot(m,.05,-.92,1.07,.19,.20,False);m.cyl(.05,-.92,1.2,1.215,.17,.17,16,'conc','#c79a52');heap(m,.05,-.92,1.205,.17,.07,150,.013,['#d8b06a','#e3c07e','#c99a50'],r)
    m.obj(curve([(.12,-.90,1.26),(.24,-.80,1.42),(.32,-.72,1.50)],.007,3,bres=1),'metal',ST)
    for i,(c,h) in enumerate((('#8f1f1a',.05),('#5c8f2c',.05),('#d9a62a',.05),('#e9e2cd',.05))):x=-.95+i*.19;m.lathe(x,-.94,[(.055,1.07),(.08,1.13),(.074,1.13)],14,'metal',ST);heap(m,x,-.94,1.115,.07,.04,34,.012,[c],r)
    for x in(-1.25,-1.13):m.lathe(x,-.80,[(.036,1.07),(.05,1.42),(.053,1.42),(0,1.425)],12,'conc','#f4f3ee')
    for i in range(3):squeeze(m,.98+i*.09,-.95,1.07,['#c9241c','#e6b41f','#3f7d2c'][i])
    for i in range(3):   # أكواب عصير
        x=-1.32+i*.10;m.lathe(x,-1.05,[(.028,1.07),(.04,1.20),(0,1.20)],12,'glass',['#6b1018','#a8461a','#6b1018'][i]);m.lathe(x,-1.05,[(.042,1.20),(.036,1.235),(0,1.25)],12,'glass','#e8eef0');m.cyl(x+.01,-1.05,1.2,1.34,.004,.004,5,'conc','#f0f0f0')
    # حبال وأعمدة قصيرة
    P=[-2.55,-1.35,1.35,2.55]
    for x in P:bb(m,(x-.07,x+.07,-2.02,-1.88,0,.86),'wood',DW);q=Pl(m,(x,-2.02),(1,0),(0,-1));q.frame(-.055,.055,.06,.80,.012,.01,'metal',G);bb(m,(x-.10,x+.10,-2.05,-1.85,.86,.89),'wood',DW2);m.lathe(x,-1.95,[(.13,.89),(0,.95)],4,'wood',DW2,ph=math.pi/4)
    for a,c in((-2.48,-1.42),(1.42,2.48)):m.obj(curve([(a+(c-a)*i/6,-1.95,.76-.26*(1-(i/3-1)**2)) for i in range(7)],.017,3,bres=1),'fabric','#c9a559')
    return m
def fairy(m,x0,x1,y,z,n,drop,r,hang=2):
    P=[];N=30
    for i in range(N+1):t=i/N;P.append((x0+(x1-x0)*t,y,z-drop*abs(math.sin(math.pi*t*hang))))
    m.obj(curve(P,.003,1,bez=False,bres=0),'metal','#d8d2c0')
    for i in range(n):
        p=P[int((i+.5)/n*N)];L=r.random()*.42;m.box(p[0]-.0015,p[0]+.0015,y-.0015,y+.0015,p[2]-L,p[2],'metal','#d8d2c0')
        for k in range(max(1,int(L/.11))):z_=p[2]-L+k*.11;m.lathe(p[0]+r.uniform(-.008,.008),y-.004,[(0,z_-.010),(.0075,z_),(0,z_+.010)],5,'emis','#ffd27a',g=(4,2.6,.8))
def gas(m,x,y,c):m.lathe(x,y,[(.10,0),(.15,.03),(.15,.46),(.10,.54),(.03,.56),(.03,.60),(0,.60)],16,'metal',c);m.lathe(x,y,[(.09,.54),(.09,.64),(.082,.64),(.082,.54)],14,'metal',c)
def fries(m,x,y,z,n,r,w=.10,cols=('#e3a63a','#efbb55','#d8952c')):
    for i in range(n):
        a,b=r.uniform(-w,w),r.uniform(-w,w);t=Vector((r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(.05,.7))).normalized()*.045;s_=.0055;c=r.choice(cols);u=Vector((t.y,-t.x,0));u=u.normalized()*s_ if u.length>1e-6 else Vector((s_,0,0));v=t.cross(u).normalized()*s_;o=Vector((x+a,y+b,z+r.random()*.05));A=[o+u+v,o-u+v,o-u-v,o+u-v];B=[p+t for p in A]
        for k in range(4):m.poly([A[k],A[(k+1)%4],B[(k+1)%4],B[k]],'conc',c)
        m.poly(B,'conc',c)
def potato():
    m=M();r=random.Random(9);W='#c9a57a';W2='#b88f63'
    m.box(-.95,.95,-.45,.45,.14,.92,'conc','#f3efe6');bb(m,(-1.02,1.02,-.52,.52,.08,.15),'wood',W);bb(m,(-1.02,1.02,-.52,.52,.92,.98),'wood',W)
    for x in(-.8,.8):
        for y in(-.36,.36):m.cyl(x,y,0,.08,.05,.05,10,'metal','#26282a')
    for x in(-.91,.91):
        for y in(-.41,.41):bb(m,(x-.045,x+.045,y-.045,y+.045,.98,2.20),'wood',W)
    for a in((-1.0,1.0,-.50,-.40),(-1.0,1.0,.40,.50),(-1.0,-.90,-.40,.40),(.90,1.0,-.40,.40)):bb(m,(*a,2.14,2.28),'wood',W)
    m.box(-.98,.98,-.48,.48,2.28,2.30,'wood',W2);bb(m,(-.87,.87,-.47,-.44,.98,1.22),'wood',W2)
    for x in(-.91,.91):bb(m,(x-.015,x+.015,-.37,.37,.98,1.22),'wood',W2)
    bb(m,(-.70,.70,-.555,-.525,1.98,2.56),'conc','#fbfaf6',.004)
    # مقلاة وبطاطس
    m.box(-.35,.30,-.30,.25,.98,1.16,'metal',ST);
    for x in(-.18,.13):m.box(x-.13,x+.13,-.24,.16,1.161,1.165,'metal','#5c3c12');fries(m,x,-.04,1.165,150,r,.11);m.obj(curve([(x,-.24,1.18),(x,-.36,1.24),(x,-.42,1.25)],.008,3,bres=1),'metal','#1b1b1b')
    for i in range(5):
        x=.42+i*.085;m.lathe(x,-.34,[(.018,.98),(.040,1.09),(.036,1.09)],10,'conc','#c62a22' if i%2 else '#f4f0e4');fries(m,x,-.34,1.07,14,r,.024)
    for i in range(4):squeeze(m,.80-(i%2)*.08,.02+(i//2)*.09,.98,['#cf231b','#e7b81d','#e8c9a0','#cf231b'][i])
    for x in(-.78,-.66):m.lathe(x,-.28,[(.05,.98),(.05,1.14),(.02,1.18),(.02,1.24)],12,'glass','#2b2320');m.cyl(x,-.28,1.24,1.30,.007,.007,6,'conc','#f4f4f4');m.obj(curve([(x-.02,-.28,1.30),(x+.05,-.33,1.31),(x+.06,-.35,1.28)],.009,3,bres=1),'conc','#f6f6f6')
    m.obj(bevbox(-.56,-.40,-.37,-.355,1.0,1.40,b=.004),'conc','#fbfbf7')
    for k in range(8):m.box(-.54,-.44-.03*(k%3),-.372,-.3705,1.33-k*.035,1.34-k*.035,'conc','#8a6b52' if k else '#d08a1e')
    fairy(m,-.92,.92,-.462,.90,24,.10,r,2);fairy(m,-.95,.95,-.51,2.13,14,.12,r,3)
    for s_ in(-1,1):
        for i in range(8):z=.2+i*.09;m.lathe(s_*.958,-.35+.09*(i%8),[(0,z-.01),(.008,z),(0,z+.01)],5,'emis','#ffd27a',g=(4,2.6,.8))
    m.lathe(0,-.05,[(.05,2.27),(.05,2.20),(0,2.19)][::-1],10,'emis','#fff0cc',g=(4,3.3,2.1))
    # صندوق بطاطس وغاز وطاولة
    bb(m,(1.12,1.62,-.10,.30,.02,.30),'wood','#a87a48');
    for i in range(34):x,y=1.18+r.random()*.38,-.04+r.random()*.28;k=.035+.02*r.random();z=.28+r.random()*.06;m.lathe(x,y,[(0,z-k),(k*.8,z-k*.55),(k*1.1,z),(k*.7,z+k*.65),(0,z+k*.9)],8,'conc',r.choice(['#b68a4e','#a67a41','#c49a5e']))
    gas(m,1.30,-.36,'#245a94')
    T=-1.62
    m.obj(bevbox(T-.42,T+.42,-.32,.32,.70,.725,b=.008),'conc','#eeeeea')
    for y in(-.26,.26):
        m.obj(curve([(T-.34,y,0),(T+.30,y,.70)],.011,1,bez=False,bres=1),'metal','#a7abad');m.obj(curve([(T+.34,y,0),(T-.30,y,.70)],.011,1,bez=False,bres=1),'metal','#a7abad')
    m.lathe(T-.15,.0,[(.12,.725),(.12,.80),(.09,.84),(.13,.86),(.13,1.06),(.10,1.10),(0,1.11)],16,'conc','#eef0f0');m.lathe(T-.15,0,[(.131,.87),(.131,.99)],16,'glass','#3a1420')
    for i in range(6):bottle(m,T+.12+(i%3)*.08,-.12+(i//3)*.1,.725,'#cfe0ea',.21,.032,'#2f6fb0')
    return m
def liver():
    m=M();r=random.Random(3);R='#8e1d1c';Y='#dca52b';S='#c2c6c9'
    m.box(-1.05,1.05,-.45,.45,.16,.94,'wood',R);bb(m,(-1.10,1.10,-.50,.50,.10,.17),'wood','#4a2216');bb(m,(-1.12,1.12,-.55,.52,.94,1.0),'metal',S)
    for pl,L in((Pl(m,(0,-.45),(1,0),(0,-1)),1.05),(Pl(m,(1.05,0),(0,1),(1,0)),.45),(Pl(m,(-1.05,0),(0,-1),(-1,0)),.45)):pl.frame(-L+.06,L-.06,.22,.88,.03,.02,'metal',Y);pl.key(-L+.10,L-.10,.80,.86,Y);pl.key(-L+.10,L-.10,.24,.30,Y)
    # عجلتان كبيرتان
    for x in(-.62,.62):
        for s_ in(-1,1):
            y=s_*.53;Q=Matrix.Translation((x,y,.27))@Matrix.Rotation(math.pi/2,4,'X');q=M();q.lathe(0,0,[(.27,-.025),(.27,.025),(.235,.025),(.235,-.025),(.27,-.025)],24,'wood','#2a2a2a');q.lathe(0,0,[(.05,-.04),(.05,.04),(0,.045)],10,'metal',Y)
            for i in range(10):t=i*math.pi/5;q.obj(curve([(0,0,0),(.24*math.cos(t),.24*math.sin(t),0)],.012,1,bez=False,bres=1),'wood',Y)
            m.add(q,Q)
    for x in(-1.0,1.0):
        for y in(-.41,.41):m.cyl(x,y,1.0,2.25,.024,.024,10,'metal','#7c1a19')
    # سقف مقلّم
    n=14;X=1.35
    for i in range(n):
        x0,x1=-X+2*X*i/n,-X+2*X*(i+1)/n;c=R if i%2 else '#f0e6d2'
        for s_ in(-1,1):
            a=[(x0,s_*.85,2.16),(x1,s_*.85,2.16),(x1,0,2.52),(x0,0,2.52)];m.poly(a if s_<0 else a[::-1],'fabric',c);scallop(m,(x0,s_*.85) if s_<0 else (x1,.85),(x1,s_*.85) if s_<0 else (x0,.85),1.96,2.16,c,.2)
    for s_ in(-1,1):m.poly([(s_*X,-.85*s_,2.16),(s_*X,.85*s_,2.16),(s_*X,0,2.52)],'fabric',R)
    for x in(-1.0,1.0):m.obj(curve([(x,-.8,2.15),(x,0,2.5),(x,.8,2.15)],.014,1,bez=False,bres=1),'metal','#7c1a19')
    m.obj(bevbox(-.75,.75,-.92,-.89,2.18,2.60,b=.005),'wood','#5a1512');
    # صاج الكبدة
    q=M();q.lathe(0,0,[(.0,.0),(.30,.012),(.37,.05),(.385,.055),(.375,.035),(.30,-.01),(0,-.02)],28,'metal','#33302d')
    LV=['#5a2a1a','#6b3420','#4a2014','#7a4128']
    for i in range(150):
        a=r.random()*6.283;d=math.sqrt(r.random())*.27;x,y=d*math.cos(a),d*math.sin(a);k=.016+.012*r.random();q.lathe(x,y,[(k,.012+.02*r.random()),(k*.8,.034),(0,.040)],6,'conc',r.choice(LV),ph=a)
    for i in range(46):
        a=r.random()*6.283;d=math.sqrt(r.random())*.27;x,y=d*math.cos(a),d*math.sin(a);t=r.random()*6.28;c=r.choice(['#4f8a2c','#b5281c','#e8dcc0','#4f8a2c']);u,v=math.cos(t)*.022,math.sin(t)*.022;w=.006;q.poly([(x-u+v*.3,y-v-u*.3,.045),(x+u+v*.3,y+v-u*.3,.048),(x+u-v*.3,y+v+u*.3,.048),(x-u-v*.3,y-v+u*.3,.045)],'conc',c)
    m.box(-.12,.62,-.34,.32,1.0,1.10,'metal','#8f9497');m.add(q,Matrix.Translation((.25,-.03,1.13)))
    for i in range(12):t=i*.5236;m.lathe(.25+.33*math.cos(t),-.03+.33*math.sin(t),[(0,1.10),(.008,1.112),(0,1.13)],5,'emis','#5aa0ff',g=(.4,1.0,3.2))
    m.obj(curve([(.32,-.12,1.18),(.52,-.30,1.32),(.60,-.38,1.36)],.008,2,bres=1),'metal',S);m.box(.27,.35,-.15,-.09,1.172,1.178,'metal',S)
    # خبز وخضار وصلصات
    m.box(-.98,-.42,-.40,.10,1.0,1.03,'wood','#9a6a3a')
    for i in range(26):
        k=i//10;x=-.92+(i%5)*.115+k*.03;y=-.33+((i//5)%2)*.20;z=1.045+k*.06;q=M();q.lathe(0,0,[(0,-.085),(.026,-.065),(.034,0),(.026,.065),(0,.085)],9,'conc',r.choice(['#c98a3c','#d69a4a','#bd7c31']));m.add(q,Matrix.Translation((x,y,z))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Scale(1.25,4,(1,0,0)))
    for i,c in enumerate(('#c3241a','#4f8a2c','#e6dcc2','#d9b02a')):x=-.90+i*.15;m.lathe(x,.24,[(.05,1.0),(.066,1.07),(.06,1.07)],12,'metal',S);heap(m,x,.24,1.055,.058,.035,26,.012,[c],r)
    for i in range(4):squeeze(m,.76+(i%2)*.09,-.30+(i//2)*.10,1.0,['#efe3c8','#c9241c','#5c8f2c','#e6b41f'][i])
    m.lathe(.86,.10,[(.045,1.0),(.05,1.30),(0,1.305)],12,'conc','#f4f3ee');gas(m,1.32,.10,'#9a2a22');lantern(m,-1.12,-.62,1.86,.10);lantern(m,1.12,-.62,1.86,.10)
    m.cyl(0,-.05,2.30,2.45,.006,.006,5,'metal','#222222');m.lathe(0,-.05,[(0,2.18),(.05,2.21),(.05,2.26),(.02,2.30)],10,'emis','#fff0cc',g=(4,3.3,2.1))
    return m
def turban():
    m=M();m.lathe(0,0,[(.108,0),(.112,.05),(.100,.10),(.060,.15),(.018,.175),(0,.178)],18,'fabric','#f3efe6')
    for k in range(3):
        P=[((.118+.010*math.sin(t*5+k*2))*math.cos(t),(.128+.010*math.sin(t*5+k*2))*math.sin(t),.012+k*.026+.014*math.sin(t+k*1.7)) for t in[2*math.pi*i/20 for i in range(21)]];m.obj(curve(P,.021,2,bez=False,bres=1),'fabric',['#c9762a','#e0a050','#c9762a'][k])
    return m
