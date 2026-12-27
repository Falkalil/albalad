from mods import *
import mods
PC='#e3bf86';PF='#f0d6a4';PD='#c9a468';GLS='#2c3a44'
S.update(P=dict(w=PC,t=PD,f=PF,al='#3a2a1c'),Q=dict(w='#b5aea1',t='#a49d90',f='#c9c3b6',al='#23282c'),K=dict(w='#2b2928',t='#1f1d1c',f='#5b5651',al='#8a7a5c'),S=dict(w='#d6d2c8',t='#b9b4a8',f='#ebe7dd',al='#4a4d50'))
def arch(x,w,z0,zs,zt,n=1):
    """عقد مدبب: أضلاعه بقوس"""
    P=[(x-w/2,z0)]
    for i in range(n+1):t=i/n;P.append((x-w/2+w/2*(1-(1-t)**1.0),zs+(zt-zs)*math.sin(t*math.pi/2)**.8 if n>1 else zs+(zt-zs)*t))
    R=[(2*x-a,b) for a,b in P[::-1]];return P+R[1:]
def wallhole(q,H,Os,c,y=0,mat='plas'):
    """جدار بفتحات متعددة الأضلاع عبر تثليث بلندر"""
    from mathutils.geometry import tessellate_polygon
    out=[Vector((-2,0,0)),Vector((2,0,0)),Vector((2,0,H)),Vector((-2,0,H))]
    L=[out]+[[Vector((a,0,b)) for a,b in o] for o in Os];A=[v for l_ in L for v in l_]
    for t in tessellate_polygon([[Vector((v.x,v.z,0)) for v in l_] for l_ in L]):
        p=[(A[i].x,y,A[i].z) for i in t];cr=(p[1][0]-p[0][0])*(p[2][2]-p[0][2])-(p[1][2]-p[0][2])*(p[2][0]-p[0][0]);q.poly(p if cr>0 else p[::-1],mat,c)
def reveal(q,o,d,c,y=0):
    n=len(o);cx=sum(a for a,_ in o)/n;cz=sum(b for _,b in o)/n
    for i in range(n):
        a,b=o[i],o[(i+1)%n];P=[(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+d,b[1]),(a[0],y+d,a[1])];v=(Vector(P[1])-Vector(P[0])).cross(Vector(P[3])-Vector(P[0]));m=Vector(((a[0]+b[0])/2-cx,0,(a[1]+b[1])/2-cz));q.poly(P if v.dot(m)<0 else P[::-1],'plas',c)
def ring(q,o,w,h,c,y=0,closed=True):
    """إطار بارز حول الفتحة"""
    n=len(o);cx=sum(a for a,_ in o)/n;cz=sum(b for _,b in o)/n;N=[]
    for i in range(n):
        a,b,d=Vector(o[i-1]),Vector(o[i]),Vector(o[(i+1)%n]);e=(b-a).normalized();f=(d-b).normalized();n1=Vector((e.y,-e.x));n2=Vector((f.y,-f.x))
        if n1.dot(Vector((o[i][0]-cx,o[i][1]-cz)))<0 and n2.dot(Vector((o[i][0]-cx,o[i][1]-cz)))<0:n1,n2=-n1,-n2
        m=(n1+n2).normalized();N.append(b+m*(w/max(.45,m.dot(n1))))
    for i in range(n if closed else n-1):
        j=(i+1)%n;a,b=o[i],o[j];A,B=N[i],N[j];F=[(a[0],y-h,a[1]),(b[0],y-h,b[1]),(B.x,y-h,B.y),(A.x,y-h,A.y)];v=(Vector(F[1])-Vector(F[0])).cross(Vector(F[2])-Vector(F[0]));q.poly(F if v.y<0 else F[::-1],'plas',c)
        for (p,r),s in(((a,b),-1),(((A.x,A.y),(B.x,B.y)),1)):
            P=[(p[0],y-h,p[1]),(r[0],y-h,r[1]),(r[0],y,r[1]),(p[0],y,p[1])];v=(Vector(P[1])-Vector(P[0])).cross(Vector(P[2])-Vector(P[0]));m=Vector(((p[0]+r[0])/2-cx,0,(p[1]+r[1])/2-cz))*s;q.poly(P if v.dot(m)>0 else P[::-1],'plas',c)
