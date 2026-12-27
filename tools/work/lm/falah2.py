"""مدرسة الفلاح على صور الموقع: جدار الشارع الطويل بشبابيك الشيش الخضراء والباب المنقوش، والقبة الخضراء، وفناء المبنى التاريخي بسوره، وبوابة المدرسة نصف الدائرية. والبيك."""
from core import *
import falah as F,random,json,sys
from falah import seg,onion
from kiosk import Pl,bb
PL='#ece2cf';PD='#d8ccb4';G='#3f8550';G2='#4d9a5f';GD='#1f4d34';PK='#dcb9a0';CR='#e9ddc3'
def hole(m,q,u0,u1,z0,z1,op,col=PL):
    """خلية جدار بفتحة: op=(مركز,عرض,أسفل,أعلى,ارتفاع القوس,نوع)"""
    P=q.P
    if not op:m.poly([P(u0,z0),P(u1,z0),P(u1,z1),P(u0,z1)],'plas',col);return
    u,w,za,zb,rise,kind=op;a,b=u-w/2,u+w/2;A=seg(u,w,zb,rise,10) if rise else [(b,zb),(a,zb)];zs=zb-rise;d=-.26
    if za>z0+.001:m.poly([P(u0,z0),P(u1,z0),P(u1,za),P(u0,za)],'plas',col)
    m.poly([P(u0,za),P(a,za),P(a,A[-1][1]),P(u0,A[-1][1])],'plas',col);m.poly([P(b,za),P(u1,za),P(u1,A[0][1]),P(b,A[0][1])],'plas',col);m.poly([P(u0,A[-1][1]),P(a,A[-1][1]),P(a,z1),P(u0,z1)],'plas',col);m.poly([P(b,A[0][1]),P(u1,A[0][1]),P(u1,z1),P(b,z1)],'plas',col)
    for p,s in zip(A,A[1:]):m.poly([P(*s),P(*p),P(p[0],z1),P(s[0],z1)],'plas',col)
    O=[(b,za)]+A+[(a,za)]
    for p,s in zip(O,O[1:]):m.poly([P(*p),P(*s),P(*s,d),P(*p,d)],'plas',PD)
    m.poly([P(a,za),P(b,za),P(b,za,d),P(a,za,d)],'plas',PD)
    if kind=='arc':return
    # إطار أخضر عريض بارز
    if kind!='gl':
        for p,s in zip(O,O[1:]):q.bar(*p,*s,.15,.055,'wood',G)
        q.bar(a-.07,za,b+.07,za,.15,.07,'wood',G)
    lit=kind in('gl','sash') and int(u*7+za*3)%2==0
    m.poly([P(x,z,d+.01) for x,z in O],'glass' if kind=='gl' else 'wood','#33454a' if kind=='gl' else '#173322',(.9,.62,.3) if lit else (0,0,0))
    r=Pl(m,P(0,0,-.13),q.u,q.n);r.o=P(0,0,-.13)
    if kind=='gl':
        for x in(a+.04,u,b-.04):r.bar(x,za,x,zb,.07,.05,'wood','#2f6b5c')
        for z in(za+.04,zb-.04):r.bar(a,z,b,z,.07,.05,'wood','#2f6b5c')
        for s_ in(-1,1):r.bar(u+s_*w*.25,za,u+s_*w*.25,zb,.04,.04,'wood','#2f6b5c')
        return
    H=zs-za;nl=2 if w>.95 else 1;rows=2 if H>1.7 else 1
    for i in range(nl):
        x0=a+.03+i*(w-.06)/nl;x1=x0+(w-.06)/nl
        for j in range(rows):
            y0=za+.03+j*(H-.05)/rows;y1=y0+(H-.05)/rows
            for t in((x0+.045,y0,x0+.045,y1),(x1-.045,y0,x1-.045,y1),(x0,y0+.045,x1,y0+.045),(x0,y1-.045,x1,y1-.045)):r.bar(*t,.09,.07,'wood',G2)
            z=y0+.13
            while z<y1-.10:   # شرائح مائلة
                A_=[r.P(x0+.09,z,.055),r.P(x1-.09,z,.055),r.P(x1-.09,z+.085,.008),r.P(x0+.09,z+.085,.008)];m.poly(A_,'wood',G);z+=.10
    if rise:   # شمسة القوس
        r.bar(a,zs,b,zs,.10,.08,'wood',G2);m.poly([r.P(x,z,.02) for x,z in A],'wood',G)
        for i in range(1,12):
            t=math.pi*i/12;x=u+w*.47*math.cos(t);R=(w*w/4+rise*rise)/(2*rise);z=zb-R+math.sqrt(max(0,R*R-(x-u)**2))-.03;r.bar(u+.10*math.cos(t),zs+.06,x,max(zs+.06,z),.032,.035,'wood',G2)
        r.star(u,zs+.05,.10,G2,.05,8)
def lattice_star(m,q,u0,u1,z0,z1,c='#d8cdb8',cell=.36):
    q.frame(u0,u1,z0,z1,.10,.08,'conc',c);n=max(1,round((u1-u0)/cell));k=max(1,round((z1-z0)/cell));a,b=(u1-u0)/n,(z1-z0)/k
    for i in range(n):
        for j in range(k):
            x,z=u0+(i+.5)*a,z0+(j+.5)*b
            for s in(-1,1):q.bar(x-a/2,z-s*b/2,x+a/2,z+s*b/2,.045,.05,'conc',c)
            q.bar(x-a/2,z,x+a/2,z,.035,.04,'conc',c);q.bar(x,z-b/2,x,z+b/2,.035,.04,'conc',c)
