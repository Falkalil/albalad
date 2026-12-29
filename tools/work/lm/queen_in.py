"""عمارة الملكة من الداخل على صور فهد: ممر جرانيت بمثلثات حمراء، ومواسير الحريق الحمراء، ومقهى دارة القهوة، ومخرجان.
  python3 tools/work/lm/queen_in.py && python3 tools/pack.py lm_qin
المحلي: الباب الدوّار جنوبًا (y=-12)، والبوابة الجانبية شرقًا (x=9). الأبواب ROOMS.queen.es في buildings/queen-building.js"""
import corn_in as C
from corn_in import *
from balad import word
N.BASE[:]=['gran'];LZ='/tmp/f/lz/package/files/lalezar-%s-400-normal.woff2'
W,D,H=9.0,12.0,3.9;X0,Y0,Y1=-3.6,-3.4,1.6;YB=10.0;RD='#c01f2a';BK='#17181a';CR='#efe9dd';AL='#c9ccce'
def P_(m,o,u):return Pl(m,(*o,0),u,(u[1],-u[0]))
def cyl(m,x,y,z0,z1,r,mt,c,n=12,g=(0,0,0)):m.lathe(x,y,[(r,z0),(r,z1),(0,z1)],n,mt,c,g=g)
def down(r,x,y,z=H,I=70):
    r.m.lathe(x,y,[(0,z-.012),(.10,z-.014)],12,'emis','#ffffff',g=(3.6,3.4,2.9));r.m.lathe(x,y,[(.10,z-.02),(.14,z-.02),(.15,z-.002)],12,'conc','#dcdcd8');r.L.append((x,y,z-.35,I,.3)) if I else 0
def chair(m,x,y,a,rest='#b98a4a'):
    """كرسي ألمنيوم بمقعد وظهر مجدول ومساند خشب. a اتجاه الجالس: (sin a, -cos a)"""
    f=(math.sin(a),-math.cos(a));s=(f[1],-f[0]);T=lambda u,v,z:(x+s[0]*u+f[0]*v,y+s[1]*u+f[1]*v,z);tb=lambda p,R=.013,bz=True:m.obj(curve([T(*q) for q in p],R,3,bz,0),'metal',AL)
    for k in(-1,1):tb([(k*.25,.24,0),(k*.27,.22,.42),(k*.28,.16,.64),(k*.28,-.12,.67),(k*.25,-.24,.62)]);tb([(k*.24,-.30,0),(k*.23,-.22,.44),(k*.21,-.27,.84)],.013,False);m.obj(curve([T(k*.285,.14,.665),T(k*.285,-.08,.69)],.020,1,False,1),'wood',rest)
    tb([(-.21,-.27,.84),(-.12,-.30,.90),(.12,-.30,.90),(.21,-.27,.84)]);W_='#2b2723'
    q=[T(-.22,.20,.445),T(.22,.20,.445),T(.21,-.20,.435),T(-.21,-.20,.435)];quad(m,q,(0,0,1),'fabric',W_);b=[T(-.19,-.215,.50),T(.19,-.215,.50),T(.19,-.275,.85),T(-.19,-.275,.85)];quad(m,b,(*f,0),'fabric',W_)
    for i in range(6):t=-.18+i*.072;quad(m,[T(t,.19,.448),T(t+.018,.19,.448),T(t+.018,-.19,.439),T(t,-.19,.439)],(0,0,1),'fabric','#4a443c')
    for i in range(5):z=.53+i*.065;o=-.212-(z-.5)*.17;quad(m,[T(-.18,o,z),T(.18,o,z),T(.18,o-.003,z+.018),T(-.18,o-.003,z+.018)],(*f,0),'fabric','#4a443c')
def tab(r,x,y,sq=True,rn=None,w=.62):
    m=r.m
    if sq:
        m.box(x-w,x+w,y-.36,y+.36,.71,.75,'wood','#2c1c17')
        for s in(-1,1):m.box(x+s*w*.45-.035,x+s*w*.45+.035,y-.035,y+.035,.04,.71,'metal',BK);m.box(x+s*w*.45-.12,x+s*w*.45+.12,y-.30,y+.30,.0,.035,'metal',BK)
        r.S.append([round(x,2),round(y,2),2*w,.72,0,1])
    else:m.lathe(x,y,[(0,.71),(.40,.71),(.41,.73),(.40,.75),(0,.75)],24,'wood','#5a2e20');cyl(m,x,y,.03,.71,.035,'metal',BK);m.lathe(x,y,[(.26,0),(.25,.03),(.04,.06)],16,'metal',BK);r.S.append([round(x,2),round(y,2),.75,.75,0,1])
    m.box(x-.13,x+.02,y-.06,y+.06,.75,.83,'conc','#1f1412');quad(m,[(x-.10,y,.83),(x-.02,y,.83),(x-.01,y+.02,.92),(x-.09,y-.02,.91)],(0,-1,0),'fabric','#f6f4f0');quad(m,[(x-.10,y,.83),(x-.02,y,.83),(x-.01,y+.02,.92),(x-.09,y-.02,.91)],(0,1,0),'fabric','#f6f4f0')
    for dx,dy in((.18,-.17),(.22,.18)):cupp(m,x+dx,y+dy,.75)
