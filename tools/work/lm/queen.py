"""عمارة الملكة: واجهة الدور الأرضي على صور فهد. أعمدة ستيل بتيجان ذهبية، وبابان دوّاران، وحزام ألواح معدنية، والبوابة الجانبية مقابل عمارة البلد.
  python3 queen.py && python3 ../../pack.py lm_queen      الخطان من @fontsource/aref-ruqaa و@fontsource/lalezar"""
import sys,random
from core import *
from kiosk import Pl
from balad import word,quad,tint,sub,rod
LZ='/tmp/f/lz/package/files/lalezar-%s-400-normal.woff2'
ORG=(-383.0,-107.0);PT=[(x-ORG[0],y-ORG[1]) for x,y in((-389.5,-85),(-383,-94),(-379,-106.5),(-377.5,-118),(-378.5,-130),(-362.5,-131))]
GO='#cda95c';SS='#c4c6c8';PN='#b4b8c2';GK='#1f2b35';BR='#5b4a30';G4=4.2;ZB=7.5
def seg(m,i,o=0):
    a,b=Vector(PT[i]),Vector(PT[i+1]);L=(b-a).length;u=(b-a)/L;n=Vector((u.y,-u.x));q=Pl(m,(a.x+n.x*o,a.y+n.y*o,0),(u.x,u.y),(n.x,n.y));q.L=L;q.h=0;q.k=i;return q
def mit(i,o):
    """نقطة الركن بعد إزاحة الواجهة للخارج"""
    p=Vector(PT[i]);N=[]
    for j in(i-1,i):
        if 0<=j<len(PT)-1:d=(Vector(PT[j+1])-Vector(PT[j])).normalized();N.append(Vector((d.y,-d.x)))
    v=sum(N,Vector((0,0))).normalized();return p+v*(o/max(.3,v.dot(N[0])))
def column(m,x,y,h=G4,r=.27):
    m.lathe(x,y,[(r+.05,0),(r+.05,.42),(r+.02,.46)],18,'metal',GO);m.lathe(x,y,[(r,.46),(r,h-1.25)],18,'metal',SS);m.lathe(x,y,[(r+.02,h-1.25),(r+.02,h-1.02)],18,'metal',GO);m.lathe(x,y,[(r+.13,h-1.02),(r+.15,h-.95),(r+.15,h-.86),(r+.02,h-.82)],18,'metal',SS);m.lathe(x,y,[(r,h-.82),(r+.03,h-.55),(r+.14,h-.2),(r+.22,h)],18,'metal',GO,rib=.06)
def front(q,u0,u1,r,z0=.35,lit=.3):
    """زجاج المعرض بين عمودين: قاعدة رخام وقواطع، وضوء داخلي ليلًا"""
    f=sub(q,0,-.45);quad(q,u0,u1,0,z0,'stone','#cfcac0',-.02);quad(q,u0,u1,z0,z0+.001,'stone','#cfcac0');q.m.poly([q.P(u0,z0,-.02),q.P(u1,z0,-.02),q.P(u1,z0,-.45),q.P(u0,z0,-.45)],'stone','#d8d3c8')
    B=sub(q,0,-1.55);W=u1-u0
    if W<.35:quad(q,u0,u1,z0,G4,'metal','#5d6068',-.3);return
    wc=r.choice(['#d9cdb8','#c8b79c','#e2dccf','#9a8a78']);b=lambda z:(lit*1.5*(.35+.65*z/G4),lit*1.2*(.35+.65*z/G4),lit*.75*(.35+.65*z/G4))
    m=q.m;P=q.P;m.poly([B.P(u0,z0),B.P(u1,z0),B.P(u1,G4),B.P(u0,G4)],'plas',wc,[b(z0),b(z0),b(G4),b(G4)]);m.poly([P(u0,z0,-.45),P(u1,z0,-.45),P(u1,z0,-1.55),P(u0,z0,-1.55)],'stone','#cfc6b6',b(1.5));m.poly([P(u0,G4-.02,-1.55),P(u1,G4-.02,-1.55),P(u1,G4-.02,-.45),P(u0,G4-.02,-.45)],'plas','#e8e4da',b(G4))
    m.poly([P(u0,z0,-.45),P(u0,z0,-1.55),P(u0,G4,-1.55),P(u0,G4,-.45)],'plas',tint(wc,.8),b(2));m.poly([P(u1,z0,-1.55),P(u1,z0,-.45),P(u1,G4,-.45),P(u1,G4,-1.55)],'plas',tint(wc,.8),b(2))
    k=max(1,round(W/1.05));CL=['#1c1c22','#7a1f2a','#2a4a7a','#e6dfd2','#3f6a4a','#c98a3a','#8a3a6a','#224a4a'];ty=r.randrange(3)
    for i in range(k):
        x,y,_=P(u0+W*(i+.5)/k+r.uniform(-.08,.08),0,-.98+r.uniform(-.1,.1));z=z0;c=r.choice(CL)
        if ty<2:
            lg=r.random()<.5;m.lathe(x,y,[(.17,z),(.17,z+.03),(.015,z+.04),(.015,z+(.12 if lg else .55))],8,'metal',SS);m.lathe(x,y,[(a,z+h) for a,h in([(.22,.12),(.18,.7),(.14,.95),(.20,1.25),(.19,1.38),(.06,1.45),(.05,1.52)] if lg else [(.15,.55),(.17,.82),(.13,1.0),(.19,1.25),(.18,1.38),(.06,1.45),(.05,1.52)])],12,'fabric',c,g=tuple(v*.10 for v in b(2)));m.lathe(x,y,[(.05,z+1.52),(.09,z+1.60),(.095,z+1.68),(.06,z+1.77),(0,z+1.79)],10,'conc','#e6dccb')
        else:
            h=r.choice([.7,.95,1.2]);m.box(x-.2,x+.2,y-.2,y+.2,z,z+h,'conc','#eeeae0');m.obj(bevbox(x-.15,x+.15,y-.08,y+.08,z+h,z+h+.24,b=.04),'fabric',c);m.obj(curve([(x-.08,y,z+h+.22),(x,y,z+h+.38),(x+.08,y,z+h+.22)],.012,3,True,0),'fabric',c)
    n=max(1,round(W/1.45))
    for i in range(n+1):x=u0+W*i/n;f.bar(x,z0,x,G4,.05,.05,'metal','#8d9296')
    f.bar(u0,2.95,u1,2.95,.06,.06,'metal','#8d9296');f.bar(u0,z0+.04,u1,z0+.04,.08,.06,'metal','#8d9296')
