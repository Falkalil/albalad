from core import *
# عناصر ميدان البيعة: نافورة ومعلم من تصميم أصلي، وسور مسنن وساريتان وجدار من حجر المنقبي
def fountain():
    """نافورة نجمية من تصميمي: حوض ثماني بدرجتين وقناديل ماء مقوّسة"""
    m=M();st='#efe6d4';tq=['#1f7d86','#e9dfc8','#2b5f8f','#d9a441'];wt=(.12,.30,.34)
    def octs(R,z,ph=0):
        P=[]
        for i in range(16):t=ph+i*math.pi/8;r=R if i%2==0 else R*.765;P.append((r*math.cos(t),r*math.sin(t),z))
        return P
    def tier(R,z0,z1,Ri,zw,k):
        A,B,C,D=octs(R,z0),octs(R,z1),octs(Ri,z1),octs(Ri,zw)
        for i in range(16):
            j=(i+1)%16;m.poly([A[i],A[j],B[j],B[i]],'conc',st,(.35,.28,.16));m.poly([B[i],B[j],C[j],C[i]],'conc','#f7f0e2',(.2,.16,.1));m.poly([D[i],C[i],C[j],D[j]],'conc','#5fa6ab',wt)
            a,b=Vector(A[i]),Vector(A[j]);n=int((b-a).length/.30);u=(b-a)/(n);nn=Vector((u.y,-u.x,0)).normalized()*.012
            for q in range(n):
                for w in range(2):
                    c=a+u*(q+.5)+nn+Vector((0,0,z1-z0))*(.32+.30*w);h=.10;U=u.normalized()*h;Z=Vector((0,0,h));m.poly([c-U,c-Z,c+U,c+Z],'conc',tq[(q+w+i+k)%4],(.05,.05,.04))
            m.poly([D[i],D[j],(0,0,zw)],'glass','#2f8d96',wt)
    tier(8.2,0,.85,7.6,.6,0);tier(4.3,.6,1.75,3.8,1.5,1)
    m.lathe(0,0,[(1.1,1.5),(.9,2.1),(1.5,2.5),(1.55,2.62),(1.35,2.62),(.5,2.35),(.25,2.5),(.2,3.1),(0,3.2)],16,'conc',st,g=(.3,.24,.14))
    W=lambda P,r=.02,g=(.35,.5,.55):m.obj(curve(P,r,6,bres=1),'glass','#cfeaf0',g)
    for i in range(16):
        t=i*math.pi/8;c,s=math.cos(t),math.sin(t);W([(6.9*c,6.9*s,.6),(5.9*c,5.9*s,2.5),(4.9*c,4.9*s,2.9),(3.5*c,3.5*s,1.5)])
    for i in range(8):t=i*math.pi/4+.39;c,s=math.cos(t),math.sin(t);W([(3.2*c,3.2*s,1.5),(2.6*c,2.6*s,3.3),(1.9*c,1.9*s,3.8),(1.0*c,1.0*s,2.6)])
    for k,(r,h) in enumerate(((0,6.2),(.35,4.6),(.35,4.6),(.35,4.6))):t=k*2.09;x,y=r*math.cos(t),r*math.sin(t);m.lathe(x,y,[(.05,2.9),(.10,h*.7),(.16,h-.3),(.05,h),(0,h+.05)],7,'glass','#dff2f5',g=(.4,.55,.6))
    for i in range(8):t=i*math.pi/4+.2;m.lathe(5.6*math.cos(t),5.6*math.sin(t),[(.16,.61),(0,.63)],8,'emis','#fff0c8',g=(3,2.6,1.6))
    return m