def cupp(m,x,y,z,lid=False):m.lathe(x,y,[(.026,z),(.037,z+.10),(.039,z+.103),(.034,z+.095),(0,z+.092)],10,'conc','#f4f1ea');m.lathe(x,y,[(.0325,z+.035),(.0355,z+.07)],10,'conc',RD);m.lathe(x,y,[(0,z+.094),(.033,z+.0945)],10,'conc','#5a331c') if not lid else m.lathe(x,y,[(.040,z+.10),(.038,z+.115),(0,z+.117)],10,'conc',BK)
def stack(m,x,y,z,n,c='#f2efe8',R=.04):[m.lathe(x,y,[(R-.004,z+i*.016),(R,z+i*.016+.013),(R-.004,z+i*.016+.016)],10,'conc',c) for i in range(n)];m.lathe(x,y,[(R-.004,z+n*.016),(R-.012,z+n*.016+.09),(0,z+n*.016+.09)],10,'conc',c)
def signband(q,u0,u1,two=True):
    """لوحة سوداء بإطار عاجي وحروف حمراء بارزة، وبينها عقد صغير بفنجان"""
    qb(q,u0,u1,2.82,3.52,-.02,.10,'conc','#121214');f=off(q,.10);f.frame(u0+.02,u1-.02,2.84,3.50,.07,.04,'conc','#e8dfc4');c=(u0+u1)/2;w=u1-u0
    word(q.m,off(q,.10),'دارة القهوة',c+(w*.17),3.17,w*.46,.40,.035,'#e0232e',LZ%'arabic','emis',(.95,.03,.05))
    x=c-w*.27;g=off(q,.105);A=[(x-.17,2.93),(x+.17,2.93),(x+.17,3.24)]+[(x+.17*math.cos(math.pi*i/8),3.24+.17*math.sin(math.pi*i/8)) for i in range(1,8)]+[(x-.17,3.24)]
    for a,b in zip(A,A[1:]+A[:1]):g.bar(*a,*b,.03,.02,'emis','#e8b23a')
    q.m.poly([g.P(x+a,b,.012) for a,b in((-.055,3.02),(.055,3.02),(.085,3.16),(-.085,3.16))],'emis','#f0c040',(1.1,.8,.2));g.bar(x-.10,3.00,x+.10,3.00,.02,.015,'emis','#f0c040')
    for k in(-1,0,1):g.bar(x+k*.04,3.20,x+k*.04+.012,3.29,.014,.012,'emis','#f0c040')
def glassbay(r,q,u0,u1,door=None):
    m=r.m;bays=[(u0,u1)] if not door else [(u0,door[0]),(door[1],u1)]
    for a,b in bays:
        if b-a<.1:continue
        rect(q,a,b,.08,2.78,0,'clear','#d4e4e6');b2=Pl(m,q.P(0,0,-.012),(-q.u[0],-q.u[1]),(-q.n[0],-q.n[1]));qb(q,a,b,0,.08,-.03,.03,'metal','#b9b6c0');k=max(1,round((b-a)/1.6));[qb(q,a+(b-a)*i/k-.008,a+(b-a)*i/k+.008,.08,2.78,-.01,.01,'metal','#9fb4b4') for i in range(1,k)];p,s=q.P(a,0),q.P(b,0);r.S.append([round((p[0]+s[0])/2,2),round((p[1]+s[1])/2,2),round(max(.12,abs(s[0]-p[0])),2),round(max(.12,abs(s[1]-p[1])),2),0,0])
    for u in(u0,u1):qb(q,u-.05,u+.05,0,2.82,-.05,.05,'conc',BK)
    qb(q,u0,u1,2.76,2.84,-.05,.05,'metal','#8d9296')
