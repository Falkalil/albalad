"""زخارف بيت نصيف معممة على بقية المباني: شبابيك معقودة، أشرطة جصية، شرفات سطح، كرانيش، أعمدة ملتصقة، فوانيس جدار"""
from core import *
import json
G1=(1.35,.92,.46);W='#f4ede0';WD='#5b3522';WD2='#6f452c'
def bx(q,x0,x1,y0,y1,z0,z1,c,m='plas',g=(0,0,0),sk=''):q.box(x0,x1,y0,y1,z0,z1,m,c,g,skip=sk)
def bar(q,a,b,w,y0,y1,c):
    L=math.hypot(b[0]-a[0],b[1]-a[1]);nx,nz=-(b[1]-a[1])/L*w/2,(b[0]-a[0])/L*w/2;Q=[(a[0]+nx,a[1]+nz),(b[0]+nx,b[1]+nz),(b[0]-nx,b[1]-nz),(a[0]-nx,a[1]-nz)][::-1]
    q.poly([(x,y1,z) for x,z in Q],'plas',c)
    for i in range(4):u,v=Q[i],Q[(i+1)%4];q.poly([(u[0],y0,u[1]),(v[0],y0,v[1]),(v[0],y1,v[1]),(u[0],y1,u[1])],'plas',c)
def star(q,x,z,r,y,c,d=.018,n=8):
    P=[(x+(r if i%2==0 else r*.52)*math.cos(math.pi*i/n),z+(r if i%2==0 else r*.52)*math.sin(math.pi*i/n)) for i in range(2*n)]
    for i in range(2*n):a,b=P[i],P[(i+1)%(2*n)];q.poly([(x,y-d,z),(*[a[0],y,a[1]],),(b[0],y,b[1])],'plas',c)
