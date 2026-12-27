from core import *
from kiosk import bb,pot,lantern
import random
W1,W2,W3='#5a3018','#7a4424','#3d2010';BR='#c29a45';BR2='#a87c2c'
def turned(m,x,y,z0,z1,r,c=W1,n=10):
    H=z1-z0;P=[(r*.7,z0),(r*.8,z0+H*.05),(r*.55,z0+H*.10),(r,z0+H*.22),(r*.95,z0+H*.40),(r*.55,z0+H*.52),(r*.9,z0+H*.58),(r*.55,z0+H*.64),(r*.9,z0+H*.80),(r*.75,z1)];m.lathe(x,y,P,n,'wood',c)
def cushion(m,x0,x1,y0,y1,z0,z1,c,b=.045):m.obj(bevbox(x0,x1,y0,y1,z0,z1,b=b,seg=3),'fabric',c)
def sadu(m,x0,x1,y,z0,z1,o=-.004,cols=('#6e1f1e','#e2d6bd','#1d1a18','#c8791f')):
    """شريط سدو على وجه المسند"""
    n=round((x1-x0)/.085);w=(x1-x0)/n;h=z1-z0
    for i in range(n):
        a=x0+i*w;q=lambda u,v:(a+u*w,y+o,z0+v*h)
        m.poly([q(.1,.32),q(.5,.12),q(.9,.32),q(.5,.52)],'fabric',cols[1]);m.poly([q(.3,.32),q(.5,.22),q(.7,.32),q(.5,.42)],'fabric',cols[2])
        m.poly([q(.05,.60),q(.95,.60),q(.5,.88)],'fabric',cols[3 if i%2 else 1])
    for v in(.03,.55,.93):m.poly([(x0,y+o*1.2,z0+v*h),(x1,y+o*1.2,z0+v*h),(x1,y+o*1.2,z0+(v+.035)*h),(x0,y+o*1.2,z0+(v+.035)*h)],'fabric',cols[2])
def bench():
    """كرسي الشريط الحجازي: مقعد حبال عالٍ بظهر مشغول ومساند سدو"""
    m=M();L=1.12;D=.31
    for x in(-L,0,L):
        turned(m,x,-D,0,.40,.034)
        turned(m,x,D,0,.40,.034)
        bb(m,(x-.026,x+.026,D-.02,D+.026,.40,1.02),'wood',W1,.008)
    for x in(-L,L):turned(m,x,-D,.40,.66,.026);bb(m,(x-.034,x+.034,-D-.05,D,.655,.69),'wood',W2,.012);bb(m,(x-.018,x+.018,-D,D,.10,.135),'wood',W1,.006)
    for y in(-D,D):bb(m,(-L,L,y-.024,y+.024,.345,.40),'wood',W2,.010)
    bb(m,(-L-.03,L+.03,D-.026,D+.032,.99,1.05),'wood',W2,.014);bb(m,(-L,L,D-.016,D+.02,.52,.55),'wood',W1,.006)
    for i in range(26):
        x=-L+.06+i*(2*L-.12)/25
        if abs(x)>.04:m.cyl(x,D+.002,.55,.99,.0085,.0085,6,'wood',W2,cap=False)
    # حبال المقعد
    for i in range(64):
        x=-L+.03+i*(2*L-.06)/63;m.poly([(x-.012,-D+.01,.397),(x+.012,-D+.01,.397),(x+.012,D-.01,.397),(x-.012,D-.01,.397)],'fabric','#c9ab74' if i%2 else '#b3925a')
    for k,c in((-.56,'#571c1b'),(.56,'#571c1b')):
        cushion(m,k-.53,k+.53,-D-.01,D-.05,.40,.455,c,.022);cushion(m,k-.50,k+.50,D-.16,D-.03,.46,.86,'#64211f',.045);sadu(m,k-.42,k+.42,D-.16,.53,.80)
    for k in(-1.03,0,1.03):cushion(m,k-.075,k+.075,-.17,.13,.455,.62,'#20211f',.05)
    return m
def glass_(m,x,y,z):
    m.lathe(x,y,[(.036,z),(.040,z+.004),(.012,z+.006)],12,'conc','#f3efe6');m.lathe(x,y,[(.015,z+.006),(.017,z+.02),(.012,z+.035),(.020,z+.062),(0.017,z+.0625)],10,'glass','#a8481a');m.lathe(x,y,[(0.017,z+.052),(0,z+.052)],10,'conc','#8a3410')
