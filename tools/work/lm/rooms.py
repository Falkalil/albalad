"""غرف داخلية بإضاءة مخبوزة: المدخل جنوبًا والوجه شمالًا"""
from core import *
from kiosk import Pl,bottle
import random,gate as gt
def R4(W,D):return [((0,-D),(-1,0),(0,1),W),((W,0),(0,-1),(-1,0),D),((0,D),(1,0),(0,-1),W),((-W,0),(0,1),(1,0),D)]   # جنوب، شرق، شمال، غرب
def rect(m,q,u0,u1,z0,z1,o,mat,c,g=(0,0,0)):m.poly([q.P(u0,z0,o),q.P(u1,z0,o),q.P(u1,z1,o),q.P(u0,z1,o)],mat,c,g)
def floor(m,x0,x1,y0,y1,z,mat,c):m.poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],mat,c)
def ceil(m,x0,x1,y0,y1,z,mat,c):m.poly([(x0,y1,z),(x1,y1,z),(x1,y0,z),(x0,y0,z)],mat,c)
def face(m,F,d,mat,c):
    a,b,e=[Vector(p) for p in F[:3]];n=(b-a).cross(e-b);m.poly(F if n.dot(Vector(d))>0 else F[::-1],mat,c)
class Room:
    def __init__(s):s.m=M();s.L=[];s.S=[]
    def solid(s,x,y,w,d,a=0):s.S.append([round(v,2) for v in(x,y,w,d,a)])
def carpet(m,x0,x1,y0,y1,c1='#7d1f22',c2='#d9b36a',c3='#23304f'):
    z=.012;floor(m,x0,x1,y0,y1,z,'fabric',c1)
    for k,c in((.10,c2),(.22,c3),(.42,c2)):
        for a,b,e,f in((x0+k,x1-k,y0+k,y0+k+.07),(x0+k,x1-k,y1-k-.07,y1-k),(x0+k,x0+k+.07,y0+k,y1-k),(x1-k-.07,x1-k,y0+k,y1-k)):floor(m,a,b,e,f,z+.004,'fabric',c)
    nx=max(1,round((x1-x0-1)/.62));ny=max(1,round((y1-y0-1)/.62))
    for i in range(nx):
        for j in range(ny):
            x=x0+.5+(x1-x0-1)*(i+.5)/nx;y=y0+.5+(y1-y0-1)*(j+.5)/ny;s=.17
            m.poly([(x,y-s,z+.004),(x+s*.8,y,z+.004),(x,y+s,z+.004),(x-s*.8,y,z+.004)],'fabric',c2 if (i+j)%2 else c3);s=.08;m.poly([(x,y-s,z+.007),(x+s*.8,y,z+.007),(x,y+s,z+.007),(x-s*.8,y,z+.007)],'fabric',c1)
def lamp(r,x,y,z,top,I=7,c='#c79a35'):
    m=r.m;m.cyl(x,y,z+.55,top,.008,.008,5,'metal','#4a3b22',False);m.lathe(x,y,[(0,z+.55),(.06,z+.5),(.10,z+.42),(.20,z+.34)],8,'metal',c);m.lathe(x,y,[(.17,z+.34),(.21,z+.12),(.14,z-.08)],8,'emis','#ffd590',g=(3.4,2.3,1.0));m.lathe(x,y,[(.20,z-.08),(.12,z-.16),(0,z-.22)],8,'metal',c)
    for i in range(8):t=i*math.pi/4;a,b=math.cos(t),math.sin(t);m.obj(curve([(x+.18*a,y+.18*b,z+.34),(x+.222*a,y+.222*b,z+.12),(x+.15*a,y+.15*b,z-.08)],.012,2,False),'metal',c)
    r.L.append((x,y,z,I))
def seat(r,q,u0,u1,c='#8f2a26'):
    """جلسة شرقية بمساند"""
    m=r.m
    def bx(a,b,o0,o1,z0,z1,mat,c):
        P=[q.P(a,0,o0),q.P(b,0,o1)];x0,x1=sorted((P[0][0],P[1][0]));y0,y1=sorted((P[0][1],P[1][1]));o=bevbox(x0,x1,y0,y1,z0,z1,.05,2) if mat=='fabric' else None
        m.obj(o,mat,c) if o else m.box(x0,x1,y0,y1,z0,z1,mat,c)
    bx(u0,u1,.0,.92,0,.30,'wood','#5c3a26');n=round((u1-u0)/1.5);w=(u1-u0)/n
    for i in range(n):
        a=u0+i*w;bx(a+.02,a+w-.02,.06,.90,.30,.50,'fabric',c);bx(a+.06,a+w-.06,.02,.24,.50,.95,'fabric','#d9c08a' if i%2 else c)
        for k in range(1,6):o=.10+k*.13;P=[q.P(a+.05,.502,o),q.P(a+w-.05,.502,o),q.P(a+w-.05,.502,o+.03),q.P(a+.05,.502,o+.03)];m.poly(P[::-1],'fabric','#e0b85a' if k%2 else '#23304f')
        if i:bx(a-.14,a+.14,.22,.62,.50,.72,'fabric','#23304f')
    p=q.P((u0+u1)/2,0,.46);ho=abs(q.u[0])>.5;r.solid(p[0],p[1],(u1-u0) if ho else .95,.95 if ho else (u1-u0))
def rosh(m,q,u,w,z0,z1,rnd):
    """شباك روشان من الداخل"""
    rect(m,q,u-w/2,u+w/2,z0,z1,.03,'emis','#fff1cf',(1.0,.85,.55));q.frame(u-w/2-.06,u+w/2+.06,z0-.05,z1+.05,.16,.14,'wood','#5b3420');n=3;nw=w/n
    for i in range(n):
        a=u-w/2+i*nw;e=Pl(m,q.P(0,0,.05),q.u,q.n);e.frame(a+.03,a+nw-.03,z0+.04,z1-.04,.07,.05,'wood','#6d4029');k=-(z1-z0)
        while k<nw:
            for s in(0,1):
                A,B=max(0,k),min(nw,k+(z1-z0))
                if B-A>.04:x0,x1=(a+A,a+B) if not s else (a+nw-A,a+nw-B);e.bar(x0,z0+A-k,x1,z0+B-k,.026,.02+s*.012,'wood','#7a4a2e')
            k+=.17
