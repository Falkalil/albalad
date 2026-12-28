"""مركز المحمل من الداخل حسب صور فهد: بهو مثمّن بأربعة أدوار، نافورة بحلقات، سلالم متحركة، ومحلات بأسماء عامة.
  python3 tools/work/lm/mall.py && python3 tools/pack.py lm_mall"""
import nasif_in as N;N.PAT+=['gran','terr','clear','sign'];N.MATS+=['gran','terr','clear','sign'];N.TINT+=['gran','terr'];N.BASE[:]=['gran','terr']
from nasif_in import *
A0,A1,FH,NF=9.5,15.0,4.6,4;T8=math.tan(math.pi/8);HF=lambda d:d*T8
ST='#b9bcbd';GN='#85705f';GD2='#66544a';WH='#e9e4d8'
def dirs(s):a=s*math.pi/4;return (math.cos(a),math.sin(a))
def Q8(m,s,d):D=dirs(s);return Pl(m,(D[0]*d,D[1]*d,0),(D[1],-D[0]),(-D[0],-D[1]))
def ring(m,s,d0,d1,z,mat,c,up=1,g=(0,0,0)):
    a,b=Q8(m,s,d0),Q8(m,s,d1);quad(m,[a.P(-HF(d0),z),a.P(HF(d0),z),b.P(HF(d1),z),b.P(-HF(d1),z)],(0,0,up),mat,c,None,g)
# السلالم: الجهة، والدور، واتجاه الصعود على المماس، وبعد المسار. الخارجي صاعد والداخلي نازل
ES=[(s,L,k,d) for L,S in((0,(1,5)),(1,(3,7)),(2,(1,5))) for s in S for k,d in((1,8.45),(-1,7.38))]
RUN=4.0
def fz(t):return FH*min(1,max(0,(t+RUN)/(2*RUN)))
def esc(m,s,L,k,d,O=(0,0),DT=None,ch=None):
    """k=1 صاعد مع زيادة المماس، والنازل هو نفسه هندسيًا"""
    D=DT or dirs(s);T=(-D[1],D[0]);z0=L*FH;sk=0 if ch else 1;ch=ch or HF(A0)+(A0-d);P=lambda t,o,z:(O[0]+D[0]*(d+o)+T[0]*t,O[1]+D[1]*(d+o)+T[1]*t,z0+z);w=.50;ts=[-9,-RUN-.35,-RUN,-RUN/2,0,RUN/2,RUN,RUN+.35,9]
    nd=(D[0],D[1],0)
    cl=lambda t,o:max(o*sk-ch,min(ch-o*sk,t))   # الألواح تتبع ميل حافة الدور
    for a,b in zip(ts,ts[1:]):
        za,zb=fz(a),fz(b);la,lb=max(za-.62,0 if L==0 else -.62),max(zb-.62,0 if L==0 else -.62);flat=b<=-RUN or a>=RUN;v=w+.06;quad(m,[P(cl(a,-v),-v,la),P(cl(b,-v),-v,lb),P(cl(b,v),v,lb),P(cl(a,v),v,la)],(0,0,-1),'gran',GD2);v=w-.04;ha,hb=[z_+(.012 if flat else -.06) for z_ in(za,zb)];quad(m,[P(cl(a,-v),-v,ha),P(cl(b,-v),-v,hb),P(cl(b,v),v,hb),P(cl(a,v),v,ha)],(0,0,1),'metal' if flat else 'fabric','#8f9293' if flat else '#141414')
    # الجنبات والزجاج تنتهي عند حافة الدور تمامًا
    for o,sg in((w+.06,1),(-w-.06,-1)):
        E_=ch-o*sk-.02;t_=[-E_,-RUN,-RUN/2,0,RUN/2,RUN,E_]
        for a,b in zip(t_,t_[1:]):
            za,zb=fz(a),fz(b);la,lb=max(za-.62,0 if L==0 else -.62),max(zb-.62,0 if L==0 else -.62);gol='#a98a5e' if s%4==1 else '#9c9184'
            quad(m,[P(a,o,la),P(b,o,lb),P(b,o,zb+.16),P(a,o,za+.16)],(nd[0]*sg,nd[1]*sg,0),'metal',gol);quad(m,[P(a,o,za+.16),P(b,o,zb+.16),P(b,o-sg*.16,zb+.18),P(a,o-sg*.16,za+.18)],(0,0,1),'metal',ST);quad(m,[P(a,o-sg*.10,za+.18),P(b,o-sg*.10,zb+.18),P(b,o-sg*.10,zb+.88),P(a,o-sg*.10,za+.88)],(nd[0]*sg,nd[1]*sg,0),'clear','#bcd8d0')
    for o in(w-.04,-w+.04):
        pts=[P(t,o,fz(t)+.93) for t in(-RUN-.9,-RUN-.3,-RUN+.1,0,RUN-.1,RUN+.3,RUN+.9)];a,b=P(-RUN-1.05,o,fz(-RUN)+.55),P(RUN+1.05,o,FH+.55);m.obj(curve([a]+pts+[b],.045,1,False,1),'fabric','#17181a')