def table():
    m=M()
    for a in range(3):
        t=a*2.094+.3;m.obj(curve([(.24*math.cos(t),.24*math.sin(t),0),(.10*math.cos(t),.10*math.sin(t),.22),(.22*math.cos(t),.22*math.sin(t),.455)],.013,5,bres=2),'wood',W1)
    m.lathe(0,0,[(0,.455),(.30,.455),(.335,.475),(.345,.49),(.335,.488),(.30,.468),(0,.466)],32,'metal',BR)
    for r in(.10,.18,.26):m.lathe(0,0,[(r-.006,.4665),(r,.471),(r+.006,.4665)],28,'metal',BR2)
    # براد شاي وكاسات وتمر
    x,y,z=.02,.06,.468;m.lathe(x,y,[(.045,z),(.062,z+.03),(.066,z+.07),(.05,z+.11),(.03,z+.125),(.034,z+.13),(.02,z+.15),(.006,z+.155),(.010,z+.17),(0,z+.178)],18,'metal','#3a63a8')
    m.obj(curve([(x-.055,y,z+.045),(x-.10,y,z+.075),(x-.115,y,z+.12)],.010,5,bres=2),'metal','#3a63a8');m.obj(curve([(x+.055,y,z+.03),(x+.105,y,z+.05),(x+.105,y,z+.10),(x+.05,y,z+.105)],.007,5,bres=2),'metal','#2b2b2b')
    for a in(3.6,4.5,5.4,.4):glass_(m,.20*math.cos(a),.20*math.sin(a),z)
    m.lathe(-.17,.13,[(.03,z),(.065,z+.022),(.068,z+.026),(.05,z+.012),(0,z+.010)],16,'conc','#e9e3d6');rn=random.Random(2)
    for i in range(9):a=rn.random()*6.28;q=rn.random()*.04;m.lathe(-.17+q*math.cos(a),.13+q*math.sin(a),[(.008,z+.014),(.012,z+.022),(.006,z+.032),(0,z+.033)],6,'conc','#3c1c0c')
    return m
def shisha(v=0):
    m=M();G=['#1b5f6e','#7a1f2a','#2f6a35'][v];
    m.lathe(0,0,[(.085,0),(.098,.012),(.100,.05),(.092,.10),(.065,.155),(.038,.20),(.030,.25),(.036,.262)],22,'glass',G)
    for z,r in((.045,.1015),(.095,.0945)):m.lathe(0,0,[(r-.002,z-.006),(r+.002,z),(r-.002,z+.006)],22,'metal',BR)
    m.lathe(0,0,[(.040,.255),(.044,.27),(.026,.29),(.020,.33),(.034,.36),(.040,.385),(.030,.41),(.017,.44),(.017,.52),(.028,.545),(.034,.57),(.022,.595),(.014,.62),(.014,.70),(.022,.715),(.012,.735),(.012,.765)],16,'metal',BR)
    m.lathe(0,0,[(.012,.735),(.105,.742),(.118,.756),(.108,.752),(.012,.748)],24,'metal','#d8b566')
    m.lathe(0,0,[(.014,.765),(.020,.785),(.040,.815),(.046,.845),(.040,.845),(.036,.832),(0,.832)],16,'conc','#a24a26')
    m.lathe(0,0,[(.047,.846),(.049,.85),(0,.852)],16,'metal','#b9bcbf')
    for i,(x,y) in enumerate(((-.018,.006),(.016,-.014),(.012,.02))):m.obj(bevbox(x-.012,x+.012,y-.012,y+.012,.852,.872,b=.004),'emis','#35302c',(1.6,.38,.06))
    m.obj(curve([(.026,0,.37),(.055,0,.375),(.075,0,.39)],.011,4,bres=2),'metal',BR);return m