def lantern():
    """معلم أصلي: فانوس روشان خشبي مضاء على قاعدة من حجر المنقبي"""
    m=M();w='#5a3522';w2='#7a4b2f';n=6;ap=math.cos(math.pi/6)
    for i,(r,h) in enumerate(((4.2,.35),(3.7,.7),(3.2,1.05))):m.lathe(0,0,[(r,h-.35 if i else 0),(r,h),(0,h)],6,'conc','#dcd0b8',g=(.22,.17,.1))
    m.lathe(0,0,[(2.5,1.05),(2.35,3.4),(2.6,3.6),(2.6,3.85),(0,3.85)],6,'stone','#fff0d2',g=(.35,.27,.15))
    def prism(R,z0,z1,rows,cols):
        for k in range(6):
            a,b=[Vector((R*math.cos(k*math.pi/3+q),R*math.sin(k*math.pi/3+q),0)) for q in(0,math.pi/3)];L=(b-a).length;u=(b-a)/L;nn=Vector((u.y,-u.x,0))
            T=Matrix(((u.x,-nn.x,0,a.x),(u.y,-nn.y,0,a.y),(0,0,1,0),(0,0,0,1)));q=M()
            q.poly([(0,.16,z0),(L,.16,z0),(L,.16,z1),(0,.16,z1)],'glass','#c98a3a',(1.5,.95,.40))
            for x in(0,L):q.box(x-.10,x+.10,-.06,.12,z0,z1,'wood',w)
            for i in range(1,cols):x=L*i/cols;q.box(x-.035,x+.035,0,.10,z0,z1,'wood',w2,skip='ntb')
            for j in range(rows+1):z=z0+(z1-z0)*j/rows;q.box(0,L,-.03,.12,z-.07,z+.07,'wood',w,skip='nwe')
            cw=L/cols;ch=(z1-z0)/rows
            for i in range(cols):
                for j in range(rows):
                    x0,zz=i*cw,z0+j*ch
                    if j==rows-1:
                        for t in range(6):
                            a0,a1=math.pi*t/6,math.pi*(t+1)/6;r=cw/2-.035;cx=x0+cw/2;cz=zz+ch-.07-r-.05
                            q.poly([(cx+r*math.cos(a1),.03,cz+r*math.sin(a1)),(cx+r*math.cos(a0),.03,cz+r*math.sin(a0)),(cx+r*math.cos(a0),.03,zz+ch-.07),(cx+r*math.cos(a1),.03,zz+ch-.07)],'wood',w2)
                    else:
                        N=max(2,round(ch/.22))
                        for t in range(N):
                            for sg in(1,-1):
                                za,zb=zz+ch*t/N,zz+ch*(t+1)/N;xa,xb=(x0,x0+cw)[::sg];h=.022;P=[(xa,.05,za-h),(xb,.05,zb-h),(xb,.05,zb+h),(xa,.05,za+h)];q.poly(P if sg>0 else P[::-1],'wood',w2)
            m.add(q,T)
    prism(2.2,4.1,6.9,3,4);m.lathe(0,0,[(2.2,3.85),(2.5,4.0),(2.5,4.12),(2.2,4.14)],6,'wood',w)
    m.lathe(0,0,[(2.2,6.86),(2.75,7.1),(2.8,7.3),(2.0,7.5),(1.7,7.55)],6,'wood',w);prism(1.6,7.6,9.9,3,3);m.lathe(0,0,[(1.6,9.86),(2.1,10.1),(2.15,10.28),(1.5,10.5),(1.15,10.55)],6,'wood',w);prism(1.0,10.6,12.0,2,2)
    m.lathe(0,0,[(1.0,11.96),(1.45,12.15),(1.45,12.3),(.9,12.8),(.45,13.6),(.12,14.3),(0,14.4)],6,'wood',w2);m.lathe(0,0,[(.05,14.2),(.05,14.7),(.16,14.85),(.05,15.0),(.03,15.5),(0,15.6)],8,'metal','#b8863f')
    return m
def merlon():
    """قطعة سور ٢ م بشرفات مثلثة"""
    m=M();c='#dcc9a4';m.box(-1,1,-.14,.14,0,.75,'conc',c,(.10,.08,.05),skip='b');m.box(-1,1,-.19,.19,.75,.85,'conc','#e6d6b5')
    for i in range(5):
        x=-.8+i*.4
        for a,b,y,s in((.17,.02,-.09,1),(.17,.02,.09,-1)):P=[(x-a,y,.85),(x+a,y,.85),(x+a*.75,y,1.05),(x,y,1.32),(x-a*.75,y,1.05)];m.poly(P[::s],'conc',c,(.08,.06,.04))
        for p,q in(((x+.17,.85),(x+.1275,1.05)),((x+.1275,1.05),(x,1.32)),((x,1.32),(x-.1275,1.05)),((x-.1275,1.05),(x-.17,.85))):m.poly([(p[0],-.09,p[1]),(p[0],.09,p[1]),(q[0],.09,q[1]),(q[0],-.09,q[1])],'conc',c)
    return m
