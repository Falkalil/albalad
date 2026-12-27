"""جدة قديمًا والحج والعيد والكنوز والدرون. الجمل رأسه نحو +x، وبقية القطع واجهتها -y"""
from core import *
from kiosk import bb,pot,heap,Pl,scallop
import random,sys
from mathutils import noise
def mixc(a,b,t):
    h=lambda c:[int(c[i:i+2],16) for i in(1,3,5)];t=max(0,min(1,t));return '#%02x%02x%02x'%tuple(int(x*(1-t)+y*t) for x,y in zip(h(a),h(b)))
def meta(E,res=.05,ratio=.35,th=.3):
    """جسم عضوي من كرات ملتحمة: (x,y,z,rx,ry,rz[,ميل حول y])"""
    mb=bpy.data.metaballs.new('b');mb.resolution=mb.render_resolution=res;mb.threshold=th
    for e in E:
        k=mb.elements.new(type='ELLIPSOID');k.co=e[:3];k.radius=1.;K=1.32;k.size_x,k.size_y,k.size_z=[v*K for v in e[3:6]]
        if len(e)>6:k.rotation=Matrix.Rotation(e[6],4,'Y').to_quaternion()
    o=bpy.data.objects.new('b',mb);bpy.context.collection.objects.link(o);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o,do_unlink=True)
    q=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(q);s=q.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=3;d=q.modifiers.new('d','DECIMATE');d.ratio=ratio;bpy.context.view_layer.update();return q
def add(m,o,mat,cf):
    dg=bpy.context.evaluated_depsgraph_get();me=o.evaluated_get(dg).to_mesh()
    for f in me.polygons:
        P=[tuple(me.vertices[i].co) for i in f.vertices];c=f.center;m.poly(P,mat,cf(c.x,c.y,c.z))
    bpy.data.objects.remove(o,do_unlink=True)
def coat(x,y,z):
    n=noise.noise((x*2.2,y*2.2,z*2.2))*.5+noise.noise((x*9,y*9,z*9))*.12;b=mixc('#a97f54','#c09a6e',.5+n)
    if z>1.75 and -.45<x<.45:b=mixc(b,'#6e4a2a',min(1,(z-1.75)*2.6))
    if x>.75 and z<1.62 and z>1.2:b=mixc(b,'#7a5431',.45)
    return b
def cbody(low=0):
    m=M();z=1.32
    E=[(0,0,z,.62,.31,.36),(.42,0,z+.02,.40,.29,.36),(-.42,0,z+.04,.40,.27,.31),(-.02,0,z+.36,.30,.17,.24),(-.02,0,z+.53,.17,.10,.16),(.72,0,z+.02,.22,.18,.24),(-.74,0,z,.17,.20,.22),(.30,0,z-.24,.22,.18,.10)]
    N=[(.86,z-.02),(.96,z-.04),(1.06,z-.01),(1.15,z+.04),(1.23,z+.11),(1.29,z+.20),(1.33,z+.30),(1.36,z+.41),(1.38,z+.52),(1.39,z+.63),(1.41,z+.75)]
    for i,(x,h) in enumerate(N):r=.165-.0062*i;E.append((x,0,h,r,r*.82,r*1.15))
    H=z+.86;E+=[(1.45,0,H,.13,.085,.10),(1.56,0,H-.01,.12,.07,.075),(1.68,0,H-.035,.10,.058,.062),(1.78,0,H-.055,.065,.055,.055)]
    add(m,meta(E,.055 if not low else .09,.6 if not low else .25),'plas',lambda x,y,q:mixc(coat(x,y,q),'#8b6540',.5 if x>1.72 else 0))
    for s in(-1,1):
        o=meta([(1.43,s*.070,H+.105,.034,.024,.06,.5)],.02,.5);add(m,o,'plas',lambda *a:'#a87c4c')
        m.lathe(1.52,s*.074,[(0,H+.012),(.016,H+.02),(.018,H+.035),(.012,H+.05),(0,H+.054)],8,'glass','#1a0f08')
        m.obj(curve([(1.47,s*.082,H+.055),(1.52,s*.095,H+.066),(1.57,s*.078,H+.05)],.010,3,bres=1),'plas','#6b4a2c')
        m.obj(curve([(1.80,s*.030,H-.03),(1.822,s*.022,H-.042),(1.81,s*.012,H-.05)],.006,2,bres=1),'plas','#3a2415')
    m.obj(curve([(1.70,-.052,H-.075),(1.80,-.03,H-.10),(1.835,0,H-.10),(1.80,.03,H-.10),(1.70,.052,H-.075)],.006,3,bres=1),'plas','#4a2f1c')
    # الرسن
    for a,r in((1.62,.078),(1.43,.115)):m.obj(curve([(a,r*math.cos(t),H-.02+r*1.05*math.sin(t)) for t in[k*math.pi/6 for k in range(13)]],.010,2,bres=1),'fabric','#8c2a22')
    for s in(-1,1):m.obj(curve([(1.62,s*.078,H-.02),(1.43,s*.112,H-.01)],.009,2,bres=1),'fabric','#8c2a22')
    # الذيل
    m.obj(curve([(-.86,0,z+.12),(-.96,0,z-.05),(-.97,0,z-.38)],.022,4,bres=2),'plas','#a67a4b');add(m,meta([(-.97,0,z-.46,.035,.03,.10)],.03,.6),'plas',lambda *a:'#4a301b');return m