def revolve(m,q,u,z=.30,R=1.18,wings=False):
    """باب دوّار: أسطوانة زجاج بغطاء مصقول، والأجنحة نموذج مستقل يدور"""
    C=q.P(u,0,-.10);x,y=C[0],C[1];a0=math.atan2(q.n[1],q.n[0]);N=8
    for s in(-1,1):
        for i in range(N):
            t0,t1=[a0+s*(.72+(math.pi*.5)*j/N) for j in(i,i+1)];A,B=[(x+R*math.cos(t),y+R*math.sin(t)) for t in(t0,t1)];P=[(*A,z),(*B,z),(*B,z+2.35),(*A,z+2.35)]
            for Q in(P,P[::-1]):m.poly(Q,'glass','#6d8594',(.10,.09,.06))
        for t in(a0+s*.72,a0+s*(.72+math.pi/2)):m.cyl(x+R*math.cos(t),y+R*math.sin(t),z,z+2.35,.045,.045,8,'metal',GO,False)
    m.lathe(x,y,[(R+.02,z),(R+.05,z+.03),(R+.05,z+.10),(R,z+.12)],36,'metal','#8d9296');m.lathe(x,y,[(R-.02,z+2.33),(R+.07,z+2.35),(R+.07,z+2.42)],36,'metal',GO);m.lathe(x,y,[(R+.06,z+2.42),(R+.06,z+2.86)],36,'metal','#d9dcde');m.lathe(x,y,[(R+.08,z+2.86),(R+.08,z+2.92),(0,z+2.93)],36,'metal',GO)
    m.poly([(x+R*math.cos(t),y+R*math.sin(t),z+2.32) for t in[-i*math.pi/18 for i in range(36)]],'conc','#efe9da',(1.5,1.25,.8));m.poly([(x+R*math.cos(t),y+R*math.sin(t),z+.012) for t in[i*math.pi/18 for i in range(36)]],'stone','#4a4c4e',(.25,.2,.12))
def wings():
    m=M();R=1.10
    for k in range(4):
        t=k*math.pi/2;q=Pl(m,(0,0,0),(math.cos(t),math.sin(t)),(math.sin(t),-math.cos(t)));b=Pl(m,(0,0,0),(-math.cos(t),-math.sin(t)),(-math.sin(t),math.cos(t)))
        for s,a in((q,1),(b,-1)):
            U=lambda x0,x1:(x0,x1) if a>0 else (-x1,-x0);F=lambda x0,x1,z0,z1,mt,c,o=.012:m.poly([s.P(U(x0,x1)[0],z0,o),s.P(U(x0,x1)[1],z0,o),s.P(U(x0,x1)[1],z1,o),s.P(U(x0,x1)[0],z1,o)],mt,c,(.05,.05,.04))
            for x0,x1,z0,z1 in((.05,R,.05,.27),(.05,R,2.17,2.27),(.05,.13,.27,2.17),(R-.08,R,.27,2.17)):F(x0,x1,z0,z1,'metal',GO if z0<.1 else '#8d9296')
            F(.30,R-.12,1.02,1.08,'metal',GO,.05)
    m.cyl(0,0,.02,2.30,.05,.05,10,'metal',GO,False);return m
