"""مركز الكورنيش التجاري من الداخل حسب صور فهد: الماسة المعلقة فوق الحوض، وثريا البوابة، والدرج المزدوج، والسقف المشبّك.
  python3 tools/work/lm/corn_in.py && python3 tools/pack.py lm_corn"""
import nasif_in as N;N.PAT+=['gran','terr','clear','sign','marb','crate','mesh'];N.MATS+=['gran','terr','clear','sign','marb','crate','mesh'];import sys
_p,_m=N.PAT[:],N.MATS[:];import mall as K;N.PAT[:]=_p;N.MATS[:]=_m;N.TINT+=['marb','crate','mesh'];N.BASE[:]=['marb','terr']
from mall import *
W,D,XV,HT,YG=11.0,18.5,5.2,10.9,-11.0;CM='#ddd2bd';BK='#1d1a19';MR='#5e2426'
TN=lambda k,c:tuple(v*k for v in lin(c))
def marble(q,u0,u1,z0,z1,o=0,cu=1.2,cz=1.05,c=CM,rn=random.Random(3)):
    nu,nz=max(1,round((u1-u0)/cu)),max(1,round((z1-z0)/cz))
    for i in range(nu):
        for j in range(nz):a,b=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu;e,f=z0+(z1-z0)*j/nz,z0+(z1-z0)*(j+1)/nz;rect(q,a+.004,b-.004,e+.004,f-.004,o,'marb',TN(rn.uniform(.90,1.04),c))
    rect(q,u0,u1,z0,z1,o-.01,'marb','#8a7e6a')
def pillar(r,x,y,w,d,z0,z1):
    for u,v,h in(((1,0),(0,-1),w),((-1,0),(0,1),w),((0,1),(1,0),d),((0,-1),(-1,0),d)):e=(d if v[0]==0 else w)/2;marble(Pl(r.m,(x+v[0]*e,y+v[1]*e,0),(-v[1],v[0]),v),-h/2,h/2,z0,z1,cu=.75,cz=1.0)
    r.S.append([x,y,w,d,0,0])
def counter(r,x0,x1,y0,y1,rn):
    """منصّة عرض زجاجية بإضاءة سماوية"""
    m=r.m;m.box(x0,x1,y0,y1,0,.50,'conc','#171719');m.box(x0+.01,x1-.01,y0+.01,y1-.01,.50,.56,'emis','#8fe8ff',(.5,1.5,1.9));m.box(x0+.03,x1-.03,y0+.03,y1-.03,.56,.60,'conc','#e6eef0')
    for a,b,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)):l=math.hypot(c-a,d-b);u=((c-a)/l,(d-b)/l);q=Pl(m,((a+c)/2,(b+d)/2,0),u,(u[1],-u[0]));rect(q,-l/2,l/2,.56,.96,0,'clear','#c4e4ea')
    m.box(x0-.02,x1+.02,y0-.02,y1+.02,.96,.99,'metal',ST);ln=x1-x0>y1-y0;n=int(max(x1-x0,y1-y0)/.19)
    for i in range(n):
        t=(i+.5)/n;x,y=(x0+(x1-x0)*t,(y0+y1)/2+rn.uniform(-.1,.1)) if ln else ((x0+x1)/2+rn.uniform(-.1,.1),y0+(y1-y0)*t);k=rn.randrange(3)
        if k==0:bottle_(m,x,y,.60,rn)
        elif k==1:m.box(x-.05,x+.05,y-.05,y+.05,.60,.60+rn.uniform(.06,.2),'fabric',rn.choice(['#c03a4a','#2a5a9a','#e8c050','#f0ece4','#2a2a2e','#3a8a7a']))
        else:m.lathe(x,y,[(.05,.60),(.06,.66),(.02,.70),(0,.71)],8,'metal',GD)
    r.S.append([round((x0+x1)/2,2),round((y0+y1)/2,2),round(x1-x0+.1,2),round(y1-y0+.1,2),0,1])