def cleg(front,low):
    """المفصل العلوي عند الأصل"""
    m=M()
    if not low:
        L=.60 if front else .62;E=[(0,0,-.05,.19 if front else .25,.125,.22),(0,0,-.24,.13 if front else .19,.10,.20),(0,0,-.42,.095 if front else .115,.08,.17),(0.01,0,-L,.092,.080,.10)]
        add(m,meta(E,.04,.4),'plas',lambda x,y,z:coat(x,y,z+1.2))
    else:
        L=.64;E=[(0,0,0,.088,.076,.09),(0,0,-.14,.066,.058,.14),(0,0,-.32,.057,.051,.15),(0,0,-.48,.058,.053,.11),(.015,0,-.585,.075,.068,.055)]
        add(m,meta(E,.03,.45),'plas',lambda x,y,z:mixc('#c79c69','#8d653d',max(0,-z*1.1)))
        add(m,meta([(.03,-.042,-.615,.115,.060,.036),(.03,.042,-.615,.115,.060,.036)],.028,.5),'plas',lambda x,y,z:'#6d4c2f' if x>.09 else '#8d653d')
    return m
def cload():
    m=M();z=1.32;rn=random.Random(3)
    add(m,meta([(-.02,0,z+.27,.50,.36,.13)],.07,.5),'fabric',lambda x,y,q:['#7b2420','#c9a86a','#2c3b4e','#c9a86a'][int((x+3)*9)%4])
    for s in(-1,1):
        for x in(-.24,.24):add(m,meta([(x,s*.47,z+.02,.20,.13,.30),(x,s*.47,z+.30,.10,.07,.08)],.06,.5),'fabric',lambda a,b,c:mixc('#b59a6a','#8f7447',.5+noise.noise((a*6,b*6,c*6))))
        m.obj(curve([(-.45,s*.30,z+.48),(0,s*.48,z+.10),(.45,s*.30,z+.48)],.014,3,bres=1),'fabric','#5c4227')
    return m
def shug():
    """الشقدف: سريران خشبيان متقابلان على ظهر الجمل بغطاء مقوّس"""
    m=M();z=1.32;W='#6b4126'
    add(m,meta([(-.02,0,z+.27,.52,.36,.13)],.07,.5),'fabric',lambda x,y,q:['#7b2420','#c9a86a','#2c3b4e','#c9a86a'][int((x+3)*9)%4])
    for x in(-.55,.55):bb(m,(x-.03,x+.03,-1.12,1.12,z+.42,z+.48),'wood',W,.01)
    for s in(-1,1):
        y0,y1=sorted((s*.34,s*1.10));bb(m,(-.72,.72,y0,y1,z+.30,z+.35),'wood',W,.01)
        for x in(-.70,.70):
            for y in(y0+.03,y1-.03):bb(m,(x-.025,x+.025,y-.025,y+.025,z-.02,z+.80),'wood',W,.008)
        for q in(z+.52,z+.66):bb(m,(-.72,.72,(y1 if s>0 else y0)-.015,(y1 if s>0 else y0)+.015,q,q+.035),'wood',W,.006)
        add(m,meta([(0,s*.72,z+.40,.66,.33,.06)],.09,.5),'fabric',lambda x,y,q:['#9a2f28','#e4d2a0','#2f5a55'][int((x+3)*7)%3])
        for x in(-.45,.40):add(m,meta([(x,s*.72,z+.49,.12,.22,.09)],.06,.5),'fabric',lambda *a:'#c98a3a' if a[0]>0 else '#efe6d2')
    # الغطاء المقوس
    n=12
    for s in(-1,1):
        for i in range(n):
            a,b=math.pi*i/n,math.pi*(i+1)/n;p=lambda t,x,r=1:(x,s*.72+.42*math.cos(t)*r,z+.80+.52*math.sin(t)*r)
            c=['#e9dfc6','#ddd0b0'][i%2]
            for j in range(4):
                x0,x1=-.76+j*.38,-.76+(j+1)*.38;m.poly([p(a,x0),p(a,x1),p(b,x1),p(b,x0)],'fabric',c)
        for x in(-.74,0,.74):m.obj(curve([(x,s*.72+.425*math.cos(math.pi*i/8),z+.80+.525*math.sin(math.pi*i/8)) for i in range(9)],.016,2,bres=1),'wood',W)
        y=s*1.14
        for i in range(8):x0,x1=-.76+i*.19,-.76+(i+1)*.19;m.poly([(x0,y,z+.80),(x1,y,z+.80),(x1,y+s*.02,z+.62+.03*(i%2)),(x0,y+s*.02,z+.62+.03*(1-i%2))],'fabric',['#9a2f28','#e4d2a0'][i%2])
    return m
def csit():
    m=M();E=[(0,0,.50,.62,.33,.34),(.42,0,.52,.40,.30,.34),(-.42,0,.52,.40,.30,.30),(-.02,0,.86,.30,.17,.24),(-.02,0,1.03,.17,.10,.16),(.72,0,.54,.22,.18,.24)]
    N=[(.86,.52),(.96,.53),(1.06,.57),(1.14,.63),(1.21,.71),(1.26,.80),(1.29,.90),(1.31,1.0),(1.33,1.11),(1.34,1.22),(1.36,1.33)]
    for i,(x,h) in enumerate(N):r=.165-.0062*i;E.append((x,0,h,r,r*.82,r*1.15))
    H=1.44;E+=[(1.40,0,H,.13,.085,.10),(1.51,0,H-.01,.12,.07,.075),(1.63,0,H-.035,.10,.058,.062),(1.73,0,H-.055,.065,.055,.055)]
    for s in(-1,1):E+=[(.42,s*.27,.22,.30,.09,.10),(.20,s*.30,.09,.30,.07,.07),(-.52,s*.32,.28,.26,.10,.20),(-.30,s*.36,.09,.34,.07,.07)]
    add(m,meta(E,.055,.55),'plas',lambda x,y,z:mixc(coat(x,y,z+.82),'#8d653d',.4 if z<.12 else 0))
    for s in(-1,1):
        add(m,meta([(1.38,s*.070,H+.105,.034,.024,.06,.5)],.02,.5),'plas',lambda *a:'#a87c4c');m.lathe(1.47,s*.074,[(0,H+.012),(.018,H+.035),(0,H+.054)],8,'glass','#1a0f08')
    for a,r in((1.57,.078),(1.38,.115)):m.obj(curve([(a,r*math.cos(t),H-.02+r*1.05*math.sin(t)) for t in[k*math.pi/6 for k in range(13)]],.010,2,bres=1),'fabric','#8c2a22')
    return m
