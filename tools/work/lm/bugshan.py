"""عمارة بقشان على صورتي فهد: برج من 19 طابقًا ملاصق لقزاز على برحة قزاز. 8 شبابيك في كل طابق فوقها مظلات مدببة، وجدار حجر أصم على اليمين،
وحروف BUGSHAN على السطح، وقاعدة رخام بمحلات. الجهتان الغربية والخلفية والعمق تقديرية، والأبعاد الأفقية من مخطط OSM.
  python3 bugshan.py && python3 ../../pack.py lm_bugshan      الخط @fontsource/archivo-black في /tmp/f/ab أو ARCHIVO=ملف الخط"""
import sys,random,os
from core import *
from kiosk import Pl
from balad import word,quad,tint,sub,rnd
A0,B0=Vector((-495.9,-132.3)),Vector((-531.8,-129.8));U=(B0-A0).normalized();N=Vector((U.y,-U.x))
if N.y<0:N=-N
QZ=11.1                       # عرض جزء قزاز ذي الشبابيك بين الركن وبقشان
ORG=A0+U*QZ;L,DP=(B0-A0).length-QZ,32.0;Z0,FH,NF=10.2,3.3,19;ZT=Z0+FH*NF;NB=8;U0,UB=.35,19.0;BW=(UB-U0)/NB
ST='#c3bbae';FR='#ab9d84';HD='#e3dac6';GLS='#877f70';SPN='#605f5a';MB='#cfc6b6';GD='#2b2a2e'
font=os.environ.get('ARCHIVO','/tmp/f/ab/package/files/archivo-black-latin-400-normal.woff2')
def face(m,k):
    o,u,n,l=dict(F=((0,0),U,N,L),W=(U*L,-N,U,DP),B=(U*L-N*DP,-U,-N,L),E=(-N*DP,N,-U,DP))[k];o=Vector(o);q=Pl(m,(o.x,o.y,0),(u.x,u.y),(n.x,n.y));q.L=l;q.h=0;q.k=ord(k);return q
def slab(q,u0,u1,z0,z1,c=ST,o=0,vr=.16):
    """ألواح حجر أفقية على شبكة وصلات الخامة"""
    k=math.floor(z0/.72+1e-6)
    while k*.72<z1-1e-4:
        a,b=max(z0,k*.72),min(z1,(k+1)*.72);of=.5 if k%2 else 0;i=math.floor(u0/1.3+of+1e-6)
        while (i-of)*1.3<u1-1e-4:
            x0,x1=max(u0,(i-of)*1.3),min(u1,(i+1-of)*1.3)
            if x1-x0>.01 and b-a>.01:quad(q,x0,x1,a,b,'trav',tint(c,1-vr/2+vr*rnd(q.k,k,i)),o)
            i+=1
        k+=1
def bx(q,u0,u1,z0,z1,o0,o1,mat,c,g=(0,0,0),back=False):
    P=q.P;m=q.m
    for X in([P(u0,z0,o1),P(u1,z0,o1),P(u1,z1,o1),P(u0,z1,o1)],[P(u1,z0,o1),P(u1,z0,o0),P(u1,z1,o0),P(u1,z1,o1)],[P(u0,z0,o0),P(u0,z0,o1),P(u0,z1,o1),P(u0,z1,o0)],[P(u0,z0,o0),P(u1,z0,o0),P(u1,z0,o1),P(u0,z0,o1)],[P(u0,z1,o1),P(u1,z1,o1),P(u1,z1,o0),P(u0,z1,o0)]):m.poly(X,mat,c,g)