def steps(m,q,u,w=3.6,d=1.25):
    for k,(z,e) in enumerate(((.15,d),(.30,d-.38))):
        a,b=u-w/2,u+w/2;P=q.P;m.poly([P(a,0 if k==0 else .15,e),P(b,0 if k==0 else .15,e),P(b,z,e),P(a,z,e)],'stone','#55585a');m.poly([P(a,z,e),P(b,z,e),P(b,z,-.45),P(a,z,-.45)],'stone','#6d7072')
        for s,X in((a,[(0,-.45),(0,e)]),(b,[(0,e),(0,-.45)])):m.poly([P(s,0,X[0][1]),P(s,0,X[1][1]),P(s,z,X[1][1]),P(s,z,X[0][1])],'stone','#55585a')
    for s in(-1,1):
        x=u+s*(w/2+.12);A,B=q.P(x,0,.35),q.P(x,0,d+.25)
        for p in(A,B):m.cyl(p[0],p[1],0,1.05,.028,.028,8,'metal',SS,False)
        for z in(1.05,.62):m.obj(curve([(A[0],A[1],z),(B[0],B[1],z)],.026,1,False,1),'metal',SS)
        m.obj(curve([(A[0],A[1],.98),((A[0]+B[0])/2,(A[1]+B[1])/2,.72),(B[0],B[1],.98)],.018,5,True,1),'metal',SS)
def band():
    pass