# ---------- السور ----------
def stonec(rn,x,z):
    t=noise.noise((x*.45,z*.6,3.1));return mixc(mixc('#d9c7a2','#b79c72',.5+t*.9),'#7f6a4c',max(0,.42-z*.35)+.12*rn.random())
def ashlar(m,x0,x1,y,z0,z1,n,rn,h=.42,mat='stone'):
    """مداميك حجر منقبي متفاوتة البروز"""
    z=z0;r=0
    while z<z1-.05:
        q=min(h*(.85+.3*rn.random()),z1-z);x=x0-(.35 if r%2 else 0)
        while x<x1:
            w=.62+.5*rn.random();a,b=max(x,x0),min(x+w,x1)
            if b-a>.04:
                d=.012+.05*rn.random();g=.012;c=stonec(rn,(a+b)/2,z);Y=y-d
                P=[(a+g,Y,z+g),(b-g,Y,z+g),(b-g,Y,z+q-g),(a+g,Y,z+q-g)];R=[(a,y,z),(b,y,z),(b,y,z+q),(a,y,z+q)];m.poly(P if n<0 else P,mat,c)
                for i in range(4):m.poly([R[i],R[(i+1)%4],P[(i+1)%4],P[i]],mat,mixc(c,'#6d5a40',.35))
            x+=w
        z+=q;r+=1
def merlon(m,x,y0,y1,z,w,rn):
    c=stonec(rn,x,z);P=[(-w/2,0),(w/2,0),(w/2,.45),(w*.28,.78),(0,.92),(-w*.28,.78),(-w/2,.45)]
    f=[(x+a,y0,z+b) for a,b in P];k=[(x+a,y1,z+b) for a,b in P];m.poly(f,'stone',c);m.poly(k[::-1],'stone',c)
    for i in range(1,len(P)):j=(i+1)%len(P);m.poly([f[i],k[i],k[j],f[j]],'stone',mixc(c,'#efe0bd',.2))
def wall():
    m=M();rn=random.Random(8);ashlar(m,-4,4,-.55,0,4.7,-1,rn)
    q=M();ashlar(q,-4,4,-.55,0,4.7,-1,rn);m.add(q,Matrix.Rotation(math.pi,4,'Z'))
    m.poly([(-4,-.55,4.7),(4,-.55,4.7),(4,.55,4.7),(-4,.55,4.7)],'stone','#cdb98f')
    for y0,y1 in((-.60,-.52),(.52,.60)):m.box(-4,4,y0,y1,4.62,4.78,'stone','#c9b48a')
    for i in range(6):merlon(m,-3.33+i*1.333,-.55,-.20,4.7,.92,rn)
    m.box(-4,4,-.55,-.22,4.7,5.0,'stone','#c6b085')
    for x in(-2,2):m.box(x-.07,x+.07,-.64,-.60,2.9,3.6,'conc','#1d1610')
    return m
def tower():
    m=M();rn=random.Random(5);n=30;R=lambda z:3.7-.09*z;z=0;r=0
    while z<7.2:
        h=.40+.1*rn.random()
        for i in range(n):
            o=.5*(r%2);a,b=2*math.pi*(i+o)/n,2*math.pi*(i+1+o)/n;d=.012+.05*rn.random();c=stonec(rn,i*.9,z);r0,r1=R(z),R(z+h);g=.004
            P=[((r0+d)*math.cos(t),(r0+d)*math.sin(t),z+.012) for t in(a+g,b-g)]+[((r1+d)*math.cos(t),(r1+d)*math.sin(t),z+h-.012) for t in(b-g,a+g)];Q=[(r0*math.cos(t),r0*math.sin(t),z) for t in(a,b)]+[(r1*math.cos(t),r1*math.sin(t),z+h) for t in(b,a)]
            m.poly(P,'stone',c)
            for k in range(4):m.poly([Q[k],Q[(k+1)%4],P[(k+1)%4],P[k]],'stone',mixc(c,'#6d5a40',.35))
        z+=h;r+=1
    T=R(z);m.lathe(0,0,[(T,z),(T+.18,z+.06),(T+.18,z+.22),(T,z+.28),(T,z+.6),(T-.38,z+.6),(T-.38,z+.02),(0,z+.02)],n,'stone','#c9b48a')
    for i in range(12):
        q=M();merlon(q,0,-T,-T+.36,z+.55,1.05,rn);m.add(q,Matrix.Rotation(i*math.pi/6,4,'Z'))
    for i in range(8):a=i*math.pi/4+.2;q=M();q.box(-.07,.07,-R(4.4)-.075,-R(4.4)-.03,4.0,4.8,'conc','#1d1610');m.add(q,Matrix.Rotation(a,4,'Z'))
    return m