def nasba():
    """نصبة الشاي: دكة خشب بألواح مزخرفة، سماور وأباريق ورف شيش"""
    m=M();L=1.5
    bb(m,(-L,L,-.34,.34,.0,.96),'wood',W3,.02)
    for i in range(5):
        x=-L+.06+i*(2*L-.12)/5;w=(2*L-.12)/5-.04;bb(m,(x+.02,x+.02+w,-.365,-.33,.12,.86),'wood',W1,.012);bb(m,(x+.08,x-.04+w,-.38,-.35,.20,.78),'wood',W2,.012)
        for a in range(8):
            t=a*math.pi/4;cx,cz=x+.02+w/2,.49;m.poly([(cx,-.392,cz),(cx+.11*math.cos(t),-.383,cz+.13*math.sin(t)),(cx+.05*math.cos(t+.39),-.383,cz+.06*math.sin(t+.39))],'metal',BR)
    bb(m,(-L-.06,L+.06,-.42,.38,.96,1.01),'wood',W2,.014)
    # سماور نحاسي
    x,y,z=-.95,.02,1.01;m.lathe(x,y,[(.12,z),(.13,z+.02),(.07,z+.05),(.07,z+.09),(.15,z+.16),(.17,z+.30),(.165,z+.42),(.11,z+.50),(.06,z+.53),(.06,z+.60),(.075,z+.61),(.075,z+.64),(.02,z+.66),(0,z+.68)],24,'metal',BR)
    m.obj(curve([(x,y-.16,z+.20),(x,y-.24,z+.20),(x,y-.25,z+.15)],.013,4,bres=2),'metal',BR2)
    for s in(-1,1):m.obj(curve([(x+s*.16,y,z+.30),(x+s*.23,y,z+.36),(x+s*.16,y,z+.42)],.010,4,bres=2),'metal',BR2)
    for i,(x,c) in enumerate(((-.45,'#3a63a8'),(-.15,'#b03a2e'),(.12,'#e7e2d6'))):
        y=.08;m.lathe(x,y,[(.09,z),(.115,z+.04),(.115,z+.12),(.085,z+.19),(.055,z+.21),(.055,z+.225),(.02,z+.25),(.016,z+.275),(0,z+.285)],20,'metal',c);m.obj(curve([(x-.105,y,z+.08),(x-.175,y,z+.13),(x-.195,y,z+.20)],.015,5,bres=2),'metal',c);m.obj(curve([(x-.07,y,z+.20),(x,y,z+.33),(x+.07,y,z+.20)],.008,6,bres=2),'metal','#24211f')
    for i in range(14):glass_(m,.35+.085*(i%7),-.22+.10*(i//7),z)
    # رف خلفي عليه شيش جاهزة وعلب
    bb(m,(-L,L,.62,.94,0,.06),'wood',W1);
    for x in(-L+.03,0,L-.03):bb(m,(x-.03,x+.03,.62,.94,0,2.15),'wood',W1)
    for zz in(.62,1.30,1.98):bb(m,(-L,L,.62,.94,zz,zz+.035),'wood',W2)
    bb(m,(-L,L,.92,.95,.06,2.15),'wood',W3)
    for i in range(6):
        s=shisha(i%3);x=-L+.28+i*.49;m.add(s,Matrix.Translation((x,.76,.655))@Matrix.Scale(.74,4));
        for j in range(3):m.lathe(x-.12+j*.12,.76,[(.045,1.335),(.045,1.47),(.03,1.49),(.03,1.50),(.047,1.505),(.047,1.53),(0,1.535)],12,'metal',['#8c2f22','#d9a441','#2f6b61','#ece4d2'][(i*2+j)%4])
        m.add(shisha((i+1)%3),Matrix.Translation((x,.76,.06))@Matrix.Scale(.62,4))
    for x in(-1.0,0,1.0):lantern(m,x,-.1,2.30,.11)
    return m
def tent():
    """مظلة قماش مخططة على أعمدة خشب، ولمبات على الأطراف"""
    m=M();X,Y=3.6,2.3
    for x in(-X,0,X):
        for y in(-Y,Y):
            m.cyl(x,y,0,2.95 if y>0 else 2.55,.045,.04,10,'wood',W1);m.cyl(x,y,0,.10,.11,.09,12,'stone','#cdbf9f')
    zz=lambda x,y:2.55+(y+Y)/(2*Y)*.40-.16*math.sin(math.pi*((x+X)/X%1))*math.sin(math.pi*(y+Y)/(2*Y))-.05*math.sin(math.pi*((x+X)/X%1))
    nx,ny=48,10;C=['#68221f','#d6c9ae']
    for i in range(nx):
        for j in range(ny):
            a,b=-X-.15+(2*X+.3)*i/nx,-X-.15+(2*X+.3)*(i+1)/nx;c,d=-Y-.12+(2*Y+.24)*j/ny,-Y-.12+(2*Y+.24)*(j+1)/ny;m.poly([(p,q,zz(min(max(p,-X),X-.001),min(max(q,-Y),Y))) for p,q in((a,c),(b,c),(b,d),(a,d))],'fabric',C[(i//3)%2])
    for i in range(nx):
        a,b=-X-.15+(2*X+.3)*i/nx,-X-.15+(2*X+.3)*(i+1)/nx
        for s in(-1,1):
            y=s*(Y+.12);k=lambda x:zz(min(max(x,-X),X-.001),s*Y);dr=lambda x:.22+.05*abs(math.sin((x+X)*math.pi/.45));m.poly([(a,y,k(a)-dr(a)),(b,y,k(b)-dr(b)),(b,y,k(b)),(a,y,k(a))],'fabric',C[(i//3)%2])
    for s in(-1,1):
        for i in range(16):
            x=-X+.22+i*(2*X-.44)/15;zb=(2.95 if s>0 else 2.55)-.30-.06*math.sin(math.pi*(((x+X)/X)%1));m.lathe(x,s*(Y-.06),[(.012,zb+.05),(.03,zb+.02),(.034,zb-.012),(.02,zb-.04),(0,zb-.046)],8,'emis','#fff0cf',g=(2.6,1.7,.8))
    return m
def loft(m,S,mat,c,flip=False):
    for a,b in zip(S,S[1:]):
        for i in range(len(a)-1):
            q=[a[i],b[i],b[i+1],a[i+1]];m.poly(q[::-1] if flip else q,mat,c(i) if callable(c) else c)
def dhow():
    """سنبوك خشبي"""
    m=M();L=7.4;S=[];n=17;K=9
    for i in range(n):
        t=i/(n-1);x=-L+2*L*t;w=2.05*math.sin(math.pi*min(1,(t*.93+.07)**.80))**.72+.02;w=max(w,.05) if t<.97 else .04;sh=1.35+1.35*max(0,(t-.45)/.55)**2+.75*max(0,(.35-t)/.35)**2;ke=-.75+1.9*max(0,(t-.72)/.28)**1.6+.35*max(0,(.12-t)/.12)
        S.append([(x+(.9*max(0,(t-.7)/.3)*(k/K)),w*math.sin(math.pi/2*(k/K))**.75,ke+(sh-ke)*(1-math.cos(math.pi/2*k/K))**.85) for k in range(K+1)])
    cl=lambda i:['#7d2a20','#5b3a22','#6a4427','#5e3b22','#6f482a','#61402a','#6c472a','#2f6b74','#e9dfc6'][i%9]
    loft(m,S,'wood',cl,True);loft(m,[[(p[0],-p[1],p[2]) for p in s] for s in S],'wood',cl)
    I=[[(p[0],p[1]*.93,p[2]) for p in s] for s in S];top=[s[-1] for s in S]
    for s in(1,-1):
        for a,b in zip(top,top[1:]):
            q=[(a[0],s*a[1]*.94,a[2]+.04),(b[0],s*b[1]*.94,b[2]+.04),(b[0],s*b[1]*1.03,b[2]+.04),(a[0],s*a[1]*1.03,a[2]+.04)];m.poly(q if s>0 else q[::-1],'wood','#8a5a34')
            q=[(a[0],s*a[1]*.94,a[2]+.04),(b[0],s*b[1]*.94,b[2]+.04),(b[0],s*b[1]*.94,.75),(a[0],s*a[1]*.94,.75)];m.poly(q[::-1] if s>0 else q,'wood','#6d4a2e')
    for a,b in zip(top,top[1:]):m.poly([(a[0],-a[1]*.94,.80),(b[0],-b[1]*.94,.80),(b[0],b[1]*.94,.80),(a[0],a[1]*.94,.80)],'wood','#9a744c')
    bb(m,(-5.9,-3.4,-1.25,1.25,.8,2.75),'wood','#d9cba6',.03);bb(m,(-6.1,-3.2,-1.45,1.45,2.75,2.86),'wood','#2f6b74',.02)
    for x in(-5.5,-4.6,-3.9):
        for s in(-1,1):bb(m,(x-.22,x+.22,s*1.25-.02,s*1.25+.02,1.7,2.3),'glass','#22343a',.005)
    m.cyl(.9,0,.6,8.6,.13,.07,10,'wood','#6b4526');m.obj(curve([(-3.9,.1,4.1),(.9,.1,6.6),(5.8,.1,9.9)],.075,5,bres=2),'wood','#7a5230')
    for i in range(22):
        t=(i+.5)/22;x=-3.6+9.0*t;z=4.25+5.4*t+(.35*math.sin(t*3.1))*0;m.lathe(x,.1,[(.03,z-.28),(.17+.03*(i%2),z-.14),(.15,z+.06),(.03,z+.16)],8,'fabric','#e6dcc3')
    for p in((-6.6,1.7,1.6),(-6.6,-1.7,1.6),(6.9,0,3.0),(2.,1.9,1.5),(2.,-1.9,1.5)):m.obj(curve([(.9,0,8.4),p],.012,1,False,1),'wood','#3a3027')
    for i in range(5):bb(m,(1.8+(i%3)*.75,2.4+(i%3)*.75,-1.0+(i//3)*1.0,-.3+(i//3)*1.0,.8,1.3),'wood',['#a07a4e','#7e5c38','#8f8a7c'][i%3],.02)
    return m
def boat():
    m=M();L=3.3;S=[];n=11
    for i in range(n):
        t=i/(n-1);x=-L+2*L*t;w=.98*(1 if t<.5 else math.cos((t-.5)/.5*math.pi/2)**.62)+.01;sh=.72+.45*t**2.2;ke=-.28+.55*max(0,(t-.7)/.3)**2;S.append([(x,0,ke),(x,w*.62,ke+.10),(x,w*.80,ke+.24),(x,w*.96,sh*.62),(x,w,sh-.10),(x,w,sh)])
    cl=lambda i:['#e8e6df','#e8e6df','#e8e6df','#f1efe9','#1d6a8c'][i]
    loft(m,S,'conc',cl,True);loft(m,[[(p[0],-p[1],p[2]) for p in s] for s in S],'conc',cl)
    for a,b in zip(S,S[1:]):
        A,B=a[-1],b[-1]
        for s in(1,-1):
            q=[(A[0],s*A[1]*.88,A[2]+.02),(B[0],s*B[1]*.88,B[2]+.02),(B[0],s*B[1]*1.03,B[2]+.02),(A[0],s*A[1]*1.03,A[2]+.02)];m.poly(q if s>0 else q[::-1],'conc','#f4f2ec')
            q=[(A[0],s*A[1]*.88,A[2]+.02),(B[0],s*B[1]*.88,B[2]+.02),(B[0],s*B[1]*.80,.18),(A[0],s*A[1]*.80,.18)];m.poly(q[::-1] if s>0 else q,'conc','#cfd6d6')
        m.poly([(A[0],-A[1]*.8,.18),(B[0],-B[1]*.8,.18),(B[0],B[1]*.8,.18),(A[0],A[1]*.8,.18)],'conc','#b9c2c2')
    m.poly([(-L,-S[0][-1][1],.72),(-L,S[0][-1][1],.72),(-L,S[0][3][1],.4),(-L,0,-.28),(-L,-S[0][3][1],.4)][::-1],'conc','#e8e6df')
    for x in(-1.7,-.2,1.2):bb(m,(x-.16,x+.16,-.80,.80,.46,.51),'wood','#a9834f',.01)
    bb(m,(-L-.42,-L-.02,-.20,.20,.62,1.12),'metal','#20242a',.06);bb(m,(-L-.30,-L-.14,-.06,.06,-.45,.62),'metal','#30353c',.02);rn=random.Random(4)
    for i in range(16):a=rn.random()*6.28;q=rn.random()*.4;m.lathe(1.95+q*.6*math.cos(a),q*math.sin(a),[(.09,.18),(.12,.27),(.05,.36),(0,.37)],7,'fabric',rn.choice(['#2e7a5a','#2a6f8a','#d8c9a0']))
    return m
if __name__=='__main__':
    import time
    P={}
    for n,f,d,mx in(('bench',bench,.5,1.2),('table',table,.3,1),('shisha0',lambda:shisha(0),.25,1),('shisha1',lambda:shisha(1),.25,1),('shisha2',lambda:shisha(2),.25,1),('nasba',nasba,.6,1.2),('tent',tent,1.2,3),('dhow',dhow,1.5,3),('boat',boat,.8,2)):
        t=time.time();x=smooth(bake(f(),d,40,mx,n not in('dhow','boat')),42);P[n]=pack(x,0,(0,0),.40);print(n,len(x['co'])//3,round(time.time()-t,1),flush=True)
    json.dump(P,open('/home/claude/work/b5/t/lm_cafe.json','w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
