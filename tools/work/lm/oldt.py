from fam import *
A='#ded6cc';B_='#b3aaa0';C_='#7d756c';K_='#17120f'
def bar(q,x0,z0,x1,z1,w,y0,y1,c,m='plas'):
    L=math.hypot(x1-x0,z1-z0);nx,nz=-(z1-z0)/L*w/2,(x1-x0)/L*w/2;P=[(x0+nx,z0+nz),(x1+nx,z1+nz),(x1-nx,z1-nz),(x0-nx,z0-nz)]
    q.poly([(a,y0,b) for a,b in P[::-1]],m,c)
    for i in(0,2):a,b=P[i],P[(i+1)%4];q.poly([(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])],m,c)
def lattice(q,x0,x1,z0,z1,y,c,s=.085,w=.02):
    """شبك معيّن حقيقي"""
    W,H=x1-x0,z1-z0;n=int((W+H)/s)
    for i in range(1,n):
        t=i*s
        a=(x0+max(0,t-H),z0+min(t,H));b=(x0+min(t,W),z0+max(0,t-W));bar(q,*a,*b,w,y-.012,y,c)
        a=(x0+max(0,t-H),z1-min(t,H));b=(x0+min(t,W),z1-max(0,t-W));bar(q,*a,*b,w,y-.024,y-.012,c)
def louver(q,x0,x1,z0,z1,y,c,s=.07):
    n=int((z1-z0)/s)
    for i in range(n):z=z0+(z1-z0)*i/n;h=(z1-z0)/n;q.poly([(x0,y-.035,z),(x1,y-.035,z),(x1,y,z+h*.95),(x0,y,z+h*.95)],'plas',c)
def pan(q,x0,x1,z0,z1,y,c,d=B_,b=.045):
    """حشوة منقوشة"""
    bx(q,x0,x1,y-.012,y,z0,z1,c=d,sk='n');I=b;O=[(x0+I,z0+I),(x1-I,z0+I),(x1-I,z1-I),(x0+I,z1-I)];J=[(x0+I*2,z0+I*2),(x1-I*2,z0+I*2),(x1-I*2,z1-I*2),(x0+I*2,z1-I*2)]
    for i in range(4):a,b_,e,f=O[i],O[(i+1)%4],J[(i+1)%4],J[i];q.poly([(a[0],y-.012,a[1]),(b_[0],y-.012,b_[1]),(e[0],y-.04,e[1]),(f[0],y-.04,f[1])],'plas',c)
    q.poly([(a,y-.04,b_) for a,b_ in J],'plas',c)
def rosette(q,x,z,r,y,c,n=10):
    for i in range(n):
        t=2*math.pi*i/n;u,v=math.cos(t),math.sin(t);p=.30*r;T=[(x+u*r*.18,y-.012,z+v*r*.18),(x+u*r*.62+v*p*.6,y-.006,z+v*r*.62-u*p*.6),(x+u*r,y-.004,z+v*r),(x+u*r*.62-v*p*.6,y-.006,z+v*r*.62+u*p*.6)];q.poly(T,'plas',c);q.poly(T[::-1],'plas',c)
    q.lathe  # حلقة
    for i in range(16):
        a,b=2*math.pi*i/16,2*math.pi*(i+1)/16;f=lambda t,R,o:(x+math.cos(t)*R,y-o,z+math.sin(t)*R);q.poly([f(a,r*1.06,.02),f(b,r*1.06,.02),f(b,r*1.2,.02),f(a,r*1.2,.02)],'plas',c);q.poly([f(a,r*1.2,.02),f(b,r*1.2,.02),f(b,r*1.2,0),f(a,r*1.2,0)][::-1],'plas',c)
def dent(q,x0,x1,y,z,c,n=11,h=.09):
    for i in range(n):a=x0+(x1-x0)*(i+.18)/n;b=x0+(x1-x0)*(i+.82)/n;bx(q,a,b,y-.05,y,z-h,z,c=c,sk='nt')
def leaf(q,x0,x1,z0,z1,y,kind):
    f=.055;bx(q,x0,x0+f,y-.04,y+.02,z0,z1,c=A,sk='tb');bx(q,x1-f,x1,y-.04,y+.02,z0,z1,c=A,sk='tb')
    zm=z0+(z1-z0)*.34
    for z in(z0,zm,z1-f):bx(q,x0+f,x1-f,y-.04,y+.02,z,z+f,c=A,sk='we')
    pan(q,x0+f,x1-f,z0+f,zm,y+.015,A)
    q.poly([(x0+f,y+.035,zm+f),(x1-f,y+.035,zm+f),(x1-f,y+.035,z1-f),(x0+f,y+.035,z1-f)],'plas',K_)
    (lattice if kind=='l' else louver)(q,x0+f,x1-f,zm+f,z1-f,y+.008,A)