def pane(q,o,y,lit,mull,c=GLS,cur=True):
    g=(1.3,.9,.46) if lit else (.015,.018,.022);P=[(a,y,b) for a,b in o];v=(Vector(P[1])-Vector(P[0])).cross(Vector(P[2])-Vector(P[1]));q.poly(P if v.y<0 else P[::-1],'glass',c if not lit else '#8a7a58',g)
    x0=min(a for a,_ in o);x1=max(a for a,_ in o);z0=min(b for _,b in o);z1=max(b for _,b in o);zs=sorted(b for _,b in o)[2]
    for x in mull[0]:t=abs(x-(x0+x1)/2)/((x1-x0)/2);bx(q,x-.03,x+.03,y-.07,y,z0,z1-(z1-zs)*t-.02,c=mull[2],sk='tb')
    for z in mull[1]:bx(q,x0,x1,y-.06,y,z-.03,z+.03,c=mull[2],sk='nwe')
    for a in(x0,x1-.05):bx(q,a,a+.05,y-.07,y,z0,zs,c=mull[2],sk='tb')
    bx(q,x0,x1,y-.07,y,z0,z0+.06,c=mull[2],sk='n')
def post(k):
    q=M();H=3.6;lit=k in(1,6);s=S['P'];o=arch(0,1.9,.72,2.05,3.22,5);wallhole(q,H,[o],PC);reveal(q,o,.34,PF);ring(q,o,.17,.13,PF);ring(q,[(a*1.23,b+(.0 if b<1 else .10*(b-.72))) for a,b in o],.05,.07,PD)
    pane(q,o,.34,lit,([0,-.48,.48],[2.02,1.35],s['al']));bx(q,-1.28,1.28,-.26,0,.50,.62,c=PF,sk='n');bx(q,-1.18,1.18,-.17,0,.40,.50,c=PD,sk='n')
    for x in(-1.0,1.0):bx(q,x-.09,x+.09,-.20,0,.18,.40,c=PF,sk='n')
    bx(q,-2,2,-.16,0,-.02,.13,c=PF,sk='nwe');bx(q,-2,2,-.09,0,.13,.20,c=PD,sk='nwe')
    for x in(-2,1.86):bx(q,x,x+.14,-.07,0,.2,3.58,c=PF,sk='ntb')
    if k in(3,5):  # شيش خشبي مفتوح
        for sg in(-1,1):
            a,b=(-1.72,-1.10) if sg<0 else (1.10,1.72);bx(q,a,b,-.09,-.03,.72,2.06,c='#5a3a22')
            for i in range(10):z=.80+i*.125;q.poly([(a+.06,-.092,z),(b-.06,-.092,z),(b-.06,-.118,z+.09),(a+.06,-.118,z+.09)],'plas','#7a5230')
    if k in(2,):ac(q,1.42,.62,-.42)
    return q
def queen(k):
    q=M();H=3.6;lit=k in(1,4,6);F='#d3cdc0';sp='#a8a194'
    for i in range(4):
        x0=-2+i;L=lit and i==(k*3)%4;q.poly([(x0,.42,.78),(x0+1,.42,.78),(x0+1,.42,3.6),(x0,.42,3.6)],'glass','#33424d' if not L else '#8a7a58',(1.2,.85,.45) if L else (.015,.02,.025))
        if (k+i)%3==0:q.poly([(x0+.1,.415,2.1),(x0+.9,.415,2.1),(x0+.9,.415,3.6),(x0+.1,.415,3.6)],'plas','#cfc8b8',(.5,.36,.2) if L else (0,0,0))
        bx(q,x0+.10,x0+.90,.36,.42,.78,.84,c='#23282c',sk='n');bx(q,x0+.10,x0+.90,.37,.42,1.72,1.77,c='#23282c',sk='nwe')
    bx(q,-2,2,.06,.42,-.02,.70,c=sp,sk='nwe');bx(q,-2,2,.0,.42,.70,.80,c=F,sk='nwe');bx(q,-2,2,.02,.42,-.02,.07,c=F,sk='nwe')
    for i in range(5):
        x=-2+i;a,b=max(-2,x-.10),min(2,x+.10);bx(q,a,b,-.22,.42,-.02,3.6,c=F,sk='ntb');bx(q,max(-2,x-.05),min(2,x+.05),-.27,-.22,-.02,3.6,c='#bdb6a8',sk='ntb')
    return q