def mannequin(m,x,y,z,a,c,rn,long=False):
    m.lathe(x,y,[(.16,z),(.16,z+.03),(.015,z+.04),(.015,z+(.12 if long else .55))],8,'metal',ST);pr=[(.20,.12),(.17,.7),(.14,.95),(.20,1.25),(.19,1.38),(.06,1.45),(.05,1.52)] if long else [(.15,.55),(.17,.82),(.13,1.0),(.19,1.25),(.18,1.38),(.06,1.45),(.05,1.52)];m.lathe(x,y,[(r,z+h) for r,h in pr],10,'fabric',c);m.lathe(x,y,[(.05,z+1.52),(.09,z+1.60),(.095,z+1.68),(.06,z+1.77),(0,z+1.79)],8,'conc','#e6dccb')
def shop(r,q,u0,u1,z,k,rn,sg):
    m=r.m;w=u1-u0;dp=1.75;H=2.95;b=off(q,-dp);wc=rn.choice(['#efe6d6','#d9c3a0','#c9a27a','#e8e4de','#8a5a3a','#3a3432'])
    rect(b,u0,u1,z,z+H,0,'wall',wc);[quad(m,[q.P(u,z,0),q.P(u,z,-dp),q.P(u,z+H,-dp),q.P(u,z+H,0)],(q.u[0]*s_,q.u[1]*s_,0),'wall',wc) for u,s_ in((u0,1),(u1,-1))];quad(m,[q.P(u0,z+.005,0),q.P(u1,z+.005,0),q.P(u1,z+.005,-dp),q.P(u0,z+.005,-dp)],(0,0,1),'terr','#cdbfa8');quad(m,[q.P(u0,z+H,0),q.P(u1,z+H,0),q.P(u1,z+H,-dp),q.P(u0,z+H,-dp)],(0,0,-1),'wall','#f2efe8')
    for i in range(3):u=u0+w*(i+.5)/3;quad(m,[q.P(u-.45,z+H-.01,-.5),q.P(u+.45,z+H-.01,-.5),q.P(u+.45,z+H-.01,-.62),q.P(u-.45,z+H-.01,-.62)],(0,0,-1),'emis','#ffffff',None,(3.2,3.0,2.6))
    x,y,_=q.P((u0+u1)/2,0,-.55);r.L.append((x,y,z+H-.45,95,.35));ty=k%4;an=math.atan2(q.u[1],q.u[0])
    CL=['#1c1c22','#7a1f2a','#2a4a7a','#e6dfd2','#3f6a4a','#c98a3a','#8a3a6a','#b9b2a6','#224a4a','#d8a0a0']
    if ty==0:   # ملابس على مجسمات وعلّاقات
        for i in range(3):x,y,_=q.P(u0+.8+i*(w-1.6)/2+rn.uniform(-.1,.1),0,-.62);mannequin(m,x,y,z,0,rn.choice(CL),rn,rn.random()<.55)
        for zz in(1.05,2.15):
            b.bar(u0+.3,z+zz+.02,u1-.3,z+zz+.02,.03,.34,'metal',ST);u=u0+.4
            while u<u1-.45:c=rn.choice(CL);ww=rn.uniform(.05,.09);qb(b,u,u+ww,z+zz-.78,z+zz-.02,.06,.42,'fabric',c);u+=ww+.045
    elif ty==1: # أرفف بضاعة ملوّنة
        for j in range(5):
            zz=z+.25+j*.52;qb(b,u0+.15,u1-.15,zz-.03,zz,0,.42,'wood','#d8c8a8');u=u0+.22
            while u<u1-.45:ww=rn.uniform(.16,.34);hh=rn.uniform(.18,.40);qb(b,u,u+ww-.03,zz,zz+hh,.06,.36,'fabric',rn.choice(CL+['#d8b040','#c04a3a','#4a8ab0']));u+=ww+rn.uniform(0,.06)
        qb(q,u0+.7,u1-.7,z,z+.85,-.85,-.45,'wood','#8a5a36');[qb(q,u0+.8+i*.42,u0+1.1+i*.42,z+.85,z+.95+.12*rn.random(),-.8,-.5,'fabric',rn.choice(CL)) for i in range(int((w-1.7)/.42))]
    elif ty==2: # ذهب وساعات
        rect(b,u0+.2,u1-.2,z+.5,z+2.6,.01,'fabric','#2a1a22')
        for j in range(4):
            qb(b,u0+.3,u1-.3,z+.62+j*.48,z+.64+j*.48,0,.26,'metal','#d8b050')
            for i in range(int((w-.8)/.26)):x,y,_=b.P(u0+.45+i*.26,0,.15);m.lathe(x,y,[(.02,z+.64+j*.48),(.07,z+.72+j*.48),(.075,z+.80+j*.48),(.02,z+.90+j*.48)],6,'metal',rn.choice(['#e8c050','#f0d070','#d8a838']))
        for a_,b_ in((u0+.35,(u0+u1)/2-.35),((u0+u1)/2+.35,u1-.35)):qb(q,a_,b_,z,z+.70,-.95,-.45,'wood','#5a2a1a');qb(q,a_,b_,z+.70,z+.98,-.95,-.45,'emis','#fff0c8');m.F[-6:]=[(*f[:3],[(1.1,.85,.45)]*len(f[0]),f[4]) for f in m.F[-6:]];qb(q,a_-.02,b_+.02,z+.98,z+1.01,-.97,-.43,'metal',GD)
    else:       # عطور وحقائب
        for j in range(4):
            zz=z+.55+j*.55;qb(b,u0+.2,u1-.2,zz-.03,zz,0,.34,'glass','#cfe0e0');n=int((w-.6)/.24)
            for i in range(n):
                x,y,_=b.P(u0+.35+i*.24,0,.18)
                if (j+k)%2:m.lathe(x,y,[(.05,zz),(.055,zz+.14),(.02,zz+.17),(.03,zz+.18),(.03,zz+.23),(0,zz+.24)],6,'glass',rn.choice(['#d8a050','#e0c0a0','#a0c0d8','#c88aa0','#e8d890']))
                elif i%2==0:pil(m,x,y,zz+.16,.34,.14,.27,an,0,'fabric',rn.choice(CL),.03,1);m.obj(curve([b.P(u0+.35+i*.24-.08,zz+.28,.18),b.P(u0+.35+i*.24,zz+.40,.18),b.P(u0+.35+i*.24+.08,zz+.28,.18)],.010,3,True,0),'fabric','#3a2418')
        x,y,_=q.P((u0+u1)/2-.9,0,-.65);m.lathe(x,y,[(.42,z),(.42,z+.8),(.46,z+.82),(.46,z+.86),(0,z+.86)],16,'conc','#f0ece2');[bottle_(m,x+.25*math.cos(t),y+.25*math.sin(t),z+.86,rn) for t in np.linspace(0,5.5,6)]
    # الواجهة: زجاج بقواطع، ولوحة مضيئة
    dc=u0+w*(.5 if k%3 else .28);n=4;rect(q,u0,dc-.6,z+.10,z+H-.08,.0,'clear','#c4dcd8');rect(q,dc+.6,u1,z+.10,z+H-.08,.0,'clear','#c4dcd8');q.bar(u0,z+.05,dc-.6,z+.05,.12,.05,'metal',ST);q.bar(dc+.6,z+.05,u1,z+.05,.12,.05,'metal',ST);[q.bar(u,z,u,z+H,.05,.05,'metal',ST) for u in(dc-.6,dc+.6)]
    fc=rn.choice(['#1c1a1c','#2a1a16','#f0ece4','#7a1a20','#1a2f4a','#3a2a18']);qb(q,u0+.02,u1-.02,z+H-.08,z+3.78,-.05,.10,'conc',fc);h=.58;l=min(w*.72,3.4);c=(u0+u1)/2;cx,cy=sg%4,sg//4;U=[(cx/4,1-(cy+1)/4),((cx+1)/4,1-(cy+1)/4),((cx+1)/4,1-cy/4),(cx/4,1-cy/4)];lit=lambda c_:(.35,.33,.28);P=[q.P(a,b_,.115) for a,b_ in((c-l/2,z+3.04),(c+l/2,z+3.04),(c+l/2,z+3.04+h),(c-l/2,z+3.04+h))];quad(m,P,(*q.n,0),'sign','#ffffff',U)
