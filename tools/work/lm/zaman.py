"""دواب جدة زمان وأغراضها: الحمار وعربة الماء والسقّا والماعز والمرجيحة والبسطات وزاوية الجيلاني وسيارة الأربعينات. بلا Blender، بأدوات camel.py. الرأس نحو +x وz أعلى.
  python3 tools/work/lm/zaman.py [قطعة…] && python3 tools/pack.py lm_zaman"""
from camel import *
import camel as K_
def grayhair(P,N,base,belly,n0=.10):n=noise(P,4)*.5+noise(P,14)*.35+noise(P*[1,1,.4],50)*.3;c=np.tile(lin(base),(len(P),1))*(1+n0*2*n)[:,None];return mx(c,lin(belly),np.clip(sst(.1,-.7,N[:,2]),0,1)*.8)
# ---- الحمار: ارتفاع الكتف 1.08 م
def dk_torso(p):
    q=ab(p);d=sm(ell(p,(.10,0,.80),(.40,.205,.235)),ell(p,(.40,0,.82),(.20,.165,.235)),ell(p,(-.34,0,.845),(.25,.185,.215)),k=.08);return sm(d,ell(q,(.40,.10,.76),(.11,.07,.19)),ell(q,(-.40,.095,.80),(.15,.080,.20)),k=.05)
def dk_neck(p):return sm(cone(p,(.50,0,.90),(.70,0,1.10),.155,.105,.62),cone(p,(.70,0,1.10),(.83,0,1.255),.105,.082,.68),k=.05)
def dk_head(p):
    q=ab(p);d=sm(ell(p,(.875,0,1.285),(.120,.076,.092),.5),cone(p,(.92,0,1.245),(1.095,0,1.055),.074,.050,.82),k=.05);d=sm(d,ell(p,(1.115,0,1.035),(.056,.046,.052),.6),k=.03);d=sm(d,ell(q,(.945,.054,1.275),(.036,.018,.018),.6),k=.02)
    d=cut(d,ell(q,(1.140,.026,1.050),(.012,.008,.014),.4),.006);e=cone(q,(.825,.040,1.335),(.790,.088,1.450),.026,.036,1);e=sm(e,cone(q,(.790,.088,1.450),(.765,.108,1.575),.036,.010),k=.02);e=cut(e,cone(q,(.835,.082,1.40),(.800,.115,1.545),.013,.008),.008);return sm(d,e,k=.02)
def dk_mane(p):
    s=np.array([.55,1.33-.10]);x,z=p[...,0],p[...,2];t=np.clip(((x-.50)*.30+(z-1.02)*.36)/(.30**2+.36**2),0,1);cx,cz=.50+.30*t,1.02+.36*t;return np.maximum(np.hypot(x-cx,z-cz)-.052-.010*np.sin(t*70),np.abs(p[...,1])-.016)
def dk(p):d=sm(dk_torso(p),dk_neck(p),k=.07);d=sm(d,dk_head(p),k=.03);return np.minimum(d,dk_mane(p))-.0015*noise(p,30)
def dkcol(P,N):
    c=grayhair(P,N,'#b9b2a6','#e6e0d4');x,y,z=P.T;c=mx(c,lin('#4a4038'),(dk_mane(P)<.004)*.85);hd=sst(.80,.90,x)*sst(.95,1.0,z);c=mx(c,lin('#e9e2d6'),hd*sst(1.03,1.07,x)*.9);c=mx(c,lin('#3a322c'),sst(.020,.008,np.hypot(x-1.142,z-1.050))*(x>1.1));c=mx(c,lin('#f0eadf'),sst(.055,.030,np.hypot(x-.95,z-1.272))*hd*.7);c=mx(c,lin('#4c423a'),sst(1.50,1.56,z)*.8)
    # الخط الداكن على الظهر والكتف
    c=mx(c,lin('#5b5048'),sst(.026,.012,np.abs(y))*sst(.98,1.02,z)*(x<.6)*.8);return mx(c,lin('#6a5d53'),sst(.022,.010,np.abs(x-.44))*sst(.80,.95,z)*(x<.6)*.6)
def deye(m,at,r=.0165):
    for s in(-1,1):m.add('glass',*ball((at[0],s*at[1],at[2]),r,2),lin('#140b06'),far=0)
def quad(m,f,lo,hi,h,n,col,mat='plas'):(a,b,N),(a2,b2,N2)=surf(f,lo,hi,h,n);m.add(mat,a,b,N,col(a,N),far=(a2,b2,N2,col(a2,N2)))
def dbody():
    m=Mo();quad(m,dk,(-.68,-.26,.50),(1.22,.26,1.64),.0115,(4200,700),dkcol);m.add('plas',*tube([(-.56,0,.92),(-.62,0,.82),(-.64,0,.62),(-.64,0,.50)],[.020,.016,.013,.012],6),lin('#a79f92'));m.add('plas',*tube([(-.64,0,.52),(-.645,.005,.42),(-.64,0,.33)],[.014,.026,.010],6),lin('#4a4038'));deye(m,(.958,.0605,1.268))
    lth=lin('#4b2d1a')
    for c,n in(((1.055,0,1.095),(1,0,-1.05)),((.865,0,1.235),(1,0,.35))):m.add('fabric',*tube(ring(dk,c,n,.004),.008,5,True),lth,far=0)
    for s in(-1,1):m.add('fabric',*tube([(1.05,s*.060,1.10),(.96,s*.078,1.18),(.87,s*.080,1.245)],.006,5),lth,far=0);m.add('fabric',*tube([(1.05,s*.060,1.08),(.92,s*.14,1.02),(.62,s*.18,1.02),(.20,s*.16,1.12)],.006,5),lin('#b79f72'),far=0)
    return m.pack()