def tent(black=0):
    m=M();W,D,H=(3.0,1.9,2.3) if black else (2.1,2.1,2.9);rn=random.Random(2);c0,c1=('#2b211b','#453528') if black else ('#efe8d8','#ddd2b8')
    if black:
        nx,ny=14,8;z=lambda u,v:(H-.0*abs(u))*(1-.62*abs(v)**1.15)-.16*math.sin(math.pi*((u*1.5+1.5)%1))*(1-abs(v))-.25*abs(u)**3;P=lambda i,j:(lambda u,v:(u*W,v*D,max(.75,z(u,v))))(i/nx*2-1,j/ny*2-1)
        for i in range(nx):
            for j in range(ny):m.poly([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],'fabric',c1 if j in(2,5) else c0)
        for i in range(nx):p,q=P(i,ny),P(i+1,ny);m.poly([(p[0],p[1],.02),(q[0],q[1],.02),q,p],'fabric',['#6d2a22','#d8c79f','#2b211b'][i%3])
        for s in(-1,1):
            for j in range(ny):p,q=P(0 if s<0 else nx,j),P(0 if s<0 else nx,j+1);m.poly([(p[0],p[1],.02),(q[0],q[1],.02),q,p],'fabric',c0)
        for x in(-1.5,1.5):m.cyl(x,0,0,H+.1,.035,.03,8,'wood','#6b4a2c')
        for x in(-2.9,0,2.9):m.cyl(x,-D+.05,0,.98 if x else .92,.028,.025,8,'wood','#6b4a2c')
        for x in(-2.9,0,2.9):m.obj(curve([(x,-D,.9),(x*1.05,-D-1.5,0)],.009,2,bez=False,bres=1),'fabric','#b09a70')
    else:
        n=16;pf=[(W,.0),(W*.985,.85),(W*.60,1.75),(W*.22,2.55),(.04,H)]
        for (r0,z0),(r1,z1) in zip(pf,pf[1:]):
            for i in range(n):
                if i in(11,12) and z0<1.7:continue
                a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;k=lambda r,j:r*(1-.05*(j%2));m.poly([(k(r0,i)*math.cos(a),k(r0,i)*math.sin(a),z0),(k(r0,i+1)*math.cos(b),k(r0,i+1)*math.sin(b),z0),(k(r1,i+1)*math.cos(b),k(r1,i+1)*math.sin(b),z1),(k(r1,i)*math.cos(a),k(r1,i)*math.sin(a),z1)],'fabric',[c0,c1][i%2])
        m.cyl(0,0,0,H+.25,.04,.03,8,'wood','#6b4a2c');m.lathe(0,0,[(0,H+.42),(.05,H+.34),(0,H+.25)],8,'metal','#b98f34')
        for i in range(8):a=2*math.pi*(i+.5)/8;m.obj(curve([(W*.98*math.cos(a),W*.98*math.sin(a),.9),(W*1.5*math.cos(a),W*1.5*math.sin(a),0)],.008,2,bez=False,bres=1),'fabric','#c9b88e')
    # بساط ومتاع
    w,d=(2.3,1.2) if black else (1.3,1.3)
    for i in range(8):m.box(-w+i*w/4,-w+(i+1)*w/4,-d*.8,d*.8,.0,.02,'fabric',['#7b2420','#d9bf86','#2f4a55','#a8432f'][i%4])
    for x in(-w*.6,w*.55):add(m,meta([(x,d*.5,.18,.32,.18,.15)],.08,.5),'fabric',lambda *a:'#b9543c' if x<0 else '#cdb98c')
    return m
def lant(m,x,y,z,s=1):
    B='#4b3a22';q=M();q.lathe(0,0,[(0,-.02),(.075,-.02),(.085,0),(.085,.03),(.055,.045)],12,'metal',B)
    q.lathe(0,0,[(.05,.045),(.066,.12),(.058,.21),(.042,.25)],12,'glass','#ffe2a8',g=lin('#ffb45a'));q.lathe(0,0,[(.012,.05),(.020,.09),(0,.15)],6,'emis','#ffd98a',g=(3.2,1.7,.55))
    q.lathe(0,0,[(.045,.25),(.075,.27),(.04,.33),(.03,.36),(0,.37)],12,'metal',B)
    for a in range(4):t=a*math.pi/2+.4;q.obj(curve([(.078*math.cos(t),.078*math.sin(t),.02),(.086*math.cos(t),.086*math.sin(t),.15),(.05*math.cos(t),.05*math.sin(t),.27)],.005,2,bres=1),'metal',B)
    q.obj(curve([(-.04,0,.34),(-.05,0,.43),(0,0,.475),(.05,0,.43),(.04,0,.34)],.005,3,bres=1),'metal',B);m.add(q,Matrix.Translation((x,y,z))@Matrix.Scale(s,4))
def lw():
    m=M();bb(m,(-.05,.05,-.05,0,-.12,.55),'wood','#4a2f1c',.008);bb(m,(-.025,.025,-.55,0,.44,.49),'wood','#4a2f1c',.006);m.obj(curve([(0,-.04,.05),(0,-.26,.22),(0,-.40,.44)],.016,4,bres=1),'wood','#4a2f1c');lant(m,0,-.48,-.12,1.15);return m
def lp():
    m=M();m.cyl(0,0,0,2.75,.055,.04,9,'wood','#5a3b23');m.lathe(0,0,[(.16,0),(.15,.12),(.07,.2)],10,'stone','#a48d66');bb(m,(-.03,.55,-.022,.022,2.58,2.63),'wood','#5a3b23',.006);m.obj(curve([(.04,0,2.25),(.2,0,2.42),(.40,0,2.58)],.015,3,bres=1),'wood','#5a3b23');lant(m,.48,0,2.06,1.2);return m