def queen():
    m=M();r=random.Random(12);O=.55
    # حزام الألواح المعدنية فوق المعارض
    V=[mit(i,O) for i in range(6)]
    for i in range(5):
        a,b=V[i],V[i+1];L=(b-a).length;u=(b-a)/L;q=Pl(m,(a.x,a.y,0),(u.x,u.y),(u.y,-u.x));n=max(1,round(L/1.15))
        for j in range(n):
            for k in range(3):x0,x1=L*j/n,L*(j+1)/n;z0,z1=G4+.18+k*1.05,G4+.18+(k+1)*1.05;m.poly([q.P(x0+.012,z0+.012,.03),q.P(x1-.012,z0+.012,.03),q.P(x1-.012,z1-.012,.03),q.P(x0+.012,z1-.012,.03)],'metal',tint(PN,r.uniform(.93,1.05)))
        quad(q,0,L,G4,ZB,'metal','#4b4f58');q.bar(0,G4+.08,L,G4+.08,.18,.07,'metal','#5d6068');q.bar(0,ZB-.03,L,ZB-.03,.08,.07,'metal','#d9dbe0')
        p,s=Vector(PT[i]),Vector(PT[i+1]);d=(s-p).normalized();nn=Vector((d.y,-d.x));p2,s2=p-nn*.5,s-nn*.5
        m.poly([(p2.x,p2.y,G4),(s2.x,s2.y,G4),(b.x,b.y,G4),(a.x,a.y,G4)],'metal','#8f9298',(.18,.13,.07));m.poly([(a.x,a.y,ZB),(b.x,b.y,ZB),(s.x,s.y,ZB),(p.x,p.y,ZB)],'metal','#9a9da3')
        for j in range(max(2,round(L/1.6))):
            t=(j+.5)/max(2,round(L/1.6));c=a+(b-a)*t-nn*.32;m.poly([(c.x+.09*math.cos(-k*math.pi/4),c.y+.09*math.sin(-k*math.pi/4),G4-.012) for k in range(8)],'emis','#fff2d8',(3.2,2.4,1.3))
    a=V[0];p=Vector(PT[0]);m.poly([(p.x,p.y,G4),(a.x,a.y,G4),(a.x,a.y,ZB),(p.x,p.y,ZB)],'metal',PN);a=V[5];p=Vector(PT[5]);m.poly([(a.x,a.y,G4),(p.x,p.y,G4),(p.x,p.y,ZB),(a.x,a.y,ZB)],'metal',PN)
    # الواجهة الغربية: معارض وأعمدة، والبابان الدوّاران في الضلع الأوسط
    for i in range(4):
        q=seg(m,i);doors=[2.95,8.65] if i==2 else [];cols=[.0]+([.95,4.95,6.65,10.65] if doors else [q.L*(j+1)/3 for j in range(2)]);x=.0
        for u in doors:
            front(q,x,u-1.75,r);x=u+1.75;h=sub(q,0,-.45);steps(m,q,u);revolve(m,q,u)
            quad(q,u-1.75,u+1.75,0,G4,'glass','#1a242c',-1.15,(.35,.28,.17));quad(q,u-1.75,u-1.2,.3,3.2,'glass',GK,-.10,(.12,.1,.06));quad(q,u+1.2,u+1.75,.3,3.2,'glass',GK,-.10,(.12,.1,.06));quad(q,u-1.75,u+1.75,3.22,G4,'metal','#6f655a' if u<5 else BR,-.06)
        front(q,x,q.L,r)
        for u in cols:
            c=q.P(u,0,.02);column(m,c[0],c[1]);g=sub(q,u,.31) 
            for s in(-1,1):q.bar(u+s*.36,.45,u+s*.36,G4-.9,.045,.02,'emis','#d8e6dc');[setattr(m,'F',m.F[:-5]+[(*f[:3],[(.10,1.5,.75)]*len(f[0]),f[4]) for f in m.F[-5:]])]
    q=seg(m,2);b=sub(q,0,-.06);b.frame(8.65-1.68,8.65+1.68,3.27,4.15,.05,.05,'metal',GO);word(m,b,'عمارة الملكة',8.65,3.90,2.5,.44,.05,GO,LZ%'arabic');word(m,b,"Queen's Building",8.65,3.45,2.3,.26,.05,GO,LZ%'latin')
    word(m,sub(q,0,O+.03),'عمارة الملكة',5.8,5.95,6.6,1.55,.14,'#c39c48',LZ%'arabic',tol=3)
    # البوابة الجانبية مقابل عمارة البلد
    q=seg(m,4);L=q.L;uc=5.4
    n=8
    for u0,u1 in((0,uc-2.6),(uc+2.6,L)):
        k=max(1,round((u1-u0)/1.2))
        for i in range(k):
            for j in range(4):x0,x1=u0+(u1-u0)*i/k,u0+(u1-u0)*(i+1)/k;m.poly([q.P(x0+.008,j*1.05+.008,.06),q.P(x1-.008,j*1.05+.008,.06),q.P(x1-.008,(j+1)*1.05-.008,.06),q.P(x0+.008,(j+1)*1.05-.008,.06)],'conc',tint('#aaa69d',r.uniform(.9,1.06)))
        quad(q,u0,u1,0,G4,'stone','#77726a',.045)
    quad(q,uc-2.6,uc+2.6,0,G4,'glass','#1a242c',.03,(.4,.32,.2));f=sub(q,0,.04)
    for u in(-2.55,-1.35,0,1.35,2.55):f.bar(uc+u,0,uc+u,3.15,.09,.07,'metal',SS)
    for z in(.06,3.15):f.bar(uc-2.6,z,uc+2.6,z,.12,.08,'metal',SS)
    for s in(-1,1):f.bar(uc+s*.16,.8,uc+s*.16,1.7,.05,.11,'metal',GO);quad(f,uc+(-1.3 if s<0 else .05),uc+(-.05 if s<0 else 1.3),.12,3.05,'glass','#4a6170',.02,(.75,.62,.42))
    quad(q,uc-2.6,uc+2.6,3.21,G4,'metal',BR,.10);b=sub(q,0,.10);b.frame(uc-2.5,uc+2.5,3.28,4.13,.05,.05,'metal',GO);word(m,b,'عمارة الملكة',uc,3.88,2.7,.44,.05,GO,LZ%'arabic');word(m,b,"Queen's Building",uc,3.43,2.4,.26,.05,GO,LZ%'latin')
    for s in(-1,1):c=q.P(uc+s*2.75,0,.30);column(m,c[0],c[1],r=.22)
    m.poly([q.P(uc-2.6,.02,.05),q.P(uc-2.6,.02,1.5),q.P(uc+2.6,.02,1.5),q.P(uc+2.6,.02,.05)],'stone','#5a5d5f')
    return m
if __name__=='__main__':
    P={};t=int(sys.argv[1]) if len(sys.argv)>1 else 32
    for k,f in(('queen',queen),('wings',wings)):d=smooth(bake(f(),1.6 if k=='queen' else .5,t,6,k=='queen'),35);P[k]=pack(d,0,(0,0),.50);print(k,len(d['co'])//3,'مثلث',P[k]['lo'],P[k]['hi'])
    json.dump(P,open('../b6/t/lm_queen.json','w'),separators=(',',':'))