def ringw(c):
    P=[]
    for t in np.arange(26)*2*np.pi/26:
        e=np.array([0,np.cos(t),np.sin(t)]);r=np.linspace(.05,.4,300);v=dk_torso(np.array(c)+e*r[:,None]);P.append(np.array(c)+e*(r[np.flatnonzero(v>0)[0]]+.010))
    return np.array(P)
def harness(m):
    """طوق وسرج جر"""
    c=lin('#5a3520');n=22;a=np.arange(n)*2*np.pi/n;P=np.stack([.565+.05*np.sin(a),np.cos(a)*.185,.94+np.sin(a)*.215],1);m.add('fabric',*tube(P,.040,8,True),c);m.add('fabric',*tube(ringw((.10,0,.80)),.020,6,True),lin('#3c2415'));m.add('fabric',*ball((.10,0,1.045),.06,2),c)
def boxm(c,s,R=None):
    t=trimesh.creation.box(s);V=np.asarray(t.vertices);F=np.asarray(t.faces);N=np.repeat(np.asarray(t.face_normals),3,0);V=V[F].reshape(-1,3);F=np.arange(len(V)).reshape(-1,3)
    if R is not None:V=V@R.T;N=N@R.T
    return V+np.array(c),F,N
def rot(ax,a):ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def lathe(prof,n=20,at=(0,0,0),ax='z',rib=None):
    """دوران حول محور؛ الأوجه الحادة تُفصل"""
    V=[];F=[];N=[];b=0;t=np.arange(n+1)*2*np.pi/n
    for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
        d=np.array([z1-z0,-(r1-r0)]);d=d/(np.linalg.norm(d)+1e-9)
        for r,z in((r0,z0),(r1,z1)):V.append(np.stack([r*np.cos(t),r*np.sin(t),np.full(n+1,z)],1));N.append(np.stack([d[0]*np.cos(t),d[0]*np.sin(t),np.full(n+1,d[1])],1))
        for i in range(n):F+=[(b+i,b+i+1,b+n+2+i),(b+i,b+n+2+i,b+n+1+i)]
        b+=2*(n+1)
    V,N,F=np.concatenate(V),np.concatenate(N),np.array(F);
    c=V[F];g=np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0]);k=np.linalg.norm(g,axis=1)>1e-10;F=F[k];g=g[k];fl=(g*N[F[:,0]]).sum(1)<0;F[fl]=F[fl][:,::-1]
    if ax=='x':M=np.array([[0,0,1],[0,1,0],[-1,0,0]],float);V,N=V@M.T,N@M.T
    if ax=='y':M=np.array([[1,0,0],[0,0,1],[0,-1,0]],float);V,N=V@M.T,N@M.T
    return V+np.array(at),F,N
WD=lambda c,P,f=9:lin(c)*(1+.22*noise(P*[1,1,1],f)+.10*noise(P*[.6,6,6],9))[:,None]
def wadd(m,g,c,mat='wood',far=None,f=9):m.add(mat,*g,np.clip(WD(c,g[0],f),.004,1),far=far)
def barrel(m,at,L=1.18,r=.36,wood=True):
    z=np.linspace(-L/2,L/2,11);R=r*(1-.13*(2*z/L)**2);g=lathe([(0,-L/2+.02),(R[0]-.03,-L/2+.02),(R[0]-.03,-L/2)]+list(zip(R,z))+[(R[-1]-.03,L/2),(R[-1]-.03,L/2-.02),(0,L/2-.02)],28,at,'x');V=g[0];a=np.arctan2(V[:,1]-at[1],V[:,2]-at[2]);st=np.floor((a/(2*np.pi)+1)*24)
    c=lin('#7a5434')*(1+.16*np.sin(st*12.9898*3)+.12*noise(V*[.7,8,8],9))[:,None] if wood else lin('#a9adac')*(1+.10*noise(V,8))[:,None];m.add('wood' if wood else 'metal',*g[:3],np.clip(c,.01,1))
    for q in(-.86,-.45,.45,.86):x=q*L/2;rr=r*(1-.13*q*q)+.005;m.add('metal',*lathe([(rr-.01,x-.022),(rr,x-.022),(rr,x+.022),(rr-.01,x+.022)],28,at,'x'),lin('#4a433d'),far=0)
    m.add('wood',*lathe([(.055,0),(.05,.07),(0,.07)],10,(at[0]+.05,at[1],at[2]+r-.01)),lin('#5a3b22'),far=0)
def tin(m,at,h=.34,r=.135,water=True):
    m.add('metal',*lathe([(0,0),(r,0),(r,h),(r+.006,h),(r+.006,h+.012),(r-.008,h+.012),(r-.008,h-.05)],20,at),lin('#b9bdbb'));m.add('metal',*lathe([(r+.004,h*.33),(r+.007,h*.35),(r+.004,h*.37)],20,at),lin('#8d918f'),far=0)
    if water:m.add('glass',*lathe([(r-.008,h-.05),(0,h-.05)],20,at),lin('#5f7d80'))