def window(q,a,b,z,full=True):
    """خلية: لوح سفلي داكن، ثم شباك بضلفتين، ومظلة مدببة بارزة بزعنفتين"""
    P=q.P;m=q.m;r=rnd(q.k,round(a*9),round(z*9));mid=(a+b)/2;D=.50;x0,x1=a+.10,b-.10
    quad(q,a,b,z,z+.95,'plas',tint(SPN,.85+.3*rnd(q.k,round(a*7),round(z*5),2)),0,(.012,.012,.014));lit=(.55,.40,.20) if r>.965 else (.012,.012,.014)
    for i,(s,e) in enumerate(((a,mid),(mid,b))):quad(q,s,e,z+.95,z+FH,'plas',tint(GLS,.82+.36*rnd(q.k,round(s*7),round(z*5))),0,lit)
    if full:bx(q,mid-.035,mid+.035,z+1.02,z+2.75,0,.05,'metal',FR)
    else:quad(q,mid-.035,mid+.035,z+1.02,z+2.75,'metal',FR,.02)
    s0,pk,tp=z+2.42,z+2.72,z+3.12
    for s,e,h0,h1 in((x0,mid,s0,pk),(mid,x1,pk,s0)):
        g=.012;s_,e_=(s,e-g) if s==x0 else (s+g,e)
        m.poly([P(s_,h0,D),P(e_,h1,D),P(e_,tp,D-.10),P(s_,tp,D-.10)],'conc',tint(HD,.95+.08*r));m.poly([P(s,h0,0),P(e,h1,0),P(e,h1,D),P(s,h0,D)],'conc',tint(HD,.72))
    m.poly([P(x0,tp,D-.10),P(x1,tp,D-.10),P(x1,tp+.10,0),P(x0,tp+.10,0)],'conc',tint(HD,.92))
    for s in(x0,x1-.06):   # الزعنفتان تضيقان نحو الجلسة
        T=[(z+1.0,.10),(s0,D-.02)];o=[P(s,T[0][0],T[0][1]),P(s+.06,T[0][0],T[0][1]),P(s+.06,T[1][0],T[1][1]),P(s,T[1][0],T[1][1])];m.poly(o,'conc',HD)
        m.poly([P(s+.06,z+1.0,.10),P(s+.06,z+1.0,0),P(s+.06,s0,0),P(s+.06,s0,D-.02)],'conc',tint(HD,.9));m.poly([P(s,z+1.0,0),P(s,z+1.0,.10),P(s,s0,D-.02),P(s,s0,0)],'conc',tint(HD,.9))
    for X in([P(x1,s0,D),P(x1,s0,0),P(x1,tp+.10,0),P(x1,tp,D-.10)],[P(x0,s0,0),P(x0,s0,D),P(x0,tp,D-.10),P(x0,tp+.10,0)]):m.poly(X,'conc',tint(HD,.86))
def grid(q,u0,u1,n,full=True):
    w=(u1-u0)/n
    for f in range(NF):
        z=Z0+f*FH
        for i in range(n):window(q,u0+i*w,u0+(i+1)*w,z,full)
        for zz,h in((z+.06,.12),(z+.98,.10)):q.bar(u0,zz,u1,zz,h,.09,'conc',FR)
    for i in range(n+1):x=u0+i*w;bx(q,x-.09,x+.09,Z0,ZT,0,.14,'conc',FR)
def louvre(q,u0,u1,n):
    """حزام الشرائح الرأسية تحت الحروف"""
    quad(q,u0,u1,ZT,ZT+3.0,'conc','#6d6047',-.25);w=(u1-u0)/n;k=7
    for i in range(n):
        for j in range(k):x=u0+w*(i+(j+.75)/(k+.5));bx(q,x-.05,x+.05,ZT+.05,ZT+2.85,-.2,.08,'conc','#a8946e')
    for i in range(n+1):bx(q,u0+i*w-.10,u0+i*w+.10,ZT,ZT+3.0,-.25,.14,'conc',FR)
    bx(q,u0,u1,ZT+2.8,ZT+3.05,-.35,.14,'conc',FR)