def vwin(k):
    """شباك علوي خشبي بارز"""
    q=M();y=-.22;x=.72;z0,z1=.92,2.70
    bx(q,-x,x,y+.03,0,z0-.02,z1+.02,c=C_,sk='n')
    if k==2:
        leaf(q,-x+.05,-.01,z0,z1,y,'l');q.poly([(.0,y+.028,z0+.05),(x-.05,y+.028,z0+.05),(x-.05,y+.028,z1),(0,y+.028,z1)],'plas',K_,(.5,.33,.16))
        c=.42  # درفة مفتوحة
        r=M();leaf(r,0,.66,z0,z1,0,'v');q.add(r,Matrix.Translation((x-.04,y-.01,0))@Matrix.Rotation(math.radians(72),4,'Z')@Matrix.Translation((-0.0,0,0)))
    else:leaf(q,-x+.05,-.01,z0,z1,y,'l');leaf(q,.01,x-.05,z0,z1,y,'v' if k else 'l')
    for s in(-1,1):bx(q,s*x-.04,s*x+.04,y-.06,0,z0-.04,z1+.04,c=A,sk='n')
    bx(q,-.86,.86,y-.12,0,z1+.03,z1+.12,c=A,sk='n');bx(q,-.92,.92,y-.20,0,z1+.12,z1+.19,c=B_,sk='n');dent(q,-.82,.82,y-.06,z1+.035,A)
    bx(q,-.86,.86,y-.11,0,z0-.12,z0-.03,c=A,sk='n');bx(q,-.76,.76,y-.04,0,z0-.2,z0-.12,c=B_,sk='n')
    for x_ in(-.58,.58):q.poly([(x_-.05,0,z0-.48),(x_+.05,0,z0-.48),(x_+.05,y,z0-.2),(x_-.05,y,z0-.2)],'plas',B_);[q.poly(P,'plas',C_) for P in([(x_+.05,0,z0-.48),(x_+.05,0,z0-.2),(x_+.05,y,z0-.2)],[(x_-.05,0,z0-.48),(x_-.05,y,z0-.2),(x_-.05,0,z0-.2)])]
    return q
def gwinm(k):
    """شباك أرضي: مشربية بارزة مع قضبان"""
    q=M();y=-.20;x=.64;z0,z1=1.30,2.88
    bx(q,-x,x,y+.03,.02,z0-.02,z1+.02,c=C_,sk='n');leaf(q,-x+.04,-.01,z0,z1,y,'l');leaf(q,.01,x-.04,z0,z1,y,'l' if k else 'v')
    for s in(-1,1):bx(q,s*x-.04,s*x+.04,y-.05,0,z0-.03,z1+.03,c=A,sk='n')
    if k:
        for i in range(6):a=-.52+i*1.04/5;q.lathe(a,y-.10,[(.012,z0),(.012,z1)],5,'plas','#4a4440')
        for z in(z0+.3,(z0+z1)/2,z1-.3):bx(q,-.62,.62,y-.12,y-.09,z-.012,z+.012,c='#4a4440')
    bx(q,-.80,.80,y-.14,0,z1+.02,z1+.11,c=A,sk='n');bx(q,-.86,.86,y-.22,0,z1+.11,z1+.20,c=B_,sk='n');dent(q,-.76,.76,y-.06,z1+.025,A);bx(q,-.80,.80,y-.14,0,z0-.13,z0-.03,c=A,sk='n')
    return q