def cart():
    """محور العجلات عند الأصل على ارتفاع نصف قطر العجلة، والعريش نحو الحمار"""
    m=Mo();w='#6d4a2c';z=.60
    for s in(-1,1):wadd(m,boxm((.62,s*.36,z+.13),(3.05,.075,.085)),w)
    for x in(-.80,-.42,0,.42,.80):wadd(m,boxm((x,0,z+.16),(.10,.86,.06)),'#7c5836')
    for y in(-.30,-.15,.15,.30):wadd(m,boxm((-.02,y,z+.205),(1.85,.125,.028)),'#8a6641')
    wadd(m,lathe([(0,-.66),(.04,-.66),(.04,.66),(0,.66)],10,(0,0,z),'y'),'#4b3521')
    for s in(-1,1):
        wadd(m,boxm((0,s*.36,z+.055),(.16,.10,.12)),w)
        wadd(m,boxm((-.02,s*.31,z+.27),(1.3,.07,.10),),'#6a4629')
    barrel(m,(-.14,0,z+.60));
    for x in(-.55,.30):P=np.stack([np.full(13,x),np.cos(np.linspace(-.15,np.pi+.15,13))*.375,z+.60+np.sin(np.linspace(-.15,np.pi+.15,13))*.375],1);m.add('fabric',*tube(P,.012,5),lin('#a58c5e'),far=0)
    wadd(m,boxm((.72,0,z+.25),(.34,.80,.05)),'#7c5836');tin(m,(-.98,.20,z+.20),.30,.12,False);wadd(m,boxm((-.86,0,z+.10),(.42,.70,.03)),'#7c5836')
    # حلقات تربط العريش بالطوق
    for s in(-1,1):m.add('fabric',*tube([(2.05,s*.36,z+.17),(2.10,s*.28,z+.28),(2.12,s*.19,z+.34)],.012,5),lin('#3c2415'),far=0)
    return m.pack()
def whl():
    m=Mo();R=.60;t=np.arange(12)*np.pi/6;wadd(m,lathe([(R-.075,-.035),(R-.012,-.035),(R-.012,.035),(R-.075,.035),(R-.075,-.035)],32,(0,0,0),'y'),'#6d4a2c');m.add('metal',*lathe([(R-.012,-.038),(R,-.038),(R,.038),(R-.012,.038)],32,(0,0,0),'y'),lin('#3d3732'))
    for a in t:wadd(m,boxm((np.cos(a)*.31,0,np.sin(a)*.31),(.44,.038,.048),rot((0,1,0),-a)) if 0 else (lambda g:(g[0]@rot((0,1,0),-a).T,g[1],g[2]@rot((0,1,0),-a).T))(boxm((.31,0,0),(.46,.038,.048))),'#7a5634',far=None)
    wadd(m,lathe([(0,-.12),(.055,-.12),(.09,-.05),(.09,.05),(.055,.12),(0,.12)],14,(0,0,0),'y'),'#4f3620');return m.pack(.4)
def dsad():
    """برذعة ركوب مقلّمة"""
    m=Mo()
    def f(p):d=np.maximum(dk_torso(p)-.035-.006*noise(p,14),-(dk_torso(p)-.004));return np.maximum(d,np.maximum(np.maximum(-.30-p[...,0],p[...,0]-.32),.74-p[...,2]))
    def col(P,N):s=np.floor((P[:,2]-.74)/.075).astype(int);L=np.array([lin(k) for k in('#7d2a22','#d9c79a','#2d4a52','#d9c79a','#9a642c','#d9c79a')]);return L[s%6]*(1+.12*noise(P,30))[:,None]
    quad(m,f,(-.34,-.30,.70),(.36,.30,1.13),.012,(2600,260),col,'fabric');return m.pack()
def dleg(front):
    def f(p):return sm(cone(p,(0,0,.06),(.0,0,-.17),.088 if front else .112,.052 if front else .066,.72),cone(p,(0,0,-.17),(0,0,-.36),.052 if front else .066,.036,.88),k=.025)
    m=Mo();quad(m,f,(-.13,-.10,-.42),(.13,.10,.16),.008,(420,110),lambda P,N:grayhair(P,N,'#b9b2a6','#b9b2a6'));return m.pack(.2)
def dlow():
    def f(p):
        d=sm(ell(p,(.002,0,0),(.040,.036,.050)),cone(p,(0,0,-.02),(0,0,-.24),.030,.024),k=.02);d=sm(d,ell(p,(.004,0,-.255),(.034,.032,.034)),k=.02);return np.maximum(sm(d,cone(p,(.014,0,-.29),(.024,0,-.345),.036,.050),k=.02),-.352-p[...,2])
    def col(P,N):c=grayhair(P,N,'#b9b2a6','#b9b2a6');c=mx(c,lin('#d2cbbe'),sst(-.05,-.22,P[:,2]));return mx(c,lin('#2e2823'),sst(-.295,-.31,P[:,2]))
    m=Mo();quad(m,f,(-.08,-.08,-.37),(.10,.08,.07),.007,(420,110),col);return m.pack(.2)
def goat(kind=0):
    def torso_(p):q=ab(p);return sm(ell(p,(.0,0,.50),(.31,.135,.155)),ell(p,(.22,0,.52),(.14,.115,.155)),ell(p,(-.24,0,.52),(.14,.12,.14)),ell(q,(.24,.07,.42),(.055,.040,.12)),ell(q,(-.27,.07,.44),(.075,.045,.13)),k=.05)
    def f(p):
        q=ab(p);d=sm(torso_(p),cone(p,(.31,0,.58),(.44,0,.74),.085,.058,.7),k=.05);d=sm(d,cone(p,(.45,0,.785),(.60,0,.705),.056,.032,.85),k=.03);e=ell(q,(.425,.090,.745),(.022,.012,.085),.1,.5);d=sm(d,e,k=.015);d=np.minimum(d,cone(q,(.43,.028,.83),(.36,.045,.945),.013,.005))
        d=np.minimum(d,cone(p,(.575,0,.675),(.565,0,.585),.012,.003));d=sm(d,cone(p,(-.36,0,.60),(-.42,0,.69),.022,.010),k=.02)
        for a,b,s in((.25,.23,1),(.245,.29,-1),(-.29,-.26,1),(-.285,-.33,-1)):
            y=s*.075;k=(a+(.02 if a>0 else -.045),y,.24);d=sm(d,cone(p,(a,y,.42),k,.040,.022),cone(p,k,(b,y,.03),.021,.017),k=.018);d=sm(d,ell(p,(b+.008,y,.020),(.028,.020,.022)),k=.01)
        return np.maximum(d,-p[...,2])-.004*noise(p*[1,1,.5],38)
    def col(P,N):
        n=noise(P+[kind*7,0,0],5)
        if kind==0:c=np.tile(lin('#2a211c'),(len(P),1));c=mx(c,lin('#e8e0d2'),sst(.05,.25,n))
        else:c=np.tile(lin('#8a5a36'),(len(P),1));c=mx(c,lin('#3a281c'),sst(.62,.68,P[:,2])*.7)
        c=c*(1+.15*noise(P*[1,1,.4],45))[:,None];c=mx(c,lin('#5b5046'),(P[:,2]>.85)*1.);return mx(c,lin('#241c16'),sst(.05,.03,P[:,2])*.9)
    m=Mo();quad(m,f,(-.46,-.20,-.01),(.65,.20,.97),.0085,(3000,420),col);deye(m,(.497,.046,.790),.010);return m.pack(ground=0)