def sack(m,x,y,z,s,c,rz=0,lie=0,rn=random):
    f=(lambda a,b,q:mixc(c,'#6d5535',.25+.6*noise.noise((a*5,b*5,q*5))+max(0,.18-(q-z))*1.2))
    if lie:add(m,meta([(x,y,z+.17*s,.38*s,.22*s,.17*s),(x+.34*s,y,z+.18*s,.10*s,.12*s,.08*s)],.07*s,.4),'fabric',f)
    else:add(m,meta([(x,y,z+.26*s,.23*s,.20*s,.28*s),(x,y,z+.54*s,.09*s,.08*s,.09*s)],.07*s,.4),'fabric',f);m.lathe(x,y,[(.075*s,z+.52*s),(.082*s,z+.535*s),(.075*s,z+.55*s)],8,'fabric','#4a3820')
def goods(k):
    m=M();rn=random.Random(k*7+1);S=['#b79d6c','#a98c58','#c4ad80','#93794c']
    if k==0:
        for i in range(4):sack(m,-.75+i*.48,.18+.05*rn.random(),0,1+.12*rn.random(),S[i%4])
        for i in range(3):sack(m,-.5+i*.52,-.32,0,.95,S[(i+1)%4],lie=1)
        for i in range(2):sack(m,-.25+i*.55,-.28,.30,.9,S[(i+2)%4],lie=1)
    elif k==1:
        W='#7a5231'
        for (x,y,z,w,h,d) in((-.55,0,0,.9,.55,.6),(.5,.05,0,.8,.65,.65),(-.35,.02,.56,.75,.45,.5)):
            bb(m,(x-w/2,x+w/2,y-d/2,y+d/2,z+.02,z+h),'wood',W,.01)
            for t in(-.42,.42):bb(m,(x+t*w-.035,x+t*w+.035,y-d/2-.012,y-d/2+.01,z+.01,z+h+.01),'wood','#5d3c22',.004)
            for q in(.2,.8):bb(m,(x-w/2,x+w/2,y-d/2-.018,y-d/2+.008,z+h*q-.03,z+h*q+.03),'wood','#8f6440',.004)
        for i in range(2):
            x=.45+i*.02;m.lathe(1.2,-.1+i*.5,[(.22,0),(.27,.2),(.28,.4),(.27,.6),(.22,.78),(.20,.78),(0,.77)],14,'wood','#6d472a')
            for q in(.1,.32,.52,.7):m.lathe(1.2,-.1+i*.5,[(.262+.01*(1 if .25<q<.6 else 0),q-.02),(.288,q),(.262+.01*(1 if .25<q<.6 else 0),q+.02)],14,'metal','#4b4640')
    elif k==2:
        for i,(x,y,s) in enumerate(((-.55,.1,1.),(.02,.2,1.15),(.6,.05,.95),(-.25,-.35,.7),(.32,-.36,.62))):
            m.lathe(x,y,[(.10*s,0),(.21*s,.12*s),(.27*s,.32*s),(.24*s,.52*s),(.12*s,.66*s),(.09*s,.72*s),(.12*s,.78*s),(.10*s,.78*s),(.07*s,.70*s)],18,'conc',['#b5764a','#c98b5c','#a8683f'][i%3]);
            for q in(.40,.46):m.lathe(x,y,[(.262*s,q*s),(.268*s,(q+.012)*s),(.258*s,(q+.024)*s)],18,'conc','#7d4a2a')
            for g in(-1,1):m.obj(curve([(x+g*.11*s,y,.70*s),(x+g*.21*s,y,.66*s),(x+g*.23*s,y,.52*s)],.018*s,4,bres=1),'conc','#a8683f')
    else:
        # بسطة قديمة بمظلة خيش
        W='#6b4a2c'
        for x in(-1.1,1.1):m.cyl(x,-.75,0,2.15,.035,.03,7,'wood',W);m.cyl(x,.55,0,2.5,.035,.03,7,'wood',W)
        n=8
        for i in range(n):
            for j in range(4):
                z=lambda u,v:2.5-.35*v-.10*math.sin(math.pi*v)-.05*math.sin(math.pi*((u*2)%1));u0,u1,v0,v1=i/n,(i+1)/n,j/4,(j+1)/4;p=lambda u,v:(-1.3+2.6*u,.6-1.55*v,z(u,v));m.poly([p(u0,v0),p(u0,v1),p(u1,v1),p(u1,v0)],'fabric',mixc('#c7b184','#a98f61',rn.random()*.7))
        bb(m,(-1.05,1.05,-.45,.35,.42,.48),'wood',W,.01)
        for x in(-.95,.95):
            for y in(-.38,.28):bb(m,(x-.03,x+.03,y-.03,y+.03,0,.42),'wood',W,.006)
        C=[['#d9a441','#c98f2c'],['#7d2b1b','#96351f'],['#4d6b2c','#6b8a3a'],['#e6d5a3','#cdb97f'],['#5a3520','#6d4128'],['#c2571f','#d66f2e']]
        for i in range(6):
            x,y=-.7+(i%3)*.7,-.25+(i//3)*.38;m.lathe(x,y,[(.17,.48),(.235,.60),(.245,.63),(.225,.63),(.16,.52)],16,'fabric',['#b8955a','#a9854c'][i%2]);heap(m,x,y,.58,.20,.09,70,.022,C[i],rn)
        for x in(-.75,.75):sack(m,x,-.62,0,.85,S[1])
    return m
def hut():
    m=M();rn=random.Random(4);W,D,H=1.9,1.6,2.1;C=['#b99d63','#a3874f','#c8b07a','#8e7441']
    for (a,b) in(((-W,-D),(-.45,-D)),((.45,-D),(W,-D)),((W,-D),(W,D)),((W,D),(-W,D)),((-W,D),(-W,-D))):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);n=int(L/.075);ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
        for i in range(n):
            s=(i+.5)*L/n;x,y=a[0]+ux*s,a[1]+uy*s;h=H+.12*rn.random();w=.045;o=.02*rn.random();m.poly([(x-ux*w+uy*o,y-uy*w-ux*o,0),(x+ux*w+uy*o,y+uy*w-ux*o,0),(x+ux*w+uy*o,y+uy*w-ux*o,h),(x-ux*w+uy*o,y-uy*w-ux*o,h)],'fabric',rn.choice(C))
        for q in(.5,1.2,1.9):m.obj(curve([(a[0]+uy*.03,a[1]-ux*.03,q),(b[0]+uy*.03,b[1]-ux*.03,q)],.018,2,bez=False,bres=1),'wood','#6b4a2c')
    for s in(-1,1):
        for i in range(46):
            x=-W-.25+i*(2*W+.5)/45;P=lambda t,dx=0:(x+dx,s*(D+.35)*t,H+1.0*(1-t)+.03*rn.random());w=.07;m.poly([P(0,-w),P(1,-w),P(1,w),P(0,w)],'fabric',rn.choice(C))
    for x in(-W,W):m.poly([(x,-D,H),(x,D,H),(x,0,H+1)],'fabric',C[1])
    return m