def door(k,W=.84,zs=2.02,zt=2.87,y=.26):
    """باب منقوش بعقد نصف دائري"""
    q=M();n=5
    for s in(0,1):
        a,b=(-W,-.012) if s==0 else (.012,W);bx(q,a,b,y-.05,y+.02,.04,zs,c=B_,sk='n')
        cs=2 if k==0 else 1;w=(b-a-.10)/cs
        for z0,z1 in(((.14,.62),(.70,1.36),(1.44,1.92)) if k==0 else ((.14,.78),(.86,1.92))):
            for i in range(cs):pan(q,a+.05+i*w+.012,a+.05+(i+1)*w-.012,z0,z1,y-.05,A)
        if k:cx=(a+b)/2;rosette(q,cx,1.39,.20,y-.095,A);rosette(q,cx,.46,.15,y-.095,A)
        for z in(.09,.66,1.40,1.97):
            for i in range(5):x=a+(b-a)*(i+.5)/5;q.lathe  if 0 else bx(q,x-.018,x+.018,y-.075,y-.05,z-.018,z+.018,c='#4c4036',sk='n')
    bx(q,-.045,.045,y-.10,y-.03,.04,zs,c=A,sk='nb')
    for s in(-1,1):
        x=s*.16
        for i in range(10):t=2*math.pi*i/10;u=2*math.pi*(i+1)/10;bar(q,x+.055*math.cos(t),1.12+.055*math.sin(t),x+.055*math.cos(u),1.12+.055*math.sin(u),.016,y-.115,y-.09,'#6b5a34')
    bx(q,-W,W,y-.09,y+.02,zs,zs+.10,c=A,sk='n')
    q.poly([(W*math.cos(math.pi*i/12),y+.0,zs+.10+(zt-zs-.10)*math.sin(math.pi*i/12)) for i in range(13)][::-1],'plas',K_,(.55,.36,.17))
    for i in range(1,9):t=math.pi*i/9;bar(q,.17*math.cos(t),zs+.10+.17*math.sin(t),(W-.05)*math.cos(t),zs+.10+(zt-zs-.14)*math.sin(t),.035,y-.05,y-.01,A)
    for R,w in((.17,.05),(.98,.07),(.6,.025)):
        for i in range(12):
            a,b=math.pi*i/12,math.pi*(i+1)/12;f=(lambda t:(R*math.cos(t),zs+.10+R*math.sin(t))) if R<.2 else (lambda t:(W*R*math.cos(t),zs+.10+(zt-zs-.10)*R*math.sin(t)));bar(q,*f(a),*f(b),w,y-.07,y-.01,A)
    return q
def ros():
    """واجهة روشان: أعمدة ومشربية وعقود"""
    q=M();y=0;n=3;w=2.6/n;X=1.3
    for i in range(n+1):
        x=-X+i*w;x=max(-X+.035,min(X-.035,x));q.lathe(x,-.035,[(.05,.22),(.05,.38),(.032,.45),(.04,.9),(.05,1.05),(.05,1.18),(.030,1.25),(.038,1.6),(.030,1.9),(.05,1.96),(.05,2.06),(.034,2.12),(.034,2.6),(.055,2.72)],7,'plas',A)
    for z,h,d in((.20,.09,.07),(1.05,.08,.06),(1.88,.07,.055),(2.66,.10,.09)):bx(q,-X,X,y-d,y,z,z+h,c=A,sk='n')
    for i in range(n):
        a=-X+i*w+.06;b=a+w-.12;c=(a+b)/2;pan(q,a,b,.31,1.03,y-.004,A);rosette(q,c,.67,.15,y-.046,A);q.poly([(a,y-.004,1.13),(b,y-.004,1.13),(b,y-.004,1.88),(a,y-.004,1.88)],'plas','#2a221c');lattice(q,a,b,1.14,1.87,y-.022,A,.105,.022)
        q.poly([(a,y-.003,1.95),(b,y-.003,1.95),(b,y-.003,2.66),(a,y-.003,2.66)],'plas',B_)
        r=(b-a)/2-.05;zc=2.60-r;P=[(c+r*math.cos(math.pi*t/10),zc+r*math.sin(math.pi*t/10)) for t in range(11)]+[(c-r,1.97),(c+r,1.97)];q.poly([(u,y-.006,v) for u,v in P][::-1],'plas',K_,(.8,.5,.22))
        for t in range(10):bar(q,*P[t],*P[t+1],.045,y-.05,y-.006,A)
        for s in(-1,1):bar(q,c+s*r,1.97,c+s*r,zc,.045,y-.05,y-.006,A)
        for u in(-.5,0,.5):bx(q,c+u*r-.011,c+u*r+.011,y-.03,y-.008,1.97,zc+r*math.sqrt(1-u*u),c=A,sk='ntb')
        for z in(2.12,2.3):bx(q,c-r,c+r,y-.028,y-.010,z-.010,z+.010,c=A,sk='nwe')
    dent(q,-X,X,y-.05,2.95,A,17,.14);bx(q,-X-.04,X+.04,y-.12,y,2.95,3.05,c=B_,sk='n')
    return q