def shoes(q,u0,u1,z0,z1,o,r):
    """جدار رفوف أحذية"""
    C=['#2b2b30','#e9e6e0','#2f5f9e','#b9342f','#4f8f7c','#d79a3a','#6a5a4c','#c9ccd2','#1f3f6a','#a85a8a'];n=round((z1-z0)/.34);g=lambda c:tuple(.75*v+.05 for v in lin(c));m=q.m
    quad(q,u0,u1,z0,z1,'plas','#eef0f2',o,(.62,.64,.66))
    for j in range(n):
        z=z0+.05+j*(z1-z0-.35)/max(1,n-1);bx(q,u0,u1,z-.025,z,o,o+.26,'plas','#e6e8ea',(.6,.6,.62));u=u0+.10
        while u<u1-.24:
            c=r.choice(C);h=r.uniform(.10,.15);P=q.P;m.poly([P(u,z+.005,o+.26),P(u+.22,z+.005,o+.26),P(u+.21,z+h*.6,o+.24),P(u+.08,z+h,o+.20),P(u+.01,z+h,o+.20)],'fabric',c,g(c));u+=r.uniform(.27,.33)
def podium(m):
    q=face(m,'F');r=random.Random(9);P=q.P;e=sub(q,0,.30)
    # جدار خلفي داكن للأدوار الثلاثة ثم أكتاف الغرانيت
    def recess(a,b,z0,z1,d=.5):
        for X in([P(a,z0,.3),P(b,z0,.3),P(b,z0,-d),P(a,z0,-d)],[P(a,z1,-d),P(b,z1,-d),P(b,z1,.3),P(a,z1,.3)],[P(a,z0,-d),P(a,z0,.3),P(a,z1,.3),P(a,z1,-d)][::-1],[P(b,z0,.3),P(b,z0,-d),P(b,z1,-d),P(b,z1,.3)][::-1]):m.poly(X,'stone','#6b665f')
    def wall(ops,z0,z1,c,mat='conc'):
        x=0
        for a,b in ops+[(L,L)]:
            if a-x>.02:quad(e,x,a,z0,z1,mat,tint(c,.94+.1*rnd(int(x*10),int(z0*10))))
            x=b
    G=[(.9,4.5),(5.4,9.3),(10.2,16.6),(17.8,23.6)];wall(G,0,3.3,GD)
    for a,b in G[:3]:recess(a,b,0,3.3)
    recess(17.8,23.6,.55,3.3);quad(e,17.8,23.6,0,.55,'conc',MB)
    # 1: باب شبك
    quad(q,.9,4.5,0,3.3,'metal','#24262a',-.5,(.10,.10,.10))
    for i in range(22):z=.08+i*.145;q.bar(.95,z,4.45,z,.035,-.38,'metal','#8b9096') if False else sub(q,0,-.42).bar(.95,z,4.45,z,.04,.03,'metal','#8b9096')
    bx(e,.55,4.95,3.35,4.85,0,.45,'plas','#dcdde0',(.22,.22,.24))
    # 2: باب بني بألواح
    f=sub(q,0,-.25);quad(f,5.4,9.3,0,3.3,'wood','#4a362c')
    for i in range(6):
        for j in range(4):x=5.45+i*.64;z=.10+j*.80;f.frame(x+.06,x+.58,z+.05,z+.70,.05,.04,'wood','#5f4638')
    bx(e,5.1,9.75,3.45,5.25,0,.22,'metal','#3a2a24',(.05,.04,.035));e.frame(5.2,9.65,3.55,5.15,.05,.25,'metal','#a08a66')
    # 3 و4: محل الأحذية المضيء
    W=(2.3,2.35,2.4);D=-3.2;qb=sub(q,0,0)
    for a,b,z in((10.2,16.6,.02),(17.8,23.6,.56)):
        d=D if a<12 else -1.0;m.poly([P(a,z,-.5),P(b,z,-.5),P(b,z,d),P(a,z,d)],'stone','#d9dadb',(.5,.51,.53));m.poly([P(a,3.28,d),P(b,3.28,d),P(b,3.28,-.5),P(a,3.28,-.5)],'emis','#ffffff',W)
        shoes(q,a,b,z,3.25,d,r)
        for s,c in((a,1),(b,-1)):
            X=[P(s,z,d),P(s,z,-.5),P(s,3.28,-.5),P(s,3.28,d)];m.poly(X if c<0 else X[::-1],'plas','#e8eaec',(.6,.61,.63))
        w=sub(q,0,-.48);n=4 if a<12 else 3
        for i in range(n+1):x=a+(b-a)*i/n;w.bar(x,z,x,3.28,.06,.05,'metal','#c4c8cc')
        w.bar(a,2.95,b,2.95,.05,.05,'metal','#c4c8cc');bx(e,a-.2,b+.2,3.18,3.32,0,.10,'emis','#ffffff',W)
    shoes(q,10.3,12.9,.05,3.0,-.95,r);shoes(q,15.4,16.5,.05,3.0,-.95,r)
    # حزام اللافتات
    wall([(0.4,5.0),(5.1,9.75),(9.8,24.4)],3.3,5.4,GD);bx(e,9.8,18.1,3.45,5.35,0,.25,'metal','#4b4754')
    for i in range(6):x=18.12+i*1.045;bx(e,x+.01,x+1.035,3.45,5.35,0,.25,'conc',tint(MB,.93+.12*rnd(i,3)))
    quad(e,9.8,24.4,3.3,3.45,'stone','#8b8478')
    # الميزانين
    MZ=[(1.3,4.7),(5.6,9.2),(10.3,16.3),(17.5,23.0)];wall(MZ,5.4,7.4,GD);quad(e,.4,5.0,4.85,5.4,'conc',GD,.01)
    for a,b in MZ:recess(a,b,5.4,7.4,.05)
    for a,b,c in((1.3,4.7,'#6d6a63'),(5.6,9.2,'#6d6a63'),(17.5,23.0,'#8d938f')):
        quad(q,a,b,5.4,7.4,'glass',c,-.05,(.05,.05,.05));n=2 if b<20 else 4
        for i in range(n+1):x=a+(b-a)*i/n;q.bar(x,5.4,x,7.4,.07,.04,'metal','#a5a29a')
        for z in(5.44,7.36):q.bar(a,z,b,z,.08,.04,'metal','#a5a29a')
    q.frame(7.7,8.9,5.65,7.15,.09,.05,'metal','#b59a3e');quad(q,10.3,16.3,5.4,7.4,'emis','#ff8a12',.05,(1.15,.36,.02));q.frame(10.3,16.3,5.42,7.38,.08,.10,'metal','#c9b49a')
    # حزام الرخام البارز، ثم شريط الزجاج، ثم بلاطة البرج
    J=[0,5.2,10.3,14.4,18.7,23.2,L]
    for a,b in zip(J,J[1:]):bx(e,a+.012,b-.012,7.4,9.1,-.3,.45,'conc',tint(MB,.94+.1*rnd(int(a*10),1)))
    m.poly([P(0,9.1,.75),P(L,9.1,.75),P(L,9.1,0),P(0,9.1,0)],'conc',MB);m.poly([P(0,7.4,0),P(L,7.4,0),P(L,7.4,.74),P(0,7.4,.74)],'stone','#8f8676')
    quad(q,0,L,9.1,9.95,'glass','#34363a',-.45,(.05,.05,.055));n=11
    for i in range(n+1):x=.1+(L-.2)*i/n;sub(q,0,-.45).bar(x,9.1,x,9.95,.09,.10,'metal','#a5a29a')
    quad(q,8.2,8.9,9.25,9.75,'emis','#fff3d0',-.40,(1.8,1.6,1.1))
    m.poly([P(0,9.95,-.5),P(L,9.95,-.5),P(L,9.95,.35),P(0,9.95,.35)],'stone','#8f8676');bx(q,-.0,L,9.95,Z0,-.1,.35,'conc',MB)
    # جوانب القاعدة
    for k in 'WBE':
        s=face(m,k);slab(s,0,s.L,0,7.4,'#a59a86',.0);bx(s,0,s.L,7.4,9.1,-.3,.45 if k=='W' else .05,'conc',MB);quad(s,0,s.L,9.1,Z0,'glass','#34363a',0,(.02,.02,.02))
    w=face(m,'W');X=[w.P(0,0,.30),w.P(0,0,0),w.P(0,7.4,0),w.P(0,7.4,.30)]
    for u,s in((0,-1),(L,1)):X=[P(u,0,.3),P(u,0,0),P(u,7.4,0),P(u,7.4,.3)];m.poly(X if s>0 else X[::-1],'conc',GD)
    for a in(5,12,19,26):w.frame(a,a+3.4,.9,3.4,.10,.06,'metal','#8d8a82');quad(w,a,a+3.4,.9,3.4,'glass','#3a3d40',.02,(.03,.03,.03))