def arch(R,zs,n=12):return [(R*math.cos(math.pi*i/n),zs+R*.96*math.sin(math.pi*i/n)) for i in range(n+1)]
def archwin(k):
    q=M();lit=k in(0,2);R=.50;Ro=.66;z0=.80;zs=1.98;Y=-.17;g=G1 if lit else (.02,.02,.022)
    bx(q,-.90,.90,-.03,0,.46,2.88,W,sk='n')
    # عقد بارز بحنية داخلية
    I,O=arch(R,zs),arch(Ro,zs)
    for i in range(len(I)-1):
        a,b,c,d=I[i],I[i+1],O[i+1],O[i];q.poly([(a[0],Y,a[1]),(d[0],Y,d[1]),(c[0],Y,c[1]),(b[0],Y,b[1])],'plas',W)
        q.poly([(d[0],Y,d[1]),(d[0],-.03,d[1]),(c[0],-.03,c[1]),(c[0],Y,c[1])],'plas',W);q.poly([(a[0],Y,a[1]),(b[0],Y,b[1]),(b[0],-.03,b[1]),(a[0],-.03,a[1])],'plas','#e4d9c6')
        e,f=arch(Ro+.05,zs)[i],arch(Ro+.05,zs)[i+1];q.poly([(d[0]*.97,Y-.03,zs+(d[1]-zs)*.97),(e[0],Y-.03,e[1]),(f[0],Y-.03,f[1]),(c[0]*.97,Y-.03,zs+(c[1]-zs)*.97)],'plas','#fbf6ec');q.poly([(e[0],Y-.03,e[1]),(e[0],-.03,e[1]),(f[0],-.03,f[1]),(f[0],Y-.03,f[1])],'plas','#fbf6ec')
    for s in(-1,1):
        a,b=sorted((s*R,s*Ro));bx(q,a,b,Y,-.03,z0,zs,W,sk='n');bx(q,a-.03,b+.03,Y-.035,-.03,zs-.07,zs+.02,'#fbf6ec',sk='n');bx(q,a-.02,b+.02,Y-.025,-.03,z0,z0+.09,'#fbf6ec',sk='n')
        bx(q,s*.52-.05,s*.52+.05,-.20,-.03,.50,.70,W,sk='n')
    bx(q,-.78,.78,-.27,-.03,.70,.80,'#fbf6ec',sk='n');bx(q,-.07,.07,Y-.06,-.03,zs+R*.92,zs+Ro+.10,'#fbf6ec',sk='n')
    # زجاج
    q.poly([(-R,-.045,z0),(R,-.045,z0),(R,-.045,zs),(-R,-.045,zs)],'glass','#8a7a58' if lit else '#2c3a42',g)
    C=['#2f6f9a','#d99a2c','#3d8a56','#b5402e','#d99a2c','#2f6f9a']
    for i in range(6):
        t0,t1=math.pi*i/6,math.pi*(i+1)/6;tm=(t0+t1)/2;P=[(0,-.045,zs+.03)]+[(R*math.cos(t),-.045,zs+.03+R*.92*math.sin(t)) for t in(t0,tm,t1)];c=C[(i+k)%6];q.poly(P,'glass',c,tuple(1.5*v+.10 for v in lin(c)) if lit else (.01,.01,.01))
    # خشب
    y=-.075
    for x in(-R+.03,0,R-.03):bx(q,x-.032,x+.032,y,-.045,z0,zs,WD,sk='ntb')
    for z in(z0,z0+.56,zs-.03):bx(q,-R,R,y-.008,-.045,z,z+.065,WD,sk='nwe')
    for i in range(1,6):t=math.pi*i/6;bar(q,(.10*math.cos(t),zs+.03+.10*math.sin(t)),(R*.98*math.cos(t),zs+.03+R*.92*math.sin(t)),.026,-.045,y,WD)
    H=arch(.13,zs+.03,8);[bar(q,H[i],H[i+1],.03,-.045,y,WD) for i in range(8)];H=arch(R-.03,zs+.03,10);[bar(q,H[i],H[i+1],.05,-.045,y,WD) for i in range(10)]
    for s in(-1,1):   # حشوة سفلية منقوشة وقضبان
        cx=s*.25;bx(q,cx-.19,cx+.19,y+.005,-.045,z0+.065,z0+.56,WD2,sk='n');bx(q,cx-.15,cx+.15,y-.010,y+.005,z0+.11,z0+.515,WD,sk='n');star(q,cx,z0+.31,.115,y-.010,'#8a5a3a')
        for i in range(4):x=cx-.15+.10*i;bx(q,x-.008,x+.008,y-.012,y+.004,z0+.63,zs-.03,'#1d1c1c' if k==1 else WD2,sk='ntb')
        for z in(1.62,1.80):bx(q,cx-.20,cx+.20,y-.014,y+.004,z-.009,z+.009,'#1d1c1c' if k==1 else WD2,sk='nwe')
    if k==2 or k==1:   # درفتا شيش مفتوحتان بارزتان
        c='#5f7f72' if k==1 else WD
        for s in(-1,1):
            w=.40;A=math.radians(38);dx,dy=math.cos(A)*s,-math.sin(A);p=lambda u,z,o=0:(s*.66+dx*u-dy*o*s*-1*0+0,-.17+dy*u-o,z)
            for u0,u1,z_0,z_1 in((0,.05,z0,zs+.05),(w-.05,w,z0,zs+.05),(.05,w-.05,z0,z0+.07),(.05,w-.05,zs-.02,zs+.05),(.05,w-.05,1.36,1.42)):
                Q=[p(u0,z_0,.02),p(u1,z_0,.02),p(u1,z_1,.02),p(u0,z_1,.02)];q.poly(Q if s>0 else Q[::-1],'plas',c);B=[p(u0,z_0,-.015),p(u1,z_0,-.015),p(u1,z_1,-.015),p(u0,z_1,-.015)];q.poly(B[::-1] if s>0 else B,'plas',c)
            Q=[p(w,z0,.02),p(w,z0,-.015),p(w,zs+.05,-.015),p(w,zs+.05,.02)];q.poly(Q if s>0 else Q[::-1],'plas',c)
            for i in range(14):
                z=z0+.085+i*.082
                if 1.33<z<1.40:continue
                Q=[p(.05,z,.016),p(w-.05,z,.016),p(w-.05,z+.06,-.012),p(.05,z+.06,-.012)];q.poly(Q if s>0 else Q[::-1],'plas',c);q.poly(Q[::-1] if s>0 else Q,'plas',c)
    return q
def band(k):
    """شريط جصي منقوش بعرض وحدة 4 م"""
    q=M();h=.42;c=['#d9b39d','#e6d6b8'][k];n=8 if k==0 else 6;w=4/n;f='#f7f0e4'
    bx(q,-2,2,-.03,0,0,h,c,sk='nwe')
    for a,b,o in((0,.045,.075),(h-.045,h,.075),(.06,.075,.05),(h-.075,h-.06,.05)):bx(q,-2,2,-o,-.03,a,b,f,sk='nwe')
    for i in range(n):
        x=-2+(i+.5)*w;z=h/2;a=w/2;b=.125
        if k==0:
            for p,r in(((x-a,z),(x,z+b)),((x,z+b),(x+a,z)),((x+a,z),(x,z-b)),((x,z-b),(x-a,z))):bar(q,p,r,.030,-.03,-.055,f)
            star(q,x,z,.075,-.034,f,.02);star(q,x-a,z+.10,.034,-.034,f,.012,4);star(q,x-a,z-.10,.034,-.034,f,.012,4)
        else:
            star(q,x,z,.115,-.034,f,.026)
            for s in(-1,1):bar(q,(x+s*.16,z-.10),(x+s*.16,z+.10),.026,-.03,-.052,f);bar(q,(x+s*.16,z),(x+s*a,z),.026,-.03,-.05,f)
    return q