def nasif():
    r=Room();m=r.m;W,D,H=6.6,8.4,4.9;rn=random.Random(4)
    for i in range(13):
        for j in range(16):x=-W+2*W*i/13;y=-D+2*D*j/16;k=rn.uniform(.86,1.05);floor(m,x+.006,x+2*W/13-.006,y+.006,y+2*D/16-.006,0,'stone',tuple(v*k for v in lin('#d9c7a6')))
    floor(m,-W,W,-D,D,-.01,'stone','#8a7a60')
    Q=[Pl(m,(*o,0),u,n) for o,u,n,_ in R4(W,D)];E=[e for *_,e in R4(W,D)]
    for k,q in enumerate(Q):
        rect(m,q,-E[k],E[k],0,H,0,'plas','#efe3ca');q.bar(-E[k],.10,E[k],.10,.2,.05,'wood','#6b4028');q.bar(-E[k],3.55,E[k],3.55,.10,.09,'wood','#6b4028');q.bar(-E[k],H-.1,E[k],H-.1,.2,.12,'wood','#5b3420')
    ceil(m,-W,W,-D,D,H,'wood','#6e4a30')
    for i in range(15):y=-D+.5+i*1.13;m.box(-W,W,y-.09,y+.09,H-.20,H,'wood','#54331f')
    for u in(-4.1,0,4.1):rosh(m,Q[2],u,2.6,1.15,3.25,rn)
    seat(r,Q[2],-6.5,6.5);seat(r,Q[3],-1.2,7.3)
    # خزائن حائطية بفخار ودلال
    for u in(-6.6,-4.4,-2.6):
        q=Q[3];q.frame(u-.7,u+.7,.9,2.9,.14,.10,'wood','#5b3420');rect(m,q,u-.7,u+.7,.9,2.9,.02,'wood','#3c2417')
        for z in(1.0,1.62,2.24):
            q.bar(u-.66,z-.03,u+.66,z-.03,.05,.26,'wood','#6d4029')
            for d in(-.42,0,.42):x,y,_=q.P(u+d,0,.14);s=rn.uniform(.8,1.1);c=rn.choice(['#b3743f','#c79a35','#3f6f78','#8c3b2e','#d9cbb0']);m.lathe(x,y,[(.05*s,z),(.10*s,z+.08*s),(.12*s,z+.2*s),(.06*s,z+.32*s),(.05*s,z+.38*s),(.08*s,z+.43*s),(0,z+.42*s)],12,'metal' if c=='#c79a35' else 'conc',c)
    stairs(r,H)
    carpet(m,-3.4,2.9,1.2,6.9);carpet(m,-1.5,1.5,-7.6,-.6,'#23304f','#d9b36a','#7d1f22')
    # طاولة نحاس وعليها دلة وفناجين
    m.lathe(-.2,4.2,[(.3,0),(.12,.05),(.10,.32),(.75,.36),(.80,.42),(.76,.42),(.72,.39),(0,.39)],28,'metal','#c79a35');r.solid(-.2,4.2,1.4,1.4)
    for a in range(6):t=a*1.05;m.lathe(-.2+.5*math.cos(t),4.2+.5*math.sin(t),[(.025,.39),(.045,.46),(.04,.46),(0,.41)],10,'conc','#f4efe2')
    m.lathe(-.2,4.2,[(.10,.39),(.13,.45),(.12,.58),(.06,.70),(.05,.78),(.09,.80),(.05,.92),(.015,1.02),(0,1.05)],16,'metal','#d9a93e');m.obj(curve([(-.09,4.2,.55),(.05,4.2,.70),(.14,4.2,.83)],.02),'metal','#d9a93e');m.obj(curve([(-.30,4.2,.76),(-.44,4.2,.68),(-.32,4.2,.50)],.016),'metal','#d9a93e')
    # صندوق سيسم وأوانٍ
    m.box(-6.2,-4.6,-8.1,-7.3,.08,.75,'wood','#5a2f1d');m.box(-6.25,-4.55,-8.15,-7.25,.75,.86,'wood','#6d3a24');r.solid(-5.4,-7.7,1.7,.9)
    q=Pl(m,(-5.4,-7.3,0),(1,0),(0,1));q=Pl(m,(-5.4,-7.3,0),(-1,0),(0,1))
    for i in range(3):q.star(-.5+i*.5,.42,.16)
    for x,y,s in((4.6,-7.6,1.5),(5.5,-7.2,1.15),(3.7,-7.9,.95)):m.lathe(x,y,[(.16*s,0),(.30*s,.22*s),(.34*s,.48*s),(.22*s,.76*s),(.14*s,.86*s),(.19*s,.93*s),(.12*s,.93*s),(0,.80*s)],22,'conc','#b3743f');r.solid(x,y,.6*s,.6*s)
    door(m,Q[0]);
    for x,y in((-.2,4.2),(0,-4.2),(-4.6,-4.6)):lamp(r,x,y,3.1,H-.2,9)
    r.L+=[(-4,7.6,2.4,3.0),(0,7.6,2.4,3.0),(4,7.6,2.4,3.0)];return r