def yoke():
    """عصا السقّا على الكتفين ويتدلى منها تنكان. الأصل عند القدمين، والوجه نحو +x"""
    m=Mo();P=[(-.035,y,1.475-.05*(abs(y)/.72)**2) for y in np.linspace(-.72,.72,11)];wadd(m,tube(P,.021,8),'#a9793f')
    for s in(-1,1):
        y=s*.68;m.add('fabric',*tube([(-.035,s*.17,1.488),(-.035,s*.30,1.482)],.030,7),lin('#6c5b6e'),far=0);z0=1.425
        for i in range(9):z=z0-i*.050;a=i%2;n=8;t=np.arange(n)*2*np.pi/n;Q=np.stack([-.035+np.cos(t)*.012*(1-a),y+np.cos(t)*.012*a,z-.022+np.sin(t)*.030],1);m.add('metal',*tube(Q,.0042,4,True),lin('#5a5450'),far=0)
        m.add('metal',*tube([(-.035,y-.140,.80),(-.035,y-.10,.93),(-.035,y,.985),(-.035,y+.10,.93),(-.035,y+.140,.80)],.007,5),lin('#6b6661'),far=0);tin(m,(-.035,y,.47),.35,.145)
    return m.pack()
def bask():
    """زنبيل خوص على الرأس وفيه خبز وتمر"""
    m=Mo();n=36
    pr=[(0,0),(.12,.0),(.24,.045),(.33,.13),(.365,.20),(.375,.205),(.36,.20),(.32,.14),(.23,.065),(0,.03)];g=lathe(pr,n);V=g[0];a=np.arctan2(V[:,1],V[:,0]);r=np.hypot(V[:,0],V[:,1]);c=lin('#c49a58')*(1+.16*np.sin(a*36)*np.sign(np.sin(r*150))+.10*noise(V,20))[:,None];m.add('fabric',*g[:3],np.clip(c,.01,1));t=np.arange(n)*2*np.pi/n;m.add('fabric',*tube(np.stack([np.cos(t)*.368,np.sin(t)*.368,np.full(n,.205)],1),.014,6,True),lin('#8d5a2c'))
    r=np.random.default_rng(3)
    for i in range(17):
        q=np.sqrt(r.random())*.24;b=r.random()*6.3;L=lathe([(0,-.012),(.080,-.010),(.095,.004),(.080,.018),(0,.024)],14,(0,0,0));R=rot((np.cos(b*3),np.sin(b*3),0),.35*r.random());o=np.array([q*np.cos(b),q*np.sin(b),.085+.010*i*.9]);P=L[0]@R.T+o;m.add('fabric',P,L[1],L[2]@R.T,lin('#d6a865')*(1+.35*noise(P,22)-.2*(noise(P,50)>.35))[:,None],far=None if i>10 else 0)
    return m.pack(.3)
def cane():m=Mo();wadd(m,tube([(0,0,-.95),(.005,0,-.5),(0,0,-.05),(-.01,0,.05),(-.05,0,.09),(-.10,0,.07)],[.011,.013,.014,.014,.013,.011],7),'#5a3a20');return m.pack(ao=False)
def swg():
    """المرجيحة الشعبية: قائمان وعارضة مربوطة بالحبال"""
    m=Mo();w='#8a6a48'
    for s in(-1,1):
        wadd(m,tube([(s*1.75,0,0),(s*1.77,.02,1.6),(s*1.74,0,3.35),(s*1.76,.01,3.65)],[.075,.066,.056,.050],8),w);wadd(m,tube([(s*1.90,.03,0),(s*1.86,.05,1.7),(s*1.83,.05,3.45)],[.055,.048,.040],7),'#7b5c3d')
        for k in range(5):t=np.arange(10)*np.pi/5;m.add('fabric',*tube(np.stack([s*1.78+np.cos(t)*.105,.03+np.sin(t)*.095,3.12+k*.040+.03*np.cos(t)],1),.016,5,True),lin('#b89c68'),far=0)
    wadd(m,tube([(-2.6,.03,3.22),(-1,.03,3.30),(1,.03,3.29),(2.35,.03,3.34)],[.062,.058,.055,.045],8),w);return m.pack(ground=0)
def swr():
    """حبال المرجيحة ولوحها، الأصل عند العارضة"""
    m=Mo()
    for s in(-1,1):m.add('fabric',*tube([(s*.27,0,.05),(s*.265,0,-1.3),(s*.25,0,-2.62)],.013,6),lin('#b89c68'));t=np.arange(9)*2*np.pi/9;m.add('fabric',*tube(np.stack([s*.27+.02*np.cos(t),np.sin(t)*.075,np.cos(t)*.075],1),.013,5,True),lin('#a88b58'),far=0)
    wadd(m,boxm((0,0,-2.63),(.62,.24,.035)),'#7b5836');return m.pack(ao=False)