def bottle_(m,x,y,z,rn):m.lathe(x,y,[(.035,z),(.04,z+.10),(.015,z+.13),(.02,z+.18),(0,z+.19)],6,'glass',rn.choice(['#d8a050','#c88aa0','#a0c0d8']))
def kiosk(r,x,y,z,rn,a=0):
    m=r.m;R=1.25;m.lathe(x,y,[(R,z),(R,z+.62),(R+.03,z+.64)],8,'gran',GN,a);m.lathe(x,y,[(R+.02,z+.64),(R+.02,z+.98)],8,'emis','#fff4dc',a,(1.3,1.15,.85));m.lathe(x,y,[(R+.06,z+.98),(R+.06,z+1.02),(R-.38,z+1.02),(R-.38,z)],8,'metal',ST,a)
    for i in range(16):t=i*math.pi/8+.1;m.lathe(x+(R-.17)*math.cos(t),y+(R-.17)*math.sin(t),[(.05,z+1.02),(.06,z+1.12),(.02,z+1.2),(0,z+1.22)],6,rn.choice(['glass','metal']),rn.choice(['#e8c050','#d8a050','#a0c0d8','#c88aa0']))
    m.lathe(x,y,[(.05,z),(.05,z+2.45)],8,'metal',ST);m.lathe(x,y,[(0,z+2.44),(R-.05,z+2.45)],8,'emis','#fff4dc',a,(.9,.8,.6));m.lathe(x,y,[(R-.05,z+2.45),(R+.06,z+2.47),(R+.06,z+2.70),(0,z+2.72)],8,'conc','#5a4a40',a);m.lathe(x,y,[(R+.07,z+2.52),(R+.07,z+2.65)],8,'emis','#ffe8b8',a,(1.5,1.1,.55));r.L.append((x,y,z+2.2,30,.2));r.kio.append([round(x,2),round(y,2),round(z/FH)])