def letters(m,q):
    C=['#c2b697','#2a3585','#a89d80','#2f806a','#2d7558','#2b6b54','#2b6b54'];w=(UB-U0)/7
    for i,(t,c) in enumerate(zip('BUGSHAN',C)):
        u=U0+w*(i+.5);W=w*(.80 if t!='N' else .84);word(m,sub(q,0,.34),t,u,ZT+2.75,W,3.1,.42,'#ddd8c8',font,'conc',tol=9);word(m,sub(q,0,.72),t,u,ZT+2.75,W*.97,3.04,.06,c,font,'metal',tuple(.06*v for v in lin(c)),tol=9)
    for z in(ZT+1.7,ZT+3.7):q.bar(U0,z,UB,z,.10,.30,'metal','#5a5346')
def tower(m):
    q=face(m,'F');slab(q,0,U0,Z0,ZT+3.05);slab(q,UB,L,Z0,ZT+3.2);grid(q,U0,UB,NB);louvre(q,U0,UB,NB);letters(m,q)
    w=face(m,'W');slab(w,0,2.6,Z0,ZT+3.2);grid(w,2.6,DP-2.4,11,False);slab(w,DP-2.4,DP,Z0,ZT+3.2);louvre(w,2.6,DP-2.4,11)
    b=face(m,'B');slab(b,0,L-UB,Z0,ZT+3.2);grid(b,L-UB,L-U0,NB,False);slab(b,L-U0,L,Z0,ZT+3.2);louvre(b,L-UB,L-U0,NB)
    e=face(m,'E');slab(e,0,DP,Z0,ZT+3.2)
    o=lambda u,v,z:(*(U*u-N*v),z);z=ZT+.6;m.poly([o(0,0,z),o(L,0,z),o(L,DP,z),o(0,DP,z)],'conc','#a89c86')
    for k in 'FWBE':   # ظهر الدروة وغطاؤها
        s=face(m,k);P=s.P;m.poly([P(s.L,z,-.4),P(0,z,-.4),P(0,ZT+3.2,-.4),P(s.L,ZT+3.2,-.4)],'conc','#b5a88e')
        for a,c in(((UB,L),) if k=='F' else ((0,2.6),(DP-2.4,DP)) if k=='W' else ((0,L-UB),(L-U0,L)) if k=='B' else ((0,DP),)):m.poly([P(a,ZT+3.2,0),P(c,ZT+3.2,0),P(c,ZT+3.2,-.4),P(a,ZT+3.2,-.4)],'conc',ST)
    def blk(u0,u1,v0,v1,h):
        V=[o(u0,v0,0),o(u1,v0,0),o(u1,v1,0),o(u0,v1,0)]
        for a,b in zip(V,V[1:]+V[:1]):m.poly([(a[0],a[1],z),(b[0],b[1],z),(b[0],b[1],z+h),(a[0],a[1],z+h)][::1],'conc','#bcae92')
        m.poly([(p[0],p[1],z+h) for p in V],'conc','#a89c86')
    blk(19.5,24,8,18,5.2);blk(4,8,20,25,3.6)
def bugshan():m=M();podium(m);tower(m);return m
if __name__=='__main__':
    print('ORG',tuple(ORG),'U',tuple(U),'N',tuple(N),'L',L,'ZT',ZT);m=bugshan();print(len(m.F),'وجه',flush=True)
    d=smooth(bake(m,2.4,24 if len(sys.argv)<2 else int(sys.argv[1]),12,True),35);o=pack(d,0,(0,0),.52);json.dump(o,open('../b6/t/lm_bugshan.json','w'),separators=(',',':'));print(len(d['co'])//3,'مثلث',len(json.dumps(o))//1024,'KB',o['lo'],o['hi'])