def conc(k):
    q=M();H=3.6;r=random.Random(k);bx(q,-2,2,.03,.05,-.02,3.6,c='#8d867a',sk='nwe')
    for x0,x1 in((-1.985,-.01),(.01,1.985)):
        for z0,z1 in((.015,1.785),(1.815,3.585)):
            v=.93+r.random()*.1;c=tuple(min(1,a*v) for a in lin('#d8d1c3'));q.box(x0,x1,0,.04,z0,z1,'plas',c,skip='n')
            for ox in(.18,x1-x0-.18):
                for oz in(.18,z1-z0-.18):bx(q,x0+ox-.025,x0+ox+.025,-.003,0,z0+oz-.025,z0+oz+.025,c='#a29a8c',sk='n')
    return q
def brickw(q,H,holes,k,c0='#3a3432'):
    r=random.Random(k);cell(q,H,holes,'#262321');bh=.10;bw=.40
    for j in range(int(H/bh)):
        z=j*bh;x=-2-(j%2)*bw/2
        while x<2:
            a,b=max(-2,x+.006),min(2,x+bw-.006);x+=bw
            if b-a<.03:continue
            if any(a<h[1] and b>h[0] and z+bh*.6>h[2] and z+bh*.4<h[3] for h in holes):continue
            v=.75+r.random()*.6;q.poly([(a,-.012,z+.006),(b,-.012,z+.006),(b,-.012,z+bh-.006),(a,-.012,z+bh-.006)],'plas',tuple(x_*v for x_ in lin(c0)))
def sama(k):
    q=M();H=3.6;lit=k in(2,5)
    if k in(3,7):h=[]
    else:h=[(-1.30,-.55,.5,3.1),(.55,1.30,.5,3.1)]
    brickw(q,H,h,k)
    for a,b,z0,z1 in h:
        o=[(a,z0),(b,z0),(b,z1),(a,z1)];reveal(q,o,.42,'#4a4440');pane(q,o,.42,lit and a<0,([(a+b)/2],[1.8],'#8a7a5c'),c='#3a4a52');ring(q,o,.10,.16,'#8c8074');bx(q,a-.16,b+.16,-.30,0,z0-.12,z0,c='#a0948a',sk='n')
        bx(q,a-.16,b+.16,-.46,0,z1+.10,z1+.20,c='#a0948a',sk='n')
        for i in range(5):x=a+(b-a)*(i+.5)/5;bx(q,x-.012,x+.012,-.07,-.045,z0,z1,c='#17181a',sk='ntb')
        for z in(1.2,2.4):bx(q,a,b,-.075,-.045,z-.015,z+.015,c='#17181a',sk='nwe')
    for x in(-2,1.78):bx(q,x,x+.22,-.24,0,-.02,3.6,c='#322d2b',sk='ntb')
    bx(q,-.16,.16,-.14,0,-.02,3.6,c='#322d2b',sk='ntb') if h else None;bx(q,-2,2,-.30,0,3.38,3.6,c='#8c8074',sk='nwe')
    return q
