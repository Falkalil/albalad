from core import *
from kiosk import Pl,heap
import random
Y='#f2c21a';K='#15140f';GD='#d9a733';SV='#c9ced2'
def cup(m,x,y,z,h,c=GD,ears=True):
    m.box(x-h*.20,x+h*.20,y-h*.20,y+h*.20,z,z+h*.14,'wood','#1c1410');m.lathe(x,y,[(h*.13,z+h*.14),(h*.11,z+h*.19),(h*.035,z+h*.28),(h*.05,z+h*.40),(h*.15,z+h*.50),(h*.21,z+h*.72),(h*.24,z+h),(h*.20,z+h),(h*.15,z+h*.62)],16,'metal',c)
    if ears:
        for s_ in(-1,1):m.obj(curve([(x+s_*h*.20,y,z+h*.92),(x+s_*h*.34,y,z+h*.86),(x+s_*h*.30,y,z+h*.66),(x+s_*h*.16,y,z+h*.55)],h*.018,4,bres=1),'metal',c)
def ball(m,x,y,z,r,c1='#f4f4f0',c2=K):
    n,k=14,8
    for j in range(k):
        for i in range(n):
            a,b=math.pi*j/k,math.pi*(j+1)/k;u,v=2*math.pi*i/n,2*math.pi*(i+1)/n;p=lambda t,w:(x+r*math.sin(t)*math.cos(w),y+r*math.sin(t)*math.sin(w),z-r*math.cos(t));Q=[p(a,u),p(a,v),p(b,v),p(b,u)]
            if j==0:Q=Q[1:]
            if j==k-1:Q=Q[:3]
            m.poly(Q,'conc',c2 if (i*3+j*5)%7<2 and 0<j<k-1 else c1)