def stall(k):
    """بسطة بأعمدة معوجّة وسقف من أعواد وقماش كما في الأسواق القديمة. الواجهة نحو -y"""
    m=Mo();r=np.random.default_rng(20+k);W,Dp=(1.75,1.15) if k==0 else (1.45,1.0);H0,H1=(2.25,2.75) if k==0 else (2.45,2.35);top=[]
    for x in(-W,0,W) if k==0 else(-W,W):
        for y,h in((-Dp,H0),(Dp,H1)):j=r.normal(0,.05,4);wadd(m,tube([(x+j[0],y,0),(x+j[1],y+j[2]*.6,h*.55),(x+j[3],y,h+.18)],[.050,.044,.036],7),'#7d6144')
    zt=lambda y:H0+(H1-H0)*(y+Dp)/(2*Dp)
    for y in(-Dp,Dp):wadd(m,tube([(-W-.25,y,zt(y)+.03),(0,y,zt(y)-.03),(W+.25,y,zt(y)+.05)],.038,7),'#73573b')
    for i in range(15 if k==0 else 8):x=-W-.1+(2*W+.2)*i/(14 if k==0 else 7)+r.normal(0,.03);a=r.normal(0,.05);wadd(m,tube([(x-a,-Dp-.45-r.random()*.2,zt(-Dp-.4)+.07),(x+a,Dp+.25+r.random()*.15,zt(Dp+.2)+.08)],.019,5),'#8f7350',far=0 if i%2 else None)
    nx,ny=18,12
    def sheet(x0,x1,y0,y1,col,dz,seed,drop=0):
        u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1),indexing='ij');X=x0+(x1-x0)*u;Y=y0+(y1-y0)*v;Z=zt(Y)+dz-.07*np.sin(np.pi*((u*3)%1))*np.sin(np.pi*v)-.05*np.sin(u*5+seed)
        if drop:f=np.clip(.22-v,0,1)/.22;Y=np.where(f>0,y0+(y1-y0)*.22-.08*f,Y);Z=Z-f*drop*(1+.10*np.sin(u*17+seed))
        P=np.stack([X,Y,Z],-1);a=np.arange((nx+1)*(ny+1)).reshape(nx+1,ny+1);F=np.concatenate([np.stack([a[:-1,:-1],a[1:,:-1],a[1:,1:]],-1).reshape(-1,3),np.stack([a[:-1,:-1],a[1:,1:],a[:-1,1:]],-1).reshape(-1,3)]);gu,gv=np.gradient(P,axis=0),np.gradient(P,axis=1);N=np.cross(gu,gv).reshape(-1,3);N/=np.linalg.norm(N,axis=1,keepdims=True);V=P.reshape(-1,3);m.add('fabric',V,F,N,np.clip(lin(col)*(1+.22*noise(V+seed,3)+.08*noise(V,16))[:,None],.01,1))
    if k==0:sheet(-W-.2,.35,-Dp-.55,Dp+.2,'#cdbb93',.115,1,.55);sheet(.15,W+.2,-Dp-.45,Dp+.25,'#9c8763',.13,4)
    else:sheet(-W-.25,W+.25,-Dp-.65,Dp+.2,'#d8cdb2',.115,2,.75)
    # منصّة خشب وبضاعة
    wadd(m,boxm((0,.05,.66),(2*W-.35,1.15,.045)),'#8a6641')
    for x in(-W+.35,W-.35):
        for y in(-.42,.52):wadd(m,boxm((x,y,.32),(.06,.06,.64),rot((0,1,0),.05*np.sign(x))),'#6d4c2e')
    wadd(m,boxm((0,-.42,.56),(2*W-.5,.035,.09)),'#6d4c2e');q=('#8b2f22','#c98a2e','#5a7a34','#4a2f1c','#d9b061','#7a4a28') if k==0 else ('#3c6a66','#a8432f','#d6c391','#5f4a7a','#b57a35','#e6dcc4')
    for i in range(6):
        x=-W+.45+i*(2*W-.9)/5
        if k==0:
            y=.02+.18*(i%2);g=lathe([(0,.0),(.15,.0),(.21,.12),(.22,.125),(.20,.115)],18,(x,y,.685));m.add('fabric',*g,lin('#b98f52')*(1+.2*np.sin(np.arctan2(g[0][:,1]-y,g[0][:,0]-x)*30))[:,None]);H=lathe([(.205,.105),(.17,.17),(.10,.225),(0,.245)],18,(x,y,.685));m.add('fabric',*H,np.clip(lin(q[i])*(1+.45*noise(H[0],38))[:,None],.01,1))
        else:
            for j in range(4):z=.70+j*.058;b=boxm((x,.05+.03*r.normal(),z+.022),(.24,.46,.052),rot((0,0,1),.06*r.normal()));m.add('fabric',*b,lin(q[(i+j)%6])*(1+.15*noise(b[0],20))[:,None])
    for s in(-1,1):sack(m,(s*(W-.35),-.78,.27),(.19,.17,.26),'#b89d6c',s+4+k)
    if k==1:
        # أقمشة معلقة
        for i in range(4):
            x=-1.05+i*.7;u=np.linspace(-.24,.24,9);v=np.linspace(0,1.05,8);U_,V_=np.meshgrid(u,v,indexing='ij');P=np.stack([x+U_,Dp-.10+.045*np.sin(U_*26+i),2.18-V_],-1);a=np.arange(72).reshape(9,8);F=np.concatenate([np.stack([a[:-1,:-1],a[1:,1:],a[1:,:-1]],-1).reshape(-1,3),np.stack([a[:-1,:-1],a[:-1,1:],a[1:,1:]],-1).reshape(-1,3)]);dN=np.stack([-1.17*np.cos(U_*26+i),np.ones_like(U_),0*U_],-1)*-1;dN/=np.linalg.norm(dN,axis=-1,keepdims=True);Vv=P.reshape(-1,3);m.add('fabric',Vv,F,dN.reshape(-1,3),lin(('#8b2f3a','#e4d8bb','#2f5d62','#c08a34')[i])*(1+.12*np.sin(Vv[:,2]*60))[:,None])
    return m.pack(ground=0)