def nwin(k):
    """نوافذ بيت نصيف: w=1.0 وارتفاع 2.85 بعقد"""
    q=M();W=.5;H=2.85;zs=H-.36;y=0
    ar=[(W*math.cos(math.pi*i/10),zs+.36*math.sin(math.pi*i/10)) for i in range(11)]
    for i in range(10):bar(q,*ar[i],*ar[i+1],.07,y-.07,y,A)
    for s in(-1,1):bx(q,s*W-(.07 if s>0 else 0),s*W+(0 if s>0 else .07),y-.07,y,0,zs,c=A,sk='tn')
    if k==0:
        bx(q,-.03,.03,y-.075,y,0,H-.03,c=A,sk='n');bx(q,-W,W,y-.08,y,.98,1.07,c=A,sk='n');bx(q,-W,W,y-.08,y,0,.08,c=A,sk='n')
        for a,b in((-W+.07,-.03),(.03,W-.07)):louver(q,a,b,1.08,zs+.05,y-.015,A,.075);louver(q,a+.06,b-.06,zs+.05,H-.14,y-.015,A,.075);q.poly([(a,y-.012,.08),(b,y-.012,.08),(b,y-.012,.98),(a,y-.012,.98)],'glass','#3a4a55',(.9,.6,.3));bx(q,a,b,y-.05,y-.012,.50,.54,c=A,sk='nwe')
    else:
        for i in range(7):x=-.40+i*.8/6;q.lathe(x,y-.06,[(.014,.92),(.014,zs+.30*math.sqrt(max(0,1-(x/.5)**2)))],5,'plas',B_)
        for z in(1.0,1.35,1.7,2.05,2.4):bx(q,-W,W,y-.075,y-.045,z-.014,z+.014,c=B_,sk='we')
        bx(q,-W,W,y-.08,y,.84,.93,c=A,sk='n')
        for a,b in((-W+.07,-.01),(.01,W-.07)):pan(q,a,b,.05,.84,y-.006,A,b=.03);rosette(q,(a+b)/2,.45,.14,y-.05,A)
    return q
def nkiosk(L):
    q=M();n=3 if L>2 else 1;w=L/n;H=9.2;y=0
    for i in range(n+1):x=-L/2+i*w;x=max(-L/2+.05,min(L/2-.05,x));bx(q,x-.05,x+.05,y-.08,y,.5,H-.5,c=A,sk='ntb')
    for z in(.5,1.5,2.6,4.05,4.35,5.75,6.05,7.2,8.6):bx(q,-L/2,L/2,y-.075,y,z,z+.09,c=A,sk='nwe')
    for i in range(n):
        a=-L/2+i*w+.06;b=a+w-.12;c=(a+b)/2
        for z0,z1,t in((.6,1.5,'x'),(1.6,2.6,'g'),(2.7,4.05,'v'),(4.45,5.75,'r'),(6.15,7.2,'g'),(7.3,8.6,'v')):
            if t=='x':pan(q,a,b,z0,z1,y-.004,A);bar(q,a+.1,z0+.1,b-.1,z1-.1,.05,y-.075,y-.045,A);bar(q,a+.1,z1-.1,b-.1,z0+.1,.05,y-.085,y-.045,A)
            elif t=='g':
                q.poly([(a,y-.006,z0),(b,y-.006,z0),(b,y-.006,z1),(a,y-.006,z1)],'glass','#3a4a55',(.9,.6,.3));bx(q,c-.025,c+.025,y-.05,y-.006,z0,z1,c=A,sk='ntb');bx(q,a,b,y-.045,y-.006,(z0+z1)/2-.02,(z0+z1)/2+.02,c=A,sk='nwe')
            elif t=='v':louver(q,a,b,z0+.02,z1-.02,y-.01,A,.085)
            else:pan(q,a,b,z0,z1,y-.004,A);rosette(q,c,(z0+z1)/2,min(.40,(b-a)*.36),y-.046,A,12)
    dent(q,-L/2,L/2,y-.03,.5,A,int(L*5),.22);return q
def ndoor(W):return door(1,W-.03,2.45,3.10,0)
if __name__=='__main__':
    OUT='../b5/t/';J=json.load(open(OUT+'mods.json'));J={k:v for k,v in J.items() if k[0] not in 'VWDRN'};T={}
    L=dict(V0=vwin(0),V1=vwin(1),V2=vwin(2),W0=gwinm(0),W1=gwinm(1),D0=door(0),D1=door(1),R0=ros(),N0=nwin(0),N1=nwin(1),N2=nkiosk(3.6),N3=nkiosk(1.15),N4=ndoor(.95),N5=ndoor(.75))
    for k,m in L.items():d=pack(smooth(bake(m,.35,32,2,False),30),0,(0,0),.36);J[k]=d;T[k]=sum(len(base64.b64decode(g['i'])) for g in d['g'])//6
    json.dump(J,open(OUT+'mods.json','w'),separators=(',',':'));print(T,len(json.dumps(J))//1024,'KB')
    for nm,ks in():mods.atlas([L[k] for k in ks],4,3.6,nm)