def queen_in():
    r=Room();m=r.m;rn=random.Random(5)
    # الأرضية: جرانيت مرقط بمثلثات وشرائط
    def gran(x0,x1,y0,y1,s=.9):
        n,k=max(1,round((x1-x0)/s)),max(1,round((y1-y0)/s))
        for i in range(n):
            for j in range(k):plan(m,x0+(x1-x0)*i/n+.002,x0+(x1-x0)*(i+1)/n-.002,y0+(y1-y0)*j/k+.002,y0+(y1-y0)*(j+1)/k-.002,0,'gran',TN(rn.uniform(.88,1.06),'#8f918d'))
        plan(m,x0,x1,y0,y1,-.01,'gran','#3a3b3a')
    gran(-W,X0,-D,D);gran(X0,W,Y0,Y1)
    def tri(x,y,s,a,c):quad(m,[(x+s*math.cos(a+k*2.094),y+s*math.sin(a+k*2.094),.004) for k in range(3)]+[(x+s*math.cos(a),y+s*math.sin(a),.004)],(0,0,1),'gran',c) if 0 else m.poly([(x+s*math.cos(a+k*2.094),y+s*math.sin(a+k*2.094),.004) for k in range(3)],'gran',c)
    for i,y in enumerate(np.arange(-10.2,11.6,1.75)):tri(-6.3+(.9 if i%2 else -.9),y,.27,rn.uniform(0,6),['#a04a34','#3a3c3e'][i%2])
    for i,x in enumerate(np.arange(-2.6,8.4,1.55)):tri(x,-.9+(.75 if i%2 else -.75),.27,rn.uniform(0,6),['#a04a34','#3a3c3e'][i%2])
    for i in range(6):plan(m,-8.4+i*.82,-8.05+i*.82,-1.35,-.45,.004,'gran','#8a4632' if i%2 else '#dcdad4')
    # السقف ومواسير الحريق
    def ceil(x0,x1,y0,y1,z=H,c='#f1eee7'):plan(m,x0,x1,y0,y1,z,'conc',c,up=-1)
    ceil(-W,X0,-D,D);ceil(X0,W,Y0,Y1)
    for y in np.arange(-10.5,12,3.0):
        for x in(-7.6,-5.0):down(r,x,y,H,70)
    for x in np.arange(-1.8,9,2.9):down(r,x,-2.3,H,70);down(r,x,.5,H,70)
    def pipe(P,R,c='#a81a22'):m.obj(curve(P,R,1,False,3),'metal',c)
    pipe([(-6.3,-11.6,3.66),(-6.3,11.7,3.66)],.075);pipe([(-6.3,-.9,3.66),(8.6,-.9,3.66)],.06);pipe([(-6.3,5.2,3.64),(-3.8,5.2,3.64)],.035)
    for x,y,s in((-6.3,-.9,.12),(-6.3,5.2,.11),(1.5,-.9,.09)):m.lathe(x,y,[(0,3.66-s),(s*.8,3.66-s*.6),(s,3.66),(s*.8,3.66+s*.6),(0,3.66+s)],12,'metal','#8f1720')
    m.obj(curve([(-6.3+.16*math.cos(t),-1.35,3.40+.16*math.sin(t)) for t in np.linspace(0,6.28,15)],.016,1,False,1),'metal','#d01822');pipe([(-6.3,-1.35,3.40),(-6.3,-1.0,3.62)],.022,'#8a7a4a')
    for y in np.arange(-10,11.5,2.5):m.box(-6.33,-6.27,y-.02,y+.02,3.7,H,'metal','#a9acae');m.lathe(-6.3,y+.9,[(.012,3.50),(.03,3.53),(.014,3.60)],8,'metal','#b8a060')
    # محلات الممر الرئيس غربًا، وواجهات الجنوب
    qw=Pl(m,(-W,0,0),(0,1),(1,0));n=5;w=2*D/n
    for i in range(n):a=-D+i*w;shop(r,qw,a+.22,a+w-.22,0,[9,2,7,3,5][i],rn,[1,0,7,9,8][i]);[marble(qw,u0,u1,0,H,.02,.3,1.0) for u0,u1 in((a,a+.22),(a+w-.22,a+w))]
    rect(qw,-D,D,3.77,H,.0,'conc','#f1eee7')
    qe=Pl(m,(X0,0,0),(0,-1),(-1,0))   # يواجه الغرب
    for a,b,k,s in((5.4,8.5,6,2),(8.7,11.8,1,12)):shop(r,qe,a+.05,b-.05,0,k,rn,s)
    for a,b in((5.25,5.45),(8.45,8.75),(11.75,12.0)):marble(qe,a,b,0,H,.02,.3,1.0)
    rect(qe,3.4,D,3.77,H,0,'conc','#f1eee7')
    # تجليد خشب بشرائح رأسية على الركن، ولوحة مضيئة بلا أسماء
    def slat(q,u0,u1,z0=0,z1=H,o=.0):
        rect(q,u0,u1,z0,z1,o,'wood','#5a4020');k=int((u1-u0)/.055)
        for i in range(k):u=u0+(i+.5)*(u1-u0)/k;qb(q,u-.016,u+.016,z0,z1,o,o+.03,'wood',TN(rn.uniform(.85,1.08),'#a57c44'))
    slat(qe,3.4,5.25);qn=Pl(m,(0,Y0,0),(-1,0),(0,1));slat(qn,1.0,3.6)
    def poster(q,uc,z,w,h,k):
        qb(q,uc-w/2-.04,uc+w/2+.04,z-.04,z+h+.04,.03,.09,'metal','#c4c6c8');f=off(q,.095);C_=[('#5a48d0','#e8e0ff'),('#c8307a','#ffd8ea'),('#b5651d','#ffe6c0')][k%3];N_=6
        for i in range(N_):t=i/(N_-1);c=tuple(a*(1-t)+b*t for a,b in zip(lin(C_[1]),lin(C_[0])));rect(f,uc-w/2,uc+w/2,z+h*i/N_,z+h*(i+1)/N_,0,'emis',c,tuple(v*1.3 for v in c))
        for i in range(7):t=i*.9;R=w*.27;x,y=uc+R*math.cos(t),z+h*.42+R*math.sin(t);m.poly([f.P(x+.055*math.cos(a),y+.055*math.sin(a),.004) for a in np.linspace(0,6.28,11)[:-1]],'emis',['#f2b03a','#e8556a','#7ac06a'][i%3],(.9,.6,.4))
    poster(qn,2.7,.95,.85,1.45,0);poster(qe,4.35,.95,.95,1.55,1);r.L.append((-2.4,-2.9,1.8,25,.3))
    for a,b,k,s in((-.9,-4.7,3,6),(-4.9,-8.7,5,13)):u0,u1=sorted((a,b));shop(r,qn,u0+.12,u1-.1,0,k,rn,s)
    for a,b in((-9.0,-8.75),(-4.95,-4.65),(-.95,1.0)):marble(qn,a,b,0,H,.02,.35,1.0)
    rect(qn,-W,3.6,3.77,H,0,'conc','#f1eee7')
    # نهاية الممر: مصعدان
    q=Pl(m,(0,D,0),(1,0),(0,-1));marble(q,-W,X0,0,H,0,.9,.9)
    for u in(-7.6,-5.0):
        qb(q,u-.62,u+.62,0,2.35,0,.06,'metal','#8d9296');[qb(q,u+s*.27-.25,u+s*.27+.25,.02,2.22,.05,.075,'metal','#c8cbcd') for s in(-1,1)];qb(q,u-.2,u+.2,2.42,2.56,0,.04,'emis','#ff8a5a');qb(q,u+.75,u+.85,1.05,1.3,0,.03,'metal',GD)
    # المدخل الرئيس: الباب الدوّار في إطار ستيل وذهبي
    q=Pl(m,(0,-D,0),(-1,0),(0,1))
    for a,b in((3.6,4.75),(7.85,9.0)):rect(q,a,b,.1,H,-.03,'emis','#dfeaf6',(1.15,1.3,1.5));[q.bar(u,0,u,H,.07,.06,'metal',ST) for u in(a,b)];q.bar(a,2.5,b,2.5,.07,.06,'metal',ST)
    rect(q,4.75,7.85,2.9,H,.0,'metal','#6f655a');rect(q,4.75,7.85,0,2.9,-.4,'emis','#dfeaf6',(1.0,1.12,1.3));cx,cy,R=-6.3,-D+.12,1.25
    for s in(-1,1):
        for i in range(8):
            t0,t1=[math.pi/2+s*(.72+(math.pi/2-.72+.2)*j/8) for j in(i,i+1)];A,B=[(cx+R*math.cos(t),cy+R*math.sin(t)) for t in(t0,t1)];quad(m,[(*A,.05),(*B,.05),(*B,2.4),(*A,2.4)],(math.cos(t0),math.sin(t0),0),'clear','#c4dcd8')
        t=math.pi/2+s*.72;cyl(m,cx+R*math.cos(t),cy+R*math.sin(t),0,2.4,.045,'metal',GD)
    m.lathe(cx,cy,[(R+.05,2.38),(R+.07,2.42),(R+.07,2.9),(0,2.92)],36,'metal','#d9dcde');m.lathe(cx,cy,[(R+.09,2.40),(R+.09,2.46)],36,'metal',GD);m.poly([(cx+R*math.cos(-a),cy+R*math.sin(-a),2.375) for a in np.linspace(0,6.28,30)[:-1]],'emis','#fff4dc',(1.7,1.5,1.1));m.lathe(cx,cy,[(R+.04,0),(R+.04,.06),(R-.03,.07)],36,'metal','#8d9296')
    for x in(-8.0,-4.6):column_(m,x,-D+.45);r.S.append([x,-D+.45,.6,.6,0,0])
    r.S.append([-7.55,-D+.5,.35,1.4,0,0]);r.S.append([-5.05,-D+.5,.35,1.4,0,0]);r.A.append(((-6.3,-D+.3,1.6),(0,1,0),5,2.6,190,(.85,.93,1)))
    # البوابة الجانبية
    q=Pl(m,(W,0,0),(0,-1),(-1,0));marble(q,-1.6,-.75,0,H,0,.45,.9);marble(q,2.55,3.4,0,H,0,.45,.9);rect(q,-.75,2.55,2.75,H,0,'metal','#6f655a');rect(q,-.75,2.55,.02,2.75,-.05,'emis','#e2ecf6',(1.35,1.5,1.7))
    for u in(-.72,.1,.9,1.7,2.52):q.bar(u,0,u,2.75,.08,.08,'metal',ST)
    q.bar(-.75,2.72,2.55,2.72,.1,.09,'metal',ST);[q.bar(.9+s*.14,.8,.9+s*.14,1.6,.045,.12,'metal',GD) for s in(-1,1)];r.A.append(((W-.25,(Y0+Y1)/2,1.5),(-1,0,0),3.2,2.5,150,(.85,.93,1)))
    for y in(Y0+.35,Y1-.35):column_(m,W-.4,y,.2);r.S.append([W-.4,y,.45,.45,0,0])
    # ===== دارة القهوة =====
    q=Pl(m,(0,Y1,0),(1,0),(0,-1));CB='#cbb592'
    def pier(q,a,b):qb(q,a,b,0,H,-.12,.10,'metal','#8c9094');qb(q,a+.24,b-.24,.18,2.8,.10,.13,'marb',CB) if b-a>.7 else 0;p,s=q.P(a,0),q.P(b,0);r.S.append([round((p[0]+s[0])/2,2),round((p[1]+s[1])/2,2),round(max(.3,abs(s[0]-p[0])),2),round(max(.3,abs(s[1]-p[1])),2),0,0])
    pier(q,X0,X0+.35);pier(q,1.35,2.35);pier(q,6.75,7.75);glassbay(r,q,X0+.35,1.35);glassbay(r,q,2.35,6.75,(3.7,5.0));signband(q,X0+.35,1.35);signband(q,2.35,6.75);rect(q,X0,W,3.52,H,0,'conc','#f1eee7');rect(q,7.75,W,0,H,0,'marb',CB)
    # درفة الباب مفتوحة للداخل
    d=Pl(m,(3.72,Y1,0),(.17,.985),(.985,-.17));rect(d,0,1.2,.05,2.7,0,'clear','#d4e4e6');m.obj(curve([d.P(1.08,.75,.05),d.P(1.08,1.45,.05)],.018,1,False,1),'metal',ST);r.S.append([3.8,Y1+.6,.12,1.2,0,0]);qb(q,3.66,3.74,0,2.78,-.04,.04,'metal',ST);qb(q,4.96,5.04,0,2.78,-.04,.04,'metal',ST)
    sw=Pl(m,(X0,0,0),(0,-1),(-1,0));glassbay(r,sw,-5.6,-Y1);pier(sw,-6.0,-5.6);signband(sw,-5.6,-Y1);rect(sw,-5.6,-Y1,3.52,H,0,'conc','#f1eee7');marble(sw,-D,-6.0,0,H,0,.9,.95);poster(sw,-7.6,.95,1.0,1.6,2);poster(sw,-10.0,.95,1.0,1.6,0)
    # أرضية خشب داكن وجدران كريمية وسقف بإنارة
    n=int((W-X0)/.22)
    for i in range(n):
        x=X0+i*(W-X0)/n;y=Y1-rn.random()
        while y<YB:a,b=max(y,Y1),min(y+1.3,YB);plan(m,x+.002,x+(W-X0)/n-.002,a+.002,b-.002,.002,'wood',TN(rn.uniform(.8,1.12),'#4a372e')) if b>a else 0;y+=1.3
    plan(m,X0,W,Y1,YB,-.006,'wood','#2a1e18');Hc=3.45;ceil(X0,W,Y1,YB,Hc,'#f4f1ea');qnn=Pl(m,(0,YB,0),(1,0),(0,-1));qee=Pl(m,(W,0,0),(0,-1),(-1,0));qww=Pl(m,(X0,0,0),(0,1),(1,0));qss=Pl(m,(0,Y1,0),(-1,0),(0,1))
    rect(qnn,X0,W,0,Hc,0,'conc',CR);rect(qee,-YB,-Y1,0,Hc,0,'conc',CR);rect(qww,5.6,YB,0,Hc,0,'conc',CR);rect(qss,-W,-6.75,0,Hc,0,'conc',CR);[rect(qss,-b,-a,2.8,Hc,0,'conc',CR) for a,b in((X0,6.75),)];rect(qww,Y1,5.6,2.8,Hc,0,'conc',CR);[rect(qss,-b,-a,0,2.8,0,'conc','#a9a49a') for a,b in((X0,X0+.35),(1.35,2.35))]
    for x in(-2.4,.4,3.2,6.0,8.0):
        for y in(3.1,5.4,8.4):down(r,x,y,Hc,58)
    pipe([(X0,4.2,3.30),(W,4.2,3.30)],.035)
    # منضدة حمراء بقاعدة سوداء على شكل L
    def cnt(x0,x1,y0,y1,h=1.05):m.box(x0+.06,x1-.06,y0+.06,y1-.06,.06,h-.13,'conc','#1c1c1f');m.box(x0+.12,x1-.12,y0+.12,y1-.12,0,.06,'conc',BK);m.obj(bevbox(x0,x1,y0,y1,h-.14,h,b=.02),'conc',RD);r.S.append([round((x0+x1)/2,2),round((y0+y1)/2,2),round(x1-x0,2),round(y1-y0,2),0,0])
    cnt(-1.6,3.1,6.5,7.2);cnt(4.35,6.9,6.5,7.2);cnt(6.9,7.6,6.5,YB-.02);cnt(-1.6,6.9,YB-.68,YB-.02,.95);r.S.append([-1.65,8.4,.12,3.2,0,1]);T_=1.05
    # ثلاجة عرض الحلى بزجاج منحنٍ
    x0,x1,y0,y1=3.12,4.33,6.42,7.2;m.box(x0,x1,y0+.02,y1,0,.55,'wood','#5a2018');m.box(x0-.01,x1+.01,y0,y1,.55,.62,'metal',ST);pr=[(y0+.03,.62),(y0+.03,.95),(y0+.10,1.18),(y0+.25,1.33),(y1-.12,1.38)]
    for (a,b),(c,d_) in zip(pr,pr[1:]):quad(m,[(x0,a,b),(x1,a,b),(x1,c,d_),(x0,c,d_)],(0,-1,.4),'clear','#d4e8ea')
    for x in(x0,x1):m.poly([(x,a,b) for a,b in pr]+[(x,y1-.02,1.38),(x,y1-.02,.62)],'clear','#d4e8ea');m.obj(curve([(x,a,b) for a,b in pr],.012,1,False,0),'metal',ST)
    m.box(x0,x1,y1-.14,y1,1.36,1.40,'metal',ST);m.box(x0+.02,x1-.02,y1-.03,y1-.01,.62,1.36,'conc','#dfe4e6')
    for z,y in((.66,y0+.12),(.90,y0+.16),(1.13,y0+.26)):
        m.box(x0+.02,x1-.02,y,y1-.05,z-.012,z,'glass','#cfe0e0');k=0
        while x0+.12+k*.16<x1-.1:
            x=x0+.12+k*.16;c=rn.choice(['#5a2c18','#e8c89a','#c86a3a','#f2e6d0','#7a1f2a','#b8783a'])
            for yy in(y+.12,y+.30):
                if yy<y1-.12:m.box(x-.05,x+.05,yy-.05,yy+.05,z,z+.05,'fabric',c);m.box(x-.05,x+.05,yy-.05,yy+.05,z+.05,z+.075,'fabric',rn.choice(['#f4ead8','#3a1a10','#d8a050']))
            k+=1
    r.S.append([3.73,6.8,1.25,.8,0,0]);r.L.append((3.7,6.75,1.3,8,.1))
    # الكاشير: شاشة وبسكويت ومعمول
    def pos(x,y,z):m.box(x-.12,x+.12,y-.10,y+.10,z,z+.05,'conc',BK);m.box(x-.03,x+.03,y-.03,y+.03,z+.05,z+.22,'conc',BK);quad(m,[(x-.21,y-.02,z+.16),(x+.21,y-.02,z+.16),(x+.21,y+.10,z+.46),(x-.21,y+.10,z+.46)],(0,-1,.2),'conc','#1f2022');quad(m,[(x-.19,y+.0,z+.185),(x+.19,y+.0,z+.185),(x+.19,y+.115,z+.44),(x-.19,y+.115,z+.44)],(0,1,-.2),'emis','#bcd8f0',None,(.6,.8,1.0));m.box(x-.06,x+.06,y-.035,y-.02,z+.36,z+.40,'emis','#40ff80',(.2,2.0,.7))
    pos(6.2,6.9,T_)
    for x in(4.7,5.15,5.6):
        m.box(x-.19,x+.19,6.6,7.0,T_,T_+.05,'wood','#c8a060')
        for i in range(12):a,b=x-.13+(i%4)*.088,6.67+(i//4)*.12;m.lathe(a,b,[(.045,T_+.06),(.05,T_+.075),(.04,T_+.095),(0,T_+.10)],8,'fabric',rn.choice(['#c98a4a','#8a5028','#6a3a20','#d8a868']))
    m.box(6.55,6.75,6.62,6.66,T_,T_+.30,'conc','#2a2624');quad(m,[(6.56,6.615,T_+.02),(6.74,6.615,T_+.02),(6.74,6.615,T_+.28),(6.56,6.615,T_+.28)],(0,-1,0),'emis','#3a2c24',None,(.12,.09,.06))
    for i in range(4):[m.box(6.58+k*.085,6.63+k*.085,6.608,6.612,T_+.04+i*.055,T_+.06+i*.055,'emis','#f0e0c0',(.5,.42,.3)) for k in range(2)]
    # ماكينة الإسبريسو وطاحونة البن والأكواب
    x,y=.25,6.92;z=T_;m.obj(bevbox(x-.55,x+.55,y-.02,y+.27,z+.06,z+.50,b=.05,seg=2),'conc','#f1ede2');m.obj(bevbox(x-.52,x+.52,y-.24,y+.02,z+.34,z+.52,b=.03),'metal','#3a3c40');m.box(x-.50,x+.50,y-.26,y+.02,z+.03,z+.09,'metal',ST);[m.box(x-.48+i*.05,x-.47+i*.05,y-.25,y+.0,z+.09,z+.095,'metal','#5a5d60') for i in range(20)];[m.box(x-.4+i*.2,x-.32+i*.2,y-.245,y-.24,z+.42,z+.45,'emis','#50b8ff',(.3,1.2,2.2)) for i in range(5)]
    for s in(-.27,.27):cyl(m,x+s,y-.12,z+.27,z+.35,.05,'metal',ST);m.obj(curve([(x+s,y-.14,z+.28),(x+s,y-.36,z+.26)],.018,1,False,1),'conc',BK);cupp(m,x+s,y-.12,z+.095)
    for s in(-1,1):m.obj(curve([(x+s*.47,y-.2,z+.36),(x+s*.50,y-.24,z+.25),(x+s*.47,y-.20,z+.14)],.008,3,True,1),'metal',ST)
    for i in range(6):stack(m,x-.42+i*.17,y+.10+(i%2)*.08,z+.50,rn.randint(5,14))
    x=1.25;m.obj(bevbox(x-.12,x+.12,y-.14,y+.14,z,z+.38,b=.03),'conc','#1d1d1f');m.lathe(x,y,[(.05,z+.38),(.09,z+.42),(.09,z+.44)],14,'metal',ST);m.lathe(x,y,[(.055,z+.44),(.15,z+.58),(.155,z+.78)],16,'clear','#d8d0c4');m.lathe(x,y,[(.05,z+.445),(.135,z+.575),(.135,z+.68),(0,z+.70)],12,'fabric','#2e180e');m.lathe(x,y,[(.165,z+.78),(.16,z+.81),(0,z+.82)],16,'conc',BK)
    for i,(c,l) in enumerate((('#b8a070','#24509a'),('#8a5a30','#b81c28'),('#c8b080','#b81c28'))):m.lathe(-.62-i*.13,6.72,[(.04,z),(.04,z+.19),(.016,z+.25),(.016,z+.31)],10,'glass',c);m.lathe(-.62-i*.13,6.72,[(.0415,z+.04),(.0415,z+.14)],10,'conc',l);m.lathe(-.62-i*.13,6.72,[(.02,z+.31),(.02,z+.34),(0,z+.34)],8,'metal',GD)
    for i in range(3):[m.lathe(1.75+i*.12,6.62,[(.042,z+k*.013),(.045,z+k*.013+.009),(.038,z+k*.013+.012)],10,'conc',BK) for k in range(12-i*3)]
    for x,c in((2.35,'#f2efe8'),(2.65,'#3a1a10')):m.lathe(x,6.80,[(.085,z),(.095,z+.02),(.095,z+.17),(.07,z+.20)],16,'clear','#dfe8e8');m.lathe(x,6.80,[(.085,z+.01),(.085,z+.13),(0,z+.135)],14,'fabric',c);m.lathe(x,6.80,[(.08,z+.20),(.08,z+.215),(.02,z+.225),(.03,z+.25),(0,z+.265)],12,'glass','#dfe8e8')
    x=2.9;m.box(x-.0,x+.2,6.95,7.15,z,z+.3,'metal','#a8232c');
    # الخلفية: خزائن البن الأربعة بصنابير نحاس، وصانعة قهوة، وثلاجة، ومكيف
    B=.95;x0=1.2;yb=YB-.42;m.box(x0,x0+1.7,yb,YB,B,B+1.95,'conc','#141416')
    for i in range(4):
        x=x0+.21+i*.425;m.box(x-.11,x+.11,yb-.012,yb,B+.85,B+1.65,'fabric',['#6a4428','#3a2012','#8a5c34','#2c170e'][i]);quad(m,[(x-.12,yb-.03,B+.83),(x+.12,yb-.03,B+.83),(x+.12,yb-.03,B+1.67),(x-.12,yb-.03,B+1.67)],(0,-1,0),'clear','#d8dcd8')
        for k in range(46):a,b=x-.10+rn.random()*.2,B+.86+rn.random()*.78;m.box(a-.009,a+.009,yb-.019,yb-.012,b-.006,b+.006,'fabric',rn.choice(['#7a5232','#4a2a18','#9a6c40','#2a140c']))
        m.box(x-.10,x+.10,yb-.02,yb,B+1.75,B+1.84,'metal',GD);m.box(x-.05,x+.05,yb-.02,yb,B+.40,B+.78,'metal',GD);m.obj(curve([(x,yb,B+.70),(x,yb-.13,B+.60)],.045,1,False,3),'metal',GD);m.obj(curve([(x,yb-.02,B+.50),(x,yb-.17,B+.42)],.05,1,False,3),'metal','#d8a838');m.obj(curve([(x,yb-.10,B+.66),(x+.05,yb-.16,B+.86)],.009,1,False,1),'metal',GD)
    for x in(1.45,1.95,2.55):m.lathe(x,YB-.2,[(.11,B+1.95),(.13,B+2.05),(.115,B+2.28),(.10,B+2.30)],4,'fabric','#4a2418',.785);m.lathe(x,YB-.2,[(.131,B+2.04),(.128,B+2.16)],4,'fabric','#a8222c',.785)
    x=-.6;m.box(x-.2,x+.2,YB-.55,YB-.15,B,B+.06,'metal',ST);m.box(x-.2,x+.2,YB-.3,YB-.12,B,B+.55,'metal',ST);m.box(x-.2,x+.2,YB-.55,YB-.12,B+.42,B+.56,'metal','#b4b8ba');m.lathe(x,YB-.42,[(.05,B+.07),(.10,B+.12),(.105,B+.19),(.06,B+.26),(.07,B+.29)],14,'clear','#d0c8c0');m.lathe(x,YB-.42,[(.05,B+.075),(.095,B+.12),(.098,B+.17),(0,B+.172)],12,'glass','#2a120a')
    for i in range(3):stack(m,.15+i*.12,YB-.3,B,16+i*3)
    for x,c in((3.3,'#c8963a'),(3.75,'#2a2624')):cyl(m,x,YB-.35,B+.10,B+.62,.13,'metal',c if c!='#2a2624' else ST,16);m.lathe(x,YB-.35,[(.14,B+.62),(.13,B+.68),(.03,B+.72),(.03,B+.76),(0,B+.77)],16,'metal',ST);m.box(x-.02,x+.02,YB-.55,YB-.47,B+.18,B+.24,'metal',GD)
    m.box(4.3,5.1,YB-.6,YB,0,2.05,'conc','#d4d6d8');quad(m,[(4.36,YB-.605,.35),(5.04,YB-.605,.35),(5.04,YB-.605,1.95),(4.36,YB-.605,1.95)],(0,-1,0),'emis','#e8f4ff',None,(.55,.65,.75))
    for j in range(4):
        for i in range(6):m.lathe(4.45+i*.1,YB-.63,[(.03,.42+j*.38),(.03,.62+j*.38),(.012,.67+j*.38),(.012,.70+j*.38)],7,'glass',rn.choice(['#d84a2a','#3a8a4a','#e8b030','#f0f0f0','#5a2a1a']))
    m.box(6.0,6.85,YB-.24,YB,2.65,2.95,'conc','#f2f2ef');qb(qnn,6.05,6.8,2.67,2.72,.24,.25,'conc','#5a5d60')
    for i in range(3):qb(qnn,.1-i*.0+i*.34-1.5,.4+i*.34-1.5,1.95,2.38,0,.03,'conc',BK);rect(qnn,-1.37+i*.34,-1.13+i*.34,1.98,2.35,.034,'conc','#f4f2ec' if i else '#b83040')
    qb(qnn,5.25,5.95,1.05,2.55,0,.05,'fabric','#c4a678');[qb(qnn,5.27+i*.085,5.31+i*.085,1.05,2.55,.05,.08,'fabric','#a98c60') for i in range(8)]
    # شاشة، ولوحة المقهى، وأكياس خيش، وسلة
    qb(qee,-4.6,-3.2,2.0,2.8,.02,.09,'conc',BK);N_=8
    for i in range(N_):t=i/N_;c=(.10+.5*t,.35+.2*t,.75-.3*t);rect(qee,-4.55,-3.25,2.04+i*.09,2.04+(i+1)*.09,.095,'emis',c,tuple(v*1.5 for v in c))
    q=qww;qb(q,6.0,7.1,1.35,2.75,0,.05,'metal','#8d9296');qb(q,6.08,7.02,1.43,2.67,.05,.07,'conc',BK);g=off(q,.07);A=[(6.25,1.75),(6.25,2.2)]+[(6.55-.3*math.cos(math.pi*i/10),2.2+.3*math.sin(math.pi*i/10)) for i in range(1,10)]+[(6.85,2.2),(6.85,1.75)];[g.bar(*a,*b,.07,.02,'conc','#c0301f') for a,b in zip(A,A[1:])]
    m.poly([g.P(a,b,.02) for a,b in((6.42,1.80),(6.68,1.80),(6.76,2.08),(6.34,2.08))],'conc','#e8b23a');g.bar(6.30,1.76,6.80,1.76,.04,.02,'conc','#e8b23a');[g.bar(6.45+k*.1,2.14,6.48+k*.1,2.32,.025,.02,'conc','#e8b23a') for k in range(3)];word(m,g,'دارة القهوة',6.55,1.57,.62,.15,.012,'#e8b23a',LZ%'arabic','conc')
    for x,y,s in((-2.9,6.5,1.0),(-2.35,6.9,.9),(-3.05,7.25,1.1)):m.lathe(x,y,[(.24*s,0),(.30*s,.12),(.31*s,.45*s),(.25*s,.72*s),(.14*s,.80*s),(.20*s,.90*s),(.10*s,.88*s)],12,'fabric','#b3925e',x);r.S.append([x,y,.55,.55,0,1])
    m.box(8.35,8.8,2.0,2.45,0,.85,'conc','#5a5d60');m.box(8.33,8.82,1.98,2.47,.85,.95,'conc','#3a3d40');r.S.append([8.57,2.2,.5,.5,0,1]);cyl(m,8.62,2.85,.02,.55,.08,'metal','#c01820');m.box(8.58,8.66,2.8,2.9,.55,.65,'conc',BK)
    # الطاولات والكراسي داخلًا، وجلسة في الممر أمام المقهى
    T1=[(-1.9,3.5,1),(-.1,5.0,0),(.6,3.0,1),(6.4,4.6,0),(7.6,3.6,0)];r.seats=[]
    for x,y,sq in T1:
        tab(r,x,y,sq);e=.72 if sq else .70
        for dx,a in(((-.33,0),(.33,0),(-.33,math.pi),(.33,math.pi)) if sq else ((0,math.pi/2),(0,-math.pi/2),(0,math.pi))):
            f=(math.sin(a),-math.cos(a));cx,cy=x+(dx if sq else -f[0]*e),y-f[1]*e;chair(m,cx,cy,a);r.seats.append([round(cx,2),round(cy,2),round(a,3)])
    for x,y in((-1.2,.55),(.9,.45)):
        tab(r,x,y,False)
        for a in(math.pi/2,-math.pi/2):f=(math.sin(a),0);cx=x-f[0]*.70;chair(m,cx,y,a);r.seats.append([round(cx,2),y,round(a,3)])
    # رف الواجهة: مرطبانات بن وفانوس
    m.box(X0+.40,1.25,Y1+.12,Y1+.42,.98,1.03,'conc',BK);[cyl(m,x,Y1+.27,0,.98,.03,'metal','#d8a838') for x in(-3.0,-1.0,1.0)];r.S.append([-1.0,Y1+.25,4.5,.4,0,1])
    for i in range(6):x=-3.0+i*.17;m.lathe(x,Y1+.27,[(.065,1.03),(.065,1.30),(.05,1.33)],12,'clear','#e0e8e8');m.lathe(x,Y1+.27,[(.058,1.035),(.058,1.27),(0,1.275)],10,'fabric',['#8a5c34','#5a3218','#3a1c0e','#a87848','#2a140c','#6a4020'][i]);m.lathe(x,Y1+.27,[(.06,1.33),(.06,1.36),(0,1.365)],10,'metal',ST)
    x,y=.7,Y1+.27;m.box(x-.09,x+.09,y-.09,y+.09,1.03,1.05,'metal',GD);m.box(x-.07,x+.07,y-.07,y+.07,1.05,1.34,'emis','#ffcf80',(1.8,1.1,.4));[m.box(x+a*.08-.008,x+a*.08+.008,y+b*.08-.008,y+b*.08+.008,1.05,1.36,'metal',GD) for a in(-1,0,1) for b in(-1,0,1) if a or b];m.lathe(x,y,[(.12,1.36),(.05,1.44),(.02,1.46),(0,1.50)],4,'metal',GD,.785)
    # نباتات الممر
    for x,y in((-3.95,8.6),(-3.95,11.4)):plant(m,x,y,0,rn,.9);r.S.append([x,y,.7,.7,0,1])
    r.S+=[[(X0+W)/2,(Y0-D)/2,W-X0,D+Y0,0,0],[(X0+W)/2,(YB+D)/2,W-X0,D-YB,0,0],[X0+.1,8.8,.25,6.4,0,0],[8.4,Y1,1.4,.3,0,0]]
    r.lamps=[(-6.3,y,3,8) for y in(-9,-3,3,9)]+[(0,-.9,3,8),(6,-.9,3,8),(-1.5,4,3,7),(3,4,3,7),(7,4,3,7),(1,8.4,3,7)];return r
def column_(m,x,y,R=.24):m.lathe(x,y,[(R+.04,0),(R+.04,.35),(R,.38)],18,'metal',GD);m.lathe(x,y,[(R,.38),(R,2.9)],18,'metal',ST);m.lathe(x,y,[(R+.02,2.9),(R+.02,3.05),(R,3.2),(R+.12,3.7),(R+.16,H)],18,'metal',GD)
if __name__=='__main__':
    fast='--fast' in sys.argv;t=time.time();r=queen_in();print(len(r.m.F),'وجهًا',flush=True);d=cook(r,.6,24 if fast else 140,.92);ci=MATS.index('clear');d['col'][d['mat']==ci]=(.70,.80,.86);P=packu(d);P['solids']=[list(map(float,s[:4]))+[s[4],int(s[5]) if len(s)>5 else 0] for s in r.S];P['lamps']=[list(map(float,l)) for l in r.lamps];P['seats']=r.seats;print(len(d['co'])//3,'مثلثًا',round(time.time()-t),'ث');json.dump({'queen':P},open('../b6/t/lm_qin.json','w'),separators=(',',':'))
    print(r.seats)