# ---- زاوية الجيلاني: مبنى مجصص واطئ بشرفات مسننة وبرج مربع وقبة
def sub(m,x0,x1,y0,y1,z0,z1,face,col,h=.55,mat='plas',far=None):
    """جدار مقسم إلى مربعات صغيرة ليظهر تفاوت الجص"""
    ax={'s':(0,2,1,y0,-1),'n':(0,2,1,y1,1),'w':(1,2,0,x0,-1),'e':(1,2,0,x1,1),'t':(0,1,2,z1,1)}[face];lo,hi=(x0,y0,z0),(x1,y1,z1);a,b,c,pos,s=ax;na,nb=max(1,round((hi[a]-lo[a])/h)),max(1,round((hi[b]-lo[b])/h));A,Bv=np.meshgrid(np.linspace(lo[a],hi[a],na+1),np.linspace(lo[b],hi[b],nb+1),indexing='ij');V=np.zeros(A.shape+(3,));V[...,a]=A;V[...,b]=Bv;V[...,c]=pos;V=V.reshape(-1,3);q=np.arange((na+1)*(nb+1)).reshape(na+1,nb+1);F=np.concatenate([np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[:-1,1:]],-1).reshape(-1,3)]);N=np.zeros_like(V);N[:,c]=s
    if np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])@N[0]<0:F=F[:,::-1]
    m.add(mat,V,F,N,col(V),far=far)
def limew(P):n=noise(P,.55)*.5+noise(P,2.1)*.35;c=mx(np.tile(lin('#dccfb2'),(len(P),1)),lin('#a98f68'),np.clip(.18+n*.9,0,1));c=mx(c,lin('#8a7252'),sst(1.0,.0,P[:,2])*.65);return c*(1+.10*noise(P,9))[:,None]
def block(m,x0,x1,y0,y1,z0,z1,fs='snwe',col=limew):
    for f in fs:sub(m,x0,x1,y0,y1,z0,z1,f,col)
def merl(m,x,y,z,a,w=.52):
    """شرفة مدببة"""
    P=np.array([(-w/2,0),(w/2,0),(w/2,.24),(w*.30,.46),(0,.62),(-w*.30,.46),(-w/2,.24)]);d=.11;C,S=np.cos(a),np.sin(a);V=[];N=[];F=[]
    T=lambda u,v,h:(x+u*C-v*S,y+u*S+v*C,z+h);b=0
    for s in(-1,1):
        V+= [T(u,s*d,h) for u,h in P];N+=[(-s*S,s*C,0)]*7;f=[(b,b+i,b+i+1) for i in range(1,6)];F+=f if s<0 else [t[::-1] for t in f];b+=7
    for i in range(1,7):
        p,q=P[i],P[(i+1)%7];e=q-p;nn=np.array([e[1],-e[0]]);nn/=np.linalg.norm(nn);V+=[T(p[0],-d,p[1]),T(q[0],-d,q[1]),T(q[0],d,q[1]),T(p[0],d,p[1])];N+=[(nn[0]*C,nn[0]*S,nn[1])]*4;F+=[(b,b+2,b+1),(b,b+3,b+2)];b+=4
    V,F,N=np.array(V),np.array(F),np.array(N,float);g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);fl=(g*N[F[:,0]]).sum(1)<0;F[fl]=F[fl][:,::-1];m.add('plas',V,F,N,limew(V)*1.05)
def door(m,x,y,z,a,w,h,col='#6b4a30',arch=False):
    """فتحة غائرة بإطار وباب خشب. a اتجاه الواجهة"""
    C,S=np.cos(a),np.sin(a);R=np.array([[C,-S,0],[S,C,0],[0,0,1]]);o=np.array([x,y,z]);pl=lambda c,s,q,mat='wood':m.add(mat,*(lambda g:(g[0]@R.T+o,g[1],g[2]@R.T))(boxm(c,s)),np.clip(WD(q,boxm(c,s)[0]+o,7),.004,1))
    pl((0,.02,h/2),(w+.24,.10,h+.14),'#cbbb9a','plas');n=max(3,round(w/.17))
    for i in range(n):pl((-w/2+(i+.5)*w/n,-.045,h/2),(w/n-.012,.04,h-.04),col)
    for q in(.22,.5,.78):pl((0,-.075,h*q),(w-.03,.03,.09),'#54371f')
    for s in(-1,1):pl((s*(w/2+.045),-.05,h/2),(.09,.09,h+.08),'#5a3d24')
    pl((0,-.05,h+.05),(w+.20,.10,.11),'#5a3d24')
def grille(m,x,y,z,a,w,h):
    C,S=np.cos(a),np.sin(a);R=np.array([[C,-S,0],[S,C,0],[0,0,1]]);o=np.array([x,y,z]);pl=lambda c,s,q,mat='wood':m.add(mat,*(lambda g:(g[0]@R.T+o,g[1],g[2]@R.T))(boxm(c,s)),lin(q));pl((0,.0,h/2),(w,.05,h),'#1a130d','conc')
    for i in range(6):pl((-w/2+(i+.5)*w/6,-.035,h/2),(.035,.03,h),'#6b4a30')
    for q in(.33,.66):pl((0,-.04,h*q),(w,.03,.04),'#6b4a30')
    for s in(-1,1):pl((s*(w/2+.03),-.03,h/2),(.07,.08,h+.12),'#5f432a')
    for q in(-.03,h+.03):pl((0,-.03,q),(w+.12,.08,.07),'#5f432a')
