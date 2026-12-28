import bpy
import math,random,json,base64,numpy as np
from mathutils import Vector,Matrix
b64=lambda a:base64.b64encode(a.tobytes()).decode()
class G:
    def __init__(s):s.P=[];s.N=[];s.U=[];s.C=[];s.I=[]
    def quad(s,ps,ns,us,cs):
        b=len(s.P);s.P+=[tuple(p) for p in ps];s.N+=[tuple(n) for n in ns];s.U+=us;s.C+=cs;s.I+=[b,b+1,b+2,b,b+2,b+3]
    def tube(s,pts,rs,n,c,vs=.5):
        b=len(s.P);L=0
        for i,p in enumerate(pts):
            if i:L+=(pts[i]-pts[i-1]).length
            d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();q=d.to_track_quat('Z','Y')
            for j in range(n+1):
                t=2*math.pi*j/n;v=q@Vector((math.cos(t),math.sin(t),0));s.P.append(tuple(p+v*rs[i]));s.N.append(tuple(v));s.U.append((j/n,(L*vs)%1 if 0 else min(1,L*vs/6)));k=.62+.38*min(1,p.z/1.2) if p.z<1.2 else 1-.4*max(0,i/len(pts)-.5);s.C.append(tuple(x*k for x in c))
        for i in range(len(pts)-1):
            for j in range(n):a=b+i*(n+1)+j;s.I+=[a,a+1,a+n+2,a,a+n+2,a+n+1]
    def pack(s):
        P=np.array(s.P,'f8');lo,hi=P.min(0),P.max(0);P=np.stack([P[:,0],P[:,2],-P[:,1]],1);N=np.array(s.N);N=np.stack([N[:,0],N[:,2],-N[:,1]],1);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6);lo,hi=P.min(0),P.max(0)
        return dict(lo=[round(float(v),3) for v in lo],hi=[round(float(v),3) for v in hi],p=b64(np.round((P-lo)/np.maximum(hi-lo,1e-6)*65535).astype('<u2')),n=b64(np.round(N*127).astype('i1')),c=b64(np.clip(np.array(s.C)*170,0,255).astype('u1')),u=b64(np.round(np.clip(np.array(s.U),0,1)*65535).astype('<u2')),i=b64(np.array(s.I,'<u2')),t=len(s.I)//3)
cell={'a':(0,.5),'b':(.5,.5),'c':(0,0),'d':(.5,0)}
def card(g,o,up,w,h,k,cen,rx,rz,shade=1,tint=(1,1,1),flip=False):
    """بطاقة أغصان مثنية قليلًا، ناظمها يتبع كتلة التاج لا سطح البطاقة"""
    up=up.normalized();sd=up.cross(Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))).normalized();f=sd.cross(up);u0,v0=cell[k];e=.006
    def nn(p):
        v=Vector(((p.x-cen.x)/rx,(p.y-cen.y)/rx,(p.z-cen.z)/rz+.25));return (v.normalized()+f*.18*(1 if f.dot(v)>0 else -1)).normalized()
    def cc(p):
        v=Vector(((p.x-cen.x)/rx,(p.y-cen.y)/rx,(p.z-cen.z)/rz));r=min(1.1,v.length);a=(.30+.70*max(0,r)**1.6)*(.74+.26*max(-1,min(1,v.z)))*shade;return tuple(a*t for t in tint)
    a,b,c,d=o-sd*w/2,o+sd*w/2,o+sd*w/2+up*h+f*h*.12,o-sd*w/2+up*h+f*h*.12
    us=[(u0+e,v0+e),(u0+.5-e,v0+e),(u0+.5-e,v0+.5-e),(u0+e,v0+.5-e)]
    if random.random()<.5:us=[us[1],us[0],us[3],us[2]]
    P=[a,b,c,d];g.quad(P,[nn(p) for p in P],us,[cc(p) for p in P])