def stairs(r,H,W=6.6):
    """درج عريض صاعد شرقًا، ينتهي عند فتحة الدور التالي"""
    m=r.m;n=16;x0,x1=3.9,W;rs=H/n*.72 if H<4.5 else .20
    for i in range(n):
        y=-3.4+i*.36;z=(i+1)*rs;m.poly([(x0,y-.045,z-rs),(x1,y-.045,z-rs),(x1,y-.045,z-.055),(x0,y-.045,z-.055)],'plas','#fff6e4');m.box(x0-.04,x1,y-.06,y+.37,z-.05,z,'wood','#8a5836')
    for i in range(n):y=-3.3+i*.36;z=(i+1)*rs;m.cyl(x0+.05,y+.12,z,z+.9,.025,.025,6,'wood','#5b3420',False)
    face(m,[(x0-.05,-3.4,0),(x0-.05,-3.4+n*.36,0),(x0-.05,-3.4+n*.36,n*rs-.06),(x0-.05,-3.4,.12)],(-1,0,0),'plas','#e7dabd');m.obj(curve([(x0+.05,-3.4,1.05),(x0+.05,-3.4+n*.36,1.05+n*rs)],.05,2,False),'wood','#5b3420');m.box(x0,x1,-3.4+n*.36,-3.4+n*.36+1.0,n*rs-.05,n*rs,'wood','#8a5836');r.solid((x0+x1)/2,.2,x1-x0+.1,7.4)
    m.poly([(x0,3.35,n*rs),(x1,3.35,n*rs),(x1,3.35,H-.2),(x0,3.35,H-.2)],'emis','#fff1cf',(.55,.46,.30));q=Pl(m,((x0+x1)/2,3.34,0),(-1,0),(0,-1));q.frame(-1.3,1.3,n*rs,H-.2,.14,.08,'wood','#5b3420')
def shell(r,W,D,H,rn,wall,fl,tr='#6b4028',cl='#6e4a30'):
    m=r.m;n=22
    for i in range(n):
        x=-W+2*W*i/n;k=rn.uniform(.8,1.1);y0=-D
        while y0<D:
            L=rn.uniform(2.2,4.2);k=rn.uniform(.8,1.1);floor(m,x+.005,x+2*W/n-.005,y0+.005,min(D,y0+L)-.005,0,'wood',tuple(v*k for v in lin(fl)));y0+=L
    floor(m,-W,W,-D,D,-.01,'wood','#2e1c12');Q=[Pl(m,(*o,0),u,nn) for o,u,nn,_ in R4(W,D)];E=[e for *_,e in R4(W,D)]
    for k,q in enumerate(Q):
        rect(m,q,-E[k],E[k],0,H,0,'plas','#f1e8d4');rect(m,q,-E[k],E[k],.2,1.05,.012,'plas',wall);q.bar(-E[k],.10,E[k],.10,.2,.05,'wood',tr);q.bar(-E[k],1.08,E[k],1.08,.08,.05,'wood',tr);q.bar(-E[k],3.55,E[k],3.55,.10,.08,'wood',tr);q.bar(-E[k],H-.1,E[k],H-.1,.2,.12,'wood',tr)
    ceil(m,-W,W,-D,D,H,'wood',cl)
    for i in range(15):y=-D+.5+i*1.13;m.box(-W,W,y-.08,y+.08,H-.17,H,'wood','#54331f')
    return Q,E
def well(r,W=6.6):
    """فتحة الدرج النازل بسياجها"""
    m=r.m;x0,x1,y0,y1=3.9,W,4.9,8.2;m.poly([(x0,y0,.006),(x1,y0,.006),(x1,y1,.006),(x0,y1,.006)],'wood','#120b07')
    for i in range(6):y=y1-.55*(i+1);m.box(x0+.1,x1,y,y+.5,.007,.012+.0*i,'wood',tuple(v*(1-.14*i) for v in lin('#8a5836')))
    for a,b in(((x0,y0),(x1,y0)),((x0,y0),(x0,y1-.9))):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);k=int(L/.16)
        for i in range(k+1):t=i/k;m.cyl(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,0,.95,.022,.022,6,'wood','#5b3420',False)
        m.obj(curve([(*a,.98),(*b,.98)],.045,2,False),'wood','#5b3420')
    r.solid((x0+x1)/2,y0,x1-x0,.2);r.solid(x0,(y0+y1-.9)/2,.2,y1-.9-y0);r.solid((x0+x1)/2+.5,(y0+y1)/2+.2,x1-x0-1,y1-y0-.6)