def zaw():
    m=Mo();X0,X1,Y0,Y1,H=-5.6,5.6,-3.9,3.9,3.9;block(m,X0,X1,Y0,Y1,0,H);sub(m,X0+.25,X1-.25,Y0+.25,Y1-.25,0,H-.05,'t',limew,.9)
    for y0,y1,x0,x1 in((Y0-.05,Y0,X0-.05,X1+.05),(Y1,Y1+.05,X0-.05,X1+.05),(Y0,Y1,X0-.05,X0),(Y0,Y1,X1,X1+.05)):m.add('plas',*boxm(((x0+x1)/2,(y0+y1)/2,H-.09),(x1-x0,y1-y0,.12)),lin('#cdbd9b'))
    n=15
    for i in range(n):
        x=X0+.37+(X1-X0-.74)*i/(n-1)
        for y in(Y0+.12,Y1-.12):
            if not(y<0 and -3.5<x<-1.0):merl(m,x,y,H,0)
    for i in range(1,10):
        for x in(X0+.12,X1-.12):merl(m,x,Y0+(Y1-Y0)*i/10,H,np.pi/2)
    # البرج المربع
    tx,ty=-2.25,Y0+.65;block(m,tx-1.0,tx+1.0,ty-1.0,ty+1.0,0,6.3);sub(m,tx-1,tx+1,ty-1,ty+1,0,6.2,'t',limew)
    for z in(4.1,5.95):m.add('plas',*boxm((tx,ty,z),(2.12,2.12,.10)),lin('#d3c4a3'))
    for i in range(4):
        for x,y,a in((tx-.75+i*.5,ty-.9,0),(tx-.75+i*.5,ty+.9,0),(tx-.9,ty-.75+i*.5,np.pi/2),(tx+.9,ty-.75+i*.5,np.pi/2)):merl(m,x,y,6.3,a,.42)
    # القبة على رقبة واطئة
    for g in(lathe([(1.72,H-.1),(1.72,H+.45),(1.60,H+.5)],28,(1.9,.6,0)),lathe([(1.60*np.cos(t),H+.5+1.35*np.sin(t)) for t in np.linspace(0,np.pi/2,10)],28,(1.9,.6,0))):
        V,F,N=g;m.add('plas',V,F,N,limew(V)*1.06)
    m.add('metal',*lathe([(0,H+1.8),(.05,H+1.85),(.05,H+1.95),(.02,H+2.0),(.045,H+2.08),(.01,H+2.2),(0,H+2.35)],10,(1.9,.6,0)),lin('#8b6a34'),far=0)
    door(m,1.0,Y0-.01,0,0,1.25,2.35);grille(m,-4.5,Y0-.01,1.35,0,1.0,1.25);grille(m,3.9,Y0-.01,2.15,0,.55,.75);grille(m,tx,ty-1.01,4.75,0,.42,.75)
    door(m,X1+.01,-1.9,0,np.pi/2,1.05,2.25);grille(m,X1+.01,.6,1.25,np.pi/2,.8,1.3);grille(m,X1+.01,2.4,1.25,np.pi/2,.8,1.3);grille(m,X0-.01,1.2,1.4,-np.pi/2,.9,1.2);grille(m,X0-.01,-1.4,1.4,-np.pi/2,.9,1.2);door(m,-1.6,Y1+.01,0,np.pi,1.1,2.2)
    # مداميك مكشوفة حيث تساقط الجص، وحجارة عند الزاوية
    r=np.random.default_rng(6)
    for cx,cz,rw,rh in((3.1,.95,1.5,.8),(-3.9,.55,1.0,.45),(4.6,1.6,.7,.9)):
        z=max(.05,cz-rh)
        while z<cz+rh:
            h=.17+.08*r.random();x=cx-rw*(1-((z-cz)/rh)**2)**.5 if abs(z-cz)<rh else cx;e=2*cx-x
            while x<e-.1:w=.22+.22*r.random();P=boxm((x+w/2,Y0-.015,z+h/2),(w-.02,.06+.03*r.random(),h-.02));m.add('stone',*P,np.tile(lin(('#b09a74','#9a835f','#c2ad86')[r.integers(3)]),(len(P[0]),1)));x+=w
            z+=h
    for i in range(26):
        a=r.random()*6.3;q=r.random()**.6*1.7;s_=.07+.16*r.random();V,F,N=ball((X1+.9+q*np.cos(a)*.8,Y0-.2+q*np.sin(a),s_*.35),s_,1);V=V+.35*s_*np.stack([noise(V*3+i,2.1)]*3,1);m.add('stone',V,F,N,lin('#ab9671')*(1+.3*r.normal()*.4),far=0)
    return m.pack(1.6,ground=0)