def domeG(m,x,y,z,R,n=28,drum=True):
    """قبة بلاط أخضر وأبيض بحراشف"""
    r=random.Random(int(R*100));K=14;Q=lambda k:(R*math.cos(k/K*1.5)*(1+.05*math.sin(k/K*math.pi)),z+R*1.08*math.sin(k/K*1.5))
    if drum:m.lathe(x,y,[(R*1.05,z-1.0),(R*1.05,z-.12),(R*1.13,z-.06),(R*1.13,z+.02),(R*.98,z+.03)],n,'plas','#e6dcc6')
    C=['#6d8674','#7a9180','#5f7867','#d6d2bf','#8a9d8a','#c2c3ad']
    for k in range(K):
        (r0,z0),(r1,z1)=Q(k),Q(k+1)
        for i in range(n):
            u,v=2*math.pi*(i+(k%2)*.5)/n,2*math.pi*(i+1+(k%2)*.5)/n;mid=(u+v)/2;c=C[3 if (i*3+k*5)%7<2 else r.choice((0,0,1,2,4,5))]
            m.poly([(x+r0*math.cos(u),y+r0*math.sin(u),z0),(x+r0*math.cos(v),y+r0*math.sin(v),z0),(x+r1*math.cos(v),y+r1*math.sin(v),z1),(x+r1*math.cos(u),y+r1*math.sin(u),z1)],'trav',c)
    t=Q(K)[1];m.lathe(x,y,[(R*.10,t-.02),(R*.05,t+.10),(R*.09,t+.20),(R*.03,t+.34),(R*.07,t+.44),(.02,t+.58),(.012,t+1.0),(0,t+1.02)],12,'metal','#6f8a5a')
def lantern_t(m,x,y,z,R,dc='#7d8a80'):
    """برج صغير بعقود وقبة"""
    m.lathe(x,y,[(R*1.15,z),(R*1.15,z+.25),(R,z+.3),(R,z+.5)],8,'plas',PL,ph=math.pi/8)
    for i in range(8):t=math.pi/8+i*math.pi/4;m.cyl(x+R*.88*math.cos(t),y+R*.88*math.sin(t),z+.5,z+1.7,.10,.10,6,'plas','#f1e8d8',False)
    m.cyl(x,y,z+.5,z+1.7,R*.55,R*.55,8,'conc','#3a4a42');m.lathe(x,y,[(R*.96,z+1.62),(R*1.1,z+1.75),(R*1.18,z+1.85),(R*1.18,z+1.95),(R,z+1.97)],8,'plas','#f1e8d8',ph=math.pi/8)
    K=6
    for k in range(K):m.lathe(x,y,[(R*math.cos(k/K*1.5),z+1.97+R*1.05*math.sin(k/K*1.5)),(R*math.cos((k+1)/K*1.5),z+1.97+R*1.05*math.sin((k+1)/K*1.5))],16,'plas',dc)
    m.lathe(x,y,[(.05,z+1.95+R*1.05),(.09,z+2.1+R),(.02,z+2.25+R),(0,z+2.7+R)],8,'metal','#8f8a5a')
def portal(m,q,u):
    """الباب المنقوش: قائمان أخضران، وتاج حجري منحوت بلوحة وثلاث كرات"""
    CV='#5a4636';C2='#8a7258'
    m.poly([q.P(u-.95,0,-.38),q.P(u+.95,0,-.38),q.P(u+.95,3.0,-.38),q.P(u-.95,3.0,-.38)],'metal',GD)
    r=Pl(m,q.P(0,0,-.36),q.u,q.n);r.o=q.P(0,0,-.36)
    for s_ in(-1,1):
        for k in range(4):x0,x1=sorted((u+s_*.07,u+s_*.88));r.frame(x0,x1,.15+k*.56,.62+k*.56,.05,.05,'metal','#2f6b48');r.star((x0+x1)/2,.39+k*.56,.14,'#2f6b48',.04,8);r.bar(x0,.20+k*.56,x1,.58+k*.56,.03,.035,'metal','#2f6b48');r.bar(x0,.58+k*.56,x1,.20+k*.56,.03,.035,'metal','#2f6b48')
    r.bar(u,.1,u,2.9,.06,.07,'metal','#2f6b48')
    A=seg(u,2.0,2.95,.98,14)
    for p,s in zip(A,A[1:]):q.bar(*p,*s,.30,.22,'wood',G);q.bar(p[0]*1.0,p[1],*s,.12,.30,'wood',G2)
    for s_ in(-1,1):
        q.bar(u+s_*1.05,0,u+s_*1.05,2.0,.26,.24,'wood',G);q.bar(u+s_*1.42,0,u+s_*1.42,3.55,.34,.30,'wood',G);q.bar(u+s_*1.42,.0,u+s_*1.42,.35,.44,.36,'wood',G2)
    # التاج
    q.bar(u-1.35,3.42,u+1.35,3.42,.95,.18,'stone',CV)
    rn=random.Random(5)
    for i in range(46):
        x=u+rn.uniform(-1.3,1.3);z=rn.uniform(2.98,3.85)
        if abs(x-u)<.52 and 3.12<z<3.72 or z<2.0+.98+.0 and abs(x-u)<.6:continue
        q.star(x,z,rn.uniform(.06,.13),rn.choice([C2,'#a08a6c','#75604a']),.24,rn.choice((5,6,8)))
    q.bar(u-.5,3.42,u+.5,3.42,.58,.24,'stone','#6e5c4a');q.frame(u-.5,u+.5,3.13,3.71,.06,.29,'stone','#a08a6c')
    for k in range(5):q.bar(u-.40,3.22+k*.10,u+.40-.12*(k%2),3.22+k*.10,.030,.265,'stone','#c9b794')
    for s_ in(-1,1):
        for i in range(8):t=i/7;q.star(u+s_*(.62+.55*t),2.72+.75*t+.10*math.sin(t*3),.12,C2,.26,8)
    q.bar(u-1.66,3.98,u+1.66,3.98,.16,.40,'wood',G);q.bar(u-1.72,4.10,u+1.72,4.10,.10,.48,'wood',G2)
    for x,c,R in((u,'#a8432e',.24),(u-1.18,'#8fa8a8',.25),(u+1.18,'#8fa8a8',.25)):q.bar(x-.01,3.74,x+.01,3.74,R*1.5,.28,'stone',CV);q.star(x,3.74,R*1.15,CV,.30,16);q.star(x,3.74,R,c,.34,18)