def shirt(m,x,y,z,s,n,stripes=True,num=False):
    """قميص مخطط معلّق: لوح منتفخ قليلًا"""
    U=[-.5,-.30,-.14,.14,.30,.5];N=14
    def out(u):  # حدود القميص z لكل u
        a=abs(u)
        top=.46 if a<.14 else .5-(a-.14)*.22;bot=-.5 if a<.30 else .22-(a-.30)*.55
        return bot,top
    for i in range(N):
        a,b=-.5+i/N,-.5+(i+1)/N;c=Y if (i//1)%2 else K;b0,t0=out(a+1e-4);b1,t1=out(b-1e-4)
        o=lambda u:.05*s*(1-(u*2)**2)
        for d,flip in((-1,False),(1,True)):
            P=[(x+a*s,y+d*o(a)*.6,z+b0*s),(x+b*s,y+d*o(b)*.6,z+b1*s),(x+b*s,y+d*o(b)*.6,z+t1*s),(x+a*s,y+d*o(a)*.6,z+t0*s)];m.poly(P[::-1] if flip else P,'fabric',c)
    m.obj(curve([(x-.2*s,y,z+.47*s),(x,y,z+.56*s),(x+.2*s,y,z+.47*s)],.006,3,bres=1),'metal','#3a3a3a')
def frame(q,u,z,w,h,r,kind=0):
    """إطار صورة: رسم مبسّط لملعب أو كرة، بلا صور أشخاص"""
    q.bar(u-w/2,z,u+w/2,z,h,.018,'wood','#2a1a10');q.bar(u-w/2+.02,z,u+w/2-.02,z,h-.04,.020,'conc','#efe9da')
    if kind==0:
        q.bar(u-w/2+.035,z,u+w/2-.035,z,h-.07,.021,'conc','#4c7a3a')
        for a in((u,z-h/2+.04,u,z+h/2-.04),(u-w/2+.04,z,u-w/2+.04,z)):q.bar(*a,.006,.022,'conc','#f0f0ea')
        N=12
        for i in range(N):t=i*2*math.pi/N;t2=(i+1)*2*math.pi/N;k=min(w,h)*.16;q.bar(u+k*math.cos(t),z+k*math.sin(t),u+k*math.cos(t2),z+k*math.sin(t2),.006,.022,'conc','#f0f0ea')
    elif kind==1:
        n=6
        for i in range(n):q.bar(u-w/2+.035+(w-.07)*(i+.5)/n,z-h/2+.035,u-w/2+.035+(w-.07)*(i+.5)/n,z+h/2-.035,(w-.07)/n,.021,'fabric',Y if i%2 else K)
    else:
        for i in range(5):q.bar(u-w/2+.05,z+h/2-.07-i*h*.14,u+w/2-.05-(i%3)*.03,z+h/2-.07-i*h*.14,.012,.022,'conc','#4a4438')
def case(m,x0,x1,y0,y1,zs,H):
    m.box(x0,x1,y1-.02,y1,0,H,'wood','#1d1511');m.box(x0,x1,y0,y1,0,.10,'wood','#1d1511');m.box(x0,x1,y0,y1,H-.05,H,'wood','#1d1511')
    for x in(x0,x1-.03):
        for y in(y0,y1-.03):m.box(x,x+.03,y,y+.03,.1,H,'metal','#2a2a2a')
    for z in zs:m.box(x0+.02,x1-.02,y0+.02,y1-.02,z,z+.02,'metal',K if z!=zs[len(zs)//2] else Y)
    for x in(x0+.035,x1-.055):m.box(x,x+.015,y1-.06,y1-.04,.15,H-.08,'emis','#eaf4ff',g=(1.7,1.9,2.1))
    m.box(x0+.03,x1-.03,y0+.03,y0+.05,H-.075,H-.055,'emis','#fff4d8',g=(2.6,2.2,1.5))
def stuff(m,x0,x1,y,z,h,r):
    x=x0+.10
    while x<x1-.08:
        k=r.randrange(8);w=.12
        if k==0:cup(m,x+.03,y,z,min(h*.85,.30),r.choice([GD,SV,GD]));w=.20
        elif k==1:ball(m,x+.05,y,z+.09,.085);w=.21
        elif k==2:m.lathe(x,y,[(.036,z),(.038,z+.09),(.032,z+.09)],12,'conc',r.choice([Y,K,'#f3f1ea']));m.obj(curve([(x+.037,y,z+.07),(x+.065,y,z+.05),(x+.037,y,z+.02)],.006,3,bres=1),'conc',K)
        elif k==3:
            m.cyl(x,y+.05,z,z+.02,.02,.02,6,'metal',K);q=Pl(m,(x,y+.04),(1,0),(0,-1));q.bar(-.05,z+.02,-.05,z+.02,.01,.01,'metal',K);m.poly([(x+.055*math.cos(-t*math.pi/8),y+.03,z+.08+.055*math.sin(-t*math.pi/8)) for t in range(16)][::-1],'metal',r.choice([GD,SV]));m.box(x-.012,x+.012,y+.031,y+.036,z+.12,z+.20,'fabric',Y)
        elif k==4:m.box(x-.05,x+.05,y-.02,y+.05,z,z+.16,'wood','#26170f');m.box(x-.04,x+.04,y-.024,y-.02,z+.02,z+.14,'metal',GD);w=.15
        elif k==5:
            for i in range(5):m.box(x-.06+i*.024,x-.06+(i+1)*.024,y-.03,y+.05,z,z+.05+.02*(i%2),'fabric',Y if i%2 else K)
            w=.16
        elif k==6:m.lathe(x,y,[(.035,z),(.035,z+.17),(.02,z+.19),(.02,z+.22),(0,z+.22)],12,'metal',r.choice([Y,K]))
        else:
            for i in range(4):m.box(x-.055,x+.055,y-.04,y+.04,z+i*.018,z+i*.018+.016,'conc',[Y,K,'#efe9da',Y][i])
            w=.15
        x+=w
def museum():
    """غرفة عرض 5.6 وعمق 6.4 وارتفاع 3.35، بابها على y=0 نحو -y"""
    m=M();r=random.Random(28);W,D,H=2.8,6.4,3.35;o=1.45;OH=2.95
    t='#6a4a36'
    m.poly([(-W,0,.05),(W,0,.05),(W,D,.05),(-W,D,.05)],'trav','#8d8274')
    m.poly([(-W,D,H),(W,D,H),(W,.0,H),(-W,.0,H)],'plas','#e9e2d2')
    m.poly([(-W,D,0),(W,D,0),(W,D,H),(-W,D,H)][::-1] if False else [(W,D,0),(-W,D,0),(-W,D,H),(W,D,H)][::-1],'plas',t);
    m.poly([(-W,0,0),(-W,D,0),(-W,D,H),(-W,0,H)],'plas',t);m.poly([(W,D,0),(W,0,0),(W,0,H),(W,D,H)],'plas',t)
    # الوجه الداخلي لجدار الواجهة، والفتحة وإطارها
    for a,b,c,d in((-W,-o,0,H),(o,W,0,H),(-o,o,OH,H)):m.poly([(b,.42,c),(a,.42,c),(a,.42,d),(b,.42,d)],'plas',t)
    for s_ in(-1,1):m.obj(bevbox(min(s_*o,s_*(o+.0)) - (.14 if s_>0 else 0),max(s_*o,s_*o)+(.14 if s_<0 else 0),-.10,.44,0,OH,b=.02),'wood','#3a2016')
    m.obj(bevbox(-o,o,-.10,.44,OH-.16,OH,b=.02),'wood','#3a2016');m.box(-o,o,-.12,.44,0,.05,'stone','#b8ab94')
    for s_ in(-1,1):  # ضلفتان مفتوحتان
        m.obj(bevbox(s_*1.30-.03,s_*1.30+.03,.45,1.55,.06,2.75,b=.01),'wood','#4a2a1c')
        for i in range(3):m.obj(bevbox(s_*1.30-.045,s_*1.30+.045,.55,1.45,.2+i*.85,.9+i*.85,b=.015),'wood','#5d3826')
    # الخزانة الكبرى في الصدر كما في الصورة
    zs=[.55,.98,1.42,1.90];
    for a,b in((-2.45,-1.25),(-1.25,1.25),(1.25,2.45)):
        case(m,a,b,D-.55,D-.03,zs,2.36)
        for z in[.10]+zs:stuff(m,a+.05,b-.05,D-.30,z+.02,.40,r)
    x=-2.3
    for i in range(13):
        x=-2.25+i*.375
        if i%4==0:ball(m,x,D-.30,2.36+.13,.13,*(('#f4f4f0',K) if i%8 else (Y,K)))
        elif i%4==2:cup(m,x,D-.30,2.36,.46 if i!=6 else .62,GD if i%3 else SV)
        else:cup(m,x,D-.30,2.36,.30,GD)
    # قمصان معلقة على الجدارين، وإطارات، وأوشحة
    L=Pl(m,(-W,D/2),(0,1),(1,0));R=Pl(m,(W,D/2),(0,-1),(-1,0))
    for q,s_ in((L,1),(R,-1)):
        n=0
        for j,z in enumerate((2.95,2.48,2.01)):
            for i in range(9):
                u=-2.05+i*.50
                if (j==2 and i%3==1):continue
                frame(q,u*s_ if s_>0 else u,z,.36,.40,r,(i+j)%3)
        q.bar(-2.3,3.22,2.3,3.22,.10,.012,'fabric',Y);q.bar(-2.3,3.22,2.3,3.22,.035,.014,'fabric',K)
    for s_ in(-1,1):   # خزائن زجاجية منخفضة للميداليات والأسطوانة
        x=s_*2.42;m.box(x-.32,x+.32,1.9,4.9,0,.78,'wood','#241812')
        for i in range(5):m.box(x-s_*.325-.004,x-s_*.325+.004,2.0+i*.58,2.5+i*.58,.10,.70,'wood',Y if i%2 else '#37251b')
        m.box(x-.30,x+.30,1.93,4.87,.78,.80,'fabric','#0f0e0b')
        for a in((x-.32,x-.30),(x+.30,x+.32)):m.box(*a,1.9,4.9,.78,1.02,'metal','#8d8f90',skip='')if a[0]*s_>x*s_ else m.box(*a,1.9,4.9,1.0,1.02,'metal','#8d8f90')
        m.box(x-.30,x+.30,1.90,1.92,1.0,1.02,'metal','#8d8f90');m.box(x-.30,x+.30,4.88,4.90,1.0,1.02,'metal','#8d8f90')
        for i in range(13):
            y=2.08+i*.22
            if s_<0 and i in(5,6):continue
            m.lathe(x+.02,y,[(.055,.80),(.055,.812),(.045,.816),(0,.816)],16,'metal',r.choice([GD,GD,SV,'#a8713a']));m.box(x+.07,x+.24,y-.018,y+.018,.801,.806,'fabric',Y if i%2 else '#1e5a34')
        if s_<0:m.lathe(x,3.30,[(.155,.80),(.155,.808),(.05,.809)],36,'metal','#0d0d0d');m.lathe(x,3.30,[(.052,.8085),(.052,.811),(0,.811)],20,'conc',Y)
    for i,(x,y) in enumerate(((-.62,5.05),(.62,5.05))):   # مانيكان بقميص
        m.lathe(x,y,[(.17,0),(.17,.03),(.02,.05),(.02,.95)],14,'metal','#2a2a2a');shirt(m,x,y,1.28,.66,5);m.lathe(x,y,[(.05,1.60),(.055,1.68),(0,1.72)],10,'conc','#d8c8ae')
    # شاشة بخطوط النادي وراية في السقف
    for i in range(7):
        y=1.0+i*.72;m.obj(curve([(-W,y,H-.06),(0,y,H-.34),(W,y,H-.06)],.004,6,bres=0),'conc','#d8d0c0')
        for k in range(18):
            u=(k+.5)/18;x=-W+2*W*u;z=H-.06-.28*(1-(2*u-1)**2);m.poly([(x-.07,y,z),(x+.07,y,z),(x,y,z-.17)],'fabric',Y if k%2 else K);m.poly([(x-.07,y+.002,z),(x,y+.002,z-.17),(x+.07,y+.002,z)],'fabric',Y if k%2 else K)
    for y in(1.6,3.2,4.8):
        for x in(-1.2,1.2):m.cyl(x,y,H-.10,H,.06,.06,12,'metal','#1a1a1a');m.poly([(x+.05*math.cos(-t*math.pi/5),y+.05*math.sin(-t*math.pi/5),H-.102) for t in range(10)],'emis','#fff0cc',g=(4,3.3,2.2))
    # الواجهة: لوحة وعلمان وفانوسان
    m.obj(bevbox(-1.75,1.75,-.20,-.06,3.02,3.72,b=.02),'wood','#0f0e0b');q=Pl(m,(0,-.20),(1,0),(0,-1));q.frame(-1.70,1.70,3.07,3.67,.03,.012,'metal',GD)
    for s_ in(-1,1):
        x=s_*1.95;m.obj(curve([(x,-.02,3.0),(x,-.75,3.55)],.016,1,bez=False,bres=1),'metal','#3a3a3a')
        N=8
        for i in range(N):a,b=.12+.60*i/N,.12+.60*(i+1)/N;f=lambda t:(x+.02*math.sin(t*14),-.02-t*1.0,3.0+t*.75);A,B=f(a),f(b);c=Y if i%2 else K;m.poly([(A[0],A[1],A[2]-.95),(B[0],B[1],B[2]-.95),B,A],'fabric',c);m.poly([(A[0]+.004,A[1],A[2]-.95),(A[0]+.004,A[1],A[2]),(B[0]+.004,B[1],B[2]),(B[0]+.004,B[1],B[2]-.95)],'fabric',c)
    return m