# ---- سيارة مكشوفة من ثلاثينات القرن الماضي، بلا علامة
def oldcar():
    rb=lambda p,c,s,r:(lambda q:np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r)(np.abs(p-np.array(c))-np.array(s)+r);bl='#1c2226'
    m=Mo();body_=lambda p:sm(rb(p,(-.55,0,.86),(1.02,.72,.33),.16),rb(p,(.98,0,.90),(.70,.34+.10*np.clip((1.2-p[...,0]),0,1)*1. if 0 else .40,.30),.18),k=.12)
    def shell(p):return cut(body_(p),rb(p,(-.52,0,1.20),(.80,.60,.30),.12),.02)
    paint=lambda P,N:np.clip(lin(bl)*(1+.12*noise(P,6))[:,None]+sst(.7,.45,P[:,2])[:,None]*lin('#8d7a5c')*.25,.004,1);quad(m,shell,(-1.70,-.80,.45),(1.80,.80,1.30),.024,(2600,420),paint,'metal')
    def fend(p):
        q=ab(p);o=None
        for x in(1.22,-1.30):d=np.maximum(np.abs(np.hypot(q[...,0]-x,p[...,2]-.38)-.47)-.022,np.maximum(np.abs(q[...,1]-.70)-.14,.40-p[...,2]));o=d if o is None else np.minimum(o,d)
        return np.minimum(o,np.maximum(np.abs(p[...,2]-.42)-.022,np.maximum(np.abs(p[...,0]+.04)-.82,np.abs(q[...,1]-.72)-.13)))-.006
    quad(m,fend,(-1.86,-.90,.36),(1.78,.90,.92),.018,(1900,420),paint,'metal')
    # سقف قماش مطوي للأعلى وأعمدته
    u,v=np.meshgrid(np.linspace(-1.50,.36,12),np.linspace(-1,1,12),indexing='ij');Z=1.78+.05*np.cos(v*1.5)-.10*np.clip((-1.0-u)/.5,0,1)**2-.012*np.sin((u+1.5)*13)**2;Y=v*.72;P=np.stack([u,Y,Z-.10*np.abs(v)**6],-1);a=np.arange(144).reshape(12,12);F=np.concatenate([np.stack([a[:-1,:-1],a[1:,:-1],a[1:,1:]],-1).reshape(-1,3),np.stack([a[:-1,:-1],a[1:,1:],a[:-1,1:]],-1).reshape(-1,3)]);N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)).reshape(-1,3);N/=np.linalg.norm(N,axis=1,keepdims=True);V=P.reshape(-1,3);m.add('fabric',V,F,N,lin('#a99a7a')*(1+.15*noise(V,5))[:,None]);u=np.linspace(-1,1,9);w=np.linspace(0,1,5);U_,W_=np.meshgrid(u,w,indexing='ij');P=np.stack([-1.50-.06*np.sin(W_*3.1),U_*.72,1.62-W_*.55],-1);a=np.arange(45).reshape(9,5);F=np.concatenate([np.stack([a[:-1,:-1],a[1:,:-1],a[1:,1:]],-1).reshape(-1,3),np.stack([a[:-1,:-1],a[1:,1:],a[:-1,1:]],-1).reshape(-1,3)]);V=P.reshape(-1,3);m.add('fabric',V,F,np.tile([-1.,0,0],(45,1)),lin('#9c8d6e'))
    for s in(-1,1):
        for x,x2 in((.36,.42),(-.55,-.52),(-1.45,-1.42)):m.add('metal',*tube([(x,s*.70,1.68),(x2,s*.69,1.15)],.014,5),lin('#3a3632'),far=0)
        m.add('metal',*lathe([(0,-.10),(.07,-.09),(.125,0),(.125,.03),(0,.035)],16,(1.60,s*.36,.98),'x'),lin('#c9c6bd'));m.add('glass',*lathe([(.115,.036),(0,.045)],16,(1.60,s*.36,.98),'x'),lin('#dfe3da'),far=0)
        for x in(1.22,-1.30):
            y=s*.70;m.add('fabric',*lathe([(.29,-.07),(.355,-.065),(.375,-.03),(.375,.03),(.355,.065),(.29,.07)],24,(x,y,.375),'y'),lin('#23201e'));m.add('metal',*lathe([(.29,-.05),(.27,-.03),(.06,-.05),(0,-.05)],20,(x,y,.375),'y'),lin('#8e7f63'));m.add('metal',*lathe([(0,.075),(.05,.07),(.06,.05),(.27,.03),(.29,.05)],20,(x,y,.375),'y'),lin('#8e7f63'))
            for i in range(10):a=i*np.pi/5;m.add('metal',*(lambda g:(g[0]@rot((0,1,0),-a).T+[x,y,.375],g[1],g[2]@rot((0,1,0),-a).T))(boxm((.17,s*.035,0),(.22,.05,.028))),lin('#a89a7e'),far=0)
    m.add('metal',*boxm((1.70,0,.90),(.05,.62,.56)),lin('#bdb9ae'))
    for i in range(13):m.add('metal',*boxm((1.73,-.27+i*.045,.90),(.02,.012,.50)),lin('#4a4741'),far=0)
    m.add('metal',*boxm((1.93,0,.50),(.04,1.44,.07)),lin('#b5b1a6'));m.add('glass',*boxm((.44,0,1.36),(.018,1.24,.40),rot((0,1,0),-.10)),lin('#8fa3a4'))
    for z in(.0,):m.add('metal',*tube([(.40,-.63,1.15),(.46,-.63,1.58),(.46,.63,1.58),(.40,.63,1.15)],.014,5),lin('#c4c0b4'),far=0)
    for x in(.0,-.95):m.add('fabric',*boxm((x-.10,0,.88),(.52,1.10,.16)),lin('#5a3826'));m.add('fabric',*boxm((x-.36,0,1.10),(.14,1.10,.46),rot((0,1,0),-.14)),lin('#6a4430'))
    t=np.arange(18)*np.pi/9;m.add('wood',*tube(np.stack([.18+np.sin(t)*.09,.32+np.cos(t)*.18,1.20+np.sin(t)*.16],1),.012,5,True),lin('#2b1c12'),far=0);return m.pack(.9,ground=0)
L=dict(dbody=dbody,dhar=lambda:(lambda m:(harness(m),m.pack())[1])(Mo()),dsad=dsad,dfu=lambda:dleg(1),dbu=lambda:dleg(0),dlow=dlow,cart=cart,whl=whl,goat0=lambda:goat(0),goat1=lambda:goat(1),yoke=yoke,bask=bask,cane=cane,swg=swg,swr=swr,stl0=lambda:stall(0),stl1=lambda:stall(1),zaw=zaw,oldcar=oldcar)
if __name__=='__main__':
    J=B+'t/lm_zaman.json';M=json.load(open(J)) if os.path.exists(J) else {}
    for k in sys.argv[1:] or L:print(k,end=' ',flush=True);M[k]=L[k]()
    json.dump({k:M[k] for k in L if k in M},open(J,'w'),separators=(',',':'));print(os.path.getsize(J)//1024,'KB')