def plant(m,x,y,z,rn,s=1):
    m.box(x-.32,x+.32,y-.32,y+.32,z,z+.46,'gran','#a08a72');m.box(x-.27,x+.27,y-.27,y+.27,z+.46,z+.47,'fabric','#2a1c12')
    for i in range(22):a=i*2.4;L=rn.uniform(.5,.95)*s;P0=Vector((x+.08*math.cos(a),y+.08*math.sin(a),z+.45));P2=P0+Vector((math.cos(a)*L*.62,math.sin(a)*L*.62,L*rn.uniform(.35,1.0)));P1=(P0+P2)/2+Vector((0,0,L*.22));sd=Vector((-math.sin(a),math.cos(a),0))*.075*s;m.poly([tuple(P0-sd*.3),tuple(P1-sd),tuple(P2),tuple(P1+sd),tuple(P0+sd*.3)],'fabric',rn.choice(['#3f7a3a','#2f6430','#5a9048']))
def mall():
    r=Room();r.kio=[];m=r.m;rn=random.Random(21);gaps={}
    for s,L,k,d in ES:
        esc(m,s,L,k,d)
        for lv,e in((L,-1),(L+1,1)):gaps.setdefault((lv,(s+e)%8),set()).add(e)
    sg=0;DB='#6a4636'
    # الأرضية الشعاعية: جرانيت بيج بأشرطة بنية من النافورة إلى المحلات
    for s in range(8):
        n=5
        for i in range(n):
            f0,f1=-1+2*i/n,-1+2*(i+1)/n;a,b=Q8(m,s,3.9),Q8(m,s,A1);k=rn.uniform(.93,1.05);ha,hb=HF(3.9),HF(A1)
            for t0,t1 in((0,.33),(.33,.66),(.66,1)):
                g=lambda f,t:tuple(p+(q_-p)*t for p,q_ in zip(a.P(f*ha,0),b.P(f*hb,0)));quad(m,[g(f0,t0),g(f1,t0),g(f1,t1),g(f0,t1)],(0,0,1),'terr',tuple(v*k*rn.uniform(.96,1.03) for v in lin('#c3a689')))
            D=(b.P(f0*hb,0)[0]-a.P(f0*ha,0)[0],b.P(f0*hb,0)[1]-a.P(f0*ha,0)[1]);l=math.hypot(*D);px,py=-D[1]/l*.075,D[0]/l*.075;p0,p1=a.P(f0*ha,0),b.P(f0*hb,0);quad(m,[(p0[0]-px,p0[1]-py,.004),(p0[0]+px,p0[1]+py,.004),(p1[0]+px,p1[1]+py,.004),(p1[0]-px,p1[1]-py,.004)],(0,0,1),'terr',DB)
        ring(m,s,9.1,9.35,.006,'terr',DB)
    # النافورة: درجات دائرية بقنوات فيروزية
    m.lathe(0,0,[(5.05,0),(5.05,.30),(4.98,.34),(4.72,.34),(4.70,.24)],56,'gran','#7a5a48');pr=[(4.70,'#2f7f88'),(4.42,'#a98a6c'),(3.62,'#2f7f88'),(3.40,'#a98a6c'),(2.66,'#2f7f88'),(2.46,'#a98a6c'),(1.78,'#2f7f88'),(1.60,'#a98a6c'),(.98,'#2f7f88'),(.82,'#a98a6c'),(0,'')]
    for (a,c),(b_,_) in zip(pr,pr[1:]):h=.22 if c=='#2f7f88' else .27;m.lathe(0,0,[(a,h),(b_,h)],56,'terr',c);m.lathe(0,0,[(b_,.22),(b_,.27)] if c=='#2f7f88' else [(b_,.27),(b_,.22)],56,'terr','#8a6a50')
    m.lathe(0,0,[(.34,.27),(.30,.42),(.20,.55),(.42,.80),(.46,.86),(.36,.86),(.10,.70),(0,.70)],8,'metal','#d8a430')
    for i in range(24):
        t=i*math.pi/12+.1;x,y=5.85*math.cos(t),5.85*math.sin(t)
        m.lathe(x,y,[(.15,0),(.15,.03),(.025,.05),(.025,.92),(.045,.94),(.045,.98),(0,1.0)],8,'metal','#d0d2d2');t2=t+math.pi/12;x2,y2=5.85*math.cos(t2),5.85*math.sin(t2);m.obj(curve([(x,y,.90),((x+x2)/2,(y+y2)/2,.66),(x2,y2,.90)],.022,4,True,1),'fabric','#9a1a22') if i%6 else None
    for i in range(8):t=(i+.5)*math.pi/4;plant(m,6.55*math.cos(t),6.55*math.sin(t),0,rn,1.05);r.S.append([round(6.55*math.cos(t),2),round(6.55*math.sin(t),2),.7,.7,0,1])
    for i in range(4):r.S.append([0,0,12.0,5.0,round(i*math.pi/4,4),1])
    for s,L,k,d in ES:
        if L==0:D=dirs(s);r.S.append([round(D[0]*d,2),round(D[1]*d,2),8.6,1.12,round(math.atan2(D[0],-D[1]),4),0])
    for L in range(NF):
        z=L*FH;zc=z+FH-.62
        for s in range(8):
            q=Q8(m,s,A1);h=HF(A1)
            if L:
                n=7;a,b=Q8(m,s,A0),q
                for i in range(n):
                    f0,f1=-1+2*i/n,-1+2*(i+1)/n;k=rn.uniform(.94,1.05);quad(m,[a.P(f0*HF(A0),z),a.P(f1*HF(A0),z),b.P(f1*h,z),b.P(f0*h,z)],(0,0,1),'terr',tuple(v*k for v in lin('#cbb9a0')))
                    if i:p0,p1=a.P(f0*HF(A0),0),b.P(f0*h,0);px,py=q.u[0]*.07,q.u[1]*.07;quad(m,[(p0[0]-px,p0[1]-py,z+.004),(p0[0]+px,p0[1]+py,z+.004),(p1[0]+px,p1[1]+py,z+.004),(p1[0]-px,p1[1]-py,z+.004)],(0,0,1),'terr',DB)
            # السقف المربّع بجسور فاتحة وإنارة غائرة
            ring(m,s,A0,A1,zc,'wall','#cfc8ba',-1);a,b=Q8(m,s,A0+.06),Q8(m,s,A1)
            for f in(-1,-.5,0,.5):
                p0,p1=a.P(f*HF(A0),0),b.P(f*h,0);D=(p1[0]-p0[0],p1[1]-p0[1]);l=math.hypot(*D);px,py=-D[1]/l*.15,D[0]/l*.15;B=[(p0[0]-px,p0[1]-py),(p0[0]+px,p0[1]+py),(p1[0]+px,p1[1]+py),(p1[0]-px,p1[1]-py)];zb=zc-.30;quad(m,[(*p,zb) for p in B],(0,0,-1),'wall',WH)
                for i,sn in((0,-1),(2,1)):p,p_=B[(i+1)%4],B[(i+2)%4];quad(m,[(*p,zb),(*p_,zb),(*p_,zc),(*p,zc)],(px*(1 if i==0 else -1),py*(1 if i==0 else -1),0),'wall',WH)
            for d in(11.4,13.2):
                q2=Q8(m,s,d);hh=HF(d);[quad(m,[Q8(m,s,d+e).P(-HF(d+e),za),Q8(m,s,d+e).P(HF(d+e),za),Q8(m,s,d+e).P(HF(d+e),zb_),Q8(m,s,d+e).P(-HF(d+e),zb_)],(q.n[0]*sn,q.n[1]*sn,0),'wall',WH) for e,sn,za,zb_ in((-.14,1,zc-.26,zc),(.14,-1,zc-.26,zc))];ring(m,s,d-.14,d+.14,zc-.26,'wall',WH,-1)
            for d in(10.45,12.3,14.1):
                for f in(-.75,-.25,.25,.75):x,y,_=Q8(m,s,d).P(f*HF(d),0);m.lathe(x,y,[(0,zc-.012),(.11,zc-.014),(.15,zc-.02)],8,'emis','#ffffff',g=(3.6,3.3,2.7))
                x,y,_=Q8(m,s,d).P(0,0);r.L.append((x,y,zc-.40,60,.5))
            # حافة الدور: جرانيت بني لامع وحاجز زجاج ودرابزين
            zt=z+FH;e=Q8(m,s,A0);g_=HF(A0);nq=5;e2=Q8(m,s,A0+.08);G=gaps.get((L+1,s),())
            for i in range(nq):f0,f1=-g_+2*g_*i/nq,-g_+2*g_*(i+1)/nq;rect(e,f0+.008,f1-.008,zt-1.0,zt,.0,'gran',tuple(v*rn.uniform(.94,1.06) for v in lin(GN)))
            rect(e,-g_,g_,zt-1.0,zt,-.012,'gran','#3a2a20');quad(m,[e.P(-g_,zt-1.0),e.P(g_,zt-1.0),e.P(g_,zt-1.0,-.30),e.P(-g_,zt-1.0,-.30)],(0,0,-1),'metal',ST);i_=Q8(m,s,A0+.30);quad(m,[i_.P(-HF(A0+.3),zc),i_.P(HF(A0+.3),zc),i_.P(HF(A0+.3),zt-1.0),i_.P(-HF(A0+.3),zt-1.0)],(-q.n[0],-q.n[1],0),'gran',GN)
            K=[(-g_+(3.9 if -1 in G else 0),g_-(3.9 if 1 in G else 0))]+([(g_-.62,g_)] if 1 in G else [])+([(-g_,-g_+.62)] if -1 in G else [])
            for a_,b_ in K:
                if b_-a_>.1:qb(e,a_,b_,zt,zt+.14,-.16,0,'gran',GN)
            # الطرف عند السلم مفتوح: +1 يعني سلمًا ينتهي عند أول الضلع
            lo,hi=-g_,g_
            if 1 in G:hi=g_-3.9
            if -1 in G:lo=-g_+3.9
            if L+1<=NF and hi-lo>.3:
                rect(e2,lo,hi,zt+.14,zt+1.02,0,'clear','#b9d8d0');m.obj(curve([e2.P(lo,zt+1.08),e2.P(hi,zt+1.08)],.040,1,False,2),'metal','#d6d8d8');n=max(1,round((hi-lo)/1.5))
                for i in range(n+1):u=lo+(hi-lo)*i/n;x,y,_=e2.P(u,0);m.cyl(x,y,zt+.14,zt+1.08,.022,.022,6,'metal',ST,False)
            for sd_,lo_,hi_ in((1,g_-.62,g_),(-1,-g_,-g_+.62)):
                if sd_ in G:rect(e2,lo_,hi_,zt+.14,zt+1.02,0,'clear','#b9d8d0');m.obj(curve([e2.P(lo_,zt+1.08),e2.P(hi_,zt+1.08)],.040,1,False,2),'metal','#d6d8d8')
            # الأعمدة
            t=(s+.5)*math.pi/4;R=10.55/math.cos(math.pi/8);x,y=R*math.cos(t),R*math.sin(t);m.lathe(x,y,[(.46,z),(.46,z+.22),(.36,z+.24),(.36,zc-.3)],14,'gran','#8d7767');[m.lathe(x,y,[(.365,z+a),(.38,z+a+.01),(.38,z+a+.07),(.365,z+a+.08)],14,'metal','#d8c090') for a in(.3,1.6,2.9)]
            if L==0:r.S.append([round(x,2),round(y,2),.8,.8,0,1])
            # المحلات
            rect(q,-h,h,z+3.78,zc,.0,'gran',GN)
            for u in(-h+.16,0,h-.16):qb(q,u-.17,u+.17,z,z+3.78,-.1,.13,'gran',GD2)
            if L==0 and s==6:
                for a_,b_ in((-h+.33,-1.9),(1.9,h-.33)):rect(q,a_,b_,z,z+3.78,0,'gran',GN);frame(q,(a_+b_)/2,1.0,1.7,2.1,GD,'art',.07)
                rect(q,-1.9,1.9,z,z+3.0,-.02,'emis','#dfeeff',(1.5,1.7,1.9));[q.bar(u,z,u,z+3.0,.08,.07,'metal',ST) for u in(-1.86,-.95,0,.95,1.86)];q.bar(-1.9,3.0,1.9,3.0,.14,.12,'metal',ST);q.bar(-1.9,2.3,1.9,2.3,.05,.06,'metal',ST);qb(q,-1.9,1.9,3.05,3.78,-.05,.10,'conc','#1f3a2c');P=[q.P(a_,b_,.115) for a_,b_ in((-1.5,3.12),(1.5,3.12),(1.5,3.68),(-1.5,3.68))];quad(m,P,(*q.n,0),'sign','#ffffff',[(.75,0),(1,0),(1,.25),(.75,.25)]);r.A.append((q.P(0,1.6,.3),q.n,3,2.4,160,(.85,.93,1)));continue
            for a_,b_ in((-h+.33,-.17),(.17,h-.33)):shop(r,q,a_,b_,z,rn.randrange(12),rn,[x for x in range(16) if x!=3][sg%15]);sg+=1
    for s,L in((0,0),(2,0),(4,0),(0,1),(4,1),(2,2),(6,2),(0,3),(4,3)):D=dirs(s);kiosk(r,D[0]*12.0,D[1]*12.0,L*FH,rn,math.pi/8);
    for x,y,L in r.kio:
        if L==0:r.S.append([x,y,2.5,2.5,0,1])
    for L in(1,2,3):
        for s in(1,3,5,7):x,y,_=Q8(m,s,10.6).P(0,0);plant(m,x,y,L*FH,rn,.8)
    # جدران الأركان، والقبة الزجاجية
    zt=NF*FH
    for s in range(8):
        a,b=Q8(m,s,A0),Q8(m,s,3.0);rect(a,-HF(A0),HF(A0),zt+.14,zt+1.6,0,'gran',GN);n=4;z0,z1=zt+1.6,zt+4.6
        for i in range(n):
            f0,f1=-1+2*i/n,-1+2*(i+1)/n;quad(m,[a.P(f0*HF(A0),z0),a.P(f1*HF(A0),z0),b.P(f1*HF(3),z1),b.P(f0*HF(3),z1)],(-dirs(s)[0]*.4,-dirs(s)[1]*.4,-1),'emis','#bcd8f0',None,(.62,.86,1.15));m.obj(curve([a.P(f0*HF(A0),z0,.05),b.P(f0*HF(3),z1,.05)],.07 if i==0 else .035,1,False,1),'metal','#e8e8e4')
        for t in(.33,.66):d=A0+(3-A0)*t;e=Q8(m,s,d);m.obj(curve([e.P(-HF(d),z0+(z1-z0)*t-.05),e.P(HF(d),z0+(z1-z0)*t-.05)],.04,1,False,1),'metal','#e8e8e4')
        c=Q8(m,s,3.0);quad(m,[c.P(-HF(3),z1),c.P(HF(3),z1),(0,0,z1)],(0,0,-1),'wall','#e6e2d8')
    r.A.append(((0,0,zt+1.4),(0,0,-1),12,12,5200,(.92,.96,1)));r.L.append((0,0,3.2,160,1.2))
    for i in range(8):
        a=i*math.pi/4;D=dirs(i);r.S.append([round(D[0]*(A1+.4),2),round(D[1]*(A1+.4),2),13.6,1.0,round(math.atan2(D[1],D[0])+math.pi/2,4),0])
    r.lamps=[(0,0,3.2,10)]+[(12*dirs(s)[0],12*dirs(s)[1],3.4,8) for s in range(8)];return r
if __name__=='__main__':
    fast='--fast' in sys.argv;t=time.time();r=mall();print(len(r.m.F),'وجهًا',round(time.time()-t),flush=True);d=cook(r,.85,24 if fast else 120,1.05);ci=MATS.index('clear');d['col'][d['mat']==ci]=(.62,.80,.76);P=packu(d);P['solids']=r.S;P['lamps']=[list(map(float,l)) for l in r.lamps];P['kio']=r.kio;print(len(d['co'])//3,'مثلثًا',round(time.time()-t),'ث')
    json.dump({'mall':P},open('../b6/t/lm_mall.json','w'),separators=(',',':'))