def corn():
    r=Room();m=r.m;rn=random.Random(31)
    # الأرضية: رخام فاتح وممر عنّابي بمعيّنات بيضاء متدرجة
    nx,ny=18,30
    def tile(x0,x1,y0,y1,z,c,mt='marb',k=.92):plan(m,x0+.004,x1-.004,y0+.004,y1-.004,z,mt,TN(rn.uniform(k,1.05),c))
    for L in(0,1):
        z=L*FH;y0=-D if L==0 else YG
        for s in(-1,1):
            a,b=(2.7,W) if L==0 else (XV,W);n=round((b-a)/1.2);k=round((D-y0)/1.2)
            for i in range(n):
                for j in range(k):x0,x1=sorted((s*(a+(b-a)*i/n),s*(a+(b-a)*(i+1)/n)));tile(x0,x1,y0+(D-y0)*j/k,y0+(D-y0)*(j+1)/k,z,'#e0d6c2' if (i+j)%7 else '#cbb994')
        plan(m,-W,W,y0,D,-.012,'marb','#8a7e6a') if L==0 else None
    for i in range(6):
        for j in range(41):x0=-2.7+.9*i;y=-D+j*.9;tile(x0,x0+.9,y,min(D,y+.9),0,MR,'terr',.88)
    y=-D+1.2
    while y<-2:
        for k,w in enumerate((.45,1.05,1.65,1.05,.45)):tile(-w,w,y+k*.40,y+k*.40+.40,.004,'#ece5d6')
        y+=2.9
    # الجسر والممر الشمالي في الدور الأول
    def slab(x0,x1,y0,y1):
        n,k=max(1,round((x1-x0)/1.2)),max(1,round((y1-y0)/1.2));[tile(x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n,y0+(y1-y0)*j/k,y0+(y1-y0)*(j+1)/k,FH,'#e0d6c2') for i in range(n) for j in range(k)]
    slab(-XV,XV,-3.1,-.7);slab(-XV,XV,16.7,D)
    # أسقف: مشبّك داكن تحت الأدوار، ونسيج ذهبي حول الدرج
    def crate(x0,x1,y0,y1,z,mt='crate',c='#b8b2ab',lights=True):
        plan(m,x0,x1,y0,y1,z,mt,c,up=-1)
        if not lights:return
        nx=max(1,round((x1-x0)/1.9));ny=max(1,round((y1-y0)/2.1))
        for i in range(nx):
            for j in range(ny):x,y=x0+(x1-x0)*(i+.5)/nx,y0+(y1-y0)*(j+.5)/ny;m.lathe(x,y,[(0,z-.02),(.10,z-.022),(.14,z-.035)],10,'emis','#ffffff',g=(3.6,3.3,2.7))
        for j in range(max(1,round((y1-y0)/4.2))):n=max(1,round((y1-y0)/4.2));r.L.append(((x0+x1)/2,y0+(y1-y0)*(j+.5)/n,z-.4,120,.6))
    zc=FH-.62
    for s in(-1,1):
        a,b=sorted((s*XV,s*W));crate(a,b,-D,8.6,zc);crate(a,b,8.6,D,zc,'mesh','#ecc67e');crate(a,b,YG,D,2*FH-.62)
    crate(-XV,XV,-3.1,-.7,zc);crate(-XV,XV,16.7,D,zc,'mesh','#ecc67e');crate(-XV,XV,-D,D,HT,'crate','#c4beb6',False)
    for y in np.arange(-16.5,18,3.0):
        for x in(-3.4,0,3.4):m.lathe(x,y,[(0,HT-.02),(.13,HT-.022),(.18,HT-.035)],10,'emis','#ffffff',g=(3.8,3.5,2.9))
    for y in(-15,-7.5,.5,11):r.L.append((0,y,HT-.6,420,.9))
    # حافة الدور الأول: شريط أسود وألواح رخام ودرابزين أسود
    def edge(q,u0,u1,gap=()):
        rect(q,u0,u1,zc-.02,FH,0,'conc',BK);n=max(1,round((u1-u0)/1.05));quad(m,[q.P(u0,zc-.02,0),q.P(u1,zc-.02,0),q.P(u1,zc-.02,-.22),q.P(u0,zc-.02,-.22)],(0,0,-1),'conc',BK);b=Pl(m,q.P(0,0,-.16),(-q.u[0],-q.u[1]),(-q.n[0],-q.n[1]));quad(m,[q.P(u0,FH+.006,0),q.P(u1,FH+.006,0),q.P(u1,FH+.006,-.16),q.P(u0,FH+.006,-.16)],(0,0,1),'conc',BK);quad(m,[q.P(u0,zc,-.22),q.P(u1,zc,-.22),q.P(u1,zc-.02,-.22),q.P(u0,zc-.02,-.22)],(-q.n[0],-q.n[1],0),'conc',BK)
        for i in range(n):
            a,c=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
            if any(g0<(a+c)/2<g1 for g0,g1 in gap):continue
            qb(q,a+.07,c-.07,FH+.06,FH+.84,-.12,-.04,'marb','#d9ceb8');qb(q,a-.04,a+.04,FH,FH+1.06,-.13,-.03,'conc',BK);qb(q,c-.04,c+.04,FH,FH+1.06,-.13,-.03,'conc',BK);qb(q,a,c,FH+1.02,FH+1.10,-.15,-.01,'wood','#8a5a34')
    for s in(-1,1):q=Pl(m,(s*XV,0,0),(0,s),(-s,0));lo,hi=sorted((s*YG,s*D));edge(q,lo,hi,((-3.1,-.7),(16.7,D)) if s>0 else ((.7,3.1),(-D,-16.7)))
    edge(Pl(m,(0,-3.1,0),(1,0),(0,-1)),-XV,XV,((-1.35,1.35),));edge(Pl(m,(0,-.7,0),(-1,0),(0,1)),-XV,XV);edge(Pl(m,(0,16.7,0),(1,0),(0,-1)),-XV,XV,((-3.6,-.75),(.75,3.6)))
    # جدران البوابة: رخام بشرائط سوداء رأسية من فوق المحلات إلى السقف
    for s in(-1,1):
        q=Pl(m,(s*XV,0,0),(0,s),(-s,0));lo,hi=sorted((s*-D,s*YG));marble(q,lo,hi,zc-.02,HT,0,1.5,1.7);[qb(q,u-.10,u+.10,zc-.02,HT,0,.09,'conc',BK) for u in np.linspace(lo+.1,hi-.1,6)];b=Pl(m,(s*(XV+.2),0,0),(0,-s),(s,0));rect(Pl(m,(s*W/1,0,0),(0,s),(-s,0)),lo,hi,FH,HT,0,'marb',CM);e=Pl(m,(s*(XV+W)/2,YG,0),(-1,0),(0,1));marble(e,-(W-XV)/2,(W-XV)/2,FH,2*FH-.6)
        # فوق الدور الأول
        q=Pl(m,(s*XV,0,0),(0,s),(-s,0));lo,hi=sorted((s*YG,s*D));marble(q,lo,hi,2*FH-.62,HT,0,1.5,1.2);[qb(q,u-.08,u+.08,2*FH-.62,HT,0,.08,'conc',BK) for u in np.arange(lo+.1,hi,3.0)];qb(q,lo,hi,2*FH-.72,2*FH-.55,-.2,.05,'conc',BK)
    # أعمدة رخام كبيرة
    for y in(-11.0,-4.5,8.9,15.6):
        for s in(-1,1):pillar(r,s*(XV+.10),y,.95,1.25,0,HT)
    # المحلات في الدورين
    G_=[x for x in range(16) if x!=3];sg=4
    for L in(0,1):
        y0=-D if L==0 else YG;n=6 if L==0 else 5;z=L*FH
        for s in(-1,1):
            q=Pl(m,(s*W,0,0),(0,-s),(-s,0));w=(D-y0)/n
            for i in range(n):
                a,b=sorted((-s*(y0+i*w),-s*(y0+(i+1)*w)));shop(r,q,a+.17,b-.17,z,rn.randrange(12),rn,G_[sg%15]);sg+=1;[qb(q,u-.17,u+.17,z,z+3.78,-.1,.13,'marb','#cfc2a8') for u in(a,b)]
            a,b=sorted((-s*y0,-s*D));rect(q,a,b,z+3.78,z+FH,0,'conc',BK)
    # الجدار الشمالي والجنوبي
    qn=Pl(m,(0,D,0),(1,0),(0,-1));marble(qn,-W,W,0,HT,0,1.4,1.3);[qb(qn,u-.10,u+.10,0,HT,0,.08,'conc',BK) for u in(-8,-4.6,-1.6,1.6,4.6,8)]
    qs=Pl(m,(0,-D,0),(-1,0),(0,1));marble(qs,-W,-2.0,0,HT,0,1.4,1.3);marble(qs,2.0,W,0,HT,0,1.4,1.3);marble(qs,-2.0,2.0,3.3,HT,0,1.0,1.2);rect(qs,-1.9,1.9,0,3.2,-.05,'emis','#e6f0ff',(1.5,1.65,1.85));qb(qs,-2.0,2.0,3.1,3.35,-.05,.12,'conc',BK)
    for u in np.linspace(-1.9,1.9,5):qs.bar(u,0,u,3.1,.09,.08,'metal','#6a5a3a')
    for i in range(12):qs.bar(-1.9+i*.33,3.1,-1.9+i*.33+.17,2.45,.03,.05,'metal',GD);qs.bar(-1.9+i*.33+.33,3.1,-1.9+i*.33+.17,2.45,.03,.05,'metal',GD)
    qs.bar(-1.9,2.42,1.9,2.42,.06,.07,'metal',GD);[qb(qs,u-.12,u+.12,3.3,HT,0,.08,'conc',BK) for u in(-2.1,2.1,-.7,.7)];r.A.append(((0,-D+.35,1.7),(0,1),3,2.4,170,(.85,.93,1)))
    # السلم المتحرك إلى الجسر، وعقد البوابة حوله
    for k,d in((1,.60),(-1,-.60)):esc(m,1,0,k,d,(0,-7.9),(1,0),4.80)
    r.S.append([0,-7.4,2.5,8.6,0,0])
    for s in(-1,1):
        P=[(s*1.35,0),(s*1.95,0),(s*1.95,2.7),(s*2.9,zc),(s*1.35,zc),(s*1.35,2.9)];Y0,Y1=-3.0,-.8
        for y,n_ in((Y0,-1),(Y1,1)):quad(m,[(a,y,b) for a,b in P[:3]+P[5:]],(0,n_,0),'marb',CM);quad(m,[(a,y,b) for a,b in(P[2],P[3],P[4],P[5])],(0,n_,0),'marb',CM)
        for (a,b),(c,d) in zip(P,P[1:]+P[:1]):quad(m,[(a,Y0,b),(c,Y0,d),(c,Y1,d),(a,Y1,b)],((d-b)*s,0,-(c-a)*s),'marb',CM)
        r.S.append([s*1.65,-1.9,.7,2.3,0,0])
    # الثريا: طبقات كريستال ذهبية فوق ممر البوابة
    cx,cy,cz=0,-14.2,5.6;m.cyl(cx,cy,cz+2.4,HT,.03,.03,6,'metal',GD,False)
    PR=[(0,-1.15),(.18,-1.05),(.36,-.94),(.55,-.80),(.77,-.63),(.98,-.45),(1.14,-.25),(1.30,-.05),(1.42,.10)]
    for k,((r0,z0),(r1,z1)) in enumerate(zip(PR,PR[1:])):
        for i in range(40):
            t0,t1=i*math.pi/20,(i+1)*math.pi/20;e=(1.0 if (i+k)%2 else .38)*rn.uniform(.75,1.2);Pn=[(cx+R_*math.cos(t),cy+R_*math.sin(t),cz+z_) for R_,z_,t in((r0,z0,t0),(r1,z1,t0),(r1,z1,t1),(r0,z0,t1))];quad(m,Pn if r0 else Pn[1:],(math.cos(t0),math.sin(t0),-1),'emis','#e8b860' if (i+k)%2 else '#8a5a20',None,(1.5*e,1.08*e,.46*e))
        if k%2:m.lathe(cx,cy,[(r1-.01,cz+z1-.03),(r1+.02,cz+z1),(r1-.01,cz+z1+.03)],40,'metal',GD)
    0;m.lathe(cx,cy,[(1.42,cz+.10),(1.47,cz+.13),(1.42,cz+.20),(1.0,cz+.24)],24,'metal',GD);m.lathe(cx,cy,[(1.0,cz+.24),(.80,cz+.75),(.72,cz+.95)],24,'emis','#ffe2a0',g=(1.35,1.0,.5));m.lathe(cx,cy,[(.72,cz+.95),(.80,cz+1.0),(.50,cz+1.08),(.34,cz+1.7),(.42,cz+1.76),(.10,cz+1.9),(.05,cz+2.4)],20,'metal',GD)
    for j,(R,z,n) in enumerate(((.62,-.76,22),(1.0,-.42,34),(1.32,-.03,44),(.90,.50,30))):
        for i in range(n):t=i*2*math.pi/n;a,b=cx+R*math.cos(t),cy+R*math.sin(t);m.lathe(a,b,[(0,cz+z-.12),(.028,cz+z-.05),(0,cz+z+.05)],4,'glass','#fff2d0',g=(.8,.65,.38))
    for i in range(18):
        t=i*math.pi/9;a,b=math.cos(t),math.sin(t);R=1.78;m.obj(curve([(cx+1.38*a,cy+1.38*b,cz+.15),(cx+1.62*a,cy+1.62*b,cz-.02),(cx+R*a,cy+R*b,cz+.16)],.018,3,True,1),'metal',GD);m.lathe(cx+R*a,cy+R*b,[(.03,cz+.16),(.035,cz+.24)],7,'metal',GD);m.lathe(cx+R*a,cy+R*b,[(.10,cz+.24),(.065,cz+.44)],9,'emis','#fff2d2',g=(2.8,2.2,1.25))
    r.L.append((cx,cy,cz-1.6,300,.7));r.L.append((cx,cy,cz+2.3,160,.6))
    # الماسة: إطار فراغي أبيض بأغشية شفافة، ورأسها فوق حوض الرخام
    gx,gy=0,4.6;zt,zw,zb=9.5,7.45,2.55;w0,w1,w2=1.05,3.35,.30;SQ=lambda w,z:[(gx-w,gy-w,z),(gx+w,gy-w,z),(gx+w,gy+w,z),(gx-w,gy+w,z)];WT='#eceef0'
    bar=lambda a,b,R=.035:m.obj(curve([a,b],R,1,False,0),'metal',WT);lp=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(3))
    def tri(A,B,C,D_,n):
        """وجه شبه منحرف مقسم إلى مثلثات: A-B سفلي، D-C علوي"""
        for j in range(n):
            t0,t1=j/n,(j+1)/n;a0,a1,b0,b1=lp(A,D_,t0),lp(A,D_,t1),lp(B,C,t0),lp(B,C,t1);k0,k1=n*0+j+1,j+2
            for i in range(k0+1):bar(lp(a0,b0,i/k0),lp(a1,b1,i/k1),.022);bar(lp(a0,b0,i/k0),lp(a1,b1,(i+1)/k1),.022)
            bar(a1,b1,.030)
    lo,mi,up=SQ(w2,zb),SQ(w1,zw),SQ(w0,zt)
    for i in range(4):
        j=(i+1)%4;tri(lo[i],lo[j],mi[j],mi[i],4);bar(lo[i],mi[i],.05);bar(mi[i],mi[j],.05);bar(mi[i],up[i],.05);bar(up[i],up[j],.045);bar(lo[i],lo[j],.04)
        for k in range(3):bar(lp(mi[i],mi[j],k/3),lp(up[i],up[j],k/3),.022);bar(lp(mi[i],mi[j],(k+1)/3),lp(up[i],up[j],k/3),.022)
        n_=((mi[i][0]+mi[j][0])/2-gx,(mi[i][1]+mi[j][1])/2-gy,-.6);sh=lambda p,c=.96:(gx+(p[0]-gx)*c,gy+(p[1]-gy)*c,p[2])
        quad(m,[sh(lo[i]),sh(lo[j]),sh(mi[j]),sh(mi[i])],n_,'clear','#eef2ff');quad(m,[sh(mi[i]),sh(mi[j]),sh(up[j]),sh(up[i])],(n_[0],n_[1],.6),'clear','#eef2ff');bar(up[i],(gx+(up[i][0]-gx)*2.6,gy+(up[i][1]-gy)*2.6,HT),.04);bar(mi[i],(gx+(-1 if i in(0,3) else 1)*XV,mi[i][1]+(-.6 if i<2 else .6),zw+.9),.035)
    m.box(gx-w0*.95,gx+w0*.95,gy-w0*.95,gy+w0*.95,zt-.05,zt,'conc','#dfe2e6');m.box(gx-.24,gx+.24,gy-.24,gy+.24,zb+.02,zb+.06,'emis','#8a7aff',(1.0,.8,3.2));m.lathe(gx,gy,[(0,zw-.6),(.30,zw-.5),(0,zw-.1)],8,'emis','#7a6aff',g=(.9,.6,3.0))
    r.A.append(((gx,gy,zw+.6),(0,0,-1),2,2,260,(.45,.40,1)))
    # الحوض
    x0,x1,y0,y1=-1.35,1.35,2.75,6.45
    for a,b,c,d in((x0,x1,y0,y0+.16),(x0,x1,y1-.16,y1),(x0,x0+.16,y0,y1),(x1-.16,x1,y0,y1)):m.box(a,b,c,d,0,.42,'marb','#d9d0be')
    plan(m,x0+.16,x1-.16,y0+.16,y1-.16,.20,'glass','#9ab8c8')
    for a,b,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)):l=math.hypot(c-a,d-b);u=((c-a)/l,(d-b)/l);q=Pl(m,((a+c)/2,(b+d)/2,0),u,(u[1],-u[0]));rect(q,-l/2,l/2,.42,1.05,0,'clear','#c8dcdc');q.bar(-l/2,1.07,l/2,1.07,.06,.05,'metal',ST);[q.bar(t,.4,t,1.07,.05,.05,'metal',ST) for t in(-l/2,0,l/2)]
    r.S.append([0,4.6,2.9,3.9,0,0])
    # منصّات العرض على جانبي الماسة وعند البوابة
    for s in(-1,1):
        for a,b in((1.0,4.3),(5.0,8.2)):x0,x1=sorted((s*3.05,s*3.85));counter(r,x0,x1,a,b,rn)
        x0,x1=sorted((s*6.6,s*7.5));counter(r,x0,x1,-15.5,-13.0,rn);x0,x1=sorted((s*6.8,s*7.6));counter(r,x0,x1,3.0,6.5,rn)
        for y in(1.4,7.8):x=s*3.45;m.box(x-.40,x+.40,y-.06,y+.06,.99,2.2,'conc','#141416');[quad(m,[(x-.33,y+e*.065,1.15),(x+.33,y+e*.065,1.15),(x+.33,y+e*.065,2.08),(x-.33,y+e*.065,2.08)],(0,e,0),'emis',c,None,g) for e,c,g in((-1,'#ff9ac0',(1.3,.5,.8)),(1,'#a0d8ff',(.5,1.0,1.4)))]
    # الدرج المزدوج: رخام وعنّابي، ودرابزين خشب بعرضتين، وجسر بني في الوسط
    n=26;e=7.0/n;rs=FH/n
    for s in(-1,1):
        x0,x1=sorted((s*.85,s*3.1))
        for i in range(n):
            y=9.7+i*e;z=(i+1)*rs;m.box(x0,x1,y,y+e+.02,z-.05,z,'marb','#e6ddcb');quad(m,[(x0,y+.02,z-rs),(x1,y+.02,z-rs),(x1,y+.02,z-.05),(x0,y+.02,z-.05)],(0,-1,0),'terr','#7a3530')
        for x,d in((x0,-1),(x1,1)):quad(m,[(x,9.7,0),(x,16.7,FH-.02),(x,16.7,FH-.35),(x,10.4,0)],(d,0,0),'marb','#cbbda2')
        quad(m,[(x0,10.4,0),(x1,10.4,0),(x1,16.7,FH-.36),(x0,16.7,FH-.36)],(0,1,-1),'marb','#b9ab90')
        for x in(x0+.05,x1-.05):
            for h in(.55,.95):m.obj(curve([(x,9.45,h),(x,9.7,h),(x,16.7,FH+h),(x,17.0,FH+h)],.05,1,False,2),'wood','#a8642e')
            for i in range(0,n+1,3):y=9.7+i*e;z=i*rs;m.cyl(x,y,z,z+.95,.022,.022,6,'metal',ST,False)
        r.S.append([round((x0+x1)/2,2),13.3,2.35,7.2,0,0])
    quad(m,[(-.55,9.9,3.1),(.55,9.9,3.1),(.55,16.7,FH-.05),(-.55,16.7,FH-.05)],(0,0,-1),'metal','#5a4a44');m.box(-.55,.55,9.6,10.0,2.6,3.5,'metal','#5a4a44');[quad(m,[(x,9.9,3.1),(x,16.7,FH-.05),(x,16.7,FH+.5),(x,9.9,3.5)],(x,0,0),'metal','#4a3c38') for x in(-.55,.55)];m.box(-.42,.42,9.9,10.5,0,2.0,'conc','#e4e2dc');m.box(-.44,.44,9.88,10.52,0,.45,'conc','#4a4644');m.box(-.28,.28,9.88,9.9,.85,1.6,'conc','#5a5a5c');r.S.append([0,10.2,.95,.8,0,0])
    for y in(-16.6,15.0):
        for s in(-1,1):plant(m,s*4.2,y,0,rn,1.0);r.S.append([s*4.2,y,.7,.7,0,1])
    for s in(-1,1):
        for y in(-6.0,12.5):x=s*6.6;m.box(x-.25,x+.25,y-.9,y+.9,.38,.45,'wood','#8a5a34');[m.box(x-.2,x+.2,y+a-.05,y+a+.05,0,.38,'metal',BK) for a in(-.7,.7)];r.S.append([x,y,.55,1.85,0,1])
    r.lamps=[(0,-14,3.4,9),(0,-4,3.4,7),(0,4.6,3,8),(0,12,3,7)]+[(s*8,y,3.2,8) for s in(-1,1) for y in(-14,-6,2,10,16)];return r
if __name__=='__main__':
    fast='--fast' in sys.argv;t=time.time();r=corn();print(len(r.m.F),'وجهًا',flush=True);d=cook(r,.8,24 if fast else 120,.88);ci=MATS.index('clear');d['col'][d['mat']==ci]=(.70,.80,.86);P=packu(d);P['solids']=r.S;P['lamps']=[list(map(float,l)) for l in r.lamps];print(len(d['co'])//3,'مثلثًا',round(time.time()-t),'ث');json.dump({'corn':P},open('../b6/t/lm_corn.json','w'),separators=(',',':'))