def crest():
    q=M();c='#f3ecdf';n=8;w=4/n;bx(q,-2,2,-.08,.16,0,.07,c,sk='wen' if 0 else 'we');t=(-.03,.10)
    for i in range(n):
        x=-2+(i+.5)*w;P=[(-.40,.07),(.40,.07),(.40,.17),(.27,.17),(.27,.27),(.14,.27),(.14,.36),(0,.46),(-.14,.36),(-.14,.27),(-.27,.27),(-.27,.17),(-.40,.17)];F=[(x+u*w,z) for u,z in P]
        # أوجه محدبة
        for a,b,z,e in((-.40,.40,.07,.17),(-.27,.27,.17,.27),(-.14,.14,.27,.36)):bx(q,x+a*w,x+b*w,*t,z,e,c,sk='b')
        T=[(x-.14*w,.36),(x+.14*w,.36),(x,.46)];q.poly([(u,t[0],z) for u,z in T],'plas',c);q.poly([(u,t[1],z) for u,z in T][::-1],'plas',c)
        q.poly([(T[1][0],t[0],T[1][1]),(T[1][0],t[1],T[1][1]),(T[2][0],t[1],T[2][1]),(T[2][0],t[0],T[2][1])],'plas',c);q.poly([(T[2][0],t[0],T[2][1]),(T[2][0],t[1],T[2][1]),(T[0][0],t[1],T[0][1]),(T[0][0],t[0],T[0][1])],'plas',c)
    return q
def cornice():
    q=M();c='#efe7d8';bx(q,-2,2,-.10,0,0,.08,c,sk='nwe');bx(q,-2,2,-.06,0,.08,.20,'#dccdb2',sk='nwe')
    for i in range(16):x=-2+(i+.5)*.25;bx(q,x-.06,x+.06,-.19,-.06,.20,.32,c,sk='n')
    bx(q,-2,2,-.24,0,.32,.40,c,sk='nwe');bx(q,-2,2,-.34,0,.40,.47,'#f7f1e6',sk='nwe');return q
def pil():
    q=M();c='#efe6d6';w=.16;bx(q,-w,w,-.075,0,0,3.6,c,sk='ntb');bx(q,-w-.04,w+.04,-.11,0,.12,.30,c,sk='n');bx(q,-w-.04,w+.04,-.12,0,3.10,3.20,'#f7f1e6',sk='n');bx(q,-w-.07,w+.07,-.15,0,3.20,3.30,'#f7f1e6',sk='n')
    for a,b in((-.105,-.085),(.085,.105)):bx(q,a,b,-.092,-.075,.42,2.98,'#fbf6ec',sk='n')
    for z in(.42,2.96):bx(q,-.105,.105,-.092,-.075,z,z+.02,'#fbf6ec',sk='n')
    star(q,0,1.72,.075,-.076,'#fbf6ec',.018);star(q,0,3.0-.18,.05,-.076,'#fbf6ec',.014,4);return q
def lant():
    q=M();c='#33261a';b='#7a5a2a';bx(q,-.045,.045,-.02,0,-.10,.22,c,sk='n')
    q.obj(curve([(0,-.01,.16),(0,-.18,.26),(0,-.34,.22),(0,-.36,.14)],.013,4,bres=1),'plas',c);q.obj(curve([(0,-.01,-.02),(0,-.14,.06),(0,-.20,.17)],.009,3,bres=1),'plas',c)
    q.lathe(0,-.36,[(.015,.14),(.11,.05),(.12,.03),(.10,.02)],6,'plas',b);q.lathe(0,-.36,[(0,-.30),(.03,-.28),(.07,-.24),(.075,-.225)],6,'plas',b);q.lathe(0,-.36,[(.066,-.225),(.092,.02)],6,'glass','#ffd99a',g=(2.6,1.75,.85))
    for i in range(6):a=i*math.pi/3;q.obj(curve([(.070*math.cos(a),-.36+.070*math.sin(a),-.225),(.097*math.cos(a),-.36+.097*math.sin(a),.02)],.006,1,bez=False,bres=0),'plas',c)
    return q
if __name__=='__main__':
    p='../b6/t/mods.json';P=json.load(open(p))
    for n,f,d in(('V3',lambda:archwin(0),.5),('V4',lambda:archwin(1),.5),('V5',lambda:archwin(2),.5),('T0',lambda:band(0),.25),('T1',lambda:band(1),.25),('T2',crest,.4),('T3',cornice,.5),('T4',pil,.3),('T5',lant,.3)):
        x=smooth(bake(f(),d,28,1.5,False),32);P[n]=pack(x,0,(0,0),.42);print(n,len(x['co'])//3,P[n]['lo'],P[n]['hi'])
    json.dump(P,open(p,'w'),separators=(',',':'))
