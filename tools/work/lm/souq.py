"""البصلي، محلات السمك ولحمة الراس والهريسة، فرن الشيخ، والمركاز. الواجهة نحو -y"""
from core import *
from kiosk import bb,pot,heap,Pl,scallop,ST
from cafe import cushion,glass_
import random,sys
DK='#2e1c16';DK2='#4a2c20';WD='#8a5a34';WD2='#6b4126';PL='#e6dfd0'
def tilt(m,q,x,y,z,rx=0,rz=0,s=1):m.add(q,Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(s,4))
def mixc(a,b,t):
    h=lambda c:[int(c[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(int(x*(1-t)+y*t) for x,y in zip(h(a),h(b)))
def fish(L,c,belly,spot=None,r=None,fin=None):
    """سمكة راقدة على جنبها: الطول على x"""
    q=M();S=[];P=[(0,.02,.02),(.06,.10,.06),(.18,.17,.10),(.34,.21,.12),(.52,.18,.10),(.70,.11,.07),(.84,.05,.04)]
    for t,h,w in P:S.append([(t*L-L/2,h*L*math.cos(a),w*L*.8*math.sin(a)+.05*L) for a in[math.pi/4*k for k in range(8)]])
    for a,b in zip(S,S[1:]):
        for k in range(8):j=(k+1)%8;q.poly([a[k],b[k],b[j],a[j]][::-1],'glass' if 0 else 'conc',belly if k in(4,3) else mixc(c,belly,(0,.22,.45,0,0,.2,.1,0)[k]))
    q.poly(S[0],'conc',c);e=S[-1];x=e[0][0];z=.05*L;f=fin or c
    for s in(1,-1):q.poly([(x,-.04*L*s,z),(x+.17*L,.15*L*s,z+.004),(x+.10*L,0,z+.006)][::-s],'conc',f);
    q.poly([(-.22*L,.19*L,z),(.18*L,.12*L,z),(.10*L,.27*L,z),(-.12*L,.29*L,z)],'conc',f)
    q.lathe(-.40*L,.045*L,[(.022*L,z+.045*L),(.018*L,z+.058*L),(0,z+.06*L)],7,'conc','#f3efe2');q.lathe(-.40*L,.045*L,[(.011*L,z+.058*L),(0,z+.064*L)],6,'conc','#111111')
    if spot and r:
        for i in range(16):
            t=r.uniform(.2,.75);v=r.uniform(-.09,.12);zz=.05*L+.082*L*math.sqrt(max(.1,1-(v/.2)**2))*(1-max(0,t-.45)*1.4);u=.011*L;X=t*L-L/2;q.poly([(X-u,v*L,zz),(X,v*L-u,zz),(X+u,v*L,zz),(X,v*L+u,zz)],'conc',spot)
    return q
def shrimp(c):
    q=M();P=[(.030*math.cos(a),.026*math.sin(a),.012) for a in[-.4+i*.62 for i in range(6)]];q.obj(curve(P,.0075,1,bez=False,bres=0),'conc',c);return q
def loaf(m,x,y,z,r,c,seed=None):
    m.lathe(x,y,[(r*.92,z),(r,z+.012),(r*.86,z+.034),(r*.45,z+.045),(0,z+.047)],14,'conc',c)
    if seed:
        for i in range(12):a=seed.random()*6.28;d=r*.8*math.sqrt(seed.random());u=.004;m.box(x+d*math.cos(a)-u,x+d*math.cos(a)+u,y+d*math.sin(a)-u,y+d*math.sin(a)+u,z+.030,z+.049-.012*(d/r)**2,'conc','#1f1712',skip='b')
def bulb(m,x,y,z,h=.25,c='#1d1a18',big=0):
    m.cyl(x,y,z,z+h,.006,.006,4,'metal','#15110e',False)
    if big:m.lathe(x,y,[(.0,z-.20),(.055,z-.18),(.06,z-.06),(.035,z-.02),(.03,z)],12,'emis','#fff7e6',g=(3,2.8,2.4));m.cyl(x,y,z-.02,z+.03,.034,.034,8,'metal','#dddddd')
    else:m.lathe(x,y,[(.16,z-.13),(.12,z-.03),(.03,z+.03),(0,z+.03)],14,'metal',c);m.lathe(x,y,[(.15,z-.12),(.05,z-.05),(0,z-.05)][::-1],12,'emis','#ffe3b0',g=(4,3.1,1.8))
def slab(m,x0,x1,z0,z1,y,t=.02,mat='conc',c='#fff'):m.box(x0,x1,y-t,y,z0,z1,mat,c)
def shop(k):
    m=M();r=random.Random(len(k)*7+3);W=2.3;D=.95;g=(.85,.60,.34)
    C=dict(fish=('#2f6f86','#e9f0f0','#1f5f78'),fry=('#7a3a22','#efe7d6','#9a3a1e'),ras=('#5b2a1c','#eee3cf','#7a1f18'),harisa=('#5a3a22','#efe4cc','#8a5a1e'))[k];w=DK2
    bw=lambda *a,mat='wood',cc=w:bb(m,a,mat,cc)
    m.poly([(-W,-.17,0),(W,-.17,0),(W,-.17,3.05),(-W,-.17,3.05)],'plas',C[1],(.6,.43,.24))
    for i in range(1,23):x=-W+i*.2;m.box(x-.004,x+.004,-.177,-.17,.2,2.1,'conc','#aeb0aa',skip='nb')
    for i in range(10):z=.2+i*.2;m.box(-W,W,-.177,-.17,z-.004,z+.004,'conc','#aeb0aa',skip='nb')
    m.box(-W,W,-.18,-.17,2.1,2.2,'conc',C[0],skip='n')
    m.poly([(-W,-D,3.02),(W,-D,3.02),(W,0,3.02),(-W,0,3.02)][::-1],'wood',WD,(.35,.22,.10))
    for x in(-W,W-.2):bw(x,x+.2,-D,0,0,3.0);bw(x+.03,x+.17,-D-.02,-D,.25,1.3,cc=WD2);bw(x+.03,x+.17,-D-.02,-D,1.4,2.8,cc=WD2)
    bw(-W-.05,W+.05,-D-.04,0,3.0,3.93);bw(-W-.12,W+.12,-D-.12,0,3.93,4.02,cc=WD2);m.box(-W,W,-D-.05,0,0,.06,'conc','#b9ab95',skip='nb')
    # مظلة مقلمة بطرف متموج
    n=16;X=W+.08
    for i in range(n):
        a,b=-X+2*X*i/n,-X+2*X*(i+1)/n;c=C[2] if i%2 else '#f1e8d6';m.poly([(a,-2.15,2.52),(b,-2.15,2.52),(b,-D-.04,2.98),(a,-D-.04,2.98)],'fabric',c);scallop(m,(a,-2.15),(b,-2.15),2.36,2.52,c,.29)
    for x in(-X,X):m.obj(curve([(x,-D-.02,2.35),(x,-2.13,2.52)],.012,1,bez=False,bres=1),'metal','#5a5550')
    for x in(-1.5,-.1,1.3):bulb(m,x,-.62,2.55,.45,big=k in('fish','fry'))
    # المنضدة
    x0,x1=-W+.22,1.35
    if k=='fish':
        m.obj(bevbox(x0,x1,-1.30,-.30,.10,.72,b=.01),'metal','#c4cacd');bw(x0,x1,-1.33,-1.30,.14,.66,cc='#2f6f86',mat='conc')
        for y,z,y1,z1 in((-1.32,.72,-.34,1.12),):
            q=[(x0,y,z),(x1,y,z),(x1,y1,z1),(x0,y1,z1)];m.poly(q,'conc','#eef4f6');m.box(x0-.02,x1+.02,y-.02,y+.01,z-.04,z+.07,'metal',ST)
            for x in(x0,x1):m.poly([(x,y,.6),(x,y1,.6),(x,y1,z1+.05),(x,y,z+.05)][::(1 if x>0 else -1)],'metal',ST);
        s=math.atan2(.40,.98);Z=lambda y:.72+(y+1.32)*.40/.98
        for i in range(230):a=r.uniform(x0+.03,x1-.03);y=r.uniform(-1.28,-.38);u=r.uniform(.015,.032);m.lathe(a,y,[(u,Z(y)-.005),(u*.7,Z(y)+u*.8),(0,Z(y)+u)],5,'glass','#e9f3f7',ph=r.random())
        K=[('#a8553f','#e3bfae','#d9c3cf'),('#6f5a45','#cdbd9f','#40301f'),('#b98468','#ecd8c6',None),('#87949a','#e6eae8',None),('#9c4a38','#dfb8a6','#d9c3cf'),('#5b8087','#cfd3ad','#b9806a')]
        for row,(y,L) in enumerate(((-1.10,.34),(-.80,.42),(-.50,.38))):
            nn=11 if row==0 else 9
            for i in range(nn):
                a=x0+.20+(x1-x0-.36)*i/(nn-1);
                if row==0 and i>7:continue
                c=K[(i//3+row*2)%6];q=fish(L*r.uniform(.9,1.1),c[0],c[1],c[2],r);m.add(q,Matrix.Translation((a,y,Z(y)+.016))@Matrix.Rotation(s,4,'X')@Matrix.Rotation(1.25+r.uniform(-.14,.14),4,'Z'))
        for i in range(90):a=r.uniform(x1-.52,x1-.08);y=r.uniform(-1.24,-.96);m.add(shrimp(r.choice(['#d99a80','#c98a70','#e3b29c'])),Matrix.Translation((a,y,Z(y)+.01+r.random()*.04))@Matrix.Rotation(r.random()*6.28,4,'Z'))
        for i in range(5):a=x0+.35+i*.68;m.box(a-.07,a+.07,-.33,-.325,1.17,1.29,'conc','#fbfbf5');m.box(a-.045,a+.045,-.334,-.33,1.20,1.22,'conc','#a8231c');m.box(a-.045,a+.045,-.334,-.33,1.245,1.26,'conc','#223a66');m.cyl(a,-.327,1.08,1.18,.004,.004,4,'metal',ST,False)
        # ميزان وصناديق
        bw(1.52,2.05,-.85,-.35,.06,.86,cc=WD2);m.obj(bevbox(1.60,1.96,-.76,-.44,.86,.98,b=.012),'metal','#d8dcde');m.obj(bevbox(1.58,1.98,-.78,-.42,1.02,1.045,b=.006),'metal',ST);m.cyl(1.78,-.6,.96,1.03,.03,.03,8,'metal','#888888');m.box(1.68,1.88,-.765,-.76,.89,.95,'emis','#8fd07a',g=(.5,1.2,.4))
        q=fish(.36,'#a8553f','#e3bfae','#d9c3cf',r);tilt(m,q,1.78,-.6,1.046,0,.4)
        for i,(a,y) in enumerate(((-1.7,-1.75),(-1.05,-1.78))):
            for t in((a-.27,a+.27,y-.19,y-.17),(a-.27,a+.27,y+.17,y+.19),(a-.27,a-.25,y-.19,y+.19),(a+.25,a+.27,y-.19,y+.19)):m.box(*t,0,.24,'conc','#e8e8e4' if i else '#2f79a8')
            for j in range(40):u=.03;xx,yy=a+r.uniform(-.23,.23),y+r.uniform(-.15,.15);m.lathe(xx,yy,[(u,.17),(u*.6,.20),(0,.21)],5,'glass','#e9f3f7')
            for j in range(5):tilt(m,fish(.34,*K[(j+i*2)%6][:2],K[(j+i*2)%6][2],r),a-.17+j*.085,y,.205,0,1.45)
    elif k=='fry':
        m.obj(bevbox(x0,x1,-1.25,-.35,.08,.86,b=.01),'metal','#c4cacd');bw(x0,x1,-1.29,-1.25,.14,.80,cc='#1f4a50',mat='conc');m.obj(bevbox(x0-.02,x1+.02,-1.30,-.32,.86,.90,b=.008),'metal',ST)
        GD=['#c9812a','#b56a1e','#d99a3c','#a85c18']
        m.lathe(-1.45,-.80,[(.30,.90),(.42,1.02),(.43,1.03),(.40,1.02),(.29,.925),(0,.92)],26,'metal','#3a3734');m.lathe(-1.45,-.80,[(.38,.99),(0,.992)],26,'glass','#8a4a10')
        for i in range(6):a=i*1.05;tilt(m,fish(.24,GD[i%4],GD[(i+1)%4]),-1.45+.20*math.cos(a),-.80+.20*math.sin(a),.985,0,a+1.57)
        for t in range(3):
            a=-.62+t*.62;m.obj(bevbox(a-.28,a+.28,-1.16,-.44,.90,.925,b=.006),'metal',ST)
            if t==0:
                for i in range(12):tilt(m,fish(.32,GD[i%4],GD[(i+2)%4]),a-.12+(i%2)*.24,-1.08+(i%6)*.115,.925+.03*(i//6),0,r.uniform(-.15,.15))
            elif t==1:
                heap(m,a,-.80,.925,.25,.13,420,.011,['#b0743a','#c48a4c','#9a6230'],r)
                for i in range(20):A=r.random()*6.28;d=r.random()*.16;m.box(a+d*math.cos(A)-.012,a+d*math.cos(A)+.012,-.8+d*math.sin(A)-.004,-.8+d*math.sin(A)+.004,1.03,1.055-.2*d*d,'conc','#5a2c14')
            else:
                for i in range(120):m.add(shrimp(r.choice(GD+['#e0a050'])),Matrix.Translation((a+r.uniform(-.23,.23),-.8+r.uniform(-.30,.30),.935+r.random()*.07))@Matrix.Rotation(r.random()*6.28,4,'Z'))
        for i in range(7):m.lathe(1.56,-.6,[(.17,.86+i*.012),(.175,.868+i*.012),(0,.872+i*.012)],16,'conc',['#e3c48e','#d6b071'][i%2])
        bw(1.42,2.05,-.90,-.32,.06,.86,cc=WD2)
        for i in range(9):u=.032;m.lathe(1.88+(i%3)*.06-.05,-.72+(i//3)*.06,[(0,.86),(u*.8,.87),(u,.89),(u*.7,.91),(0,.92)],8,'conc','#e4c62e')
        for i,c in enumerate(('#c9241c','#efe3c8','#5c8f2c')):x=1.75+i*.1;m.lathe(x,-.42,[(.04,.86),(.045,.94),(.04,.94),(0,.935)],10,'conc','#f3eee2');m.lathe(x,-.42,[(.038,.938),(0,.945)],10,'conc',c)
        for j in range(3):   # أسماك معلقة للعرض
            pass
    elif k=='ras':
        bw(x0,x1,-1.22,-.35,.06,.86,cc=WD2);n=10
        for i in range(n):a=x0+(x1-x0)*(i+.5)/n;bw(a-.13,a+.13,-1.25,-1.22,.14,.80,cc=WD)
        m.obj(bevbox(x0-.02,x1+.04,-1.27,-.32,.86,.91,b=.01),'conc','#e8e2d6')
        pot(m,-1.55,-.78,.91,.33,.40);pot(m,-.80,-.74,.91,.27,.30,False);m.cyl(-.80,-.74,1.10,1.13,.25,.25,20,'conc','#a87638')
        MT=['#6e3d26','#83502f','#5b3020','#96613c'];BN='#efe3cc'
        for i in range(9):a=r.random()*6.28;d=r.random()*.17;m.lathe(-.80+d*math.cos(a),-.74+d*math.sin(a),[(.05,1.12),(.045,1.16),(0,1.18)],7,'conc',MT[i%4],ph=a)
        m.obj(bevbox(-.42,.62,-1.18,-.46,.91,.935,b=.008),'metal',ST)   # صينية لحمة الراس
        for i in range(70):
            a,y=r.uniform(-.36,.56),r.uniform(-1.12,-.52);q=M();u=r.uniform(.03,.055);q.lathe(0,0,[(u*.9,0),(u,u*.35),(u*.6,u*.8),(0,u*.95)],7,'conc',r.choice(MT),ph=r.random());m.add(q,Matrix.Translation((a,y,.935+r.random()*.05))@Matrix.Diagonal((1.5,.9,1,1))@Matrix.Rotation(r.random()*6,4,'Z'))
        for i in range(8):   # كوارع
            a,y=-.3+i*.115,-.62-(i%2)*.32;q=M();q.obj(curve([(0,-.09,0),(0,.02,.015),(.01,.09,0)],.017,2,bres=1),'conc',BN);q.lathe(.01,.10,[(.026,-.02),(.03,0),(.02,.024),(0,.03)],7,'conc','#c99f74');m.add(q,Matrix.Translation((a,y,1.0))@Matrix.Rotation(r.uniform(-.8,.8),4,'Z'))
        m.cyl(.98,-.80,.91,1.02,.24,.25,20,'wood','#b98a58');m.box(.86,1.10,-.90,-.888,1.02,1.09,'metal','#d9dde0');m.obj(curve([(1.10,-.894,1.055),(1.25,-.894,1.06)],.014,1,bez=False,bres=1),'wood','#2a1a12')
        for i in range(6):x=1.55+(i%3)*.17;y=-.80+(i//3)*.2;m.lathe(x,y,[(.04,.86),(.075,.92),(.07,.92),(0,.905)],14,'conc','#f3eee2');m.lathe(x,y,[(.068,.915),(0,.917)],12,'glass','#c08a3a')
        bw(1.42,2.05,-.98,-.35,.06,.86,cc=WD2)
        for i in range(5):m.lathe(1.95,-.45,[(.13,.86+i*.014),(.135,.87+i*.014),(0,.874+i*.014)],14,'conc',['#e3c48e','#d6b071'][i%2])
        for i in range(5):x=-1.6+i*.35;m.obj(curve([(x,-.22,2.05),(x,-.24,1.70)],.008,1,bez=False,bres=1),'metal',ST);m.lathe(x,-.26,[(.0,1.60),(.05,1.63),(.06,1.70),(.05,1.70),(0,1.62)],10,'metal',ST)
        m.obj(curve([(-1.8,-.21,2.05),(.1,-.21,2.05)],.01,1,bez=False,bres=1),'metal',ST)
    else:
        # هريسة: قدور نحاس مغروسة في منصة مبنية
        m.box(x0,x1,-1.25,-.30,.06,.84,'plas','#e2d3b4',skip='b')
        for i in range(int((x1-x0)/.22)):
            for j in range(4):a=x0+.02+i*.22+(j%2)*.10;m.box(a,min(x1,a+.20),-1.262,-1.25,.10+j*.18,.10+j*.18+.155,'stone','#b8835a' if (i+j)%3 else '#a8714a',skip='nb')
        m.obj(bevbox(x0-.03,x1+.03,-1.30,-.28,.84,.90,b=.012),'conc','#d9c7a4');CP='#b8692e'
        for i,x in enumerate((-1.52,-.62,.28)):
            R=.36 if i<2 else .30;m.lathe(x,-.78,[(R*.9,.90),(R,.96),(R*.98,1.14),(R*1.10,1.18),(R*1.10,1.20),(R*.95,1.19),(R*.93,1.10)],28,'metal',CP);m.lathe(x,-.78,[(R*.94,1.12),(R*.7,1.135),(R*.4,1.128),(R*.2,1.14),(0,1.145)],26,'conc',['#d9bd8a','#e2c795','#c99f63'][i])
            for a in range(10):A=a*.63;d=R*(.3+.05*(a%3));m.lathe(x+d*math.cos(A),-.78+d*math.sin(A),[(.03,1.125),(.02,1.142),(0,1.145)],6,'conc','#c9a268')
            for s_ in(-1,1):m.obj(curve([(x+s_*R,-.86,1.10),(x+s_*(R+.08),-.78,1.12),(x+s_*R,-.70,1.10)],.012,3,bres=1),'metal','#8a4c20')
            m.lathe(x,-.78,[(R*.22,1.146),(0,1.15)],12,'glass','#e0a62c')
        m.obj(curve([(-1.40,-.72,1.12),(-1.05,-.40,1.75),(-1.02,-.36,1.85)],.022,2,bres=1),'wood',WD);m.box(-1.46,-1.36,-.74,-.70,1.08,1.30,'wood',WD)
        for i in range(7):x=.80+(i%4)*.14;y=-1.10+(i//4)*.17;m.lathe(x,y,[(.035,.90),(.065,.955),(.06,.955),(0,.94)],14,'conc','#f6f2e8');m.lathe(x,y,[(.058,.95),(.03,.968),(0,.97)],12,'conc','#e2c795');m.lathe(x,y,[(.02,.968),(0,.972)],8,'glass','#e0a62c')
        for i in range(12):m.lathe(1.10,-.52,[(.05,.90+i*.016),(.10,.915+i*.016),(0,.918+i*.016)],14,'conc','#f3eee2')
        bw(1.42,2.05,-.90,-.35,.06,.86,cc=WD2)
        for i,(c,h) in enumerate((('#e0a62c',.20),('#f7f4ec',.16),('#8a4a1e',.18))):x=1.55+i*.18;m.lathe(x,-.62,[(.06,.86),(.065,.86+h*.8),(.05,.86+h),(0,.86+h)],12,'glass',c);m.lathe(x,-.62,[(.055,.86+h),(.055,.89+h),(0,.89+h)],12,'metal',ST)
        for z in(1.5,1.9):
            bw(-1.7,1.2,-.40,-.17,z,z+.035,cc=WD)
            for i in range(11):x=-1.6+i*.27;m.lathe(x,-.28,[(.06,z+.035),(.085,z+.09),(.08,z+.17),(.05,z+.20),(0,z+.20)],12,'metal',['#b8692e','#c8a24a','#c3c7ca'][i%3])
    return m
def breeze(m,x0,x1,z0,z1,y,t=.09,c='#d9d3c6',cell=.42):
    """طوب مفرغ: نجمة مقصوصة داخل كل مربع"""
    nx=round((x1-x0)/cell);nz=round((z1-z0)/cell);a=(x1-x0)/nx;b=(z1-z0)/nz;P=Pl(m,(0,y),(1,0),(0,-1));w=.034
    for i in range(nx+1):P.bar(x0+i*a,z0,x0+i*a,z1,w,t,'conc',c)
    for j in range(nz+1):P.bar(x0,z0+j*b,x1,z0+j*b,w,t,'conc',c)
    for i in range(nx):
        for j in range(nz):
            cx,cz=x0+(i+.5)*a,z0+(j+.5)*b;h=a/2;k=b/2
            for sx,sz in((1,1),(1,-1),(-1,1),(-1,-1)):P.bar(cx+sx*h*.98,cz+sz*k*.35,cx+sx*h*.10,cz,.028,t*.86,'conc',c);P.bar(cx+sx*h*.35,cz+sz*k*.98,cx,cz+sz*k*.10,.028,t*.86,'conc',c)
def leaf(m,x,y,rz,w,z0,z1,c=DK,frame=WD2,glass=0):
    """درفة باب بلوحات"""
    q=M()
    if glass:
        bb(q,(0,.07,-.02,.02,z0,z1),'wood',frame);bb(q,(w-.07,w,-.02,.02,z0,z1),'wood',frame);bb(q,(.07,w-.07,-.02,.02,z1-.09,z1),'wood',frame);bb(q,(.07,w-.07,-.02,.02,z0,z0+.75),'wood',frame);bb(q,(.12,w-.12,-.03,-.018,z0+.12,z0+.62),'wood',WD2)
        q.box(.07,w-.07,-.004,.004,z0+.75,z1-.09,'glass','#34424a');q.obj(curve([(w-.10,-.03,z0+.95),(w-.10,-.07,z0+1.0),(w-.10,-.07,z0+1.35),(w-.10,-.03,z0+1.4)],.009,2,bres=1),'metal','#c3c7ca')
    else:
        bb(q,(0,w,-.022,.022,z0,z1),'wood',c);n=3;h=(z1-z0)/n
        for s in(-1,1):
            for i in range(n):y0=.022*s;bb(q,(.07,w-.07,min(y0,y0+.014*s),max(y0,y0+.014*s),z0+i*h+.07,z0+(i+1)*h-.05),'wood',DK2)
    m.add(q,Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z'))
def basali():
    m=M();r=random.Random(11);W=9.15;DP=12.8;H1=3.35;HB=5.15;HT=6.65;MR='#6b1a2c'
    # الكتلة
    for f,x in(('w',-W),('e',W)):m.poly([(x,DP,0),(x,0,0),(x,0,HT),(x,DP,HT)] if x<0 else [(x,0,0),(x,DP,0),(x,DP,HT),(x,0,HT)],'plas',PL)
    m.poly([(W,DP,0),(-W,DP,0),(-W,DP,HT),(W,DP,HT)],'plas',PL);m.poly([(-W,.12,HB+.1),(W,.12,HB+.1),(W,DP,HB+.1),(-W,DP,HB+.1)],'conc','#cfc6b4')
    for x in(-W,W-.2):m.box(x,x+.2,0,DP,HB,HT,'plas',PL,skip='b')
    m.box(-W,W,DP-.2,DP,HB,HT,'plas',PL,skip='b')
    m.poly([(-W,0,H1),(W,0,H1),(W,0,HB),(-W,0,HB)],'plas',PL);bb(m,(-W-.06,W+.06,-.10,.34,HT,HT+.16),'conc','#d9d3c6',.02);bb(m,(-W-.02,W+.02,-.05,.2,HB-.06,HB+.04),'conc','#d9d3c6',.015)
    breeze(m,-W+.02,W-.02,HB+.04,HT,.10);m.box(-W+.1,W-.1,.0,DP*.0+1.6,-.01,.15,'conc','#cdc3b0',skip='b');bb(m,(-W,W,-.28,.02,0,.13),'conc','#d6ccba',.015)
    # أعمدة وفتحات
    pw=.9;bw_=4.9;X=[-W+i*(pw+bw_) for i in range(4)]
    for x in X:m.box(x,x+pw,0,.5,0,H1,'plas',PL,skip='tb')
    for i in range(3):
        a=X[i]+pw;b=a+bw_;zt=2.62
        # فوق الباب ألواح خشب وعوارض داكنة
        bb(m,(a,b,.10,.16,zt,H1),'wood',WD)
        for j in range(11):x=a+bw_*j/10;bb(m,(x-.035,x+.035,.05,.12,zt,H1),'wood',DK)
        for z in(zt-.04,H1-.06):bb(m,(a,b,.02,.16,z,z+.09),'wood',DK)
        # الداخل المضاء وصور قديمة مؤطرة
        yb=2.4;m.poly([(a,yb,.15),(b,yb,.15),(b,yb,zt),(a,yb,zt)],'plas','#ead9ac',g=(.34,.25,.12));m.poly([(a,.5,.15),(a,yb,.15),(a,yb,zt),(a,.5,zt)][::-1],'plas','#ead9ac',g=(.26,.19,.10));m.poly([(b,yb,.15),(b,.5,.15),(b,.5,zt),(b,yb,zt)][::-1],'plas','#ead9ac',g=(.26,.19,.10));m.poly([(a,.1,zt),(b,.1,zt),(b,yb,zt),(a,yb,zt)][::-1],'plas','#efe6d2',g=(.40,.31,.18));m.poly([(a,.1,.15),(b,.1,.15),(b,yb,.15),(a,yb,.15)],'conc','#a89c88',g=(.2,.15,.08))
        for j in range(9):
            for k_ in range(2):
                x=a+.45+j*.5+r.uniform(-.04,.04);z=1.35+k_*.52;w=.17+.03*r.random();h=.20;bb(m,(x-w,x+w,yb-.035,yb-.005,z-h,z+h),'wood','#1e1512',.006);m.box(x-w+.03,x+w-.03,yb-.042,yb-.035,z-h+.03,z+h-.03,'conc',r.choice(['#b9b2a2','#8f887a','#d3cab6','#6f6a60']))
        # مظلة عنابية
        n=1;za=H1+.42;yo=-1.35;m.poly([(a-.25,yo,za-.62),(b+.25,yo,za-.62),(b+.25,-.02,za),(a-.25,-.02,za)],'fabric',MR);scallop(m,(a-.25,yo),(b+.25,yo),za-.94,za-.62,MR,.34)
        for x in(a-.25,b+.25):q=[(x,yo,za-.62),(x,-.02,za),(x,-.02,za-.70),(x,yo,za-.88)];m.poly(q,'fabric',MR)
        for j in range(3):bulb(m,a+.6+j*1.85,-1.15,za-.88,.24,big=1)
        for s_ in(0,1):   # درفات خارجية مطوية
            x=a if s_==0 else b
            for j in range(2):leaf(m,x+(.03+.06*j)*(1 if s_==0 else -1),.02-.0*j,-math.pi/2+(.10+.06*j)*(1 if s_==0 else -1)*-1,.72,.15,zt-.02)
        if i==0:   # منضدة الأطباق البحرية خلف الزجاج
            m.obj(bevbox(a+.1,b-1.0,.10,.95,.15,.92,b=.015),'metal','#c4cacd');bb(m,(a+.14,b-1.04,.07,.10,.24,.86),'conc','#1d474c',.01)
            for x in(a+.13,(a+b-1)/2,b-1.03):bb(m,(x-.03,x+.03,.10,.16,.92,zt),'wood','#5a2418')
            for z in(1.55,2.15):bb(m,(a+.1,b-1.0,.10,.16,z,z+.05),'wood','#5a2418')
            for j in range(6):
                x=a+.42+j*.58;m.box(x-.26,x+.26,.28,.82,.92,1.02,'metal',ST);cs=[['#c5522a','#b8431f'],['#d88a3a','#c87428'],['#b5341f','#8a2a18'],['#e0a050','#c98834'],['#c96a34','#a54a20'],['#7a9a3a','#c5522a']][j]
                if j%2:heap(m,x,.55,1.015,.22,.07,60,.028,cs,r)
                else:
                    for t in range(5):tilt(m,fish(.42,cs[0],cs[1]),x-.17+t*.085,.55,1.02,0,1.5)
            leaf(m,b-.95,.12,0,.9,.15,2.55,glass=1,frame='#6b2e1c')
        else:
            n=4 if i==1 else 2;c0=a+.10 if i==1 else a+.9;w=(b-a-.2)/4 if i==1 else (b-a-1.8)/2
            if i==2:
                for x in(a+.1,b-.9):bb(m,(x,x+.8,.10,.15,.15,.9),'wood',DK2);m.box(x+.03,x+.77,.12,.128,.9,zt,'glass','#34424a')
            for j in range(n):leaf(m,c0+j*w,.13,0,w-.01,.15,2.25,glass=1,frame='#8a4c22' if i==2 else '#4a2018')
            bb(m,(a+.05,b-.05,.08,.2,2.25,2.33),'wood',DK);m.box(a+.1,b-.1,.12,.128,2.33,zt,'glass','#34424a')
    # لوح فخار مثقب وشبك خشبي على العمودين الأوسطين
    x=X[1]+.12;m.obj(bevbox(x,x+.64,-.05,-.005,.35,2.75,b=.008),'plas','#a85a34')
    for i in range(6):
        for j in range(24):u=x+.07+i*.10;z=.43+j*.095;m.box(u-.018,u+.018,-.053,-.049,z-.018,z+.018,'conc','#2a140c',skip='n')
    x=X[2]+.14;q=Pl(m,(0,-.005),(1,0),(0,-1));q.frame(x,x+.62,.35,2.6,.05,.04,'wood','#d9cdb4')
    for i in range(26):
        z=.35+i*.1
        for s_ in(-1,1):
            z0,z1=(z,z+.62) if s_>0 else (z+.62,z);u0,u1=x,x+.62;
            if max(z0,z1)<2.62:q.bar(u0,z0,u1,z1,.022,.018,'wood','#d9cdb4')
    # إطار اللوحة وكشافات
    for t in((-6.2,6.2,3.86,3.94),(-6.2,6.2,4.96,5.04),(-6.2,-6.10,3.94,4.96),(6.10,6.2,3.94,4.96)):bb(m,(t[0],t[1],-.15,0,t[2],t[3]),'wood','#6e4a30',.015)
    m.box(-6.1,6.1,-.08,0,3.94,4.96,'conc','#e9eee9')
    for i in range(7):x=-5.4+i*1.8;m.obj(curve([(x,.0,5.10),(x,-.28,5.22)],.012,1,bez=False,bres=1),'metal','#d6d2c8');m.obj(curve([(x,-.24,5.24),(x,-.38,5.14)],.045,1,bez=False,bres=2),'conc','#eeeae0')
    # مدخنة وتكييف على السطح
    bb(m,(5.6,6.6,3,4,HB+.1,HT+.4),'metal','#5b5f61');bb(m,(5.4,6.8,2.8,4.2,HT+.55,HT+.62),'metal','#3a3d40');[m.box(x,x+.06,y,y+.06,HT+.4,HT+.55,'metal','#3a3d40') for x in(5.6,6.54) for y in(3,3.94)];bb(m,(-5,-3.8,5,6,HB+.1,HB+1.0),'metal','#c9cdce')
    return m
def crown(m,x0,x1,y,z,ax=0,n=None):
    """شرفات مدببة على حافة السطح"""
    L=x1-x0;n=n or round(L/.46);w=L/n;t=.12
    for i in range(n):
        c=x0+(i+.5)*w;P=[(-.45,0),(.45,0),(.47,.10),(.36,.24),(.16,.34),(0,.50),(-.16,.34),(-.36,.24),(-.47,.10)];F=[(c+u*w,v*1.05) for u,v in P]
        A=[((u,y-t/2,z+v) if not ax else (y-t/2,u,z+v)) for u,v in F];B=[((u,y+t/2,z+v) if not ax else (y+t/2,u,z+v)) for u,v in F]
        m.poly(A if not ax else A[::-1],'plas','#efe9dc');m.poly(B[::-1] if not ax else B,'plas','#efe9dc')
        for k in range(2,len(P)+1):
            j,k1=k-1,k%len(P);
            if k1==0:break
            q=[A[j],B[j],B[k1],A[k1]];m.poly(q if not ax else q[::-1],'plas','#efe9dc')
def bench2(m,x,y,rz,L=1.7,c='#a5713f'):
    q=M()
    for u in(-L/2+.06,L/2-.06):
        for v in(-.24,.22):bb(q,(u-.03,u+.03,v-.03,v+.03,0,.44 if v<0 else .92),'wood',c)
        bb(q,(u-.035,u+.035,-.28,.22,.60,.645),'wood',c);bb(q,(u-.03,u+.03,-.27,-.21,.44,.60),'wood',c)
    for i in range(6):bb(q,(-L/2,L/2,-.26+i*.085,-.19+i*.085,.43,.455),'wood',c)
    for i in range(int(L/.09)):u=-L/2+.11+i*.09;u<L/2-.1 and bb(q,(u-.02,u+.02,.215,.235,.47,.88),'wood',c)
    bb(q,(-L/2+.05,L/2-.05,.195,.25,.86,.93),'wood',c);m.add(q,Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z'))
def furn():
    """فرن الشيخ: عرض 10 وعمق 7"""
    m=M();r=random.Random(7);W=5;DP=7;H=4.05;OW='#ece5d6';TK='#6b4a30';dx0,dx1=-2.35,-.75;wx0,wx1=.55,3.35;zd=2.55
    def wall(x0,x1,z0,z1):m.poly([(x0,0,z0),(x1,0,z0),(x1,0,z1),(x0,0,z1)],'plas',OW)
    wall(-W,dx0,0,H);wall(dx0,dx1,zd,H);wall(dx1,wx0,0,H);wall(wx0,wx1,0,.75);wall(wx0,wx1,2.65,H);wall(wx1,W,0,H)
    m.poly([(-W,DP,0),(-W,0,0),(-W,0,H),(-W,DP,H)],'plas',OW);m.poly([(W,0,0),(W,DP,0),(W,DP,H),(W,0,H)],'plas',OW);m.poly([(W,DP,0),(-W,DP,0),(-W,DP,H),(W,DP,H)],'plas',OW);m.poly([(-W,0,H-.02),(W,0,H-.02),(W,DP,H-.02),(-W,DP,H-.02)],'conc','#d5ccba')
    bb(m,(-W-.05,W+.05,-.06,.10,H-.03,H+.08),'plas',OW,.02);bb(m,(-W-.05,-W+.10,.10,DP,H-.03,H+.08),'plas',OW,.02);bb(m,(W-.10,W+.05,.10,DP,H-.03,H+.08),'plas',OW,.02);bb(m,(-W,W,DP-.1,DP+.05,H-.03,H+.08),'plas',OW,.02)
    crown(m,-W,W,.02,H+.08);crown(m,0,DP,-W+.03,H+.08,1);crown(m,0,DP,W-.03,H+.08,1);crown(m,-W,W,DP-.03,H+.08)
    # تكاليل خشب رفيعة
    for z in(.80,1.65,2.72,3.72):
        for x0,x1 in(((-W,dx0-.12),(dx1+.12,wx0-.10),(wx1+.10,W)) if z<2.7 else ((-W,W),)):bb(m,(x0,x1,-.022,.0,z,z+.055),'wood',TK,.006)
        for s_ in(-1,1):a=s_*W;bb(m,(min(a,a+.022*s_),max(a,a+.022*s_),0,DP,z,z+.055),'wood',TK,.006)
    # الباب المفتوح والداخل: فم التنور
    for x in(dx0-.12,dx1):bb(m,(x,x+.12,-.05,.28,0,zd+.1),'wood','#7a4a2a')
    bb(m,(dx0-.30,dx1+.30,-.07,.28,zd,zd+.17),'wood','#5a3620');yb=2.6
    m.poly([(dx0-.6,yb,0),(dx1+.6,yb,0),(dx1+.6,yb,zd),(dx0-.6,yb,zd)],'plas','#cbb692',g=(.55,.34,.14));m.poly([(dx0,.02,0),(dx0-.6,yb,0),(dx0-.6,yb,zd),(dx0,.02,zd)][::-1],'plas','#d8c8aa',g=(.35,.22,.10));m.poly([(dx1+.6,yb,0),(dx1,.02,0),(dx1,.02,zd),(dx1+.6,yb,zd)][::-1],'plas','#d8c8aa',g=(.35,.22,.10));m.poly([(dx0,.02,.01),(dx1,.02,.01),(dx1+.6,yb,.01),(dx0-.6,yb,.01)],'conc','#9a8a74',g=(.14,.08,.04));m.poly([(dx0,.02,zd),(dx1,.02,zd),(dx1+.6,yb,zd),(dx0-.6,yb,zd)][::-1],'plas','#d8c8aa',g=(.25,.16,.08))
    cx=(dx0+dx1)/2;P=[(cx+.42*math.cos(t),yb-.02,.95+.42*math.sin(t)) for t in[math.pi*i/12 for i in range(13)]];m.poly(P[::-1]if 0 else [(cx-.42,yb-.02,.90)][::-1]+[(cx+.42,yb-.02,.90)]+P[:],'emis','#ff9a3c',g=(3.4,1.3,.3))
    for i in range(13):t=math.pi*i/12;m.lathe(cx+.50*math.cos(t),yb-.06,[(.055,.89+.50*math.sin(t)),(.055,1.0+.50*math.sin(t)),(0,1.0+.50*math.sin(t))],5,'stone','#a8714a')
    bb(m,(cx-.7,cx+.7,yb-.35,yb,.70,.86),'stone','#b8a27e',.02)
    leaf(m,dx0+.02,.20,math.pi/2+.15,.78,.03,zd-.03,'#4a2a1a');leaf(m,dx1-.02,.20,math.pi/2-.15,.78,.03,zd-.03,'#4a2a1a')
    # نافذة خشبية كبيرة بألواح صغيرة
    bb(m,(wx0-.08,wx1+.08,-.20,.06,.68,.80),'wood','#5a3620');bb(m,(wx0-.12,wx1+.12,-.24,.06,2.62,2.74),'wood','#5a3620');bb(m,(wx0,wx1,-.14,.02,.80,2.62),'wood','#7a4a2a')
    nx,nz=8,5;a=(wx1-wx0)/nx;b=1.82/nz
    for i in range(nx):
        for j in range(nz):x,z=wx0+i*a,.80+j*b;bb(m,(x+.03,x+a-.03,-.165,-.14,z+.03,z+b-.03),'wood','#8a5a34' if (i+j)%2 else '#7f5230',.012);bb(m,(x+.09,x+a-.09,-.180,-.165,z+.09,z+b-.09),'wood','#94633c',.010)
    for s_ in(wx0,wx1):bb(m,(s_-.05,s_+.05,-.19,.02,.80,2.62),'wood','#5a3620')
    # إطار اللوحة
    bb(m,(-2.75,1.15,-.10,0,2.93,3.63),'wood','#2b2018',.015)
    # عداد كهرباء، دكة، كرسي خشب
    bb(m,(3.95,4.45,-.14,0,1.05,1.75),'metal','#eceeec',.015);m.box(4.05,4.35,-.146,-.14,1.45,1.62,'glass','#4a565a');m.cyl(4.2,-.05,1.75,H-.1,.018,.018,6,'conc','#e6e2d6',False)
    m.box(.35,3.75,-.62,0,0,.42,'plas',OW,skip='bn');bb(m,(.32,3.78,-.66,0,.42,.47),'wood',TK,.01);bench2(m,-3.75,-.42,0,1.75)
    # العجانة القديمة عند الركن
    IR='#4e382b';IR2='#6a4c38';x,y=4.35,-1.05;bb(m,(x-.42,x+.42,y-.32,y+.32,0,.12),'metal',IR,.02);m.lathe(x-.10,y,[(.20,.12),(.16,.45),(.24,.52),(.44,.62),(.48,.98),(.50,1.0),(.46,1.0),(.42,.66),(0,.62)],24,'metal',IR2)
    bb(m,(x+.28,x+.46,y-.12,y+.12,.12,1.45),'metal',IR,.03);m.obj(curve([(x+.37,y,1.38),(x+.15,y,1.60),(x-.08,y,1.45),(x-.10,y,1.0),(x-.25,y,.72)],.045,5,bres=2),'metal',IR)
    q=M();R=.34;q.obj(curve([(R*math.cos(i*math.pi/12),R*math.sin(i*math.pi/12),0) for i in range(25)],.028,1,bez=False,bres=1),'metal',IR);[q.obj(curve([(0,0,0),(R*math.cos(i*1.0472),R*math.sin(i*1.0472),0)],.018,1,bez=False,bres=1),'metal',IR2) for i in range(6)];q.lathe(0,0,[(.07,-.05),(.07,.05),(0,.06)],10,'metal',IR2);m.add(q,Matrix.Translation((x+.52,y,.95))@Matrix.Rotation(math.pi/2,4,'Y'))
    # طاولة عيش الحب
    tx=-.0;ty=-1.05;bb(m,(tx-.75,tx+.75,ty-.33,ty+.33,.72,.76),'wood',WD)
    for u in(-.68,.68):
        for v in(-.27,.27):bb(m,(tx+u-.03,tx+u+.03,ty+v-.03,ty+v+.03,0,.72),'wood',WD2)
    for t in range(2):
        a=tx-.37+t*.74;m.obj(bevbox(a-.33,a+.33,ty-.28,ty+.28,.76,.785,b=.006),'metal','#8c8f90')
        for i in range(12):k=i//6;loaf(m,a-.20+(i%3)*.20+k*.04,ty-.13+((i//3)%2)*.24+k*.03,.785+k*.045,.098,r.choice(['#7a4520','#8a5228','#6a3a1a']),r)
    for j,x in enumerate((-2.9,1.45)):bulb(m,x,-.42,3.0,.0,'#2b2018');m.obj(curve([(x,0,3.35),(x,-.30,3.40),(x,-.42,3.03)],.014,3,bres=1),'metal','#2b2018')
    return m
def mbench(L,back=1):
    """كرسي المركاز: ظهر وأسفل مشبّك وأركان مربعة ومساند"""
    q=M();c='#6d3f22';c2='#824d2a';h=L/2
    for u in(-h+.045,h-.045):
        bb(q,(u-.045,u+.045,-.33,-.24,0,.72),'wood',c,.01);bb(q,(u-.045,u+.045,.24,.33,0,1.05),'wood',c,.01);bb(q,(u-.055,u+.055,-.35,.26,.68,.74),'wood',c2,.012);q.lathe(u,.285,[(.055,1.05),(.06,1.08),(.02,1.13),(0,1.14)],8,'wood',c2)
        for i in range(4):bb(q,(u-.012,u+.012,-.20+i*.12,-.17+i*.12,.45,.69),'wood',c2,.004)
    bb(q,(-h,h,-.33,.33,.375,.43),'wood',c,.010)
    for z in(.06,.33):bb(q,(-h+.09,h-.09,-.315,-.275,z,z+.045),'wood',c2,.006)
    for z in(.50,.97):bb(q,(-h+.09,h-.09,.26,.30,z,z+.055),'wood',c2,.006)
    def lat(y,z0,z1,cell,two):
        P=Pl(q,(0,y),(1,0),(0,-1));nu=max(1,round((L-.18)/cell));a=(L-.18)/nu;nz=max(1,round((z1-z0)/cell));b=(z1-z0)/nz
        for i in range(nu):
            for j in range(nz):
                x=-h+.09+(i+.5)*a;z=z0+(j+.5)*b;A=[(x+a*.5*math.cos(t),z+b*.5*math.sin(t)) for t in[math.pi/4*k+math.pi/8*0 for k in range(8)]]
                for k in range(8):P.bar(*A[k],*A[(k+3)%8],.012,.014,'wood',c2)
        if two:
            q.poly([(-h+.09,y+.001,z0),(h-.09,y+.001,z0),(h-.09,y+.001,z1),(-h+.09,y+.001,z1)][::-1],'wood','#4a2915')
    lat(-.285,.105,.33,.225,0);q.poly([(-h+.09,-.27,.10),(h-.09,-.27,.10),(h-.09,-.27,.34),(-h+.09,-.27,.34)],'wood','#2b170d')
    lat(.275,.555,.97,.21,1);q.poly([(-h+.09,.2755,.55),(h-.09,.2755,.55),(h-.09,.2755,.97),(-h+.09,.2755,.97)],'wood','#3a2012')
    n=max(1,round(L/.75));w=(L-.2)/n
    for i in range(n):x=-h+.1+i*w;cushion(q,x+.01,x+w-.01,-.30,.20,.43,.475,'#6d1a1f',.022);cushion(q,x+.05,x+w-.05,.12,.25,.49,.86,'#761d22',.045)
    return q
def dallah(m,x,y,z,s=1,c='#c08a34'):
    m.lathe(x,y,[(.075*s,z),(.095*s,z+.04*s),(.085*s,z+.12*s),(.045*s,z+.20*s),(.055*s,z+.26*s),(.02*s,z+.31*s),(.012*s,z+.36*s),(0,z+.37*s)],14,'metal',c);m.obj(curve([(x-.07*s,y,z+.10*s),(x-.15*s,y,z+.20*s),(x-.045*s,y,z+.25*s)],.010*s,2,bres=1),'metal',c);m.obj(curve([(x+.075*s,y,z+.12*s),(x+.13*s,y,z+.20*s),(x+.17*s,y,z+.27*s)],.014*s,2,bres=1),'metal',c)
def markaz(u=1):
    m=M()
    if u:
        m.add(mbench(2.3),Matrix.Translation((0,1.20,0)))
        for s_ in(-1,1):m.add(mbench(1.65),Matrix.Translation((s_*1.62,-.05,0))@Matrix.Rotation(-s_*math.pi/2,4,'Z'))
    else:m.add(mbench(2.3),Matrix.Translation((0,.02,0)))
    ty=.05 if u else -.82;W=.52 if u else .38;D=.34 if u else .26;c='#3a2014'
    bb(m,(-W,W,ty-D,ty+D,.36,.41),'wood',c,.012)
    for x in(-W+.05,W-.05):
        for y in(ty-D+.05,ty+D-.05):bb(m,(x-.03,x+.03,y-.03,y+.03,0,.36),'wood',c)
    for z in(.10,):bb(m,(-W+.05,W-.05,ty-.02,ty+.02,z,z+.04),'wood',c)
    m.lathe(-.16,ty,[(.17,.41),(.19,.425),(.185,.43),(0,.42)],22,'metal','#c9a24a');dallah(m,-.20,ty+.02,.425,.85)
    # براد شاي وكاسات وتمر
    x=.20;m.lathe(x,ty+.04,[(.05,.41),(.085,.46),(.08,.53),(.045,.575),(.012,.59),(.018,.61),(0,.62)],14,'metal','#c9ced1');m.obj(curve([(x+.075,ty+.04,.47),(x+.13,ty+.04,.50),(x+.155,ty+.04,.56)],.010,2,bres=1),'metal','#c9ced1');m.obj(curve([(x-.07,ty+.04,.54),(x-.13,ty+.04,.52),(x-.075,ty+.04,.46)],.008,2,bres=1),'metal','#c9ced1')
    for i in range(4 if u else 2):glass_(m,-.05+i*.12,ty-.18*(D/.34),.41)
    for i in range(3):m.lathe(-.13+i*.055,ty-.10,[(.014,.43),(.024,.465),(.02,.465),(0,.45)],10,'conc','#f6f2e8')
    if u:
        m.lathe(.40,ty+.18,[(.05,.41),(.09,.44),(.085,.44),(0,.43)],14,'conc','#e9e2d0')
        for i in range(14):a=i*2.4;d=.055*math.sqrt(i/14);m.lathe(.40+d*math.cos(a),ty+.18+d*math.sin(a),[(.014,.435),(.012,.452),(0,.458)],6,'conc','#4a2414')
    return m
if __name__=='__main__':
    import time
    P={};out='/home/claude/work/b6/t/lm_souq.json'
    import os
    only=sys.argv[1:] 
    if only and os.path.exists(out):P=json.load(open(out))
    for n,f,d,mx in(('basali',basali,1.6,3),('furn',furn,1.3,2.5),('fish',lambda:shop('fish'),.6,1.5),('fry',lambda:shop('fry'),.6,1.5),('ras',lambda:shop('ras'),.6,1.5),('harisa',lambda:shop('harisa'),.6,1.5),('markaz',markaz,.5,1.2),('mrk1',lambda:markaz(0),.5,1.2)):
        if only and n not in only:continue
        t=time.time();x=smooth(bake(f(),d,24,mx),42);P[n]=pack(x,0,(0,0),.36);print(n,len(x['co'])//3,round(time.time()-t,1),flush=True)
    json.dump(P,open(out,'w'),separators=(',',':'));print(len(json.dumps(P))//1024,'KB')