# ---------- العيد ----------
def swing():
    """المرجيحة الخشبية: دولاب بأربعة صناديق (الدولاب منفصل)"""
    m=M();W='#7a4a2a'
    for s in(-1,1):
        for x in(-1.3,1.3):m.obj(curve([(x,s*.75,0),(0,s*.62,2.6)],.06,2,bez=False,bres=2),'wood',W)
        m.obj(curve([(-.75,s*.70,1.1),(.75,s*.70,1.1)],.04,2,bez=False,bres=2),'wood',W)
    m.obj(curve([(0,-.8,2.6),(0,.8,2.6)],.05,2,bez=False,bres=2),'wood','#4a2c18')
    for i in range(12):a=-1.3+i*2.6/11;m.lathe(a,-.78+.0*i,[(0,1.5),(0,1.5)],3,'emis','#fff') if 0 else None
    return m
def wheel():
    m=M();W='#a8432f'
    for s in(-1,1):
        for k in range(2):t=k*math.pi/2;c,q=math.cos(t)*1.75,math.sin(t)*1.75;m.obj(curve([(-c,s*.45,-q),(c,s*.45,q)],.05,2,bez=False,bres=2),'wood',['#a8432f','#2f6f62'][k])
        P=[(1.75*math.cos(k*math.pi/2),s*.45,1.75*math.sin(k*math.pi/2)) for k in range(5)];m.obj(curve(P,.03,2,bez=False,bres=1),'wood','#e0b040')
    return m
def seat():
    """صندوق المرجيحة، نقطة التعليق عند الأصل"""
    m=M();C=['#e0b040','#2f6f62']
    m.obj(curve([(0,-.45,0),(0,.45,0)],.022,2,bez=False,bres=1),'metal','#5d564c')
    for y in(-.40,.40):
        for x in(-.32,.32):m.obj(curve([(0,y,0),(x,y,-.55)],.014,2,bez=False,bres=1),'metal','#5d564c')
        m.poly([(-.42,y,-.95),(.42,y,-.95),(.42,y,-.52),(-.42,y,-.52)],'wood',C[0]);m.poly([(.42,y+.03,-.95),(-.42,y+.03,-.95),(-.42,y+.03,-.52),(.42,y+.03,-.52)],'wood',C[0])
    bb(m,(-.42,.42,-.42,.42,-1.0,-.94),'wood','#6b4126',.008)
    for x in(-.42,.42):bb(m,(x-.02,x+.02,-.42,.42,-.95,-.50),'wood',C[1],.006)
    bb(m,(-.38,-.12,-.38,.38,-.74,-.70),'wood','#6b4126',.006);bb(m,(.12,.38,-.38,.38,-.74,-.70),'wood','#6b4126',.006);return m
def eidst():
    """كشك العيد: حلوى وألعاب"""
    m=M();rn=random.Random(9);W='#8a3a2a'
    for x in(-1.25,1.25):
        for y in(-.7,.7):bb(m,(x-.05,x+.05,y-.05,y+.05,0,2.5),'wood',W,.008)
    bb(m,(-1.25,1.25,-.72,-.62,.12,.95),'wood','#2f6f62',.01);bb(m,(-1.35,1.35,-.85,.1,.95,1.01),'wood','#e8c36a',.01)
    for i in range(10):
        x0,x1=-1.45+i*.29,-1.45+(i+1)*.29;c=['#c8372c','#f4ead2'][i%2];m.poly([(x0,-1.15,2.42),(x1,-1.15,2.42),(x1,.8,2.95),(x0,.8,2.95)],'fabric',c);m.poly([(x0,-1.15,2.42),(x1,-1.15,2.42),((x0+x1)/2+.10,-1.16,2.20),((x0+x1)/2-.10,-1.16,2.20)][::-1],'fabric',c)
    C=['#e4483b','#f2b632','#3d9a63','#3b78c4','#e87fae','#f6f0e0']
    for i in range(6):
        x=-1.0+i*.4;m.lathe(x,-.45,[(.10,1.01),(.15,1.08),(.15,1.14),(.13,1.14)],14,'glass','#dfeaea');heap(m,x,-.45,1.06,.12,.10,34,.030,[C[i],C[(i+2)%6]],rn)
    for i in range(9):
        x=-1.05+i*.262;z=1.95+.1*rn.random();m.lathe(x,-.35,[(0,z-.13),(.09,z-.07),(.115,z+.02),(.08,z+.11),(0,z+.15)],12,'conc',C[i%5]);m.cyl(x,-.35,z-.5,z-.13,.004,.004,4,'fabric','#efe6d0')
    for i in range(4):x=-.75+i*.5;m.lathe(x,-.95,[(.05,2.24),(.055,2.30),(.02,2.34)],8,'emis','#ffe3a8',g=(2.6,1.7,.8))
    bb(m,(-1.2,1.2,.3,.55,1.35,1.40),'wood',W,.006)
    for i in range(7):x=-1.0+i*.33;bb(m,(x-.09,x+.09,.36,.5,1.40,1.40+.16+.1*rn.random()),'conc',C[(i*2)%6],.01)
    return m