def broad(seed,k,H,rx,rz,cz,ncard,size,far=False,bark=(.36,.29,.22),tint=(1,1,1),limb=5,tr=.17):
    random.seed(seed);T,L=G(),G();cen=Vector((0,0,cz));fork=cz-rz*.62
    p=[Vector((0,0,-.05)),Vector((0,0,.25)),Vector((random.uniform(-.1,.1),random.uniform(-.1,.1),fork*.55)),Vector((random.uniform(-.16,.16),random.uniform(-.16,.16),fork))];T.tube(p,[tr*1.75,tr*1.15,tr*.95,tr*.85],5 if far else 9,bark);tips=[]
    for i in range(limb):
        a=i*2*math.pi/limb+random.uniform(-.3,.3);e=Vector((math.cos(a)*rx*(.62 if far else .46),math.sin(a)*rx*(.62 if far else .46),cz+random.uniform(-.2,.30)*rz));m=(p[-1]+e)/2+Vector((0,0,-.12*rz));T.tube([p[-1]+Vector((0,0,-.12)),m,e],[tr*.62,tr*.42,tr*.2],4 if far else 6,bark if far else tuple(x*.62 for x in bark));tips.append(e)
        if not far:
            for j in range(3):q=m+(e-m)*random.uniform(.1,.6);d=Vector((math.cos(a+random.uniform(-1.1,1.1))*rx*.22,math.sin(a+random.uniform(-1.1,1.1))*rx*.22,random.uniform(.05,.30)*rz));T.tube([q,q+d*.5+Vector((0,0,.05)),q+d],[tr*.26,tr*.17,tr*.07],4,tuple(x*.45 for x in bark))
    if far:
        for i in range(ncard):
            z=1-2*(i+.5)/ncard;z=z*.92+.08;r=math.sqrt(max(0,1-z*z));a=i*2.39996+random.uniform(-.2,.2);v=Vector((r*math.cos(a),r*math.sin(a),z))
            q=random.uniform(.52,.86) if i%4 else random.uniform(.15,.5);lump=1+.13*math.sin(3*a+seed)+.10*math.sin(5*z*3+a*2)
            o=cen+Vector((v.x*rx*q*lump,v.y*rx*q*lump,v.z*rz*q*lump));up=(v+Vector((random.uniform(-.55,.55),random.uniform(-.55,.55),random.uniform(-.25,.6))));s=size*random.uniform(.8,1.2);card(L,o-up.normalized()*s*.35,up,s,s,k,cen,rx,rz,random.uniform(.86,1.1)*(.80 if far else 1),tint)
        return T,L
    # القريب: عناقيد أوراق صغيرة على أطراف الأغصان، فيظهر التاج كتلًا مضيئة وفجوات بدل كرة واحدة
    nc=max(14,ncard//22);per=ncard//nc
    for c in range(nc):
        z=(1-2*(c+.5)/nc)*.94+.06;r=math.sqrt(max(0,1-z*z));a=c*2.39996+random.uniform(-.25,.25);q=random.uniform(.66,.90) if c%4 else random.uniform(.20,.50)
        cc_=cen+Vector((r*math.cos(a)*rx*q,r*math.sin(a)*rx*q,z*rz*q));cr=rx*random.uniform(.30,.42)
        T.tube([p[-1]+(cc_-p[-1])*.35+Vector((0,0,-.15)),p[-1]+(cc_-p[-1])*.7+Vector((0,0,-.08)),cc_],[tr*.16,tr*.11,tr*.05],4,tuple(x*.4 for x in bark))
        for i in range(per):
            w=1-2*(i+.5)/per;h=math.sqrt(1-w*w);b=i*2.39996+random.uniform(-.3,.3);v=Vector((h*math.cos(b),h*math.sin(b),w*.8+.12));o=cc_+v*cr*random.uniform(.45,.95)
            up=(v+(cc_-cen).normalized()*.35+Vector((random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(-.5,.45))));s=size*random.uniform(.75,1.25)
            out=Vector(((o.x-cen.x)/rx,(o.y-cen.y)/rx,(o.z-cen.z)/rz)).length;sh=random.uniform(.86,1.12)*(.62+.38*max(0,min(1,.5+v.z*.6)))/(.30+.70*min(1.1,out)**1.6)*(.45+.55*min(1,out))
            n0=len(L.P);card(L,o-up.normalized()*s*.35,up,s,s,k,cen,rx,rz,sh,tint)
            for m in range(n0,len(L.P)):   # ناظم العنقود مع ناظم التاج
                P_=Vector(L.P[m]);L.N[m]=tuple((Vector(L.N[m])*.55+(P_-cc_).normalized()*.75).normalized())
    return T,L
def date(seed,H=6.6,far=False,nf=38,wash=False):
    random.seed(seed);T,L=G(),G();lean=Vector((random.uniform(-.25,.25),random.uniform(-.25,.25),0));P=lambda t:Vector((0,0,H*t))+lean*t*t;R=(lambda t:.17+.10*(1-t)**3) if wash else (lambda t:.235+.10*max(0,1-t*7)+.03*max(0,t*6-5));bk=(.42,.34,.26) if wash else (.36,.27,.19)
    n=6;T.tube([P(i/n)-Vector((0,0,.05 if i==0 else 0)) for i in range(n+1)],[R(i/n)*(.97) for i in range(n+1)],6 if far else 12,tuple(x*.72 for x in bk) if not far else bk)
    if not far:   # قواعد الكرب المتراكبة
        rows=int(H/(.30 if wash else .17));m=9
        for r in range(rows):
            t=(r+.5)/rows
            for j in range(m):
                a=(j+(r%2)*.5)*2*math.pi/m;c,s=math.cos(a),math.sin(a);o=P(t);q=R(t);w=q*math.pi/m*.95;h=H/rows;rd=Vector((c,s,0));td=Vector((-s,c,0));tip=.045 if not wash else .02;A=o+rd*q*.98-td*w-Vector((0,0,h*.62));B=o+rd*q*.98+td*w-Vector((0,0,h*.62));C=o+rd*(q+tip)+td*w*.55+Vector((0,0,h*.55));D=o+rd*(q+tip)-td*w*.55+Vector((0,0,h*.55));k=random.uniform(.8,1.12)*(.7+.3*min(1,o.z/1.0));nr=(rd+Vector((0,0,-.25))).normalized();T.quad([A,B,C,D],[nr]*4,[(0,0),(1,0),(1,1),(0,1)],[tuple(x*k*.75 for x in bk)]*2+[tuple(x*k*1.12 for x in bk)]*2);T.quad([D,C,C-rd*(tip+.02),D-rd*(tip+.02)],[Vector((0,0,1))]*4,[(0,0)]*4,[tuple(x*k*.6 for x in bk)]*4)
    top=P(1);cen=top+Vector((0,0,.1))
    if not wash:
        if far:nf=17
        for i in range(nf):
            u=(i+.5)/nf;el=math.radians(82-118*u**.95+random.uniform(-6,6));a=i*2.39996;ln=random.uniform(2.9,3.4)*(1 if u>.12 else .8);dr=Vector((math.cos(a),math.sin(a),0));sd=Vector((-math.sin(a),math.cos(a),0));seg=4 if far else 8;pt=[];e=el;p=top+dr*.12+Vector((0,0,.05+.25*(1-u)))
            pt.append(p)
            for s in range(seg):e-=math.radians((62 if u<.75 else 42)*((s+1)/seg)**1.1*1.6/seg);p=p+(dr*math.cos(e)+Vector((0,0,1))*math.sin(e))*ln/seg;pt.append(p)
            w=.52*(1.35 if far else 1);dry=u>.90;tn=(1.25,1.0,.55) if dry else (1,1,1)
            for s in range(seg):
                p0,p1=pt[s],pt[s+1];d=(p1-p0).normalized();nr=sd.cross(d)*-1;nr=nr if nr.z>-.2 else -nr;v0,v1=.02+.97*s/seg,.02+.97*(s+1)/seg;k0,k1=[(.48+.52*min(1,(q-top).length/1.7))*(1 if not dry else .85)*(1-.18*u) for q in(p0,p1)]
                for sg in(1,-1):
                    fold=nr*.16;e0,e1=p0+sd*sg*w+fold,p1+sd*sg*w+fold;N=((nr*1.0-sd*sg*.35)*.8+Vector((0,0,.45))+dr*.25).normalized();us=[(.125,v0),(.125+sg*.122,v0),(.125+sg*.122,v1),(.125,v1)];L.quad([p0,e0,e1,p1],[N]*4,us,[tuple(x*k for x in tn) for k in(k0,k0,k1,k1)])
    else:
        n=15 if far else 58
        for i in range(n):
            u=(i+.5)/n;el=math.radians(78-112*u+random.uniform(-7,7));a=i*2.39996;dr=Vector((math.cos(a),math.sin(a),0));d=dr*math.cos(el)+Vector((0,0,1))*math.sin(el);sd=Vector((-math.sin(a),math.cos(a),0));st=.75;s=1.25*(1.4 if far else 1)*random.uniform(.9,1.1);o=top+d*st*.55;nr=d.cross(sd);nr=nr if nr.z>0 else -nr;N=(nr+Vector((0,0,.5))+dr*.3).normalized();k=(.62+.38*(1-u));tn=(1.35,1.05,.55) if u>.86 else (1,1,1);q=o+d*s;e=q+(d-Vector((0,0,.55))).normalized()*s;c0,c1=tuple(x*k*.6 for x in tn),tuple(x*k for x in tn)
            for sg in(1,-1):   # بطاقة مثنية بأطراف متهدلة
                x=sd*sg*s*.98+Vector((0,0,-.22*s));U=.75+sg*.248;L.quad([o,o+x,q+x,q],[N]*4,[(.75,.503),(U,.503),(U,.75),(.75,.75)],[c0,c1,c1,c1]);L.quad([q,q+x,e+x*.9,e],[N]*4,[(.75,.75),(U,.75),(U,.997),(.75,.997)],[c1]*4)
        for i in range(8 if far else 22):   # تنورة السعف اليابس
            a=i*2.39996;t=1-.03-(i%6)*.035;dr=Vector((math.cos(a),math.sin(a),0));sd=Vector((-math.sin(a),math.cos(a),0));o=P(t)+dr*.18;e=o+dr*.28-Vector((0,0,1.15));k=random.uniform(.6,.9);w=.5;N=(dr+Vector((0,0,.1))).normalized();L.quad([o-sd*w,o+sd*w,e+sd*w,e-sd*w],[N]*4,[(.503,.53),(.997,.53),(.997,.99),(.503,.99)],[(1.5*k,1.12*k,.62*k)]*4)
    return T,L
def bush(seed,k,rx,rz,n,size,tint=(1,1,1)):
    random.seed(seed);L=G();cen=Vector((0,0,rz*.42))
    for i in range(n):
        z=1-(i+.5)/n*1.12;r=math.sqrt(max(0,1-z*z));a=i*2.39996;v=Vector((r*math.cos(a),r*math.sin(a),z));q=random.uniform(.25,.7);o=cen+Vector((v.x*rx*q,v.y*rx*q,max(-.36*rz,v.z*rz*q)));up=v+Vector((random.uniform(-.4,.4),random.uniform(-.4,.4),.55));s=size*random.uniform(.8,1.2);o=o-up.normalized()*s*.3;o.z=max(o.z,-.08);card(L,o,up,s,s,k,cen,rx,rz,random.uniform(.88,1.12),tint)
    return None,L
def hedge(seed):
    random.seed(seed);L=G();W,D,H=1.04,.36,.92
    faces=[(Vector((0,-D,H/2)),Vector((1,0,0)),Vector((0,0,1)),W,H/2,Vector((0,-1,0))),(Vector((0,D,H/2)),Vector((-1,0,0)),Vector((0,0,1)),W,H/2,Vector((0,1,0))),(Vector((0,0,H)),Vector((1,0,0)),Vector((0,1,0)),W,D,Vector((0,0,1))),(Vector((-W,0,H/2)),Vector((0,-1,0)),Vector((0,0,1)),D,H/2,Vector((-1,0,0))),(Vector((W,0,H/2)),Vector((0,1,0)),Vector((0,0,1)),D,H/2,Vector((1,0,0)))]
    for c,u,v,a,b,n in faces:   # جسم داخلي معتم ثم أغصان مشذبة عليه
        P=[c-u*a*.96-v*b*.98-n*.05,c+u*a*.96-v*b*.98-n*.05,c+u*a*.96+v*b*.98-n*.05,c-u*a*.96+v*b*.98-n*.05];L.quad(P,[n]*4,[(.60,.60),(.72,.60),(.72,.68),(.60,.68)],[(.42,.42,.42)]*2+[(.6,.6,.6)]*2)
        nu,nv=max(1,round(a*2/.34)),max(1,round(b*2/.34))
        for i in range(nu):
            for j in range(nv):
                o=c+u*(-a+2*a*(i+.5)/nu+random.uniform(-.05,.05))+v*(-b+2*b*(j+.5)/nv+random.uniform(-.05,.05));t=random.uniform(0,6.28);x=u*math.cos(t)+v*math.sin(t);y=-u*math.sin(t)+v*math.cos(t);s=.27;y2=y+n*random.uniform(.15,.5);k=(.62+.45*max(0,min(1,o.z/H)))*random.uniform(.85,1.15);e=.006;us=[(.5+e,e),(1-e,e),(1-e,.5-e),(.5+e,.5-e)];N=(n+Vector((0,0,.25))).normalized();L.quad([o-x*s-y2*s,o+x*s-y2*s,o+x*s+y2*s,o-x*s+y2*s],[N]*4,us,[(k,k,k)]*4)
    return None,L
def bed(seed):
    """حوض زهور"""
    random.seed(seed);L=G();cen=Vector((0,0,.1))
    for i in range(46):
        a=i*2.39996;r=math.sqrt((i+.5)/46)*1.05;o=Vector((r*math.cos(a),r*math.sin(a)*.62,-.05));up=Vector((random.uniform(-.4,.4),random.uniform(-.4,.4),1));k='c' if i%5<3 else 'd';card(L,o,up,.46,.42,k,cen,1.2,.5,1.0,[(1,1,1),(1.25,1.15,.35),(1.2,.75,1.25)][seed%3] if k=='c' else (1,1,1))
    return None,L
O={}
def put(n,near,far):
    for k,(T,L) in(('n',near),('f',far)):O[n+k]=dict(l=L.pack(),**({'t':T.pack()} if T else {}))
put('neem',broad(3,'a',7,3.0,2.5,4.9,640,.98),broad(3,'a',7,3.0,2.5,4.9,92,2.25,True))
put('neem2',broad(8,'a',7,2.6,2.9,5.2,640,.95,tint=(1.05,1.02,.85)),broad(8,'a',7,2.6,2.9,5.2,90,2.2,True,tint=(1.05,1.02,.85)))
put('ficus',broad(5,'b',5,1.75,1.65,3.75,480,.74,tr=.12,limb=4,bark=(.40,.35,.29)),broad(5,'b',5,1.75,1.65,3.75,74,1.5,True,tr=.12,limb=4,bark=(.40,.35,.29)))
put('date',date(4),date(4,far=True));put('wash',date(6,9.6,wash=True),date(6,9.6,True,wash=True))
put('boug',bush(7,'c',.95,1.45,64,.80,(.80,.74,.80)),bush(7,'c',.95,1.45,18,1.35,(.72,.66,.72)));put('shrub',bush(9,'d',.72,.95,40,.72),bush(9,'d',.72,.95,11,1.2));put('hedge',hedge(2),hedge(2))
put('bedp',bed(0),bed(0));put('bedy',bed(1),bed(1))
json.dump(O,open('/home/claude/work/b5/t/veg.json','w'),separators=(',',':'));print({k:v['l']['t']+(v['t']['t'] if 't' in v else 0) for k,v in O.items()});import os;print(os.path.getsize('/home/claude/work/b5/t/veg.json')//1024,'KB')