def falah():
    m=M();r=random.Random(3);X0,X1,Y0,Y1=-19,15,-13,-5;Z1,ZT=4.35,8.3
    q=Pl(m,(0,Y0,0),(1,0),(0,-1))
    # خلايا جدار الشارع: (من، إلى، فتحة أرضية، فتحة علوية)
    big=lambda c,w=1.45:(c,w,4.75,7.75,.55,'sh');sm=lambda c:(c,.85,1.35,2.75,0,'sh')
    C=[(-19,-16.2,None,big(-17.6,1.3)),(-16.2,-13.4,(-14.8,1.7,.25,3.65,.75,'sh'),big(-14.8)),(-13.4,-10.6,None,None),(-10.6,-8.0,sm(-9.3),big(-9.3)),(-8.0,-5.2,sm(-6.6),big(-6.6)),(-5.2,-2.5,sm(-3.9),big(-3.9)),(-2.5,1.5,(-.5,1.9,0,2.95,.95,'arc'),big(-.5,1.6)),(1.5,4.3,(2.9,1.5,.25,3.05,.65,'sh'),big(2.9)),(4.3,7.2,None,big(5.75,1.7)),(7.2,10.0,sm(8.6),big(8.6)),(10.0,12.6,sm(11.3),big(11.3)),(12.6,15,None,big(13.8,1.3))]
    for a,b,lo,up in C:hole(m,q,a,b,0,Z1,lo);hole(m,q,a,b,Z1,ZT,up)
    portal(m,q,-.5);m.box(-1.6,.6,Y0-.75,Y0,0,.14,'stone','#b8ac96')
    # رقع الجص المتقشر عند القاعدة ووسط الجدار
    for i in range(46):
        u=r.uniform(-18.6,14.6);z=r.choice((r.uniform(.05,.8),r.uniform(.05,.6),r.uniform(3.4,4.5),r.uniform(7.7,8.1)))
        if any(op and abs(u-op[0])<op[1]/2+.7 and op[2]-.4<z<op[3]+.4 for _,_,l,h in C for op in(l,h)) or abs(u+.5)<2.3 and z<4.6:continue
        n=22;R=r.uniform(.18,.7);f1,f2=r.uniform(0,6),r.uniform(0,6);rr_=[1+.22*math.sin(3*t+f1)+.16*math.sin(5*t+f2)+r.uniform(-.09,.09) for t in[2*math.pi*k/n for k in range(n)]];P=[(u+R*rr_[k]*math.cos(2*math.pi*k/n),max(.02,z+R*.5*rr_[k]*math.sin(2*math.pi*k/n))) for k in range(n)];m.poly([q.P(x,y,.006) for x,y in P],'plas',r.choice(('#e0ccb2','#dcc4a8','#e2cdb6','#d3bb9d')))
        if z<1 and r.random()<.6:m.poly([q.P(u+(x-u)*.55,z+(y-z)*.55,.010) for x,y in P],'stone','#b8a180')
    # أنابيب وأسلاك ومكيف وخزانة وأعمدة تحذير
    for z,a,b in((4.42,-18.8,-2.4),(4.50,1.5,14.8),(1.12,4.6,14.8)):m.obj(curve([q.P(a+(b-a)*i/8,z-.05*math.sin(i*1.3),.05) for i in range(9)],.026,3,bres=1),'conc','#ddd2bd')
    for x,z0,z1 in((-12.0,0,8.2),(4.5,0,8.3),(-2.3,.1,4.4),(10.0,1.1,4.5)):m.cyl(*q.P(x,0,.07)[:2],z0,z1,.055,.055,8,'conc','#e3d9c5',False)
    x,y,_=q.P(6.0,0,.36);bb(m,(x-.48,x+.48,y-.12,y+.45,2.35,2.95),'metal','#8b8778');[m.box(x-.44+i*.11,x-.41+i*.11,y-.14,y-.12,2.40,2.90,'metal','#4a4a44') for i in range(8)]
    bb(m,(6.0,7.0,Y0-.62,Y0-.12,.08,1.75),'metal','#8e9298',.02);[m.box(6.06+i*.115,6.10+i*.115,Y0-.635,Y0-.62,.2,1.65,'metal','#7a7e84') for i in range(8)]
    for x in(5.3,7.7):
        for z0,z1,c in((0,.55,'#e0a020'),(.55,.78,'#1d1d1b'),(.78,1.15,'#e0a020')):m.cyl(x,Y0-.42,z0,z1,.16,.16,14,'conc',c,False)
        m.lathe(x,Y0-.42,[(.16,1.15),(.12,1.24),(0,1.27)],14,'conc','#e0a020')
    bb(m,(-2.05,-1.80,Y0-.03,Y0,1.95,2.12),'metal','#2a5aa0',.004)
    # حافة السطح وبقية وجوه الكتلة
    bb(m,(X0-.04,X1+.04,Y0-.07,Y0+.30,ZT-.02,ZT+.50),'plas',PL,.03)
    w=Pl(m,(X0,(Y0+Y1)/2,0),(0,-1),(-1,0));hole(m,w,-4,0,0,Z1,None);hole(m,w,0,4,0,Z1,(2,.85,1.35,2.75,0,'sh'));hole(m,w,-4,0,Z1,ZT,(-2,1.3,4.75,7.5,.55,'sh'));hole(m,w,0,4,Z1,ZT,(2,1.3,4.75,7.5,.55,'sh'))
    e=Pl(m,(X1,(Y0+Y1)/2,0),(0,1),(1,0));hole(m,e,-4,4,0,Z1,None);hole(m,e,-4,0,Z1,ZT,(-2,1.0,5.2,7.2,.5,'sh'));hole(m,e,0,4,Z1,ZT,(2,1.0,5.2,7.2,.5,'sh'))
    for a in((X0-.04,X0+.26,Y0+.3,Y1),(X1-.26,X1+.04,Y0+.3,Y1),(X0,X1,Y1-.3,Y1)):m.box(*a,ZT,ZT+.5,'plas',PL)
    m.box(X0,X1,Y0+.1,Y1,ZT-.2,ZT,'conc','#cfc3ac');b=Pl(m,(-2,Y1,0),(-1,0),(0,1))
    for x0,x1 in((-17,-13),(13,17)):m.poly([b.P(x0,0),b.P(x1,0),b.P(x1,ZT+.5),b.P(x0,ZT+.5)],'plas',PL)
    # الملحق العلوي المرتفع وشبابيكه الصغيرة، وبرج الشبابيك المعقودة
    def boxup(x0,x1,y0,y1,z0,z1,ops):
        for (o,u,n,L,S) in(((( x0+x1)/2,y0,0),(1,0),(0,-1),x1-x0,'s'),((x1,(y0+y1)/2,0),(0,1),(1,0),y1-y0,'e'),(((x0+x1)/2,y1,0),(-1,0),(0,1),x1-x0,'n'),((x0,(y0+y1)/2,0),(0,-1),(-1,0),y1-y0,'w')):
            p=Pl(m,o,u,n);k=ops.get(S,1);c=L/k
            for i in range(k):
                a=-L/2+i*c;op=ops.get('op');hole(m,p,a,a+c,z0,z1,(a+c/2,*op) if op and S in ops else None)
        for a in((x0-.05,x1+.05,y0-.05,y0+.2),(x0-.05,x1+.05,y1-.2,y1+.05),(x0-.05,x0+.2,y0,y1),(x1-.2,x1+.05,y0,y1)):m.box(*a,z1,z1+.38,'plas',PL)
        m.box(x0,x1,y0,y1,z1-.1,z1,'conc','#cfc3ac')
    boxup(-17.5,-8.5,Y0+.05,-6.0,ZT+.1,11.0,dict(s=4,w=2,op=(.62,9.35,10.15,0,'sh')))
    boxup(-6.6,-1.8,-10.8,-5.2,ZT+.1,12.2,dict(s=2,e=2,op=(1.05,9.3,11.4,.5,'sh')))
    lantern_t(m,-16.4,-11.8,11.35,.95);lantern_t(m,13.9,-12.0,ZT+.45,.75,'#9aa59a');lantern_t(m,6.2,-6.4,ZT+.45,.7,'#9aa59a')
    # ===== المبنى التاريخي حول الفناء (الواجهة شمالًا) =====
    for s_ in(-1,1):
        xo,xi=s_*15,s_*7.6;L=17;yc=3.5
        f=Pl(m,((xo+xi)/2,12,0),(-1,0),(0,1));hw=3.7
        if s_>0:
            hole(m,f,-hw,hw,0,4.2,(0,5.2,.0,3.4,0,'arc'),CR)
        else:
            hole(m,f,-hw,0,0,4.2,(-1.8,1.7,1.3,2.3,0,'gl'),CR);hole(m,f,0,hw,0,4.2,(1.8,1.35,0,2.55,0,'sh'),CR)
        hole(m,f,-hw,0,4.2,ZT,(-1.85,2.3,5.3,6.8,0,'gl'),CR);hole(m,f,0,hw,4.2,ZT,(1.85,2.3,5.3,6.8,0,'gl'),CR)
        o=Pl(m,(xo,yc,0),(0,s_),(s_,0));i_=Pl(m,(xi,yc,0),(0,-s_),(-s_,0));k=5;c=L/k
        for j in range(k):
            a=-L/2+j*c;hole(m,o,a,a+c,0,4.2,(a+c/2,1.0,1.3,2.6,0,'sh'),CR);hole(m,o,a,a+c,4.2,ZT,(a+c/2,1.2,5.0,7.3,.5,'sh'),CR)
            hole(m,i_,a,a+c,0,4.2,(a+c/2,1.15,.05,2.9,.4,'sh') if j%2==0 else (a+c/2,1.1,1.1,2.9,.4,'sh'),CR);hole(m,i_,a,a+c,4.2,ZT,(a+c/2,1.2,4.6,7.3,.5,'sh'),CR)
        x0,x1=sorted((xo,xi))
        for a in((x0,x1,11.75,12),(x0,x0+.25,-5,12),(x1-.25,x1,-5,12)):m.box(*a,ZT,ZT+.75,'plas',CR)
        bb(m,(x0-.05,x1+.05,11.7,12.06,ZT+.72,ZT+.84),'plas','#f4ead4',.015);m.box(x0,x1,-5,12,ZT-.15,ZT,'conc','#cfc3ac')
        for x in(x0+.8,x1-.8):
            K=7;m.lathe(x,11.2,[(.62,ZT+.0),(.62,ZT+.85),(.70,ZT+.9),(.70,ZT+1.0)],14,'plas','#f4ead4')
            for a in range(K):m.lathe(x,11.2,[(.60*math.cos(a/K*1.5),ZT+1.0+.62*math.sin(a/K*1.5)),(.60*math.cos((a+1)/K*1.5),ZT+1.0+.62*math.sin((a+1)/K*1.5))],16,'metal','#3f7a74')
            m.lathe(x,11.2,[(.05,ZT+1.6),(.08,ZT+1.75),(.02,ZT+1.9),(0,ZT+2.4)],8,'metal','#3f6a64')
        for x in((x0+x1)/2+.2,):m.cyl(x,12.07,.1,ZT,.05,.05,8,'conc','#ddd0b4',False)
        # شرفة طابق الفناء على أعمدة
        bx0,bx1=sorted((xi,xi-s_*1.7));bb(m,(bx0,bx1,-1.0,12,4.0,4.2),'plas','#efe4cc',.01)
        for j in range(5):y=.2+j*2.9;bb(m,(xi-s_*1.65-.13,xi-s_*1.65+.13,y-.13,y+.13,0,4.0),'plas','#f2e8d2',.02);bb(m,(xi-s_*1.65-.10,xi-s_*1.65+.10,y-.10,y+.10,4.2,5.25),'plas','#f2e8d2',.02)
        rr=Pl(m,(xi-s_*1.65,5.5,0),(0,-s_),(-s_,0))
        for z in(4.32,5.12):rr.bar(-6.5,z,6.5,z,.07,.05,'metal','#3a3f3c')
        for j in range(72):x=-6.4+j*.18;rr.bar(x,4.35,x,5.1,.025,.03,'metal','#3a3f3c')
    # القلب: عقود الدورين ثم الدور الثالث تحت القبة
    f=Pl(m,(0,-1,0),(-1,0),(0,1));L=15.2;k=5;c=L/k
    for j in range(k):
        a=-L/2+j*c;u=a+c/2;hole(m,f,a,a+c,0,4.2,(u,2.0,0,3.3,.85,'arc'),CR);hole(m,f,a,a+c,4.2,ZT,(u,1.75,4.3 if j==2 else 4.75,7.35,.7,'arc' if j==2 else 'sh'),CR)
    m.poly([(7.6,-3.6,0),(-7.6,-3.6,0),(-7.6,-3.6,4.0),(7.6,-3.6,4.0)],'plas','#cdbd9f',(.35,.24,.12));m.box(-7.6,7.6,-3.6,-1.3,3.9,4.1,'plas','#d8caad');m.box(-1.3,1.3,-3.4,-3.3,4.3,7.3,'wood','#1d3a2c')
    for u in(-6,-3,0,3,6):p=Pl(m,(u,-3.58,0),(-1,0),(0,1));p.frame(-.55,.55,.05,2.5,.10,.05,'wood',G);p.lattice(-.45,.45,.15,2.4,G2,.3)
    bb(m,(-7.6,7.6,-1.0,.7,4.02,4.2),'plas','#efe4cc',.01);rr=Pl(m,(0,.65,0),(-1,0),(0,1))
    for z in(4.32,5.12):rr.bar(-5.9,z,5.9,z,.07,.05,'metal','#3a3f3c')
    for j in range(64):x=-5.8+j*.184;rr.bar(x,4.35,x,5.1,.025,.03,'metal','#3a3f3c')
    for x in(-5.8,-2.9,0,2.9,5.8):bb(m,(x-.14,x+.14,.45,.73,0,4.02),'plas','#f2e8d2',.02)
    bb(m,(-7.7,7.7,-1.3,-.94,ZT,ZT+.55),'plas',CR,.02);m.box(-7.6,7.6,-5.2,-1.2,ZT-.15,ZT+.05,'conc','#cfc3ac')
    T0,T1=ZT+.05,12.1
    for o,u,n,op in(((0,-1.25,0),(-1,0),(0,1),1),((0,-7.4,0),(1,0),(0,-1),1),((3.1,-4.32,0),(0,1),(1,0),0),((-3.1,-4.32,0),(0,-1),(-1,0),0)):
        p=Pl(m,o,u,n);h=3.1 if op else 3.075
        for a,b in((-h,0),(0,h)):hole(m,p,a,b,T0,T1,((a+b)/2,1.15,9.1,11.35,.5,'sh'),CR)
    bb(m,(-3.2,3.2,-7.5,-1.15,T1,T1+.30),'plas','#f4ead4',.03);domeG(m,0,-4.3,T1+1.25,3.0)
    # ===== السور والبوابة =====
    Yf=13.4
    for x in(-15,-11.4,-7.8,-4.2,-1.7,1.7,4.2,7.8,11.4,15):
        bb(m,(x-.19,x+.19,Yf-.19,Yf+.19,0,2.75),'plas','#efe4cc',.02);bb(m,(x-.25,x+.25,Yf-.25,Yf+.25,2.75,2.86),'plas','#f6ecd8',.01)
        m.lathe(x,Yf,[(.05,2.86),(.05,3.0),(.13,3.05),(.16,3.25),(.10,3.38),(0,3.46)],8,'emis','#fff0cf',g=(2.6,2.0,1.2))
    ff=Pl(m,(0,Yf,0),(-1,0),(0,1));XS=[-15,-11.4,-7.8,-4.2,-1.7,1.7,4.2,7.8,11.4,15]
    for a,b in zip(XS,XS[1:]):
        if a==-1.7:continue
        bb(m,(a+.19,b-.19,Yf-.13,Yf+.13,0,.55),'plas','#efe4cc',.02)
        for z in(.72,2.35):ff.bar(-b+.19,z,-a-.19,z,.05,.04,'metal','#2b302d')
        n=int((b-a-.4)/.15)
        for i in range(n):x=-(a+.22+(b-a-.44)*(i+.5)/n);ff.bar(x,.58,x,2.62,.024,.03,'metal','#2b302d');ff.star(x,2.68,.045,'#2b302d',.04,4)
    for s_ in(-1,1):   # درفتا البوابة مفتوحتان إلى الداخل
        g=Pl(m,(s_*1.5,Yf-.85,0),(0,-s_),(-s_,0));g.frame(-.8,.8,.12,2.5,.06,.05,'metal','#2b302d');[g.bar(-.7+i*.155,.12,-.7+i*.155,2.5,.024,.03,'metal','#2b302d') for i in range(10)];g.bar(-.8,1.2,.8,1.2,.06,.05,'metal','#2b302d')
    for s_ in(-1,1):m.box(*sorted((s_*15.12,s_*14.88)),12,Yf,0,2.6,'plas','#efe4cc')
    # الفناء: مقاعد خضراء وساري العلم
    m.cyl(4.2,4.5,0,11,.06,.035,10,'metal','#d8d8d4');m.cyl(4.2,4.5,0,.30,.45,.42,14,'stone','#b9ab90')
    N=8
    for i in range(N):
        a,b=i/N,(i+1)/N;w0,w1=.12*math.sin(a*6),.12*math.sin(b*6);P=[(4.2-2.3*a,4.5+w0,9.5-.12*a),(4.2-2.3*b,4.5+w1,9.5-.12*b),(4.2-2.3*b,4.5+w1,10.9-.10*b),(4.2-2.3*a,4.5+w0,10.9-.10*a)];m.poly(P,'fabric','#0f6b3c')
    for x in(-3.6,-1.4,1.0):
        for y in(2.6,7.6):bb(m,(x-.85,x+.85,y-.2,y+.2,.40,.47),'wood','#2f7a50');[m.box(x+k-.04,x+k+.04,y-.17,y+.17,0,.4,'metal','#2b302d') for k in(-.7,.7)]
    # ===== بوابة المدرسة نصف الدائرية =====
    gx0,gx1,gy=15,24.4,-10.6;gq=Pl(m,((gx0+gx1)/2,gy,0),(1,0),(0,-1));hw=(gx1-gx0)/2;H=5.0;R=3.75;MB='#e6e1d6'
    A=[(R*math.cos(math.pi*i/28),.05+R*.98*math.sin(math.pi*i/28)) for i in range(29)]
    for a,b in zip(A,A[1:]):m.poly([gq.P(*b),gq.P(*a),gq.P(a[0],H),gq.P(b[0],H)],'trav',MB);m.poly([gq.P(*a),gq.P(*b),gq.P(*b,-.5),gq.P(*a,-.5)],'conc','#cfc8b8');gq.bar(*a,*b,.16,.05,'conc','#f3efe6')
    for a,b in((-hw,-R),(R,hw)):m.poly([gq.P(a,0),gq.P(b,0),gq.P(b,H),gq.P(a,H)],'trav',MB)
    for z in(1.0,2.0,3.0,4.0):
        for s_ in(-1,1):x=s_*max(R+.05 if z<1 else math.sqrt(max(0,(R*R-(z)**2)))+.12,0);gq.bar(*(x,z,s_*hw,z) if s_>0 else (s_*hw,z,x,z),.012,.006,'conc','#b5ad9d')
    GG='#176b45';gd=Pl(m,((gx0+gx1)/2,gy+.42,0),(1,0),(0,-1));m.poly([gd.P(x,z) for x,z in A],'metal',GG);gd.bar(0,.05,0,R*.97,.05,.05,'metal','#0f4a30')
    for s_ in(-1,1):
        for t in(.16,.36,.60,.86,1.12,1.34):a=(s_*.35,.95);b=(s_*(R-.08)*math.cos(t),.05+(R-.08)*.98*math.sin(t));a2=(s_*.35,.95+.0);gd.bar(*a2,*b,.05,.05,'metal','#0f4a30');
        gd.bar(s_*.05,.55,s_*(R-.05),.55,.03,.03,'metal','#125a3a');gd.star(s_*.20,1.35,.07,'#c9c9c4',.08,10)
    bb(m,(gx0,gx1,gy-.10,gy+.55,H,H+.16),'trav','#f1ede3',.015);m.poly([(gx1,gy+.5,0),(gx0,gy+.5,0),(gx0,gy+.5,H),(gx1,gy+.5,H)],'plas',PL)
    m.box(gx0,gx1,gy-1.6,gy,0,.12,'trav','#d9d3c4');bb(m,(16.5,23.0,gy-.16,gy-.04,H+.22,H+1.78),'metal','#22564c',.01)
    m.cyl(15.7,gy+.9,0,12.5,.06,.04,10,'metal','#6a4a38')
    for i in range(N):
        a,b=i/N,(i+1)/N;w0,w1=.12*math.sin(a*6+1),.12*math.sin(b*6+1);m.poly([(15.7-2.1*a,gy+.9+w0,11.0),(15.7-2.1*b,gy+.9+w1,11.0),(15.7-2.1*b,gy+.9+w1,12.35),(15.7-2.1*a,gy+.9+w0,12.35)],'fabric','#0f6b3c')
    # مبنى الفصول شرق البوابة: أعمدة ضيقة وشبك جصي منجّم وجدار سطح مفرّغ
    ax0,ax1,ay0,ay1,AH=24.4,31.0,-12.4,11.5,9.6;aw=Pl(m,(ax0,(ay0+ay1)/2,0),(0,-1),(-1,0));al=ay1-ay0;s=Pl(m,((ax0+ax1)/2,ay0,0),(1,0),(0,-1));e2=Pl(m,(ax1,(ay0+ay1)/2,0),(0,1),(1,0));n2=Pl(m,((ax0+ax1)/2,ay1,0),(-1,0),(0,1))
    for p,L in((aw,al),(s,ax1-ax0),(e2,al),(n2,ax1-ax0)):
        m.poly([p.P(-L/2,0),p.P(L/2,0),p.P(L/2,AH),p.P(-L/2,AH)],'plas','#eadfc8');k=max(2,round(L/2.7));c=L/k
        for j in range(k):
            u=-L/2+(j+.5)*c;p.frame(u-.62,u+.62,3.3,8.6,.14,.13,'conc','#e2d3b2');p.bar(u,3.4,u,8.5,1.1,.03,'conc','#dccba6');p in(aw,s) and (lattice_star(m,p,u-.5,u+.5,7.0,8.45),lattice_star(m,p,u-.5,u+.5,3.45,4.6))
        q_=Pl(m,p.P(0,0),p.u,p.n);k=max(3,round(L/1.9));c=L/k
        for j in range(k):lattice_star(m,p,-L/2+j*c+.06,-L/2+(j+1)*c-.06,AH+.08,AH+1.0,'#cdbf9c',.46 if p in(aw,s) else .95)
        p.bar(-L/2,AH+.04,L/2,AH+.04,.16,.12,'conc','#f0e6d0');p.bar(-L/2,AH+1.08,L/2,AH+1.08,.14,.12,'conc','#f0e6d0')
    m.box(ax0,ax1,ay0,ay1,AH-.1,AH,'conc','#cfc3ac')
    # لوحة كبيرة على الجدار بجوار البوابة
    return m