def fais(k):
    q=M();H=3.6;lit=k%3==0;q.poly([(-2,.30,-.02),(2,.30,-.02),(2,.30,3.6),(-2,.30,3.6)],'glass','#3a474d' if not lit else '#8a7a58',(1.0,.72,.38) if lit else (.02,.025,.03))
    for i in range(12):
        z=.02+i*.30;P=[(-2,-.30,z),(2,-.30,z),(2,-.02,z+.17),(-2,-.02,z+.17)];c='#d9d6cd' if i%2 else '#cfcbc1';q.poly(P,'plas',c);q.poly(P[::-1],'plas','#a7a397');q.poly([(-2,-.30,z-.035),(2,-.30,z-.035),(2,-.30,z),(-2,-.30,z)],'plas','#efece4')
    for x in(-2,-.67,.67,1.93):bx(q,x,x+.07,-.34,.30,-.02,3.6,c='#8d8a82',sk='ntb')
    return q
def gpost(k):
    """دور البريد الأرضي: رواق بعقود مدببة"""
    q=M();H=4.2;s=S['P'];o=arch(0,2.7,0,2.35,3.72,6);wallhole(q,H,[o],PC);reveal(q,o,.85 if k!=0 else .5,PF);ring(q,o[1:-1] if 0 else o,.2,.15,PF)
    for x in(-2,1.6):bx(q,x,x+.4,-.12,0,0,.55,c='#a98a58',sk='nwe' if 0 else 'n');bx(q,x,x+.4,-.10,0,2.25,2.42,c=PF,sk='n')
    y=.85
    if k in(1,3):
        y=.85;pane(q,o,y,k==1,([0,-.9,.9],[2.35,1.0],s['al']));bx(q,-1.35,1.35,y-.3,y,0,.75,c='#c9b083',sk='n')
        if k==3:
            for i in range(11):x=-1.2+i*.24;bx(q,x-.014,x+.014,.35,.38,0,2.6+ .9*(1-abs(x)/1.3),c='#2a2420',sk='tb')
            for z in(.25,1.3,2.35):bx(q,-1.34,1.34,.34,.39,z-.02,z+.02,c='#2a2420',sk='nwe')
    elif k==2:
        q.poly([(-1.35,y,0),(1.35,y,0),(1.35,y,3.7),(-1.35,y,3.7)],'plas','#c8a873')
        for i in range(4):  # صناديق بريد
            for j in range(4):x=-.98+i*.49;z=.8+j*.36;bx(q,x+.02,x+.45,y-.06,y,z+.02,z+.33,c='#8d6a34',sk='n');bx(q,x+.12,x+.35,y-.066,y-.06,z+.22,z+.25,c='#1f160c',sk='n')
        bx(q,-1.1,1.1,y-.12,y,.68,.78,c=PF,sk='n')
    else:  # بوابة
        y=.5;pane(q,[p for p in o if p[1]>2.3] and arch(0,2.7,2.42,2.43,3.72,6),y,True,([-.45,.45,0],[],s['al']))
        q.poly([(-1.35,y+.1,0),(1.35,y+.1,0),(1.35,y+.1,2.4),(-1.35,y+.1,2.4)],'plas','#2a1a10')
        for i in range(2):
            a=-1.32+i*1.33;bx(q,a,a+1.31,y,y+.08,.03,2.36,c='#5a3519',sk='n')
            for z0,z1 in((.15,.75),(.87,1.5),(1.62,2.24)):
                for c_ in(0,1):u=a+.12+c_*.56;bx(q,u,u+.50,y-.035,y,z0,z1,c='#7a4a26',sk='n');bx(q,u+.09,u+.41,y-.06,y-.035,z0+.08,z1-.08,c='#5f3a1d',sk='n')
        for x in(-.09,.06):bx(q,x,x+.035,y-.13,y-.05,.95,1.45,c='#d0a84a')
        bx(q,-1.35,1.35,y-.12,y+.1,2.36,2.46,c=PF,sk='n');bx(q,-1.75,1.75,-.75,0,0,.13,c='#cdb48a',sk='nb');bx(q,-1.6,1.6,-.40,0,.13,.26,c='#d8c29a',sk='nb')
    bx(q,-2,2,-.22,0,3.98,4.2,c=PF,sk='nwe');bx(q,-2,2,-.13,0,3.88,3.98,c=PD,sk='nwe')
    return q