def nasif1():
    """الدور الأول: مجلس الرواشين"""
    r=Room();m=r.m;W,D,H=6.6,8.4,4.7;rn=random.Random(6);Q,E=shell(r,W,D,H,rn,'#3f7f74','#8a6242')
    for u in(-4.3,-.2):rosh(m,Q[2],u,3.2,.95,3.35,rn)
    for u in(-5.2,-1.8,1.6):rosh(m,Q[3],u,2.2,.95,3.35,rn)
    seat(r,Q[2],-2.4,6.4,'#1f5f56');seat(r,Q[3],-7.4,3.6,'#1f5f56');stairs(r,H);well(r)
    carpet(m,-4.9,2.6,.2,6.6,'#1f4f4a','#d9b36a','#7d1f22');carpet(m,-4.4,2.4,-7.2,-1.4)
    # صينية ومبخرة ومرش
    for x,y in((-1.6,3.6),(-1.4,-4.2)):
        m.lathe(x,y,[(.3,0),(.12,.05),(.10,.30),(.62,.34),(.66,.40),(.62,.40),(.58,.37),(0,.37)],26,'metal','#c79a35');r.solid(x,y,1.25,1.25);m.lathe(x,y,[(.08,.37),(.11,.43),(.10,.54),(.05,.65),(.045,.72),(.075,.74),(.04,.85),(0,.95)],14,'metal','#d9a93e');m.obj(curve([(x-.08,y,.50),(x+.05,y,.62),(x+.13,y,.75)],.018),'metal','#d9a93e')
        for a in range(7):t=a*.9;m.lathe(x+.43*math.cos(t),y+.43*math.sin(t),[(.022,.37),(.04,.43),(.036,.43),(0,.385)],10,'conc','#f4efe2')
    # مرآة وساعة وخزانة
    q=Q[0];q.frame(-2.6,-1.2,1.3,3.0,.14,.10,'metal','#c79a35');rect(m,q,-2.6,-1.2,1.3,3.0,.03,'glass','#b9c6c8');q.frame(1.6,2.3,1.5,3.1,.10,.16,'wood','#5b3420');rect(m,q,1.6,2.3,1.5,3.1,.14,'wood','#6d4029');q.star(1.95,2.7,.22,'#efe6cf',.17)
    x0,x1=-6.3,-3.9;m.box(x0,x1,-8.35,-7.7,0,.95,'wood','#5a2f1d');r.solid(-5.1,-8,2.4,.8)
    q=Pl(m,(-5.1,-7.7,0),(-1,0),(0,1));[q.frame(a,a+.72,.12,.85,.06,.03,'wood','#7a4a2e') for a in(-1.14,-.36,.42)]
    for x in(-6,-5.4,-4.8,-4.2):s=rn.uniform(.8,1.15);c=rn.choice(['#3f6f78','#8c3b2e','#d9cbb0','#c79a35']);m.lathe(x,-8.02,[(.05*s,.95),(.11*s,1.05),(.13*s,1.18),(.06*s,1.32),(.05*s,1.4),(.08*s,1.45),(0,1.44)],12,'conc',c)
    for x,y in((-1.6,3.6),(-1.4,-4.2),(4.4,-5.6)):lamp(r,x,y,3.0,H-.17,8)
    r.L+=[(-4.3,7.4,2.3,3.2),(-.2,7.4,2.3,3.2),(-6,5.2,2.3,2.6),(-6,1.8,2.3,2.6),(-6,-1.6,2.3,2.6),(5.2,2.8,3.6,2.4)];return r
def nasif2():
    """الدور الثاني: المكتبة"""
    r=Room();m=r.m;W,D,H=6.6,8.4,4.7;rn=random.Random(9);Q,E=shell(r,W,D,H,rn,'#7a4a3a','#7a5236','#5b3420','#5f3f29')
    C=['#7a2f24','#2f4a55','#5a3b20','#8a6a34','#3d5a3a','#a08457','#4a2434','#c9b98f']
    def shelf(q,u0,u1,z1=3.4):
        q.frame(u0,u1,.05,z1,.10,.42,'wood','#4a2a18');rect(m,q,u0,u1,.05,z1,.02,'wood','#24150c');nz=6;h=(z1-.1)/nz
        for k in range(nz):
            z=.1+k*h;q.bar(u0,z,u1,z,.045,.38,'wood','#5b3420');u=u0+.08
            while u<u1-.10:
                w=rn.uniform(.035,.075);b=rn.uniform(.24,.40)
                if rn.random()<.08:u+=rn.uniform(.1,.25);continue
                o=rn.uniform(.24,.30);c=rn.choice(C);P=[(u,z+.02),(u+w,z+.02),(u+w,z+b),(u,z+b)];m.poly([q.P(a,e,o) for a,e in P],'fabric',c);m.poly([q.P(u,z+b,.04),q.P(u,z+b,o),q.P(u+w,z+b,o),q.P(u+w,z+b,.04)][::-1],'conc','#d9cba6')
                if rn.random()<.6:m.poly([q.P(a,e,o+.004) for a,e in((u+.006,z+b*.68),(u+w-.006,z+b*.68),(u+w-.006,z+b*.76),(u+.006,z+b*.76))],'metal','#c79a35')
                u+=w+.004
            
        p=q.P((u0+u1)/2,0,.22);ho=abs(q.u[0])>.5;r.solid(p[0],p[1],(u1-u0) if ho else .5,.5 if ho else (u1-u0))
    for a,b in((-7.6,-5.1),(-2.6,-.1),(2.4,4.9)):shelf(Q[3],a,b)
    for a,b in((-6.0,-3.6),(-3.4,-1.3),(1.3,3.4),(3.6,6.0)):shelf(Q[0],a,b)
    for u in(-3.85,1.15,6.2):rosh(m,Q[3],u,1.9 if u<6 else 2.0,1.0,3.3,rn)
    for u in(-4.2,-.4):rosh(m,Q[2],u,3.0,.95,3.35,rn)
    seat(r,Q[2],-2.2,6.3,'#7a4a2a');stairs(r,H);well(r);carpet(m,-4.6,2.4,-5.6,4.6,'#23304f','#d9b36a','#7d1f22')
    # طاولات القراءة ومخطوطات مفتوحة
    for x,y in((-1.2,-2.8),(-1.2,1.6)):
        bx=lambda *a:m.obj(bevbox(*a,.015,1),'wood','#6b3d24');bx(x-1.3,x+1.3,y-.55,y+.55,.70,.77);[bx(x+a-.05,x+a+.05,y+b-.05,y+b+.05,0,.70) for a in(-1.15,1.15) for b in(-.42,.42)];r.solid(x,y,2.6,1.1)
        for k,a in enumerate((-.75,.1,.85)):
            c=['#7a2f24','#2f4a55','#5a3b20'][k];m.box(x+a-.24,x+a+.24,y-.17,y+.17,.77,.785,'fabric',c)
            for s in(-1,1):
                P=[(x+a,y-.155,.80),(x+a+s*.22,y-.155,.795),(x+a+s*.22,y+.155,.795),(x+a,y+.155,.80)];m.poly(P if s>0 else P[::-1],'conc','#f0e4c2')
                for l in range(7):yy=y-.12+l*.036;P=[(x+a+s*.03,yy,.802),(x+a+s*.19,yy,.800),(x+a+s*.19,yy+.012,.800),(x+a+s*.03,yy+.012,.802)];m.poly(P if s>0 else P[::-1],'conc','#4a3a2a')
        lampx=x-1.05;m.lathe(lampx,y+.3,[(.09,.77),(.10,.80),(.03,.83),(.025,.95),(.06,1.0)],12,'metal','#c79a35');m.lathe(lampx,y+.3,[(.055,1.0),(.075,1.08),(.05,1.18),(.035,1.26)],12,'emis','#ffe0a0',g=(2.8,1.9,.8));r.L.append((lampx,y+.3,1.15,2.2))
        for s in(-1,1):yy=y+s*1.05;m.obj(bevbox(x-.9,x+.9,yy-.2,yy+.2,.38,.45,.02,1),'wood','#5a3320');[m.obj(bevbox(x+a-.04,x+a+.04,yy-.14,yy+.14,0,.38,.01,1),'wood','#5a3320') for a in(-.75,.75)];r.solid(x,yy,1.8,.4)
    for x,y in((-1.2,-2.8),(-1.2,1.6),(-1,-6.4)):lamp(r,x,y,3.0,H-.17,8)
    r.L+=[(-4.2,7.4,2.3,3.0),(-.4,7.4,2.3,3.0),(-6,3.8,2.3,2.2),(-6,-1.2,2.3,2.2),(5.2,2.8,3.6,2.4)];return r