def pole():
    m=M();m.lathe(0,0,[(1.05,0),(1.05,.25),(.95,.3),(.95,.95),(1.05,1.0),(1.05,1.2),(.3,1.25),(0,1.25)],20,'conc','#e6d6b0',g=(.12,.1,.06));m.lathe(0,0,[(.17,1.2),(.15,8),(.12,15),(.08,21.5),(.14,21.6),(.14,21.75),(0,21.85)],10,'metal','#c9cbc9');m.lathe(0,0,[(.22,8.8),(.22,9.0),(.15,9.05)],10,'metal','#8d9092');return m
def vault():
    """جدار مقبّى من حجر المنقبي"""
    m=M();r=random_=__import__('random').Random(4);L=4.2;R=1.55;H=1.9
    pr=[(-R,0),(-R,H)]+[(-R*math.cos(t),H+R*.8*math.sin(t)) for t in[math.pi*i/12 for i in range(1,12)]]+[(R,H),(R,0)];S=[0];
    for a,b in zip(pr,pr[1:]):S.append(S[-1]+math.dist(a,b))
    def at(s):
        for i in range(len(pr)-1):
            if s<=S[i+1]+1e-6:t=(s-S[i])/(S[i+1]-S[i]);a,b=pr[i],pr[i+1];return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,Vector((-(b[1]-a[1]),0,b[0]-a[0])).normalized()
    m.poly([(x*.97,0,z*.985) for x,z in pr[::-1]],'stone','#cdb890');m.poly([(x*.97,L,z*.985) for x,z in pr],'stone','#cdb890')
    for a,b in zip(pr,pr[1:]):m.poly([(a[0]*.985,0,a[1]*.99),(a[0]*.985,L,a[1]*.99),(b[0]*.985,L,b[1]*.99),(b[0]*.985,0,b[1]*.99)],'stone','#a08a62')
    n=round(S[-1]/.27);k=0
    for i in range(n):
        s0,s1=S[-1]*i/n,S[-1]*(i+1)/n;y=-r.random()*.2
        while y<L:
            w=r.uniform(.28,.5);y0,y1=max(0,y),min(L,y+w);y+=w
            if y1-y0<.06:continue
            c=['#d9c49a','#cbb286','#e4d3ae','#bfa677','#d2bd94'][r.randrange(5)];d=r.uniform(.02,.09);g=.018;x0,z0,n0=at(s0+g);x1,z1,n1=at(s1-g)
            A=[Vector((x0,y0+g,z0)),Vector((x0,y1-g,z0)),Vector((x1,y1-g,z1)),Vector((x1,y0+g,z1))];B=[A[0]+n0*d*.6,A[1]+n0*d,A[2]+n1*d*.8,A[3]+n1*d];m.poly(B[::-1],'stone',c,(.12,.09,.05))
            for a in range(4):m.poly([A[a],B[a],B[(a+1)%4],A[(a+1)%4]][::-1],'stone','#a8926a')
    for (xa,za) in((-R*.94,0),):
        z=0;row=0
        while z<H+R*.75:
            hw=R if z<H else R*math.sqrt(max(0,1-((z-H)/(R*.8))**2));x=-hw+(row%2)*-.12
            while x<hw-.05:
                w=r.uniform(.26,.44);a,b=max(-hw,x),min(hw,x+w);x+=w
                if b-a>.08:m.box(a+.015,b-.015,-r.uniform(.03,.08),0,z+.015,z+.25,'stone',['#d9c49a','#cbb286','#e4d3ae','#bfa677'][r.randrange(4)],(.12,.09,.05),skip='n')
            z+=.265;row+=1
    return m