def gsama(k):
    q=M();H=4.2
    if k==0:
        h=[(-1.5,1.5,0,3.1)];brickw(q,H,h,5);o=[(-1.5,0),(1.5,0),(1.5,3.1),(-1.5,3.1)];reveal(q,o,.7,'#8c8074');ring(q,o,.24,.22,'#a0948a');q.poly([(-1.5,.7,0),(1.5,.7,0),(1.5,.7,3.1),(-1.5,.7,3.1)],'glass','#4a5a60',(1.1,.8,.42))
        for x in(-1.5,-.76,-.03,.70,1.43):bx(q,x,x+.07,.60,.7,0,3.1,c='#a98d55',sk='ntb')
        for z in(.02,2.3,3.02):bx(q,-1.5,1.5,.61,.7,z,z+.08,c='#a98d55',sk='nwe')
        for x in(-.12,.12):bx(q,x-.018,x+.018,.50,.55,.9,1.6,c='#d9bd7a')
        bx(q,-1.95,1.95,-1.5,0,3.36,3.56,c='#a0948a',sk='n');bx(q,-.3,.3,-1.0,-.6,3.34,3.36,c='#ffffff',g=(3,2.3,1.3));bx(q,-1.8,1.8,-.7,0,0,.14,c='#8c8074',sk='nb')
    else:
        h=[(-1.4,-.5,1.3,3.3),(.5,1.4,1.3,3.3)] if k!=3 else [];brickw(q,H,h,20+k)
        for a,b,z0,z1 in h:
            o=[(a,z0),(b,z0),(b,z1),(a,z1)];reveal(q,o,.42,'#4a4440');pane(q,o,.42,k==1,([(a+b)/2],[2.3],'#8a7a5c'),c='#3a4a52');ring(q,o,.10,.16,'#8c8074');bx(q,a-.16,b+.16,-.30,0,z0-.12,z0,c='#a0948a',sk='n')
            for i in range(6):x=a+(b-a)*(i+.5)/6;bx(q,x-.014,x+.014,-.07,-.04,z0,z1,c='#17181a',sk='ntb')
    if k:bx(q,-2,2,-.12,0,0,.85,c='#8c8074',sk='nwe');bx(q,-2,2,-.16,0,.85,.95,c='#a0948a',sk='nwe')
    for x in(-2,1.78):bx(q,x,x+.22,-.24,0,0,4.2,c='#322d2b',sk='ntb')
    bx(q,-2,2,-.32,0,3.95,4.2,c='#8c8074',sk='nwe');return q
if __name__=='__main__':
    OUT='../b5/t/';J=json.load(open(OUT+'mods.json'));T={}
    J={k:v for k,v in J.items() if k[0] in 'ABCG'};n0=len(json.dumps(J))
    for st,f in(('P',post),('Q',queen),('K',sama),('S',fais),('O',conc)):
        L=[f(k) for k in range(8)];mods.atlas(L,4,3.6,'m'+st)
        for k in range(8):J[st+str(k)]=pack(smooth(bake(L[k],.9,32,1.3,False),30),0,(0,0),.42);T[st+str(k)]=sum(len(base64.b64decode(g['i'])) for g in J[st+str(k)]['g'])//6
    for st,f in(('H',gpost),('J',gsama)):
        L=[f(k) for k in range(4)];mods.atlas(L,4,4.2,'m'+st)
        for k in range(4):J[st+str(k)]=pack(smooth(bake(L[k],.9,32,1.3,False),30),0,(0,0),.42);T[st+str(k)]=sum(len(base64.b64decode(g['i'])) for g in J[st+str(k)]['g'])//6
    json.dump(J,open(OUT+'mods.json','w'),separators=(',',':'));print(T,n0//1024,len(json.dumps(J))//1024,'KB')