def drum():
    m=M();m.lathe(0,0,[(.26,.0),(.30,.05),(.30,.62),(.26,.67)],20,'wood','#8a4a2a');m.lathe(0,0,[(.262,.67),(.25,.685),(0,.69)],20,'fabric','#e9dcc0')
    for i in range(10):a,b=i*math.pi/5,(i+.5)*math.pi/5;m.obj(curve([(.31*math.cos(a),.31*math.sin(a),.05),(.31*math.cos(b),.31*math.sin(b),.62)],.006,1,bez=False,bres=1),'fabric','#e7d5a8')
    return m
def dstick():
    m=M();m.obj(curve([(0,0,-.55),(0,0,0),(0,0,.62)],.013,2,bres=1),'wood','#8a5a34');m.lathe(0,0,[(.017,-.02),(.017,.14)],8,'metal','#c9a24a');return m
# ---------- الكنوز ----------
def treasure(k):
    m=M();G='#c9982e';B='#a8752a'
    if k==0: # دلة
        m.lathe(0,0,[(.09,0),(.115,.03),(.12,.10),(.075,.19),(.055,.24),(.075,.29),(.06,.31),(.03,.36),(.012,.40),(.018,.42),(0,.44)],18,'metal',G);m.obj(curve([(.09,0,.12),(.17,0,.20),(.22,0,.31),(.27,0,.33)],.017,5,bres=2),'metal',G);m.obj(curve([(-.065,0,.27),(-.17,0,.27),(-.16,0,.12),(-.10,0,.08)],.012,5,bres=2),'metal',B)
    elif k==1: # مبخرة
        bb(m,(-.10,.10,-.10,.10,0,.03),'wood','#5a3320',.01);P=[(-.09,.03),(-.045,.13),(-.045,.17),(-.12,.27)]
        for (a,z0),(b,z1) in zip(P,P[1:]):
            for q in range(4):
                R=Matrix.Rotation(q*math.pi/2,4,'Z');t=M();t.poly([(a,a,z0),(-a,a,z0),(-b,b,z1),(b,b,z1)],'wood',['#7a4a2a','#8a5a34'][q%2]);m.add(t,R)
        for q in range(4):t=M();[t.lathe(x,-.105-.0*q,[(0,.225),(.012,.235),(0,.245)],6,'metal',G) for x in(-.06,0,.06)];m.add(t,Matrix.Rotation(q*math.pi/2,4,'Z'))
        m.box(-.09,.09,-.09,.09,.24,.25,'metal','#3a342c');heap(m,0,0,.25,.06,.03,14,.018,['#2a2320','#5a2a18'],random.Random(1))
    elif k==2: # عملات
        rn=random.Random(3)
        for i in range(26):
            a=rn.random()*6.3;r=.15*math.sqrt(rn.random());z=.012*(i%5)*(1-r/.17);x,y=r*math.cos(a),r*math.sin(a);m.lathe(x,y,[(.030,z),(.032,z+.003),(.030,z+.007),(.024,z+.006),(0,z+.006)],12,'metal',[G,'#b9b4a6',B][i%3])
        q=M();add(q,meta([(0,0,.09,.09,.08,.09),(0,0,.19,.04,.04,.03)],.03,.6),'fabric',lambda *a:'#6d2a22');m.add(q,Matrix.Translation((-.10,.13,0)))
    elif k==3: # مفتاح باب
        m.obj(curve([(-.20,0,.05),(.18,0,.05)],.014,2,bez=False,bres=2),'metal','#6a5c48');m.obj(curve([(-.20+.06*math.cos(t)-.05,0,.05+.06*math.sin(t)) for t in[i*math.pi/6 for i in range(13)]],.012,2,bres=2),'metal','#6a5c48')
        for x,h in((.10,.07),(.14,.05),(.18,.08)):m.box(x-.012,x+.012,-.010,.010,.05-h,.05,'metal','#6a5c48')
    elif k==4: # صندوق
        W='#5a3320';bb(m,(-.22,.22,-.14,.14,0,.18),'wood',W,.01);n=8
        for i in range(n):
            a,b=math.pi*i/n,math.pi*(i+1)/n;m.poly([(-.225,.145*math.cos(b),.18+.10*math.sin(b)),(-.225,.145*math.cos(a),.18+.10*math.sin(a)),(.225,.145*math.cos(a),.18+.10*math.sin(a)),(.225,.145*math.cos(b),.18+.10*math.sin(b))],'wood','#6b4126')
        for s in(-1,1):m.poly([(s*.225,.145*math.cos(math.pi*i/n),.18+.10*math.sin(math.pi*i/n)) for i in(range(n+1) if s>0 else range(n,-1,-1))],'wood',W)
        rn=random.Random(2)
        for x in(-.18,-.06,.06,.18):
            for z in(.03,.09,.15):t=M();t.lathe(0,0,[(.010,0),(.007,.006),(0,.008)],7,'metal',G);m.add(t,Matrix.Translation((x,-.141,z))@Matrix.Rotation(math.pi/2,4,'X'))
        bb(m,(-.03,.03,-.155,-.135,.12,.21),'metal',G,.004)
    elif k==5: # سراج
        lant(m,0,0,.03,.8)
    elif k==6: # مخطوطة
        c='#7a3a22';bb(m,(-.13,.13,-.09,.09,0,.012),'wood',c,.003);m.box(-.122,.122,-.082,.085,.012,.055,'conc','#e4d3a6')
        t=M();bb(t,(-.13,.13,-.18,0,0,.012),'wood',c,.003);t.lathe(0,-.09,[(.05,.013),(.045,.017),(.02,.017),(0,.02)],16,'metal',G);m.add(t,Matrix.Translation((0,.09,.056)))
    else: # جرة ماء (شربة)
        m.lathe(0,0,[(.06,0),(.12,.06),(.135,.14),(.10,.23),(.04,.29),(.035,.36),(.055,.41),(.045,.41),(.028,.36)],20,'conc','#c07d50')
        for z in(.10,.17,.20):m.lathe(0,0,[(.132-.6*max(0,z-.14),z),(.138-.6*max(0,z-.14),z+.006),(.130-.6*max(0,z-.14),z+.012)],20,'conc','#f0e2c4')
    return m