def baik():
    """واجهة مطعم البيك بعرض 15 وبروز 2.6، وعمود لوحة مرتفع"""
    m=M();r=random.Random(2);W=7.5;D=2.6;H=4.5;RD='#b5121f';YL='#f0b323';WH='#f4f2ec'
    q=Pl(m,(0,-D,0),(1,0),(0,-1));g=(1.0,.82,.55)
    m.box(-W,W,-D,0,H-.12,H,'conc','#d8d4ca');m.poly([(-W,-.05,0),(W,-.05,0),(W,-.05,H),(-W,-.05,H)],'plas','#f2ead8',g);m.poly([(-W,-D,.10),(W,-D,.10),(W,0,.10),(-W,0,.10)],'trav','#d9d2c2',(.25,.2,.13));m.poly([(-W,-D,H-.13),(W,-D,H-.13),(W,0,H-.13),(-W,0,H-.13)][::-1],'plas','#f6f3ea',(1.1,.95,.7));m.box(-W-.1,W+.1,-D-.5,0,0,.10,'trav','#cfc8b8',skip='b')
    for s_ in(-1,1):bb(m,(*sorted((s_*W,s_*(W-.35))),-D,0,0,H),'conc',RD,.02)
    # جبهة حمراء بشريط أصفر، تلتف على الجانبين
    bb(m,(-W-.25,W+.25,-D-.30,.0,3.15,5.35),'conc',RD,.03);bb(m,(-W-.28,W+.28,-D-.33,.0,3.02,3.18),'conc',YL,.02);bb(m,(-W-.28,W+.28,-D-.33,.0,5.32,5.44),'conc',WH,.02)
    for i in range(12):x=-6.6+i*1.2;m.poly([(x-.09,-D-.12,3.015),(x+.09,-D-.12,3.015),(x+.09,-D-.02,3.015),(x-.09,-D-.02,3.015)][::-1],'emis','#fff3d6',g=(4,3.4,2.3))
    # زجاج وأبواب
    for x in(-7.15,-4.8,-2.4,-1.2,1.2,2.4,4.8,7.15):bb(m,(x-.05,x+.05,-D,-D+.09,.1,3.05),'metal','#d9dbdc',.008)
    for z in(.12,2.45,2.98):m.box(-7.15,7.15,-D+.01,-D+.08,z,z+.06,'metal','#d9dbdc')
    for a,b in((-7.1,-4.85),(4.85,7.1)):m.box(a,b,-D+.03,-D+.05,.18,.95,'conc',RD);m.box(a,b,-D+.02,-D+.03,.60,.72,'conc',YL)
    for s_ in(-1,1):   # درفتان مفتوحتان
        m.box(*sorted((s_*1.15,s_*1.10)),-D-.95,-D,.12,2.45,'metal','#d9dbdc');m.box(*sorted((s_*1.14,s_*1.11)),-D-.88,-D-.06,.2,2.38,'glass','#9fb4ba');m.box(*sorted((s_*1.05,s_*1.09)),-D-.8,-D-.74,.9,1.5,'metal','#8d9194')
    # منضدة الطلب ولوحات قائمة مضيئة ومقالي
    bb(m,(-4.6,4.6,-1.05,-.45,.1,1.12),'conc',RD,.02);bb(m,(-4.7,4.7,-1.12,-.40,1.12,1.18),'trav',WH,.01);m.box(-4.6,4.6,-1.06,-1.05,.72,.86,'conc',YL)
    for i in range(5):
        x=-3.6+i*1.8;bb(m,(x-.82,x+.82,-.16,-.06,2.05,2.95),'metal','#2a1a14',.01);m.poly([(x-.76,-.165,2.10),(x+.76,-.165,2.10),(x+.76,-.165,2.90),(x-.76,-.165,2.90)],'emis','#f7e6bf',g=(1.9,1.45,.8))
        for k in range(4):m.box(x-.66,x+.05+.12*(k%2),-.172,-.166,2.72-k*.15,2.78-k*.15,'conc','#8a2a1c',skip='n');m.box(x+.46,x+.64,-.172,-.166,2.72-k*.15,2.78-k*.15,'conc','#b5121f',skip='n')
        m.lathe(x+.22,-.18,[(.13,2.22),(.15,2.28),(.10,2.40),(0,2.42)],10,'conc','#c98a3a')
    for i in range(3):   # صواني: قطع دجاج مقرمش وبطاطس وخبز
        x=-3.0+i*3.0;m.obj(bevbox(x-.42,x+.42,-1.02,-.55,1.18,1.21,b=.006),'metal','#c4c8ca')
        for k in range(16):a,b=x+r.uniform(-.34,.34),-.79+r.uniform(-.17,.17);s=r.uniform(.05,.075);m.lathe(a,b,[(s*.8,1.21),(s,1.25),(s*.7,1.30),(0,1.32)],7,'conc',r.choice(['#c07a2c','#d08c3a','#a9651f']),ph=r.random())
    for x in(-1.5,1.5):bb(m,(x-.2,x+.2,-.95,-.65,1.18,1.45),'metal','#24282b',.01);m.poly([(x-.17,-.955,1.22),(x+.17,-.955,1.22),(x+.17,-.955,1.42),(x-.17,-.955,1.42)],'emis','#9fd0e8',g=(.6,1.0,1.3))
    for s_ in(-1,1):   # طاولتان داخل الزجاج
        x=s_*5.95;m.lathe(x,-1.6,[(.24,.1),(.05,.16),(.05,.80),(.42,.82),(.42,.86),(0,.865)],18,'conc',WH)
        for k in(-1,1):bb(m,(x+k*.72-.22,x+k*.72+.22,-1.82,-1.38,.50,.56),'conc',RD,.02);m.cyl(x+k*.72,-1.6,.1,.5,.035,.035,6,'metal','#9aa0a3');bb(m,(x+k*.92-.03,x+k*.92+.03,-1.82,-1.38,.56,1.02),'conc',RD,.02)
    # حواجز الطابور وأصص
    for x in(-2.2,2.2):
        for y in(-3.5,-4.7):m.lathe(x,y,[(.17,0),(.17,.03),(.03,.05),(.03,.95),(.05,.98),(0,1.02)],12,'metal','#c9ccce')
        m.obj(curve([(x,-3.5,.92),(x,-4.1,.72),(x,-4.7,.92)],.02,5,bres=1),'fabric',RD)
    for x in(-6.9,6.9):
        m.lathe(x,-3.4,[(.24,0),(.32,.55),(.34,.62),(.28,.62),(0,.58)],14,'conc',WH)
        for i in range(22):a=i*2.4;l=.18+.10*(i%3);h=.45+.12*(i%4);p0=Vector((x,-3.4,.6));p2=p0+Vector((l*1.5*math.cos(a),l*1.5*math.sin(a),h));s=Vector((-math.sin(a),math.cos(a),0))*.035;m.poly([p0+s*.4,p0-s*.4,(p0+p2)/2-s+Vector((0,0,.08)),p2,(p0+p2)/2+s+Vector((0,0,.08))],'fabric','#3d6b35')
    # عمود اللوحة المرتفع
    X,Y=-9.6,-4.2;bb(m,(X-.32,X+.32,Y-1.0,Y+1.0,0,.35),'conc','#8f8b82',.03)
    for dx in(-.7,.7):m.cyl(X,Y+dx,.3,7.4,.09,.09,12,'metal','#b9bdc0')
    bb(m,(X-.22,X+.22,Y-1.9,Y+1.9,7.2,10.0),'conc',RD,.05);bb(m,(X-.26,X+.26,Y-1.95,Y+1.95,6.95,7.2),'conc',YL,.03);bb(m,(X-.26,X+.26,Y-1.95,Y+1.95,10.0,10.12),'conc',WH,.02)
    return m
if __name__=='__main__':
    p='/home/claude/work/b6/t/lm_falah.json';P=json.load(open(p))
    for n,f,d,mx in(('falah',falah,1.6,3.5),('baik',baik,1.0,2.5)):x=smooth(bake(f(),d,20,mx),42);P[n]=pack(x,0,(0,0),.38);print(n,len(x['co'])//3,P[n]['lo'],P[n]['hi'])
    json.dump(P,open(p,'w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