def door(m,q):
    rect(m,q,-1.1,1.1,0,3.0,.03,'wood','#54301d');q.frame(-1.12,1.12,0,3.02,.18,.14,'wood','#6d4029')
    for s in(-1,1):
        for j in range(4):q.frame(s*.55-.38,s*.55+.38,.2+j*.68,.78+j*.68,.06,.07,'wood','#7a4a2e');q.star(s*.55,.49+j*.68,.15,'#c79a35',.06)
    q.bar(0,0,0,3.0,.05,.08,'wood','#3a2115')
def mosque():
    r=Room();m=r.m;W,D,H=13,10.5,6.4;rn=random.Random(5)
    floor(m,-W,W,-D,D,0,'fabric','#7a1e24')
    y=-D+.6
    while y<D-1:floor(m,-W,W,y,y+.10,.016,'fabric','#d8b26a');floor(m,-W,W,y+.16,y+.20,.016,'fabric','#d8b26a');y+=1.25
    Q=[Pl(m,(*o,0),u,n) for o,u,n,_ in R4(W,D)];E=[e for *_,e in R4(W,D)]
    for k,q in enumerate(Q):rect(m,q,-E[k],E[k],0,1.1,0,'trav','#e4d6bf');rect(m,q,-E[k],E[k],1.1,H,0,'plas','#f4efe4');q.bar(-E[k],1.1,E[k],1.1,.08,.05,'wood','#6b3a24');q.bar(-E[k],H-.15,E[k],H-.15,.3,.2,'plas','#efe6d4')
    # سقف بفتحة القبة
    RR=4.2;N=40
    for i in range(N):
        a,b=2*math.pi*i/N,2*math.pi*(i+1)/N
        def edge(t):c,s=math.cos(t),math.sin(t);k=min(W/abs(c) if abs(c)>1e-6 else 1e9,D/abs(s) if abs(s)>1e-6 else 1e9);return (k*c,k*s,H)
        A,B=(RR*math.cos(a),RR*math.sin(a),H),(RR*math.cos(b),RR*math.sin(b),H);m.poly([B,edge(b),edge(a),A],'plas','#f4efe4')
        for z0,z1,k0,k1 in((H,H+.7,1,1),):m.poly([(A[0],A[1],z0),(B[0],B[1],z0),(B[0],B[1],z1),(A[0],A[1],z1)][::-1],'plas','#efe3c8',(.0,.0,.0))
        for j in range(8):
            f=lambda t,p:(RR*math.cos(math.pi/2*p/8)*math.cos(t),RR*math.cos(math.pi/2*p/8)*math.sin(t),H+.7+3.0*math.sin(math.pi/2*p/8));F=[f(a,j),f(b,j),f(b,j+1),f(a,j+1)][::-1];m.poly(F if j<7 else F[1:],'plas','#f0e6d0' if (i//2)%2 else '#e6d9bd')
        m.poly([(A[0]*.985,A[1]*.985,H+.62),(B[0]*.985,B[1]*.985,H+.62),(B[0]*.985,B[1]*.985,H+.74),(A[0]*.985,A[1]*.985,H+.74)][::-1],'emis','#fff0cc',(3,2.5,1.6))
    for x,y in((W,D),(-W,D),(-W,-D),(W,-D)):
        t=math.atan2(y,x);ts=sorted(2*math.pi*i/N for i in range(N+1));tt=t%(2*math.pi)
        for a,b in zip(ts,ts[1:]):
            if a<tt<b:m.poly([edge(b),(x,y,H),edge(a)],'plas','#f4efe4')
    # أعمدة وعقود
    X=[-9,-5.2,5.2,9];Y=[-6.2,-1.0,4.6]
    for x in(-5.2,5.2):
        for y in(-6.2,-1.0,4.6):
            m.lathe(x,y,[(.42,0),(.42,.35),(.34,.45),(.32,3.4),(.40,3.55),(.52,3.75),(.52,3.9)],20,'conc','#efe8d8');m.box(x-.5,x+.5,y-.5,y+.5,3.9,4.1,'conc','#e7d3a2');r.solid(x,y,.85,.85)
            for k in range(16):t=k*math.pi/8;m.cyl(x+.335*math.cos(t),y+.335*math.sin(t),.5,3.35,.018,.018,4,'conc','#dfd5c0',False)
        for y0,y1 in((-10.5,-6.2),(-6.2,-1.0),(-1.0,4.6),(4.6,10.5)):
            P=gt.ogive(y1-y0-.8 if y0>-10 and y1<10 else y1-y0-.4,4.1,5.7,12);c=(y0+y1)/2
            for s in(-1,1):
                F=[(x+s*.3,c+p[0],p[1]) for p in P]
                for a,b in zip(F,F[1:]):Q4=[a,b,(b[0],b[1],H),(a[0],a[1],H)];face(m,Q4,(s,0,0),'plas','#f1e9d8')
            for a,b in zip(P,P[1:]):F=[(x-.3,c+a[0],a[1]),(x+.3,c+a[0],a[1]),(x+.3,c+b[0],b[1]),(x-.3,c+b[0],b[1])];face(m,F,(0,c-(a[0]+b[0])/2-c,4.1-(a[1]+b[1])/2-.3),'plas','#dcc894')
    # المحراب والمنبر
    q=Q[2];P=gt.ogive(2.0,2.5,3.9,10);q.bar(-1.35,2.3,-1.35,2.31,.01,.01,'conc','#ffffff')
    pts=[(1.0,0)]+P+[(-1.0,0)];m.poly([q.P(a,b,.03) for a,b in pts],'trav','#2f5a4d')
    for a,b in zip(pts,pts[1:]):q.bar(a[0]*1.1,a[1]*1.02,b[0]*1.1,b[1]*1.02,.26,.20,'trav','#d9b777')
    for s in(-1,1):q.bar(s*1.25,0,s*1.25,2.6,.24,.28,'trav','#efe0c0')
    q.bar(-1.6,4.35,1.6,4.35,.22,.26,'trav','#efe0c0');q.star(0,2.9,.45,'#d9a93e',.08)
    for i in range(8):m.box(2.4,3.5,10.4-(i+1)*.34,10.4-i*.34,0,(8-i)*.24 if False else (i+1)*0+.24*(8-i),'wood','#6d3a24')
    m.box(2.35,2.43,7.6,10.4,0,2.7,'wood','#54301d');m.box(3.47,3.55,7.6,10.4,0,2.7,'wood','#54301d');m.box(2.35,3.55,9.2,10.4,3.6,3.75,'wood','#54301d');m.lathe(2.95,9.8,[(.6,3.75),(.5,4.0),(.2,4.5),(0,4.8)],8,'wood','#6d3a24');r.solid(2.95,9.0,1.3,3.0)
    for x in(2.39,3.51):
        for y in(9.25,10.3):m.cyl(x,y,2.7,3.6,.05,.05,8,'wood','#54301d',False)
    # نوافذ جانبية ورفوف مصاحف
    for k in(1,3):
        for u in(-7.4,-3.4,1.4,6.0):
            q=Q[k];P=gt.ogive(1.5,3.0,4.3,8);m.poly([q.P(u+a,b,.03) for a,b in [(.75,1.5)]+P+[(-.75,1.5)]],'emis','#eaf4ff',(1.1,1.2,1.3))
            for a,b in zip([(.75,1.5)]+P,P+[(-.75,1.5)]):q.bar(u+a[0]*1.08,a[1],u+b[0]*1.08,b[1],.15,.12,'wood','#6b3a24')
            for d in(-.45,-.15,.15,.45):q.bar(u+d,1.5,u+d,3.6,.035,.06,'wood','#6b3a24')
            for z in(1.9,2.4,2.9,3.4):q.bar(u-.75,z,u+.75,z,.035,.06,'wood','#6b3a24')
        for u in(-5.4,3.7):
            q=Q[k];x,y,_=q.P(u,0,.22);m.box(x-.22,x+.22,y-.75,y+.75,0,1.5,'wood','#5b3420');r.solid(x,y,.5,1.5)
            for z in(.25,.7,1.12):
                for i in range(13):a=u-.66+i*.105;e=Pl(m,q.P(0,0,.44),q.u,q.n);e.bar(a,z,a,z+.27,.075,.05,'conc',rn.choice(['#1f5a3c','#7d1f22','#23304f','#c79a35']))
    # الثريا
    z=5.0;m.cyl(0,0,z+.5,H+3.6,.02,.02,6,'metal','#a57f2e',False)
    for R_,zz,n in((1.7,z,24),(1.15,z+.45,16),(.6,z+.85,10)):
        for i in range(n):
            a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;m.obj(curve([(R_*math.cos(a),R_*math.sin(a),zz),(R_*math.cos(b),R_*math.sin(b),zz)],.035,2,False),'metal','#d9a93e');m.lathe(R_*math.cos(a),R_*math.sin(a),[(.045,zz),(.07,zz+.10),(.04,zz+.2),(0,zz+.24)],8,'emis','#fff0c8',g=(4,3.3,2))
    for i in range(6):t=i*math.pi/3;m.obj(curve([(1.7*math.cos(t),1.7*math.sin(t),z),(1.0*math.cos(t),1.0*math.sin(t),z+.75),(0,0,z+1.3)],.018),'metal','#d9a93e')
    r.L+=[(0,0,4.6,34)]
    for x in(-9,9):
        for y in(-6,0,6):m.lathe(x,y,[(.28,H-.02),(.28,H-.08),(0,H-.09)],14,'emis','#fff4dc',g=(3,2.7,2));r.L.append((x,y,H-.7,13))
    for y in(-8,8):r.L.append((0,y,H-1,10))
    door(m,Q[0]);return r
def rest():
    r=Room();m=r.m;W,D,H=7.2,6.2,3.7;rn=random.Random(9)
    for i in range(24):
        for j in range(21):x=-W+.6*i;y=-D+12.4/21*j;floor(m,x+.005,x+.595,y+.005,y+.585,0,'trav','#efe7da' if (i+j)%2 else '#d9cdbb')
    floor(m,-W,W,-D,D,-.01,'conc','#8a8278')
    Q=[Pl(m,(*o,0),u,n) for o,u,n,_ in R4(W,D)];E=[e for *_,e in R4(W,D)]
    for k,q in enumerate(Q):rect(m,q,-E[k],E[k],0,1.2,0,'conc','#a32a22');rect(m,q,-E[k],E[k],1.2,H,0,'plas','#f6ecd8');q.bar(-E[k],1.2,E[k],1.2,.07,.04,'wood','#e2b04a')
    ceil(m,-W,W,-D,D,H,'plas','#faf5ea')
    for x in(-4.6,0,4.6):
        for y in(-4,0,3.6):m.box(x-.6,x+.6,y-.6,y+.6,H-.04,H-.03,'emis','#fff6e4',(3,2.8,2.4));r.L.append((x,y,H-.5,6.5))
    # المنضدة وما خلفها
    m.box(-5.4,5.4,2.6,3.3,0,1.02,'conc','#b3302a');m.box(-5.5,5.5,2.5,3.4,1.02,1.09,'trav','#e9e2d6');r.solid(0,2.95,11,.95);q=Pl(m,(0,2.6,0),(1,0),(0,-1))
    for i in range(12):q.bar(-5.2+i*.945,.1,-5.2+i*.945,.95,.05,.03,'wood','#e2b04a')
    for x in(-3.2,0,3.2):m.box(x-.22,x+.22,2.72,2.95,1.09,1.46,'metal','#24272b');m.box(x-.30,x+.30,2.62,2.70,1.2,1.5,'glass','#101418')
    q=Q[2];q.bar(-6.6,.95,6.6,.95,.08,.75,'metal','#b9bec2');q.bar(-6.6,.45,6.6,.45,.9,.70,'metal','#cfd3d6');r.solid(0,5.8,13.4,.9)
    for i in range(9):   # أدراج دجاج مقرمش وبطاطس
        x=-5.6+i*1.4;y=5.75;m.box(x-.55,x+.55,y-.32,y+.32,1.0,1.05,'metal','#d9dde0')
        for a in range(14):px,py=x+rn.uniform(-.42,.42),y+rn.uniform(-.22,.22);s=rn.uniform(.06,.10);m.lathe(px,py,[(s,1.05),(s*1.15,1.05+s*.6),(s*.6,1.05+s*1.3),(0,1.05+s*1.45)],7,'conc',rn.choice(['#c9822e','#b86f22','#d99a42']) if i%3<2 else '#e8b94e')
    q.bar(-6.6,1.75,6.6,1.75,.05,.5,'metal','#cfd3d6')
    for i in range(40):x=-6.4+i*.33;c='#b3302a' if i%4 else '#f6ecd8';m.lathe(x,5.95,[(.07,1.78),(.095,2.02),(.10,2.03),(0,2.03)],9,'conc',c)
    for u,w_ in((-4.2,3.9),(0,3.4),(4.2,4.2)):q.bar(u-w_/2,2.86,u+w_/2,2.86,.72,.10,'wood','#3a1512');q.frame(u-w_/2,u+w_/2,2.5,3.22,.05,.13,'metal','#e2b04a')
    # طاولات وكراسٍ
    for x,y in((-5.4,-3.8),(-2.4,-3.8),(2.4,-3.8),(5.4,-3.8),(-5.4,-.5),(5.4,-.5),(-2.4,-.5),(2.4,-.5)):
        m.lathe(x,y,[(.30,0),(.28,.04),(.05,.07),(.05,.70),(.0,.70)],14,'metal','#4a4d50');m.obj(bevbox(x-.55,x+.55,y-.42,y+.42,.70,.75,.02),'wood','#d8a45a');r.solid(x,y,1.15,.9)
        for s in(-1,1):
            cy=y+s*.78;m.obj(bevbox(x-.42,x+.42,cy-.2,cy+.2,.40,.47,.03),'fabric','#a32a22');m.obj(bevbox(x-.42,x+.42,cy+s*.2-.03,cy+s*.2+.03,.50,.95,.02),'fabric','#a32a22')
            for a in(-.36,.36):
                for b in(-.16,.16):m.cyl(x+a,cy+b,0,.40,.016,.016,6,'metal','#2a2c2e',False)
            r.solid(x,cy,.9,.45)
        if rn.random()<.7:m.box(x-.32,x+.10,y-.18,y+.14,.75,.77,'conc','#b3302a');m.lathe(x-.02,y+.02,[(.05,.77),(.065,.92),(0,.92)],10,'conc','#f6ecd8');[m.lathe(x-.22+.07*a,y-.06+.05*(a%2),[(.035,.77),(.04,.81),(0,.84)],6,'conc','#c9822e') for a in range(3)]
    door(m,Q[0]);return r
def perfume():
    r=Room();m=r.m;W,D,H=6.6,6.6,4.9;rn=random.Random(13)
    for i in range(14):
        for j in range(14):a=2*W/14;x=-W+a*i;y=-D+a*j;k=rn.uniform(.95,1.03);floor(m,x+.004,x+a-.004,y+.004,y+a-.004,0,'trav',tuple(v*k for v in lin('#f0e6d6' if (i+j)%2 else '#e0cfae')))
    floor(m,-W,W,-D,D,-.01,'conc','#9a8f7c')
    Q=[Pl(m,(*o,0),u,n) for o,u,n,_ in R4(W,D)];E=[e for *_,e in R4(W,D)]
    for k,q in enumerate(Q):rect(m,q,-E[k],E[k],0,H,0,'plas','#f3ead8');q.bar(-E[k],H-.2,E[k],H-.2,.4,.25,'plas','#efe2c6');q.bar(-E[k],.1,E[k],.1,.2,.06,'wood','#7a5230')
    ceil(m,-W,W,-D,D,H,'plas','#faf4e6');CO=['#d9a63c','#b9d3dc','#e7b7c0','#8c5a2b','#d8c7e0','#7fae9a','#f0dca0','#c06a5a']
    for k,us in((1,(-4.4,-1.6,1.2,4.0)),(2,(-4.6,-2.3,2.3,4.6)),(3,(-4.0,-1.2,1.6))):
        q=Q[k]
        for u in us:
            w=2.1;q.frame(u-w/2,u+w/2,.55,3.25,.12,.42,'wood','#8a5a34');rect(m,q,u-w/2,u+w/2,.55,3.25,.02,'emis','#fff0cf',(1.1,.92,.62));q.bar(u-w/2,.28,u+w/2,.28,.55,.45,'wood','#7a4a2a')
            for z in(.75,1.35,1.95,2.55):
                q.bar(u-w/2+.06,z-.03,u+w/2-.06,z-.03,.03,.38,'glass','#cfe3e6');v=u-w/2+.18
                while v<u+w/2-.12:x,y,_=q.P(v,0,.24);bottle(m,x,y,z,rn.choice(CO),rn.uniform(.20,.38),rn.uniform(.04,.065),rn.choice(['#d8b04a','#e9e9e4','#2a2422']));v+=rn.uniform(.16,.24)
            x,y,_=q.P(u,0,.25);ho=abs(q.u[0])>.5;r.solid(x,y,w+.1 if ho else .55,.55 if ho else w+.1)
    # جزيرتا عرض زجاجيتان
    for x,y in((-2.2,-.8),(2.2,-.8)):
        m.lathe(x,y,[(.85,0),(.85,.10),(.78,.12),(.78,.80),(.88,.84),(.88,.92),(0,.92)],30,'wood','#8a5a34');r.solid(x,y,1.6,1.6)
        for R_,n,z in((.68,12,.92),(.40,8,.92)):
            for i in range(n):t=2*math.pi*i/n;bottle(m,x+R_*math.cos(t),y+R_*math.sin(t),z,rn.choice(CO),rn.uniform(.22,.34),.05,'#d8b04a')
        m.lathe(x,y,[(.22,.92),(.22,1.3),(0,1.3)],18,'trav','#f0e6d6');m.lathe(x,y,[(.05,1.3),(.16,1.36),(.19,1.55),(.12,1.72),(.05,1.78),(.05,1.86),(.09,1.88),(.07,2.02),(0,2.05)],16,'glass','#d9a63c')
    m.box(-.9,.9,3.2,3.9,0,1.0,'wood','#8a5a34');m.box(-.98,.98,3.1,4.0,1.0,1.06,'trav','#f0e6d6');r.solid(0,3.55,2,.95)
    # درج حلزوني
    for i in range(15):
        a=math.pi*.98+i*.27;b=a+.30;z=.22+i*.30;c=(-4.6,4.4);p=lambda t,R_,z:(c[0]+R_*math.cos(t),c[1]+R_*math.sin(t),z);F=[p(a,.14,z),p(a,1.5,z),p(b,1.5,z),p(b,.14,z)];m.poly(F,'wood','#a06a3c');m.poly([(x,y,zz-.06) for x,y,zz in F][::-1],'wood','#8a5a34');m.cyl(*p((a+b)/2,1.44,0)[:2],z,z+.9,.014,.014,5,'metal','#d9a93e',False)
        G=[p(a,1.5,z-.06),p(b,1.5,z-.06),p(b,1.5,z),p(a,1.5,z)];m.poly(G,'wood','#8a5a34')
    m.obj(curve([(-4.6+1.44*math.cos(math.pi*.98+i*.27+.15),4.4+1.44*math.sin(math.pi*.98+i*.27+.15),1.12+i*.30) for i in range(13)],.03),'metal','#d9a93e');m.cyl(-4.6,4.4,0,H,.12,.12,14,'wood','#7a4a2a',False);r.solid(-4.6,4.4,2.9,2.9)
    z=3.3
    for R_,zz,n in((.75,z,14),(.45,z+.3,9)):
        for i in range(n):t=2*math.pi*i/n;m.lathe(R_*math.cos(t),-.2+R_*math.sin(t),[(.03,zz),(.06,zz+.09),(.03,zz+.18),(0,zz+.2)],7,'emis','#fff0c8',g=(4,3.3,2.1));m.lathe(R_*math.cos(t),-.2+R_*math.sin(t),[(0,zz-.22),(.02,zz-.15),(0,zz-.02)],5,'glass','#eef6fa')
        m.obj(curve([(R_*math.cos(2*math.pi*i/20),-.2+R_*math.sin(2*math.pi*i/20),zz) for i in range(21)],.025,2,False),'metal','#d9a93e')
    m.cyl(0,-.2,z+.3,H,.012,.012,5,'metal','#a57f2e',False);r.L+=[(0,-.2,3.2,16),(-4,-4,3.8,7),(4,-4,3.8,7),(4,4,3.8,7),(-2,4,3.8,7)];door(m,Q[0]);return r
def build(f):
    r=f();d=bake(r.m,2.2,32,.8 if f is not mosque else 1.1,False);d=smooth(d,35);co,n=d['co'],d['n'];E=np.full(len(co),.0,'f4')
    for x,y,z,I in r.L:v=np.array([x,y,z],'f4')-co;D2=(v*v).sum(1);dt=np.sqrt(D2);c=np.clip((v*n).sum(1)/np.maximum(dt,1e-3),0,1);E+=I*(c*.8+.2)/(D2+1.2)
    fl=(co[:,2]<.05)&(n[:,2]>.9)&(d['mat']==MATS.index('fabric'));d['ao'][fl]=np.maximum(d['ao'][fl],.85);amb=.20;k=(amb+.62*E)*np.clip(d['ao'],0,1)**.9;k=1-np.exp(-k*1.15);tint=np.stack([k,k*(.90+.10*k),k*(.76+.24*k)],1);d['col']=np.clip(d['col']*tint,0,1);d['ao']=np.ones_like(d['ao'])
    P=pack(d,0,(0,0),1.0);P['solids']=r.S;P['lamps']=[[round(float(v),2) for v in l] for l in r.L];return P