def drone():
    m=M();K='#e9e9e6';D='#2b2d30'
    add(m,meta([(0,0,.0,.15,.075,.038),(.05,0,.02,.09,.055,.03)],.022,.6),'conc',lambda x,y,z:K if z>-.012 else '#b9bcc0')
    for sx in(-1,1):
        for sy in(-1,1):
            e=(sx*.165,sy*.175,.03);m.obj(curve([(sx*.07,sy*.045,.005),(sx*.12,sy*.11,.018),e],.013,4,bres=2),'conc',K);m.lathe(e[0],e[1],[(.0,.0),(.021,.005),(.021,.045),(.013,.055),(0,.056)],12,'metal',D);m.obj(curve([(e[0],e[1],0),(e[0]*1.02,e[1]*1.02,-.075)],.007,2,bres=1),'conc',D);m.lathe(e[0],e[1],[(0,-.004),(.007,-.002),(0,.004)],6,'emis','#ff3a2a' if sx>0 else '#3aff6a',g=(2.4,.3,.2) if sx<0 else (.3,2.4,.5))
    t=M();t.lathe(0,0,[(.0,0),(.026,.0),(.028,.03),(.022,.045),(.017,.045)],14,'conc',D);t.lathe(0,0,[(.017,.040),(0,.046)],14,'glass','#0d1a2a');m.add(t,Matrix.Translation((.135,0,-.032))@Matrix.Rotation(math.pi/2,4,'Y'));bb(m,(.10,.14,-.018,.018,-.03,-.005),'conc',D,.004)
    m.box(-.09,.02,-.03,.03,.040,.044,'conc','#c9ccd0');return m
def prop():
    m=M()
    for s in(1,-1):
        for i in range(5):
            r0,r1=.012+i*.026,.012+(i+1)*.026;w=lambda r:.016*math.sin(math.pi*(.12+.80*r/.145));m.poly([(s*r0,-w(r0)*s,.004),(s*r1,-w(r1)*s,.004),(s*r1,w(r1)*s,-.002),(s*r0,w(r0)*s,-.002)],'fabric','#3a3d42')
    m.lathe(0,0,[(.012,-.004),(.012,.006),(0,.008)],8,'metal','#888888');return m
L=[('cbody',cbody,.7,9),('lfu',lambda:cleg(1,0),.3,9),('lfl',lambda:cleg(1,1),.3,9),('lbu',lambda:cleg(0,0),.3,9),('cload',cload,.4,9),('shug',shug,.6,9),('csit',csit,.7,9),('wall',wall,1.2,2),('tower',tower,1.5,3),('tent0',tent,1.2,2),('tent1',lambda:tent(1),1.2,2),('lw',lw,.3,9),('lp',lp,.4,9),('hut',hut,1.0,3),('swing',swing,.6,9),('wheel',wheel,.4,9),('seat',seat,.4,9),('eidst',eidst,.7,1.5),('drum',drum,.3,9),('stick',dstick,.2,9),('drone',drone,.2,9),('prop',prop,.1,9)]+[(f'goods{k}',(lambda k:lambda:goods(k))(k),.6,2) for k in range(4)]+[(f'tr{k}',(lambda k:lambda:treasure(k))(k),.2,9) for k in range(8)]
FL={'lfu','lfl','lbu','wheel','seat','stick','drone','prop','cload','shug','cbody'}
if __name__=='__main__':
    import os,time
    out='/home/claude/work/b6/t/lm_era.json';only=sys.argv[1:];P=json.load(open(out)) if only and os.path.exists(out) else {}
    for n,f,d,mx in L:
        if only and n not in only:continue
        t=time.time();x=smooth(bake(f(),d,20,mx,ground=n not in FL),50);P[n]=pack(x,0,(0,0),.36);print(n,len(x['co'])//3,round(time.time()-t,1),flush=True)
    json.dump(P,open(out,'w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
